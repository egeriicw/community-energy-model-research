# Responses to the challenges

**Date:** 2026-12-24 · Moved out of `synthesis/recommendation.md` ("Rec") after the fourth review. "Spec" is `synthesis/model-specification.md`.

**Reading the locations.** They name the section that dealt with the point. Since these tables were written, three parts of Spec moved to appendices: section 6 trial results and the notes on city sales and the 2018 back-cast (Appendix A), the section 8 commercial peak table (Appendix B), and sections 5.7 and 7.2's route table (Appendix C). The first three tables are kept as written, so some rows describe text the fourth review later changed.

## Response to the fourth review

Verdict: ready with named corrections (`synthesis/review-4.md`). All 21 are in, four of them with a change. None was refused. The reviewer's calculations behind these corrections were rerun on 2026-12-24 with freshly downloaded public data, except that three ComStock files were reused from the review's own download. **All of them reproduced.** From the 2025 benchmarking records only counts were taken, so the locked set is still locked. One input stays unchecked: the Census household count.

| # | Response | Where |
|---|---|---|
| 1 | Applied with change. The review says library use per home is "about a quarter too high"; a factor of 0.76 means a *cut* of a quarter, so the text says that. Factors 0.80, 0.83 and 0.87 reproduced | Rec 3; "What changed" below; Spec 5.1 |
| 2 | Applied; 1.15 reproduced. It assumes gas homes grew like all homes | Spec 5.3(6) |
| 3 | Applied; Rec 2 and the first rule in Spec 2.3 matched | Spec 5.3(1), 2.3 |
| 4 | Applied | Spec Appendix A, G5; Rec 4 |
| 5 | Applied; counts of 707, 17 and 92 reproduced | Spec 6, G2; 2.2(4); Rec 2 |
| 6 | Applied | Spec 6, G3; 2.4 |
| 7 | Applied; "One look per year" now names G1–G3 for 1A, to match | Spec 6, G4; 2.4 |
| 8 | Applied; the 1A heating claims now carry "trial only", to match | Rec, Recommendation; Two ways; Decision 4; Spec 7.1(3), 9 |
| 9 | Applied | Spec 5.3(5) |
| 10 | Applied | Rec, supports table |
| 11 | Applied | Rec, Decision 2 |
| 12 | Applied; +12% and −5%, +2% and −9% reproduced | Spec 5.2; Appendix A, G6 |
| 13 | Applied; the 74% on-site share reproduced | Spec 3.2, 5.2(3), 5.2(5); Rec 5 |
| 14 | Applied; the 2025 file does stop on 27 August | Spec 3.2 |
| 15 | Applied | Spec 7.5, 9 |
| 16 | Applied; the 403 shared boiler models reproduced | Spec 6, G7 and G7c |
| 17 | Applied | Spec 5.4(7), 2.3(b) |
| 18 | Applied with change: the new step is last in 5.1, so step numbers hold | Spec Terms, 5.1(6), 3.2 |
| 19 | Applied | Decisions 13, 14 |
| 20 | Applied with change: the 10% is labelled "arithmetic reproduced, Census figure unchecked", because the Census site is blocked here | Rec 3; Spec 5.1 |
| 21 | Applied with change: the four uses are named from the agenda (planning, VPP, microgrid, bills), and Spec 2.4 now rotates feeder groups to match G8 | Rec, request 1, Labels, Two ways, Decision 11; Spec Labels, 5.7, 6, 7.2, 9, 10 |

The rerun also gave an annual COP of 2.52 for boiler replacement, matching both reviewers. Spec 5.6 still labels its 2.5 as unchecked, because no correction changes it.

**Suggested cuts.** Applied with change: the tables are in this file, not `responses.md`, and the Spec appendices are at the end of Spec. The 5.1 reconciliation table is now a paragraph that points to `synthesis/check-residential-gap.md`. The corrections added more words to Spec than the cuts removed.

**Not applied, because they are outside the closed list.** The review's "Fresh read" also suggests: telling you to expect the top of the 10–15 day range for 1A; naming in Decision 9 the files that hold Pepco-derived figures (`findings/Q5a-pepco-hourly-class-load.md`, Spec, `synthesis/red-team-3.md` and `synthesis/review-4.md`); saying in Rec that gas savings are claimed only for the part modelled; and copying the [M11] heat pump curve into a registered input file before coding.

## What changed after the third challenge and the fourth review

| Topic | Before | Now |
|---|---|---|
| Residential gap, 2025 | Cut library homes by a quarter | Settle the count (+18%), add solar back, then cut use per home by about a fifth (review 4, reproduced) |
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

## Changes for the data atlas

Made on 2026-12-24 from `synthesis/pepco-data-atlas.md`, after its independent review. **These edits have not been independently reviewed.** They are marked **[Atlas]** in both documents.

- **Control total:** 2025 billed sales, about 10.2 TWh, with the reason the market report shows 9.1 (Rec, Recommendation; Spec 5.3(1)).
- **Losses:** feeder head and transmission boundary kept apart (Spec 5.2(4)).
- **DC share of the zone:** 37% ±1 of energy, 33% ±2 of peak, never one share for hours (Rec 5; Spec 5.2(7)).
- **Substation layer:** published peaks 2009–2025, forecasts, map-derived peaks as grade C, and gate G10 (Rec 4, supports table; Spec 3.2, 6, 7.1(4)).
- **Feeder groups:** no kW released. G11 is a future gate (Rec 4, Decision 6; Spec 6).
- **Bill spread:** 2021–22 whole-class use blocks in; 2012 and 2018 tables out (Rec 6; Spec 7.4).
- **Homes:** separate hourly profiles for electric heating; master-metered flats fixed at 51,736; Schedule AE not used (Spec 3.2, 5.1).
- **VPP, solar and microgrid:** device counts only; fleet solar yield about 960 kWh per kW; ask about network feeders first (Rec, VPP and Microgrid; Spec 5.6, 7.2, 7.3).
- **Data requests:** table replaced. Solar by feeder is kept, and hourly load is asked for in MW (Rec).
- **Cut to make room:** the Excel precedent and SynCity detail (Rec), the superseded E-12 figures, and error figures printed twice (Spec 5.2, 2.2).

**Not adopted, because the review did not support them:** a kW range for feeder groups, the 51% and 11% gate bars, 1,066 kWh per kW for whole fleets, and the 2026 loss factors before approval.
