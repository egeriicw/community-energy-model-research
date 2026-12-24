**Verdict: ready with named corrections.** The recommendation stands and can be approved: shared library, separate tools, filed bills first, then 1A. Version 0 can start now. Apply corrections 1–9 before building 1A. All 21 corrections can be applied without new research.

# Review 4: corrected recommendation and specification

**Date:** 2026-12-24 · **Reviewer:** independent; first reader of the corrected text
**Reviewed:** `synthesis/recommendation.md` ("Rec") and `synthesis/model-specification.md` ("Spec")
**‡ = my own unchecked calculation.** Scripts: `analysis/review-4/`. From the 2025 benchmarking records I used counts only: which months are filled and above zero. I did not print or use any energy value, so the locked set is still locked.

**In short**
- All 24 corrections are in the text. Two (3 and 12) left a contradiction beside them. Two more (10 and 18) were applied faithfully but do not work as designed.
- The residential reconciliation reproduces and its logic holds. **Its 2025 "cut by a quarter" is misused in Rec:** once solar is added back, as the text instructs, the cut is about a fifth, not a quarter ‡.
- **No city hourly result can pass its test before 2027.** Rec says this only indirectly.

## Closed list of corrections, most important first

"Spec 5.3(1)" means section 5.3, step 1.

| # | Where | Replace or add |
|---|---|---|
| 1 | Rec 3, paragraph beginning "For 2025"; Rec "What changed", first row; Spec 5.1, after "Using 0.76 without…" | Rec 3, replace the first two sentences: "For 2025, raise the home count by about 18%. Against sales *as recorded*, use per home is then about a quarter too high. **Add solar back first and the cut is about a fifth (factor 0.80–0.83), leaving the library total about 2–6% lower** (reviewer, unchecked). Never apply the quarter after adding solar back." "What changed" row: "Settle the count (+18%), add solar back, then cut use per home by about a fifth". Spec 5.1: "With on-site solar added back, the per-home factor is about 0.80 (2023–2025 pooled) to 0.83 (2025 alone); 2018 gives 0.87 (review 4, unchecked)." |
| 2 | Spec 5.3(6), after the first sentence | "The 0.71 compares 2018 homes with 2018 sales. **Do not use 1 ÷ 0.71 = 1.41 as the homes' gas factor.** First set the 2025 count of gas-heated homes, then fit against 2022–2025 gas sales at 2018 weather. If gas homes grew like all homes, the factor is about 1.15 (review 4, unchecked). It sets the size of every home heat pump result." |
| 3 | Spec 5.3(1), last sentence; Spec 2.3, Apartments (b) | 5.3(1): "Subtract measured buildings (2.3) *for non-residential only*. For homes, fit the factor on the whole residential class, because the share of benchmarked apartments billed there is unknown." 2.3(b): replace "times use per dwelling" with "times library use per dwelling *for their housing type*, times the home factors in 5.3". One city average would give houses an apartment's use |
| 4 | Spec 6, G5, trial column; Rec 4 table, second row | Spec: replace "early 2026): passes" with "early 2026). Both beat copying, but **−8% fails the new limit of 5% low**; only early 2026 passes". Rec: add "Under the new limit, the 2025 winter trial would fail" |
| 5 | Spec 6, G2; Spec 2.2(4); Rec 2, "Size bias" | G2: "Score 25,000–50,000 sq ft on 2025 records (about 707 usable). **The 10,000–25,000 band has only 17 usable 2025 records, against 92 in 2024 (review 4, counts only): too few to test. It stays flagged U.** If a later year has at least 50, score the method actually used there, the middle value of the three." 2.2(4): replace "the midpoint of" with "the middle value of the three:" Rec: add "and cannot be tested on 2025 records" |
| 6 | Spec 6, G3; Spec 2.4, table and "One look per year" | G3 needs a building's own earlier bills, so a building "left out of the fit" cannot be scored in it. Delete the random-10% rule in all three places. G3: "Score every building with usable 2022–2024 and 2025 records, each predicted from its own 2022–2024 fit. The 90% bootstrap interval of the gain excludes zero" |
| 7 | Spec 6, G4; Spec 2.4 | 2.4 opens 2025 records once, in 1A, then refits on them. G4 runs later, in 1B. Add to both: "Keep the 1A fit made on 2022–2024 only; it is G4's rival. Matching, its allowance and its thresholds are fixed before scoring and use no 2025 record. Label G4 'place test only'. If this cannot be shown, use 2026 records" |
| 8 | Rec, Recommendation, after item 3; Rec Decision 4; Spec 7.1(3) | Rec, add: "**Bills plus 1A takes about 18–30 days (judgment). No hourly city result can pass its test before spring 2027 (winter) or autumn 2027 (summer); until then it is 'trial only'.**" Decision 4, replace the last sentence: "Annual results use 2018 weather. **All hourly city results in 1A use 2025 weather**, because no class can pass its weather test before 2027." Spec 7.1(3), after the 16, 13, 10 and 6°F cases: "These need a shifted base, so they are 'trial only' until G5 passes" |
| 9 | Spec 5.3(5) | Replace the test sentence with: "**No test method is written yet. Always run both mixes (41% and 44% electric, plus the count-weighted assessor mix) and print the range.**" Delete "unless these agree within 5 points (J)" |
| 10 | Rec, supports table, first row | "City total: medium, fitted. **Split between homes and other buildings: low to medium, because only their sum is reconciled**" |
| 11 | Rec Decision 2, "Why" | Replace "its tests look passable" with "its annual electricity test looks passable; its gas and heat pump tests are untried" |
| 12 | Spec 5.2, "Colder cross-check"; Spec 6, G6 trial | Replace "about 16% high in winter and 2% low in summer (N)" with "not reproduced: 12% high and 5% low on the single highest day, 2% high and 9% low on the top ten days (RT3 script, rerun)". G6 trial: "Untried. The comparison with E-12 is advisory (5.2)" |
| 13 | Spec 3.2, new row; Spec 5.2(3); Spec 5.2(5) | Row: "EIA small-scale solar estimates and net metering files \| Monthly on-site solar by sector \| Links in [Gap], S6 and S7. For homes in 2025 count 74% as on site; the rest is virtual." 5.2(3): "Until a sunlight source is registered, fit the *net* curve, as the trial did, and say so." 5.2(5): add "on the net curve for now" |
| 14 | Spec 3.2, weather row | Replace "Other years: hourly temperature from the daily minimum…" with "Other years to 27 August 2025: NOAA hourly records, `noaa-isd-pds.s3.amazonaws.com/data/{year}/724050-13743-{year}.gz` (opened in review 4; the 2025 file stops on that date). After that: the daily minimum and maximum with 2018's average daily shape" |
| 15 | Spec 7.5; Spec 9, v1A exit | 7.5: "The list is 100 buildings (J), fixed before opening." Exit: add "7.5 targeting gate; G9" |
| 16 | Spec 6, G7c; Spec 6, G7 | G7c: "Split by *building*: the same 403 boiler models appear in both upgrades." G7, unlock cell, add: "Fail: annual change only" |
| 17 | Spec 5.4(7) and 2.3(b) | "In 1A, an unbenchmarked apartment building of 25,000 sq ft or more uses the regression and its dwellings leave (b). All other dwellings stay in (b)." |
| 18 | Spec Terms (Neighborhood); 5.1; 3.2 | Terms: "Start from tracts. Merge the smallest failing area with the neighbor sharing the longest border until all pass." 5.1, new step: "Map assessor use codes to benchmarking property types in a table reviewed by hand; list unmapped codes and their floor area." 3.2: add DC's Residential Units layer [Q3] (used in 5.1 step 3), LEAD (used in 7.5), and FC1176 Attachment D (determinants and proof of revenue, used in 7.4 [M10]) |
| 19 | Rec, Decisions, add two rows | "13 \| What if a locked test fails? \| **Report the failure, withdraw that claim, and wait for next year's records** \| Otherwise the test is repeated until it passes \| –" and "14 \| Who may see 'trial only' results? \| **You only; not clients** \| No test has been passed \| Client need". The agenda already says this table carries both |
| 20 | Rec 3, first sentence; Rec 3 and Spec 5.1, "unknown"; Spec 5.1, "Inside the +417" | Rec: "about 16% more per home than EIA's sales imply, and 22% more than Pepco's own filed sales". Unknown: "Early evidence says vacant homes mostly do hold accounts: 2020–2024 billed homes average about 10% above Census households (review 4, unchecked; Census figure from a search summary)." Spec: "sampling error, about ±65 (one standard error; about ±127 at 95%)" |
| 21 | Rec, request 1; Rec and Spec, Labels; small fixes | Request 1: "2024 *and 2025*", because the base year is 2025. Labels: "New" and "N" results from `analysis/synthesis-3/` were rerun by the third reviewer; [Gap] was rerun in review 4. Rec, "all four uses": name them. Then the fixes for problems 27–32 below |

## Were the 24 corrections applied?

| # | Result | Note |
|---|---|---|
| 1 | As written | Leaves the 16–6°F cases without a valid base (new correction 8) |
| 2 | As written | The trial fitted the net curve; Spec 5.2(3) asks for solar added back, with no source (13) |
| 3 | Applied, **left a contradiction** | The new limit is in, but the same row still says −8% "passes" (4) |
| 4, 5, 6 | As written | Reran: 403 boiler models; COP 2.52 ‡; lighting down 34–38% ‡ |
| 7 | With a faithful change | The extra edits were needed. "Use per dwelling" is still ambiguous (3, 17) |
| 8 | As written | |
| 9 | With a faithful change | "Midpoint" of three values is unclear (5) |
| 10 | As written, **but cannot run** | 17 usable small buildings in 2025 (5) |
| 11 | As written | One leak to close (16) |
| 12 | With a change, **left a contradiction** | The added order of work is right, but the "quarter" beside it still contains solar (1) |
| 13 | As written | |
| 14 | As written | Clashes with "opened once" (7) |
| 15 | As written | |
| 16 | As written | No list length (15) |
| 17 | As written | |
| 18 | As written, **but does not work** for the random 10% (6) and for G4 (7) | |
| 19 | As written | |
| 20 | As written | Weather file opens. A better temperature source exists (14) |
| 21, 22, 23, 24 | As written | |

**The "Response to the third challenge" table is accurate.** Its locations are right, its three "applied with change" rows describe real changes, and it openly says rows 25–32 were not applied.

## The residential reconciliation

**Carried over correctly.** Every figure in Rec 3 and Spec 5.1 matches the check, with three weaknesses: Rec omits the 22% result, Spec does not say ±65 is one standard error, and Rec joins "add solar back" to a cut that already contains solar.

**It reproduces.** I downloaded EIA sales, EIA solar, the weather record, the DC library file and Pepco's filing again, then ran `reconcile.py`. Every file is identical to the checker's by checksum.

| Part | Result | Does the logic hold? |
|---|---|---|
| Count | −66 GWh | Yes. Changing the order of the split moves about 10 GWh between the two parts ‡ |
| Use per home | +417 GWh; ratio 1.165 | Yes. 2018 is the weakest year to rest on: EIA is 4% above Pepco's filed sales that year, though the two agree over 2017–2022. The fair range is 16–22% |
| Weather | 0 | Yes. EIA at 2018 weather is 2,594 against 2,592 actual |
| Vacancy | At most 89 GWh | Yes, as an upper bound |
| Master-metered apartments | 54,416 dwellings | Yes. The filing prices them "Per Dwelling Unit", and 624,743 ÷ 12 = 52,062. That EIA's sales include them is still an inference, but a strong one |
| 2025 factors | 0.90 and 0.76 | They reproduce, *before* solar is added back |

**What the check missed ‡**

| Sales used, at 2018 weather | Per-home factor as recorded | With 74% of EIA's residential solar added back | With all of it |
|---|---|---|---|
| 2018 | 0.86 | 0.87 | 0.87 |
| 2023–2025 pooled | 0.76 | **0.80** | 0.82 |
| 2025 alone | 0.77 | **0.83** | 0.85 |

- With solar settled, much of the apparent worsening since 2018 disappears. The library runs high by a fairly steady amount, which supports "energy per home" as the diagnosis.
- **Limits:** EIA's solar is an estimate. Its DC residential figure rises 71% in 2025, and the 2025 total appears to include virtual (community) solar. The 74% share is for 2025 only; I applied it to every year.
- **Vacant homes.** Billed homes average about 357,600 over 2020–2024. A search summary of [Census QuickFacts](https://www.census.gov/quickfacts/fact/csv/DC/HSD410224) gives 324,491 households for that period. A 10% excess is what full billing of vacant homes would produce. That makes the 25% case unlikely. I could not open the page.

## Inconsistencies found

| # | Where | Problem | Fix |
|---|---|---|---|
| 1 | Rec 3; Rec "What changed" | Solar added back, then a cut that already includes solar | 1 |
| 2 | Spec 5.3(1) against 2.1 and 5.3(3) | Subtract measured apartments first, or fit the whole class? | 3 |
| 3 | Spec G5 | New limit against "passes" | 4 |
| 4 | Spec G3 against 2.4 | Buildings left out of the fit cannot be scored from their own fit | 6 |
| 5 | Spec G4 against 2.4 | Needs 2025 records after they are opened and refitted | 7 |
| 6 | Rec Decision 4 | Reads as if some class may already have passed; none can before 2027 | 8 |
| 7 | Rec supports table against Spec 2.3 | Sector energy called "fitted"; only the sum is | 10 |
| 8 | Spec 5.4(7) against 2.3(b) | Two methods for the same unbenchmarked apartments | 17 |
| 9 | Spec 9 | v1A includes targeting but omits its gate | 15 |
| 10 | Agenda against Rec | Agenda says Rec's decisions table carries every open decision; two are missing | 19 |
| 11 | Rec request 1 against Decision 4 | Asks for 2024 feeder data; the base year is 2025 | 21 |

**Checked and sound:** day totals (18–30, 57–97, 45–75, 80–142); version names and what each may claim; decision numbers; Spec section references in the response tables that I followed; Rec and Spec agree on G1, G2, G4 and neighborhood figures; no withdrawn claim returns.

## Third challenge, problems 25–32

| # | Still matters? | Smallest fix |
|---|---|---|
| 25 | Yes: a figure that does not reproduce appears twice in Spec. I reran it and got the third reviewer's numbers | Correction 12 |
| 26 | **Yes, most of all.** Heating mix is a named leading risk and drives 1A | Correction 9 |
| 27 | Only when Pepco's data arrives | G8: "Rotate, leaving out each group in turn" |
| 28 | Slightly | Spec 6: replace "missed the median month by" with "had an average monthly error, in the median year, of" |
| 29 | Yes: G3 is a 1A gate | Correction 6 adds the interval. Also add "the two trial figures use different sets of buildings; pooled gas is untried" |
| 30 | In v2 only | Spec 5.7: "0.15 for GT 3A" |
| 31 | In v2 and later | Spec 7.2 Check and the 100-model pilot: "within 5% (J)" |
| 32 | Yes: a test case that fails by definition proves nothing | Spec 10, case 4: "citywide average, fails G1; all homes electric, fails the homes' gas total by more than 10% (J)" |

## Fresh read, as the principal

**What works.** The answer is clear in the first screen, the order of work is sensible, and the limits are honest. Most decisions can be taken from the table as written. The data requests are specific enough to send.

**What does not yet**
- **The first screen omits cost and timing.** Both are in correction 8.
- **Decision 11's 10–15 days for 1A looks light.** The third reviewer said so and it was not passed on. Tell the principal to expect the top of the range.
- **Decision 9 needs an action, not only a default.** It should name the files: `findings/Q5a-pepco-hourly-class-load.md`, Spec 6 and `synthesis/red-team-3.md`. This review repeats a few of those percentage errors, so it belongs on the list too.
- **Gas is under-explained.** Rec says the library explains only 35% of commercial gas sales, but not that savings are claimed only for the part modelled (Spec 5.3(6)). That limit belongs beside the "City, change" row in the supports table.

### Is it buildable from the text?

**Version 0: yes**, once Attachment D is listed (correction 18). Its bill tests can fail.

**Version 1A: yes after corrections 1–9 and 13–18.** Until then a builder stops at:

| Step | What is missing | Fix |
|---|---|---|
| Neighborhoods | A rule for merging tracts | 18 |
| Unmeasured commercial buildings | A map from assessor use codes to benchmarking types | 18 |
| Home energy factor | Order of subtraction; use by housing type | 3 |
| Home gas factor | The count step | 2 |
| Solar added to sales | A registered source and on-site share | 13 |
| Curve fit | Whether to fit the net or gross curve | 13 |
| Heating mix | A method | 9 |
| Small buildings | A test that can run. None exists for 2025 | 5 |
| Targeting | List length; a place in the exit | 15 |
| Heat pump capacity and COP | [M11] is named, but not the table. Copy the curve into a registered input file with its source before coding | Builder's first task |

## Suggested cuts

| File | Now | Move or cut | Saves about |
|---|---|---|---|
| Rec | 4,190 words | Move "What changed" and all three response tables to a separate `synthesis/responses.md` | 1,440, leaving about 2,750 |
| Spec | 7,884 words | 5.1: keep the order of work, factors and tests; point to the check for the rest | 250 |
| | | 6: move the trial results, and the paragraphs on city sales and the 2018 back-cast, to an appendix | 350 |
| | | 8: move the commercial peak table to an appendix | 150 |
| | | 7.2 route table and 5.7: move to a v2 appendix, since neither is needed for v0 or 1A | 200 |

That brings Spec to roughly 6,900 words. I would stop there: the rest is needed to build. Savings are estimates.

## What I did not check

- **Original sources behind the findings**, except EIA, NOAA, the DC library files, ComStock upgrades 0, 15 and 55, and the pages of Pepco's filing used in the reconciliation.
- **EIA's annual survey files, the net metering file and the other library releases** were not downloaded again.
- **Bodies of findings and methods** were searched, not read through. I read the Check sections of M5, M7, M11, Q5a and Q13.
- **The benchmarking scripts** (s4, r1, r2, r4) were not rerun; the third reviewer reran s4. I did rerun the curve script (s5), using the Pepco copy already in temporary storage; no Pepco data was saved to the repository.
- **Not run:** matching, REopt, any gate on locked data, or the heat pump calculation.
- **The two figures of mine that carry most weight:** the 0.80–0.83 factor, which rests on EIA's solar estimate, and the 1.15 gas factor, which assumes gas-heated homes grew as fast as all homes. New homes are probably more often electric, so the true gas factor may be higher.
- M3b was ignored, as instructed.
