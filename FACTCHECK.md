# Fact-check log

*Newspaper-standard review of every factual statement in the report, the agricultural water page, the data files, the README and the website and map text. Data as of 6 December 2026.*

## How the review worked

- **Claims ledger.** The text was split into checkable claims: numbers, dates, names, votes, quoted legal text and causal statements. Analysis was checked for whether it follows from cited facts.
- **Verification.** Each claim was checked against its cited source first. When the cited page failed or did not support the claim, a better public source was sought. Pages that refused automated access were not bypassed; another source was used instead.
- **Second check.** Every correction that changed a number or name was re-checked by opening the source directly (PeeringDB API, NASS 2024 Agricultural Statistics, NMOSE TR-56 Table 9, Meta's 2025 Environmental Data Index, the Oso Grande site flyer, the Santa Fe New Mexican on Atterix, the ABQ Journal on Teraplex and E2B4, the Army on WSMR, and the posted R-26-91 draft).
- **Spot check.** Eight randomly chosen SUPPORTED claims were re-opened at their sources. Six were fully confirmed (B29, A71, D49, A38, D34, C46). Two were only partly confirmed in this pass: for C68 the NMSU H-504 page was reached but the 4.00 AF/acre rate was not located in it, and for A36 the Senate roll call confirms the failed cloture vote but not the bill's provisions.
- **Policy.** Clear errors were corrected at the source CSV or text, and generated tables were rebuilt. Unsupported claims were **not** removed until the author approved; the author's decisions are listed under *Flagged items: author decisions*.

## Summary

- **Claims checked:** 422 in the text and data, plus 13 best-guess power estimates.
- **Verdicts:** supported 291, partly 106, corrected 15, unsupported 5, contradicted 3, blocked 2.
- **Actions:** 21 corrected, 90 clarified (attribution, hedging or scope), 14 resolved by author decision, 6 open, 291 supported as written.

## Corrections that change a number, name or finding

| ID | Correction |
|---|---|
| D59 | Csquare: 12 → 3 network records on PeeringDB (checked via the PeeringDB API). |
| E05 | H5 third-party range: 1.5–20 MW → 1.5–42 MW (Inflect listing checked). |
| C82 | Corn: 70,000 acres was wrong (NASS 2024: 47,000 grain + 49,000 silage harvested, checked). The crop table now uses USDA's 2023 irrigated acres and rates instead: 74,164 acres × 1.4 = ~103,800 AF. |
| C83 | Cotton: 35,000 acres was wrong (NASS 2024: 44,700 harvested, checked). The crop table now uses USDA's 2023 irrigated acres and rates: 24,509 acres × 1.7 = ~41,700 AF. |
| ALF | Alfalfa basis: the water page used 4.2 AF/acre (NMSU WTF4, Elephant Butte Irrigation District deliveries) as if statewide. It now uses USDA's 2023 NM average of 2.7 AF/acre applied. Alfalfa-acre equivalents rise about 55% (LANL projected site-wide: ~370 → ~570 acres); statewide alfalfa water is ~346,000 AF on 128,151 irrigated acres (was 630,000 AF on 150,000 acres). The ~900× agriculture-to-data-center ratio uses NMOSE totals and is unchanged. |
| C52 | Meta does publish measured Los Lunas withdrawal: 252 ML in 2024 (~204 AF), checked in Meta's 2025 Environmental Data Index. |
| C76 | Same as C52. |
| C78 | Reach table replaced with 2020 county totals from TR-56 Appendix B Table 9 (checked). |
| D47 | Atterix: '55 MW maximum' → largest single site up to 30 MW; three sites total 55 MW (Santa Fe New Mexican, checked). |
| D78 | Atterix's power_mw set to 30 MW, so it drops out of the ≥50 MW row (9 → 8); ≥20 MW unchanged. |
| E07 | Oso Grande: operator flyer lists 1,000 kVA utility inputs, 750 + 350 kW generators, >750 kVA UPS (checked). Note corrected; whether to treat this as a published figure is an open author decision. |
| E16 | Plateau: dead link replaced; operator page markets colocation (checked), so 'Operational' stands. |
| D21 | Roswell operator: 'Roswell Information Park LLC' → E2B4 (ABQ Journal, checked). |
| A88 | Grant County instrument: 'Not stated' → ordinance approved 4–1. |
| A64 | Removed the misquoted 'material modification'; noted the permit bar's unqualified 'modification' (§2(A)(3)), checked against the draft. |
| A25 | Sandia: 'thermosyphon coolers saved' → 'the first thermosyphon cooler saved'. |
| B15 | Synergy: 'about 19' → 'about 20 (21 as of August 2026)'. |
| D80 | Zenith Volts added to the self-generation lever's captured list. |
| E50 | Adacen: now says DCD (2024) reports an Albuquerque data center, size not published; not yet in the inventory. |
| B42 | Jupiter illustration recomputed at the proposed 1,600 MW cap: ~14,000 GWh, ~46% of 2024 retail sales ('more than half' removed). |
| E77 | Checked against the posted draft text: the accessory-room exclusion is in §1; summary wording narrowed for T5. |
| E78 | Checked against the posted draft text (§2(C)(5)–(6)); 'Under construction' sites now get the vested-rights message too. |

## Conclusions affected (author decision)

These findings do not show a clear error with a single correct replacement, but they change how strongly a headline can be stated. The text now carries scoping language; the author should decide whether to restate the headlines.

- **Water headline (~900×).** The ratio counts four facilities with disclosed figures. A developer projection for the NTUA Nenahnezad park (~2.5 million gal/day, ~2,800 AF/yr; Searchlight New Mexico) is not counted; with it the ratio is roughly 490×, still about 0.2% of agricultural withdrawals. (C41, C43)
- **Water per acre.** "Campuses use less water per acre than crops" holds for the three campuses with disclosed figures, but the NTUA projection (~4.7 AF/acre) would exceed crop rates. (C48)
- **LANL double counting.** The SWEIS does not itemize its 504 million gal/yr projection, so the new complex's ~100 million gallons of non-potable water may lie outside it. If so, the de-duplicated total is ~3,610 AF and the ratio ~820×. (C55, C87)
- **Jupiter vs. state electricity sales.** "More than half" assumed 80% of 2,450 MW, above the proposed 1,600 MW operating cap; the text now uses the cap (~46%). (B34, B42)
- **Mixed bases.** Hero tiles, Table 1, Table 2 and the Albuquerque GWh illustration add figures of different kinds (onsite generation, utility service, MVA ratings, transformer ratings). Labels now say so. (B22, D79, E68–E70, E79)
- **Meta: testable or not?** Meta publishes no capacity or peak MW, but its 2025 Environmental Data Index reports 1,143,067 MWh used at Los Lunas in 2024 (units checked), an average of about 130 MW. Its peak must be at least that, so on Meta's own disclosure it would exceed every threshold in Table 2 (up to 100 MW). Table 2 still lists Meta as not testable (no published MW); the caption and Findings 1 and 3 now say this. The author should decide whether to treat the implied average as a published figure. (found during consolidation)
- **Oso Grande: published or estimated?** The operator's flyer lists redundant 1,000 kVA utility inputs. By the rule used for Csquare (utility service) and UNM CARC (transformer rating), that could be a published 1.0 MW figure; it is currently shown as an estimate (≈0.8 MW). (E07)

## Flagged items: author decisions (6 December 2026)

These claims lacked support in the first pass. The author reviewed each one; the table shows what was found and what was done.

| ID | Location | Original claim | Issue found | Resolution |
|---|---|---|---|---|
| A89 | row Colfax County | Moratorium on data centers; adopted 2026-09; 1 year | Colfax County moratorium: the cited source does not mention it; only a July 2026 introduction was found. | Removed (author approved): Colfax dropped from the moratoria list and the local-measures table and map. |
| E48 | §8 Adacen | Adacen markets 'pre-grid' power | Adacen "pre-grid" power: phrase not found in any source. | Kept and cited: Adacen's website says "pre-grid electricity for uninterrupted data center operations" (adacen.com/vision); quoted verbatim, not paraphrased. |
| C70 | §4 per-acre table | Corn 3.00, chile 3.00, other hay 3.00, winter wheat 2.00, wine grapes 1.75 AF/ac | Per-acre rates for corn, chile, other hay, winter wheat and wine grapes have no cited source (now labeled as rough values). | Replaced: all crop rates now come from USDA NASS's 2023 Irrigation and Water Management Survey, Table 39 (NM average water applied per acre): corn 1.4, other hay 1.3, wheat 1.3, vegetables (used for chile) 3.2. Wine grapes dropped (USDA reports only a combined orchards/vineyards/nut-tree category). |
| D42 | Teraplex Gallup/tier_rationale | ~330-acre self-powered campus (gas + solar) | Teraplex "~330-acre" campus: no source found (a radio report mentions 2,400 acres discussed, seen only in search results). | Kept with citation and asterisk: ~330 acres as reported by the Navajo Times (May 2026) and Source NM (Apr 2026); no Teraplex website states it. |
| E03 | H5 / 505 Marquette: tier_rationale | UNM's Albuquerque GigaPoP is at 505 Marquette | H5 hosts "UNM's Albuquerque GigaPoP": the cited ABQG page does not give the location. | Kept with citation: UNM's ABQG brief (Aug 2021) lists 505 Marquette (cross-connect via landlord H5) and 400 Tijeras (Csquare) as GigaPoP locations. A further location the author named is not stated in any public source found, so it is not added. |
| C66 | §4 per-acre table | Pecans (mature) 4.25 AF/ac | Pecans at 4.25 AF/acre: no direct source (an analyst midpoint of 4.0–4.5). | Replaced: orchards, vineyards and nut trees at the USDA 2023 NM average of 3.5 AF/acre (mostly pecans); NMSU H-652 (mature orchard ET 57 in, 4.75 AF/acre) cited for context. |
| C69 | §4 per-acre table | Sports turf warm-season 3.25 AF/ac | Warm-season turf at 3.25 AF/acre exceeds NMSU H-504 ET (2.4–2.8). | Replaced: warm-season turf at 2.44 AF/acre (29.25 in ET, Albuquerque) and cool-season at 3.82 (45.8 in), NMSU Circular 660. |
| C96 | row: Chile statewide | 24,000 AF; 8,000 ac x 3.0 AF/ac | Chile rate (3.0 AF/acre) has no source. | Replaced: chile at the USDA vegetable average (3.2 AF/acre), within NMSU H-230's 2.5–4 AF/acre for furrow-irrigated chile. |
| C93 | row: Project Jupiter | acre_feet 1200; land_acres 1400; roughly half of proposed 2,400 AF right | Project Jupiter's ~1,400-acre campus area (used in the per-acre comparison) lacks a source in the water table. | Kept with citation: ~1,400 acres per the Albuquerque Journal (Sept 2025; Oct 2026). The project website (projectjupitertogether.com) is linked but gives no acreage. |
| C100 | row: Pecans statewide | 212,500 AF; 50,000 ac x 4.25 | Same as C66 (pecan rate). | Replaced (see C66): statewide row is now orchards, vineyards & nut trees, 70,695 irrigated acres × 3.5 = ~247,400 AF (USDA 2023). |
| C71 | §4 per-acre table | Campus values: Jupiter 0.86, Meta 0.67, Google 0.03 AF/ac | Meta's per-acre figure rests on the permitted 500 AF and a tracker-only 750 acres; on measured 2024 use it would be ~0.27 AF/acre. | Kept by author decision: Meta is expanding the Los Lunas campus; the permitted figure and tracker acreage stay, attributed. |
| E52 | §8 Albuquerque resolution | Analyzed from draft text; 7 December 2026 meeting | Link the exact web location of the posted R-26-91 draft (author to supply). | Linked: the draft was posted on the City Council's Legistar site (link offline when checked 6 Dec 2026). |
| C84 | §6 crop table | Winter wheat ~60,000 irrigated of 145,000 harvested | Irrigated wheat acreage (~60,000) is now labeled the author's estimate. | Resolved: the author's irrigated-wheat estimate was replaced by USDA's 2023 irrigated acreage (24,190 acres). |
| C91 | row: Meta Los Lunas | acre_feet 500; land_acres 750; 163 M gal/yr permitted | Meta acreage (~750) comes only from third-party trackers; now attributed in the inventory, not yet in the water table. | Resolved: Meta's ~750 acres is now attributed to data-center trackers in the water page's per-acre note. |

## Open items

| ID | Note |
|---|---|
| D20 | New Era Lea is coded 'Planned' but holds only a land option (noted in the row). Status left unchanged. |
| D31 | Google blog gives no specifics; the row's specifics already rest on the ABQ Journal. |
| E18 | Shiprock location is not in the cited APPA article; a Navajo Times source is needed. |
| C95 | Golf acreage (~5,600) is now labeled an estimate; still unsourced. |
| C85 | Same as C95. |
| A02 | 'Four orders of magnitude' holds using NMSU's published 0.28 MW peak as well as UNM's figure; CARC figure now attributed to UNM. |

## Best-guess power estimates

These figures size map icons only (with a ≈ badge) and appear in the inventory as estimates. They are never used in the report's threshold tables or Figure 1. Source URLs were checked to load, except the Data Center Map listing for Lumen Santa Teresa, which refused automated access (HTTP 429). Bases were rewritten where a cited page did not support the stated method (e.g. bare home pages were replaced with specific listings, Google's analog now cites Meta's announced Hyperion campus, and Meta's contracted 1,175 MW renewables / 368 MW storage now cites the PRC legislative handout, checked).

| Facility | Estimate (range) | Confidence | Basis |
|---|---|---|---|
| Meta Los Lunas | ≈400 MW (230–430) | medium | Contracted power at buildout: PNM has contracted 1,175 MW of renewables and 368 MW of storage for Meta through PRC Case 25-00048-UT (Meta's own fact sheet lists 1,465 MW and 488 MW). Matching annual energy at typical win… |
| Google Project Rancho | ≈700 MW (450–1000) | low | Floor-area analog only: Google's two ~900,000 sq ft buildings (~1.8 M sq ft) scaled by Meta's Hyperion campus in Louisiana (announced as ~4 M sq ft for more than 2 GW), giving ~900 MW; range widened for unknown density a… |
| H5 / 505 Marquette | ≈1.5 MW (1.0–3.0) | low | Floor area x density: a third-party listing reports ~10,000 sq ft of raised floor, more than doubled in 2020; assumed 10,000-20,000 sq ft at 100-150 W/sq ft. The 225,000 sq ft figure is the gross space across two buildin… |
| Oso Grande | ≈0.8 MW (0.4–1.7) | medium | Operator flyer lists more than 750 kVA of UPS (5 x 150 kVA plus a 150 kVA system), redundant 1,000 kVA utility inputs and 750 + 350 kW generators; assumed ~50% UPS utilization x PUE 1.6. |
| Southwest Cyberport | ≈0.05 MW (0.02–0.15) | low | Analog: the ISP's colocation is rack-level service in an office suite (5021 Indian School Rd NE); assumed a few racks. |
| Lumen Santa Teresa | ≈0.3 MW (0.15–0.5) | low | Floor area x density: ~5,073 sq ft total (directory listing); assumed 50-100 W/sq ft gross for a network point of presence. |
| Plateau Clovis | ≈0.25 MW (0.1–0.5) | low | Analog: small 'concurrently maintainable' co-op colocation opened 2019, size not published; assumed 2,000-5,000 sq ft at 50-100 W/sq ft. |
| NTUA Shiprock | ≈0.8 MW (0.4–2.25) | low | Backup generation sets a ceiling: four 750 kW generators at N+1 (2.25 MW design), shared with the network operations center; assumed 35-50% loading. |
| WSMR Info Systems Facility | ≈1.0 MW (0.5–2.0) | low | Floor area x density: 56,268 sq ft mixed-use building; assumed 15-25% server/storage space at 50-100 W/sq ft plus building load. |
| UNM IT Data Center | ≈0.5 MW (0.25–1.0) | low | Analog: typical university enterprise data center; UNM publishes no size or capacity. |
| UNMH data center | ≈0.4 MW (0.2–0.8) | low | Analog: academic medical center enterprise data center; existence mapped in OpenStreetMap; size not published. |
| NM Tech data center | ≈0.15 MW (0.07–0.3) | low | Equipment count: NMTHPC's published node list (~22 nodes incl. 3 GPU nodes, ~40 kW IT) plus other campus IT, x PUE 1.6. |
| NM State Data Center (Simms) | ≈0.5 MW (0.25–1.0) | low | Analog: state-government enterprise data center (Colorado's ~5,000 sq ft state data center); DoIT publishes no capacity. The 71,425 sq ft figure is the whole Simms Building. |

## Full ledger

Verdicts: SUPPORTED (source confirms), PARTLY (source confirms part, or wording overstates), CORRECTED (source gives a different figure), UNSUPPORTED (no source found), CONTRADICTED (source says otherwise), BLOCKED (source could not be reached). *Action* records what was done.

| ID | Location | Claim (abridged) | Verdict | Action | Source checked |
|---|---|---|---|---|---|
| A01 | Exec summary, bullet 1 (line 13) | a 1,200 sq ft university research room served by a 0.75 MW building transformer (peak load about 0.45 MW) | PARTLY | Clarified | [link](https://carc.unm.edu/about-carc/facilities-description.html) |
| A02 | Exec summary, lead (line 11) | "Data center" covers facilities that differ by more than four orders of magnitude | PARTLY | Open | data/nm_data_centers.csv; data/tier_summary.csv (i… |
| A03 | Exec summary, bullet 2 (line 14) | downtown Albuquerque carrier hotels where the state's internet networks interconnect | SUPPORTED | — | [link](https://www.peeringdb.com/ix/3322) |
| A04 | Exec summary, bullet 3 (line 15) | national-laboratory supercomputers drawing tens of megawatts | SUPPORTED | — | [link](https://www.energy.gov/sites/default/files/2023-11/draft-ea-2199-epcu-project-2023-11_0.pdf) |
| A05 | Exec summary, bullet 4 (line 16) | proposed AI campuses that would generate 0.7–7 GW of their own power on thousands of acres | PARTLY | Clarified | data/nm_data_centers.csv; data/tier_summary.csv (i… |
| A06 | Exec summary (line 18) | This report sorts 33 existing, proposed and withdrawn New Mexico facilities into five tiers | SUPPORTED | — | data/nm_data_centers.csv; data/tier_summary.csv (i… |
| A07 | Finding 1 (line 23) | Tier 1 projects with published figures add up to about 12.4 GW of announced or onsite generating capacity | PARTLY | Clarified | data/nm_data_centers.csv; data/tier_summary.csv (i… |
| A08 | Finding 1 (line 22) | The gigawatt-scale load is all proposed, and nearly all of it is outside Albuquerque | PARTLY | Clarified | data/nm_data_centers.csv; data/tier_summary.csv (i… |
| A09 | Finding 1 (line 24) | more than five times PNM's all-time system peak (2,264 MW, August 2026) | SUPPORTED | — | [link](https://www.abqjournal.com/business/new-mexicos-power-grid-hits-all-time-high-amid-punishing-heat/3098905) |
| A10 | Finding 1 (line 24) | roughly equal to all generating capacity in New Mexico (11,887 MW, EIA 2024) | SUPPORTED | — | [link](https://www.eia.gov/electricity/state/newmexico/) |
| A11 | Finding 1 (line 25) | The projects are in Doña Ana, Lea, Chaves, San Juan and Grant counties | SUPPORTED | — | data/nm_data_centers.csv; data/tier_summary.csv (i… |
| A12 | Finding 1 (line 26) | New Mexico's only operating hyperscale campus is Meta in Los Lunas (Valencia County). Meta does not publish it… | SUPPORTED | — | [link](https://www.pase.com/news/pase-celebrates-completion-of-new-mexico-meta-data-centers/) |
| A13 | Finding 2 (lines 27–29) | Inside the city: Downtown carrier hotels and colocation (H5/505 Marquette, Csquare, Oso Grande, bigbyte.cc). T… | PARTLY | Clarified | [link](https://www.peeringdb.com/ix/3322) |
| A14 | Finding 2 (line 30) | A few enterprise sites, such as Molina Healthcare (6 MW design) | SUPPORTED | — | [link](https://www.arconational.com/molina-healthcare-albuquerque-new-mexico/) |
| A15 | Finding 2 (lines 27, 32) | Inside the city: ... Sandia's supercomputers. These sit on Kirtland Air Force Base, which is federal land. | PARTLY | Clarified | Census cb_2024_35_place_500k (repo data/raw/census… |
| A16 | Finding 2 (line 33) | No confirmed proposal of 50 MW or more has been reported in Albuquerque or Bernalillo County. A 10 MW speculat… | SUPPORTED | — | [link](https://documents.cabq.gov/planning/development-facilitation-team/PR-2020-004747_SI-2024-00451_July_24_2024_Notice_of_Decision.pdf) |
| A17 | Finding 3 (line 35) | LANL's Strategic Computing Complex requires 80 MVA | SUPPORTED | — | [link](https://www.energy.gov/sites/default/files/2023-11/draft-ea-2199-epcu-project-2023-11_0.pdf) |
| A18 | Finding 3 (line 36) | A second LANL supercomputing complex was approved in March 2026, planned for 60–100 MVA | SUPPORTED | — | [link](https://www.energy.gov/sites/default/files/2026-03/rod-eis-0552-lanl-site-wide-2026-03.pdf) |
| A19 | Finding 3 (line 37) | Both would be caught by the 20, 50 and 75 MW thresholds used elsewhere. The new complex would also be caught a… | PARTLY | Clarified | EA-2199; SWEIS factsheet |
| A20 | Finding 3 (line 38) | the two largest private campuses that have been approved or built (Meta Los Lunas and Google's Project Rancho)… | PARTLY | Clarified | [link](https://blog.google/innovation-and-ai/infrastructure-and-cloud/global-network/lea-county-new-mexico/) |
| A21 | Finding 3 (line 38) | For Meta, the only figure is from its electrical contractor, who reports "120+ MW" for the buildings it worked… | SUPPORTED | — | [link](https://www.pase.com/news/pase-celebrates-completion-of-new-mexico-meta-data-centers/) |
| A22 | Finding 3 (line 38) | A MW threshold therefore needs a disclosure requirement to be enforceable | SUPPORTED | — |  |
| A23 | Finding 4 (line 39) | The Tier 1 proposals rely on self-built gas generation: Project Jupiter, Roswell, Hachita, NTUA, and New Era (… | SUPPORTED | — | [link](https://www.abqjournal.com/business/project-jupiter-developers-revise-plan-swapping-gas-turbines-for-fuel-cell-system/3031145) |
| A24 | Finding 4 (line 40) | LANL's supercomputer runs on 100% reclaimed effluent | SUPPORTED | — | [link](https://www.osti.gov/servlets/purl/2433993) |
| A25 | Finding 4 (line 40) | Sandia's thermosyphon coolers saved 554,000 gallons in their first six months | CORRECTED | Corrected | [link](https://newsreleases.sandia.gov/supercomputing_water/) |
| A26 | Finding 5 (lines 43–44) | R-26-91 defines "data center" by use, with no MW or size threshold. Colocation, enterprise, telecom switching,… | SUPPORTED | — | local draft text: scratchpad/bill/bill.txt (posted… |
| A27 | Finding 5 (line 42) | Albuquerque's proposed moratorium (R-26-91, as posted online) | PARTLY | Clarified | [link](https://www.cabq.gov/council/documents/12-7-26-letter-of-introduction-final.pdf) |
| A28 | Finding 5 (line 45) | It excludes only server rooms that are "clearly incidental and accessory" to another principal use | SUPPORTED | — | local draft text: scratchpad/bill/bill.txt (posted… |
| A29 | Finding 5 (line 46) | It would bar new data centers and expansions until 1 January 2028, with exceptions for existing operating uses… | PARTLY | Clarified | local draft text: scratchpad/bill/bill.txt (posted… |
| A30 | Finding 5 (line 47) | Santa Fe County set its moratorium threshold at 1 MW | SUPPORTED | — | [link](https://www.santafecountynm.gov/news/detail/santa-fe-county-approves-18-month-moratorium-on-data-centers) |
| A31 | Finding 5 (line 48) | The other county moratoria (Socorro, Sierra, Grant, Colfax) and the proposed 2027 state moratorium give no MW … | PARTLY | Clarified | [link](https://searchlightnm.org/new-mexico-lawmakers-draft-data-center-ground-rules-for-2027-session/) |
| A32 | Exec summary closing (line 50) | Section 7 shows, without recommending any option, which facilities each common definition would capture | SUPPORTED | — |  |
| A33 | §1 (line 56) | City Council has before it R-26-91, sponsored by Councilor Nichole Rogers | SUPPORTED | — | [link](https://www.cabq.gov/council/documents/12-7-26-letter-of-introduction-final.pdf) |
| A34 | §1 (line 56) | Title: "Imposing A Moratorium On Development, Approvals, Or Issuance Of Permits For Data Center Facilities; Di… | SUPPORTED | — | [link](https://www.cabq.gov/council/documents/12-7-26-letter-of-introduction-final.pdf) |
| A35 | §1 (line 56) | introduced with immediate action requested and listed for possible final action on 7 December 2026 | SUPPORTED | — | [link](https://www.cabq.gov/council/documents/12-7-26-letter-of-introduction-final.pdf) |
| A36 | §1 (line 58) | Ratepayer Protection Act (H.R. 9340) would require state regulators to consider a standard making large new lo… | SUPPORTED | — | [link](https://www.congress.gov/bill/119th-congress/house-bill/9340) |
| A37 | §1 (line 58) | It passed the House 417–3 on 16 September 2026 | SUPPORTED | — | [link](https://clerk.house.gov/Votes/2026312) |
| A38 | §1 (line 58) | a Senate cloture vote failed on 30 September 2026. It is not law | SUPPORTED | — | [link](https://www.senate.gov/legislative/LIS/roll_call_votes/vote1192/vote_119_2_00254.htm) |
| A39 | §1 (line 59) | lawmakers are drafting 2027-session 'ground rules' (Searchlight New Mexico, 29 Nov 2026) | SUPPORTED | — | [link](https://searchlightnm.org/new-mexico-lawmakers-draft-data-center-ground-rules-for-2027-session/) |
| A40 | §1 (line 60) | an 18-month moratorium on "large-scale" data centers | PARTLY | Clarified | [link](https://searchlightnm.org/new-mexico-lawmakers-draft-data-center-ground-rules-for-2027-session/) |
| A41 | §1 (line 61) | a "hyperscale" accountability bill | SUPPORTED | — | [link](https://searchlightnm.org/new-mexico-lawmakers-draft-data-center-ground-rules-for-2027-session/) |
| A42 | §1 (line 62) | a short outright ban | PARTLY | Clarified | [link](https://searchlightnm.org/new-mexico-lawmakers-draft-data-center-ground-rules-for-2027-session/) |
| A43 | §1 (line 63) | limits on industrial revenue bonds | SUPPORTED | — | [link](https://searchlightnm.org/new-mexico-lawmakers-draft-data-center-ground-rules-for-2027-session/) |
| A44 | §1 (line 64) | Governor-elect: Deb Haaland has pledged a day-one executive order pausing new large-scale projects | SUPPORTED | — | [link](https://searchlightnm.org/new-mexico-lawmakers-draft-data-center-ground-rules-for-2027-session/) |
| A45 | §1 (line 65) | none of these proposals yet defines "large-scale" or "hyperscale." Rep. Micaela Lara Cadena called the definit… | SUPPORTED | — | [link](https://searchlightnm.org/new-mexico-lawmakers-draft-data-center-ground-rules-for-2027-session/) |
| A46 | §6 table, Definition | "used or proposed to be used primarily to house, operate, support, cool, power, or maintain" ... "telecommunic… | SUPPORTED | — | local draft text: scratchpad/bill/bill.txt (posted… |
| A47 | §6 table, Definition notes | Use-based, with no MW, floor-area or water threshold. It expressly names colocation, enterprise, hyperscale, m… | SUPPORTED | — | local draft text: scratchpad/bill/bill.txt (posted… |
| A48 | §6 table, Supporting infrastructure | Solar, wind, gas, diesel, hydrogen, battery and fuel-cell generation; substations, ... water wells, water righ… | SUPPORTED | — | local draft text: scratchpad/bill/bill.txt (posted… |
| A49 | §6 table, Accessory-use exclusion | Excludes "ordinary computer rooms, server closets, telecommunications rooms" that are "clearly incidental and … | SUPPORTED | — | local draft text: scratchpad/bill/bill.txt (posted… |
| A50 | §6 table, Accessory-use notes | This is the draft's only size-related test. "High-capacity" is not quantified | SUPPORTED | — | local draft text: scratchpad/bill/bill.txt (posted… |
| A51 | §6 table, Prohibition | No one may establish, construct, expand, enlarge, commence operation of or "materially modify" a data center. … | SUPPORTED | — | local draft text: scratchpad/bill/bill.txt (posted… |
| A52 | §6 table, Duration | Until 1 January 2028, unless repealed earlier or extended by the Council (§2(B)) | SUPPORTED | — | local draft text: scratchpad/bill/bill.txt (posted… |
| A53 | §6 table, Duration notes | About 12½ months if adopted in December 2026 | PARTLY | Clarified | [link](https://www.cabq.gov/council/documents/12-7-26-council-agenda-final.pdf) |
| A54 | §6 table, Duration notes | Compare 18 months in Santa Fe and Sierra counties, and 1 year in Socorro and Grant | SUPPORTED | — | Santa Fe County release; ABQJ Sierra 3086595; news… |
| A55 | §6 table, Exceptions | (1)–(7) incl. quotes "ordinary governmental information technology systems that are not primarily operated as … | PARTLY | Clarified | local draft text: scratchpad/bill/bill.txt (posted… |
| A56 | §6 table, Exceptions notes | Existing facilities may continue but are frozen at their current size | PARTLY | Clarified | local draft text: scratchpad/bill/bill.txt (posted… |
| A57 | §6 table, Regulations to follow | Staff are to begin drafting IDO regulations within four weeks, meet monthly, coordinate with PNM, NM Gas Co. a… | PARTLY | Clarified | local draft text: scratchpad/bill/bill.txt (posted… |
| A58 | §6 table, Regulations notes | Staff are to aim for adoption before the moratorium expires, in line with the IDO's 1 January / 1 July effecti… | SUPPORTED | — | local draft text: scratchpad/bill/bill.txt (posted… |
| A59 | §6 11-topics table, rows 1–11 | Water limits/cooling/reporting; energy/grid/renewables; siting incl. equity & EJ cumulative burden; noise/heat… | SUPPORTED | — | local draft text: scratchpad/bill/bill.txt (posted… |
| A60 | §6 11-topics table, row 1 evidence | dry cooling at Sandia | PARTLY | Clarified | [link](https://newsreleases.sandia.gov/supercomputing_water/) |
| A61 | §6 tier table, T1 | Inside definition: Yes ("hyperscale," "artificial intelligence computing," "server farms") | SUPPORTED | — | local draft text: scratchpad/bill/bill.txt (posted… |
| A62 | §6 tier table, T2 | Connect Albuquerque (10 MW site plan approved July 2024, not built) | PARTLY | Clarified | [link](https://documents.cabq.gov/planning/development-facilitation-team/PR-2020-004747_SI-2024-00451_July_24_2024_Notice_of_Decision.pdf) |
| A63 | §6 tier table, T3 | "Telecommunications switching equipment" and "colocation facilities" are named; (4) covers telecom infrastruct… | SUPPORTED | — | local draft text: scratchpad/bill/bill.txt (posted… |
| A64 | §6 tier table, T3 effect | No expansion or "material modification"... the scope depends on how "materially modify" is read | CORRECTED | Corrected | local draft text: scratchpad/bill/bill.txt (posted… |
| A65 | §6 tier table, T4 | Likely unaffected; legal review advised | PARTLY | Clarified |  |
| A66 | §6 tier table, T5 | "High-performance computing facilities" are expressly included; (3) government IT; draft does not say whether … | SUPPORTED | — | local draft text: scratchpad/bill/bill.txt (posted… |
| A67 | §6 undefined terms | primarily, materially modify, intensify, ordinary, clearly incidental, high-capacity are undefined | SUPPORTED | — | local draft text: scratchpad/bill/bill.txt (posted… |
| A68 | §6 undefined terms | Exception (5) also refers to "the effective date of this Ordinance," although the instrument is a resolution | SUPPORTED | — | local draft text: scratchpad/bill/bill.txt (posted… |
| A69 | §6 facilities table, carrier/colo | 8.6 MW utility service (Csquare) | SUPPORTED | — | [link](https://csquare.com/data-centers/albuquerque) |
| A70 | §6 facilities table, carrier/colo | over 3 MW available (bigbyte.cc) | SUPPORTED | — | [link](https://www.bigbyte.cc/copy-of-connectivity) |
| A71 | §6 facilities table, carrier/colo | H5 lists 225,000 sq ft across two facilities but no MW | SUPPORTED | — | [link](https://h5datacenters.com/albuquerque-data-center.html) |
| A72 | §6 facilities table, Enterprise | Molina Healthcare 6 MW design (scalable to 12) | SUPPORTED | — | [link](https://www.arconational.com/molina-healthcare-albuquerque-new-mexico/) |
| A73 | §6 facilities table, Planned | Connect Albuquerque (Oppidan, Westpointe): 10 MW site plan approved July 2024 | SUPPORTED | — | [link](https://documents.cabq.gov/planning/development-facilitation-team/PR-2020-004747_SI-2024-00451_July_24_2024_Notice_of_Decision.pdf) |
| A74 | §6 facilities table, Univ/health | UNM CARC: 0.75 MW (CARC transformer; peak ≈ 0.45 MW) | PARTLY | Clarified | [link](https://carc.unm.edu/about-carc/facilities-description.html) |
| A75 | §6 facilities table, State gov | NM DoIT's Albuquerque data center (location not published) | SUPPORTED | — | [link](https://www.doit.nm.gov/about-the-department/) |
| A76 | §6 facilities table, Federal | Sandia Bldg 725: 14 MW design (725E) | SUPPORTED | — | [link](https://datacenters.lbl.gov/sites/default/files/2023-02/Sandia%20Labs_Holistic%20Data%20Center%20Design.pdf) |
| A77 | §6 bullets | Public concern focuses on a possible site near Kirtland AFB at 10401 Pocono Rd SE, which a petition opposes. N… | SUPPORTED | — | [link](https://www.change.org/p/city-of-albuquerque-and-bernalillo-county-stop-data-center-development-in-the-heights) |
| A78 | §6 bullets | Bernalillo County's February 2026 resolution is incentive conditions, not a moratorium; applies only to projec… | SUPPORTED | — | [link](https://www.abqjournal.com/news/bernalillo-county-leaders-pass-regulations-for-artificial-intelligence-data-centers/2978906) |
| A79 | §6 bullets | It requires: 100% renewable power (within 2 years of connection); full water offsets; in-state hiring floors; … | PARTLY | Clarified | [link](https://www.abqjournal.com/news/bernalillo-county-leaders-pass-regulations-for-artificial-intelligence-data-centers/2978906) |
| A80 | §6 bullets | The version as introduced exempted facilities dedicated entirely to research or education | SUPPORTED | — | [link](https://citydesk.org/?p=1756383) |
| A81 | row City of Albuquerque | R-26-91 resolution, Pending, until 2028-01-01, threshold none (use-based; excludes incidental/accessory server… | SUPPORTED | — | [link](https://www.cabq.gov/council/documents/12-7-26-letter-of-introduction-final.pdf) |
| A82 | row City of Albuquerque, scope_notes | Exceptions: existing operating uses (no expansion), vested rights, government IT not commercial, preempted use… | PARTLY | Clarified | local draft text: scratchpad/bill/bill.txt (posted… |
| A83 | row Bernalillo County | 'Holding Data Center Projects Accountable' incentive conditions; Resolution; adopted 2026-02-10 | PARTLY | Clarified | [link](https://www.abqjournal.com/news/bernalillo-county-leaders-pass-regulations-for-artificial-intelligence-data-centers/2978906) |
| A84 | row Bernalillo County, scope_notes | 100% renewable within 2 yrs, full water offsets, in-state hiring, wage floor; introduced version exempted rese… | PARTLY | Clarified | ABQJ 2978906; City Desk 1756383 |
| A85 | row Santa Fe County | Ordinance 2026-06, adopted 2026-06-30, 18 months, 1 MW, threshold lowered from 100 MW | PARTLY | Clarified | [link](https://www.santafecountynm.gov/news/detail/santa-fe-county-approves-18-month-moratorium-on-data-centers) |
| A86 | row Socorro County | Moratorium (unincorporated) on data centers and related infrastructure; adopted 2026-06-09; 1 year; no thresho… | SUPPORTED | — | [link](https://www.newsfromthestates.com/article/new-mexico-county-adopts-yearlong-data-center-moratorium) |
| A87 | row Sierra County | Resolution 2026-51; adopted 2026-07-21; 18 months; 'large-scale'; does not reach state trust land | SUPPORTED | — | [link](https://www.abqjournal.com/news/sierra-county-enacts-18-month-data-center-moratorium/3086595) |
| A88 | row Grant County | instrument 'Not stated'; adopted 2026-10-22; 1 year; data centers and direct supporting infrastructure; follow… | CORRECTED | Corrected | [link](https://www.abqjournal.com/news/grant-county-enacts-new-mexicos-latest-data-center-moratorium/3147278) |
| A89 | row Colfax County | Moratorium on data centers; adopted 2026-09; 1 year | UNSUPPORTED | Resolved | [link](https://www.abqjournal.com/news/nm-counties-pass-data-center-moratoriums-what-next/3146749) |
| A90 | row Lea County | Moratorium rejected 2026-11-19; $130B IRB for Google approved; NM AG inquiry opened 23 Nov 2026 | SUPPORTED | — | [link](https://www.abqjournal.com/news/lea-county-approves-130-billion-google-data-center-deal/3166583) |
| A91 | row Doña Ana County | No moratorium; community monitoring committee for Project Jupiter; $165B IRB approved Sept 2025 | SUPPORTED | — | [link](https://www.abqjournal.com/news/nm-counties-pass-data-center-moratoriums-what-next/3146749) |
| B01 | §2 tier table (l.75-82) | Tier 1 campuses usually serve one tenant (Meta, Google, Oracle/OpenAI) | SUPPORTED | — | [link](https://www.abqjournal.com/business/project-jupiter-developers-revise-plan-swapping-gas-turbines-for-fuel-cell-system/3031145) |
| B02 | §2 tier table (l.75-82) | Tier 1 scale: hundreds of MW to multiple GW, on 300-10,000 acres | SUPPORTED | — | internal CSV; external check in inventory slice |
| B03 | §2 tier table (l.75-82) | Tier 1 often financed with very large IRBs ($130-165 B) | SUPPORTED | — | [link](https://www.abqjournal.com/business/doa-ana-county-approves-historic-165b-bond-for-data-center/680373) |
| B04 | §2 tier table (l.75-82) | Many Tier 1 proposals self-generate with gas (turbines, engines, fuel cells); water use from closed-loop to mu… | SUPPORTED | — | internal CSV; external check in inventory slice |
| B05 | §2 tier table (l.75-82) | Tier 2 about 5-55 MW; examples Csquare 8.6 MW, Molina 6 MW, Connect ABQ 10 MW planned, Atterix Raton 35-55 MW … | SUPPORTED | — | [link](https://csquare.com/data-centers/albuquerque) |
| B06 | §2 tier table (l.75-82) | Tier 3 under ~5 MW (rarely published); bigbyte.cc only published figure | SUPPORTED | — | [link](https://www.bigbyte.cc/copy-of-connectivity) |
| B07 | §2 tier table (l.75-82) | Tier 4 range 14 MW to 100 MVA; LANL SCC 80 MVA | SUPPORTED | — | [link](https://www.energy.gov/sites/default/files/2023-11/draft-ea-2199-epcu-project-2023-11_0.pdf) |
| B08 | §2 tier table (l.75-82) | LANL new supercomputing complex 60-100 MVA, approved 2026 | SUPPORTED | — | [link](https://www.energy.gov/sites/default/files/2025-02/expanded-operations-eis-0552-lanl-site-wide-2025-02.pdf) |
| B09 | §2 tier table (l.75-82) | Sandia Bldg 725 14 MW design | SUPPORTED | — | [link](https://datacenters.lbl.gov/sites/default/files/2023-02/Sandia%20Labs_Holistic%20Data%20Center%20Design.pdf) |
| B10 | §2 tier table (l.75-82) | Tier 5 under 1 MW where published; UNM CARC (270 kVA UPS) | PARTLY | Clarified | [link](https://carc.unm.edu/about-carc/facilities-description.html) |
| B11 | §2 tier table (l.75-82) | NMSU (282 kW peak) | PARTLY | Clarified | [link](https://architect.nmsu.edu/documents/NMSU-Data-Center-Master-Plan.pdf) |
| B12 | §2 industry mapping (l.86-91) | Tiers follow LBNL Table 4.1 classes: telco edge, enterprise/internal, comms service provider, colocation (sm/m… | PARTLY | Clarified | [link](https://eta-publications.lbl.gov/sites/default/files/2024-12/us_data_center_energy_usage_report_lbnl-2001637.pdf) |
| B13 | §2 industry mapping (l.92) | LBNL: space types 'not explicitly defined by size' | SUPPORTED | — | [link](https://eta-publications.lbl.gov/sites/default/files/2024-12/us_data_center_energy_usage_report_lbnl-2001637.pdf) |
| B14 | §2 industry mapping (l.92) | Often-cited hyperscale rule: at least 5,000 servers and 10,000 sq ft | SUPPORTED | — | [link](https://www.ibm.com/think/topics/hyperscale-data-center/) |
| B15 | §2 industry mapping (l.92) | Synergy Research counts only facilities of about 19 large operators | CORRECTED | Corrected | [link](https://techinsights.com/blog/hyperscalers-global-datacenter-capacity-Q1-2026) |
| B16 | §2 industry mapping (l.93) | Typology also uses ownership, purpose, power source, not MW alone | SUPPORTED | — |  |
| B17 | §2 industry mapping (l.94) | US Data Center Map classifies NM's 32 tracked facilities as 17 colocation, 9 hyperscale, 3 research/HPC, 1 oth… | PARTLY | Clarified | [link](https://dcmap.us/states/new-mexico/) |
| B18 | §2 industry mapping (l.94) | This report places more facilities in public-mission tiers 4 and 5 and separates carrier hotels | SUPPORTED | — | data/nm_data_centers.csv |
| B19 | §2 Table 1 T1 | T1: 10 facilities, 1 operating, 7 proposed/UC/paused, 7 with MW, 0.0 MW operating, 12,400.8 MW proposed | SUPPORTED | — | data/nm_data_centers.csv |
| B20 | §2 Table 1 T2 | T2: 5, 2 op, 2 proposed, 5 with MW, 14.6 op, 65.0 proposed | SUPPORTED | — | data/nm_data_centers.csv |
| B21 | §2 Table 1 T3 | T3: 8, 8 op, 0, 1 with MW, 3.0 op | PARTLY | Clarified | data/nm_data_centers.csv |
| B22 | §2 Table 1 T4 | T4: 4, 3 op, 1 planned, 3 with MW, 94.0 op, 100.0 proposed | PARTLY | Clarified | data/nm_data_centers.csv |
| B23 | §2 Table 1 T5 | T5: 6, 6 op, 2 with MW, 1.0 op | SUPPORTED | — | data/nm_data_centers.csv |
| B24 | §2 Figure 1 caption | Facilities with no published figure not shown: Meta, Google Rancho, Teraplex, carrier hotels, several univ/gov… | SUPPORTED | — | internal CSV; external check in inventory slice |
| B25 | §3 Web map blockquote | Web map exists; OSM infra as rendered by OpenInfraMap; transmission >=69 kV animated by inferred direction; si… | SUPPORTED | — | [link](https://tyson-swetnam.github.io/nm_data_centers_report/map/) |
| B26 | §3 bullets | Hyperscale proposals cluster in Lea/Chaves, Santa Teresa, San Juan County and the Bootheel (Grant County) | PARTLY | Clarified | [link](https://searchlightnm.org/grant-county-residents-raise-alarm-over-secretive-proposed-data-center/) |
| B27 | §3 bullets | These places share gas access, cheap land and possible behind-the-meter operation | SUPPORTED | — | data/nm_data_centers.csv |
| B28 | §3 bullets | Albuquerque's facilities are small and concentrated downtown; most sit around 505 Marquette / 400 Tijeras / 72… | PARTLY | Clarified | [link](https://www.peeringdb.com/api/fac?city=Albuquerque) |
| B29 | §4 table | PNM all-time system peak 2,264 MW (Aug 2026) | SUPPORTED | — | [link](https://www.abqjournal.com/business/new-mexicos-power-grid-hits-all-time-high-amid-punishing-heat/3098905) |
| B30 | §4 table | PNM 2025 peak 2,053 MW | SUPPORTED | — | [link](https://www.abqjournal.com/business/pnm-is-charting-a-path-to-100-clean-energy-its-not-a-straight-line/3118846) |
| B31 | §4 table | NM generating capacity (summer 2024) 11,887 MW | SUPPORTED | — | [link](https://www.eia.gov/electricity/state/newmexico/) |
| B32 | §4 table | NM retail sales 2024 30,296 GWh | SUPPORTED | — | [link](https://www.eia.gov/electricity/state/newmexico/) |
| B33 | §4 table | PNM large-load requests received in 2025: 5,321 MW (47% data centers) | SUPPORTED | — | [link](https://www.pnm.com/documents/d/pnm.com/forecasts-demand-markets-) |
| B34 | §4 table | Project Jupiter onsite generation (proposed) 2,450 MW | PARTLY | Clarified | [link](https://www.abqjournal.com/business/project-jupiter-developers-revise-plan-swapping-gas-turbines-for-fuel-cell-system/3031145) |
| B35 | §4 table | LANL site import capacity 116 -> 200 MW after transmission upgrade | SUPPORTED | — | [link](https://www.energy.gov/sites/default/files/2026-03/eis-0552-lanl-site-wide-summary-2026-03.pdf) |
| B36 | §4 table | Sandia Bldg 725E IT design capacity 14 MW | SUPPORTED | — | [link](https://datacenters.lbl.gov/sites/default/files/2023-02/Sandia%20Labs_Holistic%20Data%20Center%20Design.pdf) |
| B37 | §4 table | Csquare ABQ1 utility service 8.6 MW (UPS 1.8 MW; generators 5 MW) | SUPPORTED | — | [link](https://csquare.com/data-centers/albuquerque) |
| B38 | §4 table | bigbyte.cc available capacity over 3 MW | SUPPORTED | — | [link](https://www.bigbyte.cc/copy-of-connectivity) |
| B39 | §4 table | Statewide NM data center use ≈1.6 TWh/yr, about 5.3% of retail sales (ElectricChoice, repeated by AI GridWatch… | PARTLY | Clarified | [link](https://www.electricchoice.com/datacenters/) |
| B40 | §4 table | UNM CARC transformer 0.75 MW (750 kVA); current peak ≈0.45 MW; UPS 270 kVA | PARTLY | Clarified | [link](https://carc.unm.edu/about-carc/facilities-description.html) |
| B41 | §4 ratios | Jupiter generation ≈108% of PNM all-time peak | SUPPORTED | — | computed |
| B42 | §4 ratios | At 80% average, Jupiter would produce ~17,000 GWh/yr, more than half of NM 2024 retail sales | PARTLY | Clarified | [link](https://www.abqjournal.com/business/hearing-officer-rejects-bid-to-toss-revised-project-jupiter-air-permit/3150570) |
| B43 | §4 ratios | Jupiter's actual IT load has not been disclosed | SUPPORTED | — | data/nm_data_centers.csv; ABQJ articles |
| B44 | §4 ratios | ~175x Sandia 725E; ~285x Csquare; ~3,300x CARC transformer | SUPPORTED | — | computed |
| B45 | §4 use bullets | Utilities do not publish metered consumption for individual customers; most figures are capacities | SUPPORTED | — |  |
| B46 | §4 use bullets | Statewide 1.6 TWh ≈5.3% of 30,296 GWh | SUPPORTED | — | computed |
| B47 | §4 use bullets | ElectricChoice counts 26 facilities, states no consumption method; AI GridWatch repeats for 28 facilities, 'pl… | SUPPORTED | — | [link](https://www.electricchoice.com/datacenters/) |
| B48 | §4 use bullets | Meta contractor-reported 120+ MW would use ~1.05 TWh/yr at full load | SUPPORTED | — | [link](https://www.pase.com/news/pase-celebrates-completion-of-new-mexico-meta-data-centers/) |
| B49 | §4 use bullets | An investment blog: eight buildings at ~40 MW each would exceed 1.6 TWh | SUPPORTED | — | [link](https://www.mmcginvest.com/post/the-desert-becomes-a-data-center-meta-s-3-3-billion-bet-on-los-lunas-new-mexico) |
| B50 | §4 use bullets | Four operating ABQ city facilities publish capacity: Csquare 8.6, Molina 6, bigbyte 3, CARC 0.75 = 18.4 MW | PARTLY | Clarified | data/nm_data_centers.csv; docs/map/src/main.js |
| B51 | §4 use bullets | At 50-70% load, ~80-113 GWh/yr, ~0.3% of statewide retail sales | SUPPORTED | — | computed |
| B52 | §4 use bullets | Connect Albuquerque (10 MW) approved but unbuilt; H5 has no published figure | SUPPORTED | — | internal CSV; external check in inventory slice |
| B53 | §4 use bullets | Carriers (Lumen, AT&T, Verizon, T-Mobile, Comcast) do not publish NM electricity use; only national sustainabi… | PARTLY | Clarified |  |
| C01 | §5 Tier 1, bullet 1 | Project Jupiter: up to 2.45 GW of gas fuel cells | SUPPORTED | — | [link](https://www.theregister.com/2026/04/28/oracle_new_mexico_power_fuel_cell_farm/) |
| C02 | §5 Tier 1, bullet 1 | Earlier plan was 41 turbines, 'upward of 2.8 GW' | SUPPORTED | — | [link](https://www.abqjournal.com/business/project-jupiter-permit-applications-forecast-massive-carbon-fuel-use/2932903) |
| C03 | §5 Tier 1, bullet 1 | Roswell Information Park: 700 MW of gas | SUPPORTED | — | [link](https://www.abqjournal.com/business/data-center-developers-are-eyeing-new-mexico-will-they-be-welcomed/3147510) |
| C04 | §5 Tier 1, bullet 1 | Site Layer 1: 32 gas engines, about 301 MW | SUPPORTED | — | [link](https://www.abqjournal.com/news/details-scarce-on-grant-county-data-center-proposal/3138673) |
| C05 | §5 Tier 1, bullet 1 | New Era: 2 GW of gas plus at least 5 GW of nuclear | SUPPORTED | — | [link](https://www.businesswire.com/news/home/20251106765936/en) |
| C06 | §5 Tier 1, bullet 1 | NTUA Nenahnezad: about 700 MW onsite | SUPPORTED | — | [link](https://searchlightnm.org/navajo-nation-council-to-weigh-data-center-in-san-juan-county/) |
| C07 | §5 Tier 1, bullet 1 | Self-generation through microgrids is the defining feature of the 2025-26 proposals | SUPPORTED | — | (above sources) |
| C08 | §5 Tier 1, bullet 2 | HB 93 (2025) 'qualified microgrid' covers self-generation of at least 20 MW | SUPPORTED | — | [link](https://www.nmlegis.gov/Sessions/25%20Regular/final/HB0093.pdf) |
| C09 | §5 Tier 1, bullet 2 | HB 93 exempts these sales from renewable-portfolio counting until 2035 | SUPPORTED | — | [link](https://www.nmlegis.gov/Sessions/25%20Regular/final/HB0093.pdf) |
| C10 | §5 Tier 1, bullet 2 | HB 93 requires net-zero carbon by 2045 | SUPPORTED | — | [link](https://www.nmlegis.gov/Sessions/25%20Regular/final/HB0093.pdf) |
| C11 | §5 Tier 1, water | Google Project Rancho: up to 28 AF/yr per building in operation | SUPPORTED | — | [link](https://www.abqjournal.com/news/lea-county-approves-130-billion-google-data-center-deal/3166583) |
| C12 | §5 Tier 1, water | Meta Los Lunas permitted for 163 million gal/yr, about 500 AF | SUPPORTED | — | [link](https://www.hcn.org/articles/nukes-and-ai-require-1-4-million-gallons-of-water-a-day-at-new-mexico-lab/) |
| C13 | §5 Tier 1, water | In December 2026 Oracle proposed a 2,400 AF water right, keeping roughly half for the project | PARTLY | Clarified | [link](https://www.abqjournal.com/news/oracle-pitches-new-investments-for-project-jupiter-utility-connection/3172827) |
| C14 | §5 Tiers 2-3 | Grid-served with diesel backup; load and water data rarely published | SUPPORTED | — | [link](https://csquare.com/data-centers/albuquerque) |
| C15 | §5 Tiers 2-3 | Csquare: 8.6 MW | SUPPORTED | — | [link](https://csquare.com/data-centers/albuquerque) |
| C16 | §5 Tiers 2-3 | Oso Grande: 1,500 kVA suite feed | SUPPORTED | — | [link](https://www.osogrande.com/) |
| C17 | §5 Tier 4 Sandia | Bldg 725E designed for 14 MW of IT load | SUPPORTED | — | [link](https://datacenters.lbl.gov/sites/default/files/2023-02/Sandia%20Labs_Holistic%20Data%20Center%20Design.pdf) |
| C18 | §5 Tier 4 Sandia | Goal of capturing at least 85% of heat in liquid cooling | SUPPORTED | — | [link](https://datacenters.lbl.gov/sites/default/files/2023-02/Sandia%20Labs_Holistic%20Data%20Center%20Design.pdf) |
| C19 | §5 Tier 4 Sandia | 250 kW onsite solar array | SUPPORTED | — | [link](https://datacenters.lbl.gov/sites/default/files/2023-02/Sandia%20Labs_Holistic%20Data%20Center%20Design.pdf) |
| C20 | §5 Tier 4 Sandia | First thermosyphon saved 554,000 gal and >195,000 kWh in its first six months | SUPPORTED | — | [link](https://newsreleases.sandia.gov/supercomputing_water/) |
| C21 | §5 Tier 4 Sandia | Each unit projected to save >4.2 million gal/yr at full load | SUPPORTED | — | [link](https://newsreleases.sandia.gov/supercomputing_water/) |
| C22 | §5 Tier 4 LANL | LANL used 300 million gallons lab-wide in FY2023, about 25% for data-center cooling | SUPPORTED | — | [link](https://www.osti.gov/servlets/purl/2433993) |
| C23 | §5 Tier 4 LANL | SCC cools entirely with reclaimed effluent: about 47 million gallons in 2023 | PARTLY | Clarified | [link](https://www.osti.gov/servlets/purl/2433993) |
| C24 | §5 Tier 4 LANL | Site power supply 'will reach capacity in 2027' | SUPPORTED | — | [link](https://www.energy.gov/sites/default/files/2024-09/LANL%20EPCU%20Factsheet_final.pdf) |
| C25 | §5 Tier 4 LANL | 14-mile, about 200 MW transmission upgrade | SUPPORTED | — | [link](https://www.energy.gov/sites/default/files/2024-09/LANL%20EPCU%20Factsheet_final.pdf) |
| C26 | §5 Tier 4 LANL | 2026 SWEIS projects about 504 M gal/yr, about 1.4 M gal/day | SUPPORTED | — | [link](https://www.hcn.org/articles/nukes-and-ai-require-1-4-million-gallons-of-water-a-day-at-new-mexico-lab/) |
| C27 | §5 Tier 4 LANL | Includes a new 100,000 sq ft AI supercomputing complex | SUPPORTED | — | [link](https://www.hcn.org/articles/nukes-and-ai-require-1-4-million-gallons-of-water-a-day-at-new-mexico-lab/) |
| C28 | §5 Tier 5 | Academic loads (UNM CARC, NMSU) are a fraction of a megawatt | SUPPORTED | — | [link](https://carc.unm.edu/about-carc/facilities-description.html) |
| C29 | §5 water table | Irrigated agriculture withdrawals 2020: 2,966,697 AF | SUPPORTED | — | [link](https://mainstreamnm.org/wp-content/uploads/2025/01/2020-Water-Use-By-Categories-2020_final_printable.pdf) |
| C30 | §5 water table | MRGCD average diversion ~276,000 AF | SUPPORTED | — | [link](https://www.mrgcd.com/wp-content/uploads/2021/01/MRGCD_Drought_Contingency_Plan_Final_11_19_19.pdf) |
| C31 | §5 water table | LANL projected ~1,547 AF (504 M gal), ~370 acres alfalfa | SUPPORTED | — | [link](https://www.energy.gov/sites/default/files/2026-03/eis-0552-lanl-site-wide-vol-1-2026-03.pdf) |
| C32 | §5 water table | Project Jupiter ~1,200 AF (roughly half of 2,400 AF), ~290 acres | PARTLY | Clarified | [link](https://www.abqjournal.com/news/oracle-pitches-new-investments-for-project-jupiter-utility-connection/3172827) |
| C33 | §5 water table | LANL FY2023 ~921 AF; Meta ~500 AF; LANL new complex ~497 AF (162 M gal); Google ~56 AF; alfalfa equivalents ~2… | SUPPORTED | — | [link](https://www.osti.gov/servlets/purl/2433993) |
| C34 | §5 water table note | Conversions use 325,851 gal/AF | SUPPORTED | — | [link](https://gcsaa.org/docs/default-source/environment/22_waterreport_web.pdf?sfvrsn=862fcd3e_0) |
| C35 | §5 after table | Taken together, the disclosed data-center figures above total about 0.1% of statewide irrigated-ag withdrawals | PARTLY | Clarified | recomputed |
| C36 | §5 local impact 1 | Los Alamos wells falling 1-2 ft per year | SUPPORTED | — | [link](https://www.hcn.org/articles/nukes-and-ai-require-1-4-million-gallons-of-water-a-day-at-new-mexico-lab/) |
| C37 | §5 local impact 1 | Ogallala under Lea County is a declining aquifer | SUPPORTED | — | [link](https://pubs.usgs.gov/publication/sim3044) |
| C38 | §5 local impact 2 | Water used by gas generation built for a campus is not counted in facility figures | SUPPORTED | — | (none needed) |
| C39 | §5 local impact 3 | Many data-center figures are consumptive (evaporated); agricultural withdrawals partly return | PARTLY | Clarified | [link](https://www.mrgcd.com/wp-content/uploads/2021/01/MRGCD_Drought_Contingency_Plan_Final_11_19_19.pdf) |
| C40 | Units box | 1 AF = 325,851 gal; 1,000 AF/yr ≈ 0.89 M gal/day; ~a foot of water over a football field | SUPPORTED | — | [link](https://gcsaa.org/docs/default-source/environment/22_waterreport_web.pdf?sfvrsn=862fcd3e_0) |
| C41 | Summary bullet 1 | Agriculture uses about 900 times more water than all disclosed data-center figures combined | PARTLY | Clarified | [link](https://mainstreamnm.org/wp-content/uploads/2025/01/2020-Water-Use-By-Categories-2020_final_printable.pdf) |
| C42 | Summary bullet 1 | Irrigated agriculture withdrew 2,966,697 AF in 2020, 78% of all withdrawals | SUPPORTED | — | [link](https://mainstreamnm.org/wp-content/uploads/2025/01/2020-Water-Use-By-Categories-2020_final_printable.pdf) |
| C43 | Summary bullet 1; §7 | Disclosed data-center figures total about 3,300 AF/yr (Meta, Jupiter, Google, LANL site-wide) | PARTLY | Clarified | [link](https://searchlightnm.org/navajo-nation-council-to-weigh-data-center-in-san-juan-county/) |
| C44 | Summary bullet 1 | That is about 0.1% of agricultural withdrawals | SUPPORTED | — | recomputed |
| C45 | Summary bullet 2 | Largest single DC figure (LANL projected ~1,547 AF) ≈ 370 acres of alfalfa | SUPPORTED | — | [link](https://www.energy.gov/sites/default/files/2026-03/eis-0552-lanl-site-wide-vol-1-2026-03.pdf) |
| C46 | Summary bullet 2 | Alfalfa uses an estimated 630,000 AF/yr statewide on about 150,000 acres | SUPPORTED | — | [link](https://nmdeptag.nmsu.edu/media/pdf/Ag-Stats-2024.pdf) |
| C47 | Summary bullet 3 | MRGCD diverts ~276,000 AF/yr: ~550x Meta, ~230x Jupiter share | SUPPORTED | — | [link](https://www.mrgcd.com/wp-content/uploads/2021/01/MRGCD_Drought_Contingency_Plan_Final_11_19_19.pdf) |
| C48 | Summary bullet 4; §4 | Per acre, hyperscale campuses use 0.03-0.9 AF/acre vs crops/turf 1.75-4.25 | PARTLY | Clarified | [link](https://searchlightnm.org/navajo-nation-council-to-weigh-data-center-in-san-juan-county/) |
| C49 | §1 chart text | Values span five orders of magnitude, from 56 AF to nearly 3 million AF | PARTLY | Clarified | recomputed |
| C50 | §1 water_glance table | All AF, M gal/yr, M gal/day, share and alfalfa-acre values | SUPPORTED | — | data/water_comparison.csv; recomputed |
| C51 | §1 table note | Alfalfa equivalent uses 4.2 AF/acre (NMSU WTF4 mean 4.22) | SUPPORTED | — | [link](https://pubs.nmsu.edu/water/WTF4/index.html) |
| C52 | §1 notes, Meta | Meta: 163 M gal/yr permitted; 'Meta publishes no measured use' | CONTRADICTED | Corrected | [link](https://www.hcn.org/articles/nukes-and-ai-require-1-4-million-gallons-of-water-a-day-at-new-mexico-lab/) |
| C53 | §1 notes, Jupiter | Oracle proposed a 2,400 AF water right and would keep roughly half | PARTLY | Clarified | [link](https://www.abqjournal.com/news/oracle-pitches-new-investments-for-project-jupiter-utility-connection/3172827) |
| C54 | §1 notes, Google | Up to 28 AF/yr per building in operation; two buildings planned | SUPPORTED | — | [link](https://www.abqjournal.com/news/lea-county-approves-130-billion-google-data-center-deal/3166583) |
| C55 | §1 notes, LANL | 300 M gal FY2023 (~25% DC cooling); SWEIS 504 M gal/yr; new complex up to 162 M gal/yr, included in projection… | PARTLY | Clarified | [link](https://www.osti.gov/servlets/purl/2433993) |
| C56 | §1 notes, Sandia | >4.2 M gal/yr per thermosyphon, about 13 AF | SUPPORTED | — | [link](https://newsreleases.sandia.gov/supercomputing_water/) |
| C57 | §2 waffle | 2020 withdrawals 3,805,077 AF; 1,000 squares of ~3,805 AF; agriculture 780 squares; DC <1 square | SUPPORTED | — | [link](https://mainstreamnm.org/wp-content/uploads/2025/01/2020-Water-Use-By-Categories-2020_final_printable.pdf) |
| C58 | §2 water_statewide table | Nine category volumes and shares (77.97%, 7.88%, 7.42%, 1.72%, 1.49%, 1.49%, 1.01%, 0.79%, 0.23%) | SUPPORTED | — | [link](https://mainstreamnm.org/wp-content/uploads/2025/01/2020-Water-Use-By-Categories-2020_final_printable.pdf) |
| C59 | §2 water_statewide table | All disclosed DC water 3,303 AF = 0.09% of all withdrawals | SUPPORTED | — | recomputed |
| C60 | §2 note | Data centers are not a separate NMOSE category | SUPPORTED | — | [link](https://mainstreamnm.org/wp-content/uploads/2025/01/2020-Water-Use-By-Categories-2020_final_printable.pdf) |
| C61 | §2 Bernalillo table | PWS 101,835; irrigated ag 42,286 (5,557 ac, all MRGCD); commercial 6,317; industrial 2,610; power 302; total 1… | SUPPORTED | — | [link](https://mainstreamnm.org/wp-content/uploads/2025/01/2020-Water-Use-By-Categories-2020_final_printable.pdf) |
| C62 | §2 Bernalillo bullets | Largest computing facility in county is Sandia 725E (14 MW IT design); no disclosed DC approaches these volume… | SUPPORTED | — | [link](https://datacenters.lbl.gov/sites/default/files/2023-02/Sandia%20Labs_Holistic%20Data%20Center%20Design.pdf) |
| C63 | §2 Bernalillo bullets | Meta's 500 AF ≈ 1.2% of Bernalillo ag withdrawals | SUPPORTED | — | recomputed |
| C64 | §3 water_equivalents table | Equivalence multiples (47/20/15 ... 5,933/2,472/1,918) | SUPPORTED | — | recomputed from CSV |
| C65 | §4 per-acre table | Alfalfa 4.20 and cotton 2.50 AF/ac | SUPPORTED | — | [link](https://pubs.nmsu.edu/water/WTF4/index.html) |
| C66 | §4 per-acre table | Pecans (mature) 4.25 AF/ac | PARTLY | Resolved | [link](https://pubs.nmsu.edu/water/WTF4/index.html) |
| C67 | §4 per-acre table | Golf course turf 4.18 AF/ac (GCSAA SW median) | SUPPORTED | — | [link](https://gcsaa.org/docs/default-source/environment/22_waterreport_web.pdf?sfvrsn=862fcd3e_0) |
| C68 | §4 per-acre table | Sports turf cool-season 4.00 AF/ac | SUPPORTED | — | [link](https://pubs.nmsu.edu/_h/H504/index.html) |
| C69 | §4 per-acre table | Sports turf warm-season 3.25 AF/ac | PARTLY | Resolved | [link](https://pubs.nmsu.edu/_h/H504/index.html) |
| C70 | §4 per-acre table | Corn 3.00, chile 3.00, other hay 3.00, winter wheat 2.00, wine grapes 1.75 AF/ac | UNSUPPORTED | Resolved | [link](https://pubs.nmsu.edu/water/WTF4/index.html) |
| C71 | §4 per-acre table | Campus values: Jupiter 0.86, Meta 0.67, Google 0.03 AF/ac | PARTLY | Resolved | [link](https://www.abqjournal.com/news/lea-county-approves-130-billion-google-data-center-deal/3166583) |
| C72 | §5 table, withdrawal | MRGCD diverts ~276,000, delivers ~210,000 to farms; crops consume ~150,000 AF | SUPPORTED | — | [link](https://www.mrgcd.com/wp-content/uploads/2021/01/MRGCD_Drought_Contingency_Plan_Final_11_19_19.pdf) |
| C73 | §5 table, withdrawal | Overstates by ~1.8x for MRGCD; MRGCD crop use ~45x all disclosed DC water | SUPPORTED | — | recomputed |
| C74 | §5 table, source | About half of statewide agricultural water is groundwater | SUPPORTED | — | [link](https://mainstreamnm.org/wp-content/uploads/2025/01/2020-Water-Use-By-Categories-2020_final_printable.pdf) |
| C75 | §5 table, power | Power 65,420 AF statewide | SUPPORTED | — | [link](https://mainstreamnm.org/wp-content/uploads/2025/01/2020-Water-Use-By-Categories-2020_final_printable.pdf) |
| C76 | §5 table, disclosure | NMOSE TR-56 every five years; 'Meta and the commercial facilities publish no measured use' | CONTRADICTED | Corrected | [link](https://mainstreamnm.org/wp-content/uploads/2025/01/2020-Water-Use-By-Categories-2020_final_printable.pdf) |
| C77 | §6 reach table | EBID 90,640 water-righted acres; MRGCD ~60,000 active acres; ~210,000 farm delivery; 276,000 diversion | SUPPORTED | — | [link](https://pubs.nmsu.edu/_circulars/CR590/index.html) |
| C78 | §6 reach table | Reach acreage and water ranges (North ~45-55k ac, 130-180k AF; Middle ~45-50k ac; Lower ~85,000-90,640 ac, 300… | CORRECTED | Corrected | [link](https://mainstreamnm.org/wp-content/uploads/2025/01/2020-Water-Use-By-Categories-2020_final_printable.pdf) |
| C79 | §6 bullets | 2026 Rio Grande Project supply ~236,000 AF; EBID ended its surface season in early July | SUPPORTED | — | [link](https://www.organmountainnews.com/ebid-critically-low-water-supply-2027-planning-2026/) |
| C80 | §6 bullets | Pecan growers pump groundwater to meet demand of 4.0-4.5+ AF/acre | PARTLY | Clarified | [link](https://pubs.nmsu.edu/_h/H636/index.html) |
| C81 | §6 crop table | Alfalfa 150,000; other hay 120,000; pecans ~50,000; chile 8,000 acres | SUPPORTED | — | [link](https://nmdeptag.nmsu.edu/media/pdf/Ag-Stats-2024.pdf) |
| C82 | §6 crop table | Corn (grain and silage) 70,000 acres -> 210,000 AF | CORRECTED | Corrected | [link](https://nmdeptag.nmsu.edu/media/pdf/Ag-Stats-2024.pdf) |
| C83 | §6 crop table | Cotton 35,000 acres -> 87,500 AF | CORRECTED | Corrected | [link](https://nmdeptag.nmsu.edu/media/pdf/Ag-Stats-2024.pdf) |
| C84 | §6 crop table | Winter wheat ~60,000 irrigated of 145,000 harvested | PARTLY | Resolved | [link](https://nmdeptag.nmsu.edu/media/pdf/Ag-Stats-2024.pdf) |
| C85 | §6 crop table | Golf courses (~75), ~5,600 acres x 4.18 = ~23,400 AF | PARTLY | Open | [link](https://mainstreamnm.org/wp-content/uploads/2025/01/2020-Water-Use-By-Categories-2020_final_printable.pdf) |
| C86 | §6 crop footnote | Many NM courses use reclaimed effluent | SUPPORTED | — | [link](https://mainstreamnm.org/wp-content/uploads/2025/01/2020-Water-Use-By-Categories-2020_final_printable.pdf) |
| C87 | §7 method | Dedup total counts Meta 500, Jupiter 1,200, Google 56, LANL projected 1,547; other LANL rows sit inside projec… | PARTLY | Clarified | [link](https://www.energy.gov/sites/default/files/2026-03/eis-0552-lanl-site-wide-vol-1-2026-03.pdf) |
| C88 | row: Google Project Rancho | acre_feet 56; land_acres 1890; basis up to 28 AF/yr per building | SUPPORTED | — | [link](https://www.abqjournal.com/news/lea-county-approves-130-billion-google-data-center-deal/3166583) |
| C89 | row: LANL DC cooling FY2023 | acre_feet 230 (~25% of 300 M gal) | SUPPORTED | — | [link](https://www.osti.gov/servlets/purl/2433993) |
| C90 | row: LANL new supercomputing complex | acre_feet 497; 162 M gal/yr maximum (draft SWEIS) | SUPPORTED | — | [link](https://www.energy.gov/sites/default/files/2025-02/expanded-operations-eis-0552-lanl-site-wide-2025-02.pdf) |
| C91 | row: Meta Los Lunas | acre_feet 500; land_acres 750; 163 M gal/yr permitted | PARTLY | Resolved | [link](https://www.hcn.org/articles/nukes-and-ai-require-1-4-million-gallons-of-water-a-day-at-new-mexico-lab/) |
| C92 | row: LANL site-wide FY2023 | acre_feet 921 (300 M gal), consumption | SUPPORTED | — | [link](https://www.osti.gov/servlets/purl/2433993) |
| C93 | row: Project Jupiter | acre_feet 1200; land_acres 1400; roughly half of proposed 2,400 AF right | PARTLY | Resolved | [link](https://www.abqjournal.com/news/oracle-pitches-new-investments-for-project-jupiter-utility-connection/3172827) |
| C94 | row: LANL site-wide projected | acre_feet 1547 (504 M gal/yr) | SUPPORTED | — | [link](https://www.hcn.org/articles/nukes-and-ai-require-1-4-million-gallons-of-water-a-day-at-new-mexico-lab/) |
| C95 | row: Golf courses statewide | 23,400 AF; 5,600 ac; 4.18 AF/ac GCSAA SW median | PARTLY | Open | [link](https://gcsaa.org/docs/default-source/environment/22_waterreport_web.pdf?sfvrsn=862fcd3e_0) |
| C96 | row: Chile statewide | 24,000 AF; 8,000 ac x 3.0 AF/ac | PARTLY | Resolved | [link](https://nmdeptag.nmsu.edu/media/pdf/Ag-Stats-2024.pdf) |
| C97 | row: Bernalillo County irrigated ag | 42,286 AF; 5,557 ac | SUPPORTED | — | [link](https://mainstreamnm.org/wp-content/uploads/2025/01/2020-Water-Use-By-Categories-2020_final_printable.pdf) |
| C98 | rows: Commercial, Power, Bernalillo PWS, PWS state… | 56,627; 65,420; 101,835; 299,803 AF | SUPPORTED | — | [link](https://mainstreamnm.org/wp-content/uploads/2025/01/2020-Water-Use-By-Categories-2020_final_printable.pdf) |
| C99 | rows: MRGCD crop use; MRGCD diversion | 150,000 AF and 276,000 AF (2013-2017); 60,000 ac | SUPPORTED | — | [link](https://www.mrgcd.com/wp-content/uploads/2021/01/MRGCD_Drought_Contingency_Plan_Final_11_19_19.pdf) |
| C100 | row: Pecans statewide | 212,500 AF; 50,000 ac x 4.25 | PARTLY | Resolved | [link](https://nmdeptag.nmsu.edu/media/pdf/Ag-Stats-2024.pdf) |
| C101 | row: Alfalfa statewide | 630,000 AF; 150,000 ac x 4.2 | SUPPORTED | — | [link](https://nmdeptag.nmsu.edu/media/pdf/Ag-Stats-2024.pdf) |
| C102 | row: Irrigated agriculture statewide | 2,966,697 AF; 786,192 ac | SUPPORTED | — | [link](https://mainstreamnm.org/wp-content/uploads/2025/01/2020-Water-Use-By-Categories-2020_final_printable.pdf) |
| C103 | §5 table, Source row | Data centers draw mostly from new groundwater wells or municipal supply; LANL uses reclaimed effluent at the S… | PARTLY | Clarified | [link](https://www.abqjournal.com/news/lea-county-approves-130-billion-google-data-center-deal/3166583) |
| C104 | §5 table, Timing row | Data-center demand is constant year-round, peaks in summer, and does not drop in drought years | SUPPORTED | — | [link](https://www.osti.gov/servlets/purl/2433993) |
| C105 | §5 table, Water rights row | Transfers from agriculture to data centers move existing use rather than adding new use | SUPPORTED | — | (none) |
| C106 | §1 notes, last bullet | Tier 2/3/5 Albuquerque facilities publish no water figures; most are small, grid-served rooms, many air-cooled | SUPPORTED | — | [link](https://carc.unm.edu/about-carc/facilities-description.html) |
| D01 | Project Jupiter (Stargate)/operator | BorderPlex Digital Assets & STACK Infrastructure; Oracle tenant; OpenAI end user | SUPPORTED | — | [link](https://www.abqjournal.com/business/doa-ana-county-approves-historic-165b-bond-for-data-center/680373) |
| D02 | Project Jupiter (Stargate)/location | Santa Teresa, Doña Ana County | SUPPORTED | — | [link](https://www.abqjournal.com/business/doa-ana-county-approves-historic-165b-bond-for-data-center/680373) |
| D03 | Project Jupiter (Stargate)/status | Under construction | SUPPORTED | — | [link](https://www.abqjournal.com/news/project-jupiter-air-permit-faces-new-delay/3157572) |
| D04 | Project Jupiter (Stargate)/power_mw | 2,450 MW proposed onsite natural-gas fuel-cell generation | SUPPORTED | — | [link](https://www.abqjournal.com/business/project-jupiter-developers-revise-plan-swapping-gas-turbines-for-fuel-cell-system/3031145) |
| D05 | Project Jupiter (Stargate)/tier_rationale | ~1,400 acres; $165B IRB | SUPPORTED | — | [link](https://searchlightnm.org/new-mexico-lawmakers-draft-data-center-ground-rules-for-2027-session/) |
| D06 | Project Jupiter (Stargate)/notes | Earlier plan: 41 gas turbines, ~2.8 GW | SUPPORTED | — | [link](https://www.abqjournal.com/business/project-jupiter-developers-revise-plan-swapping-gas-turbines-for-fuel-cell-system/3031145) |
| D07 | Project Jupiter (Stargate)/notes | Notes current as of Dec 2026 (self-supplied microgrid) | PARTLY | Clarified | [link](https://www.abqjournal.com/news/oracle-pitches-new-investments-for-project-jupiter-utility-connection/3172827) |
| D08 | Project Jupiter (Stargate)/notes | Air-quality permit not yet issued (hearing vacated Nov 2026) | SUPPORTED | — | [link](https://www.abqjournal.com/news/project-jupiter-air-permit-faces-new-delay/3157572) |
| D09 | Meta Los Lunas/operator | Meta (Greater Kudu LLC) | SUPPORTED | — | [link](https://www.news-bulletin.com/news/los-lunas-meta-data-center-introduces-expansion-dedicated-to-artificial-intelligence/331733) |
| D10 | Meta Los Lunas/status | Operational | SUPPORTED | — | [link](https://www.news-bulletin.com/news/los-lunas-meta-data-center-introduces-expansion-dedicated-to-artificial-intelligence/331733) |
| D11 | Meta Los Lunas/tier_rationale | ~750 acres, 7+ buildings, AI expansion under construction | PARTLY | Clarified | [link](https://www.news-bulletin.com/news/los-lunas-meta-data-center-introduces-expansion-dedicated-to-artificial-intelligence/331733) |
| D12 | Meta Los Lunas/notes | Third-party estimates range ~87-400 MW | PARTLY | Clarified | (none of cited source_urls) |
| D13 | Meta Los Lunas/notes | PNM contracted 290 MW solar + 268 MW storage for 'ongoing expansion load' (PRC Case 25-00048-UT) | SUPPORTED | — | [link](https://www.pnm.com/documents/d/pnm.com/2-executive-summary) |
| D14 | Meta Los Lunas/notes | Permitted water use 163 M gal/yr (HCN) | SUPPORTED | — | [link](https://www.hcn.org/articles/nukes-and-ai-require-1-4-million-gallons-of-water-a-day-at-new-mexico-lab/) |
| D15 | Meta Los Lunas/notes | PASE: buildings >1.5M sq ft 'utilize 120+ MW' (Jan 2025) | SUPPORTED | — | [link](https://www.pase.com/news/pase-celebrates-completion-of-new-mexico-meta-data-centers/) |
| D16 | Meta Los Lunas/notes | Investment blog: ~3.8M sq ft, eight buildings, ~40 MW each (Mar 2026) | SUPPORTED | — | [link](https://www.mmcginvest.com/post/the-desert-becomes-a-data-center-meta-s-3-3-billion-bet-on-los-lunas-new-mexico) |
| D17 | New Era Lea/operator+location | New Era Energy & Digital; near Caprock, Lea County | SUPPORTED | — | [link](https://www.abqjournal.com/business/texas-company-eyes-lea-county-for-data-center-campus/2902150) |
| D18 | New Era Lea/power_mw | 7,000 MW; ≥2 GW gas + ≥5 GW nuclear | SUPPORTED | — | [link](https://www.abqjournal.com/business/texas-company-eyes-lea-county-for-data-center-campus/2902150) |
| D19 | New Era Lea/tier_rationale+notes | Up to 7 GW on ~3,500-acre land option; no county action | SUPPORTED | — | [link](https://www.abqjournal.com/business/texas-company-eyes-lea-county-for-data-center-campus/2902150) |
| D20 | New Era Lea/status | Planned | PARTLY | Open | [link](https://www.abqjournal.com/business/texas-company-eyes-lea-county-for-data-center-campus/2902150) |
| D21 | Roswell Info Park/operator | Roswell Information Park LLC | CORRECTED | Corrected | [link](https://www.abqjournal.com/business/data-center-developers-are-eyeing-new-mexico-will-they-be-welcomed/3147510) |
| D22 | Roswell Info Park/power_mw | 700 MW phase-1 gas generation; ~6 GW eventual | SUPPORTED | — | [link](https://www.abqjournal.com/business/data-center-developers-are-eyeing-new-mexico-will-they-be-welcomed/3147510) |
| D23 | Roswell Info Park/notes | No tenants named; IRB not finalized | SUPPORTED | — | [link](https://www.abqjournal.com/business/data-center-developers-are-eyeing-new-mexico-will-they-be-welcomed/3147510) |
| D24 | Zenith Volts Roswell/power_mw | 1,250 MW off-grid solar + battery + gas | SUPPORTED | — | [link](https://www.newswire.ca/news-releases/zenith-volts-corp-secures-county-approval-for-scalable-data-center-20-miles-south-of-roswell-nm-targeting-operation-by-november-2027-822035978.html) |
| D25 | Zenith Volts Roswell/tier_rationale | County-approved; $11.7B | SUPPORTED | — | [link](https://www.abqjournal.com/business/chaves-county-approves-data-center-project-amid-rising-demand-for-computing-infrastructure/2896546) |
| D26 | Zenith Volts Roswell/notes | County approval Aug 2025; target Nov 2027; no tenant; ABQJ reports 1.3 GW | SUPPORTED | — | [link](https://www.newswire.ca/news-releases/zenith-volts-corp-secures-county-approval-for-scalable-data-center-20-miles-south-of-roswell-nm-targeting-operation-by-november-2027-822035978.html) |
| D27 | Google Project Rancho/sqft+tier_rationale | 2 × 900,000 sq ft on ~1,890 acres; $130B IRB | SUPPORTED | — | [link](https://www.abqjournal.com/news/lea-county-approves-130-billion-google-data-center-deal/3166583) |
| D28 | Google Project Rancho/notes | IRB approved Nov 19, 2026 | SUPPORTED | — | [link](https://www.abqjournal.com/news/lea-county-approves-130-billion-google-data-center-deal/3166583) |
| D29 | Google Project Rancho/notes | NM AG inquiry opened Nov 23, 2026 | SUPPORTED | — | [link](https://www.abqjournal.com/news/ag-opens-inquiry-into-googles-data-center-in-lea-county/3168116) |
| D30 | Google Project Rancho/notes | MW not disclosed; operations 2H 2029; up to 28 AF/yr water per building | SUPPORTED | — | [link](https://www.abqjournal.com/news/lea-county-approves-130-billion-google-data-center-deal/3166583) |
| D31 | Google Project Rancho/source_urls | Google blog cited for project details | PARTLY | Open | [link](https://blog.google/innovation-and-ai/infrastructure-and-cloud/global-network/lea-county-new-mexico/) |
| D32 | NTUA Nenahnezad/operator+location | NTUA & Lion Point Capital; near Fruitland, San Juan County | SUPPORTED | — | [link](https://searchlightnm.org/navajo-nation-council-to-weigh-data-center-in-san-juan-county/) |
| D33 | NTUA Nenahnezad/power_mw | ~700 MW data center on onsite generation within 599-acre park | SUPPORTED | — | [link](https://searchlightnm.org/navajo-nation-council-to-weigh-data-center-in-san-juan-county/) |
| D34 | NTUA Nenahnezad/notes | Naabik'íyáti' Committee rejected lease 4-12 on Nov 12, 2026; full Council vote pending | SUPPORTED | — | [link](https://searchlightnm.org/navajo-nation-council-to-weigh-data-center-in-san-juan-county/) |
| D35 | Site Layer 1 (Hachita)/operator | Site Layer 1 LLC / Granite Renewables | SUPPORTED | — | [link](https://searchlightnm.org/grant-county-residents-raise-alarm-over-secretive-proposed-data-center/) |
| D36 | Site Layer 1 (Hachita)/power_mw | 300.8 MW = 32 × 9.4 MW gas engines (public notice) | SUPPORTED | — | [link](https://searchlightnm.org/grant-county-residents-raise-alarm-over-secretive-proposed-data-center/) |
| D37 | Site Layer 1 (Hachita)/tier_rationale | ~8,000-acre ranch | SUPPORTED | — | [link](https://www.abqjournal.com/news/details-scarce-on-grant-county-data-center-proposal/3138673) |
| D38 | Site Layer 1 (Hachita)/notes | Prompted Grant County 1-year moratorium (Oct 2026) | SUPPORTED | — | [link](https://www.abqjournal.com/news/grant-county-enacts-new-mexicos-latest-data-center-moratorium/3147278) |
| D39 | Green Data Socorro/power_mw | 2,000 MW developer claim | SUPPORTED | — | [link](https://www.abqjournal.com/news/developer-plans-worlds-largest-green-data-center-in-socorro/3023420) |
| D40 | Green Data Socorro/tier_rationale+city | ~10,000-acre solar + data center, Socorro-Magdalena | SUPPORTED | — | [link](https://www.newsfromthestates.com/article/new-mexico-county-adopts-yearlong-data-center-moratorium) |
| D41 | Green Data Socorro/notes | Halted June 2, 2026; 1-year moratorium June 9, 2026 | SUPPORTED | — | [link](https://www.newsfromthestates.com/article/new-mexico-county-adopts-yearlong-data-center-moratorium) |
| D42 | Teraplex Gallup/tier_rationale | ~330-acre self-powered campus (gas + solar) | UNSUPPORTED | Resolved | [link](https://www.abqjournal.com/news/nm-counties-pass-data-center-moratoriums-what-next/3146749) |
| D43 | Teraplex Gallup/status+notes | Inactive; withdrawn; MW never disclosed | SUPPORTED | — | [link](https://www.abqjournal.com/business/data-center-developers-are-eyeing-new-mexico-will-they-be-welcomed/3147510) |
| D44 | Teraplex Gallup/source_urls | Cited source supports the row | UNSUPPORTED | Corrected | [link](https://www.abqjournal.com/news/nm-counties-pass-data-center-moratoriums-what-next/3146749) |
| D45 | Atterix Raton/operator+building | Atterix LLC; reuses former retail building | SUPPORTED | — | [link](https://www.santafenewmexican.com/news/business/ai-data-center-proposal-in-raton-draws-opposition/article_605c80c8-0a7f-4726-b790-3e2d96f882ed.html) |
| D46 | Atterix Raton/sqft | 45,000 sq ft | PARTLY | Clarified | [link](https://www.santafenewmexican.com/news/business/ai-data-center-proposal-in-raton-draws-opposition/article_605c80c8-0a7f-4726-b790-3e2d96f882ed.html) |
| D47 | Atterix Raton/power_mw | 55 MW = max of phased plan (5 + 10-30 + 20 MW) | CORRECTED | Corrected | [link](https://www.santafenewmexican.com/news/business/ai-data-center-proposal-in-raton-draws-opposition/article_605c80c8-0a7f-4726-b790-3e2d96f882ed.html) |
| D48 | Atterix Raton/notes | Feasibility MOU (Feb 2026) appears to have lapsed; 'paused' per trackers | PARTLY | Clarified | [link](https://www.santafenewmexican.com/news/business/ai-data-center-proposal-in-raton-draws-opposition/article_605c80c8-0a7f-4726-b790-3e2d96f882ed.html) |
| D49 | Molina Healthcare ABQ/sqft+power | 26,170 sq ft; 6 MW scalable to 12 MW | SUPPORTED | — | [link](https://www.arconational.com/molina-healthcare-albuquerque-new-mexico/) |
| D50 | Molina Healthcare ABQ/notes | 10,300 sq ft raised floor; LEED Gold | SUPPORTED | — | [link](https://www.arconational.com/molina-healthcare-albuquerque-new-mexico/) |
| D51 | Connect Albuquerque/operator+sqft+power | Oppidan; 90,301 sq ft; 10 MW approved site plan | SUPPORTED | — | [link](https://documents.cabq.gov/planning/development-facilitation-team/PR-2020-004747_SI-2024-00451_July_24_2024_Notice_of_Decision.pdf) |
| D52 | Connect Albuquerque/tier_rationale | ~8 acres | PARTLY | Clarified | [link](https://documents.cabq.gov/planning/development-facilitation-team/PR-2020-004747_SI-2024-00451_July_24_2024_Notice_of_Decision.pdf) |
| D53 | Connect Albuquerque/notes | Site plan approved July 2024 | SUPPORTED | — | [link](https://documents.cabq.gov/planning/development-facilitation-team/PR-2020-004747_SI-2024-00451_July_24_2024_Notice_of_Decision.pdf) |
| D54 | Connect Albuquerque/notes | Last city inspection record Dec 2025 | SUPPORTED | — | [link](https://dmdmaps.cabq.gov/HydroTrans/K09D026D/ESC/25.12.22R%20Inspection%20K09E026D/25.12.22%20Inspection%20K09E026D.pdf) |
| D55 | Connect Albuquerque/status | Planned | PARTLY | Clarified | [link](https://dmdmaps.cabq.gov/HydroTrans/K09D026D/ESC/25.12.22R%20Inspection%20K09E026D/25.12.22%20Inspection%20K09E026D.pdf) |
| D56 | Csquare ABQ1/power+sqft | 8.6 MW utility; UPS 1.8 MW; generators 5 MW; 12,921 sq ft raised floor | SUPPORTED | — | [link](https://csquare.com/data-centers/albuquerque) |
| D57 | Csquare ABQ1/notes | 400 Tijeras Ave NW (ABQ1-A and ABQ1-B) | SUPPORTED | — | [link](https://www.peeringdb.com/fac/4047) |
| D58 | Csquare ABQ1/notes | datacenterhawk gives 1,868 kW critical power | SUPPORTED | — | [link](https://www.datacenterhawk.com/marketplace/providers/centersquare/400-tijeras-avenue-nw/abq1-a-b) |
| D59 | Csquare ABQ1/notes | 12 networks on PeeringDB | CORRECTED | Corrected | [link](https://www.peeringdb.com/fac/4047) |
| D60 | Csquare ABQ1/operator | Csquare (formerly Cyxtera) | SUPPORTED | — | [link](https://www.peeringdb.com/fac/4047) |
| D61 | Spaceport proposal/power_mw | ~4-5 MW | SUPPORTED | — | [link](https://www.abqjournal.com/news/spaceport-america-data-center-proposal-sparks-curiosity/3084192) |
| D62 | Spaceport proposal/notes | Rejected by State Land Commissioner Sept 3, 2026 | SUPPORTED | — | [link](https://sourcenm.com/2026/09/03/new-mexico-land-commissioner-shoots-down-canadian-data-center-companys-pitch-at-spaceport-america/) |
| D63 | Spaceport proposal/notes | Prompted Sierra County's 18-month moratorium | SUPPORTED | — | [link](https://www.abqjournal.com/news/sierra-county-enacts-18-month-data-center-moratorium/3086595) |
| D64 | §7 Table 2 row ≥1 MW | Santa Fe County moratorium (Ord. 2026-06) uses 1 MW threshold | PARTLY | Clarified | [link](https://www.santafecountynm.gov/news/detail/santa-fe-county-approves-18-month-moratorium-on-data-centers) |
| D65 | §7 levers: Low MW threshold | Santa Fe chose 1 MW so a '99 MW' facility could not slip under a 100 MW line | SUPPORTED | — | [link](https://www.kob.com/news/top-news/santa-fe-county-approves-18-month-moratorium-on-data-center-development/) |
| D66 | §7 Table 2 row ≥10 MW | El Paso Electric NM Rate 51 large-load tariff = 10 MW | SUPPORTED | — | [link](https://www.nmlegis.gov/handouts/ERDPC%20090826%20Item%204%20EPE%20-%20%20Powering%20Responsible%20and%20Innovative%20Growth%20in%20Southern%20New%20Mexico.pdf) |
| D67 | §7 Table 2 row ≥20 MW | Maine LD 307 (vetoed) 20 MW | SUPPORTED | — | [link](https://www.route-fifty.com/artificial-intelligence/2026/04/maine-governor-vetoes-landmark-data-center-ban/413123/) |
| D68 | §7 Table 2 row ≥20 MW | Oregon POWER Act 20 MW | SUPPORTED | — | [link](https://www.prc.nm.gov/wp-content/uploads/2026/08/Large-Load-Policy-Technical-Analysis-Survey-v-3.0.pdf) |
| D69 | §7 Table 2 row ≥20 MW + self-generation lever | NM HB 93 'qualified microgrid' ≥20 MW generation floor | SUPPORTED | — | [link](https://www.nmlegis.gov/Sessions/26%20Regular/bills/senate/SB0235.HTML) |
| D70 | §7 Table 2 row ≥50 MW | Arizona SB 1380 (proposed) 50 MW | PARTLY | Clarified | [link](https://www.azleg.gov/legtext/57leg/2R/bills/SB1380P.htm) |
| D71 | §7 Table 2 row ≥50 MW | PJM-area model tariffs use 50 MW | PARTLY | Clarified | [link](https://www.prc.nm.gov/wp-content/uploads/2026/08/Large-Load-Policy-Technical-Analysis-Survey-v-3.0.pdf) |
| D72 | §7 Table 2 row ≥75 MW | Texas SB 6 (2025) large load = 75 MW | SUPPORTED | — | [link](https://capitol.texas.gov/tlodocs/89R/analysis/pdf/SB00006F.pdf) |
| D73 | §7 Table 2 row ≥100 MW | Georgia PSC rule (2025) 100 MW | SUPPORTED | — | [link](https://www.prc.nm.gov/wp-content/uploads/2026/08/Large-Load-Policy-Technical-Analysis-Survey-v-3.0.pdf) |
| D74 | §7 Table 2 row ≥100 MW | NC definition 100 MW | PARTLY | Clarified | [link](https://www.prc.nm.gov/wp-content/uploads/2026/08/Large-Load-Policy-Technical-Analysis-Survey-v-3.0.pdf) |
| D75 | §7 Table 2 row ≥100 MW | MO definition 100 MW | SUPPORTED | — | [link](https://www.prc.nm.gov/wp-content/uploads/2026/08/Large-Load-Policy-Technical-Analysis-Survey-v-3.0.pdf) |
| D76 | §7 Table 2 caption | Precedents come from PRC survey, the bills cited, and EPE tariffs | PARTLY | Clarified | [link](https://www.prc.nm.gov/wp-content/uploads/2026/08/Large-Load-Policy-Technical-Analysis-Survey-v-3.0.pdf) |
| D77 | §7 Table 2 counts | Counts per threshold (14/11/9/9/8/7) and listed facilities | SUPPORTED | — | data/nm_data_centers.csv |
| D78 | §7 Table 2 ≥50 MW row | Atterix Raton caught as a single facility at ≥50 MW | CORRECTED | Corrected | [link](https://www.santafenewmexican.com/news/business/ai-data-center-proposal-in-raton-draws-opposition/article_605c80c8-0a7f-4726-b790-3e2d96f882ed.html) |
| D79 | §7 Table 2 method | 'Published MW' compared across different bases | PARTLY | Clarified | data/nm_data_centers.csv |
| D80 | §7 levers: Self-generation trigger | Captures Jupiter, Roswell, Site Layer 1, NTUA and New Era | CORRECTED | Corrected | [link](https://www.abqjournal.com/business/chaves-county-approves-data-center-project-amid-rising-demand-for-computing-infrastructure/2896546) |
| D81 | §7 levers: Self-generation trigger | Does not reach grid-served hyperscale such as Meta Los Lunas | SUPPORTED | — | [link](https://www.pnm.com/documents/d/pnm.com/2-executive-summary) |
| D82 | §7 levers: Campus aggregation | Maine LD 307 aggregates buildings on contiguous/commonly owned parcels | SUPPORTED | — | [link](https://lldc.mainelegislature.org/Open/LDs/132/132-LD-0307-CA_B_H882.pdf) |
| D83 | §7 levers: Campus aggregation | Atterix's 5 + 10-30 + 20 MW phases | SUPPORTED | — | [link](https://www.santafenewmexican.com/news/business/ai-data-center-proposal-in-raton-draws-opposition/article_605c80c8-0a7f-4726-b790-3e2d96f882ed.html) |
| D84 | §7 levers: Mid/high threshold | 20-100 MW captures Tier 1 and LANL HPC; avoids most Tier 2-3 and all Tier 5; Meta/Google untestable | SUPPORTED | — | data/nm_data_centers.csv |
| D85 | §7 levers: Low threshold | Most Albuquerque colocation would still be covered at 1 MW | SUPPORTED | — | data/nm_data_centers.csv |
| D86 | §7 levers: Purpose/ownership carve-outs | Federal installations (Sandia on Kirtland AFB, LANL) generally outside local land-use authority | SUPPORTED | — | general law (Supremacy Clause / federal land); no … |
| D87 | §7 levers: Disclosure requirement | Governor-elect proposes to ban NDAs | SUPPORTED | — | [link](https://searchlightnm.org/new-mexico-lawmakers-draft-data-center-ground-rules-for-2027-session/) |
| D88 | §7 intro | Inactive and withdrawn projects excluded; Paused Atterix included | SUPPORTED | — | data/nm_data_centers.csv |
| E01 | H5 / 505 Marquette: name, operator, location | H5 Data Centers operates a facility at 505 Marquette Ave NW, Albuquerque | SUPPORTED | — | [link](https://h5datacenters.com/albuquerque-data-center.html) |
| E02 | H5 / 505 Marquette: tier_rationale | ~20 networks and ABQIX present | SUPPORTED | — | [link](https://www.peeringdb.com/fac/5092) |
| E03 | H5 / 505 Marquette: tier_rationale | UNM's Albuquerque GigaPoP is at 505 Marquette | PARTLY | Resolved | [link](https://abqg.unm.edu/) |
| E04 | H5 / 505 Marquette: sqft + notes | 225,000 SF of colocation space across two facilities; 2N UPS; 48-hour diesel; no MW | SUPPORTED | — | [link](https://h5datacenters.com/albuquerque-data-center.html) |
| E05 | H5 / 505 Marquette: notes | Third-party listings cite figures from 1.5 to 20 MW | CORRECTED | Corrected | [link](https://datacenters.com/h5-albuquerque) |
| E06 | Oso Grande: name, address, since 1984, ABQIX | Oso Grande Technologies, 725 6th St NW; founded 1984; ABQIX exchange point | SUPPORTED | — | [link](https://www.osogrande.com/) |
| E07 | Oso Grande: notes | Operator publishes no MW | CORRECTED | Corrected | [link](https://www.osogrande.com/) |
| E08 | Oso Grande: notes | datacenterhawk: 600 kW planned colocation in ~60,000 sq ft; another listing 1 MW fully built-out | SUPPORTED | — | [link](https://datacenterhawk.com/marketplace/providers/oso-grande-technologies-inc/725-6th-st-nw-b/136706) |
| E09 | Oso Grande: tier_rationale | 'Local colocation and ABQIX exchange point (since 1984)' | PARTLY | Clarified | [link](https://www.osogrande.com/) |
| E10 | bigbyte.cc: power_mw 3 + basis | Over 3 MW available, stated by operator | SUPPORTED | — | [link](https://www.bigbyte.cc/copy-of-connectivity) |
| E11 | bigbyte.cc: notes | 123 Central Ave NW; >200 W/sq ft; min 2.4 kW per space; ABQIX | SUPPORTED | — | [link](https://www.bigbyte.cc/) |
| E12 | Southwest Cyberport: all fields | Regional ISP offering colocated servers at 5021 Indian School Rd NE, Suite 600; MW not published | SUPPORTED | — | [link](https://www.swcp.com/) |
| E13 | Lumen Santa Teresa: name, operator, status | Lumen (former Level 3) facility in Santa Teresa, operational | SUPPORTED | — | [link](https://www.datacentermap.com/usa/new-mexico/santa-teresa/level3-santa-teresa1/) |
| E14 | Lumen Santa Teresa: sqft 5073 + source_urls | 5,073 sq ft from a directory listing; sources https://www.peeringdb.com/ and https://www.openstreetmap.org/ | PARTLY | Clarified | [link](https://www.datacentermap.com/usa/new-mexico/santa-teresa/level3-santa-teresa1/) |
| E15 | Lumen Las Cruces: all fields | CenturyLink/Lumen telecom data facility in Las Cruces, operational | PARTLY | Clarified | [link](https://www.openstreetmap.org/way/1235255415) |
| E16 | Plateau Clovis: notes + source_urls | Announced 2019; current status not published; source plateautel.com/itservicestc | CORRECTED | Corrected | [link](https://www.plateautel.com/itservicestc) |
| E17 | Plateau Clovis: status | Operational | SUPPORTED | — | [link](https://www.plateautel.com/business/datacenter/) |
| E18 | NTUA Shiprock: location | NTUA data center is in Shiprock | PARTLY | Open | [link](https://www.publicpower.org/periodical/article/navajo-tribal-utility-authority-details-data-center-project) |
| E19 | NTUA Shiprock: tier_rationale, status | Tier III colocation and network facility; operational | SUPPORTED | — | [link](https://www.publicpower.org/periodical/article/navajo-tribal-utility-authority-details-data-center-project) |
| E20 | LANL SCC: power_mw 80 + basis | SCC requires 80 MVA electrical service (draft EA-2199) | SUPPORTED | — | [link](https://www.energy.gov/sites/default/files/2023-11/draft-ea-2199-epcu-project-2023-11_0.pdf) |
| E21 | LANL SCC: notes | Cooled entirely with reclaimed SERF effluent (~47 M gal in 2023) | PARTLY | Clarified | [link](https://www.osti.gov/servlets/purl/2433993) |
| E22 | LANL SCC: notes | Lab-wide data-center cooling ≈25% of LANL's 300 M gal (FY2023) | SUPPORTED | — | [link](https://www.osti.gov/servlets/purl/2433993) |
| E23 | LANL SCC: notes | Load could reach 2–4× current within 5–10 years | SUPPORTED | — | [link](https://www.osti.gov/servlets/purl/2433993) |
| E24 | LANL SCC: sqft 300000 + notes | Gross area reported 290–303k sq ft | SUPPORTED | — | [link](https://www.eurekalert.org/news-releases/557632) |
| E25 | LANL SCC: tier_rationale | Hosts Crossroads and Venado | SUPPORTED | — | [link](https://www.lanl.gov/media/news/0415-venado) |
| E26 | LANL new complex: power_mw 100 + basis, sqft | 60 MVA by 2030 rising to 100 MVA; ~100,000 sq ft | SUPPORTED | — | [link](https://www.energy.gov/sites/default/files/2025-02/expanded-operations-eis-0552-lanl-site-wide-2025-02.pdf) |
| E27 | LANL new complex: notes | Up to 162 M gal/yr evaporative cooling | SUPPORTED | — | [link](https://www.energy.gov/sites/default/files/2025-02/expanded-operations-eis-0552-lanl-site-wide-2025-02.pdf) |
| E28 | LANL new complex: status, notes | Approved in the March 2026 SWEIS Record of Decision; status Planned | SUPPORTED | — | [link](https://www.energy.gov/sites/default/files/2026-03/rod-eis-0552-lanl-site-wide-2026-03.pdf) |
| E29 | Sandia Bldg 725: power_mw 14 + basis | 725E IT design capacity 14 MW at full buildout | SUPPORTED | — | [link](https://datacenters.lbl.gov/sites/default/files/2023-02/Sandia%20Labs_Holistic%20Data%20Center%20Design.pdf) |
| E30 | Sandia Bldg 725: sqft 14000 | Building 725 (725E/725W) is 14,000 sq ft | PARTLY | Clarified | [link](https://datacenters.lbl.gov/sites/default/files/2023-02/Sandia%20Labs_Holistic%20Data%20Center%20Design.pdf) |
| E31 | Sandia Bldg 725: notes | Typical draw Astra ~1.2 MW, Manzano ~0.72 MW, Attaway ~0.6 MW | SUPPORTED | — | [link](https://datacenters.lbl.gov/sites/default/files/2023-02/Sandia%20Labs_Holistic%20Data%20Center%20Design.pdf) |
| E32 | Sandia Bldg 725: notes | LEED v4 Gold; 250 kW on-site PV | SUPPORTED | — | [link](https://www.sandia.gov/labnews/2020/06/19/leedv4-gold/) |
| E33 | Sandia Bldg 725: notes | Thermosyphons saved 554,000 gal in first six months | PARTLY | Clarified | [link](https://newsreleases.sandia.gov/supercomputing_water/) |
| E34 | WSMR ISF: name, sqft, operator | Information Systems Facility, 56,268 sq ft, U.S. Army WSMR; construction 2021–2023 | SUPPORTED | — | [link](https://www.army.mil/article/246981/wsmr_moves_forward_with_plans_to_build_state_of_the_art_information_systems_facility) |
| E35 | WSMR ISF: status | Operational | PARTLY | Clarified | army.mil search (groundbreaking Aug 2021; no compl… |
| E36 | UNM CARC: power_mw 0.75 + basis | 750 kVA transformer; ~0.45 MW peak (provided by UNM) | PARTLY | Clarified | [link](https://carc.unm.edu/about-carc/facilities-description.html) |
| E37 | UNM CARC: sqft, notes | 1,200 sq ft; 270 kVA UPS; Easley and Hopper; 100 Gbps to ESnet via GigaPoP | SUPPORTED | — | [link](https://carc.unm.edu/about-carc/facilities-description.html) |
| E38 | UNM CARC: notes (copy) | Notes begin 'University research HPC.' duplicating tier_rationale | PARTLY | Clarified | REPORT.md inventory row |
| E39 | UNM IT Data Center: all fields | UNM IT enterprise data center offering departmental colocation | SUPPORTED | — | [link](https://it.unm.edu/sla/Datacenter-Server-Colocation-SLA-1605.pdf) |
| E40 | UNMH data center: all fields | UNM Hospital data center mapped in OSM | SUPPORTED | — | [link](https://www.openstreetmap.org/node/14086231277) |
| E41 | NMSU: power_mw 0.28 + basis | Measured peak demand 0.28 MW (2012) | SUPPORTED | — | [link](https://architect.nmsu.edu/documents/NMSU-Data-Center-Master-Plan.pdf) |
| E42 | NMSU: sqft 7200 | Data center is 7,200 sq ft | PARTLY | Clarified | [link](https://architect.nmsu.edu/documents/NMSU-Data-Center-Master-Plan.pdf) |
| E43 | NMSU: tier_rationale | Research computing (Discovery cluster) in the ICT building data center | PARTLY | Clarified | [link](https://hpc.nmsu.edu/home/resources/discovery/) |
| E44 | NM Tech: all fields | NMTHPC data center, NSF MRI award 2320162, operational | SUPPORTED | — | [link](https://www.nmt.edu/research/computing/nmthpc.php) |
| E45 | NM State Data Center (Simms): notes | DoIT operates two data centers: Simms Building and Albuquerque | SUPPORTED | — | [link](https://www.doit.nm.gov/about-the-department/) |
| E46 | §8 Third-party listings | Aggregators give 20 MW for H5 and 0.6–1 MW for Oso Grande; figures conflict, not used as power_mw | SUPPORTED | — | [link](https://datacenters.com/h5-albuquerque) |
| E47 | §8 Adacen | Adacen (3500 Access Road C SE) markets a 'DATA OASIS' concept | SUPPORTED | — | [link](https://www.adacen.com/) |
| E48 | §8 Adacen | Adacen markets 'pre-grid' power | UNSUPPORTED | Resolved | [link](https://www.adacen.com/) |
| E49 | §8 Adacen | Works with Sandia on immersion cooling | SUPPORTED | — | [link](https://www.sandia.gov/labnews/2024/05/30/hpc-cooling/) |
| E50 | §8 Adacen | No operating data center of its own was confirmed, so it is not in the inventory | CONTRADICTED | Corrected | [link](https://dug.com/download/22/hot-off-the-press/11689/australias-dug-develops-immersion-cooling-data-center-container-data-center-dynamics.pdf) |
| E51 | §8 Mixed power bases / Missing figures | Meta, Google, Teraplex, most carrier hotels and several public facilities publish no MW | SUPPORTED | — | data/nm_data_centers.csv |
| E52 | §8 Albuquerque resolution | Analyzed from draft text; 7 December 2026 meeting | PARTLY | Resolved | [link](https://www.cabq.gov/council/documents/12-7-26-council-agenda-final.pdf) |
| E53 | §8 Reconciliation | US Data Center Map counts 32 New Mexico facilities | SUPPORTED | — | [link](https://dcmap.us/states/new-mexico/) |
| E54 | §8 Reconciliation | This inventory has 33 entries | SUPPORTED | — | data/nm_data_centers.csv |
| E55 | §8 Reconciliation | Omits aggregator-only figures, e.g. 4,960 MW for Roswell and Meta 'Buildings 11/12' | PARTLY | Clarified | [link](https://dcmap.us/states/new-mexico/) |
| E56 | §8 Reconciliation | Inventory 'adds federal, university and withdrawn projects' relative to the map | PARTLY | Clarified | [link](https://dcmap.us/states/new-mexico/) |
| E57 | §8 dcmap reuse terms | Following reuse terms, facility data not republished; cited for statewide statistics | SUPPORTED | — | [link](https://dcmap.us/cite/) |
| E58 | §8 Infrastructure layers | OSM via Overpass, ODbL; OpenInfraMap renders same data | SUPPORTED | — | scripts/fetch_osm_infra.py; README |
| E59 | Sources: US Data Center Map | 'US Data Center Map, data as of Dec 2026. https://dcmap.us' | SUPPORTED | — | [link](https://dcmap.us/cite/) |
| E60 | Sources: IM3 Atlas | Mongird, Vernon, Burleyson, Akdemir, Rice (2026) v2026.11.02 MSD-LIVE doi:10.57931/17054299 ODbL | SUPPORTED | — | [link](https://data.msdlive.org/doi/10.57931/17054299) |
| E61 | Sources: IM3 Projected | Mongird, Burleyson, Akdemir, Vernon, Rice (2026) v1.1 doi:10.57931/3020186 CC BY 4.0 | SUPPORTED | — | [link](https://data.msdlive.org/doi/10.57931/3020186) |
| E62 | Sources: LBNL | Shehabi et al. (2024) 2024 United States Data Center Energy Usage Report, LBNL-2001637 | SUPPORTED | — | [link](https://eta-publications.lbl.gov/publications/2024-lbnl-data-center-energy-usage-report) |
| E63 | Intro | Prepared while Albuquerque considers R-26-91 and lawmakers draft 'ground rules' for the 2027 session | SUPPORTED | — | [link](https://www.cabq.gov/council/documents/12-7-26-council-agenda-final.pdf) |
| E64 | Tier table | T5 'Academic, tribal & government IT / HPC' | PARTLY | Clarified | data/nm_data_centers.csv |
| E65 | Tier table | T1 = 100 MW to multi-GW; examples Jupiter, Meta, Google Rancho | SUPPORTED | — | data/nm_data_centers.csv |
| E66 | Licenses | Census boundaries public domain; dcmap statistics quoted, none redistributed | SUPPORTED | — | [link](https://dcmap.us/cite/) |
| E67 | Hero tile 1 | 33 existing, proposed and withdrawn facilities sorted into five tiers | SUPPORTED | — | data/nm_data_centers.csv |
| E68 | Hero tile 2 | 12.4 GW announced capacity of proposed Tier 1 campuses | PARTLY | Clarified | data/tier_summary.csv |
| E69 | Hero tile 3 | 5.5× PNM's all-time system peak of 2,264 MW | PARTLY | Clarified | [link](https://www.abqjournal.com/business/new-mexicos-power-grid-hits-all-time-high-amid-punishing-heat/3098905) |
| E70 | Hero tile 4 | 104% of all NM generating capacity (11,887 MW, EIA 2024) | PARTLY | Clarified | [link](https://www.eia.gov/electricity/state/newmexico/) |
| E71 | Water tile 1 | 3,303 AF/yr: all disclosed data-center water, existing and proposed | PARTLY | Clarified | data/water_comparison.csv; scripts/water.py |
| E72 | Water tile 2 | 2.97 M AF irrigated agriculture withdrawals, 2020 (NMOSE) | SUPPORTED | — | [link](https://mainstreamnm.org/wp-content/uploads/2025/01/2020-Water-Use-By-Categories-2020_final_printable.pdf) |
| E73 | Water tiles 3–4 | 0.11% share; ~900× more water used by agriculture | SUPPORTED | — | computed |
| E74 | Fig 1 annotation | Everything below ~300 MW includes every operating facility in the chart | SUPPORTED | — | data/nm_data_centers.csv |
| E75 | Water fig annotation | Largest disclosed data-center figure (1,547 AF) | PARTLY | Clarified | data/water_comparison.csv |
| E76 | Albuquerque focus summary | Sandia (Kirtland AFB) is outside the city limits | SUPPORTED | — | docs/map/data/abq_city_limits.geojson (Census 2024… |
| E77 | Albuquerque focus summary | R-26-91 has no MW threshold; all listed facilities fall within its definition unless accessory server room | BLOCKED | Corrected | REPORT.md §6; draft text not reachable |
| E78 | abqEffect() | Operating uses continue but not expand until 1 Jan 2028 (§2(C)(5)); planned need vested rights (§2(C)(6)); no … | BLOCKED | Corrected | REPORT.md §6; R-26-91 text not reachable |
| E79 | Albuquerque focus summary | Operating capacity × 50–70% load → GWh/yr, ≈% of NM retail sales (30,296 GWh) | PARTLY | Clarified | [link](https://www.eia.gov/electricity/state/newmexico/) |
| E80 | Albuquerque focus summary | City land area (land_sq_mi 187.3) | SUPPORTED | — | Census 2024 cartographic boundary |
| E81 | CARVEOUTS / legend | Carve-out and legend labels (T3/T4/T5 exemptions, grandfather, onsite generation, estimates) | SUPPORTED | — | docs/map/src/main.js |
| E82 | Details panel (line ~373) | 'Inside city limits, so within R-26-91's scope if adopted' shown for UNM CARC, UNM IT, UNMH | PARTLY | Clarified | REPORT.md §6 |
| E83 | LAYERS.lines label | 'Transmission lines ≥ 69 kV, animated flow' | PARTLY | Clarified | README.md (Web map section) |
| E84 | Map attribution | Infrastructure © OSM 'as rendered by OpenInfraMap' | PARTLY | Clarified | README; scripts/fetch_osm_infra.py |

*Fact-check performed December 2026. Corrections or new sources are welcome via the repository's issue tracker.*
