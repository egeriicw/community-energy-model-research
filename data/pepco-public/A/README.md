# Data dictionary: Pepco annual report extracts (lane A)

Unchecked. Built from public DC PSC filings; URLs by `source_id` are in `findings/DA-pepco-annual-reports.md`. Scripts: `analysis/D-A/`. `pdf_page` is the page of the PDF file, not the printed number. `ACR2026` = the report filed in 2026, covering 2025.

| File | One row is | Columns to know |
|---|---|---|
| `feeder_long.csv` | one feeder, year, measure | `feeder`, `substation` (number), `year`, `measure`, `value`, `source_id` |
| `feeder_substation_crosswalk.csv` | one feeder | `substation_no` best answer; `other_substations_seen`; `status` says how far the sources agree |
| `feeder_substation_evidence.csv` | one mention in one source | `evidence` = type of table |
| `feeder_cross_border_customers.csv` | one cross-border feeder, year-end | Maryland and DC customers; percent underground |
| `priority_feeders.csv` | one priority feeder, program year (12 months to September) | customers, outages, SAIFI, SAIDI and CAIDI in minutes; `read_from` = text or image |
| `feeder_location_from_outage_devices_2014_2015.csv` | one feeder | median and range of outage-device coordinates; events by 2022 ward |
| `feeder_ward_from_vegetation_schedules.csv` | one feeder, ward, year | 2019 left out: its ward column is unreliable |
| `feeder_ward_customers_table_2_4_H.csv` | one feeder | customers and ward, 2014-2016 reports |
| `tree_outages_by_feeder.csv` | one line of a tree-outage log | one event can have several lines |
| `substation_customers.csv` | one substation, year, report | residential, commercial, total |
| `substation_peak_history.csv` | one substation, year, report | summer peak in MVA, not coincident |
| `substation_peak_forecast.csv` | one substation, forecast year, report | forecast MVA |
| `substation_summer_ratings_in_project_pages.csv` | one printed rating | network-group ratings are separate from whole-substation ratings; read `facility_as_printed` |

Measures in `feeder_long.csv`: `customers_served`, `dc_customers`, `md_customers` (count); `pct_underground`, `pct_overhead`; `circuit_length` (unit not printed, presumably miles); `*_12mo_to_sep` (reliability, 12 months to September); `tree_*` (calendar year, sum of log lines); `sustained_outage_events_parsed` (2014-2015, undercount: only lines that parsed); `median_device_lat`, `median_device_lon`.

Feeder numbers have no leading zeros. Suffix `R`, `W` or `N` is a separate line and is kept. The same substation-year appears once per report: filter on `source_id` before summing.
