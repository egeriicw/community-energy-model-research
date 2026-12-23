# Community energy model: method and tool recommendation

**Date:** 2026-12-23 · **Status:** third draft, corrected after the third challenge, for the principal's approval
**Basis:** findings Q1–Q13 and Q5a, method studies M1–M11, each as corrected by its Check. "Spec" is `synthesis/model-specification.md`.
**Labels:** a source ID means checked evidence. *Rerun* = the second reviewer's calculation, reproduced here. *New* = calculated for this draft, **not yet checked** (`analysis/synthesis-3/`). *Reviewer* = the third reviewer's own calculation, unchecked. *Gap check* = `synthesis/check-residential-gap.md`, one independent check, not itself rechecked. *Judgment* = reasoned, not demonstrated.

## Recommendation

Build **one shared library of building stock, load profiles and tariffs, with separate tools on top**: grid, virtual power plant (VPP), microgrid, bills and targeting. **Measured data leads. Synthetic profiles fill only what is not measured.**

1. **Start now** with the tool that reproduces Pepco's filed bills.
2. **Then build a lighter version 1 (1A)**: city planning and large-building targeting, from benchmarking, a size-adjusted regression and a calculated heat pump load.
3. **Decide after that** whether the full version (1B), which matches library homes to local ones, is worth its cost.

Treat it as a planning and screening model. City energy is *fitted* to sales, not confirmed. **No neighborhood kW is released**, because no public data can test it.

This is judgment. No precedent was found for one model serving all these uses, or one person building one [Q1, Q12].

## Why this design

### 1. Each layer uses its strongest evidence

| Option | Best at | Not enough alone because |
|---|---|---|
| **A. Measured load plus change** | Real load; Brattle used it on 676 of Pepco's 827 DC feeders [M6] | No customers, so no bills or targeting |
| **B. Library matched to local buildings** | Customers, end uses, upgrades | Matching is untested against meters [Q4] |
| **C. Benchmarking statistics** | Monthly electricity for about 2,600 large buildings [Q3] | No hours; almost nothing under 25,000 sq ft or for houses [M5] |
| **D. Unconnected tools** | Each ships alone | Stock and tariffs drift apart (judgment) |
| **Recommended** | A for grid, C for energy level, B for shape and change | More joins to get right |

SynCity (New York City) joined C and B, missing held-out hours by 6.4%. It fitted only 1,000 hours of the year and tested nothing hourly below city level [M5a].

**What would change the choice.** If only grid planning matters and Pepco's feeder data arrives, use A alone. If only one use is wanted, build that tool alone.

### 2. Measured data has two roles

It **calibrates** the synthetic model and **replaces** it wherever a measurement exists.

- **Order of preference.** Annual and monthly energy: the building's own record, then a regression, then the library. Hours: a meter or feeder, then Pepco's class curve (city only), then the library.
- **Size bias.** Large-building averages overstate smaller buildings by about 21%. A regression including size removes most of it for buildings of 25,000–50,000 sq ft; smaller ones remain unproven. On zip codes left out of the fit, the ridge regression missed by 6% on average and about 15–18% in a bad case (new). The checked figures of 6–8% and 21–22% [M5] are for a type average and a tree-based model.
- **No double counting.** Measured energy is subtracted from the city total first; the synthetic part is fitted to the remainder.
- **Hold-out.** Data used to calibrate or replace is never also the test. Results are tested on places left out and on 2025 records nobody has analyzed yet.
- **Provenance.** Every figure is flagged measured, calibrated synthetic or uncalibrated synthetic.

**Blind spot.** Benchmarked commercial buildings cover about 45% of non-residential electricity (new). The rest has no building-level evidence, including federal buildings, which do not report, and those under 25,000 sq ft.

### 3. The residential gap is energy per home, not a count of homes

**In 2018 the library used about 16% more per home than was billed.** It sits about 350 GWh above EIA's 2,592 (gap check: one independent check, not itself rechecked).

| 2018 | Library | Billed | Effect, GWh |
|---|---|---|---|
| Homes | 319,665 | 328,049 | −66 (library 2.6% short) |
| kWh per home | 9,205 | 7,902 | +417 (library 16% high) |
| Weather year | 2018 | 2018 | 0 |

Vacant homes explain at most 89 GWh of the +417. Most of the rest is unexplained.

**The earlier reading, "mostly a count mismatch" (M7 Check), was wrong.** EIA's sales include 54,416 master-metered apartments that its customer count omits.

For 2025, raise the home count by about 18%, then cut use per home by about a quarter; the net change in the library total is about −10%. Part of that cut is rooftop solar, not library error. On the library's own count the factor is about 0.90, not 0.76.

**Order of work:** settle the count, add solar back, then scale use per home. That scaling is a correction, not evidence that the model works.

**Still unknown:** whether vacant homes hold accounts (if none do, the library has 12% too few occupied homes and the excess is 25%); the true 2018 count; how many apartments, and how much shared heating and cooling, are billed commercially; which end uses are too high; whether EIA's sales are fully net of solar.

### 4. Tests must be able to fail

"Same as last year" predicts 2025 city sales within 2% (rerun), so matching city sales proves nothing. Each test now has a simple rival to beat:

| Test | Trial result | Unlocks |
|---|---|---|
| Electricity of zip codes left out of the fit (gas not yet tried) | Regression misses by 6% on average; type averages 9%, raw library 10% (new). It can pass | Neighborhood annual and monthly energy, benchmarked building types only |
| City seasonal peaks on Pepco's class curve | Weather model beats copying last year for homes in winter; not for homes in summer or for commercial (new) | City hourly results, by class and season |
| Matched homes against the size regression | Not yet run | Version 1B |
| Neighborhood hours | **No public test exists** | Nothing |

Trials used data already seen, so they are not passes. The locked data decides: 2025 benchmarking now, and Pepco's hourly page after winter 2026–27 and summer 2027. Until then, city hourly results are labelled "trial only".

### 5. Peaks and winters stay uncertain

- A hundred sampled homes miss the winter peak by −18% to +35% [M4], or ±28% over the whole year [Q4]. Both are sampling error only.
- DC commercial peak shapes were off by 5% to 56%, by building type [Q5]. Only 8 of 93 commercial groups have enough models on Washington weather to support a peak (rerun).
- Washington reached 8°F in 2018. Pepco's hourly page, which starts in 2020, includes 9°F and 10°F days (new). A one-in-ten winter is nearer 6°F [M11], beyond the evidence.
- Pepco's page nets out customer solar and probably excludes losses [Q5a]. The specification handles both, but adding solar back by hour still needs sunlight data for 2022–2026.

### 6. Bills split into what can be filed and what cannot

**Filing-grade.** The arithmetic reproduces Pepco's filed distribution bills to the cent for Schedule R and one demand class [Q10].

**Illustrative.** Who pays more or less. In one invented rate change, filed totals alone left the share of homes paying more anywhere from 35% to 90% [M10]. That range is not a general finding; each case needs its own. Only Pepco's bill-frequency table would narrow it.

## Two ways to build version 1

Days are the principal's time and are judgment.

| | **1A: lite (recommended first)** | **1B: full (added to 1A)** |
|---|---|---|
| How | Benchmarking, regression, assessor data, Brattle's published equipment shares, calculated heat pump, class curve | Library homes matched to each neighborhood, published upgrades, repeated sampling |
| Can claim | City energy and emissions change by sector (building use, not billing class); neighborhood annual energy, tested for large buildings only; neighborhood change as an untested range; which large buildings to target; city heating load by hour | Adds home hours by end use, savings by housing type, and the base for bill spreads |
| Cannot claim | Home end uses; who saves | Neighborhood kW |
| Effort | 10–15 days | 12–22 more |

VPP city screening uses library homes scaled to assessor counts by type and **does not need 1B**. Illustrative bill spreads **do**. Dropping 1B drops bill spreads, home hours by end use and savings by housing type. Through v2 (all four uses) without 1B: 45–75 days.

The District planned its own city strategy with an Excel model of floor area and energy intensity [Q12]. Simulated change is not shown to be better than calculated change [M2].

## What the model supports

| Use | Scale | Supports | Confidence |
|---|---|---|---|
| **Planning** | City, level | Energy by sector | Medium: fitted |
| | City, change | Electrification and efficiency effects | **Low:** depends on gas use, heating mix and heat pump performance |
| | Neighborhood | Annual only | Low; medium-low for benchmarked types |
| **Targeting** | Large buildings | Ranked list by excess use | Medium-low until tested |
| | Homes, by tract | Where eligible homes are likely, not who saves | Low; untestable |
| **Grid** | City | Hourly change on the class curve | Low until locked seasons are tested |
| | Feeder | Nothing until Pepco's data arrives | None |
| **VPP** | City | One-hour shed; three enrollment levels | Low |
| **Microgrid** | City | List of sites worth a look | Low |
| | One metered site | Early feasibility: size, cost, survival | Medium-low |
| **Bills** | Class | Distribution bill at any usage | High for tested schedules |
| | Spread | Illustrative | Low |

**Coverage.** Homes are about 24% of DC electricity [Q5], so version 1 includes commercial buildings. District heating serves about 20% of modelled commercial floor area (rerun) and is now its own fuel. The library explains only 35% of commercial gas sales (rerun); the rest is reported as unexplained, not scaled. The published home heat pump fits 63% of DC sample homes [Q13]; the commercial one, 78% of floor area (rerun).

**VPP.** In DC the order is local peak shaving, then PJM demand response, then PJM's aggregation route from February 2028 [Q7]. In one New York winter-2040 study, enrollment moved kW more than any device assumption [M8]. The societal cost test is withdrawn until avoided costs and program costs are supplied.

**Microgrid.** Screen law and interconnection first: serving several customers makes a DC microgrid a public utility [Q8]. Default pass mark: critical load survives 72 hours from 95% of start times, over at least five weather years (judgment; national hub guidance (USDN) plans for 72 hours [Q8]). Hourly sunlight is registered for 2018 only. Until a source for four more years is found, results are labelled "one weather year" and no pass is stated.

**Wider resilience is out of the first versions**: homes in a heat or cold outage, hubs, neighborhood need. The library reports load, not indoor temperature. This narrows your stated purpose and needs your agreement.

**Neighborhood warning, to print on every result:** *Do not use this to decide whether your street's equipment is adequate.*

**Other cities.** The method transfers; DC's free city sales, monthly building data and hourly curves mostly do not. ComStock 2025 releases overstate 27 states, not DC [M4].

**Who can defend it.** The principal, as screening. A contested filing also needs a rates expert; network claims need a power engineer (judgment).

## Decisions for the principal

| # | Decision | Default | Why | Depends on |
|---|---|---|---|---|
| 1 | One model or shared library? | **Shared library, separate tools** | Uses need different bases | Wanting more than one use |
| 2 | Lite or full version 1? | **1A, then decide** | Cheaper; its tests look passable. Dropping 1B drops bill spreads, home hours by end use and savings by housing type; VPP city screening stays | Need for those three |
| 3 | Which first? | **Filed bills, then 1A** | Already reproduces filings | Live proceedings |
| 4 | Which year? | **2025 buildings, 2018 weather** | Clients ask about today | Settling the 2025 home count. Hourly city results use 2025 weather for any class whose weather test has not passed |
| 5 | What is a neighborhood? | **Joined tracts: 1,000+ dwellings, 20+ benchmarked buildings** | Matches the smallest scale tested, not the typical one: the zips held 34 to 266 buildings, about 110 at the middle. The two under 50 buildings missed by 15% on average (reviewer) | Your clients' areas |
| 6 | What may its report show? | **Annual only; no kW** | Nothing tests kW | Pepco feeder data |
| 7 | Leave wider resilience out for now? | **Yes** | No suitable tool yet | Client demand |
| 8 | Electrify commercial buildings in version 1? | **Yes** | 76% of electricity is not homes | Boiler assumptions |
| 9 | Use Pepco's hourly page? | **Internally; publish nothing new, and take down what is already public** | Terms unread. Q5a prints Pepco class energy and peaks, and Spec 6 prints errors derived from them. Making the repository private does not recall copies | Exelon's terms; Pepco |
| 10 | Keep this repository public? | **Make it private until reviewed.** Do this *before* the next push | It names a regulator's error, criticizes Brattle, holds derived Pepco figures and shows our data strategy | Your openness goals |
| 11 | How much effort? | **Bills plus 1A: 18–30 days**, with a stop after each. Through all four uses, 57–97 (45–75 without 1B); everything, 80–142 | Asserted, not evidenced; could double | Budget |
| 12 | Outside reviewers? | **Rates expert, power engineer, DC counsel**, as each use nears a client | Limits above | Budget |

## Data requests, ranked

| Rank | Who | Exactly what | Unlocks |
|---|---|---|---|
| 1 | Pepco | Hourly load by feeder and substation (2024, earlier if held; at least eight radial groups), ratings, transfers, customers by class, solar, building-to-feeder table, permission to publish | Every neighborhood hourly result, and its only test |
| 2 | Pepco | Bills by kWh band and season; by kW and load factor | Who pays more [M10] |
| 3 | Pepco | How apartment buildings split between residential and commercial schedules, including shared heating and cooling; whether vacant homes keep accounts; class definitions, losses and reuse terms for the hourly page | Home count; class split; public use of the hourly test |
| 4 | DOEE, Architecture 2030 | Zero Cities DC building file; Roadmap building types; Clean Energy DC workbook; audits | Second stock count; heating equipment [M3a, Q12] |
| 5 | GSA, universities, district plants | Annual energy and steam by building | The commercial blind spot |
| 6 | A site owner | Meter data, critical services, one-line diagram | First microgrid study [Q8] |
| 7 | PSC staff | Avoided-cost inputs; the CO2 error below | Cost tests [Q11] |

If Pepco refuses, city planning, targeting, class bills and one-site microgrids still stand.

## Risks and open questions

- **Heating mix or heat pump performance is wrong.** Every electrification result depends on both. Commercial boiler replacement rests on simulated runs (ComStock upgrade 15), not field data; district plants have no source.
- **Legal.** Using a page offered "for informational" purposes with unread terms [Q5a], or presenting microgrid sizing without a licensed engineer, may create liability (judgment). Ask counsel.
- **Brattle over-used.** Use 3,040–3,210 MW as its 2040 range [M11], and compare growth, not level.
- **Rates change.** The Court of Appeals vacated the rate order; current rates are provisional [Q10].
- **AI-written code looks right and is not.** Reference values sit where agents cannot edit them.
- **PSC workbook.** Its 2025–2029 CO2 rates are wrong, understating avoided CO2 value by 41–68% in those years [Q11-workbook-verification]. Do not file with it.
- **Excluded:** M3b (unchecked).

## What changed after the third challenge

| Topic | Before | Now |
|---|---|---|
| Residential gap, 2025 | Cut library homes by a quarter | Settle the count (+18%), add solar back, then cut use per home by about a quarter; net about −10% |
| Buildings under 25,000 sq ft | Regression trusted | Unproven; three methods shown as a range |
| Apartments | Could be counted twice | Benchmarked buildings and other dwellings kept apart |
| City hourly change | Base and change could use different weather years | One year always: 2025 if the weather test fails |
| Commercial heat pumps | No boiler source; lighting savings mixed in | Simulated boiler source; lighting separated; own test |
| Weak tests | Targeting, apartments and home shape could not decide | Harder rivals; home shape waits for new seasons |
| Dropping 1B | Cost not stated | Loses bill spreads, home hours by end use and savings by housing type; VPP stays |
| Pepco figures | Publish nothing new | Also take down what is public |

## Response to the first challenge

| # | Response | Where |
|---|---|---|
| 1 | Accepted; redone. City sales no longer count as a test | Rec 4; Spec 6 |
| 2 | Accepted | Coverage; Spec 5.6 |
| 3 | Accepted; E-12 restored for 2018 | Spec 5.2 |
| 4 | Accepted; bound recomputed per case. Needs Pepco's table | Rec 6; Spec 7.4 |
| 5 | Accepted | Rec 1 |
| 6 | Accepted | Spec 3.3 |
| 7 | Accepted; totals shown | Decision 11 |
| 8 | Accepted; both gas ratios rerun and printed | Spec 5.3 |
| 9 | Accepted | Spec 5.3 |
| 10 | Accepted; solar and weather fixed | Spec 5.4 |
| 11 | Accepted; neighborhood defined | Spec Terms, 5.5 |
| 12 | Accepted | Spec 5.6 |
| 13 | Accepted; gates redesigned | Spec 6 |
| 14 | Partly; billed kW is a test only | Spec 5.7 |
| 15 | Partly; two cost-shift tests are out until inputs arrive | Spec 7.4 |
| 16 | Accepted | Spec 5.7 |
| 17 | Accepted | Spec 5.4 |
| 18 | Accepted | Spec 2 |
| 19 | Accepted | Spec 3.1 |
| 20 | Accepted | Spec 7.3 |
| 21 | Accepted, except workplace and fleet charging | Spec 5.6, 11 |
| 22 | Accepted; rowhouse limit stated | Spec 5.5 |
| 23 | Accepted | Spec 8 |
| 24 | Accepted; dated sources given | Spec 3.2 |
| 25 | Accepted; now has version and test | Spec 7.5, 9 |
| 26 | Accepted | Spec 12 |
| 27 | Accepted | Spec 1 |
| 28 | Accepted; pass marks and labels completed | Spec 6, 7.3 |
| 29 | Accepted; answer reversed, then confirmed for 2018 by the gap check | Rec 3 |
| 30 | Accepted | Risks |

## Response to the second challenge

Every reviewer calculation relied on was rerun and reproduced.

| # | Response | Where |
|---|---|---|
| 1 | Accepted. No test releases neighborhood kW | Rec 4; Spec 6 |
| 2 | Partly. Vacancy figures reproduce, but the gap is use per home, not vacancy | Rec 3; Spec 5.1 |
| 3 | Accepted; made the default | Two ways; Spec 9 |
| 4 | Accepted | Spec 7.5, 9 |
| 5 | Accepted; narrowing put to you | Decision 7; Spec 1 |
| 6 | Accepted; no longer a gate | Spec 6 |
| 7 | Accepted; report only | Spec 6 |
| 8 | Accepted; must beat last year's bills | Spec 6, G3 |
| 9 | Accepted | Spec 5.6, G7 |
| 10 | Accepted; allowance fitted elsewhere, tested on other places | Spec 6, G4 |
| 11 | Accepted; colder days also found | Spec 5.2 |
| 12 | Accepted | Spec 5.2 |
| 13 | Accepted | Spec 5.2, 7.1 |
| 14 | Accepted | Spec 5.5 |
| 15 | Accepted | Spec 5.4 |
| 16 | Accepted | Spec 5.4 |
| 17 | Accepted. Boilers have a published source; district plants only an assumption | Spec 5.6 |
| 18 | Accepted | Spec 5.3 |
| 19 | Accepted; not scaled | Spec 5.3 |
| 20 | Accepted | Rec 6; Spec 7.4 |
| 21 | Accepted; claim removed | Rec 3 |
| 22 | Accepted; claim and level figures removed. Test errors in percent remain | Rec 4 |
| 23 | Accepted | VPP |
| 24 | Accepted | Spec 7.2 |
| 25 | Accepted; test withdrawn | Spec 7.2 |
| 26 | Accepted | Spec 7.3 |
| 27 | Accepted | Spec 7.3 |
| 28 | Accepted | Spec 4 |
| 29 | Accepted | Decision 5; Spec Terms |
| 30 | Accepted; still untried | Spec 5.5, 10 |
| 31 | Accepted | Spec 9 |
| 32 | Accepted | Rec 2; Spec 5.4 |
| 33 | Accepted | Supports table |
| 34 | Accepted | Decision 11 |
| 35 | Accepted | Decision 10 |
| 36 | Accepted | Risks |
| 37 | Accepted | Spec 5.7, 7.2 |
| 38 | Accepted | Spec 5.2 |
| 39 | Accepted | Rec 1; Spec 6 |
| 40 | Accepted; both explained | Rec 5; Spec 8 |
| 41 | Partly. Supply-rate dates sourced; tariff sheets not yet pulled; census host blocked here | Spec 3.2 |
| 42 | Accepted; closed | Coverage; Spec 5.6 |

## Response to the third challenge

Verdict: ready with named corrections. All 24 are in. The reviewer's own figures were not rechecked and are labelled so.

| # | Response | Where |
|---|---|---|
| 1 | Applied | Spec 7.1(3); G5 fail rule; Decision 4 |
| 2 | Applied | Spec 5.2(5), 5.2(6) |
| 3 | Applied | Spec 6, G5 |
| 4 | Applied; the COP of 2.5 stays labelled unchecked | Spec 5.6 |
| 5 | Applied | Spec 5.6, state table |
| 6 | Applied | Risks; second response, row 17 |
| 7 | Applied with change: Spec 2.1, 5.3(3) and 5.4(7) also edited, because they still split sales by class or put all apartments on the regression | Spec 2.3 |
| 8 | Applied | Spec 2.3; G9 |
| 9 | Applied with change: split across steps 3 and 4 so later step numbers hold | Spec 2.2 |
| 10 | Applied; split trial figures shown, labelled unchecked | Spec 6, G2; Rec 2 |
| 11 | Applied | Spec 6, G7c; Spec 9 |
| 12 | Applied with change: the count, solar, scale order added from the gap check | Rec 3; Spec 5.1, 5.3(1) |
| 13 | Applied | Spec 5.1 |
| 14 | Applied; test table here matched | Spec 6, G4; Rec 4 |
| 15 | Applied; version 1B exit matched | Spec 6, G6; Spec 9 |
| 16 | Applied | Spec 7.5 |
| 17 | Applied | Spec 6, G1; 2.2(2), 2.2(6) |
| 18 | Applied; "opened once per release" now reads "opened once", to match | Spec 2.4; G3 |
| 19 | Applied | Rec 2; Spec 2.2, 8 |
| 20 | Applied. It exposes a gap: adding solar back to the hourly curve also needs sunlight for 2022–2026. Marked open | Spec 3.2, 5.2(3), 7.3(4); Microgrid |
| 21 | Applied | Spec 5.6 |
| 22 | Applied; version tables matched | Two ways; Decisions 2, 11; Spec 7.2, 7.4, 9 |
| 23 | Applied | Decision 5; Spec 8 |
| 24 | Applied as wording. Nothing has been taken down: that is your decision | Decisions 9, 10; Microgrid; Spec 7.3(5) |

The reviewer's problem list also suggests smaller fixes (rows 25–32) outside the closed list. **They are not applied.** The main one: the comparison of library peaks with Exhibit E-12 (Spec 5.2; G6) did not reproduce. The reviewer got +12% in winter and −5% in summer (unchecked), not +16% and −2%.
