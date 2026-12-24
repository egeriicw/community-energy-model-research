# Data dictionary: lane C (MEDSIS, PowerPath DC and grid planning)

`source_id` values are the catalogue IDs in `findings/DC-medsis-and-grid-modernization.md`.
Scripts are in `analysis/D-C/`. Accessed 2026-12-24. **Unchecked.**

**Hold `map-derived/` until someone reads the reuse terms.** Those files come
from Pepco's public map layers, whose licence fields are blank. They are not
docket filings.

## Folder `map-derived/`
| File | Rows | One row is | Columns to know |
|---|---|---|---|
| `dc_feeders_2026.csv` | 670 | one DC feeder | `feeder_id` (text, keep leading zeros); `supply_type` radial or network; ratings in MVA and spare capacity in MW as published; `implied_*` = rating minus spare capacity (our calculation; it matches Pepco's 2027 forecast peak); generation in kW; `solar_hosting_capacity_kw` for 174 radial feeders only |
| `dc_substations_2026.csv` | 32 | one substation or 4 kV network | Same fields; `sum_feeder_implied_peak_mw` adds the feeders |
| `dc_feeder_hosting_history.csv` | 721 | one feeder in one of four map releases | `last_updated` is blank for many older rows; hosting capacity changed definition between February 2024 and June 2026 |
| `dc_feeder_section_summary.csv` | 106 | one radial feeder | Counts, miles, underground share and section hosting limits; no coordinates |
| `dc_feeder_ward_shares.csv` | 670 | one feeder | Share of mapped line length in each 2022 ward |
| `dc_benchmarked_load_by_substation.csv` | 32 | one substation | 2024 benchmarked buildings joined to the nearest feeder; a test, not Pepco data |

## This folder
| File | Rows | One row is | Units and notes |
|---|---|---|---|
| `lrp_billing_determinants_forecast_2025_2026.csv` | 864 | one tariff class, month and measure | Forecast. Sales MWh, customers (contracts), billed demand MW (the source says MW but prints kW-sized numbers; divided by 1,000 here). `MMA` = master-metered apartments; `Res` excludes MMA |
| `dc_community_solar_monthly_yield.csv` | 67 | one month | kWh per kW DC from Pepco production meters; readings spread evenly over their billing days |
| `dc_community_solar_annual_yield.csv` | 23 | one year and group | Installations with 12 full months only |
| `dc_interconnection_approvals_summary.csv` | 53 | one quadrant, size band and type | Approvals, not systems: repeats mark upgrades or ownership changes |
| `ev_registrations_by_ward.csv` | 89 | one ward and period | Source method changed in 2023; ward lines changed in 2022 |
| `ev_public_charging_kwh_by_ward.csv` | 33 | one ward and period | kWh; the bus-depot row is left out (unit error in source) |
| `waterfront_sample_day_load.csv` | 24 | one hour | MVA read off a chart, about 1 MVA either way |
| `nwa_constraints.csv` | 7 | one constraint or demonstration | As published |
| `medsis_data_duties.csv` | 13 | one duty | Order, where met, status |
| `medsis_data_requests_2019.csv` | 11 | one data type stakeholders asked for | 2019 status and the public route found now |
