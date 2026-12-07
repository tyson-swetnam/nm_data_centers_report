"""Water comparison: data centers vs. agriculture and other New Mexico water users.

Reads data/water_comparison.csv, the single source for every water number on the
water page. It writes three figures and injects generated tables into
AGRICULTURE_WATER.md between <!-- BEGIN:key --> / <!-- END:key --> markers.

Called from scripts/build.py (main), or on its own:
    uv run --with matplotlib python scripts/water.py
"""
from __future__ import annotations

import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CSV = ROOT / "data" / "water_comparison.csv"
PAGE = ROOT / "AGRICULTURE_WATER.md"
FIG = ROOT / "figures"
GAL = 325_851            # gallons per acre-foot
ALFALFA = 2.7            # AF per acre applied, NM average (USDA NASS 2023 IWMS, Table 39)
STATE_AG = 2_966_697     # AF, NMOSE TR-56 (2020)

# NMOSE TR-56 (2020) statewide withdrawals by category, AF
STATEWIDE = [
    ("Irrigated agriculture", 2_966_697), ("Public water supply", 299_803),
    ("Reservoir evaporation", 282_522), ("Power (thermoelectric)", 65_420),
    ("Mining", 56_752), ("Commercial", 56_627), ("Livestock", 38_519),
    ("Self-supplied domestic", 30_151), ("Industrial", 8_586),
]
STATE_TOTAL = sum(v for _, v in STATEWIDE)   # 3,805,077

# Crop and turf water per acre, AF per acre per year (see the per-acre table on the page).
# Crops: USDA NASS 2023 Irrigation and Water Management Survey (IWMS), Table 39, New Mexico,
# "average acre-feet applied per acre" (statewide average of water applied in the open, 2023).
# Turf: NMSU Circular 660 evapotranspiration for Albuquerque; golf: GCSAA applied water.
IWMS = "water applied, NM average (USDA IWMS 2023, Table 39)"
PER_ACRE = [
    ("Golf course turf", 4.18, "turf", "applied water (GCSAA Southwest median)"),
    ("Sports turf, cool-season", 3.82, "turf", "ET, Albuquerque (NMSU Circular 660, Table 2: 45.8 in)"),
    ("Orchards, vineyards & nut trees", 3.5, "agriculture", IWMS + "; mostly pecans"),
    ("Vegetables, incl. chile", 3.2, "agriculture", IWMS),
    ("Alfalfa", 2.7, "agriculture", IWMS),
    ("Sports turf, warm-season", 2.44, "turf", "ET, Albuquerque (NMSU Circular 660, Table 3: 29.25 in)"),
    ("Cotton", 1.7, "agriculture", IWMS),
    ("Corn (grain and silage)", 1.4, "agriculture", IWMS),
    ("All other hay", 1.3, "agriculture", IWMS),
    ("Irrigated pasture", 1.3, "agriculture", IWMS),
    ("Wheat", 1.3, "agriculture", IWMS),
]

# Colors. Data centers use the report's tier colors; water users shown for context
# are neutral grays, so the data centers stand out. Every bar is also direct-labeled,
# so color is never the only cue.
COLOR = {"hyperscale": "#f47230", "lab": "#00b894", "agriculture": "#5c5c5c",
         "turf": "#a3a3a3", "other": "#a3a3a3"}
LABEL = {"hyperscale": "Hyperscale / AI data center (T1)",
         "lab": "National-lab computing (T4)",
         "agriculture": "Agriculture", "turf": "Turf, cities, power & other uses",
         "other": "Turf, cities, power & other uses"}
DC_GROUPS = {"hyperscale", "lab"}


def load() -> list[dict]:
    with open(CSV, newline="") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        r["acre_feet"] = float(r["acre_feet"])
        r["land_acres"] = float(r["land_acres"]) if r["land_acres"] else None
    return rows


def dc_total(rows) -> float:
    """Disclosed data-center water with no double counting: one row per facility
    or site (LANL projected site-wide already contains the new complex and FY2023 use)."""
    keep = {"Google Rancho (max)", "Meta Los Lunas", "Project Jupiter", "LANL site (proj.)"}
    return sum(r["acre_feet"] for r in rows if r["short"] in keep)


# ------------------------------------------------------------------ tables
def fmt_af(v):
    return f"{v:,.0f}"


def table_glance(rows):
    out = ["| Water user | Type | What the number measures | Acre-feet / yr | Million gal / yr | Million gal / day | Share of statewide irrigated agriculture | Equivalent acres of alfalfa |",
           "|---|---|---|---:|---:|---:|---:|---:|"]
    for r in sorted(rows, key=lambda r: r["acre_feet"]):
        af = r["acre_feet"]
        mg = af * GAL / 1e6
        share = af / STATE_AG * 100
        sh = f"{share:.3f}%" if share < 0.1 else f"{share:.1f}%"
        name = f"**{r['user']}**" if r["group"] in DC_GROUPS else r["user"]
        out.append(f"| {name} | {LABEL[r['group']].split(' (')[0]} | {r['measure']} | {fmt_af(af)} | "
                   f"{mg:,.0f} | {mg / 365:,.2f} | {sh} | {af / ALFALFA:,.0f} |")
    return "\n".join(out)


def table_equivalents(rows):
    by = {r["short"]: r["acre_feet"] for r in rows}
    units = [("Meta Los Lunas", "Meta Los Lunas (500 AF)"), ("Project Jupiter", "Project Jupiter (1,200 AF)"),
             ("LANL site (proj.)", "LANL site-wide, projected (1,547 AF)")]
    ctx = ["Golf, statewide", "Bernalillo Co. ag", "MRGCD crop use", "MRGCD diversion",
           "Alfalfa, statewide", "All irrigated ag"]
    names = {r["short"]: r["user"] for r in rows}
    out = ["| This water use… | " + " | ".join(f"…equals this many × {u[1]}" for u in units) + " |",
           "|---|" + "---:|" * len(units)]
    for c in ctx:
        out.append(f"| {names[c]} ({fmt_af(by[c])} AF) | " +
                   " | ".join(f"{by[c] / by[u[0]]:,.0f}" for u in units) + " |")
    return "\n".join(out)


def table_per_acre(rows):
    out = ["| Land use | Water per acre of land (AF / acre / yr) | Basis |", "|---|---:|---|"]
    items = list(PER_ACRE)
    for r in rows:
        if r["group"] in DC_GROUPS and r["land_acres"]:
            items.append((f"**{r['short']} campus**", r["acre_feet"] / r["land_acres"], r["group"],
                          f"{fmt_af(r['acre_feet'])} AF ÷ ~{fmt_af(r['land_acres'])} campus acres ({r['measure']})"))
    for n, v, g, b in sorted(items, key=lambda x: -x[1]):
        out.append(f"| {n} | {v:.2f} | {b} |")
    return "\n".join(out)


def table_statewide(rows):
    dct = dc_total(rows)
    out = ["| Category (NMOSE, 2020) | Acre-feet | Share of all withdrawals |", "|---|---:|---:|"]
    for n, v in STATEWIDE:
        out.append(f"| {n} | {fmt_af(v)} | {v / STATE_TOTAL * 100:.2f}% |")
    out.append(f"| **Total withdrawals** | **{fmt_af(STATE_TOTAL)}** | 100% |")
    out.append(f"| *For scale: all disclosed data-center water in this report (existing + proposed)* | *{fmt_af(dct)}* | *{dct / STATE_TOTAL * 100:.2f}%* |")
    return "\n".join(out)


def inject(key, content):
    t = PAGE.read_text()
    a, b = f"<!-- BEGIN:{key} -->", f"<!-- END:{key} -->"
    i, j = t.index(a) + len(a), t.index(b)
    PAGE.write_text(t[:i] + "\n" + content + "\n" + t[j:])


# ------------------------------------------------------------------ figures
def figures(rows):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Patch, Rectangle

    FIG.mkdir(exist_ok=True)
    plt.rcParams.update({
        "font.family": "sans-serif", "font.size": 10,
        "axes.spines.top": False, "axes.spines.right": False,
        "axes.edgecolor": "#999999", "axes.labelcolor": "#191919",
        "xtick.color": "#666666", "ytick.color": "#191919",
    })

    # Fig 4: every water user on one log scale
    rs = sorted(rows, key=lambda r: r["acre_feet"])
    fig, ax = plt.subplots(figsize=(9.5, 0.36 * len(rs) + 1.6))
    y = list(range(len(rs)))
    bars = ax.barh(y, [r["acre_feet"] for r in rs], color=[COLOR[r["group"]] for r in rs],
                   height=0.68, edgecolor="white", linewidth=1)
    for b, r in zip(bars, rs):
        ax.text(b.get_width() * 1.12, b.get_y() + b.get_height() / 2,
                f"{r['acre_feet']:,.0f} AF  ({r['acre_feet'] * GAL / 1e9:,.2f} B gal)" if r["acre_feet"] >= 3000
                else f"{r['acre_feet']:,.0f} AF  ({r['acre_feet'] * GAL / 1e6:,.0f} M gal)",
                va="center", fontsize=8, color="#444444")
    ax.set_yticks(y)
    ax.set_yticklabels([r["short"] for r in rs], fontsize=8.5)
    for t, r in zip(ax.get_yticklabels(), rs):
        if r["group"] in DC_GROUPS:
            t.set_fontweight("bold")
    ax.set_xscale("log")
    ax.set_xlim(20, 3e7)
    ax.set_xlabel("Acre-feet per year (log scale: each gridline is 10× the one before)")
    ax.grid(axis="x", color="#e5e5e5", linewidth=0.6)
    ax.set_axisbelow(True)
    seen, handles = set(), []
    for g in ["hyperscale", "lab", "agriculture", "turf"]:
        if LABEL[g] not in seen:
            seen.add(LABEL[g])
            handles.append(Patch(color=COLOR[g], label=LABEL[g]))
    ax.legend(handles=handles, loc="lower right", fontsize=8, frameon=False)
    ax.set_title("Annual water use: New Mexico data centers vs. agriculture and other users",
                 loc="left", fontsize=12, color="#191919", pad=10)
    fig.text(0.01, 0.005, "Data-center figures mix permitted, projected, maximum and site-wide values; see the table. "
             "Sources: NMOSE TR-56, MRGCD, NASS, GCSAA, DOE/LANL, company and news reports.",
             fontsize=7, color="#666666")
    fig.tight_layout(rect=(0, 0.02, 1, 1))
    fig.savefig(FIG / "fig4_water_scale.png", dpi=200)
    plt.close(fig)

    # Fig 5: waffle of 2020 statewide withdrawals (1,000 squares) with the data-center total
    cell = STATE_TOTAL / 1000
    groups = [("Irrigated agriculture", STATEWIDE[0][1], "#5c5c5c"),
              ("Public water supply", STATEWIDE[1][1], "#8f8f8f"),
              ("Reservoir evaporation", STATEWIDE[2][1], "#b5b5b5"),
              ("All other uses (power, mining, commercial, livestock, domestic, industrial)",
               sum(v for _, v in STATEWIDE[3:]), "#d9d9d9")]
    counts = [round(v / cell) for _, v, _ in groups]
    counts[0] += 1000 - sum(counts)
    colors = [c for (_, _, c), n in zip(groups, counts) for _ in range(n)]
    W, H = 50, 20
    fig, ax = plt.subplots(figsize=(10, 5.4))
    for i, c in enumerate(colors):
        col, row = divmod(i, H)
        ax.add_patch(Rectangle((col, H - 1 - row), 0.86, 0.86, color=c, linewidth=0))
    dct = dc_total(rows)
    frac = dct / cell
    ax.add_patch(Rectangle((W + 1.5, H - 1), 0.86, 0.86, facecolor="none", edgecolor="#f47230", linewidth=1.2))
    ax.add_patch(Rectangle((W + 1.5, H - 1), 0.86 * frac, 0.86, color="#f47230", linewidth=0))
    ax.annotate(f"All disclosed data-center water\n(existing + proposed): {dct:,.0f} AF\n= {frac:.1f} of one square",
                xy=(W + 1.9, H - 1), xytext=(W - 9, H + 2.2), fontsize=9, color="#191919",
                arrowprops=dict(arrowstyle="-", color="#666666", linewidth=0.8))
    ax.set_xlim(-0.5, W + 4)
    ax.set_ylim(-4.2, H + 4.6)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title(f"New Mexico water withdrawals, 2020: each square = {cell:,.0f} acre-feet (1,000 squares)",
                 loc="left", fontsize=12, color="#191919")
    leg = [Patch(color=c, label=f"{n}: {n_sq} squares ({v / STATE_TOTAL * 100:.1f}%)")
           for (n, v, c), n_sq in zip(groups, counts)]
    leg.append(Patch(color="#f47230", label="Data centers (disclosed figures)"))
    ax.legend(handles=leg, loc="lower left", bbox_to_anchor=(0, -0.02), fontsize=8, frameon=False, ncol=2)
    fig.text(0.01, 0.01, "Source: NMOSE Technical Report 56 (2020 withdrawals); data-center figures as listed in the comparison table. "
             "Data centers are not a separate NMOSE category.", fontsize=7, color="#666666")
    fig.tight_layout()
    fig.savefig(FIG / "fig5_water_waffle.png", dpi=200)
    plt.close(fig)

    # Fig 6: water per acre of land
    items = [(n, v, g) for n, v, g, _ in PER_ACRE]
    items += [(f"{r['short'].replace(' (max)', '')} (campus)", r["acre_feet"] / r["land_acres"], r["group"])
              for r in rows if r["group"] in DC_GROUPS and r["land_acres"]]
    items.sort(key=lambda x: x[1])
    fig, ax = plt.subplots(figsize=(9, 0.34 * len(items) + 1.5))
    y = list(range(len(items)))
    bars = ax.barh(y, [v for _, v, _ in items], color=[COLOR[g] for _, _, g in items],
                   height=0.66, edgecolor="white", linewidth=1)
    for b, (_, v, _) in zip(bars, items):
        ax.text(b.get_width() + 0.05, b.get_y() + b.get_height() / 2, f"{v:.2f}", va="center",
                fontsize=8, color="#444444")
    ax.set_yticks(y)
    ax.set_yticklabels([n for n, _, _ in items], fontsize=8.5)
    for t, (_, _, g) in zip(ax.get_yticklabels(), items):
        if g in DC_GROUPS:
            t.set_fontweight("bold")
    ax.set_xlabel("Acre-feet of water per acre of land per year")
    ax.set_xlim(0, 4.9)
    ax.grid(axis="x", color="#e5e5e5", linewidth=0.6)
    ax.set_axisbelow(True)
    ax.legend(handles=[Patch(color=COLOR["hyperscale"], label=LABEL["hyperscale"] + " (whole campus)"),
                       Patch(color=COLOR["agriculture"], label="Irrigated crop"),
                       Patch(color=COLOR["turf"], label="Turfgrass")],
              loc="lower right", fontsize=8, frameon=False)
    ax.set_title("Water per acre of land: irrigated crops and turf vs. data-center campuses",
                 loc="left", fontsize=12, color="#191919", pad=10)
    fig.text(0.01, 0.005, "Campus acreage includes undeveloped land; water at gas plants built to power a campus is not included.",
             fontsize=7, color="#666666")
    fig.tight_layout(rect=(0, 0.02, 1, 1))
    fig.savefig(FIG / "fig6_water_per_acre.png", dpi=200)
    plt.close(fig)


def main():
    rows = load()
    inject("water_glance", table_glance(rows))
    inject("water_equivalents", table_equivalents(rows))
    inject("water_per_acre", table_per_acre(rows))
    inject("water_statewide", table_statewide(rows))
    figures(rows)
    print(f"water: {len(rows)} rows; disclosed data-center total {dc_total(rows):,.0f} AF "
          f"= {dc_total(rows) / STATE_AG * 100:.2f}% of statewide irrigated agriculture")


if __name__ == "__main__":
    main()
