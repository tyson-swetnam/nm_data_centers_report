"""Load the curated inventory into a DuckLake store of record and export the
web-map data products.

Store of record (local, gitignored):
    db/nm_dc_catalog.sqlite   DuckLake catalog
    db/lake/                  DuckLake parquet data files

Exports (committed; served by GitHub Pages and published to the CyVerse Data
Store MESA project by scripts/publish_to_mesa.py):
    docs/map/data/parquet/<table>.parquet
    docs/map/data/nm_data_centers.duckdb      single-file DuckDB database (ATTACH-able over HTTP)
    docs/map/data/facilities.geojson          first-paint fallback for the map
    docs/map/data/counties.geojson            NM counties + local-measure status
    docs/map/data/manifest.json               table list, row counts, sha256

Run:  uv run --with duckdb==2.0.0 python scripts/build_lake.py
"""
from __future__ import annotations

import csv
import hashlib
import json
import re
import shutil
from datetime import date
from pathlib import Path

import duckdb

ROOT = Path(__file__).resolve().parents[1]
DB = ROOT / "db"
CATALOG = DB / "nm_dc_catalog.sqlite"
LAKE = DB / "lake"
OUT = ROOT / "docs" / "map" / "data"
PQ = OUT / "parquet"

TIERS = {
    1: ("Hyperscale / AI campus", "hyperscale"),
    2: ("Commercial colocation & enterprise", "commercial"),
    3: ("Telecom, carrier hotel & network edge", "commercial"),
    4: ("DOE / NNSA national laboratory HPC", "public"),
    5: ("Academic & government IT / HPC", "public"),
}
AF_GAL = 325_851


def slug(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")[:60]


def rows(path: Path) -> list[dict]:
    with open(path, newline="") as f:
        return list(csv.DictReader(f))


def scalar(con, q):
    return con.sql(q).fetchall()[0][0]


def num(v):
    v = (v or "").strip()
    return float(v) if v else None


# ---------------------------------------------------------------- reference tables
GRID = [  # (metric, value, unit, year, source)
    ("PNM all-time system peak", 2264, "MW", "2026", "https://www.abqjournal.com/business/new-mexicos-power-grid-hits-all-time-high-amid-punishing-heat/3098905"),
    ("PNM system peak", 2053, "MW", "2025", "https://www.abqjournal.com/business/pnm-is-charting-a-path-to-100-clean-energy-its-not-a-straight-line/3118846"),
    ("PNM large-load requests received", 5321, "MW", "2025", "https://www.pnm.com/documents/d/pnm.com/forecasts-demand-markets-"),
    ("SPS (Xcel) system peak, TX+NM", 4519, "MW", "2025", "https://s202.q4cdn.com/586283047/files/doc_downloads/2026/02/SPS-12-31-25-10-K-As-Filed-2-25-26.pdf"),
    ("NM net summer generating capacity", 11887, "MW", "2024", "https://www.eia.gov/electricity/state/newmexico/"),
    ("NM retail electricity sales", 30296, "GWh", "2024", "https://www.eia.gov/electricity/state/newmexico/"),
    ("LANL site import capacity after EPCU", 200, "MW", "2027", "https://www.energy.gov/sites/default/files/2024-09/LANL%20EPCU%20Factsheet_final.pdf"),
]
# Facility-level water figures, keyed by facility id -> water_comparison "short" name.
# Used to size data-center icons by water on the map.
FACILITY_WATER = {
    "meta-los-lunas-data-center": "Meta Los Lunas",
    "project-jupiter-stargate-new-mexico": "Project Jupiter",
    "google-project-rancho": "Google Rancho (max)",
    "lanl-strategic-computing-complex-metropolis-center": "LANL DC cooling '23",
    "lanl-additional-supercomputing-complex-planned": "LANL new complex (max)",
}
THRESHOLDS = [  # (label, mw, precedent, source)
    ("≥ 1 MW", 1, "Santa Fe County moratorium (2026)", "https://www.santafecountynm.gov/news/detail/santa-fe-county-approves-18-month-moratorium-on-data-centers"),
    ("≥ 10 MW", 10, "El Paso Electric NM Rate 51 large-load tariff", "https://www.nmlegis.gov/handouts/ERDPC%20090826%20Item%204%20EPE%20-%20%20Powering%20Responsible%20and%20Innovative%20Growth%20in%20Southern%20New%20Mexico.pdf"),
    ("≥ 20 MW", 20, "Maine LD 307 (vetoed); Oregon POWER Act; NM HB 93 microgrid floor", "https://www.nmlegis.gov/Sessions/25%20Regular/final/HB0093.pdf"),
    ("≥ 50 MW", 50, "Arizona SB 1380 (2026, not enacted)", "https://www.azleg.gov/legtext/57leg/2r/bills/sb1380p.htm"),
    ("≥ 75 MW", 75, "Texas SB 6 (2025)", "https://capitol.texas.gov/tlodocs/89R/billtext/pdf/SB00006F.pdf"),
    ("≥ 100 MW", 100, "Georgia PSC large-load rule (2025)", "https://www.prc.nm.gov/wp-content/uploads/2026/08/Large-Load-Policy-Technical-Analysis-Survey-v-3.0.pdf"),
]

TABLES = ["facilities", "local_measures", "counties", "city_limits", "osm_features",
          "grid_context", "water_comparison", "thresholds", "tiers"]
# OpenStreetMap energy/telecom infrastructure: the data OpenInfraMap renders.
# Fetched by scripts/fetch_osm_infra.py; a layer is skipped if its raw file is missing.
INFRA = ROOT / "data" / "raw" / "osm_infra"
INFRA_TABLES = {"infra_power_plants": "power_plants", "infra_substations": "substations",
                "infra_power_lines": "power_lines", "infra_power_lines_local": "power_lines",
                "infra_pipelines": "gas_pipelines",
                "infra_telecom": "telecom"}


def output_mw(v):
    """OSM plant:output:electricity ('150 MW', '900 kW', 'yes') -> MW or None"""
    m = re.match(r"^\s*([0-9.]+)\s*(GW|MW|kW|W)?\s*$", v or "")
    if not m:
        return None
    return round(float(m.group(1)) * {"GW": 1000, "MW": 1, "kW": 1e-3, "W": 1e-6}[m.group(2) or "MW"], 3)


def max_kv(v):
    try:
        return max(float(x) for x in str(v).split(";") if x.strip()) / 1000
    except ValueError:
        return None


def orient_lines(lines: list[dict]) -> None:
    """Orient each transmission line from the generation end toward the load end, in place.

    OpenStreetMap does not record power-flow direction, so this infers it.
    1. Build a network whose nodes are line endpoints. An endpoint snaps to a substation
       within ~1 km, otherwise to a ~200 m grid cell.
    2. Seed the network at every mapped power plant: its nearest node within 3 km.
    3. Run a multi-source Dijkstra on line length.
    4. Each line then runs from its endpoint nearer to generation (in network distance)
       to the farther one. A line not connected to any plant runs away from the nearest
       plant in straight-line distance.
    The result is illustrative: real flows depend on dispatch and change hour to hour.
    """
    import heapq
    import math

    def km(a, b):
        dx = (a[0] - b[0]) * 111.32 * math.cos(math.radians((a[1] + b[1]) / 2))
        return math.hypot(dx, (a[1] - b[1]) * 110.57)

    def pts(name):
        f = INFRA / f"{name}.geojson"
        if not f.exists():
            return []
        return [tuple(x["geometry"]["coordinates"]) for x in json.loads(f.read_text())["features"]]

    subs, plants = pts("substations"), pts("power_plants")
    grid = {}
    for s in subs:
        grid.setdefault((round(s[0], 1), round(s[1], 1)), []).append(s)

    def node(c):
        best, bd = None, 1.0
        for dx in (-0.1, 0, 0.1):
            for dy in (-0.1, 0, 0.1):
                for s in grid.get((round(c[0] + dx, 1), round(c[1] + dy, 1)), []):
                    d = km(c, s)
                    if d < bd:
                        best, bd = s, d
        return ("S",) + best if best else ("G", round(c[0] / 0.002), round(c[1] / 0.002))

    adj, ends = {}, []
    for f in lines:
        cs = f["geometry"]["coordinates"]
        a, b = node(cs[0]), node(cs[-1])
        w = sum(km(cs[i], cs[i + 1]) for i in range(len(cs) - 1))
        ends.append((a, b))
        adj.setdefault(a, []).append((b, w))
        adj.setdefault(b, []).append((a, w))
    # node coordinates for seeding
    coord = {}
    for f, (a, b) in zip(lines, ends):
        coord.setdefault(a, tuple(f["geometry"]["coordinates"][0]))
        coord.setdefault(b, tuple(f["geometry"]["coordinates"][-1]))
    dist, heap = {}, []
    for pl in plants:
        n, d = min(((n, km(pl, c)) for n, c in coord.items()), key=lambda x: x[1], default=(None, 99))
        if n is not None and d <= 3 and d < dist.get(n, 1e9):
            dist[n] = d
            heapq.heappush(heap, (d, n))
    while heap:
        d, n = heapq.heappop(heap)
        if d > dist.get(n, 1e9):
            continue
        for m, w in adj.get(n, []):
            if d + w < dist.get(m, 1e9):
                dist[m] = d + w
                heapq.heappush(heap, (d + w, m))
    for f, (a, b) in zip(lines, ends):
        cs = f["geometry"]["coordinates"]
        if a in dist or b in dist:
            da, db = dist.get(a, 1e9), dist.get(b, 1e9)
            f["properties"]["flow_basis"] = "network"
        elif plants:
            da = min(km(cs[0], pl) for pl in plants)
            db = min(km(cs[-1], pl) for pl in plants)
            f["properties"]["flow_basis"] = "nearest plant"
        else:
            continue
        if db < da:
            cs.reverse()
        f["properties"]["gen_km"] = round(min(da, db), 1) if min(da, db) < 1e8 else None


def line_class(p: dict) -> str:
    """OpenInfraMap-style class for an OSM power way."""
    k = p.get("voltage_kv")
    if k is not None and k >= 69:
        return "transmission"
    if k is None:
        return "distribution" if p.get("power") == "minor_line" else "voltage not tagged"
    return "sub-transmission" if k >= 25 else "distribution"


_ORIENTED: list | None = None


def oriented_power_lines(feats: list) -> list:
    """Orient the whole line network once (all voltages), so local lines inherit flow direction too."""
    global _ORIENTED
    if _ORIENTED is None:
        for x in feats:
            x["properties"]["line_class"] = line_class(x["properties"])
        orient_lines(feats)
        _ORIENTED = feats
    return _ORIENTED


def load_infra(con) -> list[str]:
    loaded = []
    nm = "(SELECT ST_Union_Agg(ST_GeomFromGeoJSON(geojson)) FROM lake.counties)"
    for table, stem in INFRA_TABLES.items():
        f = INFRA / f"{stem}.geojson"
        if not f.exists() or not json.loads(f.read_text())["features"]:
            print(f"  skip {table}: no data in {f.relative_to(ROOT)}")
            continue
        feats = json.loads(f.read_text())["features"]
        g = lambda x: x["geometry"]
        P = lambda x: x["properties"]
        if table == "infra_power_plants":
            con.sql("""CREATE TABLE lake.infra_power_plants (osm_id VARCHAR, name VARCHAR, operator VARCHAR,
                source VARCHAR, method VARCHAR, output_mw DOUBLE, eia_plant_id VARCHAR, start_date VARCHAR,
                lat DOUBLE, lon DOUBLE)""")
            con.executemany("INSERT INTO lake.infra_power_plants VALUES (?,?,?,?,?,?,?,?,?,?)", [[
                P(x)["osm_id"], P(x).get("name"), P(x).get("operator"), P(x).get("plant:source"),
                P(x).get("plant:method"), output_mw(P(x).get("plant:output:electricity")),
                P(x).get("ref:US:EIA"), P(x).get("start_date"),
                g(x)["coordinates"][1], g(x)["coordinates"][0]] for x in feats])
        elif table == "infra_substations":
            con.sql("""CREATE TABLE lake.infra_substations (osm_id VARCHAR, name VARCHAR, operator VARCHAR,
                substation VARCHAR, voltage VARCHAR, max_kv DOUBLE, lat DOUBLE, lon DOUBLE)""")
            con.executemany("INSERT INTO lake.infra_substations VALUES (?,?,?,?,?,?,?,?)", [[
                P(x)["osm_id"], P(x).get("name"), P(x).get("operator"), P(x).get("substation"),
                P(x).get("voltage"), max_kv(P(x).get("voltage")),
                g(x)["coordinates"][1], g(x)["coordinates"][0]] for x in feats])
        elif table == "infra_telecom":
            con.sql("""CREATE TABLE lake.infra_telecom (osm_id VARCHAR, name VARCHAR, operator VARCHAR,
                telecom VARCHAR, man_made VARCHAR, tower_type VARCHAR, lat DOUBLE, lon DOUBLE)""")
            con.executemany("INSERT INTO lake.infra_telecom VALUES (?,?,?,?,?,?,?,?)", [[
                P(x)["osm_id"], P(x).get("name"), P(x).get("operator"), P(x).get("telecom"),
                P(x).get("man_made"), P(x).get("tower:type"),
                g(x)["coordinates"][1], g(x)["coordinates"][0]] for x in feats])
            # tiles were fetched by bounding box: keep only points inside New Mexico
            con.sql(f"DELETE FROM lake.infra_telecom WHERE NOT ST_Within(ST_Point(lon, lat), (SELECT {nm}))")
        else:  # line layers: keep simplified geometry as GeoJSON text, clip to NM, add length
            feats = [x for x in feats if g(x)["type"] == "LineString"]
            if table in ("infra_power_lines", "infra_power_lines_local"):
                feats = oriented_power_lines(feats)
                want_tx = table == "infra_power_lines"
                feats = [x for x in feats if (x["properties"]["line_class"] == "transmission") == want_tx]
            con.sql("CREATE TEMP TABLE _l (osm_id VARCHAR, name VARCHAR, operator VARCHAR, kind VARCHAR, voltage_kv DOUBLE, circuits VARCHAR, flow_basis VARCHAR, gen_km DOUBLE, line_class VARCHAR, power VARCHAR, gj VARCHAR)")
            con.executemany("INSERT INTO _l VALUES (?,?,?,?,?,?,?,?,?,?,?)", [[
                P(x)["osm_id"], P(x).get("name"), P(x).get("operator"),
                P(x).get("substance") or P(x).get("type"), P(x).get("voltage_kv"), P(x).get("circuits"),
                P(x).get("flow_basis"), P(x).get("gen_km"), P(x).get("line_class"), P(x).get("power"),
                json.dumps(g(x))] for x in feats])
            extra = ("voltage_kv, circuits, flow_basis, gen_km, line_class, power,"
                     if table.startswith("infra_power_lines") else "kind AS substance,")
            # Clipping to the state boundary can reverse or split a line, so every clipped
            # part is re-oriented to run the same way as the (flow-oriented) original:
            # its start must lie before its end along the original line.
            con.sql(f"""CREATE TABLE lake.{table} AS
                WITH nm AS (SELECT {nm} AS g),
                     c AS (SELECT l.*, ST_GeomFromGeoJSON(gj) AS o,
                                  ST_SimplifyPreserveTopology(ST_Intersection(ST_GeomFromGeoJSON(gj), nm.g), 0.0003) AS clipped
                           FROM _l l, nm WHERE ST_Intersects(ST_GeomFromGeoJSON(gj), nm.g)),
                     parts AS (SELECT c.* EXCLUDE (clipped), unnest(ST_Dump(clipped)).geom AS part FROM c),
                     fixed AS (SELECT * EXCLUDE (part),
                                      CASE WHEN ST_LineLocatePoint(o, ST_StartPoint(part)) > ST_LineLocatePoint(o, ST_EndPoint(part))
                                           THEN ST_Reverse(part) ELSE part END AS part
                               FROM parts WHERE ST_GeometryType(part) = 'LINESTRING' AND NOT ST_IsEmpty(part)),
                     g AS (SELECT osm_id, any_value(name) AS name, any_value(operator) AS operator,
                                  any_value(kind) AS kind, any_value(voltage_kv) AS voltage_kv, any_value(circuits) AS circuits,
                                  any_value(flow_basis) AS flow_basis, any_value(gen_km) AS gen_km,
                                  any_value(line_class) AS line_class, any_value(power) AS power,
                                  CASE WHEN count(*) = 1 THEN any_value(part) ELSE ST_Collect(list(part)) END AS geom
                           FROM fixed GROUP BY osm_id)
                SELECT osm_id, name, operator, {extra}
                       round(ST_Length_Spheroid(geom) / 1000, 2) AS length_km,
                       ST_AsGeoJSON(geom) AS geojson
                FROM g""")
            con.sql("DROP TABLE _l")
        loaded.append(table)
    return loaded


def connect(fresh: bool) -> duckdb.DuckDBPyConnection:
    if fresh:
        if CATALOG.exists():
            CATALOG.unlink()
        if LAKE.exists():
            shutil.rmtree(LAKE)
    DB.mkdir(exist_ok=True)
    con = duckdb.connect()
    for ext in ("ducklake", "sqlite", "spatial"):
        con.sql(f"INSTALL {ext}; LOAD {ext};")
    con.sql("SET geometry_always_xy = true")  # GeoJSON is lon/lat
    con.sql(f"ATTACH 'ducklake:sqlite:{CATALOG}' AS lake (DATA_PATH '{LAKE}/')")
    return con


def load(con):
    fac = rows(ROOT / "data" / "nm_data_centers.csv")
    con.sql("""CREATE TABLE lake.facilities (
        id VARCHAR, name VARCHAR, short_name VARCHAR, operator VARCHAR, city VARCHAR,
        county VARCHAR, lat DOUBLE, lon DOUBLE, status VARCHAR, power_mw DOUBLE,
        power_basis VARCHAR, sqft DOUBLE, tier INTEGER, tier_label VARCHAR, family VARCHAR,
        tier_rationale VARCHAR, notes VARCHAR, source_urls VARCHAR)""")
    con.executemany("INSERT INTO lake.facilities VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)", [
        [slug(r["name"]), r["name"], r["short_name"], r["operator"], r["city"], r["county"],
         num(r["lat"]), num(r["lon"]), r["status"], num(r["power_mw"]), r["power_basis"] or None,
         num(r["sqft"]), int(r["tier"]), TIERS[int(r["tier"])][0], TIERS[int(r["tier"])][1],
         r["tier_rationale"], r["notes"] or None, r["source_urls"]] for r in fac])

    # Best-guess estimates for facilities that publish no MW (data/seed/power_estimates.csv).
    # Kept in separate est_* columns: published power_mw is never overwritten, and the report's
    # threshold tables use published figures only. The web map can size icons by estimates.
    for col, typ in [("est_mw", "DOUBLE"), ("est_low", "DOUBLE"), ("est_high", "DOUBLE"), ("est_method", "VARCHAR"),
                     ("est_confidence", "VARCHAR"), ("est_basis", "VARCHAR"), ("est_sources", "VARCHAR")]:
        con.sql(f"ALTER TABLE lake.facilities ADD COLUMN {col} {typ}")
    for e in rows(ROOT / "data" / "seed" / "power_estimates.csv"):
        n = scalar(con, f"SELECT count(*) FROM lake.facilities WHERE short_name = '{e['short_name'].replace(chr(39), chr(39) * 2)}'")
        if n != 1:
            raise SystemExit(f"power_estimates.csv: unknown short_name {e['short_name']!r}")
        con.execute("""UPDATE lake.facilities SET est_mw = ?, est_low = ?, est_high = ?, est_method = ?,
                       est_confidence = ?, est_basis = ?, est_sources = ? WHERE short_name = ?""",
                    [num(e["est_mw"]), num(e["est_low"]), num(e["est_high"]), e["method"], e["confidence"],
                     e["basis"], e["source_urls"], e["short_name"]])

    con.sql("CREATE TABLE lake.tiers (tier INTEGER, tier_label VARCHAR, family VARCHAR)")
    con.executemany("INSERT INTO lake.tiers VALUES (?,?,?)", [[k, *v] for k, v in TIERS.items()])

    lm = rows(ROOT / "data" / "seed" / "local_measures.csv")
    con.sql("""CREATE TABLE lake.local_measures (jurisdiction VARCHAR, jurisdiction_type VARCHAR,
        county_fips VARCHAR, measure VARCHAR, instrument VARCHAR, status VARCHAR, adopted VARCHAR,
        duration VARCHAR, threshold VARCHAR, scope_notes VARCHAR, source_urls VARCHAR)""")
    con.executemany("INSERT INTO lake.local_measures VALUES (?,?,?,?,?,?,?,?,?,?,?)",
                    [list(r.values()) for r in lm])

    shp = ROOT / "data" / "raw" / "census" / "cb_2024_us_county_20m.zip"
    con.sql(f"""CREATE TABLE lake.counties AS
        SELECT GEOID AS county_fips, NAME AS county,
               ST_AsGeoJSON(geom) AS geojson,
               ST_Y(ST_Centroid(geom)) AS lat, ST_X(ST_Centroid(geom)) AS lon
        FROM ST_Read('/vsizip/{shp}/cb_2024_us_county_20m.shp')
        WHERE STATEFP = '35' ORDER BY GEOID""")

    # Albuquerque city limits (US Census cartographic boundary, place GEOID 3502000): the area
    # R-26-91 would govern. facilities.in_abq flags inventory points inside it; facility
    # coordinates are approximate, so the flag is indicative near the boundary.
    plc = ROOT / "data" / "raw" / "census" / "cb_2024_35_place_500k.zip"
    con.sql(f"""CREATE TABLE lake.city_limits AS
        SELECT GEOID AS place_geoid, NAMELSAD AS name, 'R-26-91 (pending)' AS measure,
               round(ALAND / 2589988.11, 1) AS land_sq_mi,
               ST_AsGeoJSON(geom) AS geojson,
               ST_YMin(geom) AS south, ST_XMin(geom) AS west, ST_YMax(geom) AS north, ST_XMax(geom) AS east
        FROM ST_Read('/vsizip/{plc}/cb_2024_35_place_500k.shp') WHERE GEOID = '3502000'""")
    con.sql("ALTER TABLE lake.facilities ADD COLUMN in_abq BOOLEAN")
    con.sql("""UPDATE lake.facilities SET in_abq = ST_Contains(
                 (SELECT ST_GeomFromGeoJSON(geojson) FROM lake.city_limits), ST_Point(lon, lat))""")

    osm = json.loads((ROOT / "data" / "raw" / "osm_nm.geojson").read_text())
    con.sql("""CREATE TABLE lake.osm_features (osm_id VARCHAR, name VARCHAR, operator VARCHAR,
        city VARCHAR, lat DOUBLE, lon DOUBLE, tags_json VARCHAR)""")
    con.executemany("INSERT INTO lake.osm_features VALUES (?,?,?,?,?,?,?)", [
        [f["properties"]["osm_id"], f["properties"].get("name"), f["properties"].get("operator"),
         f["properties"].get("addr:city"), f["geometry"]["coordinates"][1], f["geometry"]["coordinates"][0],
         json.dumps(f["properties"], ensure_ascii=False)] for f in osm["features"]])

    con.sql("CREATE TABLE lake.grid_context (metric VARCHAR, value DOUBLE, unit VARCHAR, year VARCHAR, source_url VARCHAR)")
    con.executemany("INSERT INTO lake.grid_context VALUES (?,?,?,?,?)", GRID)
    wc = rows(ROOT / "data" / "water_comparison.csv")
    con.sql("""CREATE TABLE lake.water_comparison (user_name VARCHAR, short VARCHAR, category VARCHAR,
        scope VARCHAR, measure VARCHAR, acre_feet DOUBLE, land_acres DOUBLE, basis VARCHAR, source_url VARCHAR)""")
    con.executemany("INSERT INTO lake.water_comparison VALUES (?,?,?,?,?,?,?,?,?)", [
        [r["user"], r["short"], r["group"], r["scope"], r["measure"], num(r["acre_feet"]),
         num(r["land_acres"]), r["basis"], r["source_url"]] for r in wc])
    con.sql("ALTER TABLE lake.facilities ADD COLUMN water_af DOUBLE")
    con.sql("ALTER TABLE lake.facilities ADD COLUMN water_basis VARCHAR")
    for fid, short in FACILITY_WATER.items():
        con.execute("""UPDATE lake.facilities SET water_af = w.acre_feet, water_basis = w.measure || ': ' || w.basis
                       FROM lake.water_comparison w WHERE w.short = ? AND facilities.id = ?""", [short, fid])
    con.sql("CREATE TABLE lake.thresholds (label VARCHAR, mw DOUBLE, precedent VARCHAR, source_url VARCHAR)")
    con.executemany("INSERT INTO lake.thresholds VALUES (?,?,?,?)", THRESHOLDS)
    TABLES.extend(load_infra(con))


def qa(con):
    errs = []
    if scalar(con, "SELECT count(*) - count(DISTINCT id) FROM lake.facilities"):
        errs.append("duplicate facility ids")
    n = scalar(con, "SELECT count(*) FROM lake.facilities WHERE power_mw IS NOT NULL AND (source_urls = '' OR power_basis IS NULL)")
    if n:
        errs.append(f"{n} power figures without source/basis")
    n = scalar(con, "SELECT count(*) FROM lake.facilities WHERE lat NOT BETWEEN 31.3 AND 37.1 OR lon NOT BETWEEN -109.1 AND -103.0")
    if n:
        errs.append(f"{n} facilities outside the NM bounding box")
    n = scalar(con, "SELECT count(*) FROM lake.facilities WHERE est_mw IS NOT NULL AND power_mw IS NOT NULL")
    if n:
        errs.append(f"{n} facilities have both a published MW and an estimate")
    n = scalar(con, "SELECT count(*) FROM lake.facilities WHERE est_mw IS NOT NULL AND (coalesce(est_basis, '') = '' OR coalesce(est_sources, '') = '')")
    if n:
        errs.append(f"{n} estimates without basis/sources")
    if scalar(con, "SELECT count(*) FROM lake.city_limits") != 1:
        errs.append("Albuquerque city limits missing")
    if scalar(con, "SELECT count(*) FROM lake.counties") != 33:
        errs.append("expected 33 NM counties")
    n = scalar(con, "SELECT count(*) FROM lake.local_measures m LEFT JOIN lake.counties c USING (county_fips) WHERE c.county_fips IS NULL")
    if n:
        errs.append(f"{n} local measures with unknown county_fips")
    if errs:
        raise SystemExit("QA failed: " + "; ".join(errs))


def write_points(con, sql, name):
    rel = con.sql(sql)
    cols = [d[0] for d in rel.description]
    fs = []
    for r in rel.fetchall():
        p = dict(zip(cols, r))
        lat, lon = p.pop("lat"), p.pop("lon")
        fs.append({"type": "Feature", "geometry": {"type": "Point", "coordinates": [lon, lat]},
                   "properties": {k: v for k, v in p.items() if v is not None}})
    (OUT / name).write_text(json.dumps({"type": "FeatureCollection",
        "attribution": "(c) OpenStreetMap contributors, ODbL", "features": fs}, separators=(",", ":"), ensure_ascii=False))


def export(con):
    if PQ.exists():
        shutil.rmtree(PQ)
    PQ.mkdir(parents=True)
    manifest = {"title": "New Mexico data centers: typology inventory", "data_as_of": "2026-12-06",
                "built": date.today().isoformat(),
                "license": "CC BY 4.0 (curated inventory); ODbL, (c) OpenStreetMap contributors (osm_features, infra_*); public domain (counties, city_limits; US Census)",
                "tables": []}
    for t in TABLES:
        p = PQ / f"{t}.parquet"
        con.sql(f"COPY (SELECT * FROM lake.{t} ORDER BY ALL) TO '{p}' (FORMAT parquet, COMPRESSION zstd)")
        manifest["tables"].append({"table": t, "rows": scalar(con, f"SELECT count(*) FROM lake.{t}"),
                                   "file": f"parquet/{t}.parquet",
                                   "sha256": hashlib.sha256(p.read_bytes()).hexdigest()})
    # single-file DuckDB database
    dbf = OUT / "nm_data_centers.duckdb"
    if dbf.exists():
        dbf.unlink()
    con.sql(f"ATTACH '{dbf}' AS single (STORAGE_VERSION 'v1.2.0')")
    for t in TABLES:
        con.sql(f"CREATE TABLE single.{t} AS SELECT * FROM lake.{t} ORDER BY ALL")
    con.sql("DETACH single")
    manifest["duckdb"] = {"file": "nm_data_centers.duckdb", "sha256": hashlib.sha256(dbf.read_bytes()).hexdigest()}

    # GeoJSON fallbacks
    fac = con.sql("SELECT * FROM lake.facilities ORDER BY power_mw DESC NULLS LAST, name").fetchall()
    cols = [d[0] for d in con.sql("SELECT * FROM lake.facilities LIMIT 0").description]
    feats = []
    for r in fac:
        p = dict(zip(cols, r))
        feats.append({"type": "Feature", "geometry": {"type": "Point", "coordinates": [p["lon"], p["lat"]]},
                      "properties": {k: v for k, v in p.items() if k not in ("lat", "lon")}})
    (OUT / "facilities.geojson").write_text(json.dumps({"type": "FeatureCollection", "features": feats}, ensure_ascii=False))
    cty = con.sql("""SELECT c.county_fips, c.county, c.geojson,
                            m.jurisdiction, m.status AS measure_status, m.threshold, m.duration, m.adopted
                     FROM lake.counties c
                     LEFT JOIN lake.local_measures m ON m.county_fips = c.county_fips AND m.jurisdiction_type = 'county'
                     ORDER BY c.county_fips""").fetchall()
    cfeats = [{"type": "Feature", "geometry": json.loads(g),
               "properties": {"county_fips": f, "county": n, "measure_status": s or "None reported",
                              "threshold": th, "duration": du, "adopted": ad}}
              for f, n, g, j, s, th, du, ad in cty]
    (OUT / "counties.geojson").write_text(json.dumps({"type": "FeatureCollection", "features": cfeats}))
    name, measure, sq_mi, g, s, w, n_, e = con.sql("SELECT name, measure, land_sq_mi, geojson, south, west, north, east FROM lake.city_limits").fetchall()[0]
    lx, ly = con.sql("""SELECT ST_X(p), ST_Y(p) FROM (
        SELECT ST_PointOnSurface(d.geom) AS p, ST_Area(d.geom) AS a
        FROM (SELECT unnest(ST_Dump(ST_GeomFromGeoJSON(geojson))) AS d FROM lake.city_limits) ORDER BY a DESC LIMIT 1)""").fetchall()[0]
    (OUT / "abq_city_limits.geojson").write_text(json.dumps({"type": "FeatureCollection", "bbox": [w, s, e, n_],
        "label_point": [round(lx, 5), round(ly, 5)],
        "attribution": "US Census Bureau, 2024 cartographic boundary (public domain)",
        "features": [{"type": "Feature", "geometry": json.loads(g),
                      "properties": {"name": name, "measure": measure, "land_sq_mi": sq_mi}}]}, separators=(",", ":")))
    write_points(con, "SELECT osm_id, name, operator, lat, lon FROM lake.osm_features", "osm_datacenters.geojson")
    for t in [x for x in TABLES if x.startswith("infra_")]:
        cols = [d[0] for d in con.sql(f"SELECT * FROM lake.{t} LIMIT 0").description]
        if "geojson" in cols:
            props = [c for c in cols if c != "geojson"]
            fs = [{"type": "Feature", "geometry": json.loads(r[-1]), "properties": dict(zip(props, r[:-1]))}
                  for r in con.sql(f"SELECT {', '.join(props)}, geojson FROM lake.{t}").fetchall()]
            (OUT / f"{t}.geojson").write_text(json.dumps({"type": "FeatureCollection",
                "attribution": "(c) OpenStreetMap contributors, ODbL", "features": fs}, separators=(",", ":")))
        else:
            write_points(con, f"SELECT * FROM lake.{t}", f"{t}.geojson")
    (OUT / "manifest.json").write_text(json.dumps(manifest, indent=1, ensure_ascii=False))
    print(json.dumps([(t["table"], t["rows"]) for t in manifest["tables"]]))


def main():
    con = connect(fresh=True)
    con.sql("BEGIN TRANSACTION")
    load(con)
    qa(con)
    con.sql("COMMIT")
    export(con)
    snaps = scalar(con, "SELECT count(*) FROM ducklake_snapshots('lake')")
    print(f"DuckLake: {CATALOG.relative_to(ROOT)} ({snaps} snapshots); exports in {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
