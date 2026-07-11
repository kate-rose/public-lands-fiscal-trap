# Source ledger

Per-cell source notes also live inline in `counties.json` (`federalLandBasis`, `piltFY`, `srsRecentFY`, `confidence`, and the `meta.knownGaps` list). This file is the master list of the underlying datasets.

## Primary federal datasets

| Dataset | Use | URL |
|---|---|---|
| DOI Payments in Lieu of Taxes (PILT) county payment tool | PILT $ per county, entitlement acres, ceiling | https://pilt.doi.gov/counties.cfm |
| DOI PILT National Summary (annual PDF) | ceiling figures, entitlement acres | https://www.doi.gov/pilt |
| USFS Secure Rural Schools — All Services Receipts (ASR) county reports, FY2023 | last full pre-lapse SRS $ (Title I/II/III) | https://www.fs.usda.gov/working-with-us/secure-rural-schools |
| NACo "Stable Forest Payments, Resilient Rural Counties" per-county SRS profiles | FY2025 SRS $, NFS-land %, lapse-year fallback | https://ce.naco.org/app/profiles/SRS (per-FIPS PDFs) |
| U.S. Census Bureau QuickFacts / 2020 Decennial | population | https://www.census.gov/quickfacts |
| WA Office of Financial Management, April 1 estimates | population (newer) | https://ofm.wa.gov |
| WA State Treasurer — Federal Forest Receipts / Revenue Distribution | WA county SRS split (fills Stevens/Chelan gaps) | https://tre.wa.gov |

## Mechanism / statute

| Source | Use |
|---|---|
| CRS R46260, *The PILT Program: An Overview* | population ceiling, Alternative A/B, SRS deduction |
| CRS IF11772, *PILT: Section 6902 Payments* | ceiling = population × per-capita rate |
| DOI PILT FAQ | FY2025 confirmation that reductions above the ceiling do not raise payment |
| Headwaters Economics — PILT proposal / county-payments research | "rural counties are limited by their population…" |
| 31 U.S.C. §6902, §6904–6905 | statutory basis; school-district pass-through exceptions |

## Gap status (see brief §6)

**Closed 2026-07-10 (primary sources):**
- ✅ **FY2023 SRS, all core + Stevens/Chelan** → USFS ASR-18-01 "Final Title I, II, III Report PNF" (`final-2023-18-01-report.pdf`, pp. 110–113, WASHINGTON (53) section), verified to the penny; sits inside the WA state total $17,599,155.86.
- ✅ **Exact Okanogan/Chelan PILT** → DOI PILT tool (`pilt.doi.gov/counties.cfm?term=county&state_code=WA&fiscal_yr=2024`).
- ✅ **Skamania official federal % + budget** → County Assessor "Acreage Breakdown" (77.8%; 2012 doc, via Wayback 2026-02-25) + Resolution 2024-39 (2025 adopted budget $64,335,196 all-funds / $18,366,674 Current Expense). SRS share corrected to 4.05% (all-funds) / 14.2% (Current Expense).

- ✅ **Consistent federal-land % (all 14 counties)** → WA JLARC 2015 *Economic Impact of Public Lands*, Exhibit 2 "State and federal natural resource land acreage by county" (leg.wa.gov/jlarc/reports/2015/PublicLandsEcon/). One methodology for every county; `publicLandPct` field adds state land. Caveats: 2015 vintage; natural-resource basis (excludes DoD/military + tribal — noted per county).
- ✅ **§6902 ceiling calc for the two borderline counties** → ran the Alt-A entitlement-vs-population-ceiling comparison by hand (brief §6.5). **Okanogan binds** (entitlement ≈ $12.1M ≫ ceiling ≈ $3.4M, which matches its actual payment) → stays in the core. **Kittitas does not bind** (entitlement ≈ $1.95M ≈ half its ≈ $4.2M ceiling; payment tracks acreage) → acreage-limited, **reclassified out**. Core moves from six counties to five. Robust to the ~$3.68/acre rate uncertainty. Sensitive inputs (rate, per-capita ceiling rate) flagged for the reviewer.

**Still open:**
- *(none — all §6 items closed as of 2026-07-10)*

## County-impact reporting (medium-confidence, narrative)

Washington State Standard (2025-08-07); OPB; Columbia Gorge News; The Columbian (2025-12-11); Methow Valley News; Spokesman-Review; Peninsula Daily News; KOIN (Skamania SAR). Full attributions in the workflow journal that generated `counties.json`.
