# Data dictionary: lane E (Pepco website, PJM, EIA, FERC, DC GIS)

**Unchecked.** `source_id` values are defined in `findings/DE-pepco-web-pjm-and-maps.md`. Scripts: `analysis/D-E/`. Accessed 2026-12-24. No row from the Pepco supplier site is stored here.

| File | Rows | One row is | Columns to know |
|---|---|---|---|
| `tariff_distribution_rates_2010_2026.csv` | 457 | one charge, schedule and effective date | `charge`, `season`, `value`, `unit`; `second_copy_check` = whether a second document prints the same value |
| `tariff_riders_2000_2026.csv` | 440 | one rider, schedule and effective date | `value_usd_per_kwh`. UPC and UR are per schedule |
| `sos_generation_rates_2014_2027.csv` | 1,211 | one standard-offer energy charge and period | `filings_disagreeing` above 0 means a redline copy showed another number |
| `sos_transmission_rates_2015_2026.csv` | 438 | one transmission charge and page date | as above |
| `loss_factors_by_class_and_component.csv` | 78 | one factor | `table` separates tariff multipliers, component losses (percent) and 2011 energy by path |
| `segment_code_dictionary.csv` | 26 | one supplier-site profile code | `basis_of_meaning` = primary or inference |
| `pepco_zone_split_dc_md_2011_2015.csv` | 76 | one jurisdiction or DC class | `level` = meter or generation; kW for the 2011 peak, kWh for energy |
| `dc_share_of_pepco_zone_by_year.csv` | 7 | one year | Our calculation. Yearly summary of supplier-site class totals; confirm reuse terms before publishing |
| `pepco_zone_hourly_load_monthly_summary_2018_2026.csv` | 101 | one month, whole zone (DC, Maryland, SMECO) | `energy_mwh`, `peak_mw`, `missing` hours |
| `pjm_pepco_zone_annual.csv` | 312 | one PJM measure and year | Zone-wide. Winter years are the year the winter ends |
| `pjm_pepco_zone_monthly_forecast_2026_2046.csv` | 252 | one month | MW and GWh, zone-wide |
| `eia861_pepco_dc_2020_2025.csv` | 1,068 | one reported cell | `sheet`, `measure`, `column` as in the workbook |
| `eia861m_pepco_dc_monthly_sales_customers.csv` | 3,570 | one month, sector, service type, measure | 2013 to October 2026. Before 2020 only bundled customers; delivery-only rows start in 2020 and stop at December 2025 |
| `eia861m_pepco_dc_monthly_net_metered_solar.csv` | 690 | one month, sector, measure | 2017 to 2026, MW AC and customers |
| `monthly_kwh_by_detailed_class_2016_2017.csv` | 924 | one month, class code, basis | `DCAE` = all-electric homes. Lane B holds 2018 onward |
| `feeder_locations_from_ddot_permits.csv` | 1,170 | one feeder, street location, year and work type | `feeder` is text, keep zeros; a location means Pepco worked on that feeder there, **not** that it serves the address |
| `feeder_neighborhoods.csv` | 356 | one feeder in one Pepco table | `text_may_be_cut` = yes where the cell wraps |
| `ferc_form1_substations_2019_2020.csv` | 336 | one substation, voltage pair and year | `capacity_mva`; `place` is a city. Covers Maryland too |
| `customers_by_zip_from_outage_map.csv` | 367 | one zip group and half-year | lowest and highest count shown on the outage map |
| `interconnection_queue_feeder_zip_2024q4.csv` | 21 | one queued solar project | five more rows had no feeder |
| `pepco_utility_projects_ddot.csv` | 116 | one mapped Pepco street project | midpoint coordinates, ward |
| `electric_substation_footprints_1999.csv` | 19 | one substation outline | centre point; no names in source |
