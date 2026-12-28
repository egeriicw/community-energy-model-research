# S1 method note: DC residential building stock

**Status:** version 1.1, 28 December 2026. Revised after an independent check (17 corrections, see `S1-residential-stock-check.md`). The revision has not been checked. Workbook: `models/S1-residential-stock.xlsx`. Scripts: `analysis/S-S1/` and `analysis/S-combine/`.

## Answer
In 2025 DC had 371,606 homes. Residential accounts bought 2,243 GWh of electricity from Pepco, used an estimated 211 GWh of rooftop solar, and burned 116 million therms of gas. **The totals match the bills because they are fitted.** The 51,736 homes behind master meters are listed as a memo; their 241 GWh is counted in S2.

Library electricity per home is cut by about 14%. The electricity factor is 0.86, and it moves to 1.00 if fewer homes heat with electricity than the survey says.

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
`sh analysis/S-combine/rebuild.sh EIA_DIR WORK`, then `analysis/S-S1/verify_workbook.py`. `inputs.json` holds the prepared inputs. The delivered file is the LibreOffice-recalculated copy; it has not been opened in Excel.
