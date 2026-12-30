# S1 method note: DC residential building stock

**Status:** version 1.2, 30 December 2026. It adds Path B, the national library path. Path A is version 1.1, revised after an independent check (17 corrections, see `S1-residential-stock-check.md`); its results are unchanged. Neither that revision nor Path B has been checked by a second person. Workbook: `models/S1-residential-stock.xlsx`. Scripts: `analysis/S-S1/` and `analysis/S-combine/`.

## Answer
In 2025 DC had 371,606 homes. Residential accounts bought 2,243 GWh of electricity from Pepco, used an estimated 211 GWh of rooftop solar, and burned 116 million therms of gas. **The totals match the bills because they are fitted.** The 51,736 homes behind master meters are listed as a memo; their 241 GWh is counted in S2.

Library electricity per home is cut by about 14%. The electricity factor is 0.86, and it moves to 1.00 if fewer homes heat with electricity than the survey says.

Everything down to "Path B" describes Path A, which uses DC's own utility records and is the default.

## Method
1. **Count.** Census housing estimate for July 2025. Library samples are scaled to 2025 Census survey totals for building type, size by age, and heating fuel. Master-metered homes are then allocated by account size.
2. **Use per home.** ResStock averages for 41 segments, with vacant homes at library vacancy ratios. Unvalidated.
3. **Weather.** Heating and cooling move in proportion to degree days, from 2018 to 2025, and then to a normal year (1991-2020).
4. **Calibration.** Electricity is scaled to Schedule R, with on-site solar added back. Gas is scaled to EIA residential sales, split by Washington Gas class shares between 1-4 unit and larger buildings.

## Factors
| | 2025 | 2024 | 2023 |
|---|---|---|---|
| Electricity, all homes | 0.86 | 0.83 | 0.83 |
| Gas, all homes | 1.35 (at limit) | 1.42 | 1.44 |
| Gas, 1-4 unit buildings | 1.07 (0.99 to 1.15) | 1.14 | 1.16 |
| Gas, flats in 5+ unit buildings | about 1.5, indicative only | | |

| Homes heated by electricity | Electricity factor | Gas factor, all | Gas factor, 1-4 units |
|---|---|---|---|
| 51.5% (Census, used) | 0.86 | 1.35 | 1.07 |
| 44% (library) | 0.90 | 1.23 | 0.99 |
| 41% (Brattle) | 0.92 | 1.18 | 0.96 |
| 28% (all-electric schedule, a floor) | 1.00 | 1.05 | 0.88 |

## Apartment gas
Buildings of five or more units burn about 39 million therms on this method. The flats that report gas heat explain about 21 million at a believable use per flat. The other 18 million is real gas, shown as a separate block, because we do not know how many flats it serves. Version 1.0 divided all of it by the flats that report gas heat and printed 2.39 as a factor on use per home. That is withdrawn. **Do not size heat pumps from the per-flat figure.**

## What moves the answer (2025)
| Change | Result |
|---|---|
| No solar added back | Electricity factor 0.79, at limit |
| Separate heating, cooling and base factors | Total unchanged; electric heating 475 to 497 GWh, cooling 533 to 502 |
| Heat pump share of electric heat 30% or 55% | Electric heating 494 or 451 GWh |
| Residential-class gas in 5+ unit buildings 1% or 15% (default 7.5%) | Gas factor for 1-4 units 1.15 or 0.99 |
| Normal weather | 2,477 GWh and 120 million therms |

## What does not hold (3 of 13 tests; 33 further rows are identities or fitted)
- **Home count.** Pepco billed 375,564 homes, 3,958 (1.1%) more than the Census estimate. That is within the error of both sources. It passes for 2023 and 2024.
- **Gas factor, all homes:** at this workbook's own limit of 1.25. The specification allows up to 2.0. Fewer homes report gas heat (45%) than the library holds (54%).
- **Apartment gas** cannot all be placed in counted flats (above).

The bill regression now passes (65 GWh short, 81 allowed). It failed in version 1.0 because 2023 and 2024 solar was cut by 26% that EIA's series never held; community solar enters it in January 2025.

## Path B: the national library, scored in DC
Set the path to B on `Assumptions`. `Results` then uses only files any US community can get: ResStock use per home, Census counts, and one factor per fuel to EIA sales. One DC input remains, the master-metered count, which applies the overlap rule with S2.

**Answer.** Path B is good enough for electricity totals, months and apartments. It is not good enough for gas in a city of apartment buildings. Over all six tests it does not beat a scaled RECS average.

**The library.** ResStock 2025 release 1, DC baseline: 1,259 models, 254 homes each, 319,665 homes. The smallest areas published are five PUMAs (208 to 350 models), too few for the 41 segments, so DC is used whole. The homes are those of 2015-2019 (Census) with equipment mainly from RECS 2020. The weather is actual 2018, from Reagan National, DC's own station.

**Factors.** 2025: electricity 0.86, gas 1.35. 2018: 0.89 and 1.39. 2024: 0.82 and 1.42. Unscaled, the library reads 12% to 21% high on electricity and 28% to 32% low on gas.

| Test (plus means too high) | Unscaled | Scaled to EIA | RECS regional | RECS, scaled | Citywide average |
|---|---|---|---|---|---|
| a. Pepco bills, no electric heat, 2018 | +3% | -8% | +13% | +12% | +12% |
| a. Pepco bills, all-electric rate, 2018 | +34% | +19% | +10% | +9% | +11% |
| b. Master-metered apartments, 2018 | +20% | +7% | +43% | +42% | +70% |
| c. Benchmarked apartments, energy per sq ft, 2024 | -49% | -51% | -36% | -33% | +19% |
| d. Median customer, 2017-18 | -2% | -12% | +9% | +8% | +22% |
| e. Gas per heating account, normal weather | -3% | +37% | -32% | +13% | +10% |
| f. Months of 2018, average miss | 13% | 5% | 11% | 11% | 15% |
| **Average size of error, six tests** | **18%** | **21%** | **24%** | **20%** | **25%** |
| Electricity tests only (a, b, d, f) | 13% | 9% | 18% | 18% | 30% |

- **Against the rivals.** Scaled ResStock beats the citywide average and RECS as published. It is level with RECS scaled the same way (21% against 20%), and that order turns over if the weather adjustment is switched off. On the four electricity tests it is clearly ahead. That split was made after seeing the results, so treat it as a finding to test elsewhere.
- **Scaling helps electricity and hurts gas.** Gas burned in shared apartment boilers is in EIA's residential total, but few of those flats report gas heat. One factor spreads that gas over houses.
- **Test (c) is mostly a heating-share error.** Benchmarked buildings with gas or oil heat hold 78% of apartment floor area; about 29% of flats report gas heat. Common-area electricity (600 kWh a flat) and the net-to-gross share (0.75) are assumptions.
- **Repeats.** In 2022, (a) gives -10% and +4%, and (f) 4%. In 2024, (b) gives +14%.

**Weather and stock year.** The library is moved to each year by degree days, heating and cooling only. Against 2018, heating degree days were 5% lower in 2022 and 22% lower in 2024; cooling degree days were 13% and 1% lower. The adjustment moves the 2022 bill tests by 5 to 7 points, (b) in 2024 by 5, (c) by 3, (e) by 1, and the 2022 months by 7. Not corrected: use per home in buildings built since 2019, the heat pump split, appliances, electric cars and home working. The factor absorbs them. The 2018 home count predates the 2020 Census and is probably about 6% low; raising it would cut the 2018 electricity factor to 0.84.

**Without the master-metering data.** In 2018, 303 GWh for 54,416 homes was filed as residential but those homes were not in the customer count (2024: 242 GWh, 51,932 homes). A user who divides EIA sales by EIA customers sets use per home 20% too high in 2018, 16% in 2024. The rule: scale total to total, never per customer. If EIA customers are below 95% of Census homes, ask the utility how master-metered apartments are filed. If the answer is "commercial", change the switch on `Assumptions`.

**Error bands for other communities** (judgment, one city tested; flag U)

| Quantity | Method may read |
|---|---|
| City electricity, unscaled | 5% to 25% high |
| City electricity, scaled | 5% low to 5% high (fitted, not tested) |
| Electricity per home, flats in 5+ units | 30% low to 15% high |
| Electricity per home, houses | 25% either way; no DC evidence |
| No electric heat / electric heat | 15% low to 5% high / 5% low to 25% high |
| Electric heating, cooling, city totals | 25% either way |
| Other electric uses together | 20% either way |
| Any one month | 15% either way |
| Gas per gas-heated house, unscaled / scaled | 20% low to 15% high / 10% low to 40% high |
| Gas in apartment buildings | 40% to 75% low: do not use |

DC is not typical. Flats in 5+ unit buildings are 59% of homes, 14% of homes are behind master meters, and 21% are row houses. A suburb of detached houses is almost untested here.

**Not available.** No 2021-22 distribution of residential use was found; test (d) uses the 2017-18 filing. The 2015-2019 Census table on heating fuel (B25040) was refused by the server, so library fuel shares are compared with 2025 only. No 2025 benchmarking energy record was opened.

## Judgments to challenge first
- The share of homes heated by electricity. No DC meter data settles it.
- Which homes are master-metered, by age and heating fuel. No DC table was found.
- How Washington Gas files mixed-use apartment buildings with EIA. The federal definitions class apartments as residential.

## Overlap with S2
Rule: `analysis/S-combine/rule.txt`, printed in both workbooks. **The billing class decides.** For 2024, S2's whole-building figures contain 875 GWh (690 to 1,356) billed to individually metered flats, and 56.8 million therms (35.7 to 56.8). Both are counted here, not in S2.

The `Combine` sheet adds both workbooks on 2024: 10,110 GWh counted against 10,110 billed, closed by construction; 216 million therms against 253 billed, 36 short. Without S2's fitted factor, electricity is 1.0% high.

## Access
`api.census.gov` now requires a key and QuickFacts did not answer. The same tables came from `www2.census.gov`. 2025 benchmarking energy records were not used, because they are locked for testing. Two supplier-site averages on `Inputs` are labelled "source reuse terms unread".

## Rebuild
`sh analysis/S-combine/rebuild.sh EIA_DIR WORK`, then `analysis/S-S1/verify_workbook.py` and `verify_pathB.py`, which recompute both paths outside the workbook. `inputs.json` and `pathB_inputs.json` (from `prep_pathB.py`) hold the prepared inputs. The delivered file is the LibreOffice-recalculated copy; it has not been opened in Excel.
