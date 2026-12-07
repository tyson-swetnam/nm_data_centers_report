"""Build all derived outputs from the curated inventory.

Inputs
  data/nm_data_centers.csv   curated inventory (one row per facility/project)
  REPORT.md                  report text (Markdown)

Outputs
  data/nm_data_centers.geojson
  data/tier_summary.csv
  figures/*.png              static figures used by REPORT.md
  docs/index.html            GitHub Pages site (report + interactive map + charts)

Run:  uv run --with matplotlib --with markdown python scripts/build.py
"""
from __future__ import annotations

import csv
import html
import json
import math
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
FIG = ROOT / "figures"
DOCS = ROOT / "docs"

# Five tiers, grouped into three color families (validated palette: the
# three-slot set passes all-pairs CVD checks in light and dark mode, so the map
# and charts never depend on telling five hues apart).
TIERS = {
    1: ("Hyperscale / AI campus", "hyperscale"),
    2: ("Commercial colocation & enterprise", "commercial"),
    3: ("Telecom, carrier hotel & network edge", "commercial"),
    4: ("DOE / NNSA national laboratory HPC", "public"),
    5: ("Academic & government IT / HPC", "public"),
}
FAMILY = {
    "hyperscale": {"label": "Hyperscale / AI (Tier 1)", "light": "#f47230", "dark": "#e76624"},
    "commercial": {"label": "Commercial & telecom (Tiers 2–3)", "light": "#257de0", "dark": "#338ced"},
    "public": {"label": "Public-mission: labs, universities, government (Tiers 4–5)", "light": "#00b894", "dark": "#00a888"},
}
# Site tabs: (slug, label, markdown file, short label for phones)
TABS = [
    ("report", "Data center typology report", "REPORT.md", "Report"),
    ("water", "Water: data centers vs. agriculture", "AGRICULTURE_WATER.md", "Water"),
]
STATUS_ORDER = ["Operational", "Under construction", "Planned", "Paused", "Inactive"]


def load() -> list[dict]:
    rows = []
    with open(DATA / "nm_data_centers.csv", newline="") as f:
        for r in csv.DictReader(f):
            r["tier"] = int(r["tier"])
            r["power_mw"] = float(r["power_mw"]) if r["power_mw"].strip() else None
            r["lat"] = float(r["lat"]) if r["lat"].strip() else None
            r["lon"] = float(r["lon"]) if r["lon"].strip() else None
            rows.append(r)
    return rows


def validate(rows: list[dict]) -> None:
    errs = []
    for r in rows:
        if r["tier"] not in TIERS:
            errs.append(f"{r['name']}: bad tier {r['tier']}")
        if r["status"] not in STATUS_ORDER:
            errs.append(f"{r['name']}: bad status {r['status']}")
        if r["power_mw"] is not None and not r["source_urls"].strip():
            errs.append(f"{r['name']}: power_mw without source")
        if r["power_mw"] is not None and not r["power_basis"].strip():
            errs.append(f"{r['name']}: power_mw without power_basis")
    if errs:
        sys.exit("validation failed:\n  " + "\n  ".join(errs))


def summarize(rows: list[dict]) -> list[dict]:
    out = []
    for t, (label, fam) in TIERS.items():
        tr = [r for r in rows if r["tier"] == t]
        op = [r for r in tr if r["status"] == "Operational"]
        pipe = [r for r in tr if r["status"] in ("Under construction", "Planned", "Paused")]
        out.append({
            "tier": t, "tier_label": label, "family": fam,
            "facilities": len(tr),
            "operational": len(op),
            "pipeline": len(pipe),
            "with_published_mw": sum(r["power_mw"] is not None for r in tr),
            "operational_mw": round(sum(r["power_mw"] or 0 for r in op), 1),
            "pipeline_mw": round(sum(r["power_mw"] or 0 for r in pipe), 1),
            "max_mw": max((r["power_mw"] or 0 for r in tr), default=0),
        })
    return out


def write_geojson(rows):
    feats = [{
        "type": "Feature",
        "geometry": {"type": "Point", "coordinates": [r["lon"], r["lat"]]},
        "properties": {k: v for k, v in r.items() if k not in ("lat", "lon")},
    } for r in rows if r["lat"] is not None]
    (DATA / "nm_data_centers.geojson").write_text(json.dumps(
        {"type": "FeatureCollection", "features": feats}, indent=1))


def write_summary(summary):
    with open(DATA / "tier_summary.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(summary[0]))
        w.writeheader()
        w.writerows(summary)


# ---------------------------------------------------------------- figures
def figures(rows, summary):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    FIG.mkdir(exist_ok=True)
    plt.rcParams.update({
        "font.family": "sans-serif", "font.size": 10,
        "axes.spines.top": False, "axes.spines.right": False,
        "axes.edgecolor": "#999999", "axes.labelcolor": "#191919",
        "xtick.color": "#666666", "ytick.color": "#191919",
    })

    # Fig 1: every facility with a published figure, log scale, colored by family
    pr = sorted([r for r in rows if r["power_mw"]], key=lambda r: r["power_mw"])
    fig, ax = plt.subplots(figsize=(9, 0.32 * len(pr) + 1.4))
    y = range(len(pr))
    cols = [FAMILY[TIERS[r["tier"]][1]]["light"] for r in pr]
    hatches = ["" if r["status"] == "Operational" else "////" for r in pr]
    bars = ax.barh(list(y), [r["power_mw"] for r in pr], color=cols, height=0.7,
                   edgecolor="white", linewidth=1)
    for b, h, r in zip(bars, hatches, pr):
        if h:
            b.set_hatch(h)
            b.set_alpha(0.75)
        ax.text(b.get_width() * 1.08, b.get_y() + b.get_height() / 2,
                f"{r['power_mw']:,.0f} MW · {r['status'].lower()}", va="center",
                fontsize=8, color="#666666")
    ax.set_yticks(list(y))
    ax.set_yticklabels([f"{r['short_name']} (T{r['tier']})" for r in pr], fontsize=8.5)
    ax.set_xscale("log")
    ax.set_xlim(0.5, max(r["power_mw"] for r in pr) * 8)
    ax.set_xlabel("Published power, MW (log scale; basis varies — see table)")
    ax.grid(axis="x", color="#e5e5e5", linewidth=0.6)
    ax.set_axisbelow(True)
    for xv, lab in [(100, "100 MW"), (1000, "1 GW")]:
        ax.axvline(xv, color="#999999", linestyle=":", linewidth=1)
    from matplotlib.patches import Patch
    handles = [Patch(color=v["light"], label=v["label"]) for v in FAMILY.values()]
    handles.append(Patch(facecolor="white", edgecolor="#666666", hatch="////",
                         label="Not yet operational (planned / under construction / paused)"))
    ax.legend(handles=handles, loc="lower right", fontsize=8, frameon=False)
    ax.set_title("New Mexico data centers by published power", loc="left",
                 fontsize=12, color="#191919", pad=10)
    fig.tight_layout()
    fig.savefig(FIG / "fig1_power_by_facility.png", dpi=200)
    plt.close(fig)

    # Fig 2: total MW by tier, operational vs pipeline (linear: the point is scale)
    fig, ax = plt.subplots(figsize=(9, 3.4))
    labels = [f"T{s['tier']}  {s['tier_label']}" for s in summary][::-1]
    op = [s["operational_mw"] for s in summary][::-1]
    pipe = [s["pipeline_mw"] for s in summary][::-1]
    cols = [FAMILY[s["family"]]["light"] for s in summary][::-1]
    ax.barh(labels, op, color=cols, height=0.6, edgecolor="white", linewidth=2)
    ax.barh(labels, pipe, left=op, color=cols, height=0.6, edgecolor="white",
            linewidth=2, hatch="////", alpha=0.6)
    for i, (o, p) in enumerate(zip(op, pipe)):
        ax.text(o + p + max(op + pipe) * 0.01, i,
                f"{o:,.0f} MW operating + {p:,.0f} MW proposed", va="center",
                fontsize=8, color="#666666")
    ax.set_xlabel("Sum of published power figures, MW (facilities without a published figure count as 0)")
    ax.grid(axis="x", color="#e5e5e5", linewidth=0.6)
    ax.set_axisbelow(True)
    ax.set_xlim(0, (max(o + p for o, p in zip(op, pipe))) * 1.45)
    ax.set_title("Published power by tier: operating (solid) vs proposed (hatched)",
                 loc="left", fontsize=12, color="#191919", pad=10)
    fig.tight_layout()
    fig.savefig(FIG / "fig2_power_by_tier.png", dpi=200)
    plt.close(fig)

    # Fig 3: static map (lon/lat scatter on NM outline approximated by bbox)
    fig, ax = plt.subplots(figsize=(6.4, 7))
    nm = [(-109.05, 31.33), (-108.21, 31.33), (-108.21, 31.78), (-106.53, 31.78),
          (-106.62, 32.0), (-103.06, 32.0), (-103.0, 37.0), (-109.05, 37.0), (-109.05, 31.33)]
    ax.plot(*zip(*nm), color="#999999", linewidth=1)
    for fam, spec in FAMILY.items():
        pts = [r for r in rows if r["lat"] and TIERS[r["tier"]][1] == fam]
        sizes = [30 + 18 * math.sqrt(r["power_mw"] or 1) for r in pts]
        ax.scatter([r["lon"] for r in pts], [r["lat"] for r in pts], s=sizes,
                   color=spec["light"], alpha=0.8, edgecolor="white", linewidth=1.5,
                   label=spec["label"], zorder=3)
    for city, (lo, la) in {"Albuquerque": (-106.65, 35.08), "Santa Fe": (-105.94, 35.69),
                           "Las Cruces": (-106.78, 32.32), "Roswell": (-104.52, 33.39),
                           "Hobbs": (-103.14, 32.70), "Los Alamos": (-106.30, 35.88),
                           "Farmington": (-108.21, 36.73), "Raton": (-104.44, 36.90)}.items():
        ax.text(lo + 0.08, la + 0.06, city, fontsize=7.5, color="#666666", zorder=4)
    ax.set_aspect(1 / math.cos(math.radians(34.4)))
    ax.set_xticks([]); ax.set_yticks([])
    for s in ax.spines.values():
        s.set_visible(False)
    ax.legend(loc="lower left", fontsize=7.5, frameon=False, bbox_to_anchor=(0, -0.12))
    ax.set_title("Location by tier family (circle area ∝ published MW)", loc="left",
                 fontsize=11, color="#191919")
    fig.tight_layout()
    fig.savefig(FIG / "fig3_map.png", dpi=200)
    plt.close(fig)


# ---------------------------------------------------------------- site
def load_estimates():
    """Best-guess MW for facilities with no published figure (map display only)."""
    out = {}
    f = DATA / "seed" / "power_estimates.csv"
    for e in csv.DictReader(open(f, newline="")) if f.exists() else []:
        out[e["short_name"]] = {"est_mw": float(e["est_mw"]), "est_low": float(e["est_low"] or e["est_mw"]),
                                "est_high": float(e["est_high"] or e["est_mw"]), "est_method": e["method"],
                                "est_confidence": e["confidence"], "est_basis": e["basis"], "est_sources": e["source_urls"]}
    return out


EST = load_estimates()


def site_stats(rows, summary):
    """Headline numbers for the hero tiles; computed, never typed by hand."""
    import importlib.util
    spec = importlib.util.spec_from_file_location("water", Path(__file__).with_name("water.py"))
    water = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(water)
    wrows = water.load()
    dc = water.dc_total(wrows)
    t1 = next(s for s in summary if s["tier"] == 1)
    return {
        "facilities": len(rows),
        "t1_pipeline_mw": t1["pipeline_mw"],
        "pnm_peak_mw": 2264,          # PNM all-time system peak, Aug 2026 (report section 4)
        "nm_capacity_mw": 11887,      # EIA 2024 net summer capacity (report section 4)
        "dc_water_af": dc,
        "ag_water_af": water.STATE_AG,
        "dc_water_share": dc / water.STATE_AG * 100,
        "operational_mw": sum(s["operational_mw"] for s in summary),
    }


def site(rows, summary):
    import markdown

    DOCS.mkdir(exist_ok=True)
    nav, sections = [], []
    for i, (slug, label, fname, short) in enumerate(TABS):
        md = (ROOT / fname).read_text()
        html_body = markdown.markdown(md, extensions=["tables", "toc", "footnotes", "attr_list"])
        nav.append(f'<button role="tab" data-tab="{slug}" aria-selected="{str(i == 0).lower()}" aria-label="{html.escape(label)}">'
                   f'<span class="full">{html.escape(label)}</span><span class="short" aria-hidden="true">{html.escape(short)}</span></button>')
        sections.append(f'<section role="tabpanel" id="tab-{slug}" data-tab="{slug}"{"" if i == 0 else " hidden"}>{html_body}</section>')
    nav_html = f'<nav class="tabs" role="tablist" aria-label="Report sections">{"".join(nav)}</nav>'
    body = "\n".join(sections)
    (DOCS / "figures").mkdir(exist_ok=True)
    for p in FIG.glob("*.png"):
        (DOCS / "figures" / p.name).write_bytes(p.read_bytes())
    (DOCS / "data").mkdir(exist_ok=True)
    for name in ("nm_data_centers.geojson", "nm_data_centers.csv", "tier_summary.csv", "water_comparison.csv"):
        (DOCS / "data" / name).write_bytes((DATA / name).read_bytes())

    payload = json.dumps({
        "rows": [{k: r[k] for k in ("name", "short_name", "operator", "city", "county", "status",
                                    "power_mw", "power_basis", "tier", "lat", "lon", "notes",
                                    "source_urls")} | EST.get(r["short_name"], {}) for r in rows],
        "tiers": {str(k): {"label": v[0], "family": v[1]} for k, v in TIERS.items()},
        "family": FAMILY,
        "stats": site_stats(rows, summary),
        "water": [{"user": w["user"], "short": w["short"], "group": w["group"], "scope": w["scope"],
                   "measure": w["measure"], "acre_feet": float(w["acre_feet"]), "basis": w["basis"]}
                  for w in csv.DictReader(open(DATA / "water_comparison.csv", newline=""))],
    })
    tpl = (ROOT / "scripts" / "site_template.html").read_text()
    out = tpl.replace("{{NAV}}", nav_html).replace("{{BODY}}", body).replace("{{DATA}}", payload)
    (DOCS / "index.html").write_text(out)
    (DOCS / ".nojekyll").write_text("")


# ---------------------------------------------------------------- generated report tables
def fmt_mw(v):
    if v is None:
        return "n/p"
    return f"{v:,.0f}" if v >= 10 else f"{v:,.2g}" if v < 1 else f"{v:,.1f}".rstrip("0").rstrip(".")


def table_summary(summary):
    out = ["| Tier | Facilities | Operating | Proposed / under construction / paused | With a published MW figure | Published MW, operating | Published MW, proposed |",
           "|---|---:|---:|---:|---:|---:|---:|"]
    for s in summary:
        out.append(f"| **T{s['tier']}** {s['tier_label']} | {s['facilities']} | {s['operational']} | {s['pipeline']} | "
                   f"{s['with_published_mw']} | {s['operational_mw']:,.1f} | {s['pipeline_mw']:,.1f} |")
    return "\n".join(out)


def table_inventory(rows):
    out = []
    for t, (label, _) in TIERS.items():
        out.append(f"\n**Tier {t}: {label}**\n")
        out.append("| Facility | Operator | Location | Status | Published power (basis) | Why this tier | Sources |")
        out.append("|---|---|---|---|---|---|---|")
        tr = sorted([r for r in rows if r["tier"] == t], key=lambda r: (STATUS_ORDER.index(r["status"]), -(r["power_mw"] or 0)))
        for r in tr:
            e = EST.get(r["short_name"])
            pw = (f"{fmt_mw(r['power_mw'])} MW ({r['power_basis']})" if r["power_mw"] is not None
                  else f"not published; *estimate ≈ {fmt_mw(e['est_mw'])} MW* ({fmt_mw(e['est_low'])}–{fmt_mw(e['est_high'])}; {e['est_confidence']} confidence)" if e
                  else "not published")
            src = " ".join(f"[{i}]({u.strip()})" for i, u in enumerate(r["source_urls"].split(";"), 1) if u.strip())
            note = f" {r['notes']}" if r["notes"] else ""
            out.append(f"| {r['name']} | {r['operator']} | {r['city']}, {r['county']} Co. | {r['status']} | {pw} | "
                       f"{r['tier_rationale']}.{note} | {src} |")
    return "\n".join(out)


THRESHOLDS = [
    ("≥ 1 MW", 1, "Santa Fe County moratorium (2026)"),
    ("≥ 10 MW", 10, "El Paso Electric NM Rate 51 large-load tariff"),
    ("≥ 20 MW", 20, "Maine LD 307 (vetoed); Oregon POWER Act; NM HB 93 'qualified microgrid' generation floor"),
    ("≥ 50 MW", 50, "Arizona SB 1380 (2026, not enacted); Pennsylvania PUC proposed model tariff (PJM area)"),
    ("≥ 75 MW", 75, "Texas SB 6 (2025) large load"),
    ("≥ 100 MW", 100, "Georgia PSC rule (2025); Missouri definition; NC HB 1002 (proposed)"),
]


def table_thresholds(rows):
    live = [r for r in rows if r["status"] != "Inactive"]
    out = ["| Size threshold (single facility, published MW) | Precedent | Facilities caught | Operating facilities caught | Public-mission (T4–T5) facilities caught | Tier 1 facilities NOT testable (no published MW) |",
           "|---|---|---|---|---|---|"]
    np1 = [r["short_name"] for r in live if r["tier"] == 1 and r["power_mw"] is None]
    for lab, th, prec in THRESHOLDS:
        c = [r for r in live if r["power_mw"] is not None and r["power_mw"] >= th]
        op = [r["short_name"] for r in c if r["status"] == "Operational"]
        pub = [r["short_name"] for r in c if r["tier"] >= 4]
        out.append(f"| {lab} | {prec} | {len(c)}: {', '.join(r['short_name'] for r in c)} | "
                   f"{', '.join(op) or '—'} | {', '.join(pub) or '—'} | {', '.join(np1)} |")
    return "\n".join(out)


def inject(path: Path, key: str, content: str):
    t = path.read_text()
    b, e = f"<!-- BEGIN:{key} -->", f"<!-- END:{key} -->"
    if b not in t:
        return
    pre, rest = t.split(b, 1)
    _, post = rest.split(e, 1)
    path.write_text(f"{pre}{b}\n{content}\n{e}{post}")


def main():
    import importlib.util, sys
    spec = importlib.util.spec_from_file_location('water', Path(__file__).with_name('water.py'))
    water = importlib.util.module_from_spec(spec); spec.loader.exec_module(water)
    water.main()
    rows = load()
    validate(rows)
    summary = summarize(rows)
    write_geojson(rows)
    write_summary(summary)
    rp = ROOT / "REPORT.md"
    inject(rp, "tier_summary", table_summary(summary))
    inject(rp, "inventory", table_inventory(rows))
    inject(rp, "thresholds", table_thresholds(rows))
    figures(rows, summary)
    site(rows, summary)
    tot_op = sum(s["operational_mw"] for s in summary)
    tot_pipe = sum(s["pipeline_mw"] for s in summary)
    print(f"{len(rows)} facilities; operational {tot_op:,.1f} MW; pipeline {tot_pipe:,.1f} MW")
    for s in summary:
        print(s)


if __name__ == "__main__":
    main()
