# DB2. Rate-case follow-up: what lane B did not reach

**Check status: passed with corrections.** Lane B2. Access date 2026-12-24 for every source. Page numbers are PDF pages. B-numbers (B07, B16) are lane B's catalogue rows in `findings/DB-pepco-rate-cases.md`.

## Answer

1. **Lane B missed a whole rate case.** Pepco filed Formal Case 1150 on 19 December 2017. It and its data-request docket hold the best customer-level data found so far: 12 months of billed use for each of 3,622 large customers, the demand of each large service point at the class peak, and use per apartment for 883 master-metered accounts.
2. **Class totals and class peaks are public up to 2025.** They sit in the yearly transmission rate filings in Formal Case 1017, not in the rate cases.
3. **No current usage-band table for the whole residential class was found.** Pepco built the underlying database (every residential service point, monthly, 2014–2016) and gave it to the People's Counsel electronically. The file is not on the docket.
4. **No 8,760-hour class series is on these dockets.** One set of class load profiles was filed as confidential.

The newest Pepco base rate case found is Formal Case 1176, filed 13 April 2023. No newer one appears among Formal Cases 1177 to 1189.

## Verdict on the six questions

| Question | Verdict | Where |
|---|---|---|
| (a) Usage distribution, whole class | **Partly.** Yes for master-metered apartments (2014–2016) and for large customers (2016). No for Schedule R as a whole; the only whole-class statement is that 59% of residential accounts average 640 kWh a month or less | B2-03 (p. 1138 for the 59%), B2-05; database described in B2-18 |
| (b) Class hourly load | **Partly.** Residential and master-metered kWh by clock hour, by season, 2014–2016. No full series, no month or day-type table for all classes | B2-04. The 2015–16 profiles for every class, PEPCO (2F)-3, are confidential (B2-23) |
| (c) Apartments and vacant accounts | **Partly.** Contracts by schedule; 883 accounts with units and use. Individually metered flats are not separated in billing data; only surveys split them out. Vacancy: one statement about 2015–16 | B2-03, B2-12, B2-16, B2-02, B2-08 |
| (d) Billing determinants 2022–2026 | **Public.** Yearly actuals to 2025 (B2-01). Monthly actuals to June 2023 (B07), then average use to April 2026 (B10). Monthly forecast for 2025 and 2026 (B2-07) | B2-01, B2-07 |
| (e) Peaks and losses | **Partly.** Share of the transmission peak by class to 2025 is new. We found no non-coincident peaks later than lane B's 2018–2021 (B03) and, in this lane, no loss study later than 2017 (B04). Lane D2 lists 2026 loss factors | B2-01; `data/pepco-public/D2/loss_factors_by_class_2026.csv` |
| (f) Ward, zip code, income | **Partly.** Customers by substation and ward to 2025; a 2015 survey with floor area and income by ward. No use by ward, zip or income, except for discount customers | B2-13, B2-08, B2-11 |

## Surprises

**1. Large buildings: one tenth of customers use close to half the energy (B2-05).** 2016, our bands from the customer rows.

| | GT-LV | GT-3A |
|---|---|---|
| Customers listed | 3,465 | 157 |
| Median kWh a year | about 608,000 | about 9.2 million |
| Mean kWh a year | about 1.38 million | about 15.5 million |
| Share used by the top 10% | 48% | 42% |

A customer here is a billing account, not a building. Joining it to a building needs an assumption.

**2. An error in the source: GT-LV April copies July (B2-05).** All 3,381 customers with an April reading show the same kWh in July, to the last digit. The billed kW columns repeat the same way (3,377 of 3,377). In GT-3A only one customer of 157 does. We kept the source values, flagged them, and built the GT-LV bands on the other eleven months.

**3. Two more errors, in PEPCO (E)-5 (B2-03, B2-04).**
- The use-per-apartment table is headed "Percentage of Units". Counting the listed accounts reproduces its 2014 column closely; counting units does not. It is a share of **accounts**, so small buildings weigh as much as large ones. For 2014, 14.5% of accounts but only 10% of units fall under 100 kWh a month.
- The hourly "per unit" chart divides master-metered kWh by about 254,900. That is the average number of **residential customers** in the same filing (3,059,021 customer-months), not the 55,512 apartments (666,144 unit-months). The chart understates use per apartment more than fourfold. Dividing correctly gives about 4,900 kWh per apartment in 2014 against about 8,700 per residential customer (our calculation). We left the per-unit rows out.

**4. Flats have a much flatter day than other homes (B2-04).** In summer 2014 the busiest clock hour for the residential class carried 1.75 times the quietest. For master-metered buildings it was 1.29. Both peak in hour 21.

**5. The 2025 forecast missed in opposite directions (B2-07 against B2-01, our calculation).** Residential use came in about 7% under forecast, master-metered 6% under, GT-3A 12% over and small commercial (GS ND) 26% over. The actuals are as billed and not weather-corrected.

**6. Ward 6 and Ward 5 drive customer growth (B2-13).** Residential customers on substations in Ward 6 rose from 27,764 (2019) to 45,413 (2025), and in Ward 5 from 30,749 to 42,511. Part of this looks like load moved between substations (our reading): one Ward 6 station fell from 4,068 residential customers to none.

**7. Power was used with nobody billed (B2-16).** Pepco counted 23,259 accounts with use and no responsible party in January 2015, and 1,561 in September 2016 after a clean-up. At test-year end about 2,131 of them had at least 50 kWh, 5.8 million kWh in all. None of it is in the billing determinants.

## What each table shows, and its check

All files are in `data/pepco-public/B2/`; columns are explained in `data_dictionary.md` there.

| File | Headline | Check against a printed total |
|---|---|---|
| `annual_billing_determinants_2018_2025.csv` | 2025: Schedule R 3,892,689 customer-months; MGT-LV 2,800 GWh; GT-3A 2,046 GWh; GT-LV 1,579 GWh | No printed grand total. GT-3A, and GT-LV with MGT-LV, equal lane B's B07 for 2019, 2020 and 2021. In 2022 they differ by 2% and 4%. R customer-months are within 1% of B07 for 2018–2022 |
| `transmission_peak_contribution_by_class_2019_2025.csv` | 2025: total 2,045,872 kW; residential 582,504; MGT-LV 539,313; GT-3A 336,181; master-metered 45,694 | Classes add to the printed total in all eight filings |
| `monthly_forecast_determinants_2025_2026.csv` | 2025: R 3,924,265 customer-months, 2,413 GWh | R months add to the yearly figures on p. 147 |
| `large_customer_monthly_kwh_2016.csv` | See Surprise 1 | Months add to the printed total on all 3,622 rows. No class total is printed. Customer numbers 474–476 are missing. GT-3A adds to 2,427 GWh against 2,462 in B07. GT-LV adds to 4,815 GWh as printed against 4,670 in B07 |
| `large_customer_annual_kwh_bands_2016.csv` | 176 GT-LV customers above 5 million kWh use 33% of the class | Built from the file above |
| `large_customer_demand_at_class_peak_2016.csv` | 25 July 2016, hour 14: GT-LV 839,936 kW over 2,811 service points, median 120 kW; GT-3A 427,577 kW over 139, median 1,891 kW | None printed; 12 of 34,682 lines unread |
| `master_metered_units_by_usage_band_2014_2016.csv` | 640 kWh a month or less: 90% of accounts in 2014, 84% in 2015, 90% in 2016 | Bands add to 99.5, 99.3 and 99.8 (rounded values); 100.0 printed |
| `master_metered_accounts_units_and_usage.csv` | 883 accounts, 51,946 units, average 439 kWh per unit a month | Implies 274 GWh a year; the hourly table gives 272 GWh for 2014 |
| `residential_and_mma_kwh_by_hour_2014_2016.csv` | Residential 2,207, 2,328 and 2,269 GWh; master-metered 272, 295 and 293 | Summer plus winter equals the year in every hour. The two classes together run 3–5% above billed kWh in B07; losses may explain it (our guess) |
| `annual_kwh_per_customer_by_class_2015_16.csv` | Smart-meter average: residential 7,909 kWh | Columns add to the printed totals within 2 |
| `residential_survey_2015_dc.csv` | 79% of respondents live in apartments; 55% rent. Floor area under 1,000 sq ft: 54% in Ward 2, 34% in Ward 4 | Columns add to 100 within 3, except where several answers were allowed |
| `residential_survey_2000_dc.csv` | 193,969 homes, 61,105 of them apartments (31.5%) | 120 columns, all within 3 homes |
| `dwelling_type_surveys_1989_1992.csv` | 1992: 76,584 apartments of 192,629 | Exact |
| `appliance_monthly_kwh_2015_model.csv` | Modelled total 7,733 kWh a year | End uses add to the total within 0.2 a month |
| `residential_contracts_by_schedule_apr2015_mar2016.csv` | March 2016: R 189,200; AE 67,349; master-metered 1,018 buildings | Months add exactly |
| `customers_by_substation_and_ward_2019_2025.csv` | 2025: 310,487 residential and 29,139 commercial | Ward and city totals all match |
| `residential_and_low_income_accounts_monthly_2018_2026.csv` | November 2026: 327,108 residential accounts, 18,823 low-income, 81,587 behind on bills | No totals printed. Overlapping reports disagree in places; earlier values are kept in a column |
| `low_income_customers_and_credits_2009_2024.csv` | 28,803 low-income customers in January 2023; 21,226 in February 2024 | None printed |
| `annual_totals_2007_2020_2026.csv` | 12.0, 9.8 and 10.1 TWh | Printed as totals. 2025 in B2-01 adds to about 10.2 TWh |
| `average_load_factor_by_rate_category_2014_2019.csv` | **Do not use as annual load factors** | None |
| `class_share_of_dc_peak_1988.csv` | Residential 19.8%, master-metered 4.3% | Adds to 100 |

**The surveys disagree on flats.** Apartments are 31.5% of individually metered homes in 2000 and 79% of customers in 2015. A shift that large in 15 years is not plausible. The 2015 survey had 2,034 replies from 20,000 mailed. A second slide in the same report (p. 1791) contradicts the first. Do not use 79% as the share of flats without another source.

## Catalogue

| ID | Title | Item, date, file, pages | What it measures | Granularity | Keys as spelled | How often | Need and join | Quality |
|---|---|---|---|---|---|---|---|---|
| B2-01 | Retail transmission rate filings: annual billing determinants; Transmission Peak Load Contribution | [FC1017-862](https://edocket.dcpsc.org/apis/api/Filing/download?attachId=89220&guidFileName=0d689d38-3b01-44b2-8ec4-4750400d9eeb.pdf) 2019-12-17; [FC1017-886](https://edocket.dcpsc.org/apis/api/Filing/download?attachId=110342&guidFileName=583860b0-d760-41ee-897d-0618ea6dcf17.pdf) 2020-12-14; [FC1017-898](https://edocket.dcpsc.org/apis/api/Filing/download?attachId=125957&guidFileName=26b03117-0af4-410f-8fd9-9cbb0291a73f.pdf) 2021-07-01; [FC1017-936](https://edocket.dcpsc.org/apis/api/Filing/download?attachId=170809&guidFileName=5e925ef6-660a-4dad-8ceb-3bb02b00064f.pdf) 2022-07-18; [FC1017-967](https://edocket.dcpsc.org/apis/api/Filing/download?attachId=191699&guidFileName=5d878954-ad0f-4659-b223-7aad7a00daf7.pdf) 2023-07-03; [FC1017-1009](https://edocket.dcpsc.org/apis/api/Filing/download?attachId=207490&guidFileName=8f623fc3-5c0f-4fdb-b655-f6e85e5252f3.pdf) 2024-07-01; [FC1017-1066](https://edocket.dcpsc.org/apis/api/Filing/download?attachId=225924&guidFileName=052467d8-eb6c-46d6-b9d9-51c879cb4ea7.pdf) 2025-07-08; [FC1017-1145](https://edocket.dcpsc.org/apis/api/Filing/download?attachId=247019&guidFileName=a0d08ca8-3be8-40c7-b64e-931473992943.pdf) 2026-07-10; 2025: pp. 55–70; other pages in the CSVs | Customer-months, kWh, summer on-peak kW, maximum kW; class kW at the transmission peak | Citywide; yearly 2018–2025; 14 schedules | `Schedule GT-LV`, `Schedule MGT-LV`, `MMA - Combined` | Every year in Formal Case 1017; the November 2026 refiling (FC1017-1165) repeats 2025 | Class totals and peaks through 2025; joins B07 by schedule | R and MMA kWh exclude the first 30 kWh a month. Street-light kWh falls from 77 million (2023) to 10 million (2024), unexplained |
| B2-02 | 2000 Residential Energy Survey, DC (OPC DR 13-13) | DR1139-96, 2016-11-08, PDF, 277 pp, 110,479 KB https://edocket.dcpsc.org/apis/api/Filing/download?attachId=22342&guidFileName=6c8d430c-6aa0-469d-9b1a-42d3471c29c3.pdf; pp. 104–255 | Homes, weighted | Citywide; 2000; by dwelling type, tenure, age, fuel, income | `Apartment or condominium` | Once; see B2-08, B2-09 | Individually metered dwelling mix | Old. Six tables of about 100 extracted |
| B2-03 | PEPCO (E)-5 master-metered use per unit; (E)-4 residential demand study; (E)-6 load factors | FC1150-1, 2017-12-19, PDF, 2,525 pp, 35,843 KB https://edocket.dcpsc.org/apis/api/Filing/download?attachId=76974&guidFileName=af64f2b6-868b-46bf-a9cc-f2cc02b89edc.pdf; (E)-4 pp. 1276–1307; (E)-5 pp. 1309–1348; (E)-6 pp. 1350–1352; text pp. 1125–1146 | Average monthly kWh per dwelling unit; units per account | Citywide; 2014, 2015, 2016; 193 bands; 883 accounts | `<100`, `570`, `>2000` | Once | Spread of use across master-metered buildings; joins B16 by size | See Surprises 2 and 3 |
| B2-04 | Residential and MMA hourly load (OPC DR 1-46 Attachment A) | DR1150-12, 2018-02-20, PDF, 2,843 pp, 44,430 KB https://edocket.dcpsc.org/apis/api/Filing/download?attachId=77660&guidFileName=22cfd895-a46a-4a45-9270-ca1369f51649.pdf; pp. 2838–2840; monthly customers and kWh 2011–2017 at pp. 2337–2349 (kWh duplicates B07) | kWh by clock hour | Citywide; 2014–2016; year, summer, winter; 24 hours | `SUMMER`, `H1` | Once | Daily load shape for flats and other homes | Attachment B (hourly substation peaks) was electronic only, not on the docket. The three "Residential Annual" rows on p. 2840 are identical in all years; use p. 2839 |
| B2-05 | Large customers, monthly billed kWh and kW, load factors (HCNCA DR 2-1 Attachment A) | DR1150-19, 2018-02-27, PDF, 1,181 pp, 11,897 KB https://edocket.dcpsc.org/apis/api/Filing/download?attachId=77714&guidFileName=e4ce2ba2-6bd7-4b8e-83f8-2e1c7c16524a.pdf; pp. 3–440 | kWh and kW by month; load factor | **Customer**, anonymous number; 2016; 157 GT-3A and 3,465 GT-LV | `GT-3A`, row label `1` | Once | **Size distribution of large buildings**; calibration | GT-LV April repeats July. Account-like numbers on the load-factor pages were not copied. kW not extracted |
| B2-06 | Large customers, kW at the class peak hour (same response, Attachment B) | DR1150-19, 2018-02-27, PDF, 1,181 pp, 11,897 KB https://edocket.dcpsc.org/apis/api/Filing/download?attachId=77714&guidFileName=e4ce2ba2-6bd7-4b8e-83f8-2e1c7c16524a.pdf; pp. 441–1178 | kW | **Service point**; 12 peak hours in 2016; about 2,800 GT-LV and 139 GT-3A | `D-GT-LV`, `20-Jan-16`, hour `10` | Once | Coincident demand of large buildings | Numbering does not link to Attachment A. 12 of 34,682 lines unread |
| B2-07 | Forecast billing determinants, Attachment D | FC1176-396, 2024-12-09, PDF, 210 pp, 2,658 KB https://edocket.dcpsc.org/apis/api/Filing/download?attachId=215363&guidFileName=8429c7c8-7e46-4ccc-9f88-1875395f98b7.pdf; pp. 147–153, 156–157, 162–163 | Customers, kWh in two blocks, kW | Citywide; monthly January 2025–December 2026 | `1st 400 kwh`, `Excess kwh` | Each rate-plan compliance filing | Monthly shape and block split for 2025–26 | Forecast. MMA kWh total row prints 11 of 12 values; the blocks are complete |
| B2-08 | 2015 Residential Appliance Saturation Survey, PEPCO (G)-6 | FC1139-1, 2016-06-30, PDF, 1,862 pp, 115,506 KB https://edocket.dcpsc.org/apis/api/Filing/download?attachId=18225&guidFileName=74df907f-5c31-4f1d-9173-d7cc623d318d.pdf; pp. 1732–1804 | Percent of customers; modelled appliance kWh | **Ward** for floor area and income; citywide otherwise; 2,034 replies | `W1`–`W8` | Pepco surveys 1989, 1990, 1992, 2000, 2015 found | Home size, heating and income by ward | Customers of record only. Brattle found the first appliance model biased (FC1150-1 pp. 1362–1380) |
| B2-09 | 1989, 1990 and 1992 survey results | DR1139-148, 2016-12-08, PDF, 95 pp, 3,962 KB https://edocket.dcpsc.org/apis/api/Filing/download?attachId=26335&guidFileName=24e5137d-e91f-45bd-bb85-dea85dfe306f.pdf; pp. 42–73, scan | Homes by type, weighted | Citywide; three years | `Apartment/Condominium` | as B2-08 | Background only | Old |
| B2-10 | Monthly arrears and disconnection reports (ARDIR) | ARDIR2026-01-16, 2026-12-21, PDF, 5 pp, 287 KB https://edocket.dcpsc.org/apis/api/Filing/download?attachId=254174&guidFileName=03591ca1-48bc-457e-b909-b5127b514e3d.pdf; 5 pp; newest of 63 used | Accounts, low-income accounts, revenue, arrears, payment plans, shut-offs, restorations | Citywide; 87 months, January 2018–November 2026 | `Residential`, `low income` | Monthly; no 2023 filings on the docket | Low-income accounts; affordability | 2018 read by OCR; some months restated. July and August 2026 low-income revenue are identical |
| B2-11 | Low-income customers and Residential Aid Credit | DRARDIR2024-01-E-2, 2024-06-06, PDF, 6 pp, 253 KB https://edocket.dcpsc.org/apis/api/Filing/download?attachId=206527&guidFileName=cb768820-2758-4dae-8c48-7d4b528c1835.pdf; pp. 3–4 | Customers; dollars | Citywide; monthly January 2009–February 2024 | `Customer`, `RAC Amount` | Once | Longest discount-customer series; extends B13 back | Bounces by thousands between months |
| B2-12 | Customer contracts by schedule (OPC DR 15-16, 15-17) | DR1139-92, 2016-11-08, PDF, 80 pp, 29,409 KB https://edocket.dcpsc.org/apis/api/Filing/download?attachId=24613&guidFileName=f4873e67-1bb5-4554-bffe-717111801590.pdf; pp. 39, 41–46 | Contracts | Citywide; monthly April 2015–March 2016 | `MMA-R`, `MMA - AE` | Once | Apartment buildings against units | Scan; read from the image |
| B2-13 | Customers per substation by ward (OPC DR 29-2) | DR1176-220, 2026-07-02, PDF, 634 pp, 14,228 KB https://edocket.dcpsc.org/apis/api/Filing/download?attachId=246649&guidFileName=461ebc7c-714d-4ce3-9767-196f3c1531bd.pdf; DR1176-166, 2025-05-09, PDF, 2,102 pp, 51,676 KB https://edocket.dcpsc.org/apis/api/Filing/download?attachId=222790&guidFileName=3cb63ebd-f793-4089-bfab-9b2f2ef4cb6b.pdf; DR1176-220 p. 268; DR1176-166 p. 1579 (2019) | Residential and commercial customers | **Substation and ward**; yearly 2019–2025 | `10`, `Sta. 'B'` | Annual Consolidated Report | Customers behind each substation; joins B14 by station number | Ward is the station's, not the customer's |
| B2-14 | Total customers, kWh, kW (AOBA DR 17-14) | DR1176-260, 2026-09-21, PDF, 33 pp, 574 KB https://edocket.dcpsc.org/apis/api/Filing/download?attachId=250405&guidFileName=01a675a0-052e-48ba-b6d9-2ad4fb4f23c9.pdf; p. 18 | 12-month sums | Citywide; 2007, 2020, 12 months to August 2026 |  | Once | Newest whole-system total | Customer count is twelve months added |
| B2-15 | Annual load factor by rate category (DC Government follow-up DR 6-10) | DR1156-216, 2020-03-18, PDF, 12 pp, 1,752 KB https://edocket.dcpsc.org/apis/api/Filing/download?attachId=102109&guidFileName=b1a872d1-2aae-4ff4-8793-552d5d13115c.pdf; p. 8 | Percent | Citywide; 2014–2019; 44 categories, the 36 complete ones extracted | `D-MMA-R` | Once | None | Definition missing; flats at 86% cannot be an annual figure |
| B2-16 | Accounts using power with no responsible party (staff follow-up DR 2-97) | DR1139-149, 2016-12-08, PDF, 19 pp, 5,468 KB https://edocket.dcpsc.org/apis/api/Filing/download?attachId=30565&guidFileName=82402987-acd0-429d-a525-84f62ad73980.pdf; pp. 12–13 | Accounts, kWh, dollars | Citywide; January 2015, September 2016 |  | Once | Vacancy | Text only |
| B2-17 | 1988 load research and class shares of the DC peak | FC869-352, 1989-11-20, PDF, 385 pp, 15,237 KB https://edocket.dcpsc.org/apis/api/Filing/download?attachId=33887&guidFileName=1b643cda-c6fc-436e-adfb-666d30889c20.pdf; pp. 8, 14 | Percent of peak; sample strata | Citywide; 15 August 1988 | `Master Metered Apartments` | Old practice | Background | Poor scan |
| B2-18 | Description of the customer-level database PEPCO_RES.accdb (OPC DR 11-1) | DR1150-46, 2018-04-02, PDF, 8 pp, 1,140 KB https://edocket.dcpsc.org/apis/api/Filing/download?attachId=78277&guidFileName=6fb057aa-1c02-4c72-9c62-fd07f964e998.pdf; FC1156-435, 2020-11-12, PDF, 2,830 pp, 106,380 KB https://edocket.dcpsc.org/apis/api/Filing/download?attachId=109379&guidFileName=8d09ad0f-d0b6-4a26-af23-306dd351197e.pdf; DR1150-46 pp. 2–5; also FC1156-435 pp. 203–207 | Monthly kWh and four demand measures | **Every residential service point**; monthly 2014–2016 | `SERVICEPOINTID`, `RATEFACTORNAME` | Once | Would answer question (a) in full | **The file is not on the docket.** It went to OPC electronically; it has no address or income. p. 5 prints monthly determinants for 2015 |
| B2-19 | Pepco on zip code, ward and income data | FC1183-75, 2026-12-03, PDF, 7 pp, 334 KB https://edocket.dcpsc.org/apis/api/Filing/download?attachId=253813&guidFileName=f7d8e5d9-1349-4c5a-9112-611f6aab97fb.pdf; FC1149-58, 2025-11-13, PDF, 12 pp, 613 KB https://edocket.dcpsc.org/apis/api/Filing/download?attachId=232858&guidFileName=5289d205-aba6-4614-9a14-d551772419a3.pdf; FC1183-75 pp. 2–3; FC1149-58 p. 5 | Statement; map | Zip code |  | New proceeding | Question (f) | FC1149-58 maps are stamped "Confidential Information – For Internal Use Only": described, not extracted |
| B2-20 | 2024 customers, forecast and actual (OPC DR 20-1) | DR1176-167, 2025-05-14, PDF, 20 pp, 405 KB https://edocket.dcpsc.org/apis/api/Filing/download?attachId=223214&guidFileName=b5ef014f-84a7-44b1-804a-431bdcd08b05.pdf; p. 3 | Customers; revenue | Citywide; monthly 2024; 9 schedules | `MGT LV` | Once | Check on B07 | Not extracted |
| B2-23 | Sample against smart-meter load profiles, PEPCO (2F)-4 | FC1139-62, 2016-10-14, PDF, 513 pp, 271,933 KB https://edocket.dcpsc.org/apis/api/Filing/download?attachId=20551&guidFileName=4dbc70a5-2c41-429e-8280-d8e5e46400d9.pdf; p. 212; text pp. 121–122 | kWh per customer | Citywide; July 2015–June 2016; 11 classes | `RAD-AE` | Once | Use by heating type and discount | The class load profiles themselves, PEPCO (2F)-3, were filed as confidential |

## Joins tested

- B2-01 to B07 by schedule and year: see the check above. Total R kWh, rebuilt as excess plus 30 per customer-month, runs 1–4% below B07, and MMA 4–8% above. Use B07 where both exist.
- B2-05 to B07: GT-LV and GT-3A customer counts and yearly kWh are close, single months are not. The likely cause is billing-date timing (our judgment).
- B2-05 to B2-06: **no join.** The two attachments number customers differently.
- B2-13 to lane B's B14: same station numbers.
- The usage bands for 18,588 discount customers in B01 also appear in DR1150-23 p. 10. The counts add to 18,588 and the average works out at the printed 738 kWh.

## Confidential or withheld, not extracted

- **PEPCO (2F)-3**, class load profiles for 2015 and January–July 2016, all classes: confidential because two classes have one customer (FC1139-62 pp. 121–122).
- **PEPCO_RES.accdb** and the hourly substation peaks (DR1150-12, OPC 1-46 Attachment B): electronic only.
- **Zip-code enrolment maps** for the senior and disabled credit (FC1149-58 p. 5): stamped internal use only.
- **Dates of 358 conversions** from master to individual metering, March 2020 to February 2023: confidential attachment; the count is public (DR1139-336 p. 3).
- **Customer-level data with zip codes:** OPC asked for every customer's address, schedule and monthly use for 2016–2019 (DR1156-72 p. 4). Pepco answered that counsel were in discussions and it would supplement as needed (DR1156-94 p. 16). We found no public supplement.
- **Hourly feeder and substation data:** held, not released (DR1156-173 pp. 29, 50–51).
- Pepco now says it can give arrears and shut-offs by zip code, not by ward (FC1183-75 p. 2). A Commissioner's proposed order would require ward data from January 2027; it is not adopted (ARDIR2026-01-11).

## Still missing

- A current usage distribution for Schedule R. The model would have to scale the 2012 quartiles (B15) and the 2017–18 bands (B01).
- Individually metered flats as a group in any billing record.
- Vacant or inactive accounts for any year after 2016.
- kW for each large customer: it is in B2-05 pp. 11–18 and 128–333 and could be extracted.

## What was opened

The 18 large Formal Case 1139 data responses lane B listed:

| Item | Subject | Result |
|---|---|---|
| DR1139-92 | OPC set 15 | Opened. Contracts by schedule (B2-12) |
| DR1139-96 | OPC set 13 | Opened. 2000 survey (B2-02) |
| DR1139-4, -6, -17, -56, -97, -98, -288 | OPC sets 1, 2, 3, 9, 17, 16, 19 | Opened, -6 by OCR. Nothing new for (a)–(f) |
| DR1139-84, -282 | AOBA sets 9, 12 | Opened. Nothing new; attachments to -282 went out on CD |
| DR1139-45, -55 | Healthcare Council sets 1, 2 | Opened. Nothing new |
| DR1139-276, -297 | Staff sets 8, 9 | Opened. Nothing new |
| DR1139-208 | OPC's answers to Pepco | Opened. Nothing new |
| DR1139-115, -50 | Staff set 2; OPC set 6 | **Not opened** (see below) |

"Opened" means the text was extracted, searched for the terms of questions (a)–(f), and the hits read. These files were not read cover to cover.

Other documents opened the same way:
- **FC1139-1**, the download that failed for lane B: opened (B2-08). Also FC1139-62, -142, -143 and -160.
- **Formal Case 1150 and DR1150**: 85 public attachments downloaded, 33 and 59 text files searched.
- **Formal Case 1156**: about 950 case filings and the DR1156 responses. The docket holds 1,023 filings; lane B's index stopped at 1,000.
- **Formal Case 1176**: 274 further case filings, and the DR1176 responses to November 2026. No public DR1176 attachment is missing.
- **Formal Cases 1017, 869, 1149, 1183 and 1186, and the ARDIR dockets**: selected filings.
- **Scans called unreadable:** OCR run on DR1139-6, -41, -71, -111, -206, -212, -213, -298 and -302, DR1176-109 and FC1139-12. Nothing new for (a)–(f). OCR quality was uneven, so a missed table is possible.

## What remains unopened

- **DR1139-115** (503 pp, 221 MB) and **DR1139-50** (661 pp, 318 MB). The server returned a 21-byte error on every try, four rounds or more. Set DR1139-115 is Staff's largest and the one to try first.
- About 100 tables on appliances in the 2000 survey: opened, not extracted.
- Attachments to Formal Case 1139 and 1150 responses that were sent on CD or in native format only.

## Log

- Downloads came from `https://edocket.dcpsc.org/apis/api/Filing/download`; listings from `Filing/GetFilings` and `Filing/getAttachmentsByFilingId`. Large files fail when requests overlap, so they were fetched one at a time.
- Failed: https://edocket.dcpsc.org/apis/api/Filing/download?attachId=18234&guidFileName=be7da52d-f5d0-4e2b-bd1c-6125b7c2d608.pdf and https://edocket.dcpsc.org/apis/api/Filing/download?attachId=26505&guidFileName=131125ed-64a8-44dd-99bd-8c58be55bb5a.pdf
- FC1017 filings say workpapers are posted at `https://www.pepco.com/my-account/my-dashboard/rates-tariffs/district-of-columbia/proposed-tariffs`. Not opened in this lane.
- Scripts are in `analysis/D-B2/`. They read a local cache of the PDFs, which is not in the repository.

## Sources

All accessed 2026-12-24.

- FC1139-1, filed 2016-06-30, PDF, 1,862 pp, 115,506 KB: https://edocket.dcpsc.org/apis/api/Filing/download?attachId=18225&guidFileName=74df907f-5c31-4f1d-9173-d7cc623d318d.pdf
- FC1139-62, filed 2016-10-14, PDF, 513 pp, 271,933 KB: https://edocket.dcpsc.org/apis/api/Filing/download?attachId=20551&guidFileName=4dbc70a5-2c41-429e-8280-d8e5e46400d9.pdf
- DR1139-96, filed 2016-11-08, PDF, 277 pp, 110,479 KB: https://edocket.dcpsc.org/apis/api/Filing/download?attachId=22342&guidFileName=6c8d430c-6aa0-469d-9b1a-42d3471c29c3.pdf
- DR1139-92, filed 2016-11-08, PDF, 80 pp, 29,409 KB: https://edocket.dcpsc.org/apis/api/Filing/download?attachId=24613&guidFileName=f4873e67-1bb5-4554-bffe-717111801590.pdf
- DR1139-148, filed 2016-12-08, PDF, 95 pp, 3,962 KB: https://edocket.dcpsc.org/apis/api/Filing/download?attachId=26335&guidFileName=24e5137d-e91f-45bd-bb85-dea85dfe306f.pdf
- DR1139-149, filed 2016-12-08, PDF, 19 pp, 5,468 KB: https://edocket.dcpsc.org/apis/api/Filing/download?attachId=30565&guidFileName=82402987-acd0-429d-a525-84f62ad73980.pdf
- FC869-352, filed 1989-11-20, PDF, 385 pp, 15,237 KB: https://edocket.dcpsc.org/apis/api/Filing/download?attachId=33887&guidFileName=1b643cda-c6fc-436e-adfb-666d30889c20.pdf
- FC1150-1, filed 2017-12-19, PDF, 2,525 pp, 35,843 KB: https://edocket.dcpsc.org/apis/api/Filing/download?attachId=76974&guidFileName=af64f2b6-868b-46bf-a9cc-f2cc02b89edc.pdf
- DR1150-12, filed 2018-02-20, PDF, 2,843 pp, 44,430 KB: https://edocket.dcpsc.org/apis/api/Filing/download?attachId=77660&guidFileName=22cfd895-a46a-4a45-9270-ca1369f51649.pdf
- DR1150-19, filed 2018-02-27, PDF, 1,181 pp, 11,897 KB: https://edocket.dcpsc.org/apis/api/Filing/download?attachId=77714&guidFileName=e4ce2ba2-6bd7-4b8e-83f8-2e1c7c16524a.pdf
- DR1150-46, filed 2018-04-02, PDF, 8 pp, 1,140 KB: https://edocket.dcpsc.org/apis/api/Filing/download?attachId=78277&guidFileName=6fb057aa-1c02-4c72-9c62-fd07f964e998.pdf
- FC1017-862, filed 2019-12-17, PDF, 67 pp, 5,212 KB: https://edocket.dcpsc.org/apis/api/Filing/download?attachId=89220&guidFileName=0d689d38-3b01-44b2-8ec4-4750400d9eeb.pdf
- DR1156-216, filed 2020-03-18, PDF, 12 pp, 1,752 KB: https://edocket.dcpsc.org/apis/api/Filing/download?attachId=102109&guidFileName=b1a872d1-2aae-4ff4-8793-552d5d13115c.pdf
- FC1156-435, filed 2020-11-12, PDF, 2,830 pp, 106,380 KB: https://edocket.dcpsc.org/apis/api/Filing/download?attachId=109379&guidFileName=8d09ad0f-d0b6-4a26-af23-306dd351197e.pdf
- FC1017-886, filed 2020-12-14, PDF, 72 pp, 798 KB: https://edocket.dcpsc.org/apis/api/Filing/download?attachId=110342&guidFileName=583860b0-d760-41ee-897d-0618ea6dcf17.pdf
- FC1017-898, filed 2021-07-01, PDF, 66 pp, 758 KB: https://edocket.dcpsc.org/apis/api/Filing/download?attachId=125957&guidFileName=26b03117-0af4-410f-8fd9-9cbb0291a73f.pdf
- FC1017-936, filed 2022-07-18, PDF, 68 pp, 753 KB: https://edocket.dcpsc.org/apis/api/Filing/download?attachId=170809&guidFileName=5e925ef6-660a-4dad-8ceb-3bb02b00064f.pdf
- FC1017-967, filed 2023-07-03, PDF, 68 pp, 911 KB: https://edocket.dcpsc.org/apis/api/Filing/download?attachId=191699&guidFileName=5d878954-ad0f-4659-b223-7aad7a00daf7.pdf
- DRARDIR2024-01-E-2, filed 2024-06-06, PDF, 6 pp, 253 KB: https://edocket.dcpsc.org/apis/api/Filing/download?attachId=206527&guidFileName=cb768820-2758-4dae-8c48-7d4b528c1835.pdf
- FC1017-1009, filed 2024-07-01, PDF, 73 pp, 1,044 KB: https://edocket.dcpsc.org/apis/api/Filing/download?attachId=207490&guidFileName=8f623fc3-5c0f-4fdb-b655-f6e85e5252f3.pdf
- FC1176-396, filed 2024-12-09, PDF, 210 pp, 2,658 KB: https://edocket.dcpsc.org/apis/api/Filing/download?attachId=215363&guidFileName=8429c7c8-7e46-4ccc-9f88-1875395f98b7.pdf
- DR1176-166, filed 2025-05-09, PDF, 2,102 pp, 51,676 KB: https://edocket.dcpsc.org/apis/api/Filing/download?attachId=222790&guidFileName=3cb63ebd-f793-4089-bfab-9b2f2ef4cb6b.pdf
- DR1176-167, filed 2025-05-14, PDF, 20 pp, 405 KB: https://edocket.dcpsc.org/apis/api/Filing/download?attachId=223214&guidFileName=b5ef014f-84a7-44b1-804a-431bdcd08b05.pdf
- FC1017-1066, filed 2025-07-08, PDF, 75 pp, 1,204 KB: https://edocket.dcpsc.org/apis/api/Filing/download?attachId=225924&guidFileName=052467d8-eb6c-46d6-b9d9-51c879cb4ea7.pdf
- FC1149-58, filed 2025-11-13, PDF, 12 pp, 613 KB: https://edocket.dcpsc.org/apis/api/Filing/download?attachId=232858&guidFileName=5289d205-aba6-4614-9a14-d551772419a3.pdf
- DR1176-220, filed 2026-07-02, PDF, 634 pp, 14,228 KB: https://edocket.dcpsc.org/apis/api/Filing/download?attachId=246649&guidFileName=461ebc7c-714d-4ce3-9767-196f3c1531bd.pdf
- FC1017-1145, filed 2026-07-10, PDF, 79 pp, 723 KB: https://edocket.dcpsc.org/apis/api/Filing/download?attachId=247019&guidFileName=a0d08ca8-3be8-40c7-b64e-931473992943.pdf
- DR1176-260, filed 2026-09-21, PDF, 33 pp, 574 KB: https://edocket.dcpsc.org/apis/api/Filing/download?attachId=250405&guidFileName=01a675a0-052e-48ba-b6d9-2ad4fb4f23c9.pdf
- FC1183-75, filed 2026-12-03, PDF, 7 pp, 334 KB: https://edocket.dcpsc.org/apis/api/Filing/download?attachId=253813&guidFileName=f7d8e5d9-1349-4c5a-9112-611f6aab97fb.pdf
- ARDIR2026-01-16, filed 2026-12-21, PDF, 5 pp, 287 KB: https://edocket.dcpsc.org/apis/api/Filing/download?attachId=254174&guidFileName=03591ca1-48bc-457e-b909-b5127b514e3d.pdf
- DR1139-306, filed 2017-03-06, PDF, 16 pp, 4,382 KB: https://edocket.dcpsc.org/apis/api/Filing/download?attachId=24745&guidFileName=3d199135-c5a7-441a-b955-dfc100db3347.pdf
- DR1156-94, filed 2019-09-12, PDF, 25 pp, 386 KB: https://edocket.dcpsc.org/apis/api/Filing/download?attachId=87397&guidFileName=ceb0ef57-266e-4ba2-944c-92d5bc3bda05.pdf
- FC1139-192, filed 2017-03-22, PDF, 330 pp, 1,064 KB: https://edocket.dcpsc.org/apis/api/Filing/download?attachId=34320&guidFileName=fc4ff968-1462-4742-a422-1c4fed5e45e7.pdf
- DR1139-336, filed 2023-09-12, PDF, 8 pp, 218 KB: https://edocket.dcpsc.org/apis/api/Filing/download?attachId=193852&guidFileName=88a546ec-8315-41ae-965b-65591ef48fc4.pdf
- DR1139-333, filed 2023-08-21, PDF, 5 pp, 434 KB: https://edocket.dcpsc.org/apis/api/Filing/download?attachId=193169&guidFileName=67624a68-20eb-42d0-af8a-420549346b6f.pdf
- DR1156-72, filed 2019-08-22, PDF, 8 pp, 269 KB: https://edocket.dcpsc.org/apis/api/Filing/download?attachId=86679&guidFileName=5db2ddeb-0479-4780-94f3-d77de96e0424.pdf
- DR1156-168, filed 2020-01-21, PDF, 28 pp, 1,793 KB: https://edocket.dcpsc.org/apis/api/Filing/download?attachId=99939&guidFileName=416fe6da-6b8c-4ca4-8193-e305f6390d9e.pdf
- DR1156-110, filed 2019-09-20, PDF, 100 pp, 3,517 KB: https://edocket.dcpsc.org/apis/api/Filing/download?attachId=87564&guidFileName=c8e82786-8427-4253-985e-b8409882153d.pdf
- DR1156-173, filed 2020-01-21, PDF, 94 pp, 6,449 KB: https://edocket.dcpsc.org/apis/api/Filing/download?attachId=100085&guidFileName=40fff7e0-1217-46d9-b429-fafe2b158d22.pdf
- DR1139-115, filed 2016-11-14, PDF, 503 pp, 221,050 KB: https://edocket.dcpsc.org/apis/api/Filing/download?attachId=18234&guidFileName=be7da52d-f5d0-4e2b-bd1c-6125b7c2d608.pdf
- DR1139-50, filed 2016-10-21, PDF, 661 pp, 318,515 KB: https://edocket.dcpsc.org/apis/api/Filing/download?attachId=26505&guidFileName=131125ed-64a8-44dd-99bd-8c58be55bb5a.pdf
- FC1139-160, filed 2017-03-15, PDF, 1,117 pp, 214,302 KB: https://edocket.dcpsc.org/apis/api/Filing/download?attachId=30532&guidFileName=ccfa06b9-28ae-443a-8cae-3d493d339993.pdf
- FC1139-143, filed 2017-03-14, PDF, 1,753 pp, 141,885 KB: https://edocket.dcpsc.org/apis/api/Filing/download?attachId=30537&guidFileName=a91afceb-f354-483f-b509-ba108e813bf2.pdf
- FC1017-1028, filed 2024-10-02, PDF, 116 pp, 1,543 KB: https://edocket.dcpsc.org/apis/api/Filing/download?attachId=211664&guidFileName=cafc0f7b-2bbd-4b43-983e-9e45d8fb0b01.pdf
- FC1017-1070, filed 2025-07-29, PDF, 262 pp, 15,793 KB: https://edocket.dcpsc.org/apis/api/Filing/download?attachId=227228&guidFileName=a3d0b104-4866-4fc6-8513-148ee193bc09.pdf
- ARDIR2026-01-11, filed 2026-10-14, PDF, 28 pp, 369 KB: https://edocket.dcpsc.org/apis/api/Filing/download?attachId=251490&guidFileName=685d2848-fc15-4f37-b9ab-3c1904f30db2.pdf
- DR1150-23, filed 2018-03-06, PDF, 20 pp, 641 KB: https://edocket.dcpsc.org/apis/api/Filing/download?attachId=77916&guidFileName=cc774fa0-0847-4f11-9ea5-543c7d8a30db.pdf
- FC1176-371, filed 2024-08-12, PDF, 2,591 pp, 79,704 KB: https://edocket.dcpsc.org/apis/api/Filing/download?attachId=209148&guidFileName=939e7234-8f91-4a31-b3e5-b4c6441df75d.pdf
- DR1150-24, filed 2018-03-08, PDF, 809 pp, 7,910 KB: https://edocket.dcpsc.org/apis/api/Filing/download?attachId=77952&guidFileName=1adec7fb-d1ef-4fc3-8705-15e6aad97c54.pdf
- DR1150-36, filed 2018-03-13, PDF, 684 pp, 9,628 KB: https://edocket.dcpsc.org/apis/api/Filing/download?attachId=78003&guidFileName=9cb1b7a8-039c-4047-a518-2049cf0690a1.pdf

## Check

**Verdict: passed with corrections.** Fresh reviewer, 2026-12-24. Scripts: `analysis/D-B2-check/`. The extraction is accurate. The corrections concern what two tables cover, and privacy.

### Tables re-read against the source

| Table | Values compared | Errors |
|---|---|---|
| `annual_billing_determinants_2018_2025` | 200 of 200 | 0 |
| `transmission_peak_contribution_by_class_2019_2025` | 88 of 120 by script; the other 32 differ only in trailing zeros (2019 page read by eye) | 0 |
| `monthly_forecast_determinants_2025_2026` | 840 of 840 | 0 |
| `customers_by_substation_and_ward_2019_2025` | 219 of 219 rows, both filings; sums equal the printed DC totals in all seven years | 0 |
| `residential_and_mma_kwh_by_hour_2014_2016` | 432 of 432 | 0 |
| `large_customer_monthly_kwh_2016` | 3,041 GT-LV rows, January–November | 0 |
| `large_customer_demand_at_class_peak_2016` | 25 July re-derived: 839,936 kW over 2,812 points; 427,577 kW over 139 | 1 point: the table has 2,811 |
| `master_metered_accounts_units_and_usage` | 883 of 883 | 0 |
| `master_metered_units_by_usage_band_2014_2016` | 579 of 579 | 0 |
| `low_income_customers_and_credits`, `annual_totals`, `annual_kwh_per_customer` | all | 0 |
| `residential_contracts_by_schedule` | 60 of 60, by eye from the scan | 0 |
| `residential_survey_2015_dc` | floor area and income by ward, by eye | 0 |
| `residential_survey_2000_dc` | 256 of 646 matched the scan's text; the rest are unconfirmed because the text layer is poor. Several on p. 112 were read by eye and match | 0 found |
| `average_load_factor_by_rate_category` | 191 of 216 matched; the rest not resolved | 0 found |

Not re-read: `residential_and_low_income_accounts_monthly` (November 2026 only partly seen), `appliance_monthly_kwh_2015_model`, `dwelling_type_surveys`, `class_share_of_dc_peak_1988`.

### Problems

| Claim | What is wrong | Severity |
|---|---|---|
| Customers by substation: "Ward and city totals all match" | They match the printed totals, **not the class totals**. See below | Changes how it may be used |
| Hourly table: "two classes together run 3–5% above billed... losses may explain it" | Adding the classes hides opposite errors. See below | Changes a figure |
| "About 4,900 kWh per apartment in 2014" | Divides a partial class total by all apartments. Billed use is 318.6 GWh over 56,213 units (B05), **about 5,670 kWh** | Changes a figure |
| "About 8,700 per residential customer" | Mixes 2014 kWh with a later customer count. It happens to equal billed use (8,686) | Minor |
| "Account-like numbers... were not copied" | They are account numbers, and row order links them to the extracted rows. See Privacy | Privacy |

### Customers by substation and ward

- **What it is:** Pepco's count of customers behind each substation in the Annual Consolidated Report. Ward means the station's ward.
- **It does not sum to the classes.** Residential is 4–7% short every year.

| Year | Substation table | Schedule R average | EIA-861 | Table ÷ Schedule R |
|---|---|---|---|---|
| 2019 | 267,697 | 281,297 | – | 95% |
| 2020 | 274,545 | 289,501 | 290,466 | 95% |
| 2021 | 278,747 | 299,569 | 298,337 | 93% |
| 2022 | 284,182 | 305,510 | 306,464 | 93% |
| 2023 | 299,396 | 312,090 | 312,982 | 96% |
| 2024 | 305,584 | 318,410 | 318,780 | 96% |
| 2025 | 310,487 | 324,391 | 324,763 | 96% |

- Commercial runs the other way in 2025: 29,139 against 27,605 in EIA-861. We found no stated reason.
- **Use it for shares by substation, scaled to the class total.** Do not read ward growth from it: whole stations were moved, for example Station 25 (13,455 residential customers in 2023, none in 2024).

### Residential and master-metered kWh by clock hour

- **What it is:** a year of class kWh added up by clock hour. Not a sample and not an average day. Pepco says it was "extracted from hourly data for each customer obtained through the Company's Balancing and Settlement data base" (DR1150-12 p. 2837).
- **Residential runs 6.2, 6.6 and 6.8% above billed** (2014, 2015, 2016). That is close to the 6.1% energy loss factor in `../D2/loss_factors_by_class_2026.csv`, so the data probably include losses (our inference).
- **Master-metered runs 14.7, 8.1 and 5.9% below billed.** The table is probably missing accounts: the companion list has 883, against about 1,018 contracts in B2-12.
- **Can it serve as a load shape?** Yes, for the average daily shape by season. Divide by the total and scale to billed kWh. No for peaks, weekdays against weekends, or months. Which months are summer is not stated. Do not use the master-metered level.
- The peak in hour 21 and the ratios 1.75 and 1.29 are confirmed.

### Billing determinants against lane B and EIA-861

- GT-3A and GT-LV with MGT-LV equal B07 for 2019–2021. The 2022 gaps are 2% and 4%, as stated. For 2018 they are about 1%.
- All schedules, rebuilt with the first 30 kWh, add to 10,213 GWh for 2025 against 10,238 in EIA-861 (0.2%), and 10,127 against 10,227 for 2022 (1%).
- GT-3B had **one customer** in 2015–16 (B2-12). Its rows are probably one customer's use, though printed publicly.

### Usage bands and class peak

- GT-LV April equals July on 3,381 of 3,381 rows: confirmed. The eleven-month bands are the right repair.
- "Percentage of Units" is a share of accounts: confirmed. Differences from the 2014 column add to 5 points counting accounts and 44 counting units.
- 640 kWh or less: 90.2, 83.8 and 89.9%: confirmed.

### Confidential material

The three filings behind the hourly, large-customer and master-metered tables show no confidential stamp on the pages used. DR1150-19 has the word nowhere in its text. DR1150-12's cover letter says confidential portions were filed separately. The word appears elsewhere in the two DR1176 filings, not on the pages used.

### Privacy: can the account-level files identify a customer?

**Yes, both could. Keep both out of git and out of the product.** Neither holds a name, address or account number.

- **`large_customer_monthly_kwh_2016.csv`:** the source prints 3,622 ten-digit account numbers (pp. 19–22 and 334–436), one per customer, in the same order as the kWh rows. For GT-LV, December zeros line up on all 135 zero rows, and on only 80 if the list is shifted by one. **So `customer_number_in_source` is a working key to a real account number.** GT-3A has 157 of each; its order was not tested. The largest customers (148, 115 and 90 million kWh) could also be recognised by size.
- **`master_metered_accounts_units_and_usage.csv`:** 88 accounts have a unit count no other account has, 47 of them above 200 units. Matching unit counts to public property records could name the building.
- **Two files already meant for git also need a change:**
  - `large_customer_annual_kwh_bands_2016.csv` has bands with one, one and two customers, showing their exact kWh. Merge bands to at least five.
  - `large_customer_demand_at_class_peak_2016.csv` has `max_kw`, one service point's demand. Drop the column.

### What the synthesis may rely on

- **May:** class billing determinants, transmission peak shares, the usage bands once merged, class peak kW, hourly shapes (not levels), and substation counts as shares.
- **Must not:** `average_load_factor_by_rate_category_2014_2019.csv`; GT-LV April; the master-metered hourly level; substation counts as class totals; 79% as the share of flats.

### Not reached

DR1139-115 and DR1139-50 were not retried. The "not public" claims were not tested by new searches. The 59% statement (p. 1138), the forecast-miss percentages and the no-responsible-party counts were not re-opened.
