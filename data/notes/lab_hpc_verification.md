# Verification log: DOE national laboratory HPC figures

Each figure was checked against the primary document it is attributed to (text extracted from the PDF where needed). Status values:

- **Verified**: the figure appears in the cited document.
- **Corrected**: the source says something different from the figure as first supplied.
- **Unverified**: the figure was not found in any readable written source. The report does not use these figures.

## Sandia National Laboratories, Building 725E (Albuquerque, Kirtland AFB)

| Claim | Status | Source |
|---|---|---|
| 725E designed for **14 MW IT load at full buildout** | Verified | LBNL/NREL FEMP case study, "Sandia National Laboratories: Holistic Data Center Design" (data as of Aug 2022), p.1 [S1] |
| 725E is a **14,000 sq ft** addition completed 2018, connected to 725W (2005). Sandia has **four** corporate data centers | Verified | [S1] |
| Typical HPC loads: Astra ≈1.2 MW; Manzano ≈720 kW (max 960 kW); Attaway ≈600 kW (max 700 kW) | Verified | [S1] |
| Design goal: ≥85% of heat captured by liquid cooling, up to 15% rejected by air handlers | Verified, worded as a *goal* that the case study says was achieved | [S1] |
| On-site **250 kW** PV dedicated to 725E | Verified | [S1]; Sandia LabNews, 19 Jun 2020 [S2] |
| LEED v4 Gold BD+C: Data Center | Verified | [S1], [S2] |
| First thermosyphon saved **554,000 gal** of water and **>195,000 kWh** in its first six months | Verified | Sandia news release, 18 Feb 2020 [S3] |
| Each thermosyphon "capable of saving over **4.2 million gallons** per year" at full design load | Verified as a *projection* | [S3] |
| 16–18 million gal/yr facility-wide savings | **Unverified** as a stated figure. [S3] says one unit was installed, two more bought, and a fourth possible. 4 × 4.2 M ≈ 16.8 M is arithmetic, not a published number | — |
| "Free-air economization 75–80% of operating hours" | **Corrected**. [S2] quotes "75–80% of our outdoor air without having to cool it", a share of air, not hours. [S1] quotes 90% of outdoor-air cooling without chilled water | [S1], [S2] |
| Immersion cooling "up to 70%" cooling-energy cut (Submer) | **Corrected**. The 70% is Sandia engineer D. Martinez's estimate of energy-consumption reduction, not a Submer claim. The test used a Submer system, and its location in 725E is not stated | Sandia LabNews, 30 May 2024 [S4] |
| Red Storm ≈2.2 MW | **Unverified**, not used | — |
| Thermosyphon process-water change (2022) saves an additional ≈200,000 gal/yr and ≈$63,000/yr | Verified | [S1] |

Facility-wide annual water *consumption* and measured PUE/WUE for Sandia HPC: **not published** in the sources reviewed.

- [S1] https://datacenters.lbl.gov/sites/default/files/2023-02/Sandia%20Labs_Holistic%20Data%20Center%20Design.pdf (summary page: https://www.energy.gov/cmei/femp/articles/sandia-national-laboratories-holistic-data-center-design-integrates-energy-and, 7 Feb 2023)
- [S2] https://www.sandia.gov/labnews/2020/06/19/leedv4-gold/
- [S3] https://newsreleases.sandia.gov/supercomputing_water/
- [S4] https://www.sandia.gov/labnews/2024/05/30/hpc-cooling/

## Los Alamos National Laboratory (site-wide and Strategic Computing Complex)

| Claim | Status | Source |
|---|---|---|
| Site energy consumption **438,264 MWh in CY2019** (≈50 MW average, computed as ÷8,760 h) | Verified. The source says "energy consumption"; the average is arithmetic | Los Alamos Reporter, 10 Feb 2021, summarizing LANL SWEIS Yearbook LA-UR-20-30217 [L1] |
| CY2019 water consumption **269.1 million gal** | Verified | [L1] |
| Existing power supply "will reach capacity in **2027**"; EPCU adds a **14-mile** line delivering ≈**200 MW** | Verified | NNSA EPCU fact sheet, Sep 2024 [L2] |
| Local generation: **1 MW** Los Alamos County solar plus a **20–27 MW** LANL combustion gas turbine | Verified | [L2] |
| **300 million gal** of water in FY2023, ≈**25%** used to cool data centers lab-wide | Verified | LANL, "Reclaimed Water Usage for Data Centers: A Case Study," LA-UR-24-28928 (2024) [L3] |
| SCC "uses all reclaimed water" from SERF. SERF reclaimed ≈**47 million gal** in 2023 at ≈$2.6 M/yr | Verified | [L3] |
| Over the next 5–10 years, SCC computing capacity is expected to rise ≈400–500× and the facility "could use up to **2–4 times** the current electrical load" | Verified | [L3] |
| Expansion would require ≈**504 million gal/yr** (≈1.4 M gal/day) for at least a decade. A new **100,000 sq ft** AI supercomputing facility is planned | Verified as reported by High Country News (30 Apr 2026), citing the 2026 LANL Site-Wide EIS (DOE/EIS-0552) [L4] |
| **542 million gal/yr** threshold, corresponding to LANL's water rights | Verified as reported by [L4] |
| 271 million gal in FY2021 | **Unverified**, not used |
| SCC draws ≈40 MW | **Unverified**. The only source is a video; not used as a figure |
| Historic site peak 83–110 MW | **Partly supported** by older data only: the 2003 CCNS compilation of 1999 SWEIS data gives a peak "from 85.5 to 128 MW" if CMRR were built. Not used as a current figure |

- [L1] https://losalamosreporter.com/2021/02/10/lanl-publishes-yearbook-comparing-data-from-2019-with-2008-sweis/
- [L2] https://www.energy.gov/sites/default/files/2024-09/LANL%20EPCU%20Factsheet_final.pdf
- [L3] https://www.osti.gov/servlets/purl/2433993
- [L4] https://www.hcn.org/articles/nukes-and-ai-require-1-4-million-gallons-of-water-a-day-at-new-mexico-lab/ (EIS: https://www.energy.gov/sites/default/files/2026-03/eis-0552-lanl-site-wide-vol-1-2026-03.pdf)
