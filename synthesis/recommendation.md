# Community energy model: method and tool recommendation

**Date:** 2026-12-28 · **Status:** third draft, updated for the Pepco public data atlas, then **corrected after the fifth review on 2026-12-28; the corrected text has not been re-reviewed**. For the principal's approval
**Basis:** findings Q1–Q13 and Q5a, method studies M1–M11, series D (DA to DE, DB2, DD2), each as corrected by its Check. "Spec" is `synthesis/model-specification.md`; "Atlas" is `synthesis/pepco-data-atlas.md`, and **[Atlas]** marks edits made from it. What changed, and the answer to each review point, is in `synthesis/response-to-challenges.md`.
**Labels:** a source ID means checked evidence. *Rerun* = the second reviewer's calculation, reproduced here. *New* = calculated for the third draft (`analysis/synthesis-3/`), rerun by the third reviewer. *Reviewer* = the third reviewer's own calculation, unchecked. *Gap check* = `synthesis/check-residential-gap.md`, one independent check, rerun in review 4. *Review 4, reproduced* = the fourth reviewer's calculation, rerun here on freshly downloaded public data (scripts in `analysis/review-4/` and `analysis/edit-4/`). *Review 5, rerun* = the fifth reviewer's calculation, rerun here with separate code (`analysis/edit-5/`). *Judgment* = reasoned, not demonstrated.

## Recommendation

Build **one shared library of building stock, load profiles and tariffs, with separate tools on top**: grid, virtual power plant (VPP), microgrid, bills and targeting. **Measured data leads. Synthetic profiles fill only what is not measured.**

1. **Start now** with the tool that reproduces Pepco's filed bills.
2. **Then build a lighter version 1 (1A)**: city planning and large-building targeting, from benchmarking, a size-adjusted regression and a calculated heat pump load.
3. **Decide after that** whether the full version (1B), which matches library homes to local ones, is worth its cost.

**Bills plus 1A takes about 18–30 days (judgment). No hourly city result can pass its test before spring 2027 (winter) or autumn 2027 (summer); until then it is "trial only".**

Treat it as a planning and screening model. City energy is *fitted* to billed sales, about 10.2 TWh in 2025; every source starts from Pepco's billing, so nothing outside confirms it. Pepco's market report shows 9.1, probably because it omits customers billed separately by their supplier (Pepco's 2011 explanation; not confirmed today) **[Atlas]**. **No neighborhood kW is released**, because no public data can test it.

Judgment: no precedent was found for one model serving all these uses, or one person building one [Q1, Q12].

## Why this design

### 1. Each layer uses its strongest evidence

| Option | Best at | Not enough alone because |
|---|---|---|
| **A. Measured load plus change** | Real load; Brattle used it on 676 of Pepco's 827 DC feeders [M6] | No customers, so no bills or targeting |
| **B. Library matched to local buildings** | Customers, end uses, upgrades | Matching is untested against meters [Q4] |
| **C. Benchmarking statistics** | Monthly electricity for about 2,600 large buildings [Q3] | No hours; almost nothing under 25,000 sq ft or for houses [M5] |
| **D. Unconnected tools** | Each ships alone | Stock and tariffs drift apart (judgment) |
| **Recommended** | A for grid, C for energy level, B for shape and change | More joins to get right |

SynCity (New York City) joined C and B, missing held-out hours by 6.4%. It tested nothing hourly below city level [M5a].

**What would change the choice.** If only grid planning matters and Pepco's feeder data arrives, use A alone. If only one use is wanted, build that tool alone.

### 2. Measured data has two roles

It **calibrates** the synthetic model and **replaces** it wherever a measurement exists.

- **Order of preference.** Annual and monthly energy: the building's own record, then a regression, then the library. Hours: a meter or feeder, then Pepco's class curve (city only), then the library.
- **Size bias.** Large-building averages overstate smaller buildings by about 21%. A regression including size removes most of it for buildings of 25,000–50,000 sq ft; smaller ones remain unproven and cannot be tested on 2025 records. On zip codes left out of the fit, the ridge regression missed by 6% on average and about 15–18% in a bad case (new). The checked figures of 6–8% and 21–22% [M5] are for a type average and a tree-based model.
- **No double counting.** For non-residential buildings, measured energy is subtracted from the city total first and the synthetic part is fitted to the remainder. Homes are fitted on the whole residential class, because the share of benchmarked apartments billed there is unknown.
- **Hold-out.** Data used to calibrate or replace is never also the test. Results are tested on places left out and on 2025 records nobody has analyzed yet.
- **Provenance.** Every figure is flagged measured, calibrated synthetic or uncalibrated synthetic.

**Blind spot.** Benchmarked commercial buildings cover about 45% of non-residential electricity (new). The rest has no building-level evidence, including federal buildings, which do not report, and those under 25,000 sq ft.

### 3. The residential gap is energy per home, not a count of homes

**In 2018 the library used about 16% more per home than EIA's sales imply, and 22% more than Pepco's own filed sales.** It sits about 350 GWh above EIA's 2,592 (gap check).

| 2018 | Library | Billed | Effect, GWh |
|---|---|---|---|
| Homes | 319,665 | 328,049 | −66 (library 2.6% short) |
| kWh per home | 9,205 | 7,902 | +417 (library 16% high) |
| Weather year | 2018 | 2018 | 0 |

Vacant homes explain at most 89 GWh of the +417. Most of the rest is unexplained.

**The earlier reading, "mostly a count mismatch" (M7 Check), was wrong.** EIA's sales include 54,416 master-metered apartments that its customer count omits.

For 2025, raise the home count by about 18%. Against sales *as recorded*, use per home would then need a cut of about a quarter (factor 0.76; 0.90 on the library's own count). **Add solar back first and the cut is about a fifth (factor 0.80–0.83), leaving the library total about 2–6% lower** (review 4, reproduced; it rests on EIA's solar estimate). Never apply the quarter after adding solar back.

**Order of work:** settle the count, add solar back, then scale use per home. That scaling is a correction, not evidence that the model works.

**Still unknown:** whether vacant homes hold accounts (if none do, the library has 12% too few occupied homes and the excess is 25%). Early evidence says they mostly do: 2020–2024 billed homes average about 10% above Census households (review 4; arithmetic reproduced, but the Census figure comes from a search summary and is unchecked). Also unknown: the true 2018 count; how many apartments, and how much shared heating and cooling, are billed commercially; which end uses are too high; whether EIA's sales are fully net of solar.

### 4. Tests must be able to fail

"Same as last year" predicts 2025 city sales within 2% (rerun), so matching city sales proves nothing. Each test now has a simple rival to beat:

| Test | Trial result | Unlocks |
|---|---|---|
| Electricity of zip codes left out of the fit (gas not yet tried) | Regression misses by 6% on average; type averages 9%, raw library 10% (new). It can pass | Neighborhood annual and monthly energy, benchmarked building types only |
| City seasonal peaks on Pepco's class curve | Weather model beats copying last year for homes in winter; not for homes in summer or for commercial (new). Under the new limit, the 2025 winter trial would fail | City hourly results, by class and season |
| Matched homes against the size regression | Not yet run | Version 1B |
| Substation yearly peaks **[Atlas]** | Simple rules on 2025 peaks: guessing the average misses by 36%, customer counts 28%, transformer capacity 19%, counting feeders 8% (review 5, rerun). Model not yet run. A 2025 result is a trial; the gate is the 2026 peaks, due April 2027 | Substation peaks without past data |
| Radial feeder groups **[Atlas]** | Future gate; needs request 1. Pepco's own forecast, summed over the feeders, misses the measured peak by −1.5% and +23% at the two groups that can be compared. That does not test the model | Nothing yet |
| Neighborhood hours | **No public test exists** | Nothing |

Trials used data already seen, so they are not passes. The locked data decides: 2025 benchmarking now, Pepco's hourly page after winter 2026–27 and summer 2027, and the 2026 substation peaks. Until then, city hourly results are labelled "trial only".

### 5. Peaks and winters stay uncertain

- A hundred sampled homes miss the winter peak by −18% to +35% [M4], or ±28% over the whole year [Q4]. Both are sampling error only.
- DC commercial peak shapes were off by 5% to 56%, by building type [Q5]. Only 8 of 93 commercial groups have enough models on Washington weather to support a peak (rerun).
- Washington reached 8°F in 2018. Pepco's hourly page, which starts in 2020, includes 9°F and 10°F days (new). A one-in-ten winter is nearer 6°F [M11], beyond the evidence.
- Pepco's page nets out customer solar and probably excludes losses [Q5a]. The specification handles both, but adding solar back by hour still needs sunlight data for 2022–2026. Until then the net curve is fitted.
- **[Atlas]** DC is 37% (±1) of the Pepco zone's energy and 33% (±2) of its peak; the 33% assumes that load missing from the class series has the same shape as the rest. One fixed share puts DC's yearly peak 10–18% too high, so never scale hours with it.

### 6. Bills split into what can be filed and what cannot

**Filing-grade.** The arithmetic reproduces Pepco's filed distribution bills to the cent for Schedule R and one demand class [Q10].

**Illustrative.** Who pays more or less. In one invented rate change, filed totals alone left the share of homes paying more anywhere from 35% to 90% [M10]. That range is not a general finding; each case needs its own. The best public *constraint* is the whole-class usage table for 2021–22. It holds two totals a month, not a distribution, so it bounds the spread and does not show it; the 2012 and 2018 tables are not usable for today **[Atlas]**. A current table by use band is still needed.

## Two ways to build version 1

Days are the principal's time and are judgment.

| | **1A: lite (recommended first)** | **1B: full (added to 1A)** |
|---|---|---|
| How | Benchmarking, regression, assessor data, Brattle's published equipment shares, calculated heat pump, class curve | Library homes matched to each neighborhood, published upgrades, repeated sampling |
| Can claim | City energy and emissions change by sector (building use, not billing class); neighborhood annual energy, tested for large buildings only; neighborhood change as an untested range; which large buildings to target; city heating load by hour ("trial only" until its weather test passes); published substation peaks and forecasts **[Atlas]** | Adds home hours by end use, savings by housing type, and the base for bill spreads |
| Cannot claim | Home end uses; who saves | Neighborhood kW |
| Effort | 10–15 days | 12–22 more |

VPP city screening uses library homes scaled to assessor counts by type and **does not need 1B**. Illustrative bill spreads **do**. Dropping 1B drops bill spreads, home hours by end use and savings by housing type. Through v2 (all four uses: planning, VPP, microgrid and bills) without 1B: 45–75 days.

Simulated change is not shown to be better than calculated change [M2].

## What the model supports

| Use | Scale | Supports | Confidence |
|---|---|---|---|
| **Planning** | City, level | Energy by sector | City total: medium, fitted. **Split between homes and other buildings: low to medium, because only their sum is reconciled** |
| | City, change | Electrification and efficiency effects | **Low:** depends on gas use, heating mix and heat pump performance |
| | Neighborhood | Annual only | Low; medium-low for benchmarked types |
| **Targeting** | Large buildings | Ranked list by excess use | Medium-low until tested |
| | Homes, by tract | Where eligible homes are likely, not who saves | Low; untestable |
| **Grid** | City | Hourly change on the class curve | Low until locked seasons are tested |
| | Substation **[Atlas]** | Summer peak 2009–2025; forecast headroom against normal rating (rating tables stay local; map terms unread) | Peak high; headroom low |
| | Feeder | Nothing until Pepco's data arrives | None |
| **VPP** | City | One-hour shed; three enrollment levels | Low |
| **Microgrid** | City | List of sites worth a look | Low |
| | One metered site | Early feasibility: size, cost, survival | Medium-low |
| **Bills** | Class | Distribution bill at any usage | High for tested schedules |
| | Spread | Illustrative | Low |

**Coverage.** Homes are about 24% of DC electricity [Q5], so version 1 includes commercial buildings. District heating serves about 20% of modelled commercial floor area (rerun) and is now its own fuel. The library explains only 35% of commercial gas sales (rerun); the rest is reported as unexplained, not scaled. The published home heat pump fits 63% of DC sample homes [Q13]; the commercial one, 78% of floor area (rerun).

**VPP.** In DC the order is local peak shaving, then PJM demand response, then PJM's aggregation route from February 2028 [Q7]. In one New York winter-2040 study, enrollment moved kW more than any device assumption [M8]. No measured demand-response reduction or citywide home EV charging is public in DC, only device and vehicle counts **[Atlas]**. Pepco cancelled its Congress Heights battery and wrote off $2.6 million because the load did not appear: the closest DC precedent for storage in place of wires, and a caution on peak-shaving value **[Atlas]**. The societal cost test is withdrawn until avoided costs and program costs are supplied.

**Microgrid.** Screen law and interconnection first: serving several customers makes a DC microgrid a public utility [Q8]. Ask early whether the site is on a downtown network feeder **[Atlas]**. Default pass mark: critical load survives 72 hours from 95% of start times, over at least five weather years (judgment; national hub guidance (USDN) plans for 72 hours [Q8]). Hourly sunlight is registered for 2018 only. Until a source for four more years is found, results are labelled "one weather year" and no pass is stated.

**Wider resilience is out of the first versions**: homes in a heat or cold outage, hubs, neighborhood need. The library reports load, not indoor temperature. This narrows your stated purpose and needs your agreement.

**Neighborhood warning, to print on every result:** *Do not use this to decide whether your street's equipment is adequate.*

**Other cities.** The method transfers; DC's free city sales, monthly building data and hourly curves mostly do not. ComStock 2025 releases overstate 27 states, not DC [M4].

**Who can defend it.** The principal, as screening. A contested filing also needs a rates expert; network claims need a power engineer (judgment).

## Decisions for the principal

| # | Decision | Default | Why | Depends on |
|---|---|---|---|---|
| 1 | One model or shared library? | **Shared library, separate tools** | Uses need different bases | Wanting more than one use |
| 2 | Lite or full version 1? | **1A, then decide** | Cheaper; its annual electricity test looks passable; its gas and heat pump tests are untried. Dropping 1B drops bill spreads, home hours by end use and savings by housing type; VPP city screening stays | Need for those three |
| 3 | Which first? | **Filed bills, then 1A** | Already reproduces filings | Live proceedings |
| 4 | Which year? | **2025 buildings, 2018 weather** | Clients ask about today | Settling the 2025 home count. Annual results use 2018 weather. **All hourly city results in 1A use 2025 weather**, because no class can pass its weather test before 2027 |
| 5 | What is a neighborhood? | **Joined tracts: 1,000+ dwellings, 20+ benchmarked buildings** | Matches the smallest scale tested, not the typical one: the zips held 34 to 266 buildings, about 110 at the middle. The two under 50 buildings missed by 15% on average (reviewer) | Your clients' areas |
| 6 | What may its report show? | **Annual only; no kW** | Nothing tests kW. The feeder-group gate (Spec G8) could change this, with your approval **[Atlas]** | Pepco feeder data |
| 7 | Leave wider resilience out for now? | **Yes** | No suitable tool yet | Client demand |
| 8 | Electrify commercial buildings in version 1? | **Yes** | 76% of electricity is not homes | Boiler assumptions |
| 9 | Use Pepco's hourly page and map? **[Atlas]** | **Raw data internally only. Printed figures stay public, as you decided** | Reuse terms are unread for both. *Public now:* the atlas, survey text (DA to DE), Q5a, the reviews, Rec, Spec, and `E/dc_share_of_pepco_zone_by_year.csv`, all with derived figures. *Held back by `.gitignore`:* raw map extracts, customers by zip, five map-derived atlas tables, four `B2/` tables with account-level or single-customer values (list: Spec 3.2). Raw hourly data are not in the repository. Removing a file does not remove earlier versions; you decided on 2026-12-24 to leave the history as it is | Exelon's terms, for the map too; Pepco |
| 10 | Keep this repository public? | **Open: not yet decided.** You told us to push Pepco-derived figures as is and to leave the history alone; neither settles whether the repository stays public. Our advice remains private until reviewed | It names a regulator's error, criticizes Brattle, holds derived Pepco figures and shows our data strategy. Making it private later does not recall copies | Your openness goals |
| 11 | How much effort? | **Bills plus 1A: 18–30 days**, with a stop after each. Through all four uses (planning, VPP, microgrid, bills), 57–97 (45–75 without 1B); everything, 80–142 | Asserted, not evidenced; could double | Budget |
| 12 | Outside reviewers? | **Rates expert, power engineer, DC counsel**, as each use nears a client | Limits above | Budget |
| 13 | What if a locked test fails? | **Report the failure, withdraw that claim, and wait for next year's records** | Otherwise the test is repeated until it passes | – |
| 14 | Who may see "trial only" results? | **You only; not clients** | No test has been passed | Client need |

## Data requests, ranked

**[Atlas]** Pepco items go best as data requests in an open Commission case, through a party to it; counsel should say which. Atlas 3.5 has fuller wording, but predates the reading below. This table replaces requests 1–5 in `agenda/research-agenda.md`.

**The aggregation rule.** D.C. Code § 34-1507(a)(3), as enacted in 2014 (D.C. Act 20-385), says aggregated consumption data *may* be provided when at least 5 customer accounts are combined, no single account is over 80% of the energy, and no identifying information is included. The one exception covers only the third condition, for a building owner who supplies the information. It permits release; it does not require it. **Later amendments are unchecked; counsel should confirm the current text.**

| Rank | Who | Already public, and where | Ask for | Unlocks |
|---|---|---|---|---|
| 1 | Pepco | Substation customers and summer peaks, 2009–2025 (annual reports; `atlas/substation_long.csv`). No hourly load except one day at Waterfront | Hourly load **in MW**, 2024, for every substation and for eight radial feeder groups (Benning, Alabama Avenue, Fort Slocum, Van Ness, 12th & Irving, Florida Avenue, Little Falls, Southwest), with fixed feeder lists, customers by class and dated switching. Its consultant received this for 812 of 827 feeders and 41 of 45 substations. Ask separately whether 2025 is held. Each group to hold at least five accounts, none above 80%. Shapes only as a fallback | Every sub-city hourly result, and its only test |
| 2 | Pepco | Whole Schedule R class, two totals a month by use block, monthly 2021–22 (FC1176; `B/billing_determinants_blocks_rad_2021_2022.csv`) | 2025 customers and kWh by 100 kWh band and month, discount and other; `MGT LV` and `GT LV` by kW and load factor. Each band to hold at least five accounts, none above 80% | Who pays more [M10] |
| 3 | Pepco | Flats behind master meters: 51,736 (billing filings). Class codes and loss factors, mostly (supplier tariff filings) | Individually metered flats; shared heating and cooling; current count of vacant-home accounts; what `MGTLV` covers; whether the 2026 loss factors were approved | Home count; class split |
| 4 | Pepco | Ratings are visible for 670 of 772 feeders, reuse not cleared (load map). Solar: 388 of 609 feeders read zero (heat map) | Firm ratings; **solar by feeder**, other generation apart; a building-to-substation table | Headroom; solar add-back; a fair substation test (G10) |
| 5 | DOEE, Architecture 2030 | – | Zero Cities DC building file; Roadmap building types; Clean Energy DC workbook; audits | Second stock count; heating equipment [M3a, Q12] |
| 6 | GSA, universities, district plants | – | Annual energy and steam by building | The commercial blind spot |
| 7 | A site owner | Network or radial area (load map) | Meter data, critical services, one-line diagram | First microgrid study [Q8] |
| 8 | PSC staff | – | Avoided-cost inputs; the CO2 error below | Cost tests [Q11] |
| – | Pepco/Exelon, by letter, through counsel | – | Written permission to reuse the maps and hourly page. A licence, not a data request | Publication |

If Pepco refuses, city planning, targeting, class bills and one-site microgrids still stand.

## Risks and open questions

- **Heating mix or heat pump performance is wrong.** Every electrification result depends on both. Commercial boiler replacement rests on simulated runs (ComStock upgrade 15), not field data; district plants have no source.
- **Legal.** Using a page offered "for informational" purposes with unread terms [Q5a], or presenting microgrid sizing without a licensed engineer, may create liability (judgment). Ask counsel.
- **Brattle over-used.** Use 3,040–3,210 MW as its 2040 range [M11], and compare growth, not level.
- **Rates change.** The Court of Appeals vacated the rate order; current rates are provisional [Q10].
- **AI-written code looks right and is not.** Reference values sit where agents cannot edit them.
- **PSC workbook.** Its 2025–2029 CO2 rates are wrong, understating avoided CO2 value by 41–68% in those years [Q11-workbook-verification]. Do not file with it.
- **Excluded:** M3b (unchecked).
