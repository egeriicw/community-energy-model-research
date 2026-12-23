**Verdict: ready with named corrections.** The recommendation stands: shared library, separate tools, filed bills first, then the lighter version 1A. All five scripts reproduce. The specification is not yet safe to build from: four faults would put wrong numbers into version 1A. The 24 corrections below are a closed list and need no new research. **Version 0 can start now. Version 1A should wait for corrections 1–12.**

# Red team 3: recommendation and specification, third draft

**Date:** 2026-12-23 · **Reviewer role:** skeptical senior partner, independent
**Reviewed:** `synthesis/recommendation.md` ("Rec") and `synthesis/model-specification.md` ("Spec"), against the findings and methods, their Checks, and the two earlier challenges.
**‡ = my own unchecked calculation.** Scripts are in `analysis/red-team-3/`. I counted 2025 benchmarking records but did not look at their energy values, so the locked set is still locked.

## The objections that matter most

### 1. The hourly city result in version 1A has no valid weather year

Spec 7.1 requires one weather year for base and change. The library exists for 2018 weather. The base is Pepco's 2025 curve. Moving that curve to 2018 weather is what gate G5 tests, and the draft's own trial fails it for non-residential load in 2025 and for homes in summer. If G5 fails, Spec says to "use observed years as they are". That leaves a 2025 base and a 2018 change, which 7.1 forbids. No route is given to move the change to 2025 weather.

Two related faults:
- **The trial model is not the specified model.** `s5_curve_peak.py` fits one daily peak from daily temperatures. Spec 5.2 step 5 specifies an hour-by-hour model that nobody has run.
- **Every equal-energy trial result is too low** ‡: −7.7%, −5.4% and −3.2% for homes; −10.1%, −9.0% and −4.9% for the rest. A fitted average misses extremes. For grid work that is the unsafe direction, and the draft does not say so.

### 2. "No commercial boiler-replacement source was found" is wrong; it is in the library already being used

ComStock's own list names upgrade 55 "LED Lighting + Variable Speed HP RTU **or HP Boilers**" and upgrade 15 "**HP Boiler, Electric Backup**". Upgrade 15 covers 403 DC models and 32% of floor area ‡. Its paired runs imply an annual COP of about 2.5, taking boilers as 80% efficient ‡. The draft instead assumes 2.0 to 3.0, and lists the missing source as a leading risk.

The other half matters as much. Upgrade 55 **includes LED lighting**. Lighting energy falls about 34–38% in its gas-heated DC models ‡. The draft calls it a "heat pump package". Used that way, it hides part of the added electric load behind a lighting saving.

### 3. Version 1A can count apartments twice

Benchmarked apartment buildings used about 1,310 GWh in 2024 ‡, equal to more than half of the city's residential sales (2,446 GWh). Spec 2.3 prevents double counting by deleting a building's synthetic record. In 1A, homes are "unweighted library shapes" with no building records, so there is nothing to delete. The rule for splitting an apartment meter between billing classes, "by filed shares", names shares that no source supplies.

The stated test cannot catch this. The residual fills any gap between the parts and the control total, so the city total never moves, whatever is double counted.

### 4. The size regression looks unsafe in the smallest buildings, and G2 hides it

G2 trains on 50,000+ sq ft and scores 10,000–50,000 as one sum. The draft reports −6% and passes it. Split at 25,000 sq ft ‡:

| 2024, trained on 50,000+ sq ft | 25,000–50,000 (713 buildings) | 10,000–25,000 (91 buildings) |
|---|---|---|
| Size regression | −3% | **−35% to −37%** |
| Type average | +20% | −11% |
| Raw library | +15% | −11% |

The smallest band is 10% of the energy scored, so the miss disappears. The result repeats in 2022 (−29%) and 2023 (−37%). Trained on 25,000+ sq ft, the regression is still 13–15% low there, and the simpler methods are closer. The 91 are mostly fire stations, libraries and gyms, so this is a warning, not a verdict. But G2 unlocks "use on small buildings", and Spec 2.2 carries the regression down to 10,000 sq ft and below.

### 5. Three gates decide nothing

- **Targeting** cannot fail. A list built from a deliberately crude model (one citywide average) holds 44% of next year's excess energy in 100 buildings. The largest 100 buildings hold 19% ‡. High users stay high.
- **G4** lets matched homes pass by beating a 14% error, although the regression already in use misses by 8.8%. A pass could replace a better method with a worse one.
- **G6** asks for a winter error of about 8%, measured on a curve whose own weather fit is off by 8%. It runs on 2025, a year used for calibration.

## Closed list of corrections

Apply as written. "Spec 5.2(5)" means section 5.2, step 5.

| # | Where | Replace or add |
|---|---|---|
| 1 | Spec 7.1(3), add at the end | "**If G5 has not passed for a class, keep the observed 2025 curve as the base and move the *change* to 2025 weather.** For each library type, average useful heat by hour of day and by 5°F band of the day's mean temperature, using the 2018 runs. Read the 2025 value from that table for each 2025 hour. Never add a 2018-weather change to a 2025 base." |
| 2 | Spec 5.2(5), replace | "Fit two daily models per class, as in `s5_curve_peak.py`: daily peak and daily energy, on heating and cooling degrees, the previous day's temperature, weekend and season, per customer. Shape hours from the average profile of the same day type and temperature band. An hour-by-hour model may replace this only after it passes G5. The lag is of *temperature*, never of load." Spec 5.2(6), add: "Classes that have not passed G5 are labelled 'trial only', and the 5.4(8) residual is not computed for them." |
| 3 | Spec 6, G5, trial column, add | "Every equal-energy trial peak was too low (−3% to −10%). Print this bias beside every city peak. On cold days left out of the fit, homes ranged from −19% to +15%." Pass mark, replace "within 10% (J)" with "within 10%, and not more than 5% low (J)" |
| 4 | Spec 5.6, "Commercial equipment", replace | "Rooftop units: heating COP by temperature from paired ComStock baseline and upgrade-55 runs, using the *heating* end use only. Boilers: the same from upgrade 15, 'HP Boiler, Electric Backup' (403 DC models; annual COP about 2.5, reviewer's unchecked figure). District plants: borrow the boiler curve, flagged 'borrowed'; run 2.0 and 3.0 as the range." |
| 5 | Spec 5.6, state table, "Published (1B)", commercial cell, add | "Upgrade 55 also replaces lighting with LEDs. Take its heating, cooling and fan end uses only; keep baseline lighting. Report the lighting saving as a separate measure." |
| 6 | Rec, Risks, first bullet, last sentence; Rec, response 2, row 17 | Risks: "Commercial boiler replacement rests on simulated runs (ComStock upgrade 15), not field data; district plants have no source." Row 17: "Accepted. Boilers have a published source; district plants only an assumption" |
| 7 | Spec 2.3, replace the apartment bullet | "**Apartments.** Compute homes in two groups. (a) Benchmarked apartment buildings: measured energy, whole building. (b) All other dwellings: assessor dwellings minus dwellings in (a), times use per dwelling. Until Pepco gives a class split, reconcile homes and non-residential as **one sum**; report sectors by building use, not billing class." |
| 8 | Spec 2.3, "Test (J)", replace | "**Tests.** (1) No building ID or tax lot appears in both the measured and synthetic layers. (2) Every benchmarking record is joined to an assessor record or listed by hand; unjoined records hold under 2% of benchmarked kWh (J). (3) With the residual *excluded*, replacing one synthetic building changes the total by exactly the measured minus the synthetic value." Apply the same to G9, replacing "replacement test (2.3)" with "tests in 2.3" |
| 9 | Spec 2.2(3), last sentence, and 2.2(4), replace | "Between 25,000 and 50,000 sq ft use the regression. **Below 25,000 sq ft use the midpoint of the regression, type average and library, print all three as the range, and flag U.** An unchecked trial put the regression 29–37% low there when trained on 50,000+ sq ft." |
| 10 | Spec 6, G2, replace the test and unlock cells | "Score 25,000–50,000 and 10,000–25,000 sq ft **separately**, on 2025 records. Bias within 10% in each (J)." Unlocks: "Each size band on its own. Under 25,000: untried as specified; the unchecked trial failed." Rec 2, "Size bias", replace the second sentence: "A regression including size removes most of it for buildings of 25,000–50,000 sq ft; smaller ones remain unproven." |
| 11 | Spec 6, G7, add a row beneath | "**G7c Commercial heat pump.** Fit the COP curve on half of the upgrade-15 and upgrade-55 models and predict the other half, penalty off. Added heating peak within 15% (J) and closer than a constant COP of 3.0. Untried. Unlocks commercial calculated states. Fail: annual change only." Add G7c to the v1A exit |
| 12 | Spec 5.3(1), add; Rec 3, replace the sentence beginning "To match 2025 homes" | Spec: "EIA sales are net of customer solar and the library is not. Add estimated on-site solar to the control total before fitting any factor; subtract it again in results." Rec: "For 2025, raise the home count by about 18%, then cut use per home by about a quarter; the net change in the library total is about −10%. Part of that cut is rooftop solar, not library error." |
| 13 | Spec 5.1, second test, pass mark | "Within 5% of billed units, or between billed units and billed units plus 11%, the library's vacancy (J). The wider band closes once Pepco says whether vacant homes keep accounts." |
| 14 | Spec 6, G4, test cell, replace | "On 2025 records, with left-out zips: matched homes, after one common-area allowance fitted on other zips and *not below zero*, must beat **the size regression** (trial 8.8%), not only the averages." |
| 15 | Spec 6, G6, replace the test cell | "**Not a gate until the locked seasons.** Then, for the same season and weather: winter top-10-day peak within 10%, summer within 10% (J), and closer than the unweighted library. Until then report the comparison and label home hours 'trial only'." In "Withdraw matching", delete "or G6" until those seasons arrive |
| 16 | Spec 7.5, "Gate", replace | "The list from 2022–2024 must hold more of 2025's excess kWh than *each* of: the same number of buildings with the highest total use; and with the highest use per sq ft for their type. The 90% bootstrap interval excludes zero. Excess is not savings." |
| 17 | Spec 6, G1, add | "Also require a mean absolute error of 10% or less, annual (J). Electricity and gas pass or fail separately; a fuel that fails is reported for benchmarked buildings only." Spec 2.2(2), add: "Predict total intensity. Split it by month and by base, heating and cooling with the type's average shares, as trialled." Spec 2.2(6), replace "predicted" with "type-average shares of" |
| 18 | Spec 2.4, after "Already spent", add | "**One look per year.** G1–G4 and targeting use 2025 records. If a gate fails, the model may be revised, but it cannot be passed again until 2026 records are published. Set all J thresholds before opening. The random 10% of buildings is scored in G3." Delete the EIA row; no gate uses it |
| 19 | Rec 2, "Size bias", last sentence; Spec 2.2 "Expected error"; Spec 8, first row | "On zip codes left out of the fit, the ridge regression missed by 6% on average and about 15–18% in a bad case (new). The checked figures of 6–8% and 21–22% [M5] are for a type average and a tree-based model." |
| 20 | Spec 3.2, weather row, replace; Spec 7.3(4), replace "at least five weather years, including 2018 and 2022" | Row: "Daily: NOAA station USW00013743. Hourly temperature and sunlight, 2018 only: OEDI, `2025/resstock_amy2018_release_1/weather/state=DC/G1100010_2018.csv`. Other years: hourly temperature from the daily minimum and maximum, using 2018's average daily shape. **Hourly sunlight for other years has no registered source.**" 7.3(4): "2018, and at least four further years once a sunlight source is registered. Until then label 'one weather year' and do not state a pass." Rec, Microgrid paragraph: add the same limit |
| 21 | Spec 5.6, "Calculated heat pump", add | "**Inputs to register before coding:** existing gas efficiency (0.80, J); capacity and COP by temperature from [M11]; size to the 2018 design-day need. Brattle's commercial shares (26% gas, 29% resistance, 22% heat pump) leave 23% unassigned: carry it as 'other', do not spread it." |
| 22 | Spec 9, v2 row and "Drop first"; Rec, "Two ways", under the table; Rec Decision 2 | "VPP city screening uses library homes scaled to assessor counts by type and **does not need 1B**. Illustrative bill spreads **do**. Dropping 1B drops bill spreads, home hours by end use and savings by housing type." Totals: "Through v2 without 1B: 45–75 days." Spec 9, v1A, replace "neighborhood annual energy and change" with "neighborhood annual energy; neighborhood change as an untested range" |
| 23 | Rec, Decision 5, "Why"; Spec 8, "Why this neighborhood size" | "Matches the smallest scale tested, not the typical one: the zips held 34 to 266 buildings, about 110 at the middle. The two under 50 buildings missed by 15% on average." Spec table, basis cell: "for areas with 50+ such buildings; smaller areas, 15–24%" |
| 24 | Rec, Decisions 9 and 10; Rec, Microgrid; Spec 7.3(5) | Decision 9: "**Internally; publish nothing new, and take down what is already public.** Q5a prints Pepco class energy and peaks, and Spec 6 prints errors derived from them. Making the repository private does not recall copies." Decision 10, add: "Do this *before* the next push." Hub text: replace "DC hub guidance" with "national hub guidance (USDN)" |

## All problems

**R** = could put wrong numbers into version 1A or changes a recommendation. **S** = changes a claim or a step. **m** = minor.

| # | Sev. | Location | What is wrong | Evidence | Fix |
|---|---|---|---|---|---|
| 1 | R | Spec 5.2, 6 G5, 7.1 | No consistent weather year if G5 fails, as the trial suggests | Objection 1; s5 rerun | 1, 2 |
| 2 | R | Spec 5.6; Rec Risks, response 17 | Boiler source exists; upgrade 55 includes LEDs | ComStock upgrade list; r5 ‡ | 4, 5, 6 |
| 3 | R | Spec 2.3; v1A | Benchmarked apartments and library homes overlap; no working rule | Objection 3; r1 ‡ | 7 |
| 4 | R | Spec 2.2, G2; Rec 2 | Regression 29–37% low below 25,000 sq ft, hidden by the sum | r1, r2 ‡ | 9, 10 |
| 5 | S | Spec 2.3, G9 | The 0.1% test always passes; the residual absorbs error. On exact lot text, 21% of benchmarking records miss commercial assessor records; for non-apartments, 741 of 3,337 GWh ‡. The 5.1 join test does not cover them | r4 ‡; Q3 Check | 8 |
| 6 | S | Spec G4 | Rival is weaker than the method already in use; test year not stated | s4 rerun | 14 |
| 7 | S | Spec G6 | Not held out; noise as large as the pass mark; summer needs a G5 result that failed | Spec 2.4; s5 | 15 |
| 8 | S | Spec 7.5 | Targeting gate cannot fail | r1 ‡ | 16 |
| 9 | S | Spec G7, 9 | Only homes are tested, though 76% of electricity is not homes and Decision 8 puts commercial in version 1 | Spec 5.6 | 11 |
| 10 | S | Spec 5.1 | A correct stock includes vacant homes. At the library's 10% vacancy it would sit about 11% above billed units if vacant homes hold no account, and fail | Spec 5.1, own open question | 13 |
| 11 | S | Spec 5.2, G5 | Trialled model is not the specified one; "24-hour lag" could mean load, which cannot be run for 2018 | s5 code | 2 |
| 12 | S | Spec G5 | Every trial peak is low; not disclosed | s5 rerun | 3 |
| 13 | S | Spec 5.2 | Cold-day error given for the city only. Homes: +6% on average, −19% to +15% | s5 rerun | 3 |
| 14 | S | Spec 5.3; Rec 3 | Solar is added back to the curve but not to sales. The "quarter" is therefore partly solar, and follows an 18% higher count that Rec omits | Spec 5.2(3); `synthesis/check-residential-gap.md` | 12 |
| 15 | S | Rec 2; Spec 2.2, 8 | 6–8% and 21–22% are credited to the size regression. M5's Check gives them for the type average and gradient boosting | M5 Check, new evidence 2 | 19 |
| 16 | S | Spec G1 | No ceiling on error; no rule if one fuel fails. The trial split energy by type-average months, but 2.2 specifies predicted base, heating and cooling | s4 code | 17 |
| 17 | S | Spec 2.4 | No rule for what follows a failed locked test. G2, G4 and targeting do not say how the lock applies. The 10% building set and EIA row serve no gate | Spec 2.4, 6 | 18 |
| 18 | S | Spec 3.2, 7.3 | Only *daily* NOAA data is listed. Hourly temperature and sunlight are needed by 5.2, 5.6 and 7.3 | Spec 3.2, 4 | 20 |
| 19 | S | Spec 5.6 | No value or source for existing efficiency, home COP, capacity or sizing; 23% of Brattle's commercial heating is unassigned | Q6 Check; M11 | 21 |
| 20 | S | Spec 9; Rec, Two ways | "Drop first: 1B", yet 1B is called the base for VPP and bill spread. The client is not told what dropping it costs | Spec 7.2, 9 | 22 |
| 21 | S | Spec 9 | 1A "may claim" neighborhood change; Rec does not, and nothing tests it | Rec, Two ways | 22 |
| 22 | S | Rec Decision 5; Spec 8 | "Matches the scale tested" is generous. Median zip about 110 buildings; the floor is 20 | r1 ‡; M5 Check (111) | 23 |
| 23 | S | Rec Decisions 9, 10 | Derived Pepco figures are already in a public repository, and the project rule is to push each approved round. The default does not address them | Q5a, computed figures; `CLAUDE.md` | 24 |
| 24 | S | Rec Microgrid; Spec 7.3 | "DC hub guidance" is a national USDN report | Q8 Check | 24 |
| 25 | S | Spec 5.2 | Library "16% high in winter, 2% low in summer" against E-12 has no script. With filed Schedule R energy I get +12% and −5% ‡ | r3 ‡ | Relabel "not reproduced; advisory" |
| 26 | S | Spec 5.3(5) | The heating-mix test has no method, though heating mix is the leading risk | Rec Risks | Always run both mixes until a method is written |
| 27 | S | Spec G8 | One group in four of eight is two groups: too few to separate models | Spec 6 | Rotate: leave out each group in turn |
| 28 | m | Spec 6 | "Missed the median month": the figures are the median *year's* average monthly error | s2 code | Reword |
| 29 | m | Spec G3 | 9.3% and 11.6% come from different sets of buildings; no interval required; pooled gas untried | M5 body and Check | Say so; add the interval |
| 30 | m | Spec 5.7 | GT 3A: filed class average 0.62, sample median 0.72. A right model sits on the edge of failing | Q10 Check | Widen to 0.15 for GT 3A |
| 31 | m | Spec 7.2, 9 | The VPP check and the "100-model pilot" have no pass mark | – | Within 5% (J) |
| 32 | m | Spec 10, case 4 | Type average is G1's own rival, so it fails by definition. "All homes electric" fails no named gate | Spec 6 | Use a citywide average, and a named gas check |
| 33 | m | Rec 3 | Omits the Spec's −12% count for occupied homes | Spec 5.1 | Add one clause |

**Count: 4 R, 23 S, 6 m.** Rows 25–33 carry their own fix. None changes the recommendation.

## Gates, one by one

| Gate | Can a wrong model pass? | Would a right one fail? | Held out? | Data public now? | Threshold basis | Works? |
|---|---|---|---|---|---|---|
| 5.1 Joined floor area | Yes, if joins are wrong but complete | No | n/a | Yes | J | Partly |
| 5.1 Dwellings | Unlikely | **Yes**, if vacant homes hold no accounts | Yes | Yes; MMA count is a forecast | J | **No** |
| 2.3 Replacement | **Always passes** | No | n/a | Yes | J | **No** |
| G1 Place and time | Hard; but no ceiling | No. I also get a monthly pass on the trial ‡ | Yes | **Yes**: 2,539 records from 2025 have 12 positive electricity months ‡ | Rival | **Yes**, for benchmarked types |
| G2 Size | **Yes** | No | Only if run on 2025; not stated | Yes | J | **No** |
| G3 Next year | By luck; no interval | No | Yes | Yes | Rival | Mostly |
| G4 Apartments | **Yes**; weak rival | No | Year not stated | Yes | Rival | **No** |
| G5 Curve weather | Not easily | Possibly: fitted peaks run low | Yes | **No.** Winter in spring 2027, summer in autumn 2027 | J and rival | Yes, later |
| G6 City home shape | Yes | **Yes** | **No** for 2025 | Partly | J | **No** |
| G7 Heat pump | Tests simulation against simulation | Unknown | Not fitted | Yes | J and rival | Homes only |
| G8 Feeders | Yes, with two groups | Possibly | Yes | **No** | J | Not yet |
| G9 Arithmetic, bills | No, for bills | No | n/a | Yes; total bills need old rate sheets | Exact | **Yes** |
| 5.7 Billing | Possibly | GT 3A, yes | kW yes | Yes | J | Mostly |
| 7.3 Microgrid | No; a sound sanity check | No | n/a | Weather for one year only | J | Yes |
| 7.5 Targeting | **Yes** | No | Yes | Yes | Weak rival | **No** |
| 7.5 Emissions | Checks arithmetic only | No | n/a | Yes | Exact | Yes |

**Is the remaining plan real?** Yes for annual and monthly energy of benchmarked types: the 2025 set is large, unopened and usable. **Hourly results are untestable until 2027.** The class curve to February 2026 is spent. Winter 2026–27 has begun, and Q5a's download already holds 1–20 December 2026, so lock those days now. The page could also be withdrawn [Q5a]; no fallback is stated. Neighborhood hours, small buildings, federal buildings and local home energy have no test at all, and the draft says so, except for small buildings.

## The measured-data principle

- **Precedence:** clear for single buildings. One gap: homes are listed as "none measured", yet benchmarked apartments *are* measured homes. Correction 7 closes it.
- **Double counting:** not yet prevented (problems 3 and 5).
- **Size bias:** sound from 25,000 sq ft up; not below.
- **Provenance:** sound. Separate flags for annual, monthly, hourly and peak are better than most models have.
- **Enough data for both roles?** Yes. Testing on 2025 and then releasing with 2025 is a good answer to the principal's two roles.

## Does the plan survive either answer on the residential gap?

**Yes.** Version 1A takes the home count from the assessor and the energy from sales, so the city total does not depend on the answer. What moves is the per-home factor (0.90 or 0.76) and the wording. Only 1B's withdrawal rule leans on the count, through the dwelling test (correction 13). During this review the separate check appeared as `synthesis/check-residential-gap.md`. It upholds the 2018 reading and calls the 2025 sentence misleading. Correction 12 uses its wording. I did not rerun it.

## Lite or full

**Put fairly, and lite first is right.** Three qualifications:
- **Effort is honestly labelled as judgment, but 10–15 days looks light.** 1A holds nine work items, four gates and the commercial joins, which Q13's Check calls "real work". Q13 gave 15–25 days for an earlier version 1. Tell the client to expect the top of the range. No task breakdown exists.
- **What dropping 1B costs is not stated** (correction 22).
- **Buildable alone? After the corrections, yes for 1A.** Before them, a builder stops at: hourly weather, heat pump inputs, the apartment split, the base-weather rule and the heating-mix test. How tracts are merged into neighborhoods also has no rule; merge the smallest area with the neighbor sharing the longest border until it qualifies.

## Hostile-expert test

| Use, opponent | Weakest claim | Their line |
|---|---|---|
| **Bills**, rate case witness | Illustrative "share paying more" | "You bound it with rules you chose. Where is one real customer?" Filed arithmetic survives; it only repeats Pepco's exhibit |
| **Grid**, PJM or utility planner | City hourly change | "Your fitted peak is low in every trial, and your base and your change are from different weather years" |
| **Microgrid**, funder's engineer | "95% of starts over five weather years" | "You have sunlight data for one year. Show me the other four" |
| **VPP**, regulator | kW range | "No cost test, one-hour events, and enrollment assumed by the utility's consultant." The draft concedes all three |
| **Targeting**, city program manager | Ranked list by excess use | "You found high users. My staff can sort a spreadsheet. Which ones can *save*?" |
| **Planning**, any reviewer | Commercial electrification | "Your heat pump case also changes the light bulbs" |

## Claim trace

30 claims. **Bold** = does not hold as written.

| # | Claim | Source | Result |
|---|---|---|---|
| 1 | Brattle used 676 of 827 feeders | M6 Check | Holds |
| 2 | About 2,600 buildings with monthly electricity | Q3 Check | Holds; 2,602 ‡ |
| 3 | SynCity 6.4% held out; 1,000 hours; nothing hourly below city | M5a Check | Holds |
| 4 | Large-building averages 21% high | M5 Check | Holds for 10,000–50,000 combined |
| 5 | **Size regression "removes nearly all of it"** | M5; s4; r2 ‡ | Not below 25,000 sq ft |
| 6 | **"Typically 6–8%, 21–22% bad case" for the regression** | M5 Check | Other methods' figures |
| 7 | Benchmarked commercial is about 45% of non-residential electricity | r1 and EIA ‡ | Holds: 3,333 of 7,380 GWh |
| 8 | Federal buildings do not report | Q3, M5 Checks | Holds |
| 9 | 2.94 and 2.59 TWh; 9,205 and 7,902 kWh | s1 rerun | Reproduces |
| 10 | **"Cut by about a quarter" for 2025** | s3; gap check | Only after raising the count 18%; includes solar |
| 11 | Repeating last year is within 2% for 2025 | s2 rerun | Holds: 1.8%, 0.6% |
| 12 | Zip errors 6%, 9%, 10%; 16% citywide | s4 rerun | Reproduces |
| 13 | Weather model beats copying for homes in winter only | s5 rerun | Holds for 2025 |
| 14 | 100 homes: −18% to +35%; ±28% | M4, Q4 Checks | Holds |
| 15 | DC commercial shape error 5% to 56% | Q5 Check | Holds; in-sample, as Spec says |
| 16 | 8 of 93 cells, 77% of area | Rerun of red team 2's script | Reproduces |
| 17 | 8°F in 2018; 9°F and 10°F days on the page | s5 rerun | Holds: 9.1 and 10.0 |
| 18 | One-in-ten winter nearer 6°F | M11 Check | Holds |
| 19 | Net of solar; losses probably excluded | Q5a Check | Holds, labelled |
| 20 | Loss factors 1.057 and 1.062 from the PSC guide | Q11 body (5.7%, 6.2%) | Holds |
| 21 | Bills to the cent, Schedule R and one demand class | Q10 Check | Holds, distribution only |
| 22 | 35% to 90%, one invented rate change | M10 Check | Holds; now labelled |
| 23 | Library gas 0.71 and 0.35 of EIA | My rerun ‡ | Reproduces |
| 24 | Heat pump fits 63% of homes, 78% of commercial area | Q13 Check; r5 ‡ | Counts hold; **the commercial one also changes lighting** |
| 25 | **"No commercial boiler-replacement efficiency source was found"** | ComStock upgrade list | Contradicted by the library in use |
| 26 | Enrollment moved kW most, one New York study | M8 Check | Holds |
| 27 | **"DC hub guidance plans for 72 hours"** | Q8 Check | National guide (USDN, 2018) |
| 28 | Several customers make a DC microgrid a utility | Q8 Check | Holds |
| 29 | CO2 value understated 41–68%, 2025–2029 | Q11 verification | Holds |
| 30 | **Library +16% winter, −2% summer against E-12** | No script | Not reproduced; +12% and −5% ‡ |

Also confirmed: $135,290,025 against $135,280,756; $24.64 to $32.16; $11,606.59; 92% credit for 2027/28; 40%, 100% and 118% payback; day totals of 18–30, 57–97 and 80–142.

## Did the numbers reproduce?

**Yes.** All five scripts in `analysis/synthesis-3/` ran, and every figure I compared with the draft matched to rounding. EIA, NOAA, ResStock metadata and benchmarking were downloaded again. For ComStock, the hourly library aggregates and the Pepco page I used copies already in this session's temporary storage. Only row 30, which has no script, failed to reproduce.

## Red team 2: was each problem dealt with?

**Dealt with (31):** 1, 2, 3, 5, 6, 7, 8, 11, 13, 14, 15, 16, 18, 19, 20, 21, 23, 24, 25, 27, 28, 30, 32, 33, 34, 36, 37, 38, 39, 40, 41 (openly partial).

**Not, or only in part (11):**

| # | What remains |
|---|---|
| 4 | Targeting now has a version and a gate, but the gate cannot fail |
| 9 | Penalty fixed. The gate covers homes only |
| 10 | No longer circular. The rival is too weak, and the allowance may take any sign |
| 12 | Solar handled in the curve, not in the sales total |
| 17 | The stated answer is wrong: a boiler source exists |
| 22 | Admitted that errors remain; it still conflicts with "publish nothing new" |
| 26 | Pass mark given. Four of the five weather years have no sunlight data |
| 29 | Defined. "Matches the scale tested" is overstated |
| 31 | Order fixed, except the hourly heating claim and what depends on 1B |
| 35 | Decision added. It ignores what is already public |
| 42 | Coverage closed. The LED part of the package was missed |

## What is still missing

- **Decisions not put to the principal:** taking down derived Pepco figures now public; what happens after a failed locked test; giving up bill spreads if 1B is dropped; who may see "trial only" results.
- **Publication risk.** The Pepco page grants no permission and its linked terms are unread. The exposure is not only future use: monthly class energy and peaks are already printed in `findings/Q5a-pepco-hourly-class-load.md`. Ask counsel whether to remove them, including from the repository's history.
- **If the page is withdrawn:** state that hourly city results would then stay "trial only" for good.

## What is sound and should not change

- Filed bills first, and the title "distribution charge change" until supply and riders pass.
- No neighborhood kW from any gate. This was the largest fault in the last draft, and it is fixed.
- G1: real rivals, real hold-out, unopened data.
- Dropping city sales and the 2018 back-cast as gates.
- Measured data replacing synthetic data after testing, with provenance flags.
- Commercial gas reported as unexplained rather than forced to fit.
- The openness about what is judgment.

## What I did not check

- **The residential gap**, beyond asking whether the plan survives it.
- **Original sources** behind the findings, except ComStock's upgrade list, EIA, NOAA and DC benchmarking. I did not open Exhibits E-12 or K-1, or Exelon's terms.
- **Bodies of findings and methods** were searched, not read through. The Check sections were read.
- **Not run:** the hour-by-hour curve model, matching, REopt, or any gate on locked data.
- **My own figures (‡)** are unchecked. The two that carry the most weight are the under-25,000 sq ft result, which rests on about 100 unusual buildings, and the boiler COP of 2.5, which assumes 80% boiler efficiency.
- **Line-by-line access details** in Spec 3.2, and software versions.
- **M3b** was ignored, as instructed.
