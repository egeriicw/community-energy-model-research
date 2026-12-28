# Check of S2: DC commercial, institutional and multifamily stock

**Checker:** independent, 28 December 2026. Workbook, method note and builder scripts unchanged. Scripts: `analysis/S-S2-check/`. No 2025 benchmarking energy was requested or opened.

## Verdict

**Sound with named corrections (13).** The measured layer, floor area and regression reproduce, and the arithmetic is clean. The electricity total can be used as a fitted total. Until corrections 1 to 5 are made, do not add S2 to S1, quote the "unexplained" gas, or quote a federal or small-building figure without a wide range.

## Corrections, most serious first

**1. S1 and S2 give opposite instructions for the same flats.** *README B11; Checks A45:F47.*
- README B11 gives S2 the whole of each benchmarked building, and in the next sentence gives S1 the individually metered flats, many of which are in those buildings.
- S2 tells S1 to drop 804 GWh. S1 tells S2 to drop up to 976 GWh. Following both loses roughly 1,000 GWh. Following neither counts about 1,240 GWh twice.
- The size is not in dispute: S2 has 999 GWh of individually metered flats (1,242 less 242 master-metered), S1 has 976 for 2025.
- *Fix:* one rule in identical words in both files. Simplest: S2 owns every building of 5+ units, whole building; S1 carries only 1-4 unit homes.

**2. Half of the "unexplained" gas has a public source.** *Calibration B67, E67, B72; README B14; method note ("there is no source to size them").*
- EPA's greenhouse gas reporting program lists three federal sites in DC. Converting 2023 natural gas emissions to fuel gives about 21.5 million therms at the GSA heating plant, 11.3 at the Capitol Power Plant and 4.3 at the Naval Research Laboratory: **37 million in all, half of the 74 million.** None is in the benchmarking data. They report every year at a similar level.
- EIA Form 923 gives the 2024 gas of the cogeneration units at GSA (7.6 million therms) and the Capitol (7.4). These overlap the EPA figures: do not add them.
- *Fix:* add a "federal plants" line of about 37 million therms (M, 2023). Unexplained falls to about 36 million, 25% of sales. Source links are below.

**3. Apartment gas is claimed twice between the workbooks.** *Calibration B64, B66; Checks A49; Assumptions B12.*
- S2 holds 57 million therms and treats all of it as residential. S1 gives group-metered apartments 30 (2024) or 33 (2025), and the rest of residential sales to houses. Together they exceed 2024 residential sales by about 27 million.
- Benchmarked apartments alone measure 37.9 million, more than Washington Gas's whole group-metered class (34.6 in a normal year). So some apartment gas is billed in another class: individually metered or commercial. The data here cannot say which.
- *Fix:* settle one apartment figure for both files. State in S2 that up to 27 million of its unexplained gas may be apartment gas on commercial accounts.

**4. The federal figure uses the wrong comparator and no usable range.** *Assumptions B30; Inputs row 205; 3_Unmeasured rows 42-45; Results F33.*
- The survey tables the builder downloaded have a **Federal** row: 13.9 kWh and 81.6 kBtu/sq ft. S2 borrows an office line and lands on 12.2 and 51.9. The survey mean gives about 1,310 GWh, not 1,144. Its quartiles (7.6 to 21.4 kWh/sq ft) give 700 to 2,000.
- There is no cell for federal intensity. Changing the library or survey value has almost no effect, because 98% of the area takes the regression.
- *Fix:* add a federal intensity input (13.9, with 7.6 to 21.4) and show the range on Results.
- The area is usable: I find 85 million sq ft as recorded. The rest of the 94 is mostly 11 million imputed from assessed value. Sixteen large lots (12 million) are round thousands.

**5. The size test shown is not a test of the method used, and the range is too narrow.** *Checks row 22; Assumptions A53; Results D82:F82.*
- Under 25,000 sq ft, S2 uses the middle of regression, type average and library, not the regression. I tested that rule on the same 89 buildings: **-15%** (95% range -24% to +3%). The regression alone is -16%, but its range is -33% to +23%.
- 61 to 63 of the 89 are District-owned, 11 are apartments, and none is under 10,000 sq ft. The test says little about shops or walk-ups.
- "166 million sq ft untested" is two problems: 94 million federal, almost all large, and 72 million under 25,000 sq ft (892 GWh). The -16% applies only to the second.
- *Fix:* report the middle-of-three result. Show the small-building 892 GWh as about 865 to 1,175. For all U, about 1,650 to 2,650 GWh is a fairer range than the 1,719 to 2,209 shown (which is also before calibration). Both are my judgment.

**6. S2 counts too many flats, and the check cannot catch it.** *Calibration B14:B15; Checks row 25.*
- S2 has 266,000 flats. The Census, as used in S1, has 219,500 in buildings of 5+ units, and 258,000 even with 2-4 unit buildings. The check compares against all 376,000 homes, houses included, so it passes regardless.
- The error is hidden because 4,662 kWh is a master-metered figure. S1's individually metered flats average about 5,800. Too many flats times too little use gives nearly the right total. **Changing either one alone breaks it:** 5,800 alone moves the factor to 1.20.
- Apartment floor area may be overstated too. 94 apartment lots of 50,000+ sq ft (21 million) are on no 2022-2024 benchmarking list under their own lot number.
- *Fix:* compare with 219,500, change both inputs together, and review those lots.

**7. The apartment gas rule is published, not inferred.** *Assumptions F12; README B14 item 2; also S1.* The EIA-176 instructions list "Master-metered apartments" and "Multi-family dwellings, individually metered" as **Residential**, and universities, hospitals and government as Commercial. Cite them. What stays unknown is how Washington Gas applies the rule to mixed-use buildings.

**8. The steam placeholder looks too low.** *Assumptions B14; Calibration B74.* The GSA and Capitol plants burned about 3.3 trillion Btu of gas in 2023. After boiler losses and the electricity they made, roughly 2.3 is available as heat (my estimate, 80% efficiency). S2 has 1.05, including 0.35 measured. About 35 kBtu/sq ft would fit better than 12.5.

**9. Older records are flagged M, but not where people look.** *Results rows 15 and 87-152; README B7.* The 362 carried records are 628 GWh, 12% of the M layer. They are disclosed on Inputs row 60 and in the method note only. *Fix:* add an "of which 2022 or 2023" line to Results. Carrying them is sound for electricity (evidence below). Gas carried from 2022 (5.7 million therms) is probably about 9% high.

**10. Fitted lines read as passed checks.** *Checks rows 4, 6-11, 13, 15.* These are identities. "Closes by construction" is stated plainly on README, Calibration and the method note, but Checks shows PASS. *Fix:* label them "Identity" or "Fitted".

**11. The 8,344 GWh total is not itself tied to bills.** *Results D7.* Only the 7,302 GWh on commercial schedules is. The stock total moves from 8,034 to 8,700 as the use-per-flat judgment moves across its range. Say so beside the headline. Also, the factor scales whole apartment buildings while in-flat use is held fixed, so common areas are really multiplied by 1.23, not 1.10 (Calibration B26, C44).

**12. Size bands cannot be changed.** *3_Unmeasured columns O, Q, Y; Inputs block H.* The 25,000 threshold is text inside formulas and areas arrive already grouped. Editing a band label breaks the workbook (three checks fail, correctly). DC values are also typed into Checks C14, C23 and C25. *Fix:* state on README that new bands need step 2 rerun, and move those three values to Inputs.

**13. Smaller points.**
- *Checks E32, E33:* the note promises a flag outside survey quartiles "where noted". College (109 against an upper quartile of 74) and hospital (198 against 99) show PASS with no comment.
- *Inputs B7:* S2 uses 1,029 Btu per cubic foot; S1 uses 1,037.
- *Results:* electricity is grid only. S1 includes rooftop solar.
- The federal plants generated about 99 GWh in 2024 (EIA-923) that Pepco never billed.

## The 8,344 and the 6.7%

They measure different things and agree.

| GWh, 2024 | Before factor | After factor |
|---|---|---|
| Benchmarked (M) | 5,092 | 5,092 |
| Modelled (C and U, federal included) | 2,963 | 3,252 |
| **Stock, whole buildings** | **8,055** | **8,344** |
| Less in-flat use billed as homes | -1,242 | -1,242 |
| **Buildings on commercial schedules** | **6,814** | **7,102** |
| Water and utility plants | not included | 200 |
| Compared with 7,302 billed | 489 short (6.7%) | 0, by construction |

- **Factor:** applied only to C and U, as specification 2.3 requires. M is unchanged. One departure: 2.3 says to reconcile homes and non-residential as one sum until Pepco gives a split; S2 splits them with a judgment.
- **200 GWh:** supported. The four plant records sum to 197 to 212 GWh a year for 2018-2023. The largest has no 2024 record. Without this item the factor is 1.17.

## Combining S1 and S2

Both on 2024 (S1's year switch set to 2024). GWh and million therms.

| | Electricity | Gas |
|---|---|---|
| S2 stock | 8,344 | 130.0 |
| Less individually metered flats held in S2 | -999 | not separable |
| S1, less master-metered and group-metered | 2,332 | 76.3 |
| Less rooftop solar in S1 (not billed) | -124 | |
| **Buildings, counted once** | **9,553** | **206.3** |
| Water and utility plants | 200 | |
| Metro traction, lighting, signals, telecoms, temporary | 357 | |
| **Total** | **10,110** | **206.3** |
| **Billed sales, all sectors** | **10,110** | **252.6** |
| **Gap** | **0, by construction** | **-46 (18%)** |
| After the three federal plants (37, 2023) | | -9 (4%) |

- **Electricity closes because both workbooks are fitted.** A less circular test uses the simple rule: S2 whole buildings plus S1's 1-4 unit homes (1,336 GWh grid). That gives 9,948 GWh before S2's factor (-1.6%) and 10,237 after (+1.3%). It still relies on S1's split between houses and flats.
- **As delivered (S2 2024, S1 2025):** 10,144 GWh against 10,213 billed in 2025, -0.7%, all from the year mismatch. Adding the headline totals with no deductions gives 11,596, 14% too high.
- **The gas gap hides two errors that offset.** Residential is over by about 27; commercial is under by 74, or 36 after the plants. If the 27 is apartment gas on commercial accounts, 9 is left. That is a hypothesis.

**What a user must do:** set both files to one year; use one rule, not both; take rooftop solar out of S1; add plants and non-building schedules; carry gas as unresolved.

## Gas: Washington Gas classes against EIA

From FC1180-2025-G-258, 12 months to March 2024, normal weather, million therms. S1 uses the residential rows; S2 does not use the filing.

| Class | Therms |
|---|---|
| Residential | 87.2 |
| Group-metered apartments | 34.6 |
| Commercial and industrial, firm (with combined heat and power) | 84.3 |
| Interruptible | 39.8 |
| Special contract (36 bills a year, so probably 3 accounts) | 38.2 |

- Residential plus apartments is 121.8 against EIA's 105.8 for 2024. The other three are 162.4 against 146.8. Both EIA figures are 10-13% lower, as a mild year would give, so the class definitions fit.
- Special contracts nearly equal the three federal plants (37). The Architect of the Capitol had one in 2017 (FC1139 order). The other holders are not confirmed.
- Power generation is not the cause: EIA shows none in a separate electric power class, and counts commercial cogeneration as commercial.

**What the workbook should say:** "About half is burned in federal heating plants and a naval laboratory that heat or serve buildings outside the measured data. The rest is unresolved: apartments and mixed-use buildings on commercial accounts, military sites and restaurants are candidates. Do not spread it over the building types."

## The three things most likely to mislead

1. **The overlap note.** It reads as a recipe for adding S1 and S2 and contradicts S1.
2. **"Unexplained residual 0" and a column of PASS.** The match is solved for. A 24% share of the total has no usable evidence behind its intensity.
3. **Federal, 1,144 GWh, printed like the measured segments.** It is an office regression applied to 94 million sq ft, and it ranks third in the "ten largest" table.

## Reproduced

- **Mechanics.** 5,170 formulas, no errors, recalculated values identical to the saved ones. No typed results on calculation sheets; rank numbers on Results and one Python figure (Checks C23) are typed.
- **Changing cells.** Sixteen single edits; all but the CBECS value (correction 4) and the band label (correction 12) responded sensibly. Office coefficient +0.2: factor 1.004. Calibration off: 289 GWh residual and a flag. Federal line set to District government: 1,437 GWh, factor 0.95. Use per flat 3,500 and 6,000: 0.99 and 1.22.
- **Measured layer**, fresh download, own code: 2,841 records, 438.1 million sq ft, 5,099 GWh, 91.2 million therms, before the 15 small-cell records (7.1 GWh) are moved. That leaves 2,826, 437.7 and 5,092. Usable counts match in all seven years.
- **Segments.** The builder's step 2, rerun on my benchmarking download with its saved property files, matched every value in `aggregates.json`, so all 41 segments reproduce. My own grouping used EPA property types, so its counts are close, not equal.
- **Carried records.** 101 from 2022 and 264 from 2023, before small cells. Of these, 218 have no 2024 row at all (438 GWh). Buildings usable in both years used 1.4% more electricity in 2024 than in 2023, and 1.7% less than in 2022. For the 99 with some 2024 electricity, the two years agree within 0.1%. Name matching found about 3 GWh of possible duplicates.
- **Floor area.** 684.7 million sq ft in the assessor bridge and 706 in total, from the rerun. My own sum is 587 million of commercial records before filling 591 blank lots, plus 63 for condominiums. Coverage by exact lot: office 85%, hotel 89%, school 84%, apartments 68%, retail 30%, food service 0%.
- **Regression.** My least-squares fit has R2 0.41, vintage 0.116 and gas heat -0.160, against 0.411, 0.119 and -0.155. Bias at 25,000-50,000 sq ft is 0% by least squares and -2% by ridge (95% range -10% to +8%). The type average is +17%.
- **Survey intensities.** The ten CBECS activities match the EIA tables.
- **2025 lock.** The builder's 2025 file holds 5,587 records and 17 fields, none an energy value. Floor areas from it fill some blank lots, which the lock allows.

## Not reached

- GSA, Architect of the Capitol and Department of Energy sites are blocked here, so federal electricity stays unmeasured.
- Who holds the Washington Gas special contracts.
- EPA data for 2024. The plant figures are for 2023.
- Hand review of the 94 unlisted apartment lots and the 87 unmatched records.
- ComStock and ResStock intensities were rerun from saved files, not downloaded again.

## Sources added

- EPA greenhouse gas data, 2023: https://www.epa.gov/system/files/other-files/2024-10/2023_data_summary_spreadsheets.zip and https://www.epa.gov/system/files/other-files/2024-10/emissions_by_unit_and_fuel_type_c_d_aa.zip. Facility IDs 1000088, 1006733 and 1005679. Therms are worked out from natural gas methane (0.001 kg per million Btu, warming factor 25) and agree with the CO2 figures.
- EIA Form 923, 2024: https://www.eia.gov/electricity/data/eia923/archive/xls/f923_2024.zip. Plants 57788 and 63347.
- EIA-176 instructions: https://www.eia.gov/survey/form/eia_176/instructions.pdf, "How to Report Type of Consumer".
- Washington Gas FC1180-2025-G-258: link in S1, Sources, G1.

## Response

Workbook version 1.1, 28 December 2026. Cell references above are to version 1.0; the four numbered sheets are renamed `Step1_Measured` to `Step4_Stock_energy`, because names starting with a digit were saved without quotes and might not open cleanly in Excel. Three of the reconciliations flag (both small-building size trials, and the flat count), as do college and hospital intensity.

| No. | Applied | Note |
|---|---|---|
| 1 | With change | The director set a different rule from the check's "simplest" one: the billing class decides. S2 keeps whole-building figures and shows 875 GWh (690 to 1,356) as billed to residential accounts and counted in S1. Its class total is commercial schedules plus master-metered apartments, 7,545 GWh |
| 2 | As written | 37.1 million therms, from EPA emissions, read again. Unexplained gas falls from 73.6 to 36.5 million (24.8%). The cogeneration gas is noted, not added |
| 3 | As written | All apartment gas goes to S1's class by the EIA-176 definitions: 56.8 million in S2's estimate, against 35.7 that S1 can place in 2024. If the 21 million between them is on commercial accounts, the unexplained part falls to 15 |
| 4 | As written | 13.9 kWh/sq ft (7.6 to 21.4): 1,308 GWh before the factor, 715 to 2,013. Flagged U. Federal gas still uses the office line |
| 5 | With change | Middle-of-three rule: -15%, as the check found. My range is -29% to +2% (200 redraws), against -24% to +3%, and is the one used. Small buildings: 787 GWh, 772 to 1,116. All U: 1,487 to 3,129, wider than the check's 1,650 to 2,650, because both parts are taken at their low or high together |
| 6 | With change | Flat count and use per flat changed together, both from S1 (167,432 flats at 5,229 kWh in 2024). The flat check now compares with the Census and flags. The 94 lots had an automated look only: 39 (9.7 million sq ft) sit beside a listed record of similar size. No adjustment made |
| 7 | As written | |
| 8 | As written | 35 kBtu/sq ft, range 12.5 to 60.6 |
| 9 | As written | |
| 10 | As written | |
| 11 | As written | Said on `Results` and `README`. Common areas now move by 0.95 against a factor of 0.97 |
| 12 | As written | |
| 13 | As written | Heat content follows the EIA series in both files: 1,029 for 2024 |

The 8,344 and 6.7% table is on `Results`, beside the same steps for this version.
