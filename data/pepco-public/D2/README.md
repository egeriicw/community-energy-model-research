# D2: tables from Pepco's other DC filings, second pass

Extracted 2026-12-24 from public filings on the DC PSC e-docket. `source_id` matches the catalogue in `findings/DD2-other-dockets-followup.md`; `D-<number>` is the e-docket filing id. Scripts are in `analysis/D-D2/`. No address or customer name is kept.

| File | One row is | Notes |
|---|---|---|
| `dlc_by_feeder_2021.csv` | one feeder at one substation | `participants`; `deemed_kw_reduction` is an assumed kW per device times devices, **not measured** |
| `dlc_premises_by_feeder_2018.csv` | one feeder | premises with a control device; `Unknown` = 1,384 not mapped |
| `dlc_by_substation_2016_2018.csv` | one substation at one date | kW given for 2016 only (0.8125 kW a premise, assumed). Names differ between the two dates |
| `dlc_events_2013_2022.csv` | one control event | `deemed_mw` = units x 0.873 kW, **not measured**. Test events excluded by Pepco |
| `dlc_participants_and_capacity_annual.csv` | measure and period | PJM periods are delivery years (June to May) |
| `ev_charging_by_start_hour.csv` | hour, network, period | metered kWh or sessions by the hour the session **started**, not hourly load. `value_est` is read off chart pixels; `hour_total` is the printed label where `hour_total_basis` = `label`. Two periods are not stated in the source. Bus rows are almost certainly Wh |
| `ev_whole_house_rate_enrolment.csv` | report date | customers on Schedule R-PIV; dates marked "report" are the reporting period |
| `schedule_r_on_peak_share_2019.csv` | month | average Schedule R customer; on-peak = noon to 8 pm, Monday to Friday, not holidays |
| `energy_by_building_type_2021.csv` | sector and segment | consultant's split of billed sales; square feet are modelled |
| `multifamily_retrofit_measures_2021_2024.csv`, `multifamily_retrofit_savings_2021_2024.csv` | measure or year | savings are engineering estimates, not metered. Insulation is in linear feet |
| `ee_three_year_plan_forecast_2021.csv` | portfolio, program year | **forecast** in a proposal, not results |
| `loss_factors_by_class_2026.csv` | rate class | multiply metered load by the factor to reach the PJM level |
| `pepco_whole_system_monthly_mwh_2022.csv` | month | **DC and Maryland together** |
| `interconnected_solar_by_quadrant_2026_aug_oct.csv` | list date, quadrant, review level, type | cumulative; adds the two lists lane D could not download. Repeat entries can mean upgrades. `system_type` = `other` is co-generation and similar, not solar. Read only the `source_id` you want: the two dates must not be added |
| `sales_reconciliation.csv` | period | market report against billed sales |
