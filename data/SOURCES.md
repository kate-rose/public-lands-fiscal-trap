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

## To close the known gaps (see brief §6)

- **Consistent federal-land %** → CRS R42346 (*Federal Land Ownership by State/county*) or USGS PAD-US county tables. Highest-priority fix.
- **Stevens & Chelan SRS $** → WA State Treasurer Federal Forest Receipts records + USFS ASR FY2023 spreadsheet.
- **Exact FY2023 SRS for Ferry / Pend Oreille / Jefferson / Okanogan** → USFS ASR FY2023 county spreadsheet.
- **Skamania 80% / 5.1%-of-budget** → Skamania County Assessor acreage page + county budget.
- **§6902 ceiling calc per county** → run both PILT alternatives to upgrade "likely" → "yes/no".

## County-impact reporting (medium-confidence, narrative)

Washington State Standard (2025-08-07); OPB; Columbia Gorge News; The Columbian (2025-12-11); Methow Valley News; Spokesman-Review; Peninsula Daily News; KOIN (Skamania SAR). Full attributions in the workflow journal that generated `counties.json`.
