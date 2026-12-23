**Verdict: not ready.** The design choice stands (shared library, separate tools, measured load first). The specification's gates do not: several pass whatever the model does, at least one looks set to fail a correct model, and the gate on neighborhood kW never tests neighborhood kW. The filed-bill tool in version 0 can start now.

# Red team 2: recommendation and specification

**Date:** 2026-12-23 · **Reviewer role:** skeptical senior partner, independent
**Reviewed:** `synthesis/recommendation.md` ("Rec"), `synthesis/model-specification.md` ("Spec"), against the findings and methods, their Checks, and `synthesis/red-team-1.md` ("RT1").
**‡ = my own unchecked calculation.** Sources and method are at the end. Treat each as a lead until someone reruns it.

## The objections that matter most

### 1. Neighborhood kW is released by tests that never look at a neighborhood

Rec says kW is withheld "until matching passes" (use table; Decision 5). Spec 8 then allows it from 100 effective samples. "Passes" means none of F1–F5 fires (Spec 5.4). Those test the unit count, annual energy of apartment buildings, the *city* home peak, the *city* energy total, and the monthly factors. None tests a neighborhood's hours. Spec 5.4 says so itself: "passing does not validate one". Rec's opening says no neighborhood hourly result can be validated with public data.

So the gate opens on evidence unrelated to what it releases, at a sample size where sampling error alone is ±28% [Q4]. Q1's Check bars "any stated neighborhood peak accuracy".

**Fix:** neighborhood kW stays closed until local measured load arrives. Matching tests should unlock annual results only.

### 2. The main acceptance tests cannot tell a good model from a bad one

| Test | Pass mark | What happens ‡ |
|---|---|---|
| Held-out 2025 sales (Spec 5.5) | Annual ≤ 5%, monthly ≤ 15% | **"Same as 2024" passes.** Homes: 1.8% annual, 7.8% monthly. Non-residential: 0.6%, 4.3%. No building model is needed |
| 2018 back-cast (Spec 5.5) | Annual ≤ 7% | **A correct model probably fails.** Today's non-residential use at 2018 weather is 10.4% below actual 2018 sales, before removing buildings built since. Today's use per home × 2018 customers is 11.4% below. Use per building changed; the back-cast assumes it did not. No consequence of failure is stated |
| Next-year monthly error, median building (5.6) | ≤ 12% electricity, ≤ 24% gas | Reusing last year's bills already gives 11.6% for electricity. The study's own gas result, 24.3%, fails [M5, 2023→2024] |
| Electric-heat share (5.5) | Sources within 5 points | Brattle's 41% and ResStock's 44% already agree, but Brattle drew its baseline shares from ResStock, among others [Q1, Q2 Checks]. That is not two sources |
| Calculated heat pump against published (5.7) | Peak within 15% | The step tells the builder to cut COP by 17–30%. That alone raises compressor kWh by 20–43%. If the published runs carry no such cut, **the test fails because the instruction was followed** |

**Fix:** require each model test to beat "same as last year". Drop the back-cast as a gate, or model the change in use per building since 2018. Compare heat pump methods with the COP penalty off.

### 3. The first build step rests on a reading that one look at the metadata unsettles

Rec 3 says the residential gap is "mostly a count of homes", because use per home nearly agrees (9,205 against 9,426 kWh). It also says to settle the count first. Neither file notes that the library's 319,665 dwellings include **31,738 vacant ones** ‡.

- Vacancy alone covers about 70% of the "extra" 45,000 dwellings ‡.
- Per *occupied* home the library uses 9,912 kWh, 5% **above** EIA's figure per customer. The near-match comes partly from averaging in empty homes at 2,800 kWh ‡.
- Spec's own lead then breaks the identity. Library occupied homes (287,927) minus Pepco's roughly 51,000 master-metered units leaves 236,500. EIA had 274,613 customers. **That is 14% short, against a 3% pass mark** ‡. The lead uses a 2026 forecast for 2018. Spec names no source for master-metered units in 2018, so the 2018 half cannot be completed.
- Rec omits that the library is **about 20% above 2025 use per customer** [Q5a, with its Check's caution on unlike units]. The model fits *today's* homes, so the agreement in 2018 is the wrong comfort.

**Fix:** restate the gap as vacancy + metering + use per home. Print the 2025 per-home gap. Do the vacancy sum before approval; it takes minutes.

### 4. The winter check extrapolates, although a public 2018 chart exists

The model runs on 2018 weather, which reached 8°F. The class curve is fitted on 2023 and 2025, whose coldest days were 16°F and 15°F ‡. So the winter "weather-aligned" peak behind fail condition F3 is an extrapolation of about 7°F. Spec's open question 6 raises this only for 6°F.

RT1 pointed to Pepco Exhibit E-12, which charts hourly class load **for 2018** and names the rate schedules. Rec dismisses it: "Pepco's page is better". For a model run on 2018 weather, it is not. The page starts in 2020 and its small and large classes are undefined.

Three further mismatches in the same comparison are not handled:
- The page is **net of customer solar** [Q5a Check]. Spec never adds solar back, so summer comparisons and the residual are biased, and existing solar could be counted twice.
- The page is in local clock time; the data model is in standard time. No conversion step is written.
- The page probably excludes **losses** (inference) [Q5a Check]. No loss step exists, yet Spec compares MW with Brattle's system peak.

### 5. Version 1's costly machinery buys little that a spreadsheet would not

Version 1 (20–35 days) may claim city planning and *annual* neighborhood change, with no kW. Raking, donors from other states and 50 bootstraps are there to get peaks right. Annual change needs only floor area × intensity, fuel shares, and a heat pump calculation. DC has done city planning that way: Clean Energy DC was an Excel model [Q12]. Spec itself says simulated change is not shown to be better than calculation [M2]. The cheaper option is never put to the principal.

**Fix:** offer a "version 1-lite": benchmarking and assessor intensities, Brattle's published equipment shares, a calculated heat pump, and the class curve. Build matching only when a use needs customer-level hours.

## All problems

Severity: **R** = changes the recommendation; **S** = changes a claim or a specification step; **m** = minor.

| # | Sev. | Location | What is wrong | Evidence | Fix |
|---|---|---|---|---|---|
| 1 | R | Rec use table, Decision 5; Spec 5.4, 8 | Neighborhood kW unlocked by city-level tests | Objection 1; Q1, Q5 Checks | Unlock only on local measured load |
| 2 | R | Rec 3; Spec 5.1 | Gap called "mostly a count of homes"; vacancy ignored; 2025 per-home gap omitted | Objection 3; Q5a | Restate; do the vacancy sum now |
| 3 | R | Rec 1, Decisions; Spec 9 | No cheaper route to city planning weighed or offered | Objection 5; Q12 row 2; M2 Check | Add as an option in Decision 1 or 3 |
| 4 | R | Rec use table; Spec 9 | **Program targeting**, a named purpose, is missing from Rec's use table, the coverage table and every build version. It exists only as one sentence in Spec 7.5 | Agenda, Purpose | Add a row, a version and a test |
| 5 | R | Both files | **Resilience**, listed separately from microgrid in the agenda, is reduced to microgrid survival hours. Nothing on homes in a heat or cold outage, resilience hubs, or neighborhood need. No statement that it was narrowed | Agenda, Purpose; Q8 names a DC resilience hub | Serve it, or ask the principal to agree the narrowing |
| 6 | S | Spec 5.5 | Held-out 2025 test is passed by "same as last year" | Objection 2 ‡ | Require improvement over that baseline |
| 7 | S | Spec 5.5 | 2018 back-cast likely unmeetable; no consequence stated | Objection 2 ‡ | Drop as a gate or model the change in use |
| 8 | S | Spec 5.6 | Building test sits at the no-model result (electricity) and below the study's own result (gas) | M5, change-point table and Check | Set against last year's bills |
| 9 | S | Spec 5.7 | COP penalty makes the heat pump test fail. If published runs carry no penalty, one city total also mixes homes with and without it | Objection 2 ‡; M11 Check, problem 2 | Penalty off for the test; one rule for both kinds |
| 10 | S | Spec 5.4 F2 against 5.6 step 8 | **Circular.** The gap between an apartment meter and matched dwellings counts as *matching error* in F2 and as *common-area load* in 5.6. It cannot be both. Matched dwellings exclude common areas, so F2 is biased toward failure | Q4 (common areas are in neither library) | Test F2 on buildings with known common-area load, or drop it |
| 11 | S | Spec 5.2, 5.4 F3, 6 | Winter pass or fail rests on extrapolating to 8°F; E-12's 2018 charts dropped | Objection 4 ‡; Q10; RT1 | Use E-12 for 2018; make winter F3 advisory |
| 12 | S | Spec 5.2, 5.6 step 9, 7.1 | Class curve is net of solar; no add-back or matching rule | Q5a Check | Add existing solar as its own layer |
| 13 | S | Spec 7.1; test case 4 | No losses anywhere, yet city MW is compared with Brattle's system peak. Losses explain under half of the known 15% gap | Q5a Check | Add a loss factor; compare growth, not level |
| 14 | S | Spec 5.4 diagnostics | "Pass" is out of reach for most of DC. DC has 307 attached homes in the library. At 25% borrowed weight the best possible effective sample is about 546, against 1,000 required ‡. Pre-1950 rowhouses: about 373 ‡. Spec says only that "some neighborhoods" fall short | Q2, Q13 Checks | Say plainly that rowhouse areas cannot pass |
| 15 | S | Spec 5.6 step 6 | Seven models per cell *on Washington weather*: only **8 of 93** cells qualify ‡. They hold 77% of floor area because large offices and hotels dominate. Warehouse has 3 models, stand-alone retail 1, hospital 3 ‡ | M4 Check; ComStock 2025.3 metadata ‡ | Show the count; limit commercial peaks to types that qualify |
| 16 | S | Spec 5.6 step 9 | The hourly residual subtracts a model that is half on other places' weather from a Washington curve. Cold and hot days will not line up, so the "residual" will contain weather error | M4 Check | Build the residual from Washington-weather models only |
| 17 | S | Spec 5.7 | "Calculated" commercial heat pumps have no equipment method: no commercial COP source, no rule for boilers or central plants. The four equipment cases come from work on homes | M11; M2 Check (Brattle's commercial value is for water heating) | Name a source per system type |
| 18 | S | Both files | **District heating is never mentioned.** It serves about 20% of ComStock's DC floor area ‡. "Any building with a gas fit" misses those buildings. It may also explain part of the commercial gas gap | ComStock metadata ‡; M2 Check (federal heating plant) | Add as a fuel, with a rule |
| 19 | S | Spec 5.5 gas table | Shows the residential start (29% low) but **omits the commercial one: 0.35 of EIA**. Closing that needs a factor near 2.9. The limit is 2.0 | RT1 item 8; Rec response row 8 | Print it; say what happens |
| 20 | S | Rec 5; Spec 7.4 | "35% to 90%" comes from one **invented** rate change (+$6.00 customer charge). Its checker calls the figures "mathematical extremes, not likely values". Rec states it as a general finding; Spec prints it beside *every* result | M10, Part 3 and Check | Label it illustrative; recompute the bound for each rate case |
| 21 | S | Rec 3 | "Most of the gap is in load served by other suppliers" is wrong for the *residential* gap under discussion: 156 of 323 GWh, **48%** ‡. It holds only for all classes together (84% ‡) | Q5a Check table | Split the sentence |
| 22 | S | Rec 2 | "This document therefore repeats none of its load figures" is untrue. Rec prints the 1–3% match and "about 15% above the page's city peak", both derived figures | Q5a Check, "Must not" | Remove them, or change the sentence |
| 23 | S | Rec, VPP | "Enrollment moves kW more than any device assumption" is stated generally. It is one state study: New York, winter 2040 | M8 Check, problem 9 | Add the qualifier |
| 24 | S | Rec, VPP; Spec 7.2 | Only PJM's 2028 aggregation route appears. Peak shaving and PJM demand response, which Q7 ranks **first**, are missing from both rules lists | Q7, choice 8 | Add both, with metering and telemetry rules |
| 25 | S | Spec 7.2, 7.5 | "Societal test first", but no avoided-cost, program-cost or measure-cost input is listed. The PSC workbook is barred and measure costs are "unverified". The test cannot be run | Spec 3.2; Q11; M8 Check | Name inputs, or withdraw the test |
| 26 | S | Spec 7.3 | Step 5: resize "until it passes", but no survival pass mark is given. One weather year only | M9 Check | Set a target; use several years and storm conditions |
| 27 | S | Spec 7.3 test | "No battery and no solar gives zero survival" is false where a generator exists. In the California case diesel alone lasted 40 hours | M9 Check, problem 2 | Add "and no generator" |
| 28 | S | Spec 4 | Keys missing. `factor` has no **fuel**, though factors are fitted by fuel. `result` has no scenario, year or weather case. `class_curve` cannot hold actual and 2018-weather versions. `profile` keeps upgrade status, but no table holds weather, geography, equipment COP curves, device kW, avoided costs or outages | Spec 5.2, 5.5, 5.7, 7.1, 7.2 | Add them |
| 29 | S | Spec, whole | **"Neighborhood" is never defined**: tract, ward or cluster; how many; what minimum size. Matching, borrowing and reporting all depend on it | Spec 1, Terms, 5.4 | Define it; put it to the principal |
| 30 | S | Spec 5.4 step 6 | City tilt "in M7" was run once, on artificial groups with one control. It is untried with limits or several controls, which is how Spec uses it. Not disclosed | M7 Check | Say so; add a test |
| 31 | S | Spec 9 | Order does not deliver. v0 must settle the unit count from "area totals", but 5.1 needs v1's joins. v1 claims city grid (●), but vehicles and solar arrive in v2, and test case 4 compares with Brattle, which includes vehicles | Spec 5.1, 9, 10; Q6 Check | Move the steps, or cut the claims |
| 32 | S | Rec, coverage; Spec 5.6 | **Federal buildings are not named as an energy blind spot.** They do not report energy, and benchmarking must not be used for them. The same holds for buildings under 25,000 sq ft. The ward test uses only reporting buildings, so it cannot show this | Q3, M5 Checks | State the share of commercial energy with no local evidence |
| 33 | S | Rec use table | City planning rated "Medium". Its output is the *change*, which depends on gas use, fuel mix and COP. Those are unchecked, contested, and judgment | M2 Check: heat errors pass "straight into the increment" | Rate level and change separately; change is low |
| 34 | S | Rec, Decision 8 | The total effort is not given. Versions 0–2 are 55–95 days; with everything, 78–140 ‡. The client is asked about effort without seeing it | Spec 9; RT1 item 7 | Print the total in the decision |
| 35 | S | Rec, Decisions and Risks | Not put to the principal: whether this repository should stay public. It names a regulator's error before the PSC is told, criticizes Brattle, holds derived Pepco figures, and shows the data strategy toward Pepco | `CLAUDE.md` ("This repo is public"); Q11 verification; my judgment on the risk | Add a decision and a risk |
| 36 | S | Rec, Risks | Legal risk not named: client use of a page offered "for informational" purposes with unread terms, and presenting microgrid sizing without a licensed engineer | Q5a on terms; the engineering point is my judgment | Add; ask counsel |
| 37 | m | Spec 7.2, 5.8 | Labelled **E** but a checker's own calculation: the −0.94 and −0.39 kW values ("quick look") and the load-factor medians (50 customer-months each) | Q7, Q10 Checks | Label "checker's calculation" |
| 38 | m | Spec 5.2 | No conversion from clock time to standard time, against a 2-hour peak-hour test | Q5a Check | Add a step |
| 39 | m | Rec 1 | SynCity "to the city's hourly curve": the fit used only the first 1,000 hours of the year. Not a year-round result | M5a Check | Add it |
| 40 | m | Rec 4; Spec 8 | Same quantity, two figures: 100 homes is −18% to +35% (Rec) and ±28% (Spec) | M4, Q4 | Use one, or explain |
| 41 | m | Spec 3.2 | 2022–2023 supply and rider rates have no docket or link. Vehicle ownership, "usable roof" and "owner contact" have no source | Spec 5.7, 7.3 | Add sources |
| 42 | m | Spec 12, item 4; Rec, Decision 4 | An "open question" that takes minutes. ComStock 2025.3 package 2 (upgrade 55) covers 1,393 of 1,662 DC models, 78% of floor area ‡. This **supports** the recommended "Yes" | ComStock metadata ‡ | Check and close it |

**Count:** 5 R, 31 S, 6 m.

## The weakest claim for each use

| Use and opponent | Weakest claim | What they would say |
|---|---|---|
| **Bills**: utility witness | "Share paying more … 35% to 90%" | "Your bound comes from a rate change you invented and customers you simulated. What does it say about *this* filing?" The class arithmetic survives. It reproduces our own exhibit, so it adds no independent evidence |
| **Grid**: PJM or utility planner | City hourly change, compared with Brattle's 3,040–3,210 MW | "Your base has no losses, is net of solar, starts about 15% below our peak, and has never seen 8°F" |
| **Feeder results**: same | Pass within 15% on held-back months | "Months from the same year test your curve fit, not a 2040 winter." The refusal to claim anything before data arrives does survive |
| **Microgrid**: funder's engineer | "Resize until it passes" | "Passes what? One weather year, one electrical node, a tool you have not run." The legal screen and early-feasibility limit survive |
| **VPP**: regulator | "Societal test first" | "With which avoided costs? Your shed lasts one hour, on existing equipment, and your enrollment rates are Pepco's consultant's assumptions" |
| **Planning**: any reviewer | "Medium" confidence | "Your held-out test is passed by repeating last year" |
| **Targeting, resilience** | None made | "These were in your scope. Where are they?" |

## Claim trace

40 claims. **Bold** = does not hold as written.

| # | Claim | Source | Result |
|---|---|---|---|
| 1 | Brattle used 676 of 827 feeders | M6 Check | Holds |
| 2 | About 2,600 buildings with monthly electricity | Q3 Check | Holds |
| 3 | SynCity 6.4% held out; nothing hourly below city | M5a Check | Holds; winter-only fit omitted (39) |
| 4 | Pepco page within 1–3% of EIA, annual | Q5a Check | Holds. Single months run 0.75–1.13; Rec does not say so |
| 5 | **Repeats none of the page's figures** | Q5a Check | Untrue (22) |
| 6 | Library 2.94, EIA 2.59 TWh; 9,205 and 9,426 kWh | M7 Check | Holds arithmetically |
| 7 | **Gap is mostly a count of homes** | M7 Check; ‡ | Follows M7's Check, which did not separate vacant homes. Overstated (2) |
| 8 | Pepco filing 10–14% below EIA | Q5a Check | Holds, for homes |
| 9 | **Most of that gap is with other suppliers** | Q5a Check | Wrong for homes (21) |
| 10 | Monthly fit ±3% | M7 Check | Holds; labelled |
| 11 | −16% to +43% are extremes | M7 Check | Holds; labelled |
| 12 | 100 homes, −18% to +35% | M4 | Holds; clashes with Spec (40) |
| 13 | Baltimore +10% and +22% | Q1 Check | Holds; labelled |
| 14 | Commercial shape 5% to 56% | Q5 Check | Holds; labelled |
| 15 | Half of floor area on Washington weather | M4 Check | Holds. I get 49.7% ‡ |
| 16 | 22 of 31 years colder than 2024; 1-in-10 near 6°F | M11 Check | Holds. I get 22 and 6.3°F ‡ |
| 17 | Schedule R and one demand class to the cent | Q10 Check | Holds, distribution only |
| 18 | **35% to 90% under plausible limits** | M10 Check | Illustrative figure as finding (20) |
| 19 | Homes about 24% of electricity | Q5 Check | Holds |
| 20 | Heat pump fits 63% and 49% | Q13 Check | Holds |
| 21 | Apartments 54% of modelled homes | Q3 Check | Holds, for five or more units |
| 22 | ComStock covers 63%; missing types | Q3, Q4 Checks | Holds |
| 23 | No air-source heat pump plus envelope package | Q6 Check | Holds |
| 24 | **Enrollment moves kW more than any device assumption** | M8 Check | One study; overstated (23) |
| 25 | Societal test primary, total resource secondary | Q11, M8 Checks | Holds |
| 26 | **PJM route opens February 2028** | Q7 | True, but routes open now are left out (24) |
| 27 | Campus class means one customer, one meter | Q8 Check | Holds |
| 28 | 2025 releases overstate 27 states, not DC | M4 Check | Holds |
| 29 | Brattle 52% against 2.3%; 3,040–3,210 MW | M11 Check | Holds |
| 30 | CO2 value understated 41–68%, and 34% | Q11 verification | Holds |
| 31 | 51,000 master-metered units | Q10 | Arithmetic holds; it is a 2026 forecast, and fails Spec's own identity for 2018 (2) |
| 32 | 811 pre-1950 rowhouses | Q13 Check | Holds |
| 33 | Weights miss worst month by 8.8–9.5% | M7 Check | Holds. Omits that a billing-lag assumption cut it to 5.1% |
| 34 | Type average misses wards by 8% and 17% | M5 Check | Holds, for reported floor area only |
| 35 | **≤ 12% and ≤ 24% (E)** | M5 | Gas mark is tighter than the source's 24.3% (8) |
| 36 | **−0.94 and −0.39 kW (E)** | Q7 Check | Checker's quick look, averaged over all days, not event days (37) |
| 37 | Seven ComStock models per cell (E) | M7 | NREL's weighting rule. Not evidence for peaks; Spec 8 admits it |
| 38 | Home sampling ±28, ±21, ±9% | Q4 and Check | Holds; caveat present |
| 39 | Commercial error table, 12 types | Q5 and Check | All 12 rows match. The table leaves out peak *size* errors, such as hospital −47/−45% |
| 40 | $135,290,025; $152,002,093; $24.64 → $32.16; $11,606.59 | M10, Q10 | All match |

I found no withdrawn claim reused outright. OCHRE, the 829 MW peak, the PSC workbook and the 500-home example are properly kept out.

## Did the response to RT1 deal with each problem?

**Dealt with:** 2, 3 (as a correction of fact), 5, 6, 9, 12, 14, 16, 17, 18, 19, 20 (as a method), 21 (partly, and says so), 23, 26, 27, 30.

**Not, or only in part:**

| RT1 # | Response | What is still wrong |
|---|---|---|
| 1 | "Held-back data … are the tests" | The held-back test is passed by repeating last year (6) |
| 4 | "Accepted" | Relabelled illustrative, but an invented bound is now printed beside every result (20) |
| 7 | "Accepted" | Total days still not shown in the decision (34) |
| 8 | "Tests added" | Commercial ratio of 0.35 left out of the Spec table, where it breaks the factor limit (19) |
| 10 | "Hourly rule set" | The rule ignores solar and half the commercial weather (12, 16) |
| 11 | "Accepted" | Homes are now codable. "Neighborhood" is undefined and the city tilt is untried (29, 30) |
| 13 | "Accepted" | Fail conditions exist, but F2 is circular, F3 extrapolates in winter, and none tests what they release (1, 10, 11) |
| 15 | "Accepted" | Named, not specified. Utility allowances have no source; the Bill Alignment Test has no marginal-cost input |
| 22 | "Accepted" | Formula added; the pass mark is out of reach for rowhouse areas (14) |
| 24 | "Listed as a required input" | Listed with no docket or link (41) |
| 25 | "A targeting table is added" | **Declared only.** One sentence; in no version, no coverage row, no test, not in Rec (4) |
| 28 | "Each test … has a number or a defined output" | Not so. Microgrid "passes" has no number, and some E labels are checker's calculations (26, 37) |
| 29 | "The gap is mostly dwelling count" | Vacancy not separated; 2025 per-home gap omitted (2) |

RT1's suggestion to use E-12 for **2018** was also set aside for a reason that does not apply to a 2018-weather model (11).

## What should not change

- Four separable tools, each naming its own base load.
- Filed bills first, tested to the cent, and "distribution charge change" as the title until supply and riders pass.
- Refusing feeder results without Pepco's data.
- Metadata filtering of upgrades, unique-sample counting, and vintage in matching.
- Reference values the coding agents cannot edit.
- The microgrid legal screen before sizing.

## What I did not check

- **Bodies of findings and methods** were searched, not read end to end. All Check sections were read.
- **Original sources** were not reopened, except the three below. Pepco's page, Exhibits E-11 and E-12, and Exelon's terms were not opened.
- **Gas ratios** (0.71, 0.35) were not rerun and stay unchecked.
- **Not run:** any tool, the matching algorithm, or the fail conditions. That a correct model would fail the back-cast is a projection from sales data, not a model run.
- **Published heat pump runs:** I assumed they carry no field COP penalty and did not confirm it.
- **Line-by-line figures** in Spec 3.2 (layer numbers, file names) and the software versions.
- **M3b** is unchecked in the programme, and I did not assess it.

### My calculations (‡), for a second reviewer

Accessed 2026-12-23. Scripts are in temporary storage, `/tmp/claude-0/s/105343616819/scratchpad/red-team-2/`, and must be copied to `analysis/` to be kept.

| Item | Source | Method and limits |
|---|---|---|
| Held-out baseline; back-cast | [EIA-861M](https://www.eia.gov/electricity/data/eia861m/xls/sales_revenue.xlsx), DC, 2018–2025 | 2024 used as the forecast for 2025. Back-cast: monthly sales on days, heating and cooling degree days, fitted 2022–2025 with a half-month lag, evaluated at 2018 weather. Commercial plus industrial. For homes, the *total* lands within 1.8% of 2018; the 11.4% miss appears once 2018 customers are used |
| Coldest days | [NOAA USW00013743](https://noaa-ghcn-pds.s3.amazonaws.com/csv.gz/by_station/USW00013743.csv.gz) | Daily minimums: 8.2°F (2018), 16.2°F (2023), 15.3°F (2025) |
| Vacancy and use per home | ResStock 2025.1, DC baseline metadata, `in.vacancy_status` | Weighted. Assumes vacant homes are not EIA customers; some will be |
| Commercial cells, weather, district heat, packages | ComStock 2025.3, DC county metadata, upgrades 0 and 55 | Unique models by type × fuel × size, using Spec's size bands. Weather from `in.as_simulated_weather_file_2018` |
| Best possible effective sample | Q2 and Q13 counts | `n ÷ 0.75²`, assuming equal weights and unlimited borrowed homes. Generous to the model |
| Supplier share of the gap | Q5a Check table | 156 ÷ 323 GWh for homes; 810 ÷ 970 for all classes |
