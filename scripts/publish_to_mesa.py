#!/usr/bin/env python3
"""Publish the web-map database to its MESA project on the CyVerse Data Store.

Adapted from tyson-swetnam/geri-kmap scripts/publish_to_mesa.py.

Target collection: /iplant/home/tswetnam/nm-data-centers
    data/manifest.json, data/parquet/*.parquet, data/*.geojson,
    data/nm_data_centers.duckdb           <- what the web map reads
    lake/nm_dc_catalog.sqlite, lake/data/ <- the DuckLake store of record
    PUBLISH.json                          <- git commit, timestamp, sha256 of every file
    README.md, LICENSE

Steps
1. Preflight: docs/map/data/manifest.json exists and every listed Parquet file
   matches its sha256 (that is, build_lake.py ran and nothing changed since).
2. Stage everything into .mesa_publish/ (gitignored, so no .git metadata is uploaded).
3. Upload with `gocmd sync .mesa_publish i:<dest> --no_root`. The sync is
   differential, so re-running it is idempotent.
4. Write .mesa_publish_avus.json: the AVU set an operator (or Claude, through
   mesa-mcp ds_add_avus) applies to the collection root. mesa-mcp mirrors AVU
   writes into the project's .mesa/ducklake/ history. Before the first publish
   on a machine, run mesa_ducklake_init_project once.
   iRODS adds AVUs and never replaces them, so delete old nmdc.publish.* values first.

Usage:
    python scripts/publish_to_mesa.py --dry-run
    python scripts/publish_to_mesa.py
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "docs" / "map" / "data"
DB = ROOT / "db"
STAGE = ROOT / ".mesa_publish"
DEST = "/iplant/home/tswetnam/nm-data-centers"
GOCMD = shutil.which("gocmd") or str(Path.home() / ".local/bin/gocmd")


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def git(*a: str) -> str:
    try:
        return subprocess.run(["git", *a], cwd=ROOT, check=True, capture_output=True, text=True).stdout.strip()
    except Exception:
        return "unknown"


def preflight() -> dict:
    mf = DATA / "manifest.json"
    if not mf.exists():
        raise SystemExit("run scripts/build_lake.py first (no docs/map/data/manifest.json)")
    manifest = json.loads(mf.read_text())
    bad = [t["table"] for t in manifest["tables"] if sha(DATA / t["file"]) != t["sha256"]]
    if bad:
        raise SystemExit(f"parquet changed since build_lake.py ran: {bad}")
    if not (DB / "nm_dc_catalog.sqlite").exists():
        raise SystemExit("DuckLake catalog missing: db/nm_dc_catalog.sqlite")
    return manifest


def stage(manifest: dict) -> dict:
    if STAGE.exists():
        shutil.rmtree(STAGE)
    shutil.copytree(DATA, STAGE / "data")
    (STAGE / "lake").mkdir()
    shutil.copy2(DB / "nm_dc_catalog.sqlite", STAGE / "lake" / "nm_dc_catalog.sqlite")
    shutil.copytree(DB / "lake", STAGE / "lake" / "data")
    for f in ("README.md", "LICENSE"):
        if (ROOT / f).exists():
            shutil.copy2(ROOT / f, STAGE / f)
    files = {str(p.relative_to(STAGE)): {"bytes": p.stat().st_size, "sha256": sha(p)}
             for p in sorted(STAGE.rglob("*")) if p.is_file()}
    pub = {"collection": DEST, "git_commit": git("rev-parse", "HEAD"),
           "timestamp_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
           "tables": len(manifest["tables"]), "data_as_of": manifest.get("data_as_of"),
           "public_url": "https://data.cyverse.org/dav-anon" + DEST + "/", "files": files}
    (STAGE / "PUBLISH.json").write_text(json.dumps(pub, indent=1))
    return pub


def avu_plan(pub: dict) -> None:
    plan = {"note": "Apply with ONE ds_add_avus call on the target. Delete old nmdc.publish.* values first.",
            "target": DEST,
            "avus": [
                {"attribute": "nmdc.publish.commit", "value": pub["git_commit"]},
                {"attribute": "nmdc.publish.timestamp", "value": pub["timestamp_utc"]},
                {"attribute": "nmdc.publish.tables", "value": str(pub["tables"])},
                {"attribute": "nmdc.publish.data_as_of", "value": str(pub["data_as_of"])},
                {"attribute": "nmdc.publish.publish_sha256", "value": sha(STAGE / "PUBLISH.json")},
                {"attribute": "nmdc.source", "value": "https://github.com/tyson-swetnam/nm_data_centers_report"},
            ]}
    (ROOT / ".mesa_publish_avus.json").write_text(json.dumps(plan, indent=1))


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    pub = stage(preflight())
    avu_plan(pub)
    print(f"staged {len(pub['files'])} files ({sum(f['bytes'] for f in pub['files'].values()) / 1e6:.1f} MB) in .mesa_publish/")
    if args.dry_run:
        return
    subprocess.run([GOCMD, "sync", str(STAGE), f"i:{DEST}", "--no_root", "--diff"], check=True)  # --diff: compare by hash
    print(f"uploaded to {DEST}; apply .mesa_publish_avus.json with mesa-mcp ds_add_avus")


if __name__ == "__main__":
    main()
