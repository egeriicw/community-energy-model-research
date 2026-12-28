# S1 method note: DC residential building stock

**Status:** version 1.0, 2026-12-28. Not independently checked. Workbook: `models/S1-residential-stock.xlsx`. Scripts: `analysis/S-S1/`.

## Answer
In 2025 DC had 371,606 homes. They used about 2,695 GWh of electricity (2,484 billed by Pepco, plus an estimated 211 of rooftop solar) and 117 million therms of gas. **The totals match the bills because they are fitted.** The library needs a cut of about 14% in electricity per home and an increase of about 36% in gas. The gas gap sits mostly in buildings of five or more units.

## Method
1. **Count.** Census housing estimate for July 2025. Library samples are scaled to 2025 Census survey totals for building type, size by age, and heating fuel. Pepco's 51,736 master-metered homes are then allocated by account size.
2. **Use per home.** ResStock averages for 41 segments, with vacant homes at library vacancy ratios. Unvalidated.
3. **Weather.** Heating and cooling move in proportion to degree days, from 2018 to 2025, and then to a normal year (1991-2020).
4. **Calibration.** Electricity is scaled separately to Schedule R (with on-site solar added back) and Schedule MMA. Gas is scaled to EIA residential sales, split by Washington Gas class shares between 1-4 unit and 5+ unit buildings.

## Factors
| | 2025 | 2024 | 2023 |
|---|---|---|---|
| Electricity, all homes | 0.86 | 0.81 | 0.82 |
| Gas, all homes | 1.36 (at limit) | 1.43 | 1.45 |
| Gas, 1-4 units | 1.16 | 1.23 | 1.25 |
| Gas, 5+ units | 2.39 (at limit) | 2.34 | 2.36 |

The electricity steps reproduce the earlier check: 0.90 on the library's own count, 0.77 after raising the count (earlier 0.76), 0.84 after adding solar (earlier 0.80-0.83). Re-mixing homes to the 2025 survey gives 0.86.
The earlier gas factor of about 1.15 assumed gas-heated homes grew like all homes. The same step here gives 1.12. The 2025 survey puts gas heat at 45% of homes, against 54% in the library, which raises it to 1.36.

## What moves the answer (2025)
| Change | Result |
|---|---|
| No solar added back | Electricity factor 0.79, at limit |
| All EIA solar counted as on site | Electricity factor 0.88 |
| Separate heating, cooling and base factors | Total unchanged; heating 497 to 529 GWh, cooling 578 to 548 |
| Heat pump share of electric heat 30% or 55% | Electric heating 517 or 472 GWh |
| 10% of residential-class gas in 5+ unit buildings (default 1%) | Gas factors 1.05 and 2.92 |
| Normal weather | 2,733 GWh and 123 million therms |

## What does not hold (4 of 39 checks)
- **Home count.** Pepco billed 376,127 homes, 4,521 more than the Census counts, even if every vacant home held an account. The gap is 1.2%, inside the specification's 5% test. The strict test passes for 2020-2024.
- **Bill regression.** Three years of monthly bills predict 89 GWh (3.3%) less than the 2025 total, just over the 3% allowed. EIA's solar estimate, up 71% in 2025, may be part of the cause.
- **Gas factors**, all homes and 5+ units: at limit.

## Judgments to challenge first
- EIA residential gas includes group-metered apartments. Inferred: EIA's figure exceeds Washington Gas's residential classes alone. Benchmarked apartment buildings report 34.2 million therms, close to the 34.6 million in the group-metered class.
- Which homes are master-metered, by age and heating fuel. No DC table was found.
- Electric heat. The model puts electric-heated homes 24% above others; Pepco's supplier-site averages put them 13% above.

## Overlap with S2
S2 owns master-metered electricity (241 GWh) and group-metered gas (33 million therms): remove both from S1 before adding. S1 owns in-unit use of individually metered apartments: up to 976 GWh in buildings of 5+ units, which S2 must take out of its benchmarked buildings.

## Access
`api.census.gov` now requires a key and QuickFacts did not answer. The same tables came from `www2.census.gov`. 2025 benchmarking records were not used, because they are locked for testing.
