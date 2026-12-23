# Community energy model: method and tool recommendation

**Date:** 2026-12-23 · **Status:** second draft, for the principal's approval
**Basis:** findings Q1–Q13 and Q5a, and method studies M1–M11, each as corrected by its Check.
**Labels:** a source ID in brackets means a checked source backs the claim. *Judgment* means reasoned, not demonstrated. *Unchecked* means a first-challenge calculation nobody has verified ([RT1], `synthesis/red-team-1.md`).

## Recommendation

Build **one shared library of load profiles, building stock and tariffs, with four separate tools on top**: grid, virtual power plant (VPP), microgrid and bills. Inside it, let the best evidence lead each layer:

- **Measured load is the base** for grid results wherever a curve exists. The model adds only the change.
- **Metered benchmarking sets the energy level** of large commercial, apartment and institutional buildings.
- **ResStock and ComStock profiles supply** hourly shape, end uses, home bills and the effect of upgrades.

Start with a bill tool that reproduces Pepco's filings, and with settling how many homes the residential total covers. Then build city planning. Treat it as a screening and planning model: city energy is *fitted* to published sales, not independently confirmed, and no neighborhood hourly result can be validated with public data.

This is judgment. No precedent was found for one model serving all four uses, or for one person building one [Q1, Q12].

## Why this design

### 1. Each layer uses the evidence that is strongest for it

| Option | What it does best | Why it is not enough alone |
|---|---|---|
| **A. Measured load plus change** | Starts from real load. Brattle used it on 676 of Pepco's 827 DC feeders [M6] | Shows no customers, so no bills or targeting. Brattle reports no model-versus-meter error [Q5] |
| **B. Library weighted to local buildings** | Gives customers, end uses and upgrades | Matching on public traits is untested against meters [Q4]. Monthly data cannot confirm hours [M7] |
| **C. Benchmarking-led statistics** | Real monthly energy for about 2,600 large DC buildings [Q3] | No hours, no unbuilt measures, almost nothing under 25,000 sq ft or for single homes [M5, Q3] |
| **D. Four unconnected tools** | Each ships and is defended alone | Four versions of stock, tariffs and scenarios would drift apart (judgment) |
| **Recommended: shared library, separable tools** | A for grid, C for large-building energy, B for shape, homes and change | More joins to get right; its consistency benefit is untested [Q12] |

SynCity, a peer-reviewed New York City model, is precedent for joining C and B. It estimated annual energy statistically, then fitted building shapes to the city's hourly curve, missing held-out hours by 6.4%. Its weights are not unique, and nothing below city level was tested hourly [M5a]. We would use its fit as a cross-check, not as the main method.

**What would change the choice.** If only grid planning matters and Pepco's feeder data arrives, use A alone. If matching fails its test, fall back to A plus C plus the filed-bill tool. If only one use is wanted, build that tool alone.

### 2. A public hourly check now exists, but only for the whole city

Pepco posts hourly DC load for three classes (residential, small, large) from March 2020, without a login. Annual residential totals sit within 1–3% of federal (EIA) sales for 2021–2025 [Q5a].

- **It can test** the city's hourly shape and each class's summer and winter peaks.
- **It cannot test** a neighborhood, a rate schedule or an end use.
- **Cautions.** It is a settlement estimate, not confirmed as metered. EIA and Pepco's page both rest on Pepco's records, so agreement is not independent proof. Reuse terms are unread [Q5a]. This document therefore repeats none of its load figures.

### 3. The gap in the residential total is mostly a count of homes

The library shows 2.94 TWh for DC homes; EIA shows 2.59 for 2018. Per home they nearly agree: 9,205 against 9,426 kWh. The library simply holds about 45,000 more dwellings than EIA has customers [M7]. Separately, Pepco's monthly filing runs 10–14% below EIA. Most of the gap is in load served by other suppliers, and master-metered apartments are the best candidate for the home part (inference) [Q5a].

So the first build step is to **settle the unit count, with a pass/fail test**. Fitting energy before that would hide a counting error inside the weights. Gas needs the same discipline: the first draft never calibrated it, and an unchecked comparison puts the library well below EIA gas sales [RT1].

### 4. Peaks stay uncertain, and we can say by how much only in part

| Source of error | Size | Read it as |
|---|---|---|
| Monthly fit, weights that follow building traits | About ±3% on the city home peak [M7] | Checker's own test, against the library only |
| Monthly fit, worst case an optimizer can build | −16% to +43% [M7] | Mathematical extremes, not a range to quote |
| 100 sampled homes, winter peak | −18% to +35% [M4] | Sampling only |
| Homes across Baltimore's utility area, after calibration | +10% summer, +22% winter [Q1] | One nearby territory, not DC |
| DC commercial types, peak shape | 5% to 56% [Q5] | 2021 model, by type, partly in-sample |
| ComStock weather | Only half of DC floor area was simulated on Washington's weather file [M4] | Commercial peaks need correction or a check against Pepco's curve |
| Weather year | 22 of 31 years were colder than 2024 [M11] | 2024 is too mild for winter planning |

Brattle's 10°F "one-in-ten" morning also looks too mild. About one year in three reached it, and a true one-in-ten is nearer 6°F, by the checker's count of NOAA records [M11].

### 5. Bills split into a part that can be filed and a part that cannot

**Filing-grade.** The rate arithmetic reproduces Pepco's filed distribution bills to the cent for Schedule R and one demand class [Q10]. Class targets, proof of revenue and the usage ladder need no building model [M10].

**Illustrative.** Who pays more or less. Even with filed customers and block totals matched exactly, the share of homes paying more can lie anywhere from 35% to 90% under plausible usage limits (checker's test) [M10]. Pepco's bill-frequency table is the only request found that would narrow this. Without it we can claim bills at stated usage levels, class revenue and break-even usage, but no winners and losers.

## What the model supports, by use and scale

| Use | Scale | Supports | Confidence | What would raise it |
|---|---|---|---|---|
| **Planning** | City | Annual and monthly energy and emissions change, by sector | Medium; level is fitted | Settled unit count; gas fit; held-back year |
| | Neighborhood | Annual change per home and in total. **No kW** until matching passes | Low | Local load data; more matched samples |
| **Grid** | City | Hourly change on Pepco's class curve, by season and cold-weather case | Medium-low | Pepco's answers on classes; colder-year load |
| | Substation, feeder | Nothing yet | None | Pepco's hourly load, ratings and link tables |
| **VPP** | City | One-hour home shed; low, middle and high enrollment | Low; borrowed rates | DC program results; device tests |
| | Neighborhood | Share of eligible homes only | Low | Feeder peak hours |
| **Microgrid** | City | A list of sites worth a look | Low | Owner contact; metered data |
| | One metered site | Early feasibility: size, cost, survival odds | Medium-low | Interval data; interconnection answer |
| **Bills** | Class | Distribution bill at any usage; class revenue | High for tested schedules | Supply, rider and gas tests |
| | Neighborhood, distributions | Illustrative only | Low | Bill-frequency table |

**Coverage, stated plainly**

- Homes are about 24% of DC's electricity (calculated from 2023 sales [Q5]). A homes-only case is not city planning, so version 1 must include commercial buildings.
- The published home heat pump fits 63% of DC's sample homes, and 49% of those in buildings of five or more units [Q13]. The rest need a calculated heat pump load, labelled as such.
- **Apartments are the weakest sector.** They are 54% of modelled homes [Q3]. Common-area load is in neither library [Q4], and central systems fall outside OCHRE, the home-device simulator, which is not ready for DC homes [Q2].
- ComStock covers about 63% of commercial floor area nationally. Universities, laboratories and worship are missing [Q3, Q4]. We model them from their own benchmarking, or leave them visible in the residual.
- ResStock 2025 has no air-source heat pump plus envelope package, and no flexible load for newly electrified homes [Q6].

**VPP.** Enrollment moves kW more than any device assumption, and moves dollars about as much as the capacity price [M8]. DC's primary cost test is societal; total resource cost is secondary [Q11]. PJM's minimum is 100 kW, with its new aggregation route opening in February 2028 [Q7].

**Microgrid.** Screen law and interconnection before sizing. In DC a microgrid serving several customers is a public utility and needs a certificate. The campus class means one customer behind one meter [Q8]. There is no accepted dollar value for resilience, so report hours survived and a break-even value [M9].

**Neighborhood warning, to print on every result:** *Do not use this to decide whether your street's equipment is adequate.*

**Other cities.** The method transfers; DC's data does not. DC reports to EIA as a state, so its city sales are free. Elsewhere the utility must supply city totals. Monthly building data and hourly class curves are also rare. ComStock 2025 releases overstate weights in 27 states, though not in DC [M4].

**Who can defend it.** The principal can present it as screening. A contested filing also needs a rates expert, and network claims need a power engineer (judgment).

## Decisions for the principal

All defaults are judgment.

| # | Decision | Recommended default | Depends on |
|---|---|---|---|
| 1 | One model, or a shared library with separate tools? | **Shared library, separate tools** | Whether you need more than one use |
| 2 | Which year and which totals? | **Today's buildings (2025) under the library's 2018 weather**, fitted to EIA electricity and gas sales, weather-adjusted from 2022–2025. Pepco's filing as a sensitivity | Unit-count result; Pepco's explanation |
| 3 | Which use first? | **Filed-bill tool, then city planning** | Any live proceeding or client need |
| 4 | Does version 1 electrify commercial buildings? | **Yes**, with coverage printed | How many DC models each ComStock package covers |
| 5 | What may a neighborhood report show? | **Annual change only, no kW**, until matching passes | Your tolerance for being misread |
| 6 | May we use and publish results from Pepco's hourly page? | **Use for internal testing; publish no figures** until terms are read | Exelon's terms or Pepco's consent. The public Q5a finding already holds derived figures, so decide this soon |
| 7 | Which test places? | **Two:** a neighborhood on radial feeders, and a one-customer, one-meter microgrid site | An owner who will share meter data |
| 8 | How much effort, and which outside reviewers? | **Stop and review after 15 working days**; hire a rates expert, a power engineer and DC counsel as each use nears a client | Budget. All day counts are asserted, not evidenced [Q13] |

## Data requests only the principal can make

| Rank | Ask | Unlocks |
|---|---|---|
| 1 | **Pepco:** bill-frequency table (bills by kWh band and season; by kW and load factor) | Any claim about who pays more [M10] |
| 2 | **Pepco:** 2024 hourly load by feeder and substation, earlier years if held, ratings, transfers, customers by class, feeder-to-substation and building-to-feeder tables, permission to publish | Everything below city level. Only 2024 is documented to exist [M6] |
| 3 | **Pepco:** class and profile definitions on the supplier page, reuse terms, treatment of master-metered apartments, why its filing is below EIA | Unit count; public use of the hourly check [Q5a] |
| 4 | **DOEE and Architecture 2030:** the Zero Cities DC building file, the Roadmap's building types and maps, the Clean Energy DC workbook, audit records | A second stock count; equipment evidence [M3a, Q12] |
| 5 | **A site owner:** meter data, critical services, one-line diagram | The first microgrid study [Q8] |
| 6 | **PSC staff:** the CO2 error noted below; pilot status | Safe benefit-cost work [Q11] |

If Pepco says no, city planning, class bills, a metered-site microgrid and a rough VPP screen still stand. Feeder results and bill distributions do not.

## Risks and open questions

- **Matching fails.** The specification sets a fail condition and a fallback.
- **The heating-fuel mix is wrong.** Low gas with high winter electricity would point there. Every heat pump result depends on it.
- **Brattle's numbers get over-used.** Its "52%" growth does not fit its own 2.3% a year; use 3,040–3,210 MW as the 2040 range [M11]. Its 2024 peak is about 15% above the page's city peak, and losses explain under half of that [Q5a].
- **Rates change.** The Court of Appeals vacated the rate order; current rates are provisional [Q10].
- **AI-written code looks right and is not.** Tests compare with outside figures the agents cannot edit.
- **Open:** the unit count; commercial heat pump coverage in DC; common-area load; DC's replacement rate; the final microgrid rule; whether ResStock 2026, now arriving without documentation [Q2], should replace 2025.

## What changed since the first draft, and why

| First draft | Now | Why |
|---|---|---|
| One adjusted load feeds every use | Shared library; four separable tools | Uses already needed different bases [RT1] |
| "City totals with confidence" | "Fitted, not confirmed" | The test was circular [RT1] |
| No local hourly check | City check exists | Pepco's hourly page [Q5a] |
| Library may use too much power | Library may count too many homes | M7 Check |
| Benchmarking checks intensity | Benchmarking sets the level | Better evidence than library level [M5] |
| Homes-only heat pumps | Commercial and calculated states added | Homes are about 24% of load |
| Bill distributions as an output | Illustrative until Pepco's table arrives | M10 Check |
| 2018 buildings | 2025 buildings, 2018 weather | Clients ask about today |

## Appendix: side matters and exclusions

- **PSC benefit-cost workbook (draft 20250218.03).** Its priced CO2 rates for 2025–2029 are wrong, understating avoided CO2 value by 41–68% in those years and about 34% over 2026–2035. The pasting cause is an inference; whether the PSC knows is not established [Q11-workbook-verification]. Do not use it in a filing without raising this.
- **Excluded:** M3b (Zero Cities webinar), status unchecked. All other findings passed with corrections.
- **Not relied on:** 829 MW as a DC home peak [M7]; the VPP study's 500-home example [M8]; the Roadmap's 3,650 MW [M2]; Oak View as a mixed-use precedent [Q2].

The build is in `synthesis/model-specification.md`.

## Response to the first challenge

"Spec" is the specification; "Rec" is this file.

| # | Response | Where addressed |
|---|---|---|
| 1 | Accepted. The claim is withdrawn; held-back data and hourly shape are the tests. Full independence is **not closable** with public data, since both sources rest on Pepco's records | Rec 2–3; Spec 6 |
| 2 | Accepted | Rec, Coverage; Spec 5.7, 9 |
| 3 | Accepted, and overtaken: Pepco's page is better than the E-12 charts | Rec 2; Spec 5.2, 6 |
| 4 | Accepted. **Not closable** without Pepco's table | Rec 5; Spec 7.4 |
| 5 | Accepted. Both are weighed; the design is reframed around them | Rec 1 |
| 6 | Accepted | Rec, Other cities; Spec 3.3 |
| 7 | Accepted. Effort remains asserted | Decisions 2, 3, 8 |
| 8 | Accepted. EIA gas series added with tests. The 0.71 and 0.35 ratios stay unchecked | Spec 5.5, 6 |
| 9 | Accepted, by a different route: fit today's stock directly, so no 2018-to-today step is needed | Spec 5.1, 5.5 |
| 10 | Accepted. Hourly rule, geography and uses set | Spec 5.6 |
| 11 | Accepted. Bands, limits, solver and pass rules given; all are judgment | Spec 5.3–5.5 |
| 12 | Accepted. A carry-over rule is set and run both ways | Spec 5.7 |
| 13 | Accepted | Spec 5.4 |
| 14 | Partly. Filed kWh, customers and blocks are constraints; billed kW is a test only, because the demand spread cannot be fitted. Filed totals are a forecast | Spec 5.8, 7.4 |
| 15 | Accepted | Spec 7.4 |
| 16 | Accepted. The method is judgment and gives illustrative results only | Spec 5.8 |
| 17 | Accepted. Campuses come from benchmarking in version 1; custom models come later | Spec 5.6, 9 |
| 18 | Accepted. The rule is dropped; each tool names its base | Spec 2 |
| 19 | Accepted. Tests are tied to a release; 2025.3 is the DC default | Spec 3.1, 5.3 |
| 20 | Accepted | Spec 7.3 |
| 21 | Accepted, except workplace and fleet charging, left out | Spec 5.7, 11 |
| 22 | Accepted. Effective sample size and a borrowed-share limit | Spec 5.4, 8 |
| 23 | Accepted. All rows restored | Spec 8 |
| 24 | Accepted. Listed as a required input | Spec 3.2, 7.4 |
| 25 | Accepted. A targeting table is added | Spec 7.5 |
| 26 | Accepted | Rec, Risks; Spec 12 |
| 27 | Accepted. Exception: a metered site with the owner's consent | Spec 1, 7.3 |
| 28 | Accepted. Each test is labelled E (evidence) or J (judgment) and has a number or a defined output | Spec 5–7 |
| 29 | Accepted. Like-for-like years used; the gap is mostly dwelling count | Rec 3 |
| 30 | Accepted | Appendix |
