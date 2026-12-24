# Data dictionary: Pepco filings outside rate cases and annual reports (lane D)

Unchecked. Built from public DC PSC filings. `source_id` `D-<n>` is e-docket filing number `<n>`; look it up in `pepco-filings-index.csv` (column `filing_id`) for title and URL. Pre-2024 filings are listed in `findings/DD-pepco-other-dockets.md`. Scripts: `analysis/D-D/` (they read downloads that are not kept here).

Feeder numbers here have five digits with leading zeros (`00029`). Lane A drops the zeros (`29`); `feeder_master.csv` carries both.

| File | One row is | Columns to know |
|---|---|---|
| `pepco-filings-index.csv` | one Pepco filing, 2024-01-01 to 2026-12-24 | `cases` (several if joint), `lanes`, `confidential`, `url` |
| `pepco-dockets.csv` | one docket | counts by year, `recurring_filings`; frequency is computed from date gaps and is rough where Pepco varies its titles |
| `feeder_master.csv` | one feeder number | every feeder-level field joined; `last_year_in_index` 2025 or 2026 means recently active |
| `feeder_customers_inferred.csv` | one feeder | **calculated, not printed**: customers interrupted / SAIFI. `c2020`-`c2026` = 12 months to September of that year. Includes Maryland customers on cross-border feeders |
| `feeder_customers_validation.csv` | one Pepco statement of a feeder's customers | `inferred_same_year` is the fair comparison; `inferred_median` mixes years |
| `feeder_reliability_indices_2019_2026.csv` | feeder, 12 months to 30 September | printed `saifi`, `saidi_min`, `caidi_min`, `spc`; major-event days excluded |
| `outage_events_by_feeder_2019_2026.csv` | one line of a sustained-interruption log | `nested` = restoration step; major-event days included |
| `outage_places_by_feeder_2022_2026.csv` | one non-major outage with one feeder | `ward`, `place` as printed. An outage can appear in both the annual list and its own filing |
| `feeder_ward_crosswalk_from_outages.csv` | one feeder | ward where its outages fell, not where its customers live |
| `dlc_devices_by_feeder_quarterly.csv` | feeder, quarter | air-conditioner control devices by cycling level; `est_shed_kw` is devices x an assumed kW, not measured |
| `dlc_devices_by_substation_quarterly.csv` | substation, quarter | same |
| `dlc_events_2023_2025.csv` | one control event | local time |
| `der_additions_by_ward_substation_quarterly.csv` | quarter, resource, ward or substation | additions in the quarter, not totals. `area_type` = district, ward or substation: do not add them together |
| `pv_peak_reduction_by_substation_annual.csv` | year, program, substation | Pepco's estimated MW off peak; year is cumulative. Filter to `D-236639` (latest); `D-199364` repeats 2020-2023 |
| `community_solar_monthly_output_2018_2023.csv` | one site, one billing month | metered kWh at site meter and Pepco meter; `ac_kw_from_interconnection_list` is our address match, blank if unsure. A 0 can mean "not read". House numbers dropped |
| `interconnected_solar_by_quadrant_monthly.csv` | list date, quadrant, review level | cumulative list; **not a time series before August 2025** (Pepco re-filed a partial list) |
| `interconnection_requests_quarterly.csv` | one quarter | counts; Maryland cross-border requests are inside the counts |
| `customers_sales_demand_monthly_2020_2026.csv` | month, measure, class, supply | `measure` = customers, mwh, mw_demand |
| `ami_meters_quarterly.csv` | quarter-end | smart and other meters |
| `arrearage_disconnection_monthly_2023_2026.csv` | month | residential includes low-income; citywide |
| `payment_plans_by_ward_monthly.csv` | month, class, ward, measure | `ward` = `All` is the printed class total; `usd` or `customers`. Class `SCI`/`LCI` = small/large commercial |
| `senior_disabled_credit_customers_by_zip_2025.csv` | ZIP code | read from chart labels |
| `ev_charger_kwh_by_ward.csv` | period, ward, program | Pepco-supported chargers only. `unit_flag` marks bus-depot values that must be Wh |
| `ev_registrations_by_ward.csv` | date, ward | battery-electric vehicles |
