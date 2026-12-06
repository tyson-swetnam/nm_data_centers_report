"""Fetch data-center features in New Mexico from OpenStreetMap (Overpass API).

Same upstream source as the PNNL IM3 Open Source Data Center Atlas
(DOI 10.57931/17054299). Output: data/raw/osm_nm.geojson  (ODbL, (c) OpenStreetMap contributors)
"""
import json, sys, time, urllib.parse, urllib.request
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "data" / "raw" / "osm_nm.geojson"
QUERY = """
[out:json][timeout:180];
area["ISO3166-2"="US-NM"][admin_level=4]->.nm;
(
  nwr["telecom"="data_center"](area.nm);
  nwr["building"="data_center"](area.nm);
  nwr["building"="data_centre"](area.nm);
  nwr["industrial"="data_center"](area.nm);
  nwr["landuse"="industrial"]["name"~"[Dd]ata [Cc]ent"](area.nm);
);
out center tags;
"""
ENDPOINTS = ["https://overpass-api.de/api/interpreter",
             "https://overpass.kumi.systems/api/interpreter"]

def main():
    data = None
    for ep in ENDPOINTS:
        try:
            req = urllib.request.Request(ep, data=urllib.parse.urlencode({"data": QUERY}).encode(),
                                         headers={"User-Agent": "nm-data-centers-report/1.0"})
            with urllib.request.urlopen(req, timeout=240) as r:
                data = json.load(r)
            break
        except Exception as e:  # try next mirror
            print(f"{ep}: {e}", file=sys.stderr); time.sleep(5)
    if data is None:
        sys.exit("all Overpass endpoints failed")
    feats = []
    for el in data["elements"]:
        lat = el.get("lat") or el.get("center", {}).get("lat")
        lon = el.get("lon") or el.get("center", {}).get("lon")
        if lat is None:
            continue
        feats.append({"type": "Feature",
                      "geometry": {"type": "Point", "coordinates": [lon, lat]},
                      "properties": {"osm_id": f"{el['type']}/{el['id']}", **el.get("tags", {})}})
    OUT.write_text(json.dumps({"type": "FeatureCollection",
                               "attribution": "(c) OpenStreetMap contributors, ODbL",
                               "features": feats}, indent=1))
    print(f"wrote {len(feats)} features -> {OUT}")

if __name__ == "__main__":
    main()
