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

## Response to review 5

Made on 2026-12-28 (`synthesis/review-5.md`; verdict: ready with 18 named corrections). 12 applied as written, 6 with a change, none refused. **The corrected text has not been re-reviewed.** G11 no longer exists: it is part of G8. Earlier tables that cite Spec Appendix A or B now mean the trial record below; Appendix C is now "Appendix".

| # | Response | What and why | Where |
|---|---|---|---|
| 1 | With change | Bars are recomputed on the scored year and list, because the rule for leaving out substations changes them: without Harvard and Naval Research Lab the average rule misses by 24%, not 36%, and customers by 23%, not 28%. Both sets are printed. Transformer capacity is 19% on all 23 (the reviewer's 18% is on 22; Takoma's capacity is in the FERC file but blank in the atlas table) | Spec 2.4, 6; Rec 4 |
| 2 | With change | Method written as Spec 7.1(5). It uses the scored year's class curve, which removes the 2018 weather mismatch. The building join is public-data only and has no truth set, so its error is unknown; six all-network substations get no building detail. Untested | Spec 7.1(5) |
| 3 | With change | Substation layer is in v1A; G10's trial is reported, not an exit. "Internal" is replaced by what is actually held back (see 7). v1A days not re-estimated. The add-on's exit is G8 alone, after the merge | Spec 9, 7.1(4); Rec, two ways |
| 4 | As written | 1.057 and 1.062 are gone. The gap sentence was rerun: the 2017 peak factor closes 29–32% of it | Spec 5.2(4) |
| 5 | As written | – | Spec 3.2, 7.4; Rec 6 |
| 6 | As written | – | Spec 5.3(1); Rec, Recommendation |
| 7 | With change | Your decision to push as is overrides the "hold back" and "take down" wording, so nothing was added to `.gitignore`. Both documents now list what is held back and what is public. Terms remain unread | Rec Decisions 9 and 10; Spec 3.2 |
| 8 | As written | G11 merged into G8; held-back months kept from the old G8 | Spec 6; Rec 4, Decision 6 |
| 9 | As written | – | Spec 5.3(5) |
| 10 | As written | – | Rec, Data requests |
| 11 | With change | The agenda is outside this edit, so Rec says its table replaces agenda requests 1–5. **The agenda itself still needs the pointer** | Rec, Data requests |
| 12 | As written | – | Spec 3.2, 7.1(5) |
| 13 | As written | – | Spec 3.2 |
| 14 | As written | – | Spec 5.3(3) |
| 15 | With change | Put at the start of step 4, so later step numbers hold | Spec 5.2(4) |
| 16 | As written | – | Spec 5.6 |
| 17 | As written | – | Spec 7.2; Rec, VPP |
| 18 | As written | The tax credit is named, but the filed $32.16 was not rebuilt here | Spec 3.2, 5.2(7), 6, 7.4; Rec 5, Basis, Decisions 6 and 9 |

**Rerun with separate code** (`analysis/edit-5/verify_review5.py`), all reproduced: G10's rivals and last year's 4%; the interval of customers over the average (−10 to +14 points; the reviewer had +15); the 61, 66 and 70% shares; use per flat; home-factor totals; 7% enrollment and device counts; the 2017 all-electric share; the 2014 winter peaks; the tariff-table bills; the missing supply periods. Reproduced only by running the reviewer's own script: the map error on 21 substations.

**Length.** Spec was 9,147 words and is now 9,167 (`wc -w`). Moved here: Appendices A and B. Cut: the duplicates the review names in 5.1, 5.4, 6, 8, 9, 11 and 12, and the later-version tables in 4. **Not done:** moving 5.5, 5.7, 7.2, 7.3 and the Appendix (about 1,070 words) to a "1B and v2" file, because this edit could not create one.

**Raised in the review outside the 18, still open:** a one-page input list for v0; the heat pump curves from M11, not yet in Spec 5.6. The atlas and review 5 still carry "Hold back from publication" headers, which contradict your decision.

## Trial record

Moved from Spec on 2026-12-28, unchanged except for a G10 row.

### Trial results and reports that are not gates

Trials used data already seen (Spec 2.4), so none is a pass. N unless noted.

| Gate | Trial |
|---|---|
| **G1 Place and time** | Electricity, 2023→2024, 22 zips. Rivals: 16%, 9%, 10%. Size regression 6.1%: passes. Gas untried |
| **G2 Size** | Both bands summed: type average +17%, library +12%, regression −6%. Split (RT3): regression −3% in the larger band, −35% to −37% in the smaller |
| **G3 Next year** | Electricity: pooled fit 9.3% against 11.6% passes; one-year fit, 11.6%, fails. Gas: 24.3% against 26.7% ([M5]; pooled fit is C). The two trial figures use different sets of buildings; pooled gas is untried |
| **G4 Matched apartments** | Rivals: 14% (average), 12% (library average). Regression 8.8%. Matching untried |
| **G5 Class-curve weather** | Fit 2022–2023. Homes, winter: −8% against −20% (2025), −3% against −6% (early 2026). Both beat copying, but **−8% fails the new limit of 5% low**; only early 2026 passes. Homes in summer, and non-residential in 2025: **no gain over copying**. Every equal-energy trial peak was too low (−3% to −10%, RT3). On cold days left out of the fit, homes ranged from −19% to +15% (RT3) |
| **G6 City home shape** | Untried. The comparison with E-12 is advisory (Spec 5.2) |
| **G7 Heat pump** | Untried |
| **G7c Commercial heat pump** | Untried |
| **G8 Feeder groups** | Needs Pepco data |
| **G10 Substation peaks** | Model untried. Rivals on 2025 peaks: Spec 6 |
| **G9 Arithmetic** | Bills pass (E) |

**City annual sales is not a gate.** Repeating last year misses 2025 by 1.8% (homes) and 0.6% (other), so the earlier 5% mark proved nothing (RT2). Over 2013–2025 without 2020–2021, weather-adjusted repetition had an average monthly error, in the median year, of 7.5% (homes) and 4.9% (other); degree-day regression, 6.8% and 5.2% (N). Use the better by class as the control total.

**The 2018 back-cast is a report, not a gate.** Today's use at 2018 weather is 10.4% below actual 2018 non-residential sales and 11.4% below per home (RT2). Use per building changed, so a correct model would fail. Report it as "change since 2018".

### Commercial peak shape (Spec 8)

**Commercial peak shape, 2021 ComStock against Pepco meters, equal energy [Q5].** In-sample, by type. *Size* errors differ: hospitals were 47% and 45% too low.

| Type | Summer | Winter | Type | Summer | Winter |
|---|---|---|---|---|---|
| Small office | +30% | −11% | Primary school | +56% | +48% |
| Medium office | +34% | −6% | Hospital* | +44% | +50% |
| Large office | +11% | −24% | Outpatient* | +45% | +12% |
| Retail | +33% | +14% | Large hotel | +26% | +5% |
| Strip mall | +27% | +7% | Full-service restaurant | +6% | +23% |
| Warehouse | +19% | +34% | Quick-service restaurant* | +21% | +28% |

*Few samples.
