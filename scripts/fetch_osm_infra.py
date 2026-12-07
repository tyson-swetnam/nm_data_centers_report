"""Fetch New Mexico energy & telecom infrastructure from OpenStreetMap (Overpass).

This is the same upstream data that OpenInfraMap (openinframap.org) renders.
Outputs GeoJSON files in data/raw/osm_infra/ (ODbL, (c) OpenStreetMap contributors):
  power_plants.geojson     power=plant (centroids) with source / output tags
  substations.geojson      power=substation (centroids)
  power_lines.geojson      every power=line, power=minor_line and power=cable way, any voltage
                           (OpenInfraMap draws all of them); build_lake.py splits transmission
                           (>= 69 kV) from local/sub-transmission and distribution lines
  gas_pipelines.geojson    man_made=pipeline + substance=gas|oil|... (geometries)
  telecom.geojson          telecom=exchange|data_center|connection_point, man_made=telecommunications,
                           and communication masts/towers (man_made=communications_tower, or mast/tower with
                           tower:type=communication)
"""
import json, sys, time, urllib.parse, urllib.request
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "data" / "raw" / "osm_infra"
OUT.mkdir(parents=True, exist_ok=True)
EP = ["https://overpass-api.de/api/interpreter", "https://maps.mail.ru/osm/tools/overpass/api/interpreter",
      "https://overpass.kumi.systems/api/interpreter"]
AREA = 'area["ISO3166-2"="US-NM"][admin_level=4]->.nm;'
TILES = [(31.3, -109.1, 33.2, -106.0), (31.3, -106.0, 33.2, -103.0),
         (33.2, -109.1, 35.1, -106.0), (33.2, -106.0, 35.1, -103.0),
         (35.1, -109.1, 37.0, -106.0), (35.1, -106.0, 37.0, -103.0)]
TILE_CACHE = OUT / "_tiles"   # each successful tile is cached so retries fetch only what is missing
Q = {
    "power_plants": f'[out:json][timeout:240];{AREA}nwr["power"="plant"](area.nm);out center tags;',
    "substations": f'[out:json][timeout:240];{AREA}nwr["power"="substation"](area.nm);out center tags;',
    # all voltages, split into the 6 bbox tiles (a statewide query times out); clipped to NM later
    **{f"power_lines@{i}": f'[out:json][timeout:240];way["power"~"^(line|minor_line|cable)$"]({s},{w},{n},{e});out geom tags;'
       for i, (s, w, n, e) in enumerate(TILES)},
    # pipelines: bbox (cheaper than an area filter on a busy server); clipped to NM later in build_lake.py
    # split into 6 tiles; one statewide query times out on the public servers
    **{f"gas_pipelines@{i}": f'[out:json][timeout:200];way["man_made"="pipeline"]({s},{w},{n},{e});out geom tags;'
       for i, (s, w, n, e) in enumerate(TILES)},
    **{f"telecom@{i}": f'[out:json][timeout:200];(nwr["telecom"~"exchange|data_center|connection_point"]({s},{w},{n},{e});nwr["man_made"="telecommunications"]({s},{w},{n},{e});nwr["man_made"="communications_tower"]({s},{w},{n},{e});nwr["man_made"~"^(mast|tower)$"]["tower:type"~"communication"]({s},{w},{n},{e}););out center tags;'
       for i, (s, w, n, e) in enumerate(TILES)},
}

def kv(v):
    """max voltage in kV from an OSM voltage tag like '345000;115000'"""
    try:
        return max(int(float(x)) for x in str(v).split(";") if x.strip()) / 1000
    except ValueError:
        return None

def fetch(q):
    for ep in EP:
        try:
            req = urllib.request.Request(ep, data=urllib.parse.urlencode({"data": q}).encode(),
                                         headers={"User-Agent": "nm-data-centers-report/1.0"})
            with urllib.request.urlopen(req, timeout=360) as r:
                return json.load(r)
        except Exception as e:
            print(f"  {ep}: {e}", file=sys.stderr); time.sleep(30)
    raise SystemExit("Overpass failed")

def to_features(name, data):
    feats = []
    for el in data["elements"]:
        tags = el.get("tags", {})
        props = {"osm_id": f"{el['type']}/{el['id']}", **tags}
        if name == "power_lines":
            props["voltage_kv"] = kv(tags.get("voltage"))   # None when the way has no voltage tag
        if "geometry" in el and name in ("power_lines", "gas_pipelines"):
            geom = {"type": "LineString", "coordinates": [[round(p["lon"], 5), round(p["lat"], 5)] for p in el["geometry"]]}
        else:
            lat = el.get("lat") or el.get("center", {}).get("lat")
            lon = el.get("lon") or el.get("center", {}).get("lon")
            if lat is None:
                continue
            geom = {"type": "Point", "coordinates": [round(lon, 5), round(lat, 5)]}
        feats.append({"type": "Feature", "geometry": geom, "properties": props})
    return feats

ONLY = set(sys.argv[1:])
parts: dict[str, dict] = {}
for key, q in Q.items():
    name = key.split("@")[0]
    if ONLY and name not in ONLY:
        continue
    print(key, "...", flush=True)
    cache = TILE_CACHE / f"{key.replace('@', '_')}.json"
    try:
        if "@" in key and cache.exists():
            feats = json.loads(cache.read_text())
        else:
            feats = to_features(name, fetch(q))
            if "@" in key:
                TILE_CACHE.mkdir(exist_ok=True)
                cache.write_text(json.dumps(feats))
    except SystemExit as e:
        print(f"  FAILED {key}: {e}; re-run later with: {name}", file=sys.stderr)
        parts.setdefault(name, {})["failed"] = True
        continue
    for f in feats:  # de-duplicate ways that cross tile edges
        parts.setdefault(name, {}).setdefault("features", {})[f["properties"]["osm_id"]] = f
    print(f"  {len(feats)} features")
    time.sleep(5)
for name, d in parts.items():
    if d.get("failed"):
        print(f"{name}: incomplete, not written", file=sys.stderr)
        continue
    feats = list(d.get("features", {}).values())
    (OUT / f"{name}.geojson").write_text(json.dumps(
        {"type": "FeatureCollection", "attribution": "(c) OpenStreetMap contributors, ODbL", "features": feats}))
    print(f"{name}: wrote {len(feats)} features")
