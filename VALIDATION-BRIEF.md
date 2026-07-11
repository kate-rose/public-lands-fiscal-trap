# The Triple Pinch

### Why Washington's small public-land counties can't escape the SRS / PILT squeeze

**A findings-and-methodology brief, prepared for external review.**
Open Gorge (OpenGorge.org) · Compiled 2026-07-10 · **DRAFT — pending methodology review**

---

## What this document is

This brief presents a structural finding about Washington's federal-forest counties, together with the county-level data and the methodology behind it, and asks for a critical read. It is written to be **pressure-tested, not taken on faith** — the known gaps are listed as prominently as the findings. The accompanying machine-readable dataset is in [`data/counties.json`](data/counties.json).

**The specific ask (to a reviewing analyst, e.g. Headwaters Economics):**
1. Does the "triple pinch" mechanism, as described in §2, hold as stated — especially the claim that the PILT population ceiling *structurally* denies these counties an offsetting increase when SRS falls?
2. Is the five-county "core" (defined in §3) correctly bounded? We ran the §6902 ceiling comparison ourselves, and it moved two counties — Okanogan *into* a definite yes, and Kittitas *out* (acreage-limited, not population-limited). We would value a check of that calc, including the ~$3.68/acre Alt-A rate and the ceilings, against the DOI §6902 detail (§6.5).
3. Is there a cleaner published federal-land-share source than the WA JLARC 2015 Exhibit 2 we standardized on (§5)?

We are offering a Washington case study, county by county, in a domain you already lead. We would value your fingerprints on the method before it goes further.

---

## 1. The one-sentence finding

A specific set of Washington counties are caught in **three interacting fiscal traps at once** — an untaxable federal land base, dependence on volatile Secure Rural Schools (SRS) timber revenue-sharing, and a Payments in Lieu of Taxes (PILT) backstop that is **capped by population and therefore cannot rise to catch them** when SRS falls. For these counties, the federal compensation system is not merely inadequate; it is **structurally regressive to the counties that need it most.**

## 2. The mechanism ("the triple pinch")

**Pinch 1 — the land lock.** A large share of the county is untaxable federal land, so the local property-tax base is a sliver of the county's actual area. (Skamania: 80% federal per WA JLARC; 77.8% by the county assessor's strict count.)

**Pinch 2 — the SRS cliff.** These counties depend on SRS / the historic 25% national-forest timber payment for county roads *and* school districts. SRS is not permanent law; it lapsed for FY2024, and nationally revenue-share payments fell ~63% ($281.0M → $103.9M) before the December 2025 reauthorization (P.L. 119-58) restored it **only through FY2026.** The revenue is a cliff, not a floor.

**Pinch 3 — the PILT ceiling (the crux).** PILT's main payment (31 U.S.C. §6902) is capped by a **population-based ceiling**: payment ≤ county population × a per-capita rate (population treated as 50,000 for larger counties; counties ≤5,000 billed at the 5,000-person rate). PILT's "Alternative A" deducts prior-year SRS, so when SRS *falls*, less is deducted and PILT *should* rise to fill the gap — **but only for counties with headroom under the ceiling.** A small-population, acreage-rich county is already pinned at its ceiling, so a declining SRS produces **no offsetting PILT increase.** Per DOI's own FY2025 guidance: "once the ceiling is reached, additional reductions in prior-year deductions won't increase the actual payment." Per Headwaters Economics: "Rural counties are often limited by their population and do not receive larger PILT payments when prior-year payments decline."

**The local kicker — why they can't self-rescue.** Washington's 1% property-tax levy cap blocks backfilling from property tax; PILT flows to the county general fund and is **statutorily barred from school districts** (only §6904–6905 cases pass through), so the school half of lost SRS is un-backfillable; and local revenue tools that *could* scale with amenity value (REET, lodging tax) are legally walled to capital projects and tourism marketing, respectively — not operations or schools.

**The visual that would carry this:** two bars per county — *what the federal acres are worth at the per-acre rate* vs. *what the county actually receives* — with the population-ceiling line cutting off the second. The gap is the money the formula denies the county **for being small.** (This is the core interaction the planned public calculator will animate.)

## 3. The finding: the "hardcore five"

Applying all three conditions — high federal land **and** SRS-dependent **and** population small enough that the PILT ceiling binds — yields five Washington counties. These are the ones for whom losing SRS opens a hole PILT legally cannot fill:

| County | Pop. | Federal land | Last full SRS (FY23) | PILT (FY24) | PILT ceiling binds? | U.S. House |
|---|--:|--:|--:|--:|:--:|---|
| **Skamania** | 12,150 | 80% | $2,607,778 | $485,632 | **yes** | GP (D-3) |
| **Okanogan** | 42,104 | 47% | $1,975,154 | $3,357,134 | **yes** | Newhouse (R-4) |
| **Jefferson** | 33,825 | 61% | $993,328 | $1,924,619 | **yes** | Randall (D-6) |
| **Ferry** | 7,178 | 34%¹ | $883,886 | $1,062,493 | **yes** | Baumgartner (R-5) |
| **Pend Oreille** | 13,401 | 59% | $834,589 | $1,443,670 | **yes** | Baumgartner (R-5) |

SRS = FY2023 pre-lapse totals from the primary USFS source (ASR-18-01), verified to the penny. PILT = FY2024 from the DOI tool. **Federal land = one consistent source: WA JLARC 2015 *Economic Impact of Public Lands*, Exhibit 2** (federal natural-resource land as % of county). All five compute to a definite **yes** on the ceiling test (§6.5).
¹ Ferry rises to ~60% counting the Colville Reservation (tribal, not counted as federal).

**Why the boundary is where it is.** SRS-dependent counties whose PILT ceiling does *not* bind are hurt by the SRS cliff, but their backstop *can* rise, so they're out: the populous ones (Lewis 82K, Chelan 79K, Clallam 77K, Cowlitz 115K), Stevens (whose $756K payment sits far below its $4.26M ceiling), and — on the computed evidence (§6.5) — **Kittitas**, whose entitlement (~$1.95M) is barely half its ceiling (~$4.2M), making it acreage-limited, not population-limited. (Kittitas is SRS-dependent and one of the state's highest search-and-rescue counties, so it stays a natural ally — just not a member of *this* bloc.) And federal-land-poor counties (Wahkiakum, Pacific — zero national forest) get no SRS at all; their stress runs through *state* DNR timber, a rhyming but distinct problem. Excluding all of these is what makes the five a defensible bloc rather than "all rural counties."

**Skamania is the extreme case, not a representative one:** highest federal share, second-highest SRS, and the only county in the set with a confirmed *school closure* (Wind River Middle School), 20+ school-staff layoffs, two cut patrol deputies, and a documented 200% spike in search-and-rescue missions.

## 4. The political geometry (why the bloc matters)

The five span **four congressional districts and both parties** — two Democratic reps (Gluesenkamp Perez, Randall) and Republican country (Baumgartner ×2, Newhouse). A grievance that red Ferry and blue Jefferson share is a *regional-fairness* argument, not a partisan one, which is what makes a "let public-land counties fund themselves" ask viable at the state (WSAC) and federal (NACo) levels.

## 5. Methodology, sources, and confidence

**Assembly.** One structured research pass per county (14 counties, of which five are the core), each instructed to pull individually-cited figures and to return `null` rather than estimate when a figure could not be sourced.

**Primary sources (cell-level citations in [`data/SOURCES.md`](data/SOURCES.md) and inline in the dataset):**
- **PILT** — DOI PILT county payment tool, pilt.doi.gov (FY2024/FY2025). *Primary.*
- **SRS** — USFS All-Services-Receipts (ASR) county reports, FY2023 (final pre-lapse); NACo per-county SRS profiles (USFS-derived) for FY2025. *Primary / near-primary.*
- **Population** — U.S. Census 2020 decennial; WA OFM April 1 estimates. *Primary.*
- **PILT-ceiling mechanics** — CRS R46260; CRS IF11772; DOI PILT FAQ. *Primary.*
- **Federal-land share** — WA JLARC 2015 *Economic Impact of Public Lands*, Exhibit 2 (one consistent per-county source). *Official / consistent (2015 vintage; natural-resource basis — see §6.1).*

**Confidence.** The PILT figures (DOI), the population figures (Census/OFM), and the FY2023 SRS figures that were retrieved (USFS ASR) are high-confidence. County-impact narratives rest on regional journalism (medium). Per-county confidence flags are in the dataset.

## 6. Known limitations — read these first

Stated up front on purpose. As of a 2026-07-10 verification pass, **all five items are closed** — item 5, the ceiling calc, was the last to resolve and is what moved the core from six counties to five.

1. **(CLOSED) Federal-land % is now one consistent source** — WA JLARC 2015 *Economic Impact of Public Lands*, Exhibit 2 (federal natural-resource land as % of county, all 14 counties, one methodology). Caveats to state: it is 2015-vintage (federal forest boundaries move slowly) and counts *natural-resource* land, so it excludes DoD/military (Kittitas's total federal is ~42% counting the Yakima Training Center) and tribal land (Ferry rises to ~60% counting the Colville Reservation). Skamania cross-check: JLARC 80% ≈ the all-federal figure; the county assessor's strict-federal line is 77.8%.
2. **(CLOSED) FY2023 pre-lapse SRS** for all five core counties is now retrieved to the penny from the primary USFS source (ASR-18-01): Skamania $2,607,778 · Okanogan $1,975,154 · Jefferson $993,328 · Ferry $883,886 · Pend Oreille $834,589. (Kittitas $557,918 is also retrieved; it was in the core until item 5 reclassified it out.) These *replace* the earlier FY2025 rounded figures.
3. **(CLOSED — with a correction worth flagging) Skamania's headline figures.** Federal share is now the official 77.8%. The SRS-as-share-of-budget was **wrong as previously stated**: "~5.1%" matched no real denominator. Corrected — SRS $2,607,778 against the 2025 adopted **all-funds** budget ($64,335,196) = **4.05%**; against the **Current Expense (operating) fund** alone ($18,366,674) = **14.2%**. The dataset now carries both, denominator stated. (Catching this is exactly what the brief exists to invite.)
4. **(CLOSED) Exact PILT** pulled from the DOI tool: Okanogan FY2024 $3,357,134 (FY2025 $3,442,381); Chelan FY2024 $3,896,359 (FY2025 $4,023,981).
5. **(CLOSED — §6.5) PILT-ceiling "binds" is now computed for the two borderline counties, and it moved the boundary.** For the four smallest core counties the payment-vs-ceiling gap already confirmed it. The two "likely" cases — Okanogan and Kittitas, both under the 50,000 population cap but with large acreage — were the ones worth actually computing, so we ran the §6902 comparison for each:

   - **Okanogan → yes (binds).** Alt-A entitlement ≈ 3.28M entitlement acres × ~$3.68/acre ≈ **$12.1M**, minus prior-year SRS deduction — an order of magnitude *above* its population ceiling (pop 42,104 × per-capita rate ≈ **$3.4M**, which matches its actual FY2024 payment of $3,357,134 almost exactly). The payment is pinned at the ceiling; a falling SRS deduction cannot lift it. **Confirmed population-limited.**
   - **Kittitas → no (does not bind).** Alt-A entitlement ≈ 0.53M entitlement acres × ~$3.68/acre ≈ **$1.95M**, roughly *half* its ceiling (pop 44,337 × per-capita rate ≈ **$4.2M**). Its actual FY2024 payment ($1,412,737) tracks the acreage entitlement, not the ceiling. Kittitas is **acreage-limited, not population-limited** — so when SRS falls, its PILT *can* rise. It fails the third condition and is reclassified **out** of the core.

   The result is robust to the rate uncertainty: even at the high end of the plausible ~$3.68/acre Alt-A rate, Kittitas's entitlement stays well under its ceiling, and even at the low end Okanogan's stays well over. This is the calc we most want a second set of eyes on (ask item 2) — the ~$3.68/acre figure and the per-capita ceiling rate are the sensitive inputs.

---

*Reviewed by: [pending]. Prepared by Open Gorge, OpenGorge.org — civic data in the public interest.*
