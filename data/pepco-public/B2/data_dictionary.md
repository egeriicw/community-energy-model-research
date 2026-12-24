# Data dictionary: rate-case follow-up tables (lane B2)

Extracted 2026-12-24 from public DC PSC filings. Links, checks and cautions: `findings/DB2-rate-case-followup.md`. `source_id` is the catalogue ID there; `pdf_page` is the PDF page. All tables cover Pepco's DC customers. Class codes are explained in `data/pepco-public/B/data_dictionary.md`.

| File | Columns and cautions |
|---|---|
| `annual_billing_determinants_2018_2025.csv` | Calendar-year totals by `rate_schedule` and `line`. "Minimum Charge" lines are customer-months (dwelling-unit months for MMA). R and MMA print only kWh above the first 30 a month: total kWh is roughly that figure plus 30 × customer-months. One filing per year |
| `transmission_peak_contribution_by_class_2019_2025.csv` | `kw`: class share of the transmission peak used to set rates. `year_label` is the label printed. 2023 appears in two filings with different values: filter on `docket_item`. Includes the printed Total |
| `monthly_forecast_determinants_2025_2026.csv` | **Forecast** made December 2024, not actual. `line`: customers, 1st 400 kwh, excess kwh, kwh, kw. MMA customers are dwelling units |
| `large_customer_monthly_kwh_2016.csv` | One row per anonymous customer, GT-LV and GT-3A. **GT-LV April is a copy of July in the source**; use `kwh_total_excluding_april`. Blank means nothing printed |
| `large_customer_annual_kwh_bands_2016.csv` | Our bands from the file above. `annual_kwh_from` inclusive, `annual_kwh_below` exclusive. GT-LV is eleven months × 12/11. The top two GT-LV bands are merged, because one held two customers |
| `large_customer_demand_at_class_peak_2016.csv` | Our summary of each service point's kW in the hour the class peaked. `class_kw` is the sum; p10–p90 are percentiles |
| `master_metered_units_by_usage_band_2014_2016.csv` | Band of average monthly kWh per dwelling unit, `_from` inclusive and `_below` exclusive (blank means open). **The source's 193 bands of 10 kWh are merged into 52, so that each holds at least five accounts in every year** (`analysis/atlas/f_merge_small_bands.py`). `percent_of_accounts` is headed "Percentage of Units" in the source, but it is a share of **accounts** (see findings) |
| `master_metered_accounts_units_and_usage.csv` | One row per master-metered account: dwelling units and average monthly kWh per unit, rounded to 10. Year not printed; it matches 2014 |
| `residential_and_mma_kwh_by_hour_2014_2016.csv` | Class kWh added up over all days for each clock hour. `season`: total, summer, winter. Months in each season are not stated |
| `annual_kwh_per_customer_by_class_2015_16.csv` | Sample-meter and all-smart-meter averages. Some all-meter values repeat between classes; prefer them only for R |
| `residential_survey_2015_dc.csv` | Percent of respondents, weighted. **Customers of record only; master-metered tenants are not covered.** `-` is as printed |
| `residential_survey_2000_dc.csv` | Weighted homes by answer and `home_group`; six of about 100 tables |
| `dwelling_type_surveys_1989_1992.csv` | Weighted homes by type |
| `appliance_monthly_kwh_2015_model.csv` | Modelled, not metered. `household total` is the printed total. Washer and dryer for May was unreadable and is filled by subtraction |
| `residential_contracts_by_schedule_apr2015_mar2016.csv` | Contracts. For MMA a contract is a building, not a unit |
| `customers_by_substation_and_ward_2019_2025.csv` | `ward` is where the substation stands, not where customers live |
| `residential_and_low_income_accounts_monthly_2018_2026.csv` | `value_latest_filing` is from the newest filing covering that month; `other_values_reported` lists different earlier values. 2018 is read from scans. 2023 and some other months are absent |
| `low_income_customers_and_credits_2009_2024.csv` | Customers from January 2009; credits in dollars from June 2016 |
| `average_load_factor_by_rate_category_2014_2019.csv` | Definition not given and values are implausibly high for annual load factors; do not use as such |
| `annual_totals_2007_2020_2026.csv` | Customer count and kW are twelve monthly figures added up; MMA counted as buildings |
| `class_share_of_dc_peak_1988.csv` | Share of DC load at the system peak of 15 August 1988 |
