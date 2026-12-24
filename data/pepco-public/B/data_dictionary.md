# Data dictionary: Pepco rate-case tables (lane B)

Extracted 2026-12-24 from public DC PSC filings. Sources, links and checks: `findings/DB-pepco-rate-cases.md`. `source_id` is the catalogue ID there; `source_page` is the PDF page. `attachment_id` is the e-docket attachment number. All tables cover Pepco's DC customers unless stated.

**Class codes:** R residential; AE or R-AE all-electric; RAD Residential Aid Discount (low income); MMA master-metered apartments; GS ND small commercial without demand charge; GS LV (also GS D) with demand charge; MGT LV and GT LV medium and large low voltage; GS 3A, GT 3A primary; GT 3B high voltage.

| File | Columns that need explaining |
|---|---|
| `monthly_billing_determinants_2009_2023.csv` | `metric`: customers, kwh, kw (billed demand). `section`: the source's own block; do not add across sections, they overlap. Rows named "Total" are printed totals. MMA customers are dwelling units |
| `monthly_average_use_by_class_2017_2026.csv` | `metric`: kwh_per_customer or billed_kw_per_customer. Do not use R for 2017 |
| `monthly_sales_actual_weather_corrected_2018_2023.csv` | `series`: Actual Sales, Weather Corrected Sales, Amount of Weather Correction. `class_code`: DCRES = DCR + DCAE; DCRAD = DCRADR + DCRADAE; these four exclude each other's customers; DC_TOTAL is the printed total |
| `annual_class_sales_customers_2014_2023.csv` | `average_customers` over the year |
| `billing_determinants_blocks_rad_2021_2022.csv` | First 400 kWh and excess blocks; RAD and non-RAD |
| `residential_usage_quartiles_by_month_2012.csv` | Quartiles of customers' monthly kWh. `class_average_kwh` is from another exhibit; do not combine it with the RAD quartiles |
| `residential_usage_distribution_2018.csv` | `kwh_low`, `kwh_high`: band limits per month; blank high means no limit |
| `load_research_2014_residential_apartments.csv` | `coincident_peak_kw`: class load at Pepco's monthly system peak. `class_peak_kw`: the class's own highest hour. `sum_of_customer_maxima_kw`: each customer's own peak, added. MMA customers here are buildings |
| `apartment_buildings_master_metered.csv` | `table`: size_band (2016) or annual (2011–2015). `measure` names the quantity |
| `class_hourly_load_profiles_2017_2021.csv` | `measure`: max_kw_in_hour or season_kwh_in_hour; `hour` as on the chart. Read from chart lines |
| `class_peak_demands_2018_2021.csv` | `demand_measure`: four definitions of peak. `kw_at_power_supply` includes losses. Has DC and Maryland rows |
| `loss_factors_2017_study.csv` | `cumulative_loss_factor`: multiply load at that voltage to get system input. `basis`: with or without transmission. Pepco DC and Maryland together |
| `weather_response_coefficients_fc1176.csv` | HDD: heating degree days below the number shown. TDD: temperature-humidity degree days above it |
| `weather_effect_kwh_by_class_2023_2025.csv` | kWh Pepco attributes to abnormal weather; sign as printed |
| `rad_customers_2016_2026_and_delivery_sales_2021_2026.csv` | `measure` names the quantity. MPS is Market Price Service, the source's own label |
| `monthly_customers_and_billed_revenue_2025_2026.csv` | `metric`: customers or billed_distribution_revenue_usd |
| `meters_by_rate_category_2021.csv` | `rate_category`: billing-system code; PD is DC, PM is Maryland |
| `substation_peak_load_by_ward_2017_2032.csv` | `peak_mva`: summer reading (actual) or forecast; ward is as printed |
| `sampled_bills_e13.csv` | About ten bills per class and month, not a random sample. `matches_bill`: the source's TRUE/FALSE flag |
