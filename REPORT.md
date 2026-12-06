# New Mexico Data Centers: A Typology for Policymakers

*How 100 MW to multi-gigawatt hyperscale and AI campuses differ from telecom carrier hotels, national-laboratory supercomputers, local commercial data centers, and university and government computing.*

**Status:** working draft, data as of 6 December 2026 · [Interactive version with map](https://tyson-swetnam.github.io/nm_data_centers_report/) · [Web map & SQL database](https://tyson-swetnam.github.io/nm_data_centers_report/map/) · [Data (CSV/GeoJSON)](data/) · [Agricultural water context](AGRICULTURE_WATER.md)

---

## Executive summary

**"Data center" covers facilities that differ by more than four orders of magnitude.** In New Mexico, the term spans:

- a 1,200 sq ft university research room served by a 0.75 MW building transformer (peak load about 0.45 MW)
- downtown Albuquerque carrier hotels where the state's internet networks interconnect
- national-laboratory supercomputers drawing tens of megawatts
- proposed AI campuses that would generate 0.7–7 GW of their own power on thousands of acres

**This report sorts 33 existing, proposed and withdrawn New Mexico facilities into five tiers.** The tiers are based on scale, ownership, purpose and how each facility gets its power and water.

**Key findings**

1. **The gigawatt-scale load is all *proposed*, and nearly all of it is outside Albuquerque.**
   - Tier 1 projects with published figures add up to about **12.4 GW** of announced or onsite generating capacity. Their stated power bases differ, so this is an approximate total.
   - That is more than five times PNM's all-time system peak (**2,264 MW**, August 2026). It is roughly equal to *all* generating capacity in New Mexico (**11,887 MW**, EIA 2024).
   - The projects are in Doña Ana, Lea, Chaves, San Juan and Grant counties.
   - New Mexico's only operating hyperscale campus is Meta in Los Lunas (Valencia County). Meta does not publish its load.
2. **Albuquerque's existing data centers are overwhelmingly small and network-critical.** Inside the city:
   - Downtown carrier hotels and colocation (H5/505 Marquette, Csquare, Oso Grande, bigbyte.cc). These host the Albuquerque internet exchange (ABQIX) and UNM's research-network GigaPoP.
   - A few enterprise sites, such as Molina Healthcare (6 MW design).
   - University computing at UNM.
   - Sandia's supercomputers. These sit on Kirtland Air Force Base, which is federal land.
   - No confirmed proposal of 50 MW or more has been reported in Albuquerque or Bernalillo County. A 10 MW speculative building (Connect Albuquerque) has city approval.
3. **Size thresholds alone do not separate hyperscale from public-mission computing.**
   - LANL's Strategic Computing Complex requires **80 MVA**.
   - A second LANL supercomputing complex was approved in March 2026, planned for 60–100 MVA.
   - Both would be caught by the 20, 50 and 75 MW thresholds used elsewhere. The new complex would also be caught at 100 MW.
   - Conversely, the two largest private campuses that have been approved or built (Meta Los Lunas and Google's Project Rancho) **publish no MW figure at all**. For Meta, the only figure is from its electrical contractor, who reports "120+ MW" for the buildings it worked on. A MW threshold therefore needs a disclosure requirement to be enforceable.
4. **Water and power profiles differ by tier, not just by size.**
   - The Tier 1 proposals rely on self-built gas generation: Project Jupiter, Roswell, Hachita, NTUA, and New Era (gas plus nuclear). They raise air-quality, gas-supply and water questions that a 1 MW downtown colocation room does not.
   - The national labs report specific mitigation. LANL's supercomputer runs on 100% reclaimed effluent. Sandia's thermosyphon coolers saved 554,000 gallons in their first six months.
5. **Policy drafts so far leave "data center" undefined, or define it very broadly.**
   - **Albuquerque's proposed moratorium** (R-26-91, as posted online; see section 6):
     - It defines "data center" by *use*, with **no MW or size threshold**. Colocation, enterprise, telecom switching, high-performance computing and crypto mining are all named.
     - The definition also covers supporting power and water infrastructure.
     - It excludes only server rooms that are "clearly incidental and accessory" to another principal use.
     - It would bar new data centers and expansions until **1 January 2028**, with exceptions for existing operating uses (not expanded), vested rights and federally preempted uses.
   - Santa Fe County set its moratorium threshold at **1 MW**.
   - The other county moratoria (Socorro, Sierra, Grant, Colfax) and the proposed 2027 state moratorium give no MW figure.

Section 7 shows, without recommending any option, which New Mexico facilities each common definition would capture.

---

## 1. Why this report

- **Albuquerque:** the City Council has before it **R-26-91**, sponsored by Councilor Nichole Rogers. Its title reads: *"Imposing A Moratorium On Development, Approvals, Or Issuance Of Permits For Data Center Facilities; Directing City Staff To Evaluate And Create Land Use And Zoning Regulations For Data Centers."* It was introduced with immediate action requested and listed for possible final action on 7 December 2026 ([letter of introduction](https://www.cabq.gov/council/documents/12-7-26-letter-of-introduction-final.pdf), [agenda](https://www.cabq.gov/council/documents/12-7-26-council-agenda-final.pdf)).
  - The report analyzes the draft text of R-26-91 posted online. Its provisions are summarized in section 6.
- **Federal:** the Ratepayer Protection Act (H.R. 9340) would require state regulators to *consider* a standard making large new loads pay the full incremental cost of the grid upgrades they need. It passed the House 417–3 on 16 September 2026, but a Senate cloture vote failed on 30 September 2026. It is not law, and it is not a New Mexico rule ([congress.gov](https://www.congress.gov/bill/119th-congress/house-bill/9340)).
- **State:** lawmakers are drafting 2027-session "ground rules" ([Searchlight New Mexico, 29 Nov 2026](https://searchlightnm.org/new-mexico-lawmakers-draft-data-center-ground-rules-for-2027-session/)). The proposals include:
  - an 18-month moratorium on "large-scale" data centers
  - a "hyperscale" accountability bill
  - a short outright ban
  - limits on industrial revenue bonds
- **Governor-elect:** Deb Haaland has pledged a day-one executive order pausing new large-scale projects.
- **The gap:** none of these proposals yet defines "large-scale" or "hyperscale." Rep. Micaela Lara Cadena called the definition "a pretty wonky thing to figure out."

This report aims to make that definitional choice concrete, using New Mexico's actual facilities.

## 2. Five tiers of data centers

![Published power by facility](figures/fig1_power_by_facility.png)

*Figure 1. Published power figures, log scale. Each bar is colored by tier family. Hatched bars are not yet operating. The power basis varies between facilities: IT load, utility service, onsite generation or announced capacity (see the inventory). Facilities with no published figure are not shown: Meta Los Lunas, Google Project Rancho, Teraplex, the carrier hotels, and several university and government sites.*

| Tier | What it is | Typical NM scale | Ownership and purpose | Power and water profile | NM examples |
|---|---|---|---|---|---|
| **1. Hyperscale / AI campus** | Purpose-built campuses for cloud and AI training and inference, usually for one tenant (Meta, Google, Oracle/OpenAI) | **Hundreds of MW to multiple GW**, on 300–10,000 acres | Private; serves global markets. Often financed with very large IRBs ($130–165 B) | Many proposals self-generate with gas (turbines, engines, fuel cells) through "microgrids." Water use ranges from closed-loop systems to multi-million-gallon water rights | Project Jupiter, Meta Los Lunas, Google Project Rancho, New Era Lea, Roswell Information Park, Zenith Volts, NTUA Nenahnezad, Site Layer 1 |
| **2. Commercial colocation & enterprise** | Multi-tenant colocation, or a single company's own data center | **About 5–55 MW** | Private; serves regional businesses or one firm's operations | Grid-served, with diesel backup | Csquare ABQ1 (8.6 MW), Molina Healthcare (6 MW), Connect Albuquerque (10 MW planned), Atterix Raton (35–55 MW phased, paused) |
| **3. Telecom / carrier hotel / network edge** | Buildings where carriers, ISPs and research networks physically interconnect | **Under ~5 MW** (rarely published) | Private, co-op or tribal utility; the network backbone for everyone else | Grid-served; small footprint, often in repurposed downtown buildings | H5/505 Marquette (ABQIX, UNM GigaPoP), Oso Grande, bigbyte.cc, Lumen Santa Teresa and Las Cruces, Plateau Clovis, NTUA Shiprock |
| **4. DOE/NNSA national laboratory HPC** | Federal supercomputing centers for national-security science | **14 MW to 100 MVA** | Federal (NNSA); on federal land; mission-driven | Grid-served, with federal environmental review (EA/EIS) and published water data | LANL Strategic Computing Complex (80 MVA), LANL new supercomputing complex (60–100 MVA, approved 2026), Sandia Bldg 725 (14 MW design), WSMR Information Systems Facility |
| **5. Academic, tribal & government IT/HPC** | University research computing, enterprise IT, and state government systems | **Under 1 MW where published** | Public institutions; teaching, research, health care and state services | Grid-served; small rooms within campus buildings | UNM CARC (270 kVA UPS), UNM IT, UNM Hospital, NMSU (282 kW peak), NM Tech, State Data Center (Simms Building) |

**How the tiers map to standard industry categories**

- **LBNL classes:** the tiers follow Lawrence Berkeley National Laboratory's national space-type classes ([Shehabi et al. 2024](https://eta-publications.lbl.gov/sites/default/files/2024-12/us_data_center_energy_usage_report_lbnl-2001637.pdf), Table 4.1):
  - telco edge
  - enterprise/internal
  - communications service provider
  - colocation (small/medium and large)
  - hyperscale
- **No size cutoffs:** LBNL notes that these types are "not explicitly defined by size." Industry "hyperscale" labels are also informal. One often-cited rule is at least 5,000 servers and at least 10,000 sq ft. Synergy Research counts only the facilities of about 19 large operators.
- **Why this report adds more criteria:** for these reasons, the typology also uses ownership, purpose and power source, not MW alone.
- **Comparison with the US Data Center Map:** it classifies New Mexico's 32 tracked facilities as 17 colocation, 9 hyperscale, 3 research/HPC and 1 other ([US Data Center Map, data as of Dec 2026](https://dcmap.us/states/new-mexico/)). This report places more facilities in public-mission tiers (4 and 5), and it separates carrier hotels (Tier 3) from commercial colocation (Tier 2).

<!-- BEGIN:tier_summary -->
| Tier | Facilities | Operating | Proposed / under construction / paused | With a published MW figure | Published MW, operating | Published MW, proposed |
|---|---:|---:|---:|---:|---:|---:|
| **T1** Hyperscale / AI campus | 10 | 1 | 7 | 7 | 0.0 | 12,400.8 |
| **T2** Commercial colocation & enterprise | 5 | 2 | 2 | 5 | 14.6 | 65.0 |
| **T3** Telecom, carrier hotel & network edge | 8 | 8 | 0 | 1 | 3.0 | 0.0 |
| **T4** DOE / NNSA national laboratory HPC | 4 | 3 | 1 | 3 | 94.0 | 100.0 |
| **T5** Academic, tribal & government IT / HPC | 6 | 6 | 0 | 2 | 1.0 | 0.0 |
<!-- END:tier_summary -->

*Table 1. Facility counts and published power by tier, including withdrawn and inactive projects in the counts. MW totals add only published figures, whose bases differ; facilities with no published figure count as zero. Inactive or withdrawn projects are excluded from the MW totals.*

![Published power by tier](figures/fig2_power_by_tier.png)

## 3. Where they are

![Map of New Mexico data centers](figures/fig3_map.png)

> **Web map:** the [interactive web map](https://tyson-swetnam.github.io/nm_data_centers_report/map/) adds county and city measures, plus the state's energy and telecom infrastructure from OpenStreetMap. That infrastructure is the same data [OpenInfraMap](https://openinframap.org) renders: transmission lines of 69 kV and above (animated to show the inferred direction from generation toward load), substations and power plants by type, pipelines and telecom. Data-center icons can be sized by power or by water. The map also has a threshold explorer and an in-browser SQL console over the full database.

- **Hyperscale proposals are clustered** in the southeast oil-and-gas region (Lea and Chaves counties), on the border at Santa Teresa, in the Four Corners (San Juan County) and in the Bootheel (Grant County).
- **These places share three features:**
  - access to natural gas
  - cheap land
  - in several cases, the possibility of operating "behind the meter," off the PNM, Xcel/SPS or El Paso Electric grids
- **Albuquerque's facilities are small and concentrated downtown.** Most sit around the 505 Marquette / 400 Tijeras / 725 6th St corridor, where fiber routes meet.

## 4. Scale in context

| Comparison | Figure | Source |
|---|---|---|
| PNM all-time system peak (Aug 2026) | 2,264 MW | [Albuquerque Journal, 7 Aug 2026](https://www.abqjournal.com/business/new-mexicos-power-grid-hits-all-time-high-amid-punishing-heat/3098905) |
| PNM 2025 peak | 2,053 MW | [Albuquerque Journal, 12 Sep 2026](https://www.abqjournal.com/business/pnm-is-charting-a-path-to-100-clean-energy-its-not-a-straight-line/3118846) |
| All NM generating capacity (summer, 2024) | 11,887 MW | [EIA State Electricity Profile](https://www.eia.gov/electricity/state/newmexico/) |
| All NM retail electricity sales (2024) | 30,296 GWh | EIA (same) |
| PNM large-load requests received in 2025 | 5,321 MW (47% data centers) | [PNM 2026 IRP Workshop 2](https://www.pnm.com/documents/d/pnm.com/forecasts-demand-markets-) |
| **Project Jupiter onsite generation (proposed)** | **2,450 MW** | [Albuquerque Journal, 28 Apr 2026](https://www.abqjournal.com/business/project-jupiter-developers-revise-plan-swapping-gas-turbines-for-fuel-cell-system/3031145) |
| LANL site import capacity after the planned transmission upgrade | 116 → 200 MW | [NNSA EPCU fact sheet](https://www.energy.gov/sites/default/files/2024-09/LANL%20EPCU%20Factsheet_final.pdf); LANL SWEIS summary (2026) |
| Sandia Bldg 725E IT design capacity | 14 MW | [LBNL/FEMP case study](https://datacenters.lbl.gov/sites/default/files/2023-02/Sandia%20Labs_Holistic%20Data%20Center%20Design.pdf) |
| Csquare ABQ1 utility service | 8.6 MW (UPS 1.8 MW; generators 5 MW) | [Csquare](https://csquare.com/data-centers/albuquerque) |
| bigbyte.cc available capacity | over 3 MW | [bigbyte.cc](https://www.bigbyte.cc/copy-of-connectivity) |
| Estimated electricity use, all NM data centers | ≈ 1.6 TWh/yr, about 5.3% of retail sales (planning estimate; method not stated) | [ElectricChoice data center tracker](https://www.electricchoice.com/datacenters/), repeated by [AI GridWatch](https://aigridwatch.com/states/new-mexico) |
| UNM CARC building transformer | 0.75 MW (750 kVA); current peak ≈ 0.45 MW | UNM (December 2026); UPS 270 kVA per [UNM CARC](https://carc.unm.edu/about-carc/facilities-description.html) |

- **Jupiter vs. PNM:** Project Jupiter's proposed generation alone is about **108%** of PNM's all-time system peak.
- **Jupiter vs. the state's electricity sales:** assume, for illustration only, that it ran at 80% of capacity on average. It would then produce about 17,000 GWh a year, more than half of New Mexico's total 2024 retail sales. Jupiter's actual IT load has not been disclosed.
- **Jupiter vs. smaller facilities:**
  - about 175 times Sandia's 725E design capacity
  - about 285 times Csquare's utility service
  - about 3,300 times UNM CARC's building transformer rating

**Electricity *use*, as opposed to capacity**

Utilities do not publish metered consumption for individual customers, so almost every figure above is a capacity: utility service, UPS, transformer or design load. The estimates of actual use that do exist are rough:

- **Statewide:** about **1.6 TWh a year**, roughly **5.3%** of New Mexico's 30,296 GWh of retail sales.
  - The figure comes from one source, ElectricChoice, which counts 26 facilities and states no method for consumption. AI GridWatch repeats it for 28 facilities and calls its numbers "planning estimates, not engineering studies."
  - Treat it as an order of magnitude only. Meta's contractor-reported 120+ MW alone would use about 1.05 TWh a year at full load. An investment blog's figure of eight buildings at about 40 MW each would exceed 1.6 TWh by itself.
- **Albuquerque (city limits):**
  - Four operating facilities inside the city publish a capacity: Csquare 8.6 MW, Molina 6 MW, bigbyte.cc 3 MW and UNM CARC 0.75 MW, for **18.4 MW** in total.
  - For illustration only, at an assumed 50–70% average load they would use about **80–113 GWh a year**. That is roughly 0.3% of statewide retail sales.
  - The approved but unbuilt Connect Albuquerque (10 MW) and the facilities with no published figure, including H5, are not included.
- **Telecom networks:** carriers such as Lumen, AT&T, Verizon, T-Mobile and Comcast do not publish New Mexico electricity use. Central offices, headends and cell sites are reported only within national sustainability totals.

## 5. Energy and water profiles by tier

**Tier 1, hyperscale and AI**

- **Self-generation through microgrids is the defining feature** of the 2025–26 proposals:
  - Project Jupiter: up to 2.45 GW of gas fuel cells. Its earlier plan was 41 turbines, "upward of 2.8 GW."
  - Roswell Information Park: 700 MW of gas.
  - Site Layer 1: 32 gas engines, about 301 MW.
  - New Era: 2 GW of gas plus at least 5 GW of nuclear.
  - NTUA Nenahnezad: about 700 MW onsite.
- **The legal basis:** the 2025 HB 93 "qualified microgrid" provision covers self-generation of at least 20 MW. It exempts these sales from renewable-portfolio counting until 2035 and requires net-zero carbon by 2045 ([HB 93 enrolled text](https://www.nmlegis.gov/Sessions/25%20Regular/final/HB0093.pdf)).
- **Water varies widely:**
  - **Google Project Rancho:** up to 28 acre-feet (AF) per year per building in operation ([ABQ Journal, 20 Nov 2026](https://www.abqjournal.com/news/lea-county-approves-130-billion-google-data-center-deal/3166583)).
  - **Meta Los Lunas:** permitted for 163 million gal/yr, about 500 AF ([High Country News, 30 Apr 2026](https://www.hcn.org/articles/nukes-and-ai-require-1-4-million-gallons-of-water-a-day-at-new-mexico-lab/)).
  - **Oracle at Project Jupiter:** in December 2026 Oracle proposed a 2,400 AF water right, keeping roughly half for the project ([ABQ Journal, 1 Dec 2026](https://www.abqjournal.com/news/oracle-pitches-new-investments-for-project-jupiter-utility-connection/3172827)).

**Tiers 2–3, commercial and telecom**

- These facilities are grid-served, with diesel backup.
- Load and water data are rarely published. Their scale is bounded by the capacity of the building and its feeder: 8.6 MW at Csquare, and a 1,500 kVA suite feed at Oso Grande.

**Tier 4, national laboratories**

- **Sandia Bldg 725E (Albuquerque):**
  - designed for 14 MW of IT load
  - goal of capturing at least 85% of heat in liquid cooling
  - a 250 kW onsite solar array
  - thermosyphon dry coolers: the first unit saved 554,000 gallons of water and more than 195,000 kWh in its first six months. Each unit is projected to save more than 4.2 million gal/yr at full load.
  - Sources: [LBNL/FEMP](https://datacenters.lbl.gov/sites/default/files/2023-02/Sandia%20Labs_Holistic%20Data%20Center%20Design.pdf), [Sandia news](https://newsreleases.sandia.gov/supercomputing_water/)
- **LANL:**
  - used 300 million gallons of water lab-wide in FY2023, about 25% of it for data-center cooling
  - the Strategic Computing Complex cools entirely with reclaimed effluent: about 47 million gallons in 2023 ([LA-UR-24-28928](https://www.osti.gov/servlets/purl/2433993))
  - the site's power supply "will reach capacity in 2027," which drives the 14-mile, about 200 MW transmission upgrade ([EPCU fact sheet](https://www.energy.gov/sites/default/files/2024-09/LANL%20EPCU%20Factsheet_final.pdf))
  - the 2026 Site-Wide EIS projects site water use of about 504 million gal/yr, roughly 1.4 million gal/day, including a new 100,000 sq ft AI supercomputing complex ([HCN](https://www.hcn.org/articles/nukes-and-ai-require-1-4-million-gallons-of-water-a-day-at-new-mexico-lab/))
- A full verification log for these figures is in [`data/notes/lab_hpc_verification.md`](data/notes/lab_hpc_verification.md).

**Tier 5, academic and government**

- These facilities are rooms within campus buildings. Published loads are a fraction of a megawatt (UNM CARC and NMSU), and their water use is part of campus utilities.

### Data center water in the context of New Mexico water use

| User | Annual water | ≈ acres of alfalfa at 4.2 AF/acre |
|---|---|---|
| Irrigated agriculture, statewide withdrawals (2020) | 2,966,697 AF | — |
| Middle Rio Grande Conservancy District, average diversion | ~276,000 AF | — |
| LANL site-wide, projected (2026 SWEIS) | ~1,547 AF (504 M gal) | ~370 |
| Project Jupiter, share of Oracle's proposed water right | ~1,200 AF (roughly half of 2,400 AF) | ~290 |
| LANL site-wide, FY2023 | ~921 AF (300 M gal) | ~220 |
| Meta Los Lunas, permitted | ~500 AF (163 M gal) | ~120 |
| LANL new supercomputing complex, evaporative cooling (maximum) | ~497 AF (162 M gal) | ~120 |
| Google Project Rancho, two buildings in operation (maximum) | ~56 AF | ~13 |

*Conversions use 325,851 gallons per acre-foot. Agricultural figures come from the [Agricultural water use](AGRICULTURE_WATER.md) companion page (NM OSE Technical Report 56; MRGCD).*

- **Statewide, these numbers are small.** Taken together, the disclosed data-center figures above total about **0.1%** of statewide irrigated-agriculture withdrawals. Figures for one facility mix site-wide and data-center-only scope.
- **That does not settle local impact.** Three points matter:
  1. **Location and source.** A new groundwater draw in a declining aquifer can matter locally regardless of the statewide share. Examples include Los Alamos wells falling 1–2 ft per year and the Ogallala under Lea County.
  2. **Water at the power plant.** Water used by gas generation built *for* a campus is not counted in the facility's own figures.
  3. **Consumption vs. withdrawal.** Many data-center figures are consumptive (evaporated). Agricultural withdrawals partly return to rivers and aquifers.

## 6. Albuquerque specifically

### What the draft moratorium (R-26-91) would do

*The following summarizes the draft text, quoting it sparingly. It is not legal advice.*

| Provision | Draft text (section) | Notes |
|---|---|---|
| **Definition** | A building, campus, modular or containerized unit "used or proposed to be used primarily to house, operate, support, cool, power, or maintain" servers, networking, storage, AI, crypto-mining, blockchain, cloud, high-performance computing or "telecommunications switching equipment" (§1) | **Use-based, with no MW, floor-area or water threshold.** It expressly names colocation, enterprise, hyperscale, modular, containerized and crypto-mining facilities |
| **Supporting infrastructure** | Solar, wind, gas, diesel, hydrogen, battery and fuel-cell generation; substations, switchyards, transmission and distribution lines; water wells, water rights infrastructure, cooling towers and wastewater systems, all when "intended primarily to serve a Data Center" (§1(1)–(4)) | Brings a campus's dedicated power and water infrastructure inside the moratorium |
| **Accessory-use exclusion** | Excludes "ordinary computer rooms, server closets, telecommunications rooms" that are "clearly incidental and accessory" to an office, school, hospital, public building, farm, store or small business, *provided* they need no "separate high-capacity energy, water, cooling, utility, or direct supporting infrastructure" (§1) | This is the draft's only size-related test. "High-capacity" is not quantified |
| **Prohibition** | No one may establish, construct, expand, enlarge, commence operation of or "materially modify" a data center. The City accepts no new applications and issues no approvals or permits (§2(A)) | Covers *expansion and modification* of existing facilities, not only new ones |
| **Duration** | Until **1 January 2028**, unless repealed earlier or extended by the Council (§2(B)) | About 12½ months if adopted in December 2026. Compare 18 months in Santa Fe and Sierra counties, and 1 year in Socorro and Grant |
| **Exceptions** | (1) repair and maintenance that does not expand or intensify; (2) emergency work; (3) government emergency, public-safety and "ordinary governmental information technology systems that are not primarily operated as a commercial or industrial Data Center"; (4) telecom, utility and energy infrastructure not primarily serving a data center; (5) existing uses "fully established and in actual operation" before the effective date, if not expanded; (6) vested rights (prior City approval plus substantial change in position); (7) uses the City is preempted from regulating (§2(C)) | Existing facilities may continue but are frozen at their current size |
| **Regulations to follow** | Staff are to begin drafting IDO regulations within four weeks, meet monthly, and coordinate with PNM, NM Gas Co. and ABCWUA. The regulations must address 11 topics at minimum (§3(D)), listed below | Staff are to aim for adoption before the moratorium expires, in line with the IDO's 1 January / 1 July effective dates (§3(E)) |

**The 11 topics the regulations must address (§3(D)), and where this report bears on each**

| # | Topic required by the draft | Relevant evidence in this report |
|---|---|---|
| 1 | Water consumption limits, cooling technology standards, water-use reporting | Section 5; [water comparison page](AGRICULTURE_WATER.md) (dry cooling at Sandia; reclaimed effluent at LANL) |
| 2 | Energy demand assessment, grid capacity analysis, renewable integration | Section 4 (PNM peak 2,264 MW; 5,321 MW of large-load requests) |
| 3 | Siting and compatibility, including equity-centered siting and cumulative burden in environmental-justice communities | Section 3; [web map](https://tyson-swetnam.github.io/nm_data_centers_report/map/) |
| 4 | Noise, heat and other environmental mitigation | not covered |
| 5 | Cumulative impacts (water, aquifer, wastewater, electricity, diesel, air, noise, stormwater, acequias) of nearby data centers "regardless of ownership" | Section 7, campus-aggregation lever |
| 6 | Fiscal impact and infrastructure adequacy | not covered (IRB figures in the inventory) |
| 7 | Ratepayer cost-shifting; backup-generator emissions and noise | Section 4 (utility large-load tariffs) |
| 8 | Solid waste, wastewater, e-waste; decommissioning and financial assurance | not covered |
| 9 | Public disclosure of projected water use, energy use, infrastructure upgrades and incentives | Finding 3: Meta and Google publish no MW figure; section 7, disclosure lever |
| 10 | Limits on confidentiality and non-disclosure agreements | Section 7, disclosure lever |
| 11 | Light, glare and sky-glow standards (with NMED and the Night Sky Protection Act program) | not covered |

**How the draft would apply to each tier in Albuquerque**

| Tier | Albuquerque examples | Inside the §1 definition? | Exceptions that may apply (§2(C)) | Effect while the moratorium is in force |
|---|---|---|---|---|
| **T1** Hyperscale / AI | None in the city | Yes ("hyperscale," "artificial intelligence computing," "server farms"), including dedicated generation, substations, lines and wells | (6) vested rights only | No new applications or permits until 1 January 2028 |
| **T2** Commercial colocation & enterprise | Csquare ABQ1, Molina Healthcare (operating); Connect Albuquerque (10 MW site plan approved July 2024, not built) | Yes ("colocation facilities," "enterprise data centers") | (5) operating sites continue if not expanded; (6) vested rights, which Connect Albuquerque may claim if it can show reliance on its 2024 approval | Operating sites frozen at their current size; Connect Albuquerque depends on a vested-rights determination |
| **T3** Telecom & carrier hotels | H5/505 Marquette, Oso Grande, bigbyte.cc, Southwest Cyberport (the downtown carrier hotels host the ABQIX exchange) | Yes. "Telecommunications switching equipment" and "colocation facilities" are named | (5) continue if not expanded. (4) covers telecom infrastructure *not* primarily serving a data center, such as fiber and towers, but not the carrier hotel itself | No expansion or "material modification" of the state's main interconnection sites until 2028; the scope depends on how "materially modify" is read |
| **T4** National-lab HPC | Sandia Bldg 725 and other Sandia computing (Kirtland AFB) | The definition's terms (high-performance computing) describe it | (7) preemption: federal facilities on federal land are generally outside local land-use authority | Likely unaffected; legal review advised |
| **T5** Academic, health, government | UNM CARC, UNM IT, UNM Hospital, NM DoIT | Depends. Rooms "clearly incidental and accessory" to a school, hospital or public building are excluded *if* they need no separate high-capacity infrastructure. "High-performance computing facilities" are expressly included | (3) government IT not operated as a commercial data center; the draft does not say whether a state university or public hospital counts | Small accessory server rooms are likely excluded. A new or expanded campus HPC facility with dedicated power or cooling could fall inside |

**Terms the draft leaves undefined.** These will largely decide how the draft applies to Tiers 2, 3 and 5:

- "primarily"
- "materially modify"
- "intensify"
- "ordinary"
- "clearly incidental"
- "high-capacity"

Exception (5) also refers to "the effective date of this Ordinance," although the instrument is a resolution.

### Facilities in and around Albuquerque

**What exists within Albuquerque and its immediate area today**

| Category | Facilities | Published scale |
|---|---|---|
| Carrier hotels and colocation (Tier 3/2) | H5/505 Marquette, Csquare ABQ1, Oso Grande, bigbyte.cc, Southwest Cyberport | 8.6 MW utility service (Csquare); over 3 MW available (bigbyte.cc); H5 lists 225,000 sq ft across two facilities but no MW; others not published |
| Enterprise (Tier 2) | Molina Healthcare | 6 MW design (scalable to 12) |
| Planned (Tier 2) | Connect Albuquerque (Oppidan, Westpointe) | 10 MW site plan approved July 2024 |
| University and health (Tier 5) | UNM CARC, UNM IT, UNM Hospital | 0.75 MW (CARC transformer; peak ≈ 0.45 MW) |
| State government (Tier 5) | NM DoIT's Albuquerque data center (location not published) | not published |
| Federal (Tier 4, on Kirtland AFB) | Sandia Bldg 725 and other Sandia computing | 14 MW design (725E) |

- **No proposal of 50 MW or more has been confirmed** in Albuquerque or Bernalillo County.
- **Public concern focuses on a possible site near Kirtland AFB** at 10401 Pocono Rd SE, which a petition opposes. No developer filing for it was found.
- **Bernalillo County's February 2026 resolution is a set of incentive conditions, not a moratorium.** It applies only to projects seeking county incentives such as IRBs. It requires:
  - 100% renewable power (within 2 years of connection)
  - full water offsets
  - in-state hiring floors
  - a wage floor
  - The version as introduced exempted facilities dedicated entirely to research or education ([City Desk ABQ](https://citydesk.org/?p=1756383); [ABQ Journal](https://www.abqjournal.com/news/bernalillo-county-leaders-pass-regulations-for-artificial-intelligence-data-centers/2978906)).

## 7. Definitional options and what they would capture

This section presents options with their tradeoffs and makes **no recommendation**. "Caught" means a facility's *published* MW figure meets the threshold. Inactive and withdrawn projects are excluded.

<!-- BEGIN:thresholds -->
| Size threshold (single facility, published MW) | Precedent | Facilities caught | Operating facilities caught | Public-mission (T4–T5) facilities caught | Tier 1 facilities NOT testable (no published MW) |
|---|---|---|---|---|---|
| ≥ 1 MW | Santa Fe County moratorium (Ord. 2026-06) | 14: Project Jupiter (Stargate), New Era Lea, Roswell Info Park, Zenith Volts Roswell, NTUA Nenahnezad, Site Layer 1 (Hachita), Atterix Raton, Molina Healthcare ABQ, Connect Albuquerque, Csquare ABQ1, bigbyte.cc, LANL Strategic Computing Complex, LANL new supercomputing complex, Sandia Bldg 725 | Molina Healthcare ABQ, Csquare ABQ1, bigbyte.cc, LANL Strategic Computing Complex, Sandia Bldg 725 | LANL Strategic Computing Complex, LANL new supercomputing complex, Sandia Bldg 725 | Meta Los Lunas, Google Project Rancho |
| ≥ 10 MW | El Paso Electric NM Rate 51 large-load tariff | 11: Project Jupiter (Stargate), New Era Lea, Roswell Info Park, Zenith Volts Roswell, NTUA Nenahnezad, Site Layer 1 (Hachita), Atterix Raton, Connect Albuquerque, LANL Strategic Computing Complex, LANL new supercomputing complex, Sandia Bldg 725 | LANL Strategic Computing Complex, Sandia Bldg 725 | LANL Strategic Computing Complex, LANL new supercomputing complex, Sandia Bldg 725 | Meta Los Lunas, Google Project Rancho |
| ≥ 20 MW | Maine LD 307 (vetoed); Oregon POWER Act; NM HB 93 'qualified microgrid' generation floor | 9: Project Jupiter (Stargate), New Era Lea, Roswell Info Park, Zenith Volts Roswell, NTUA Nenahnezad, Site Layer 1 (Hachita), Atterix Raton, LANL Strategic Computing Complex, LANL new supercomputing complex | LANL Strategic Computing Complex | LANL Strategic Computing Complex, LANL new supercomputing complex | Meta Los Lunas, Google Project Rancho |
| ≥ 50 MW | Arizona SB 1380 (proposed); PJM-area model tariffs | 9: Project Jupiter (Stargate), New Era Lea, Roswell Info Park, Zenith Volts Roswell, NTUA Nenahnezad, Site Layer 1 (Hachita), Atterix Raton, LANL Strategic Computing Complex, LANL new supercomputing complex | LANL Strategic Computing Complex | LANL Strategic Computing Complex, LANL new supercomputing complex | Meta Los Lunas, Google Project Rancho |
| ≥ 75 MW | Texas SB 6 (2025) large load | 8: Project Jupiter (Stargate), New Era Lea, Roswell Info Park, Zenith Volts Roswell, NTUA Nenahnezad, Site Layer 1 (Hachita), LANL Strategic Computing Complex, LANL new supercomputing complex | LANL Strategic Computing Complex | LANL Strategic Computing Complex, LANL new supercomputing complex | Meta Los Lunas, Google Project Rancho |
| ≥ 100 MW | Georgia PSC rule (2025); NC, MO definitions | 7: Project Jupiter (Stargate), New Era Lea, Roswell Info Park, Zenith Volts Roswell, NTUA Nenahnezad, Site Layer 1 (Hachita), LANL new supercomputing complex | — | LANL new supercomputing complex | Meta Los Lunas, Google Project Rancho |
<!-- END:thresholds -->

*Table 2. Single-facility size thresholds applied to published figures. Precedents come from the NM PRC's [2026 Large Load Policy & Technical Analysis Survey](https://www.prc.nm.gov/wp-content/uploads/2026/08/Large-Load-Policy-Technical-Analysis-Survey-v-3.0.pdf), the bills cited, and [El Paso Electric's NM tariffs](https://www.nmlegis.gov/handouts/ERDPC%20090826%20Item%204%20EPE%20-%20%20Powering%20Responsible%20and%20Innovative%20Growth%20in%20Southern%20New%20Mexico.pdf).*

**Design levers beyond a single MW number**, with tradeoffs:

| Lever | What it does | Captures / avoids | Tradeoffs |
|---|---|---|---|
| **No threshold** (any "data center facility"); the approach of Albuquerque's draft (§1), which substitutes an accessory-use exclusion | Applies to all facilities | Captures everything, including carrier-hotel upgrades, university server rooms, hospital IT and enterprise sites | Simplest to write. It may halt routine network and institutional upgrades that are unrelated to hyperscale growth |
| **Low MW threshold** (≥1 MW; Santa Fe County) | Excludes only the smallest rooms | Captures commercial colocation, enterprise, and lab HPC | Santa Fe chose 1 MW so a "99 MW" facility could not slip under a 100 MW line. Most Albuquerque colocation would still be covered |
| **Mid / high MW threshold** (20–100 MW) | Targets large loads, in line with utility large-load tariffs | Captures Tier 1 proposals **and** LANL HPC; avoids most Tier 2–3 and all Tier 5 | Facilities that publish no MW (Meta, Google) cannot be tested without a disclosure rule. Phased projects can stay under a line building by building |
| **Campus aggregation** | Counts all buildings and phases on contiguous or commonly owned parcels together (as in Maine LD 307) | Closes phasing and segmentation gaps, e.g. Atterix's 5 + 10–30 + 20 MW phases or multi-building campuses | Requires definitions of common ownership and contiguity |
| **Self-generation trigger** | Applies to facilities with onsite generation ≥ X MW (HB 93 uses ≥20 MW for "qualified microgrids") | Captures Project Jupiter, Roswell, Site Layer 1, NTUA and New Era; avoids grid-served colocation, labs and campuses | Does not reach grid-served hyperscale such as Meta Los Lunas |
| **Purpose / ownership carve-outs** | Exempts telecom interconnection facilities, accredited universities, public hospitals, state and local government, and/or federal facilities | Protects Tiers 3–5 regardless of size | Requires careful definitions. Federal installations on federal land (Sandia on Kirtland AFB, LANL) are generally outside local land-use authority, so legal review is advised |
| **Existing-facility treatment** | Grandfathers operating facilities, or caps their expansion | Avoids stranding existing network and institutional infrastructure | Expansion caps need a baseline, usually the existing utility service |
| **Disclosure requirement** | Requires the MW (IT and utility), water source and volume, and generation plan before approval | Makes every other lever enforceable | Meets resistance where NDAs are common, a practice the governor-elect proposes to ban |

## 8. Data and limitations

- **Third-party listings.** Aggregator listings (datacenters.com, datacentermap, datacenterhawk, Brightlio and others) give MW figures for some Albuquerque facilities that their operators do not publish, for example 20 MW for H5 and 0.6–1 MW for Oso Grande. These figures conflict with one another and could not be confirmed, so they appear only in the inventory notes, never as `power_mw`.
- **Adacen.** The Albuquerque firm Adacen (3500 Access Road C SE) markets a "DATA OASIS" concept with immersion cooling and "pre-grid" power, and works with Sandia on immersion cooling. No operating data center of its own was confirmed, so it is not in the inventory.

- **Mixed power bases.** Published figures include IT load, utility service, onsite generation and developer "capacity." Tier totals are approximate and are *not* electricity demand forecasts.
- **Missing figures.** Meta, Google, Teraplex, most carrier hotels and several public facilities publish no MW. Their absence understates the totals.
- **Approximate locations.** Coordinates for proposed projects are estimates at the level of the project area.
- **The Albuquerque resolution** is analyzed from the draft text posted online. Amendments made at or after the 7 December 2026 meeting, and the outcome of that meeting, are not reflected here.
- **Reconciliation with the US Data Center Map.** That map counts 32 New Mexico facilities. This inventory has 33 entries: it adds federal, university and withdrawn projects, and it omits aggregator-only figures that could not be confirmed (e.g. a 4,960 MW figure for Roswell, and Meta "Buildings 11/12").
  - Following the map's [reuse terms](https://dcmap.us/cite/), its facility data are not republished here. It is cited only for statewide statistics.
- **Infrastructure layers.** Transmission lines, substations, power plants, pipelines and telecom on the web map come from OpenStreetMap (© OpenStreetMap contributors, ODbL), queried through Overpass. OpenInfraMap renders the same data. Volunteers map it, so it can be incomplete or out of date. Plant "output" tags may record nameplate or planned capacity; use EIA-860 for official generation figures.
- **Sources.** Facility rows use primary documents (DOE/NNSA environmental reviews, utility filings, company releases, county and city records), reputable news, PeeringDB and OpenStreetMap. Every row lists its sources. Research notes, including items that could not be verified, are in [`data/notes/`](data/notes/).

## Full inventory

<!-- BEGIN:inventory -->

**Tier 1: Hyperscale / AI campus**

| Facility | Operator | Location | Status | Published power (basis) | Why this tier | Sources |
|---|---|---|---|---|---|---|
| Meta Los Lunas Data Center | Meta (Greater Kudu LLC) | Los Lunas, Valencia Co. | Operational | not published; *estimate ≈ 400 MW* (230–430; medium confidence) | Hyperscale cloud/AI campus (~750 acres, 7+ buildings) with AI expansion under construction. Meta publishes no MW figure; third-party estimates range ~87–400 MW. PNM contracted 290 MW solar + 268 MW storage for 'ongoing expansion load' (PRC Case 25-00048-UT). Permitted water use 163 M gal/yr (HCN). Electrical contractor PASE reports that the buildings it worked on (over 1.5 M sq ft) 'utilize 120+ MW' (Jan 2025); an investment blog cites ~3.8 M sq ft in eight buildings at ~40 MW each (Mar 2026). Neither is a Meta disclosure. | [1](https://www.pnm.com/documents/d/pnm.com/2-executive-summary) [2](https://www.news-bulletin.com/news/los-lunas-meta-data-center-introduces-expansion-dedicated-to-artificial-intelligence/331733) [3](https://www.hcn.org/articles/nukes-and-ai-require-1-4-million-gallons-of-water-a-day-at-new-mexico-lab/) [4](https://www.pase.com/news/pase-celebrates-completion-of-new-mexico-meta-data-centers/) [5](https://www.mmcginvest.com/post/the-desert-becomes-a-data-center-meta-s-3-3-billion-bet-on-los-lunas-new-mexico) |
| Project Jupiter (Stargate New Mexico) | BorderPlex Digital Assets & STACK Infrastructure; Oracle tenant; OpenAI end user | Santa Teresa, Doña Ana Co. | Under construction | 2,450 MW (proposed onsite generation (natural-gas fuel cells); IT load not disclosed) | Multi-GW AI campus on ~1,400 acres with its own gas-fired microgrid; $165B IRB. Earlier plan: 41 gas turbines, ~2.8 GW. Air-quality permit not yet issued (hearing vacated Nov 2026). Location approximate. | [1](https://www.abqjournal.com/business/project-jupiter-developers-revise-plan-swapping-gas-turbines-for-fuel-cell-system/3031145) [2](https://www.abqjournal.com/business/doa-ana-county-approves-historic-165b-bond-for-data-center/680373) [3](https://www.abqjournal.com/news/project-jupiter-air-permit-faces-new-delay/3157572) [4](https://openai.com/index/five-new-stargate-sites/) [5](https://searchlightnm.org/new-mexico-lawmakers-draft-data-center-ground-rules-for-2027-session/) |
| New Era Lea AI campus | New Era Energy & Digital | near Caprock, Lea Co. | Planned | 7,000 MW (announced generation (≥2 GW gas + ≥5 GW nuclear)) | Announced 'up to 7 GW' campus on ~3,500-acre land option. Land option only; no county action reported. Location approximate. | [1](https://www.businesswire.com/news/home/20251106765936/en) [2](https://www.abqjournal.com/business/texas-company-eyes-lea-county-for-data-center-campus/2902150) |
| Zenith Volts Roswell Data Center | Zenith Volts Corp. | south of Roswell, Chaves Co. | Planned | 1,250 MW (announced power capacity (off-grid solar + battery + gas)) | County-approved off-grid campus, 1.25 GW+, $11.7B. County approval Aug 2025; target Nov 2027; no tenant. ABQJ reports 1.3 GW. Location approximate. | [1](https://www.newswire.ca/news-releases/zenith-volts-corp-secures-county-approval-for-scalable-data-center-20-miles-south-of-roswell-nm-targeting-operation-by-november-2027-822035978.html) [2](https://www.abqjournal.com/business/chaves-county-approves-data-center-project-amid-rising-demand-for-computing-infrastructure/2896546) |
| Roswell Information Park | Roswell Information Park LLC | Roswell, Chaves Co. | Planned | 700 MW (planned phase-1 gas generation (developer cites ~6 GW eventual)) | Developer-proposed gas-powered campus; 700 MW first phase. No tenants named; IRB not finalized. Aggregator figure of 4,960 MW not found in primary sources. Location approximate. | [1](https://www.abqjournal.com/business/data-center-developers-are-eyeing-new-mexico-will-they-be-welcomed/3147510) |
| NTUA Nenahnezad Energy Park data center | Navajo Tribal Utility Authority & Lion Point Capital | near Fruitland, San Juan Co. | Planned | 700 MW (proposed data center load on onsite generation) | ~700 MW data center proposed within a 599-acre energy park. Navajo Nation Naabik'íyáti' Committee rejected the lease 4-12 on Nov 12, 2026; full Council vote pending. Location approximate. | [1](https://searchlightnm.org/navajo-nation-council-to-weigh-data-center-in-san-juan-county/) |
| Site Layer 1 (Hachita) | Site Layer 1 LLC / Granite Renewables | near Hachita, Grant Co. | Planned | 301 MW (onsite generation in public notice (32 × 9.4 MW gas engines)) | Proposed gas-powered campus on an ~8,000-acre ranch. Prompted Grant County's 1-year moratorium (Oct 2026). MW figure reported via news summary; spot-check. Location approximate. | [1](https://searchlightnm.org/grant-county-residents-raise-alarm-over-secretive-proposed-data-center/) [2](https://www.abqjournal.com/news/grant-county-enacts-new-mexicos-latest-data-center-moratorium/3147278) |
| Google Project Rancho | Google | near Hobbs, Lea Co. | Planned | not published; *estimate ≈ 700 MW* (450–1,000; low confidence) | Hyperscale campus: 2 × 900,000 sq ft buildings on ~1,890 acres; $130B IRB. MW not disclosed. IRB approved Nov 19, 2026; NM AG inquiry opened Nov 23, 2026. Operations 2H 2029. Up to 28 AF/yr water per building in operation. Location approximate. | [1](https://blog.google/innovation-and-ai/infrastructure-and-cloud/global-network/lea-county-new-mexico/) [2](https://www.abqjournal.com/news/lea-county-approves-130-billion-google-data-center-deal/3166583) [3](https://www.abqjournal.com/news/ag-opens-inquiry-into-googles-data-center-in-lea-county/3168116) |
| Green Data Socorro campus | Green Data (with NM Tech, withdrawn) | Socorro–Magdalena, Socorro Co. | Inactive | 2,000 MW (developer claim ('2 gigawatts')) | Proposed ~10,000-acre solar + data center campus. Halted June 2, 2026; Socorro County adopted a 1-year moratorium June 9, 2026. Location approximate. | [1](https://www.abqjournal.com/news/developer-plans-worlds-largest-green-data-center-in-socorro/3023420) [2](https://www.newsfromthestates.com/article/new-mexico-county-adopts-yearlong-data-center-moratorium) |
| Teraplex Gallup Tradeport | Teraplex Data Centers | Gallup, McKinley Co. | Inactive | not published | Proposed ~330-acre self-powered campus (gas + solar). Withdrawn; MW never disclosed. Location approximate. | [1](https://www.abqjournal.com/news/nm-counties-pass-data-center-moratoriums-what-next/3146749) |

**Tier 2: Commercial colocation & enterprise**

| Facility | Operator | Location | Status | Published power (basis) | Why this tier | Sources |
|---|---|---|---|---|---|---|
| Csquare ABQ1 | Csquare (formerly Cyxtera) | Albuquerque, Bernalillo Co. | Operational | 8.6 MW (utility service capacity (UPS 1.8 MW; generators 5 MW)) | Downtown multi-tenant colocation. 400 Tijeras Ave NW (ABQ1-A and ABQ1-B). 12,921 sq ft raised floor. A third-party listing (datacenterhawk) gives 1,868 kW critical power for both halves. 12 networks on PeeringDB. | [1](https://csquare.com/data-centers/albuquerque) [2](https://www.peeringdb.com/fac/4047) [3](https://brightlio.com/albuquerque-data-center-colocation/) [4](https://www.datacenterhawk.com/marketplace/providers/centersquare/400-tijeras-avenue-nw/abq1-a-b) |
| Molina Healthcare data center | Molina Healthcare | Albuquerque, Bernalillo Co. | Operational | 6 MW (design capacity (scalable to 12 MW)) | Single-company enterprise data center. 10,300 sq ft raised floor; LEED Gold. | [1](https://www.arconational.com/molina-healthcare-albuquerque-new-mexico/) |
| Connect Albuquerque (Westpointe) | Oppidan | Albuquerque, Bernalillo Co. | Planned | 10 MW (approved site plan) | Speculative colocation/enterprise building on ~8 acres. Site plan approved July 2024; last city inspection record Dec 2025; operating status unconfirmed. Location approximate. | [1](https://documents.cabq.gov/planning/development-facilitation-team/PR-2020-004747_SI-2024-00451_July_24_2024_Notice_of_Decision.pdf) |
| Atterix Raton Data Center | Atterix LLC | Raton, Colfax Co. | Paused | 55 MW (maximum of phased plan (5 + 10–30 + 20 MW)) | Mid-scale AI/commercial proposal reusing a former retail building. Feasibility MOU (Feb 2026) appears to have lapsed; 'paused' per trackers. | [1](https://www.santafenewmexican.com/news/business/ai-data-center-proposal-in-raton-draws-opposition/article_605c80c8-0a7f-4726-b790-3e2d96f882ed.html) |
| Green Data / Aetherion at Spaceport America | Green Data / Aetherion | Spaceport America, Sierra Co. | Inactive | 5 MW (proposed (~4–5 MW)) | Small proposal on state trust land. Rejected by the State Land Commissioner Sept 3, 2026; prompted Sierra County's 18-month moratorium. | [1](https://www.abqjournal.com/news/sierra-county-enacts-18-month-data-center-moratorium/3086595) |

**Tier 3: Telecom, carrier hotel & network edge**

| Facility | Operator | Location | Status | Published power (basis) | Why this tier | Sources |
|---|---|---|---|---|---|---|
| bigbyte.cc (123 Central) | bigbyte.cc Corp. | Albuquerque, Bernalillo Co. | Operational | 3 MW (available capacity stated by operator ('over 3MW available')) | Small colocation and ABQIX exchange point. 123 Central Ave NW. Over 200 W/sq ft; every space includes at least 2.4 kW. | [1](https://www.bigbyte.cc/) [2](https://www.peeringdb.com/fac/8736) [3](https://www.bigbyte.cc/copy-of-connectivity) |
| H5 Albuquerque (505 Marquette) | H5 Data Centers | Albuquerque, Bernalillo Co. | Operational | not published; *estimate ≈ 1.5 MW* (1–3; low confidence) | Main NM carrier hotel: ~20 networks, ABQIX and UNM's Albuquerque GigaPoP. H5 lists '225,000 SF of colocation space across two facilities', 2N UPS and 48-hour diesel backup, but no MW figure. Third-party listings cite figures from 1.5 to 20 MW that could not be confirmed, so none is used here. | [1](https://h5datacenters.com/albuquerque-data-center.html) [2](https://www.peeringdb.com/fac/5092) [3](https://abqg.unm.edu/) |
| Oso Grande | Oso Grande Technologies | Albuquerque, Bernalillo Co. | Operational | not published; *estimate ≈ 0.8 MW* (0.4–1.7; medium confidence) | Local colocation and ABQIX exchange point (since 1984). 725 6th St NW. Operator publishes no MW. A third-party listing (datacenterhawk) gives 600 kW of planned colocation capacity in ~60,000 sq ft; another lists 1 MW 'fully built-out'. Neither is confirmed by the operator. | [1](https://www.osogrande.com/) [2](https://www.peeringdb.com/ix/3322) |
| Southwest Cyberport | Southwest Cyberport | Albuquerque, Bernalillo Co. | Operational | not published; *estimate ≈ 0.05 MW* (0.02–0.15; low confidence) | Local ISP / hosting facility. Regional ISP offering colocated servers; company address 5021 Indian School Rd NE, Suite 600. Facility MW not published. | [1](https://www.peeringdb.com/fac/8874) [2](https://www.openstreetmap.org/node/1825907839) [3](https://www.swcp.com/) |
| Lumen Santa Teresa 1 | Lumen Technologies | Santa Teresa, Doña Ana Co. | Operational | not published; *estimate ≈ 0.3 MW* (0.15–0.5; low confidence) | Carrier network facility (former Level 3) serving the El Paso market. Square footage from a directory listing. | [1](https://www.peeringdb.com/) [2](https://www.openstreetmap.org/) |
| Lumen (CenturyLink) Las Cruces facility | Lumen (CenturyLink) | Las Cruces, Doña Ana Co. | Operational | not published | Telecom carrier data facility. Mapped in OpenStreetMap as telecom=data_center. | [1](https://www.openstreetmap.org/way/1235255415) |
| Plateau Clovis data center | Plateau Telecommunications | Clovis, Curry Co. | Operational | not published; *estimate ≈ 0.25 MW* (0.1–0.5; low confidence) | Rural telecom co-op colocation. Announced 2019; current status not published. Location approximate. | [1](https://www.plateautel.com/itservicestc) |
| NTUA Shiprock data center | Navajo Tribal Utility Authority | Shiprock, San Juan Co. | Operational | not published; *estimate ≈ 0.8 MW* (0.4–2.2; low confidence) | Tribal-utility Tier III colocation and network facility. Not a large-load project. | [1](https://www.publicpower.org/periodical/article/navajo-tribal-utility-authority-details-data-center-project) |

**Tier 4: DOE / NNSA national laboratory HPC**

| Facility | Operator | Location | Status | Published power (basis) | Why this tier | Sources |
|---|---|---|---|---|---|---|
| LANL Strategic Computing Complex (Metropolis Center) | Los Alamos National Laboratory (NNSA) | Los Alamos, Los Alamos Co. | Operational | 80 MW (required electrical service, 80 MVA (draft EA-2199)) | National-security supercomputing (Crossroads, Venado). Cooled entirely with reclaimed SERF effluent (~47 M gal in 2023). Lab-wide data-center cooling ≈25% of LANL's 300 M gal (FY2023). Load could reach 2–4× current within 5–10 years. Gross area reported 290–303k sq ft. | [1](https://www.energy.gov/sites/default/files/2023-11/draft-ea-2199-epcu-project-2023-11_0.pdf) [2](https://www.osti.gov/servlets/purl/2433993) [3](https://www.energy.gov/sites/default/files/2024-09/LANL%20EPCU%20Factsheet_final.pdf) |
| Sandia National Laboratories Building 725 (725E/725W) | Sandia National Laboratories (NNSA) | Albuquerque (Kirtland AFB), Bernalillo Co. | Operational | 14 MW (725E IT design capacity at full buildout) | National-security HPC (Astra, Manzano, Attaway). Typical draw: Astra ~1.2 MW, Manzano ~0.72 MW, Attaway ~0.6 MW. LEED v4 Gold; 250 kW on-site PV; thermosyphons saved 554,000 gal in first six months. | [1](https://datacenters.lbl.gov/sites/default/files/2023-02/Sandia%20Labs_Holistic%20Data%20Center%20Design.pdf) [2](https://www.sandia.gov/labnews/2020/06/19/leedv4-gold/) [3](https://newsreleases.sandia.gov/supercomputing_water/) |
| White Sands Missile Range Information Systems Facility | U.S. Army, White Sands Missile Range | White Sands, Doña Ana Co. | Operational | not published; *estimate ≈ 1 MW* (0.5–2; low confidence) | Installation network data center (federal). Construction scheduled 2021–2023; current status not published. Grouped with federal facilities. | [1](https://www.army.mil/article/246981/wsmr_moves_forward_with_plans_to_build_state_of_the_art_information_systems_facility) [2](https://www.openstreetmap.org/way/1519367009) |
| LANL additional supercomputing complex (planned) | Los Alamos National Laboratory (NNSA) | Los Alamos, Los Alamos Co. | Planned | 100 MW (planned service, 60 MVA by 2030 rising to 100 MVA (draft SWEIS factsheet)) | Approved ~100,000 sq ft AI/HPC complex. Approved in the March 2026 Site-Wide EIS Record of Decision; up to 162 M gal/yr evaporative cooling. Site location not published (marker approximate). | [1](https://www.energy.gov/sites/default/files/2025-02/expanded-operations-eis-0552-lanl-site-wide-2025-02.pdf) [2](https://www.energy.gov/sites/default/files/2026-03/rod-eis-0552-lanl-site-wide-2026-03.pdf) [3](https://www.hcn.org/articles/nukes-and-ai-require-1-4-million-gallons-of-water-a-day-at-new-mexico-lab/) |

**Tier 5: Academic, tribal & government IT / HPC**

| Facility | Operator | Location | Status | Published power (basis) | Why this tier | Sources |
|---|---|---|---|---|---|---|
| UNM Center for Advanced Research Computing (CARC) | University of New Mexico | Albuquerque, Bernalillo Co. | Operational | 0.75 MW (building transformer rating (750 kVA); current peak load about 0.45 MW, beyond the 270 kVA UPS) | University research HPC. University research HPC. Clusters Easley and Hopper; 100 Gbps to ESnet via the Albuquerque GigaPoP. Transformer rating and peak load provided by UNM (December 2026); the published facilities page lists the 270 kVA UPS. Location approximate. | [1](https://carc.unm.edu/about-carc/facilities-description.html) |
| NMSU ICT Building data center | New Mexico State University | Las Cruces, Doña Ana Co. | Operational | 0.28 MW (measured peak demand (2012)) | University enterprise IT and research computing (Discovery cluster). Location approximate. | [1](https://architect.nmsu.edu/documents/NMSU-Data-Center-Master-Plan.pdf) [2](https://hpc.nmsu.edu/home/resources/discovery/) |
| UNM IT Data Center | University of New Mexico | Albuquerque, Bernalillo Co. | Operational | not published; *estimate ≈ 0.5 MW* (0.25–1; low confidence) | University enterprise IT and departmental colocation. | [1](https://it.unm.edu/sla/Datacenter-Server-Colocation-SLA-1605.pdf) [2](https://www.openstreetmap.org/node/12387534800) |
| UNM Hospital data center | UNM Hospital | Albuquerque, Bernalillo Co. | Operational | not published; *estimate ≈ 0.4 MW* (0.2–0.8; low confidence) | Public academic-hospital IT. Mapped in OpenStreetMap. | [1](https://www.openstreetmap.org/node/14086231277) |
| New Mexico Tech data center (NMTHPC) | New Mexico Institute of Mining and Technology | Socorro, Socorro Co. | Operational | not published; *estimate ≈ 0.15 MW* (0.07–0.3; low confidence) | University research HPC (NSF MRI award 2320162). Location approximate. | [1](https://www.nmt.edu/research/computing/nmthpc.php) |
| State of New Mexico Data Center (John F. Simms Building) | NM Department of Information Technology | Santa Fe, Santa Fe Co. | Operational | not published; *estimate ≈ 0.5 MW* (0.25–1; low confidence) | State government enterprise IT. DoIT operates two data centers: one in the Simms Building and one in Albuquerque. | [1](https://www.doit.nm.gov/about-the-department/) [2](https://www.openstreetmap.org/way/318069356) |
<!-- END:inventory -->

## Sources and attribution

- **US Data Center Map,** data as of Dec 2026. https://dcmap.us (statewide statistics only).
- **IM3 Open Source Data Center Atlas:** Mongird, K., Vernon, C., Burleyson, C., Akdemir, K. Z., Rice, J. (2026). v2026.11.02. MSD-LIVE. https://doi.org/10.57931/17054299 (ODbL). This report queried the same upstream OpenStreetMap features directly: `scripts/fetch_osm.py`.
- **IM3 Projected US Data Center Locations:** Mongird, K., Burleyson, C., Akdemir, K. Z., Vernon, C., Rice, J. (2026). v1.1. MSD-LIVE. https://doi.org/10.57931/3020186 (CC BY 4.0). Cited for context; it models future siting under growth scenarios.
- **OpenStreetMap:** © OpenStreetMap contributors, ODbL.
- **Lawrence Berkeley National Laboratory:** Shehabi, A. et al. (2024). *2024 United States Data Center Energy Usage Report.* LBNL-2001637.
- Facility- and policy-level sources are linked inline and in the inventory.

## Disclaimer

This information is based on publicly available data and news reporting. The views represented are those of the author, Tyson Swetnam, and not those of the University of New Mexico or its Board of Regents. This website is intended to be informational only.

*Text and figures: CC BY 4.0. OpenStreetMap-derived data: ODbL. See [LICENSE](LICENSE).*
