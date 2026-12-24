# DB. What Pepco's rate cases and tariff filings publish

**Check status: passed with corrections (see `## Check`).** Lane B. Access date 2026-12-24 for every source. Page numbers are PDF page numbers unless stated.

## Answer to the hypothesis

1. **Largely right for class-level data.** Customers, kWh and billed kW are public by month and rate schedule from 2009 to June 2023; average use per customer runs on to April 2026. The files agree with one another to the kilowatt-hour in most tests.
2. **Right, contrary to our belief, for bill distribution.** Pepco has filed monthly quartiles of residential use for four groups (2012) and a usage-band count for about 51,000 accounts (2017–18). No full or current distribution of the whole residential class was found.
3. **Right for apartments, but only master-metered ones.** Counts, dwelling units, kWh and peaks are public. Individually metered flats sit unseen inside Schedule R.
4. **Right for losses.** The full 2017 loss study is in a data response, by voltage and equipment type.
5. **Wrong for feeder load.** Pepco says it does not release hourly distribution load, for security reasons. Nothing in this lane carries a feeder key, so these tables set citywide control totals; they cannot place load on the grid.

## Status of each item the team planned to ask for

| Item | Public here? | What exists | What is still missing |
|---|---|---|---|
| Bill distribution | **Partly yes** | Monthly bottom quartile, median and top quartile for R, AE, RAD and RAD-AE, 2012 (B15); usage bands for three groups, 2017–18 (B01) | Current year; whole class in bands; any split by building type or place |
| Class hourly load | **Partly yes** | Highest kW and season kWh in each clock hour, 2017–2021, six classes (B12); four kinds of annual peak, 2018–2021 (B03); monthly peaks by class, 2014 (B02) | 8,760 hours. The public source for that is Pepco's supplier site (see `Q5a`) |
| Apartments | **Partly yes** | Master-metered: buildings, units, size bands, kWh, peaks (B02, B16–B18) | Individually metered apartments |
| Losses | **Yes** | Factors for demand and energy at each voltage; losses by equipment type (B04) | DC alone; the study covers Pepco's DC and Maryland system. Theft and other non-technical loss |
| Weather response | **Yes** | Coefficients and errors (B11); monthly sales actual and corrected, 2018–May 2023 (B19) | |
| Discount customers | **Yes** | Monthly counts 2016–February 2026 (B13); kWh split by heating type (B07, B19) | By ward or zip |
| Substation load | **Yes, yearly peak** | 31 stations by ward, 2017–2032 (B14) | Hourly |
| Feeder load, ratings, customers, building links | **No** | A refusal on the record (see "What Pepco has refused") | All of it |
| Vacant accounts | **No** | Nothing found | All of it |
| Solar by feeder | **No in this lane** | | Other lanes |

## Surprises

**1. Residential usage quartiles by month (B15).** In 2013 the District government asked for them in Formal Case 1103 and Pepco answered in full.

| 2012, kWh a month | Bottom quartile | Median | Top quartile | Class average |
|---|---|---|---|---|
| R, January | 243 | 489 | 867 | 689 |
| R, July | 419 | 838 | 1,397 | 979 |
| AE (all-electric), January | 389 | 705 | 1,183 | 897 |
| AE, July | 427 | 700 | 1,064 | 809 |
| RAD, January | 308 | 516 | 891 | see caveat |
| RAD-AE, January | 722 | 1,126 | 1,676 | see caveat |

- A quarter of ordinary residential customers used under 250 kWh in January 2012. The average is about 40% above the median, so a model that gives every home the average is wrong for most homes.
- Our estimate: the spread on a log scale is 0.85–0.94 for R and 0.67–0.82 for AE. A lognormal curve overstates the upper tail for R (average over median 1.48 implied, 1.33 actual), so do not adopt it untested.
- Caveats. The data are 14 years old. The averages come from a separate exhibit, and for the RAD groups they fall at or below the median, which suggests a different customer base. Do not fit RAD curves to them. Pepco's own attachments disagree on three medians (RAD-AE July is 888 in Attachment A and 586 in B and C). We used Attachment A, because 586 equals the bottom quartile.

**2. Accounts by usage band (B01).** A 2018 Commission staff record gives eight bands, 400 kWh or less up to over 1,000, for 17,190 residential customers outside RAD, all 18,588 RAD customers, and 15,099 owners with senior or disabled tax relief. About a quarter of each group used 400 kWh or less a month. The first group is a sample whose average (757 kWh) is above the class average, which a party questioned at the time (p. 2).

**3. Electric heating doubles the winter peak (B02).** Pepco's 2014 load research report is public and splits the residential class by heating type. At the 7 January 2014 system peak (hour ending 9 am) an all-electric customer drew 3.25 kW against 1.54 kW for an ordinary one; all-electric RAD customers drew 4.05 kW. Their own individual maxima averaged 6.87, 4.18 and 7.91 kW. This is measured, DC-specific evidence for heat-electrification runs. It describes 2014 equipment, mostly before today's heat pumps (our judgment).

**4. Hourly meter data for every master-metered apartment building was filed as public.** In August 2017 Commission staff asked for hourly use from January 2014 onward for every such building, with address, number of units and heating type. Pepco's "public response" supplied it on a CD (DR1139-321, pp. 1–2). The disc is not on the web docket and we have not seen it. If the Commission still holds it, about 1,000 buildings could be matched to addresses. This is the single best lead in the lane. **For the principal to decide:** whether to ask the Commission Secretary for it, since it is address-level data.

**5. A current usage histogram exists, but is stamped confidential.** The February 2026 minutes of a Formal Case 1149 conference are on the public docket. Slides 6–7 chart usage for about 15,000 senior and disabled credit customers but are marked "Confidential Information – For Internal Use Only". We did not digitise it. The unstamped minutes (p. 2) give a mean of 584 kWh and a median of 511. **For the principal to decide:** whether to use the slides.

**6. A new distribution is coming.** Order 23131 (29 July 2026, ¶21) makes Pepco file, by 1 March 2027 and yearly after, enrolment and average, median and quartile use for that credit programme.

## Is any bill-frequency table public?

**Yes: two partial ones (B15, B01), plus a building-level table for apartments (B16).** For the whole residential class today, no.

Where we looked:

| Place | Result |
|---|---|
| Rate case 1176 data requests (DR1176), 2023–2026 | AOBA asked for it: "The requested analysis has not been performed" (DR 4-18(b), DR1176-20 p. 21). OPC asked for hourly meter data by class: "not readily accessible" (DR 30-19, DR1176-255 p. 27). OPC asked for account-level bills with addresses: Pepco objected (DR 3-47, DR1176-19 p. 754). Usage by income and season: "have not been performed" (DR 3-35, p. 724) |
| Rate case 1176 filings | Bill-impact tables at set usage levels, no customer counts ((E)-10, 49 pp); about ten sample bills per class and month ((E)-13) |
| Rate case 1156 data requests, 2019–2023 | None |
| Rate case 1139 data requests and selected filings, 2016–2017 | Percentage bill change for all 1,014 master-metered accounts, one line per percent (PEPCO (G)-4, FC1139-72 pp. 49–50) |
| Rate case 1103 data requests, 2013–2014 | **B15.** Also PEPCO (I)-4 p. 1a (FC1103-203 p. 4): share of customers by size of bill increase, with mean and standard deviation of kWh. The "bill frequency analysis" spreadsheet behind it was requested (DR1103-44, question 17-12); we did not find the reply |
| Rate case 1087 data requests, 2011–2012 | OPC asked for use in ten equal groups (DR1087-40); no reply with the table found |
| Formal Case 1149 (senior and disabled credit) | **B01**, and the stamped slides above |
| BSA, RAD, SOS and other rider dockets | None |

We searched the text of about 1,980 public documents. Two limits: some older files are scans with little or no readable text, and 18 large FC1139 responses (over 25 MB each) were not opened. FC1139-1, the 2016 application, would not download.

## Access recipe

The e-docket is a web page over an open interface. No login is needed. Base: `https://edocket.dcpsc.org/apis/api/`

1. **All case numbers:** `Case/GetAllCasesNumbers` (42,307).
2. **Filings in a case:** `Filing/GetFilings?caseNumber=FC1176&isAdmin=false&orderByColumn=receivedDate&sortBy=desc&recordsToSkip=0&recordsToShow=1000&searchThruPDF=false`. Without `recordsToShow` the list comes back empty. Add `keywords=` in place of `caseNumber` to search descriptions across all cases.
3. **Attachments:** `Filing/getAttachmentsByFilingId?filingId=<id>`.
4. **Download:** `Filing/download?attachId=<id>&guidFileName=<guid>.pdf`.

- **Data requests sit in their own dockets.** Replace `FC` with `DR`: DR1176 (264 filings, 40 confidential), DR1156 (458, 58), DR1139, DR1103, DR1087. A search on the FC number alone misses them.
- Large files sometimes return a 21-byte "Internal server error". Fetch them one at a time and retry.
- The "search through PDF" switch did not work: it gave the same count (308) with and without it on a test phrase.
- **No native spreadsheets are on the docket.** All 776 FC1176 attachments are PDFs. Exhibits K-3, K-4, K-5, K-7 and K-9, and responses marked "Electronic Only", are on Pepco's eBridge site, which needs an email request and login. We did not try it.
- Scripts are in `analysis/D-B/`.

## Catalogue

All rows are public and unredacted unless noted. "Citywide" means Pepco's DC customers. No row has a feeder, ward, zip or building key unless noted.

| ID | Title; docket and page; date | File and URL | Measures and units | Granularity | Keys, spelled as in source | How often; earlier years | Model use and join | Quality notes |
|---|---|---|---|---|---|---|---|---|
| B01 | Usage distribution across population groups; FC1149-22 p. 9; 2018-03-27 | PDF, 13 pp, 1,545 KB https://edocket.dcpsc.org/apis/api/Filing/download?attachId=78162&guidFileName=8417acc2-eadf-459f-bd03-0ca074efbf21.pdf | Accounts, share, average kWh by monthly usage band | Citywide; one period, 2017–18; 3 groups × 8 bands | "Non-RAD", "RAD", "Property Owner" | Once | Bill spread; RAD group joins B13 | First group is a sample. Page 11 also charts senior RAD target numbers by ward: 1,070; 994; 2,067; 4,128; 3,559; 1,846; 3,050; 1,376 for Wards 1–8 |
| B02 | Load Research Report 2014; PEPDLPR2015-01-3 pp. 6–17; 2015-06-25 | PDF, 19 pp, 871 KB https://edocket.dcpsc.org/apis/api/Filing/download?attachId=49494&guidFileName=9f70b3a5-e727-4b6a-8080-664ed6c8d159.pdf | kWh, customers, system-peak kW, class-peak kW, sum of customers' own maxima, load factors | Citywide; 12 months of 2014; about 22 classes | `MMA-AE`, `MMA-R`, `RAD`, `RAD-AE`, `R`, `AE`, `GS-LV` | Yearly plans back to 2009 (FC869, FC1103). No report found after 2015 | Heating split, apartments, diversity; joins B07 by class | Scan. A confidential twin was filed the same day (PEPDLPR2015-01-4) |
| B03 | Class demand allocators; AOBA DR 3-10, DR1176-11 pp. 12–86; 2023-06-20 | PDF, 115 pp, 1,613 KB https://edocket.dcpsc.org/apis/api/Filing/download?attachId=191428&guidFileName=b86c31e2-c1d4-48e8-8932-ac1c19577418.pdf | Coincident, class, area and summed customer peaks, kW; customers; efficiency factors; meters by rate code | DC and Maryland; yearly 2018–2021 | `RESIDNTL`, `RAD`, `MMA`, `GS-LV`, `GTHV<69KV`; meter codes `PDRS_AE`, `PDRS_R`, `PDRS_MMA` | Each rate case; 2015 values in DR1156-38 | Class peaks; code map to schedules on p. 66 | Totals printed only for 2018 |
| B04 | 2017 Analysis of System Losses; AOBA DR 6-15 Att. B, DR1176-25 pp. 1402–1449; 2023-07-26 | PDF, 1470 pp, 11,947 KB https://edocket.dcpsc.org/apis/api/Filing/download?attachId=192317&guidFileName=083e738d-3f80-446c-a20a-dc1f3a9d6a7d.pdf | Loss factors; MW and MWh by equipment; transformer counts and loading | Pepco DC and Maryland together; 2017 | `Primary`, `Secondary`, `69 kV`, `34 kV` | About every few years; dated May 2020 | Losses | Technical losses only. Pages 1448–1449 are headed "Kentucky Power", a template slip; the numbers match Pepco's |
| B05 | Annual sales and customers; Staff DR 2-1, DR1176-124 p. 3; 2024-06-28 | PDF, 8 pp, 373 KB https://edocket.dcpsc.org/apis/api/Filing/download?attachId=207459&guidFileName=ad523e0b-8073-4144-a08c-28e7882770f0.pdf | kWh, average customers | Citywide; 2014–2023; 7 schedules | `R`, `MMA`, `GS-ND`, `GS-D`, `MGT-LV`, `GT-LV`, `GT-3A` | Once | Control totals; joins B07 exactly | |
| B06 | Billing determinants by block; AOBA DR 4-44, DR1176-20 pp. 52–55; 2023-07-21 | PDF, 60 pp, 685 KB https://edocket.dcpsc.org/apis/api/Filing/download?attachId=192218&guidFileName=e63e50f4-2d56-4675-8b6c-eedf6f06c3b9.pdf | Customers, kWh in first 400 and above, kW | Citywide; monthly 2021–2022; RAD and non-RAD | `1st 400 kWh`, `Excess kWh` | Each rate case | Bill spread check | |
| B07 | Historical billing determinants; AOBA DR 12-38, DR1176-95 from p. 71; 2023-11-16 | PDF, 133 pp, 2,351 KB https://edocket.dcpsc.org/apis/api/Filing/download?attachId=196097&guidFileName=8bd4d986-3f0e-48f1-bc0b-1953947e060a.pdf | Customers, kWh, billed kW | Citywide; monthly January 2009–June 2023; 17 schedules | `Pepco DC Residential All Electric Svc`, `Pepco DC Master Metered Account` | Once; the longest series found | Calibration backbone | Forecast July–December 2023 is also there, not extracted |
| B08 | Monthly BSA filing; PEPBSAR2026-01-E-18; 2026-11-30 | PDF, 9 pp, 276 KB https://edocket.dcpsc.org/apis/api/Filing/download?attachId=253732&guidFileName=ff2bf781-f7e1-4907-a380-3eafe06efbfd.pdf | Customers, billed distribution revenue, US$ | Citywide; monthly, latest October 2026 | `R`, `MMA`, `GS ND`, `GS 3A` | **Monthly.** Dockets PEPBSAR by year | Current customer counts | No kWh. MMA counts dwelling units |
| B09 | BSA annual reports; PEPBSAR2024-01-E-5, 2025-01-E-4, 2026-01-E-8 | PDF, 8 pp, 437 KB https://edocket.dcpsc.org/apis/api/Filing/download?attachId=203685&guidFileName=d3f2a6c0-dafc-487b-ab37-e87bade71f07.pdf; PDF, 8 pp, 280 KB https://edocket.dcpsc.org/apis/api/Filing/download?attachId=221891&guidFileName=bf81db70-1996-4c50-889f-d69ee81539f8.pdf; PDF, 11 pp, 336 KB https://edocket.dcpsc.org/apis/api/Filing/download?attachId=241490&guidFileName=e0d2e948-8191-4138-b977-ed15bdcd8993.pdf | kWh due to weather | Citywide; monthly 2023–2025 by schedule | `DCRES`, `DCMMA`, `DCGSND` | Yearly, in April | Weather adjustment | |
| B10 | PEPCO (4E)-3; FC1176-625 pp. 237–243; 2026-05-28 | PDF, 471 pp, 12,363 KB https://edocket.dcpsc.org/apis/api/Filing/download?attachId=243539&guidFileName=055ee18c-19b8-4f70-806d-65e3b8ab0872.pdf | kWh and billed kW per customer | Citywide; monthly January 2017–April 2026 | `R`, `MMA`, `GS ND`, `GS HV` | Once | **Extends B07 to 2026** | R is wrong before 2018 against B07; GT-3A kW is negative in November 2022 |
| B11 | Sales forecast documentation PEPCO (K)-1; FC1176-368 pp. 2011–2017; 2024-08-12 | PDF, 2432 pp, 28,162 KB https://edocket.dcpsc.org/apis/api/Filing/download?attachId=209145&guidFileName=5d3b6ca4-24f2-40c2-8eb6-41198d444ccf.pdf | Weather coefficients | Citywide; two class groups daily, seven models monthly | `HDD60`, `TDD65` | Each rate case | Weather response | TDD uses a temperature-humidity index, not dry-bulb |
| B12 | PEPCO (E)-12 load charts and (E)-13 sampled bills; same file, pp. 980–991 | PDF, 2432 pp, 28,162 KB https://edocket.dcpsc.org/apis/api/Filing/download?attachId=209145&guidFileName=5d3b6ca4-24f2-40c2-8eb6-41198d444ccf.pdf | Highest kW and season kWh by clock hour; sample bills, kWh and kW | Citywide; 2017–2021, summer and winter; about 10 bills per class and month | `Residential`, `MGT LV`, `GT LV`; `R`, `AE`, `GSND` | Once | Hourly shape check | Values read from chart lines. Sample bills are not representative |
| B13 | RAD surcharge filing; PEPRADR2026-01-E-2 pp. 20–26; 2026-04-30 | PDF, 34 pp, 1,123 KB https://edocket.dcpsc.org/apis/api/Filing/download?attachId=242133&guidFileName=8cee58e6-901e-4e54-8030-9e001c14e16c.pdf | RAD customers; delivery kWh; forecasts to May 2027 | Citywide; customers monthly 2016–February 2026; kWh monthly 2021–April 2026 | `RAD`, `Residential`, `Small Commercial` | Yearly; PEPRADR dockets | Discount customers | 2021–2025 totals differ a little from B07 (see joins) |
| B14 | Loads by ward; DCG DR 5-1 and 5-2, DR1176-53 pp. 3–7; 2023-09-19 | PDF, 44 pp, 1,014 KB https://edocket.dcpsc.org/apis/api/Filing/download?attachId=194087&guidFileName=1fbdbae1-1e84-412a-86d5-dcc0c20cbb26.pdf | Peak MVA | **Substation and ward**; yearly 2017–2022, forecast 2023–2032 | `Sub. Number` 10, 129, `Sta. 'B'` | Annual report has the same stations | Grid layer; joins lane A by station number | A ward here is where the station stands. It serves customers in other wards too (our reading) |
| B15 | Usage quartiles; DCG DR 1-5 to 1-7, DR1103-109 pp. 27–59; 2013-07-15. Averages: PEPCO (I)-4, FC1103-203 pp. 3–5; 2013-11-07 | PDF, 67 pp, 1,126 KB https://edocket.dcpsc.org/apis/api/Filing/download?attachId=32983&guidFileName=d36ddaeb-e9f8-4526-9152-e06e1d2b198c.pdf; PDF, 53 pp, 7,475 KB https://edocket.dcpsc.org/apis/api/Filing/download?attachId=26777&guidFileName=09570b47-222b-4ade-aba4-4f7460a58635.pdf | Bottom quartile, median, top quartile, average, kWh | Citywide; monthly 2012; 4 groups | `Residential`, `All-Electric`, `RAD`, `RADAE` | Once | **Bill spread** | See Surprise 1 |
| B16 | MMA size bands and bill impacts; FC1139-72 pp. 23–24, 47, 49–50; 2016-11-22 | PDF, 104 pp, 19,466 KB https://edocket.dcpsc.org/apis/api/Filing/download?attachId=19024&guidFileName=bb5542d4-e2b0-45d2-b34e-9f2c40c94627.pdf | Accounts by number of dwelling units; bill change by account | Citywide; 2016; 1,014 accounts | `1-20`, `21-100`, `101-250`, `>250` | Once | Apartment building sizes | |
| B17 | Units per account; AOBA DR 5-3 follow-up, DR1139-126 pp. 4–7; 2016-11-21 | PDF, 10 pp, 2,324 KB https://edocket.dcpsc.org/apis/api/Filing/download?attachId=18774&guidFileName=b30b5d81-62dc-4170-86ee-cea228a7a595.pdf | Average, least and most units by band; MMA kWh by month | Citywide; test year | as B16 | Once | As B16 | Scan. Monthly MMA-AE kWh has negative entries; do not use |
| B18 | MMA kWh and units; AOBA DR 2-11, 2-12, DR1139-35 pp. 30–35; 2016-10-11 | PDF, 44 pp, 10,946 KB https://edocket.dcpsc.org/apis/api/Filing/download?attachId=26223&guidFileName=cff109a7-08cb-4efc-aeaf-bacef47dc1a0.pdf | kWh, accounts, dwelling units | Citywide; yearly 2011–2015 | `MMA-R`, `MMA-AE` | Once | Use per apartment | |
| B19 | Weather-corrected sales; OPC DR 3-9, DR1176-19 pp. 40–46; 2023-07-13 | PDF, 758 pp, 31,766 KB https://edocket.dcpsc.org/apis/api/Filing/download?attachId=191964&guidFileName=4a472d29-a362-46b2-b16e-bf6726e5ed5a.pdf | kWh actual, corrected, and the difference | Citywide; monthly January 2018–May 2023; 19 classes, 2 subtotals and a total | `DCR`, `DCAE`, `DCRADR`, `DCRADAE`, `DCMMA`, `DCMET**` | Each rate case | Normalised targets **by heating type and discount** | |
| B20 | MMA hourly meter data; Staff DR 15-1, DR1139-321; 2017-08-15 | PDF, 5 pp, 1,146 KB https://edocket.dcpsc.org/apis/api/Filing/download?attachId=45132&guidFileName=5d82f597-6b3e-481d-a1d8-51cbd1e66d72.pdf (cover only) | Hourly kWh | **Building**, with address and units; 2014 to mid-2017 | `SERVICEPOINTID`, address | Once | Apartment load shapes; joins by address | Data on a CD, not on the docket. Not seen |
| B21 | Technical conference minutes; FC1149-64; 2026-02-26 | PDF, 19 pp, 1,259 KB https://edocket.dcpsc.org/apis/api/Filing/download?attachId=238574&guidFileName=fbc853f3-a75f-4d61-8710-9d6f12664bcb.pdf | Usage histogram, arrears, zip-level enrolment maps | Citywide; about 15,000 customers | zip | Yearly from 2027 | Bill spread | Slides 6–7 stamped confidential. A linked data file (slide 18) was not followed |
| B22 | Supplier load profiles notice; FC945-614; 2001-05-02 | PDF, 3 pp, 141 KB https://edocket.dcpsc.org/apis/api/Filing/download?attachId=15229&guidFileName=fa30e278-9eee-4c76-90c5-5ce4f4183581.pdf | Lists profile codes | Citywide by class | `DRTM`, `RDNS` (no electric heat), `RDSH` (electric heat), `MMA1` | Pepco's supplier site, then updated monthly | Shows hourly profiles are split by heating type | 2001 codes |

Seen and not extracted: monthly system peaks 2010–2022 (DR1176-58); LIHEAP counts (DR1176-35); substation weather adjustment method (DR1176-61 pp. 175–181); conditional demand analysis (PEPCO (E)-16, FC1176-368 p. 1181); monthly BSA calculations 2017–2024 with kWh (FC1176-625, (4E)-4 on); vendor demographic segments (DR1176-19 pp. 727 on).

## Extracted tables

In `data/pepco-public/B/`; columns are in `data_dictionary.md`.

| File | Source | Check against the source |
|---|---|---|
| `monthly_billing_determinants_2009_2023.csv` | B07 | Classes add to the printed total in all 522 metric-months |
| `monthly_average_use_by_class_2017_2026.csv` | B10 | Times customers, within 0.05% a year of B07 for 2018–2023, except GT-LV 2019 (−1.2%), GS-LV 2019 (−0.2%) and MGT-LV 2019 (+0.1%). **R 2017 is 9.9% low: use B07 for 2017** |
| `monthly_sales_actual_weather_corrected_2018_2023.csv` | B19 | Annual totals match to 3 kWh; actual plus correction equals corrected in every row |
| `annual_class_sales_customers_2014_2023.csv` | B05 | No total printed; equals B07 for 2017–2021 |
| `billing_determinants_blocks_rad_2021_2022.csv` | B06 | Every row adds to its printed annual total |
| `residential_usage_quartiles_by_month_2012.csv` | B15 | Averages add to the printed annual figure for three groups; one is 1 kWh off |
| `residential_usage_distribution_2018.csv` | B01 | Accounts and weighted averages match all three printed totals |
| `load_research_2014_residential_apartments.csv` | B02 | Read by eye from a scan. 72 rows, five arithmetic identities each: 359 of 360 pass, and the other is rounding (0.07%). Six classes only |
| `apartment_buildings_master_metered.csv` | B16–B18 | Accounts add to 1,014. Bands times average units give 55,513 against 56,970 reported units (−2.6%) |
| `class_hourly_load_profiles_2017_2021.csv` | B12 | Residential energy within 0.15% of billed class energy, 2019–2021 |
| `class_peak_demands_2018_2021.csv` | B03 | 2018 matches the printed totals; later years print none |
| `loss_factors_2017_study.csv` | B04 | Segments add to 309.28 MW and 1,014,946 MWh; printed 309.29 and 1,014,947 |
| `weather_response_coefficients_fc1176.csv` | B11 | Weights add to 1.000 in all four groups |
| `weather_effect_kwh_by_class_2023_2025.csv` | B09 | Matches printed totals exactly in all three years |
| `rad_customers_2016_2026_and_delivery_sales_2021_2026.csv` | B13 | Latest 12-month average is 22,886, as printed; sales rows add across |
| `monthly_customers_and_billed_revenue_2025_2026.csv` | B08 | Customers exact; revenue within US$2 |
| `meters_by_rate_category_2021.csv` | B03 | 934,048 meters, as printed |
| `substation_peak_load_by_ward_2017_2032.csv` | B14 | Every ward subtotal matches |
| `sampled_bills_e13.csv` | B12 | No total printed |

What they show:

- **All-electric homes have become more common and use less.** Average AE customers rose from about 50,300 (2009) to 74,900 (2022), while use fell from 9,622 to 7,739 kWh a year (B07).
- **Master-metered apartments** use 5,300–5,700 kWh per flat a year (2011–2015, B18). Half the accounts have 20 units or fewer; 46 have over 250. Per flat, the class peaked at about 1.2 kW in summer and 0.7 kW in winter 2014 (our division of B02 by B18 units).
- **Diversity.** Citywide residential peak is about 0.3 of the sum of customers' own maxima; for master-metered buildings it is 0.8–0.9 (B03). A single customer's peak cannot be scaled up by count.
- **Losses.** Multiply energy at the meter by 1.0336 to reach the distribution system's inlet for secondary customers; for peak demand, 1.0467 (B04, p. 1406). Line transformers are the second-largest energy loss, 249,965 MWh, after transmission.
- **Discount customers.** Counts ranged from 13,142 (May 2021) to 28,803 (January 2023) and stood at 21,632 in February 2026 (B13). This may explain part of the team's 17,000 against 26,000 mismatch: both levels occur, in different months.

## Joins tested

| Join | Key | Result |
|---|---|---|
| B07 to B05 | schedule, year | Exact for 2017–2021 |
| B07 to B06 | schedule, month | Exact annual totals, 2021 and 2022 |
| B07 to B19 | `All Electric Svc` = `DCAE` + `DCRADAE` | Exact, 2018–2022 |
| B07 to B10 | schedule, month | Good, with the 2017 exception above |
| B07 to later total (AOBA DR 17-14, DR1176-260) | year | 2020 total 9,830,671,737 kWh, exact |
| B02 to B05 | class, 2014 | Load research R classes total 2,025 GWh without time-metered customers; billed R 2,078 GWh. Close, but calendar and billing months differ |
| B02 to B18 | MMA-R, 2014 | 308.3 GWh against 311.1 GWh (−0.9%) |
| B13 to B07 | RAD kWh, 2022 | **Do not match:** 243.2 GWh against 236.8 GWh |
| B03 Att. U to B07 | R kWh, 2021 | **Do not match:** 2,131.7 GWh against 2,286.7 GWh. Cause not found; use B07 |
| Class code to schedule | B03 p. 66 | Works. Three naming systems: `RESIDNTL`, `Pepco DC Residential Svc`, `PDRS_R` |
| MMA counts | | **Two units of count.** Billing files count flats (about 51,400); load files count buildings (about 960–1,000) |
| Any table to feeder or building | none | Impossible, except B14 by station number and B20 by address |

## What Pepco has refused

- **Feeder and substation hourly load:** "The Company does not release distribution hourly load profiles for security reasons" (DCG DR 5-35, DR1156-173 p. 50; https://edocket.dcpsc.org/apis/api/Filing/download?attachId=100085&guidFileName=40fff7e0-1217-46d9-b429-fafe2b158d22.pdf). It says it has hourly data on most feeders.
- **Peak-day load and rating for each circuit:** objected (DCG DR 5-36, same file, p. 51).
- **Hourly normalised load by feeder:** "not yet available" in June 2020; planned from the 2021 forecast (OPC DR 57-4, DR1156-340 p. 5; https://edocket.dcpsc.org/apis/api/Filing/download?attachId=105056&guidFileName=bed986d5-85d2-4b7c-9d3c-0a2576c8352c.pdf).
- **Monthly class peaks 2018–2022:** "not readily available" (OPC DR 3-26 and 3-27, DR1176-19 pp. 149–150).

This changes the advice: a plain request for feeder hours will likely be refused again. A data agreement, or aggregated or scaled shapes, has a better chance (our judgment).

## Still missing

1. Current bill distribution for the whole residential class.
2. Individually metered apartments, vacant accounts, and usage by ward, zip or income.
3. Feeder data of every kind.
4. Class load by hour for 2022 onward in the rate cases. A rate-design consultant noted that 2022–2024 data would help (FC1176-448 p. 22).
5. Pepco's spreadsheets, held on eBridge.

## Log of attempts

- Listed and screened FC1176 (749 filings), DR1176, DR1156, DR1139, DR1103, DR1087, FC1149, FC1017, and the BSA and RAD dockets. DR1149 and DR1182 are empty.
- Filings flagged confidential were listed, never downloaded: DR1176 40, DR1156 58, DR1139 40, DR1103 28, DR1087 5, FC1176 14.
- **Failed downloads** (21-byte error on repeat): FC1139-1; FC1176-368 as a fresh copy (we used a copy the team already held).
- **Skipped for size:** 18 DR1139 responses over 25 MB, among them OPC sets 1–3, 6, 9, 13 and 15–17 and Staff set 2.
- **Unreadable without character recognition:** FC1139-56 and several short scans.
- **Not opened:** the FC1156 application; the eBridge site; `www.pepco.com`.
- **Refused by the session's network:** `cdn.jsdelivr.net`, `cdnjs.cloudflare.com` (page code only, not needed).
- FC1156 and FC1176 texts were searched by pattern. Only the pages cited were read closely.

## Sources

Every document cited is in the catalogue with its link, plus:

- DR1176-255 (2026-09-21) https://edocket.dcpsc.org/apis/api/Filing/download?attachId=250398&guidFileName=24a9005b-b865-4eab-85bd-c4c20db4a9f9.pdf
- DR1176-260 (2026-09-21) https://edocket.dcpsc.org/apis/api/Filing/download?attachId=250405&guidFileName=01a675a0-052e-48ba-b6d9-2ad4fb4f23c9.pdf
- DR1176-13, AOBA's request (2023-06-30) https://edocket.dcpsc.org/apis/api/Filing/download?attachId=191650&guidFileName=072ff715-6979-4a65-a78a-66c3c18da681.pdf
- FC1149-68, Order 23131 (2026-07-29) https://edocket.dcpsc.org/apis/api/Filing/download?attachId=247643&guidFileName=4ba65e50-e736-48ca-939c-c8cedd8facf3.pdf
- FC1176-448, rate design working group (2025-04-24) https://edocket.dcpsc.org/apis/api/Filing/download?attachId=222166&guidFileName=e9074ae1-8a6b-4176-8c9a-605f4f42f7f6.pdf

## Check

Independent check, 2026-12-24. All 31 PDFs linked above were downloaded again and read separately from the first extraction. EIA files came from www.eia.gov. Scripts: `analysis/D-B-check/`.

- **Verdict:** passed with corrections. The tables are accurate copies of the filings. Several readings of them need changing, listed below.
- **Claims checked:** the source page behind 20 of the 22 catalogue rows was opened (all high-value ones). B11 was checked for table values only; the B22 code list was not read. All 19 CSV files were tested, at different depths.
- **Not checked:** the size of the text search ("about 1,980 documents"); the confidential-filing counts; replies in DR1087, and DR1103-44; DR1176-260; FC1176-448; the chart-reading of B12 beyond class peaks and one page by eye; Pepco's eBridge site.

### Problems

| Claim | What is wrong | Severity |
|---|---|---|
| "All-electric homes have become more common" (B07) | True only to 2017. AE was 22.7% of residential accounts in 2009, 27.8% in 2017 and **24.5% in 2022**. AE accounts have stood still at about 74,900 since 2018 while the rest of the class grew by about 32,000. The flat count suggests new electric homes may no longer be put on AE (our inference; not verified). Do not use AE counts as a count of electrically heated homes after 2017 | Changes the answer for electrification |
| RAD averages at or below the median "suggest a different customer base" (B15) | The fault is in the averages exhibit, not shown to be in the quartiles. For R and AE the exhibit's averages equal B07 **excluding RAD** to the kWh in all 12 months, so those averages are for non-RAD homes. For RAD it does not match B07: January is 654 in the exhibit and 747 in B07; July 814 and 1,049. Against B07, RAD average over median is 1.28, which is plausible. RAD-AE is 1.62, with the average above the top quartile in all 12 months, which is not | Changes a figure: use B07 averages for RAD; still do not fit RAD-AE |
| MMA size bands "−2.6%" short of 56,970 units | Wrong comparison. 56,970 is the 2015 yearly average. The same filing gives 55,532 units for the 1,014 accounts (DR1139-126 p. 2). Bands times averages give 55,513: **within 0.03%** | Changes a figure (for the better) |
| `apartment_buildings_master_metered.csv`, "2015" kWh | The 2015 kWh is the rate-case test year, **April 2015–March 2016**: the 12 monthly values on DR1139-126 p. 4 add to it exactly, for both MMA-R and MMA-AE, and B07 for those months gives the same 324,096,713. The unit counts are calendar 2015. Calendar-2015 kWh is 321,325,739 (B07), 0.9% less | Changes a figure |
| Same file, average units by band labelled `MMA-R` | The source heading is "MMA". The separate MMA-AE rows (11, 60 and 133 units per account) were left out | Minor |
| "5,300–5,700 kWh per flat" | Right for MMA-R only. MMA-AE swings from 5,362 to 10,826 on 12–13 accounts, too few to use. For all MMA, use fell to **4,874 kWh per flat in 2022** on 52,647 flats (B07) | Changes a figure if used today |
| B07 detail rows, 2009–2016 | `Pepco DC Residential Service` kWh is a dash in the source and **0 in the CSV** for all 96 months. It is missing, not zero. Get it by subtraction: Residential Svc less AE less time-metered. The 2009 "Total Detailed Commercial" customer row (39,814) also conflicts with the main table (17,326) | Would mislead a user |
| B13 discount customers | 66 of 90 months agree with B07. The rest differ, by up to 32% (September 2018: 18,617 against 14,112). November 2022 repeats September's 24,341; B06 and B07 both give 28,702. All of 2016 differs. **Prefer B07 to June 2023** and B13 after that | Changes a figure |
| "Multiply energy at the meter by 1.0336 to reach the distribution system's inlet" | The factor is right but the inlet is where 69 and 34 kV lines leave the transmission system. **At the feeder head** our product of the study's steps is about 1.022 for energy and 1.031 for peak | Changes a figure in a feeder model |
| B01 "one period, 2017–18" | No period is printed. The source is minutes of a March 2018 meeting. The first group also excludes the senior/disabled group, not only RAD | Minor |
| B01 "senior RAD target numbers by ward" | These are the original senior/disabled target group (they add to 18,090, the "about 18,000" in the minutes), not RAD customers | Minor |
| B12 "2017–2021, six classes" | MGT-LV and GT-LV have 2019–2021 only | Minor |
| B20 "Hourly meter data for every master-metered building was filed as public" | The cover letter says "public response" and points to Attachments A–D. It does not list their contents, so whether the disc has addresses is unconfirmed. "About 1,000 buildings" are accounts | Minor; soften |
| Feeder load: "Nothing" | See "Found public" below | Changes a statement |

### The five points the check was asked to test

**1. Usage quartiles and bands: they cannot support a claim about who pays more under a rate change today.**

| | Quartiles (B15) | Bands (B01) |
|---|---|---|
| Population | R, AE, RAD, RAD-AE separately. The matching averages for R and AE exclude RAD. The filing does not say how zero, part-month or vacant bills were treated | 17,190 sampled homes, 18,588 RAD, 15,099 owners with senior/disabled tax relief |
| Period | Each month of 2012 | Not stated; filed March 2018 |
| What is missing | Income, building type, place, and any link between one month and the next for the same home | The same, plus how the sample was drawn. Its average (757) is above the class average (675, minutes p. 2) |
| Rate schedule | Rates proposed in 2013 (minimum charge for the first 30 kWh, then 370, then the rest) | None |

They can support: use is widely spread; in 2012 RAD homes used **more** at the median than other R homes in every month (516 against 489 in January, 944 against 838 in July). So low income must not be read as low use. They cannot show today's winners and losers.

*Better current evidence is already in B06.* It gives, for the **whole** R class by month in 2021–2022, customers, kWh in the first 400 and kWh above it, with RAD and non-RAD totals. The present tariff has the same 400 kWh step (lane E tariff table: 1.982 cents, then 3.952 winter or 5.659 summer, plus $18.09 a month). In 2022 RAD homes averaged more than others in every month but June. A lognormal curve fitted by us to B06 gives a spread of 0.68–0.98 and a January 2022 median near 510 kWh. That is an estimate from two numbers a month, with no test against real bills. The finding should say that partial whole-class evidence for 2021–2022 exists.

**2. Master-metered apartments.** Every annual count, unit and kWh value matches the scans, with the corrections above. Billing "customers" are flats; load files count accounts.

**3. Loss factors.** All 38 values match. Segments add to 309.28 MW and 1,014,946 MWh, as stated. They cover Pepco DC and Maryland, 2017, technical losses only. No newer study existed in July 2023 (DR1176-25 p. 1401).

**4. Monthly class kWh against EIA-861M, January 2009–June 2023 (174 months).**

| Test | Result |
|---|---|
| Yearly total, B07 against EIA for DC | Within 1.3% in every full year but 2016 (−2.9%); most within 0.8% |
| Single months, total | Median gap **6.1%**; one in ten above 13%; worst +23% (March 2015) |
| Single months, residential | Up to 58% apart, but mostly a definition change: see below |
| Residential customers | R equals EIA to within one customer a year, 2009–2014 |

- *Why months differ.* B07 is by billing month. About half of each B07 month matches EIA's previous month (fitted weights 0.47 same, 0.53 previous); allowing for that cuts the median gap from 6.2% to 3.4%.
- *Definition change.* EIA "residential" equals R alone to 2014 and **R plus master-metered from 2015**.
- **Do not calibrate calendar-month or weather-driven loads to B07 months as they stand.** Yearly totals are safe.

**5. The refusal on feeder load.** Confirmed word for word. Formal Case 1156, response to DC Government Data Request 5, Question 35, DR1156-173, PDF p. 50 (printed p. 39), sponsor Bryan L. Clark: "The Company has hourly data on most distribution feeders and substations. The Company does not release distribution hourly load profiles for security reasons." The question asked for **peak-day** hourly profiles by circuit or substation. The filing followed objections dated 14 January 2020, so this is a statement nearly seven years old, not a ruling by the Commission. Question 36 (p. 51) was an objection with **no reason given on that page**; do not attribute it to security. The 2020 "not yet available" answer (DR1156-340 p. 5) is also confirmed.

### Tables

| Table | Values compared | Errors |
|---|---|---|
| Quartiles 2012 (B15) | all 144 quartile values and 48 averages | 0 |
| Usage bands (B01); loss factors (B04); meters (B03) | all | 0 |
| Apartments (B16–B18) | all 46 | 0 in values; labels as above |
| Load research 2014 (B02) | all six class rows for July, by eye | 0 |
| Monthly billing determinants (B07) | Printed pages for 2009, 2016, 2017 and 2023 read; totals tested against B18, B19 and EIA | 0 found; false zeros as above |
| Average use (B10), weather-corrected sales (B19), annual sales (B05), substations (B14), class peaks (B03), blocks (B06), RAD (B13), sampled bills (B12), weather response (B11) | every value searched for on its cited page; about 9 rows traced to the right row and column in each of the first seven | 0 found. (three class peaks are rounded from printed decimals) |
| Hourly profiles (B12) | chart readings against B03 class peaks | Residential within about 1% for 2019–2021, once RAD is added |
| Weather effect (B09), billed revenue (B08) | One month each | 0. B09 R for February 2023 equals B19 residential + RAD + time-metered exactly |

No table needs to be withdrawn. Do not use: `class_average_kwh` for RAD and RAD-AE in the quartile file; the zero rows in B07; R for 2017 in the B10 file (as the finding says).

### Joins

- **B14 to lane A substations:** 186 of 186 station-years (2017–2022) agree to 0.1 MVA. Trap: `Sta. 'B'` here is `B` in lane A, and stations 8 and 13 appear twice, once per voltage, so join on number **and** voltage.
- **B06 to B07, RAD customers:** exact in all 24 months.
- **B07 to B18, B19 and B09:** exact where tested, once the test-year point above is allowed for.
- **B07 to EIA-861M:** by year, yes; by month, only with the lag; from 2015, add master-metered to R.

### Found public that the findings said was not

- **When DC feeders peak, by hour and month, 2019 and 2020.** PEPCO (E)-11, FC1176-368 pp. 977–978, three pages before a table this lane extracted. It counts, for all feeders together, the instances at 95% or more of each feeder's own yearly peak, for each clock hour and month. It has no feeder names and no kW. It is a direct test for simulated feeder peak timing: most instances fall from late morning to early evening in summer, with a winter morning group around hours 8–12. It should be added to the catalogue and extracted.
- Other lanes already report feeder ratings and spare capacity on Pepco's maps (lane C). "All of it" missing is true of this lane only.
- Description searches of the e-docket for "feeder hourly load" and "hourly load data" returned nothing. That does not search inside documents.

### Reasoning weaknesses

- Agreement between B05, B06, B07 and B19 is agreement among Pepco's own files. EIA data also starts from Pepco. None is an outside measurement.
- "Electric heating doubles the winter peak" compares two groups of homes that also differ in size and type. The kW figures are right; the cause is an inference.
- The advice that a plain request "will likely be refused again" rests on one 2020 answer.

### Publication care

No names, addresses or account numbers were found in the 19 files. No table comes from a page stamped confidential; the stamped FC1149-64 slides were rightly left alone. One caution: schedule GT-3B has **one customer**, so its monthly rows show one customer's use. The filings already publish this, but consider dropping it from anything shown.

### What the synthesis may rely on

- **May:** yearly class kWh and customers from B07; the 2014 load research; loss factors with their boundary stated; master-metered units and yearly kWh; substation yearly peaks; the wording of the refusal, with its date.
- **Must not:** say who pays more under a rate change today from B01 or B15; treat AE accounts as electrically heated homes after 2017; match B07 months to calendar months; say no feeder load information of any kind is public.
