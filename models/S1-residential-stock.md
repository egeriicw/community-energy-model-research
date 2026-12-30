# S1 method note: DC residential building stock

**Status:** version 1.3, 30 December 2026. Path B is corrected after an independent check (13 corrections, see `pathB-check.md`; the response is at its end). These corrections have not themselves been checked. Path A is unchanged from versions 1.1 and 1.2. Workbook: `models/S1-residential-stock.xlsx`. Scripts: `analysis/S-S1/` and `analysis/S-combine/`.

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

## What does not hold (Path A: 3 of 17 tests; 33 further rows are identities or fitted)
- **Home count.** Pepco billed 375,564 homes, 3,958 (1.1%) more than the Census estimate. That is within the error of both sources. It passes for 2023 and 2024.
- **Gas factor, all homes:** at this workbook's own limit of 1.25. The specification allows up to 2.0. Fewer homes report gas heat (45%) than the library holds (54%).
- **Apartment gas** cannot all be placed in counted flats (above).

The bill regression now passes (65 GWh short, 81 allowed). It failed in version 1.0 because 2023 and 2024 solar was cut by 26% that EIA's series never held; community solar enters it in January 2025.

## Path B: the national library, scored in DC
Set the path to B on `Assumptions`. `Results` and `Combine` then use only files any US community can get: ResStock use per home, Census counts, and EIA sales. Electricity takes one factor. Gas in houses stays at library use, and the rest of residential gas is shown as apartment gas not placed (30 million therms in 2025). Two DC inputs remain: the master-metered count and sales, and the overlap line with S2.

**Answer.** Scaled to utility sales, ResStock missed six DC tests by 20% on average, against 20% unscaled and 19% for a scaled regional survey average, so the tests show no clear winner. (The check's figures, on version 1.2, were 21%, 18% and 20%; corrections 6 and 9 moved them.) The free 221-home DC survey sample did better on the five tests it can take: 14%, against 22% unscaled and 23% scaled.

- **Good for:** a starting stock where nothing is measured; the structure of segments; a first split into end uses, which no DC data tests (U).
- **Not good for:** apartment gas (do not use); other gas (order of magnitude only); use per house (untested); sizing equipment or savings; any claim of accuracy in another city.

**The library.** ResStock 2025 release 1, DC baseline: 1,259 models, 254 homes each, 319,665 homes. The smallest areas published are five PUMAs (208 to 350 models), too few for the 41 segments, so DC is used whole. The homes are those of 2015-2019 (Census) with equipment mainly from RECS 2020. The weather is actual 2018, from Reagan National, DC's own station.

**Factors.** Electricity: 0.89 (2018), 0.82 (2024), 0.86 (2025). Gas: 1.39, 1.42, 1.35, shown but not applied to houses. Unscaled, the library reads 12% to 21% high on electricity and 28% to 32% low on gas.

| Test (plus means too high) | Unscaled | Scaled to EIA | RECS regional | RECS, scaled | Citywide average | RECS DC sample |
|---|---|---|---|---|---|---|
| a. Pepco bills, not on the all-electric rate, 2018 | +12% | 0% | +12% | +12% | +12% | -4% |
| a. Pepco bills, all-electric rate, 2018 | +34% | +19% | +10% | +9% | +11% | -6% |
| b. Master-metered apartments, 2018 | +20% | +7% | +43% | +42% | +70% | +4% |
| c. Benchmarked apartments, energy per sq ft, 2024 | -49% | -51% | -36% | -33% | +19% | -45% |
| d. First 400 kWh of each month, whole class, 2022 | +13% | +9% | +6% | +4% | +24% | +2% |
| e. Gas per heating account, normal weather | -3% | +37% | -32% | +13% | +10% | -12% |
| f. Months of 2018, average miss | 13% | 5% | 11% | 11% | 15% | not taken |
| **Average size of error, six tests** | **20%** | **20%** | **23%** | **19%** | **25%** | |
| Tests a to e only | 22% | 23% | 26% | 21% | 27% | **14%** |

- **The ranking is fragile.** With no weather adjustment, scaled ResStock averages 16% and passes scaled RECS (19%). Over every set of three to six tests, scaled ResStock is best in 14, scaled RECS in 13, unscaled ResStock in 11 and the citywide average in 4 (DC sample left out).
- **Test (a)** now holds the same share of electrically heated homes on both sides: 28% of customers on the ordinary rate must heat with electricity.
- **Test (b)** leaves out common areas. With 600 kWh a flat added, the scaled result moves from +7% to +17%.
- **Test (c) is a definition mismatch, not a library error.** It depends on two placeholders: the common-area allowance (300 to 1,500 kWh) and the net-to-gross ratio (0.70 to 0.85). Across them the unscaled result runs from -54% to -36%. By fuel: electricity -15%, gas -72%. The gas gap is real: central boilers.
- **Test (d)** uses the whole-class table for 2021-22 (`billing_determinants_blocks_rad_2021_2022.csv`). The 2017-18 median (-2%, -12%) is a memo.
- **Test (e): why gas in houses is not scaled.** Do not apply the residential gas factor to houses where gas customers are well below the number of gas-heated homes. Show the shortfall as apartment gas not placed. With group-metered gas taken out first, the scaled error falls from +37% to +10%.
- **Repeats.** In 2022, (a) gives -1% and +4% scaled, and (f) 4%. In 2024, (b) gives +14%.

**Weather and stock year.** The library is moved to each year by degree days, heating and cooling only. Not corrected: use per home in buildings built since 2019, the heat pump split, appliances, electric cars and home working. The factor absorbs them. The 2018 home count predates the 2020 Census and is probably about 6% low; raising it would cut the 2018 electricity factor to 0.84.

**Without the master-metering data.** A user who divides EIA sales by EIA customers sets use per home 20% too high in 2018, 16% in 2024. The rule: scale total to total, never per customer. If EIA customers are below 95% of Census homes, ask the utility how master-metered apartments are filed.

**Error bands for other communities** (`PathB_Bands`). From one city (Washington, DC); not validated elsewhere. One rule for both workbooks: the largest like-for-like DC miss in any year from 2018 to 2024, scaled or not, as a ratio, to the power 1.5, rounded up to 0.05, never below 1.15.

| Quantity | Divide and multiply by |
|---|---|
| City electricity, unscaled | 1.35 |
| City electricity, scaled | no band: it is fitted |
| Per home: flats in 5+ units | 1.70 |
| Per home: not on an all-electric rate / electric heat | 1.30 / 1.55 |
| First 400 kWh of each month / any one month | 1.20 / 1.50 |
| Per home: houses; any end use | 1.70, untested |
| Gas per gas-heated house, unscaled | 1.25 (1.15 by the rule on one test; the wider judgment is kept): order of magnitude only |
| Gas in apartment buildings | do not use |

In the one city where we could check, this method missed by up to the amount shown, and we have widened that by half again. The true figure is probably between the estimate divided by the band and multiplied by it. One city cannot prove the band holds in yours.

**To validate elsewhere.** Unverified leads from the check, which could not open the data sites; confirm the fields first. Links are in `pathB-check.md`.

- New York City: monthly utility use by ZIP code, 2016 to 2021, which could test houses; Local Law 84 records for apartment buildings over 25,000 sq ft.
- Seattle: records for 2015 to 2024 over 20,000 sq ft, one city-owned utility. Its territory is larger than the city.
- Los Angeles: records over 20,000 sq ft, one city-owned utility. Utility figures not confirmed.

**Path B tests with a gap:** EIA customers are 87% of homes; gas factor at limit; unscaled city electricity up to 21% high; scaled and unscaled ResStock each 1 point worse than scaled RECS; scaled ResStock 9 points worse than the DC sample.

DC is not typical. Flats in 5+ unit buildings are 59% of homes, 14% of homes are behind master meters, and 21% are row houses. No 2025 benchmarking energy record was opened.

## Judgments to challenge first
- The share of homes heated by electricity. No DC meter data settles it.
- Which homes are master-metered, by age and heating fuel. No DC table was found.
- How Washington Gas files mixed-use apartment buildings with EIA. The federal definitions class apartments as residential.

## Overlap with S2
Rule: `analysis/S-combine/rule.txt`, printed in both workbooks. **The billing class decides.** For 2024, S2's whole-building figures contain 875 GWh (690 to 1,356) billed to individually metered flats, and 56.8 million therms (35.7 to 56.8). Both are counted here, not in S2.

The `Combine` sheet adds both workbooks on 2024: 10,110 GWh counted against 10,110 billed, closed by construction; 216 million therms against 253 billed, 36 short. Without S2's fitted factor, electricity is 1.0% high. The sheet follows the path switch: on Path B it shows 10,143 GWh against 10,143 billed, with 1,270 GWh not placed, and 192 million therms against 253. `Checks` tests that S2's sheet shows the same totals; set the switch to the same path in both workbooks.

## Access
`api.census.gov` now requires a key and QuickFacts did not answer. The same tables came from `www2.census.gov`. 2025 benchmarking energy records were not used, because they are locked for testing. Two supplier-site averages on `Inputs` are labelled "source reuse terms unread".

## Rebuild
Each workbook is built and recalculated with the switch on A and on B, because each holds the other's totals for both states. `sh analysis/S-combine/rebuild.sh EIA_DIR WORK`, then `analysis/S-S1/verify_workbook.py` and `verify_pathB.py`, which recompute both paths outside the workbook. `inputs.json` and `pathB_inputs.json` (from `prep_pathB.py`) hold the prepared inputs. The delivered file is the LibreOffice-recalculated copy; it has not been opened in Excel.
