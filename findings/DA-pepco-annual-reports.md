# DA. What Pepco's annual reports to the DC PSC publish

**Check status: passed with corrections** (see `## Check`). Lane A. Access date 2026-12-24.

## Answer to the hypothesis

1. **Largely right for substations.** Each report prints customers (residential, commercial), summer peak and a ten-year forecast for about 31 substations. We now have 2009–2025 in one file.
2. **Right for feeder-to-substation links, once assembled.** No report prints a full list. Combining 15 years of tables links 669 feeder numbers to a substation.
3. **Partly right for feeder customers.** Counts are printed for 151 feeders, mostly cross-border and worst-performing ones.
4. **Partly right for location.** A 2016 data response logs outages by device. Its device codes decode to map coordinates, which places 319 feeders.
5. **Wrong for feeder peaks, feeder ratings, loading and solar by feeder.** None is in any annual report read. Pepco says it forecasts every feeder but does not print the result.

## What is and is not published

Pepco counts 772 DC feeders (4 kV and 13 kV) in December 2025. Brattle counts 827 feeders and 45 substations; the reports do not explain the gap.

| Item | Published? | For how many |
|---|---|---|
| Substation customers, by class | Yes, yearly | about 31 |
| Substation summer peak and ten-year forecast | Yes, yearly | about 31 |
| Substation rating | Only on project pages, 2013–2023 | 10 whole substations, plus some network groups |
| Feeder-to-substation link | Yes, scattered | 669 numbers over 2014–2026; 268 confirmed in a source from 2023 or later |
| Feeder customers | Yes, partial | 151 feeders; 77 have three or more years |
| Feeder overhead/underground share | Yes, partial | cross-border and priority feeders |
| Feeder reliability | Yes, 16 worst a year | 155 feeder-years, 2017–2026 reports |
| Feeder route | As pictures | 16 a year |
| Feeder location points | By decoding device codes | 319; 149 have five or more points |
| Feeder ward | Vegetation schedules, 2020–2024 reports | see file |
| Feeder peak, rating, loading, forecast | **No** | 0 |
| Solar by feeder | **No** | 0 |
| Losses | Company-wide only | Pepco total, 2014–2024 |

Of the 669 numbers, 32 at most serve mainly Maryland, and some have been retired. Do not read 669 as 669 of 772.

## Surprises

- **Pepco's long forecasts ran far too high.** The sum of substation peaks was 2,274.9 MVA in 2015 and 2,151.4 MVA in 2025. The 2016 report forecast 3,055.0 MVA for 2025, 42% above actual. The 2021 report was 33% above for 2025. The 2023–2025 reports are within 9%. The 2026 report forecasts 2,548.1 MVA for 2035. The pandemic explains part of the miss, but the 2015 report was already 18–26% high for 2015–2019.
- **Customers rose while peaks barely moved.** DC customers grew 13% from 2020 to 2025 (300,776 to 339,626). Summed peaks grew 6%.
- **Outage logs carry coordinates.** A code such as `811383-670740` is a Maryland State Plane (NAD27) easting and northing in feet, digits split across the two halves. This decoding is our inference. Tested below.
- **Pepco stopped printing useful items.** Project-page ratings end after 2023. The equipment-team minutes that listed "serves feeders" stop after the 2018 filings.
- **Pepco's own lists conflict.** Its 2017–2018 minutes put Florida Avenue feeders under Tenth Street, and L Street feeders under O Street. The outage log and other tables show otherwise.
- **The 2019 ward column is wrong.** It matched device locations for 18 of 59 feeders. We left it out.
- **Substation capacities exist and are filed.** They went in confidentially in 2015 (filing 58023), and the 2012 report has a confidential version (42272).

## Headline substation numbers

2025 peak against the last rating printed. Screening only: ratings date from 2013–2023 and may have changed.

| Substation | 2025 peak, MVA | Rating, MVA (report) | Peak/rating | 2035 forecast, MVA |
|---|---|---|---|---|
| 136 Alabama Ave | 108.6 | 127 (2016) | 86% | 160.7 |
| 133 12th & Irving | 98.8 | 137 (2013) | 72% | 133.8 |
| 12 Georgetown | 94.2 | 132 (2022) | 71% | 113.7 |
| 52 Tenth St | 141.7 | 204 (2016) | 69% | 146.2 |
| 212 Northeast | 124.1 | 214 (2021) | 58% | 113.2 |

Alabama Avenue's 2035 forecast is above its last printed rating. A 2013-era project was meant to raise that rating to 165 MVA; whether it did is not confirmed.

Company-wide losses, 2014–2024: 4.01, 3.19, 2.90, 3.46, 3.79, 4.52, 4.15, 4.55, 4.19, 2.71, 2.78% (ACR2026, printed p. 19; read from an image; Maryland included).

## Extracted tables and checks

All in `data/pepco-public/A/`, with a dictionary in `README.md`.

| File | Rows | Check |
|---|---|---|
| `substation_customers.csv` | 1,758 | Equal to printed DC totals for every year and report |
| `substation_peak_history.csv` | 1,542 | Within 0.35 MVA of every printed total |
| `substation_peak_forecast.csv` | 3,620 | Same. 2020 and 2023 were typed from images and also match |
| `feeder_long.csv` | 9,288 | Built from the files below; 408 feeders |
| `feeder_substation_crosswalk.csv` | 669 | Checked against lane D, below |
| `feeder_substation_evidence.csv` | 5,350 | No printed total |
| `feeder_cross_border_customers.csv` | 685 | Overhead and underground shares sum to 100 (±1) on every row; no printed total |
| `priority_feeders.csv` | 155 | 14–16 of 16 feeders a year. SAIDI ÷ SAIFI agrees with CAIDI except as noted |
| `feeder_location_from_outage_devices_2014_2015.csv` | 319 | Ward tests, below |
| `tree_outages_by_feeder.csv` | 3,891 | 3,891 of 3,989 log lines parsed; 2021 report not parsed |
| `substation_summer_ratings_in_project_pages.csv` | 82 | No printed total |

Together, 217 year-columns of substation data were compared with printed totals. All match.

**Known faults**
- In the 2020 report, SAIDI and CAIDI do not reconcile for 15 of 16 priority feeders. Do not use those CAIDI values. Feeder 16001 in the 2019 report also fails.
- Some headings from 2019 on say "hours" where the values are minutes. We store minutes.
- The 2017 report prints feeder 14261 as 95% underground. Every cross-border table shows about 93% overhead. The printed value is kept.
- All 2023–2026 priority tables, and the 2021, 2024 and part of the 2025 cross-border tables, were typed from images by one reader.
- The 2017 priority set is missing two feeders, 2022 two and 2021 one.

## Are the identifiers stable?

**Substation numbers: yes.** 483 substation-years of peak load appear in two or more reports; one was restated (168 in 2017, 20.3 against 20.6 MVA). 492 substation-years of customers were never restated. Names vary in spelling, so join on the number.

**Feeder numbers: yes for 13 kV.** Leaving out the equipment-team lists, one 13 kV feeder has conflicting substations (15003, in one row of the 2024 vegetation schedule). Six 4 kV feeders conflict, and 11 have two source substations by design.

**Leading zeros are not stable.** `00208` and `208` are the same feeder. `15204R` and `15204W` are separate lines.

| Join tested | Result |
|---|---|
| Crosswalk against lane D's load-control device file | 335 feeders in common, **331 agree (99%)**. The four misses are 4 kV: 133, 152, 414, 416 |
| Both together | 704 feeder numbers with a substation |
| Printed customers against lane D's inferred customers | 164 feeder-years: 107 within 5%, 133 within 10%. Errors reach a factor of two, so prefer printed counts |
| Customers year to year | Median change 0.7%; 31 of 544 changes exceed 10%, which suggests load transfers |
| Device wards against vegetation-schedule wards, 2020–2024 | 310 of 339 feeder-years agree (91%) |
| Device wards against lane D's outage wards | 41 of 43 agree, on feeders with a clear main ward |
| Brattle study | Not testable: its public text gives counts, not feeder numbers |
| Hosting capacity map | Not tested: the map was not opened |

"Ward" in the substation tables is where the substation stands, not the area it serves.

## Catalogue

Granularity is DC unless stated. All rows are public. "Join" is the key to use.

| ID | Dataset and place | Measures, units | Rows, years | Keys as printed | Need served | Notes |
|---|---|---|---|---|---|---|
| A1 | Customers by substation. ACR2026 Attachment A, PDF 264–266 | Residential, commercial, total customers | ~31 a year, 2009–2025 | `10`, `133`, `Sta. 'B'` | Customer calibration; join: substation number | Yearly, filed April |
| A2 | Historical load by substation, same place | Summer peak, MVA | ~31 a year, 2009–2025 | same | Substation load | Not coincident; not a system peak |
| A3 | Forecast load by substation, same place | MVA, ten years | ~31 × 10, 12 vintages | same | Growth | Includes planned transfers |
| A4 | Cross-border feeders. ACR2026 Tables 26–27, PDF 157–158 | MD and DC customers; % UG, % OH | ~64 a year, 2015–2025 | `14014`, `12th & Irving`, `133` | Feeder customers and links; join: feeder | Images in some years |
| A5 | Priority feeders. ACR2026 PDF 89–139 | Customers, outages, SAIFI, SAIDI, CAIDI, % OH/UG, length, route map | 16 a year | `15207R`, `00208` | Feeder detail | Tables and maps are images |
| A6 | Vegetation schedule. ACR2026 Attachment G, PDF 290–291 | Feeders to be trimmed | ~60–125 a year | `FeederID` 14002; `12TH & IRVING` | Links; ward 2020–2024 | Substation added in 2023 |
| A7 | Tree outages. ACR2026 Attachment H, PDF 293–295 | Event, duration, customers, minutes | 180–290 lines a year; 1,083 in ACR2013 | `Event ID` 3412269; `Feeder` 15944 | Overhead reliability | Extracted except 2021 |
| A8 | Manhole events. ACR2026 Attachment L, PDF 310–312 | Location, ward, quadrant, feeder, failure | about one to three pages a year | `DC24-01`; `FDR` 14507 | Underground feeder location | Not extracted; street text could be geocoded |
| A9 | Cable splices. ACR2026 Attachment K, PDF 304–308 | Date, location, splice type | not counted | street text | Asset condition | No feeder number |
| A10 | Every sustained outage, 2014–2015. Data response 61499, PDF 23–89 | Times, customers, substation, feeder, device code | 4,237 printed | `New Jersey 161`; `XFM811383-670740 15709` | Feeder location and links | Scanned text; 3,190 lines validated |
| A11 | Equipment-team minutes, 2014–2018 filings | "Serves feeders" lists by substation | ~38 lists in ACR2015 | `Sub 21 L Street` | Links for network feeders | Some lists are wrong |
| A12 | Feeder, neighborhood, substation lists. ACR2017–2019 and supplements | Neighborhoods served | not totalled | `481`, `NORTH CAPITOL` | Neighborhood links | Only substation links extracted |
| A13 | Repeat priority feeders. ACR2026 Table 28, PDF 162–164 | Years listed since 2001; neighborhoods | three pages | `211` | Neighborhood links | Not extracted |
| A14 | Project pages, 2013–2023 | Rating, MVA; load projection | 82 printed ratings | `Harvard Sub. 13` | Ratings | Dropped after 2023 |
| A15 | Capital projects. ACR2026 Attachment C, PDF 273–281 | 2025 actual, 2026 budget, dollars | by project | project name | Cost calibration | Not extracted |
| A16 | Zonal energy. ACR2026 Tables 1–2, printed 16–17 | GWh a year; monthly forecast | 2015–2025; 2025 = 24,582 GWh | none | System check | DC and Maryland together |
| A17 | Losses. ACR2026 Table 4, printed 19 | % | 2014–2024 | none | Losses | Company-wide; image |
| A18 | Substation equipment condition. ACR2026 Attachment E, PDF 286 | Condition | one page | substation | Asset age | Not extracted |
| A19 | Overhead inspection schedules. ACR2026 Tables 14–15 | Feeders due | 103 in 2026, 94 in 2027 | feeder | List of overhead feeders | Not extracted |
| A20 | Ward 8 load growth filing, 207166 (2024-07-30) | Substation and load narrative | not counted | substation | Ward 8 growth | Not extracted |

### Other recurring Pepco reports, for the catalogue

Seen in the docket search; not analysed here.

| Docket | Report | Frequency |
|---|---|---|
| `EQSSR` | Service quality | Quarterly |
| `SO<year>` | Outage reports, major and non-major | Monthly |
| `PEPMIR` | Manhole inspections and incidents | Quarterly |
| `PEPADTR` | Transformers purchased; avoided cost. No feeder data | Yearly |
| `PEPBSAR` | Bill Stabilization Adjustment | Monthly |
| `PEPEMMR` | Market monitoring | Monthly |
| `ARDIR` | Disconnections | Monthly |
| `PEPRADR` | Residential Aid Discount, with work papers | Yearly |
| `PEPISCR` | Storm costs | Quarterly |
| `PEPPOR`, `PEPIA`, `PEPCAM` | Receivables, attestation, cost allocation | Not checked |
| `FMAER` | Fuel mix, all suppliers | Yearly |
| `FC1050` | Final interconnection approvals | Monthly |
| Maryland PSC | Pepco's 2024 annual report, FERC Form 1 equivalent; found, not opened | Yearly |

No docket was found under the names PEPNEM, DGIR, PEPDG, PEPRPS, PEPFERC or PEPDLC. That does not show the reports do not exist.

## Access recipe

No login. Base: `https://edocket.dcpsc.org/apis/api/Filing/`

1. **Search:** `GetFilings?industryType=&startDate=&endDate=&orderByColumn=receivedDate&sortBy=DESC&recordsToSkip=0&recordsToShow=50&keywords=&isAdmin=false&caseNumber=PEPACR&companyIndividual=&caseTypeId=&itemNumber=&orderNumber=&filingTypeId=&isOrder=false&isExactMatch=false&searchThruPDF=false`. `caseNumber` matches part of a name. `keywords` matches a phrase in the description. Dates are MM/DD/YYYY.
2. **List files:** `GetAttachmentsByFilingId?filingId=239935`
3. **Download:** `download?attachId=<attachmentId>&guidFileName=<guidFilename>`

Then run `subst.py` and `build.py` in `analysis/D-A/`. `build.py` needs two intermediate files in its TMP folder: the parsed outage log, written by `feeders.py`, and DC's 2022 ward polygons as `wards.json`.

## Still missing

- Feeder peaks, ratings, loading, forecasts and hourly load
- A full list of the 772 feeders with customers
- Customers by class by feeder; solar by feeder; building-to-feeder links
- Current ratings for about 20 substations, including the largest downtown ones
- Losses for DC alone
- Bill-frequency tables, apartment rate split and vacant accounts: none seen in these reports

**Best next request (judgment).** Ask for one table of 772 feeders: substation, customers, rating and 2025 peak. Pepco already holds each field, and the substation column can be checked against ours.

## Log of attempts

- Web search did not find the reports; the docket interface did.
- One call to the docket API with Python's default client returned 403. Plain `curl`, used for every other call, worked.
- `www.arcgis.com:443` and `services3.arcgis.com:443` were refused by the proxy (403). These appeared in shared logs, not from a request made for this lane.
- `maps2.dcgis.dc.gov`, `DDOT/SmoothStreets`: "Service not found" (404). Ward polygons came from the same host.
- Not read or parsed: substation tables in the 2012–2014 and 2019 reports; the 2022 historical load table; filings 169614 and 87519; the confidential filings.
- `sources/source-log.md` was not edited, as the common brief forbids editing existing files. Its entries need adding from the table below.

## Sources

Publisher: Potomac Electric Power Company, filed with the DC PSC. Download base: `https://edocket.dcpsc.org/apis/api/Filing/download?` followed by the text shown.

| source_id | Filing, date | Pages | Download |
|---|---|---|---|
| ACR2026 | 239935, 2026-04-15 | 314 | `attachId=241503&guidFileName=db4243cd-50d4-49e7-ac66-6ed57a1a22e4.pdf` |
| ACR2025 | 220297, 2025-04-15 | 309 | `attachId=221776&guidFileName=d630fdfc-92b7-4d45-9fdf-58055a84bbd6.pdf` |
| ACR2024 | 202348, 2024-04-15 | 303 | `attachId=203727&guidFileName=f1b0186f-e607-4906-a45e-054edfb126ea.pdf` |
| ACR2023 | 187493, 2023-04-18 | 331 | `attachId=188799&guidFileName=682ed2e8-d4ff-4df2-a071-ec01e26b73b5.pdf` |
| ACR2022 | 167027, 2022-04-15 | 320 | `attachId=168274&guidFileName=40869771-941a-4f64-8e53-f874bd1262a2.pdf` |
| ACR2021 | 126064, 2021-04-15 | 331 | `attachId=124435&guidFileName=d11f78b7-3615-42b2-9736-27f5c125c364.pdf` |
| ACR2020 | 104302, 2020-04-01 | 312 | `attachId=102620&guidFileName=6fde0b8f-9325-4218-8eb4-cf6acd7b2efa.pdf` |
| ACR2019 | 85769, 2019-04-01 | 377 | `attachId=84036&guidFileName=b0a914af-d442-4613-a9d7-481726e39058.pdf` |
| ACR2018 | 78952, 2018-04-02 | 389 | `attachId=78265&guidFileName=0f4a7684-1284-46f3-8df0-b16a1bc1ca1f.pdf` |
| ACR2018-supp | 79772, 2018 | 134 | `attachId=78934&guidFileName=ee7d4baf-0df8-4994-ba31-f9f53c5731a9.pdf` |
| ACR2018-errata | 81581, 2018-08-01 | 380 | `attachId=80279&guidFileName=72740db2-d706-49dd-8079-6ae43e51b45c.pdf` |
| ACR2017 (load tables) | 63901, 2017-02-15 | 73 | `attachId=25989&guidFileName=a05bb6a7-8b02-4622-a374-2b8d6ac8a244.pdf` |
| ACR2017 (feeder tables) | 64664, 2017-04-03 | 420 | `attachId=48015&guidFileName=99ba7554-9ae1-40fd-916d-0c1994150299.pdf` |
| ACR2017-errata | 65288, 2017-05-15 | 157 | `attachId=42237&guidFileName=2bda9e39-8bbf-4add-9f73-76a35e8b513a.pdf` |
| ACR2016 | 59862, 2016 | – | `attachId=46954&guidFileName=54961833-05e2-4c76-ac19-5de14e037019.pdf` |
| ACR2015 | 54919, 2015 | – | `attachId=49290&guidFileName=207b6fb3-c9a8-4408-9561-ea1c830f4b1a.pdf` |
| ACR2015-supp | 55944, 2015-06-11 | – | `attachId=43556&guidFileName=80e0f723-cf32-41bc-9b52-09a08cf9b3b3.pdf` |
| ACR2014 | 49089, 2014 | – | `attachId=24096&guidFileName=655b8cf2-fa74-4b0a-9ace-5ca5fb1a4cf1.pdf` |
| ACR2014-supp | 50498, 2014 | – | `attachId=27283&guidFileName=359f9b7c-ee54-4e36-b38e-18a9f3674348.pdf` |
| ACR2013 | 45711, 2013 | – | `attachId=27137&guidFileName=620ac4b2-d35c-457e-b89d-80797f56dabb.pdf` |
| ACR2012 (public version) | 42271, 2012 | – | `attachId=49589&guidFileName=c713c682-91d0-44cb-8a00-3a4a1b8d4ed1.pdf` |
| DR2016-1-2A | 61499, 2016-07-15 | 104 | `attachId=20675&guidFileName=d75e7b08-896f-4394-9f06-1e5d8058a015.pdf` |

Ward polygons: `maps2.dcgis.dc.gov`, `DCGIS_DATA/Administrative_Other_Boundaries_WebMercator/MapServer/53`. Lane D files used in join tests: `dlc_devices_by_feeder_quarterly.csv`, `feeder_customers_inferred.csv`, `feeder_ward_crosswalk_from_outages.csv`. Brattle counts: the study text already held for Q9.

## Check

**Verdict:** passed with corrections. The extracted tables are accurate. The corrections concern how three results are read, not the data. Checked 2026-12-24.

**Claims checked:** all 13 CSV files, the headline results and inferences, and 19 of 20 catalogue rows (A14 was only re-extracted). All 22 cited PDFs were downloaded again and are byte-identical to the copies used. Re-running the scripts reproduces every CSV exactly. Check scripts: `analysis/D-A-check/`.

### Tables

| Table | Compared with the source | Errors |
|---|---|---|
| `substation_customers` | All 1,758 rows, by script against the source line | 0 |
| `substation_peak_history` | All 1,542 rows, same | 0 |
| `substation_peak_forecast` | 2,900 machine-read rows, same. The 560 hand-typed rows (2020, 2023) were read by eye against the page images. The 160 rows of the 2010 forecast reprinted in 2015 were not traced | 0 |
| `feeder_cross_border_customers` | 530 machine-read rows by script; all 155 hand-typed rows by eye | 0 |
| `priority_feeders` | All 64 image rows, all 7 "read by hand" rows, 16 of 84 other text rows | 0 |
| `tree_outages_by_feeder` | All 3,891 rows, by script | 0 |
| Losses, 2014–2024 | All 11 values, from the image | 0 |
| Crosswalk, evidence, location, `feeder_long`, wards, ratings | Reproduced from the scripts; joins tested below. Not compared line by line | – |

The script test confirms that each value stands on the right row, not that it sits under the right year. The match to printed yearly totals covers that for the substation tables.

No table has to be withdrawn. Do not use `caidi_min` for ACR2020. Three rows in the ratings file have no substation number: Navy Yard 33 (two rows) and ACR2019 p. 36, which is Harvard 13.

### Problems

| Claim | What is wrong | Severity |
|---|---|---|
| "The 2016 report forecast 3,055.0 MVA for 2025, 42% above actual" | The arithmetic is right (3,055.0 / 2,151.4). It is not a like-for-like forecast error. Pepco says it forecasts at "90/10" loadings, the load expected in one-in-ten-year heat (filing 58024, answer 2; ACR2026 PDF 11 and 13). The history table has no such note, so it is presumably measured load. The 2016 report was already 16% above actual in its first year. The rest is 12% forecast growth against a 9% actual fall | Changes the reading |
| "The pandemic explains part of the miss" | Not tested. Summed peaks were 2,305.8 in 2019 and 2,151.4 in 2025, still 7% lower | Minor |
| "Summed peaks grew 6%" from 2020 to 2025 | Correct, but 2020 was a pandemic low. From 2019 to 2025 they fell 7% | Changes the reading |
| "Alabama Avenue's 2035 forecast is above its last printed rating"; 86% loaded | The 127 MVA rating is out of date. Pepco's public map (lane C, 2026) gives 165 MVA: 66% loaded in 2025, and the 2035 forecast of 160.7 is 97%, not above. Pepco told the PSC in July 2024 that there is no load constraint there (filing 207166) | Changes a figure |
| Feeder peak, rating, loading: "**No**, 0"; "Current ratings for about 20 substations" missing | True of the annual reports only. The map publishes rating and spare capacity for 670 DC feeders and ratings for the main substations. Peak can be calculated from them | Changes the answer if read as "not public" |
| "Best next request": 772 feeders with substation, customers, rating, peak | Most of this is already on the map for 670 feeders. Ask for customers by class, measured peaks, and the feeders the map lacks | Changes the advice |
| "Losses for DC alone" missing | Public. Pepco's supplier tariff filing of 2013-08-30 (filing 47528, FC945) gives DC loss factors by customer class, based on 2011 losses: residential 1.0572 for energy and 1.0963 for peak. Lanes B, D and E list later loss studies | Changes the answer for losses |
| A20, "Substation and load narrative" for Ward 8 | It is the 90-day reply to Order 21987. On Ward 8 it says only that the new substation is deferred | Minor |
| "This decoding is our inference" | Too cautious. The 2015 log heads the column "Device Coordinate" (PDF 43–89) | Minor, in its favour |
| ACR2020 CAIDI "do not use" | Confirmed and fixable. Lane D's index file has the right values (feeder 328: 151, not 811). The ACR2020 SAIFI and SAIDI also differ from lane D for 14711, 15130, 15094 and 211 | Minor |
| 12 forecast vintages | The 2018 vintage largely repeats 2017: only Tenth Street, Northeast and Benning differ, and the totals are the same. Do not count it as an independent forecast | Minor |

### Inferences

**Feeder locations: hold, strongly.** I wrote a separate projection routine, then measured each decoded point against the 2026 mapped line of the same feeder.

- 212 of the 319 feeders are on the map (2,337 outage records). The median distance is 22 m; 81% are within 50 m and 95% within 500 m.
- Against a random other feeder, the median is 5,172 m and 1% are within 50 m.
- 197 of 212 feeders have a median distance under 100 m. Six exceed 500 m; the largest is 14717, at 821 m.
- The points sit about 30 m too far south-west, because the NAD27 datum was not converted. Add roughly 27 m east and 12 m north.
- The main ward matches the map for 192 of 212 feeders, and for 160 of 163 with a clear main ward.
- Error to attach: about 30 m a point. The median point is where outages happened, not the feeder's centre. 91 feeders rest on one point.
- 107 located feeders are not on the 2026 map, so those are untested.

**Identifiers: stable, with one limit.** The one restated peak (168 in 2017) and no restated customers are confirmed. Of 314 feeders seen in two or more years outside the equipment-team lists, 296 always have one substation, and 11 of the other 18 are dual-fed by design. No 13 kV feeder moved, apart from the single 15003 row. A stable number does not mean stable customers: load moves between feeders, and rebuilt substations get new numbers.

### Joins

| Join | Result |
|---|---|
| A to C, `dc_feeders_2026.csv` | 456 feeders in common; no conflicts. 443 agree on substation (all 409 at 13 kV). For 13 at 4 kV the map names only a network. 213 are only in A, 214 only in C |
| A feeders last seen in 2023 or later | 182 of 264 are on the map. Most of the rest are 4 kV or cross-border |
| A to D, `feeder_master.csv` | All 669 are in D's 764, but D was partly built from A, so this proves nothing. D differs on four: 128, 14896, 14900, 365. For 14896 and 14900 the map supports A (Harrison 38), so D is wrong |
| A to D's load-control file (independent) | 348 in common now, 341 agree by name (98%). The finding says 335 and 331; the files have probably changed since. Three misses are D's region label "POTOMAC" |
| A, C and D together | 907 feeder numbers, above Pepco's 772, so the union includes retired and Maryland feeders |
| Printed against inferred customers | 144 feeder-years: 100 within 5%, 117 within 10%, range 0.59 to 2.17. The finding has 164, 107 and 133: similar rates |
| Vegetation wards | 310 of 339, reproduced |

Format traps: A drops leading zeros and C and D keep them; keep the R and W suffixes; the map spells substations three ways (`Sub. 2`, `Sub 2`, `Sub.129`).

**Unreproduced:** the finding's join counts have no script. I could not match "31 of 544" customer changes above 10%: cross-border tables alone give 49 of 611 (median change 0.7%, as stated). Nor "41 of 43" (not tested on the same subset), nor "32 at most" mainly Maryland feeders (I count 30).

### "Not public" claims

- **Wrong beyond the annual reports:** feeder ratings and spare capacity, and current substation ratings (lane C map); DC loss factors by class (filing 47528).
- **Holds in a short test:** the 2025 and 2026 reports contain no mention of vacant accounts, bill frequency or master metering. Docket description searches for "bill frequency" and "vacant" found nothing relevant to Pepco.
- **Holds:** the 2015 substation capacities (58023) are flagged confidential. The public half (58024) explains how firm capacity is set.
- **Take care:** the docket interface returns file identifiers for confidential filings 58023 and 42272. I did not download them, and nobody should.

### Publication care

No names, home addresses, account numbers or confidential stamps were found in lane A's tables. A8 and A9 contain street addresses; review them before extracting. Lane C's `map-derived/` folder is excluded from git, and its reuse terms are unread, so clear the map ratings quoted here before publishing.

### What the synthesis may rely on

- **Yes:** substation customers, peaks and forecasts; cross-border and priority feeder tables except ACR2020 CAIDI; 13 kV feeder-to-substation links; feeder locations at about 30 m.
- **With care:** 4 kV links; feeder customers inferred in lane D.
- **No:** "Pepco over-forecast by 42%" without the one-in-ten-year heat caveat; the Alabama Avenue overload; any statement that feeder ratings or DC loss factors are not public.

**Not reached:** the Brattle study itself. Its count of 827 feeders matches `findings/Q9.md`, which I did not re-verify. The "not public" searches used docket descriptions, not full text.
