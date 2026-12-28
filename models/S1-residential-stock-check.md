# Check: S1 residential stock workbook

**Checker:** independent, 2026-12-28. Workbook, method note and builder scripts unchanged. Scripts: `analysis/S-S1-check/`. "S2" is `models/S2-commercial-institutional-stock.xlsx` as it stood when copied for this check; it is unchecked and may since have changed.

## Verdict

**Sound with named corrections (17).** The arithmetic is clean and all 478 input values traced match their sources. City totals can be used. Do not use the split of gas between houses and apartments, the 2023 and 2024 options, or a sum of S1 and S2 until corrections 1 to 4 are made.

**The gas factor of 2.39 does not stand as a finding about apartments.** It is correct arithmetic, and the gas is real, but about half the flats that gas serves are probably missing from the denominator. See correction 2.

## Corrections, most serious first

**1. S1 and S2 give opposite instructions for the same flats.** *Results A115:G121, README B22:B23, Checks A49:C52, method note "Overlap with S2".*
- S1 says it owns individually metered flats and S2 must take them out. S2 (Checks, "At stake" line) says S2 owns flats in benchmarked buildings and "S1 must drop these flats". If both are followed, the individually metered part of S2's 804 GWh vanishes. If neither is, it counts twice.
- The 976 GWh includes about 84 GWh of rooftop solar. S2 holds grid electricity. The like-for-like figure is about 892 GWh.
- Gas does not close. S1 removes 33 million therms; S2 carries 57 million for apartments and treats it all as residential. S1 less 33 plus S2's 57 is 140 million against a control of 117: about 24 million too many.
- S1 is 2025 and S2 is 2024.
- *Fix:* one rule, in identical words in both files. Simplest: S2 owns all buildings of 5+ units, whole building; S1 carries only 1-4 unit homes into a combined total. Otherwise S1 keeps the flats and S2 deletes its own estimate of them (1,242 less 242 master-metered = 1,000 GWh, close to S1's figure). Add a grid-only line (Schedule R billed, 2,243 GWh). Settle apartment gas jointly before adding.

**2. The 5+ unit gas factor of 2.39 is a mismatch of counts, presented as a correction to use per home.** *Calibration G23, Results B16 and L40:L62, README B18, method note.*
- *What holds.* EIA residential gas does include group-metered apartments. The workbook's own bill regression, moved to normal weather, gives about 127 million therms. Washington Gas residential plus group-metered classes give 122; residential alone gives 87. This is not an EIA definition error.
- *What does not.* The factor divides whole-building gas (central boilers, hot water, common areas) by in-unit library gas for only 64,508 flats whose residents report gas heat. S2 finds 137 million sq ft of benchmarked apartments with gas or oil heat, about 135,000 flats at its 1,014 sq ft each. S2 probably overcounts flats (266,000 against the Census's 219,500), but scaling for that still leaves about 111,000.
- *Per flat.* S2's gas-heated apartments use about 274 therms a flat. The library, before calibration, has 181. That suggests a factor near 1.5, not 2.39. After calibration S1 shows 433 on average and 574 for S20, a 775 sq ft flat; S07, a post-1980 row house more than twice the size, shows 370.
- *Fix:* keep the control total; relabel the factor "unallocated central-plant gas, not use per flat". Show it as a separate block, or raise the count of gas-served flats. Withdraw "large buildings more than double". Mark the 5+ unit therms per dwelling "do not quote".
- *Tell a user:* "Apartment buildings burn about 34 million therms on this method, perhaps more. We do not know how many flats that serves. Do not size heat pumps from the per-flat figure."

**3. The houses' gas factor is too high, because the 1% assumption contradicts the workbook's own evidence.** *Assumptions B28; Calibration A120:H121.*
- Washington Gas has 135,615 residential heating accounts. The model has 103,426 gas-heated homes in 1-4 unit buildings. About 32,000 accounts are therefore probably flats in larger buildings. At 1% they would use 27 therms each.
- At the library's 181 to 220 therms a flat, the share is about 7 to 8%. At 7.5% the factors are **1.08 for 1-4 units** (not 1.16) and 2.78 for 5+.
- *Fix:* default 7.5%, range 1 to 15%. Print the houses' factor as 1.05 to 1.16.

**4. Solar for 2023 and 2024 is cut by 26% that was never in it.** *Assumptions B18 and F18; Inputs J19:J20; README B20.*
- EIA's residential solar series changes definition in January 2025. Through 2023 it holds on-site capacity only (0.014 MW virtual); in April and May 2024 about 2.7 MW is virtual. In January 2025, 45 MW of community solar enters, and the total goes from 117 to 178 MW in one month.
- The 74% on-site share is right for 2025 and wrong for earlier years. On-site solar rose about 26% in 2025 (167 to 211 GWh), not 71%.
- Corrected electricity factors: 2024 **0.83** (not 0.81), 2023 **0.83** (not 0.82). The bill regression then misses 2025 by about 64 GWh (2.4%) and **passes**.
- *Fix:* an on-site share by year (100%, about 98%, 74%). Rewrite README B20 and the note's "Bill regression" item. The earlier 0.80-0.83 range (specification 5.1) may carry the same error.

**5. The electric-heat share drives every factor, but has no input, range or warning.** *Rake D19:D22; Inputs B49:B51; missing from Assumptions.*

| Share of homes heated by electricity | Electricity factor | Gas factor: all / 1-4 / 5+ | Electric heating (GWh) |
|---|---|---|---|
| 51.5% (used, Census) | 0.86 | 1.36 / 1.16 / 2.39 | 497 |
| 44% (library) | 0.90 | 1.23 / 1.07 / 2.01 | 424 |
| 28% (all-electric schedule, a floor) | 1.00 | 1.05 / 0.95 / 1.46 | 279 |

   Specification 5.3(5) requires 41% and 44% and a 28% low case, with the range printed. *Fix:* add the share to Assumptions and print this table on Results.

**6. Reporting the calibration year does not return the calibrated total.** *Weather B7:C7, B11:C11.* Set Assumptions B24 to 2025 and Results shows 2,708 GWh and 119.0 million therms, not 2,695 and 116.8. Billing-lag degree days are compared with calendar ones. *Fix:* use one basis for both, and add a check that the same year returns the same total.

**7. Schedule R and MMA sales for 2023-2025 are flagged M but are partly assumed.** *Inputs C19:F21; Calibration D6:D7; Results D8.* They add back 30 kWh per customer-month. On that method, 2022 comes out 2.4% low for R and 5.9% high for MMA against the filed figures (DB2 gives 1-4% and 4-8%). The sum is sound: within 0.2% of EIA. *Fix:* flag the split C, and print the MMA factor as 0.86 to 0.91.

**8. Ranges are missing where the research has them.** *Results section A; section B, gas.* The headline has no low or high. Gas per dwelling has none, although Inputs S61:S101 holds the standard errors. *Fix:* add them. Suggested electricity factor: 0.83 to 0.90. Its floor of 0.79 is the no-solar case.

**9. Two figures with unread reuse terms are printed.** *Inputs B248:B249; repeated in Heat_Split B21:C21, with ratios in D21 and D23.* The builder's report is right. The cell note itself says "do not republish", and this repository is public. The note prints the derived 13%. Q5a already prints the same two figures, so that file needs the same decision. *Fix:* remove the cells and ratios until the terms are read.

**10. "35 checks pass" overstates the evidence.** *README B6; Checks B45.* 28 of the 39 cannot fail in normal use: identities, raking closure, extraction checks, fitted totals. Of the 11 that can, 4 fail. *Fix:* count the two groups apart. Tolerances in Checks E25 (50) and E36 (75) are typed, not the stated 2% and 3%.

**11. The home-count gap is real but overstated.** *Inputs D21; Units B23; README B17.*
- 4,521 uses an unchecked count. Pepco's monthly filing, graded A in the atlas, gives 323,828 customers, so the gap is **3,958** (1.1%).
- The Census figure is an estimate, not a count, and the 2025 survey total is controlled to it, so the two are not independent.
- Pepco's substation report shows only 310,487 residential customers. Its own counts differ by more than the gap.
- I can neither explain nor refute the remainder. Candidates: accounts that are not homes, extra bills when tenants change, or a lagging Census estimate.
- The master-metered count is correctly 51,736 for 2025; 54,416 is 2018.
- *Fix:* use the A-grade count and say "within the error of both sources".

**12. README B19 says Method 2 tests whether electric heat is overstated. It does not.** Method 2 *raises* electric heating from 497 to 529 GWh. The bills and the supplier-site averages point in opposite directions. *Fix:* say so.

**13. Flags.** Results D9 (includes estimated solar) and F118, gas (inferred split) are marked C: use U. Inputs J14:J21 (solar) falls under a row flag of M: use U. Results D6 (a Census estimate) and Inputs E144:E149 (weather-adjusted by the company) are marked M: say so beside the flag. Results E9 should say 211 GWh is near an upper bound, as the residential-gap check does.

**14. Factor limits.** *Assumptions F29:F30* say 0.80-1.25 was "set by the brief". The common brief has no such limit; specification 5.3(3) says 0.5-2.0. *Fix:* cite the true source. 2.39 fails both.

**15. Judgments outside Assumptions.** Vacant homes are given the age and fuel mix of occupied ones (Rake rows 13-22). Vacant-home use ratios sit on Inputs row 112. All solar goes to Schedule R and is spread over flats as well as houses (Calibration B9). A user cannot change vacancy at all. *Fix:* list each as J, and add a vacancy input.

**16. Typed text goes stale.** README B17:B20, Assumptions F7 and Calibration H32:H38 quote 2025 results as fixed text. Calibration B12 (10,213.4) is typed on a calculation sheet.

**17. Another city cannot fill it from the Community block alone.** *Inputs rows 4-10; README B28:B34.* The block is six labels that drive nothing. The data blocks can be overtyped, but the 41 segments and eight wards are fixed, and `prep_inputs.py` has DC filters written in. *Fix:* say the scripts must be edited and rerun, and list the filters.

## Method questions

| Step | Finding |
|---|---|
| Solar added back | Right for a stock model: the library is before solar, bills are after. Subtract it for grid load. 211 GWh is supported for 2025 (EIA 285 x 74% on site), as an estimate near the upper bound |
| Electricity 0.86 against 0.90 | Consistent. 0.90 is on the library's own count, before solar. The bridge (0.90, 0.77, 0.84, 0.86) recomputes |
| Gas 1.36 against 1.15 | Consistent. The like-for-like step gives 1.12; the lower gas-heat share adds the rest |
| Degree days | Recomputed exactly. Proportional scaling is acceptable for annual totals. See correction 6 |
| 241 GWh removal | Right |

## What I reproduced

- **Mechanics.** LibreOffice recalculation: 6,356 formulas, no errors, no circular or broken references. No results are typed. Rebuilding from the scripts gives the same workbook (8 cells differ in formula spelling only).
- **Inputs.** 478 values, 0 mismatches: Census survey (82) and housing estimates (6), Pepco class table (32), EIA (27), Washington Gas (12), master-metered accounts (6), degree days (210), ResStock (47: six segments and totals), wards (56). Census, EIA, NOAA, ResStock and the gas filing were fetched again.
- **Sensitivity.** 26 one-at-a-time runs. All moved the right way. Totals stay fixed because they are fitted; splits and factors move. Examples: solar off, 0.79 and one more check fails; heat pump share 55%, electric heating 497 to 472 GWh; 20,000 fewer occupied flats, electricity factor 0.89; heating slope 1.2, gas factor 1.38; master-metered electric share 40%, MMA factor 0.83.
- **Rules.** No building, account or address rows. The smallest published segment rests on 5 simulated homes, as the README says. Units and years are in headers.

## Three things most likely to mislead a consultant

1. **Therms per flat** in the stock table (Results L40:L62): roughly twice what gas-heated flats appear to use.
2. **"The totals match" and "35 checks pass"**: the match is fitted, and most checks cannot fail.
3. **The overlap table**: it looks like a finished recipe for adding S2, and is not.

Otherwise it can be used cold: the README is short, yellow cells are clear, and the trail from input to result can be followed.

## Not reached

- The other 35 ResStock segments (same code as the six traced), the 2009-2022 all-electric rows, the 2018 solar value, and the monthly rows on Inputs beyond their annual sums.
- Benchmarking totals on Inputs block N were not downloaded again. S2's figures were read, not checked, so 135,000 flats and 274 therms are indicative.
- How Washington Gas reports to EIA, and whether Pepco's sales are fully net of solar exports. Both need the utilities.
- Behaviour in Excel itself; only LibreOffice was run.

## Response

Workbook version 1.1, 28 December 2026. Cell references above are to version 1.0. Three of 13 tests still show a gap: the strict home count, the all-homes gas factor, and apartment gas that cannot be placed in counted flats.

| No. | Applied | Note |
|---|---|---|
| 1 | With change | The director set a different rule from the check's "simplest" one: the billing class decides. S1 keeps individually metered flats; S2 shows them (875 GWh in 2024; 892 in 2025, as the check found) and leaves them out of its class total. Pepco files the master-metered schedule as residential, so the rule names it as an exception and S2 counts it. `Combine` puts both on 2024 |
| 2 | As written | Shown as a separate block of 17.9 million therms. Indicative factor 1.5 (1.0 to 2.0), flagged U. The ratio is now 2.76, because correction 3 moves gas into larger buildings; it is labelled "not use per flat" |
| 3 | As written | Default 7.5%, range 1 to 15%. Houses' factor 1.07, against the check's 1.08, because gas heat content is now EIA's 2025 value (1,030, not 1,037). Printed range 0.99 to 1.15 |
| 4 | As written | 100%, 98% and 74% by year. Factors 0.83, 0.83, 0.86. The regression misses by 65 GWh and passes |
| 5 | As written | Input on `Assumptions`; four cases recalculated live on the new sheet `Heat_Cases` and printed on `Results`, part I. 41% added |
| 6 | As written | Calendar degree days on both sides, with a check |
| 7 | As written | Split flagged C; master-metered factor 0.86 to 0.91 |
| 8 | As written | Ranges on the headline and on gas per dwelling. The segment ranges are sampling error of the library only |
| 9 | Not applied as worded | The principal's standing decision is to publish these figures. Values and ratios stay; the cells are labelled "source reuse terms unread" |
| 10 | As written | Tests counted apart from identities and fitted totals. Tolerances are formulas |
| 11 | As written | 323,828 customers; gap 3,958; "within the error of both sources" |
| 12 | As written | |
| 13 | As written | |
| 14 | As written | 0.5 to 2.0 cited to the specification; 0.80 to 1.25 kept as this workbook's own, tighter, limit |
| 15 | As written | Two vacancy inputs and one for solar on flats added. The age and fuel mix of vacant homes is listed as J but has no input |
| 16 | As written | README figures are live. A few notes on Calibration still quote the earlier check, and say so |
| 17 | As written | |
