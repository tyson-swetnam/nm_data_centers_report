# New Mexico Data Centers: A Typology for Policymakers

This report and dataset cover New Mexico's existing and proposed data centers. They were prepared while Albuquerque considers a data center moratorium (R-26-91) and state lawmakers draft "ground rules" for the 2027 session.

The report separates five kinds of facility that are often grouped under the one term "data center":

| Tier | Type | NM examples |
|---|---|---|
| T1 | Hyperscale / AI campus (100 MW to multi-GW) | Project Jupiter, Meta Los Lunas, Google Project Rancho |
| T2 | Commercial colocation & enterprise | Csquare ABQ1, Connect Albuquerque, Molina |
| T3 | Telecom, carrier hotel & network edge | 505 Marquette (H5), Oso Grande, Lumen |
| T4 | DOE / NNSA national laboratory HPC | LANL Strategic Computing Complex, Sandia |
| T5 | Academic & government IT / HPC | UNM CARC, NMSU, NM Tech, State of NM |

It then shows which facilities each definitional threshold (1 to 100 MW, plus carve-outs) would catch. It makes no recommendation.

- **Report:** [REPORT.md](REPORT.md) · **website:** https://tyson-swetnam.github.io/nm_data_centers_report/
- **Agricultural water context:** [AGRICULTURE_WATER.md](AGRICULTURE_WATER.md)
- **Web map:** https://tyson-swetnam.github.io/nm_data_centers_report/map/

## Web map

`docs/map/` is a static site with no build step. It uses MapLibre GL, the OpenFreeMap basemap and DuckDB-Wasm. The design draws on [yesid-dev/transit](https://github.com/yesid-dev/transit) (filters kept in the URL, details side panel, in-view list, SQL explorer), without its Cloudflare Workers backend:

- **Power estimates:** where no MW figure is published, icons are sized by a sourced best-guess estimate (`data/seed/power_estimates.csv`) and carry a ≈ badge. The report's threshold tables use published figures only.
- **Facilities by tier:** a distinct icon silhouette for each tier (hexagon T1, rounded square T2, diamond T3, octagon T4, circle T5) with a server-rack glyph, drawn at 4× resolution so it stays sharp when enlarged; a dashed outline marks facilities not yet operating. A toggle sizes the icons by published **power (MW)** or **water (AF/yr)**, and each record lists its sources.
- **County and city measures:** moratoria, conditions and pending resolutions
- **Energy and telecom infrastructure from OpenStreetMap,** the data [OpenInfraMap](https://openinframap.org) renders:
  - **Transmission lines (69 kV and above):** colored by voltage, with animated dashes showing the *inferred* direction from generation toward load. `build_lake.py` estimates the direction by running a shortest-path search outward from mapped power plants through the line network. It is illustrative, not metered flow.
  - **Local power lines below 69 kV:** sub-transmission, distribution (`power=minor_line`), underground cables and lines with no voltage tag, drawn as OpenInfraMap does from zoom 7–9. OSM coverage of distribution lines is incomplete.
  - **Power plants:** icons by fuel source, sized by output.
  - **Substations:** icons by type (transmission, generation, distribution, industrial, switching).
  - **Pipelines and telecom.**
- **Threshold explorer:** a MW slider and carve-outs show which facilities a size-based definition would catch, and which can't be tested because they publish no MW figure
- **SQL tab:** query every table in the browser with DuckDB-Wasm over HTTP range requests

## Data architecture

```
data/nm_data_centers.csv  ─┐
data/seed/*.csv            │  scripts/build_lake.py       ┌─ docs/map/data/parquet/*.parquet
data/raw/census (counties) ├─────────────────────────────►├─ docs/map/data/nm_data_centers.duckdb
data/raw/osm_*.geojson    ─┘  DuckLake store of record    └─ docs/map/data/*.geojson (first paint)
                              db/nm_dc_catalog.sqlite + db/lake/
                                        │
                                        │ scripts/publish_to_mesa.py (gocmd sync + MESA AVUs)
                                        ▼
                     CyVerse Data Store: /iplant/home/tswetnam/nm-data-centers
```

- **Store of record:** a [DuckLake](https://ducklake.select) built with DuckDB. Its SQLite catalog and Parquet data files stay local (gitignored) and are published to the CyVerse Data Store as a MESA project.
- **Serving:** GitHub Pages serves the Parquet files and a single-file DuckDB database to the map. The same files are mirrored on CyVerse at `https://data.cyverse.org/dav-anon/iplant/home/tswetnam/nm-data-centers/data/`. Add `?data=cyverse` to the map URL to read them from there.
- **From any DuckDB client:**
  ```sql
  INSTALL httpfs; LOAD httpfs;
  ATTACH 'https://tyson-swetnam.github.io/nm_data_centers_report/map/data/nm_data_centers.duckdb' AS nmdc (READ_ONLY);
  SELECT tier_label, count(*), sum(power_mw) FROM nmdc.facilities GROUP BY ALL;
  ```

## Rebuild

```bash
python3 -I scripts/fetch_osm.py                     # OSM data-center features
python3 -I scripts/fetch_osm_infra.py               # OSM power/pipeline/telecom (OpenInfraMap data)
uv run --with duckdb==2.0.0 python scripts/build_lake.py
uv run --with matplotlib --with markdown python scripts/build.py   # report tables, figures, docs/index.html
python3 scripts/publish_to_mesa.py --dry-run        # then without --dry-run to upload
```

Every `power_mw` value needs a source URL and a stated basis (IT load, utility service, onsite generation, MVA rating). `build.py` and `build_lake.py` both enforce this.

## Fact-check

Every factual statement was checked against public sources to a newspaper standard. The log, corrections, items flagged for removal and the full claims ledger are in [`FACTCHECK.md`](FACTCHECK.md).

## Disclaimer

This information is based on publicly available data and news reporting. The views represented are those of the author, Tyson Swetnam, and not those of the University of New Mexico or its Board of Regents. This website is intended to be informational only.

## Licenses

See [LICENSE](LICENSE). Text, figures and the curated inventory are CC BY 4.0, and the code is MIT. OpenStreetMap-derived data are © OpenStreetMap contributors (ODbL), and county boundaries come from the US Census Bureau (public domain). Statewide figures from the US Data Center Map (dcmap.us) are quoted with attribution; none of its data is redistributed here.
