# DD. What Pepco files in its other DC dockets, 2024–2026

**Check status: passed with corrections** (2026-12-24, see `## Check` at the end). Lane D. Access date 2026-12-24.

## Answer to the hypothesis

1. **Largely right.** Pepco publishes far more feeder data than the team assumed, but no filing brings it together.
2. **Feeder customer counts can be calculated.** The outage reports give enough to work them out for 258 of 302 recently active feeders. They match Pepco's own statements closely (below).
3. **Measured solar output exists.** One filing prints monthly metered kWh for about 285 community solar sites.
4. **Ward-level data exists** for payment plans, solar and storage additions, EVs and charger use. ZIP-level data is almost absent.
5. **Still not public:** feeder load, feeder ratings, solar by feeder, building-to-feeder links, supplier capacity tags, measured demand-response savings.

## How complete the index is

| Year | Pepco filings | Confidential |
|---|---|---|
| 2024 | 561 | 60 |
| 2025 | 658 | 71 |
| 2026 (to 24 Dec) | 700 | 79 |
| **Total** | **1,919** | **210** |

The 1,919 filings sit in 194 dockets. By owning lane: A 28, B 39, C 19, D 108. A filing in several dockets counts once in the total and once in each docket.

How we know nothing is missing:

- The search by filer reports 1,919 records, and we retrieved 1,919 different ones.
- Separately, we pulled every filing by every filer, month by month. All 1,919 were in it, and it held no other filing under Pepco's name.
- That second pull returned 56,140 of 56,165 reported records. The 25 short are paging faults in the site; none can be a filing the first search missed unless it is filed under another name.
- Not covered: 504 filings by others that mention Pepco, which are not in the index.

Files: `data/pepco-public/D/pepco-filings-index.csv` (every filing, with URL) and `pepco-dockets.csv` (every docket: title, counts, recurring reports, lane). Confidential filings are listed by title and were not downloaded.

Main dockets. The full table is in `pepco-dockets.csv`.

| Case | About | Filings | Recurring reports | Lane |
|---|---|---|---|---|
| SO2024/25/26-01 | Service outages | 104 / 149 / 157 | Each non-major outage; monthly outage report | D |
| FC1050 | Connecting solar and other generators | 152 | Monthly approvals list; quarterly and annual reports | D |
| FC1176, DR1176 | Current rate case and data requests | 141, 95 | Monthly BSA update; quarterly return report | B |
| FC1171 | Community solar practices | 104 | Status report every two weeks | D |
| FC1017 | Standard Offer Service | 91 | Annual report; rate filings | D |
| FC1144 | Capital Grid project | 79 | Quarterly status | C |
| FC1145, 1159, 1168 | DC PLUG undergrounding | 40, 64, 58 | Quarterly payments; annual status | D |
| PEPMIR | Manhole incidents and inspections | 19 / 55 / 40 | Each incident; quarterly inspections | D |
| FC1119 | Merger commitments | 53 | Annual reports | A |
| FC1156 | Previous rate plan; tracking metrics | 46 | Quarterly tracking metrics | B; tables here |
| FC1172 | Federal infrastructure grants | 37 | Monthly | D |
| PEPEMMR | Market monitoring | 22 / 26 / 24 | Monthly, public and confidential versions | D |
| ARDIR | Arrears and disconnections | 12 / 11 / 14 | Monthly | D |
| FC1130, 1155 | Grid modernization; EV program | 25, 25 | EV report twice a year | C, D |
| EQSSR | Service quality | 10 / 8 / 10 | Quarterly; twice-yearly power quality and new-service reports | D |
| RM9-2015-01 | Net metering rules | 14 | Community solar report twice a year | D |
| FC1164 | Payment agreements | 6 | Twice a year | D |
| FC1086 | Air-conditioner control | 3 | Yearly | D |
| PEPAMIR | Smart meters | 12 reports used | Quarterly | D |

## How to get the files

Base address `https://edocket.dcpsc.org/apis/api/`. No login is needed.

1. List: `Filing/GetFilings?isAdmin=false&orderByColumn=receivedDate&sortBy=desc&recordsToSkip=0&recordsToShow=1000&searchThruPDF=false&startDate=01/01/2024&endDate=12/31/2024&companyIndividual=Potomac Electric Power Company`. Use the full company name; "Pepco" returns one record. Add `caseNumber=FC1156` for one docket.
2. Attachments: `Filing/getAttachmentsByFilingId?filingId=251503`.
3. Download: `Filing/download?attachId=253137&guidFileName=<guidFilename>`.
4. Case title: `Filing/GetCaseInfoByFilingId?filingId=251503`.

Large files sometimes return the 21 characters "Internal server error". Retrying usually works.

## Catalogue

`D-<n>` is the filing number. URLs are in the Sources section and the index.

| ID | Dataset | Latest filing | What, and how fine | Keys, with examples | Frequency and history | Need served | Watch for |
|---|---|---|---|---|---|---|---|
| D1 | Sustained interruption log, monthly outage report Att. 1 | D-252331, SO2026-01, 63 pp, PDF | Customers, minutes, cause, equipment; per event and feeder | `Feeder` 15701, 00323; `Event ID` 2749557 | Monthly; December report covers the year; 2019 on | Feeder customers; outage model | Text PDF; major-event days included |
| D2 | Feeder reliability, Att. 1-6 | same | SAIFI, SAIDI, CAIDI, SPC; feeder, 12 months to September | `Feeder` | Monthly file; 2019 on | Feeder customers | Feeders with no outage are left out |
| D3 | Non-major outages by place | same, plus one filing per event | Ward, quadrant, block or substation number, feeder | `(14014)`, `Substation# 133`, Ward 5 | Per event | Feeder to ward and substation | Outage place, not feeder route |
| D4 | Tracking metrics Att. C | D-251503, FC1156, 36 pp | Air-conditioner devices, feeder and substation | `Feeder` 15198, `Substation` TAKOMA | Quarterly from Q4 2023 | Demand response; feeder to substation | kW is assumed per device |
| D5 | Tracking metrics Att. B | D-236639, 37 pp | Solar MW off peak, 2020–2025, 52 areas | Substation name | Yearly table | Solar by substation | Pepco estimate |
| D6 | Tracking metrics Att. D | D-251503 | MW and number added: net metering, community solar, storage, CHP; ward and substation | Ward 1–8; substation name | Quarterly | Solar and storage growth | Additions only |
| D7 | Community solar meter report | D-206954, FC1171, 830 pp | Monthly kWh per site, two meters | Installation 7002225975; address | Once, July 2024 | Measured solar output | Columns split over page runs |
| D8 | Community solar status | D-252360, FC1171, 35 pp | 310 meters: size-related fields, subscribers | Site address | Every two weeks | Community solar list | Read, not extracted |
| D9 | Approvals list | D-252347, FC1050, 378 pp | Every connected system: address, level, AC and DC kW, type | Street address | Monthly | **Solar by building** | Home addresses; see privacy note |
| D10 | Interconnection report | D-250845, 8 pp | Requests, incomplete, approvals | none | Quarterly, annual | Adoption pace | Maryland border requests included |
| D11 | Market monitoring | D-252326, 11 pp | Customers, MWh, MW by class and supplier type; citywide | Month | Monthly; one file holds January 2020 on | Calibration total | Supplier detail and capacity confidential |
| D12 | BSA monthly update | D-252096, 9 pp | Customers and revenue by rate schedule; class changes | R, MMA, GS ND, MGT LV | Monthly | Apartment split | Extracted by lane B |
| D13 | Arrears and disconnections | D-252535, 5 pp | 22 measures, citywide | Month | Monthly | Low-income need | No ward detail |
| D14 | Payment agreements | D-249984, 4 pp | Customers and dollars, ward and class | Ward 1–8 | Twice a year | Need by ward | Only ward-level arrears data found |
| D15 | EV program report | D-246244, 11 pp | Vehicles, chargers, kWh by ward | Ward | Twice a year | EV load | kWh table is an image; unit error |
| D16 | Air-conditioner control report | D-238584, 12 pp | Events, enrolment, exits, cost | Date | Yearly, March | Demand response | No measured kW |
| D17 | Smart meter status | D-250086, 3 pp | Meters by type | none | Quarterly | Meter coverage | |
| D18 | Senior and disabled credit | D-231328, 12 pp, p. 5 | Customers in 21 ZIP codes | ZIP | Once | Need by ZIP | Chart labels |
| D19 | Standard Offer Service report | D-241930, 11 pp | Enrolment, MW, MWh; community solar supply 67,461 MWh in 2025 | none | Yearly | Check on D11 | Table is an image |
| D20 | Fuel mix | D-252147, 7 pp | Supply mix, PJM-wide | none | Twice a year | Emissions, weak | Regional, not DC |

All are public in the versions cited.

## Extracted tables and what they show

The column guide is `data/pepco-public/D/README.md`.

### Customers by feeder (calculated)

SAIFI is customers interrupted divided by customers served. Pepco prints SAIFI by feeder and every interruption by feeder. Dividing one by the other gives customers served. SAIDI and customer minutes give a second, independent estimate. We removed the major-event days that Pepco excludes.

- **Test.** Pepco's annual reports state customers for 39 of these feeders in the same year, 44 statements in all. The median gap is 0.02%, 38 of 44 are within 1%, and the largest is 3.9%.
- **Do not use across years without care.** Against the median of all years, 74 of 99 statements are within 5% and 88 within 20%. Pepco moves load between feeders.
- **Coverage.** 302 feeders appear in the 2025 or 2026 tables. We have customers for 258: 108 high confidence, 115 medium, 35 low. They sum to 230,509, or about 221,600 after removing known Maryland customers. That is roughly 63% of the 353,120 DC customers Pepco reports (D-251503).
- **The gap.** Downtown and network feeders rarely fail, so they are missing. Coverage is thin at substations 2, 13, 124 and 223.
- **Maryland.** For 37 cross-border feeders the result fits DC plus Maryland customers (median gap 8%) better than DC alone (17%).

`feeder_master.csv` joins customers, substation, ward, control devices and reliability. Of the 302 recent feeders, 275 have a substation, 225 a ward, 258 customers, and 206 all three. It uses lane A's crosswalk where ours is blank. Where both name a substation number, 103 of 107 agree.

### Demand response

- 23,354 homes with 26,362 devices in Q3 2026, rated by Pepco at 22.9 MW. The device count has fallen from 28,337 in Q4 2023.
- The 22.9 MW is devices times 0.85, 0.99 or 1.105 kW. **It is not measured.**
- Events: 4 in 2023, 2 in 2024, 7 in 2025. One in 2023 was aimed at the Georgetown substation for six hours. No result is printed.
- Check: feeder rows equal the printed total in 9 of 12 quarters. Q4 2023 and Q1 2024 are each 428 devices short and Q2 2026 is 1,013 short, from lines that did not parse.
- The Q4 2024, Q1 2025 and Q2 2025 tables are identical, so Pepco did not refresh them.

### Solar and storage

- **Metered output.** 7,776 site-months at 259 sites, November 2018 to August 2023. Site totals match the printed ones for both meters at 228 of 283 sites. The extract holds 76.9 of 78.4 GWh. Five of 182 pages did not line up and were left out.
- **Yield.** For sites matched to a size, the median full year is 1,283 kWh per AC kW (228 site-years; 10th to 90th percentile 909 to 1,538). The size match is ours, and an address with several systems could be mismatched.
- **By substation.** Pepco puts net-metered solar's peak reduction at 121.1 MW in 2025, up from 41.2 MW in 2020. Fort Slocum (16.9), Benning (16.4) and 12th & Irving (13.6) lead. Substations sum to the printed total in every year 2020–2025; the widest gap is 0.4 MW, in 2024.
- **By ward.** From Q4 2023 to Q3 2026, Ward 4 added 1,698 net-metered systems and Ward 7 added 1,627; Ward 2 added 244. Ward sums match District totals in all but one quarter for storage.
- **Approved list.** The December 2026 list has 24,407 systems and 314 MW AC, including a few generators and batteries. No printed total exists to check against.
- **Requests.** Between 792 and 1,634 a quarter, highest in Q4 2025.

### Customers, sales and need

- The market report has one row, October 2021 demand, where classes do not add to the printed total. We kept it as printed.
- November 2026: 354,792 customers and 623,875 MWh. Calendar 2025: 9,097 GWh, of which 2,147 GWh residential.
- November 2026: 81,587 residential customers in arrears owing $54.8 million; 1,329 disconnections in the month.
- September 2026 payment plans: Ward 5 has 2,303 non-low-income customers and 716 low-income; Ward 8 has 2,283 and 829; Ward 2 has 23 and 1. Ward rows sum to every printed class total in all six filings. The low-income total of 2,850 equals the arrears report for the same month.
- Smart meters: 371,230 of 371,907 on 30 September 2026.

### Electric vehicles

- 12,098 battery-electric vehicles in June 2026, against 9,421 a year earlier. Ward 3 has 2,526 and Ward 8 has 628.
- Pepco-supported public chargers used 2.53 million kWh in 2025, excluding buses. Ward 6 took 1.10 million.
- 261 homes are on the EV whole-house rate. No home charging load is published.
- All ten periods we typed sum to the printed totals within 1 kWh.

## Surprises

- **The best source is the outage report.** It was never meant to give customers per feeder, yet it does.
- **Bus charging is overstated a thousandfold.** The July 2026 EV report prints 336,851,994 kWh for six bus chargers in 2025, about 3.7% of all DC sales. Six 125 kW chargers can deliver at most 6.6 million kWh a year. The figure is almost certainly watt-hours, or 337,000 kWh (our judgment).
- **MMA counts are apartments, not buildings.** The monthly update lists 51,405 "customers" on the master-metered apartment schedule. All schedules sum to 404,842, but Pepco reports about 355,000 customers. Without MMA the sum is 353,437. A 2026 data response (D-248787, question 14) says other totals count MMA by building, not unit. We infer that about 51,400 apartments sit behind perhaps 1,000 master meters. Lane B should confirm.
- **The approvals list was incomplete for 18 months.** It held about 6,720 systems every month from January 2024 to June 2025, then 20,374 in August 2025.
- **Two sales totals disagree.** The market report gives about 9.1 TWh a year. Pepco told a party in FC1176 10.14 TWh for the 12 months to August 2026 (D-248787). We have not explained the gap. Settle it before calibrating to either.

## What a third party may ask Pepco for

| Question | Answer | Basis |
|---|---|---|
| Individual customer data | Only with the customer's consent | 15 DCMR § 308.3, read in the 2026 Consumer Bill of Rights; Order 22734 ¶ 6 |
| Aggregated data | Allowed under D.C. Code § 34-1507 | Order 22734 ¶ 6 |
| Threshold | At least 5 accounts, none above 80% of the total | **Search extract only.** The Code page was blocked; confirm the text |
| Building owner | Whole-building totals for benchmarking through Pepco's Energy Usage Data System | Search extract only |
| Customer sharing its own data | Commercial customers can share 15- and 60-minute data with a third party | Pepco report, 2020 (D-108974) |
| Fee or formal process for research requests | None found | Not evidence that none exists |

Order 22734 also shows a route. The Commission told Pepco to ask six named customers for consent, and to release their data under a non-disclosure agreement if all agreed.

## Privacy: decisions for the coordinator

- **Approvals list (D9).** It prints home addresses with system sizes. It is public, but we kept only quadrant totals. It would give solar by building. Whether to use addresses is a decision for the client.
- **Community solar files (D7, D8, D-223082).** These print addresses, and one prints account numbers. We kept the installation number, quadrant and matched size, and no addresses or accounts.
- **Outage places.** `outage_places_by_feeder_2022_2026.csv` keeps the street, block or intersection. House numbers were removed.

## Do the keys match?

| Join | Result |
|---|---|
| Feeder number, outage report to control-device table | 245 of 329 feeders indexed 2024–2026 match; the rest have no devices listed |
| Feeder number, lane D to lane A | Works after removing leading zeros. Suffixes `W`, `R`, `N` matter |
| Control devices against calculated customers | Devices exceed customers on 1 of 178 feeders (00059) |
| Substation name to number | 103 of 107 agree with lane A. Names vary: `12TH & IRVING NE`, `12th & Irving` |
| Calculated customers to lane A substation totals | Never far above, except Veazey (146) at 1.52; Fort Slocum (190) 1.05 and 168 at 1.03 |
| Community solar site to approvals list | 211 of 259 sites matched one system by address |
| Ward | Boundaries changed in 2022; the EV report says it uses the new ones, others do not say |

## Still missing

| Request on the team's list | After lane D |
|---|---|
| Customers by feeder | Mostly answered, total only. No split by class |
| Feeder to substation | Mostly answered with lane A |
| Solar by feeder | Not public. By substation and ward, yes; by address, yes |
| Apartment rate-schedule split | Answered monthly by schedule (D12, lane B) |
| Feeder load and ratings | Not in these dockets |
| Building to feeder | Not public. Feeder to ward or block only, from outages |
| Vacant accounts, bill-frequency tables | Not found in lane D |
| Losses | Not found in lane D |
| Measured demand-response or home EV load | Not published |

## Limits and log of attempts

- **Not opened:** 258 public Pepco filings in the index, about 100 of them in FC1176 (lane B) and 37 in FC1119. The two-weekly community solar reports, DC PLUG reports, service quality reports and Capital Grid reports were sampled, not read in full.
- **Not extracted, worth doing next:** the community solar status series (D8); feeders undergrounded under DC PLUG.
- **Failed downloads:** filings 251533, 248502 and 249982 returned "Internal server error" on every try.
- **Gap in the EV series:** we did not find a report for the second half of 2025. The July 2026 report covers the full year.
- **Blocked by this session's network:** `https://code.dccouncil.gov/us/dc/council/code/sections/34-1507` and `https://law.justia.com/codes/district-of-columbia/2018/title-34/chapter-15/section-34-1507/`. Neither text was read.
- **Full-text search is weak.** Searches inside PDFs for "aggregated customer data", "15/15 rule" and similar returned almost nothing, so the absence of a data-request rule in the dockets is not proven.
- **By eye:** the EV charger tables for 2025 and 2026, the 2024 control events, the ZIP chart and 12 quarterly request counts. The request counts agree with the printed six-month sums exactly in 6 of 9 quarters. In 2026 they differ by up to 79.
- **ZIP chart:** sums to 15,019; the report on the program gives 14,903 participants in 2025.

## Sources

Form: `https://edocket.dcpsc.org/apis/api/Filing/download?attachId=<id>&guidFileName=<name>`. The table gives both parts. All other filings used are in the index.

| Filing | Date | Case | attachId | guidFileName |
|---|---|---|---|---|
| D-252331 | 2026-12-15 | SO2026-01-E - 156 | 253970 | 65f51828-21e0-47b6-b302-b7d63173c3a9.pdf |
| D-251503 | 2026-11-12 | FC1156 - 1031 | 253137 | 12d08a3e-302b-45bd-a84a-1ead48fda46f.pdf |
| D-236639 | 2026-02-13 | FC1156 - 1017 | 238186 | 6718d805-ba73-403c-b887-cad1e955ffea.pdf |
| D-252326 | 2026-12-14 | PEPEMMR2026-01-E - 23 | 253965 | cd6e70aa-1721-489b-a066-6f833b63ed74.pdf |
| D-206954 | 2024-07-26 | FC1171 - 114 | 208366 | 616412fe-88f6-4e2e-aec5-dbc52bae3286.pdf |
| D-252347 | 2026-12-15 | FC1050 - 642 | 253986 | ea032e47-743f-4450-9e7b-36bebbd43c06.pdf |
| D-252360 | 2026-12-16 | FC1171 - 348 | 253999 | bdba0822-4c94-47ef-9906-0c10d1fd0323.pdf |
| D-249984 | 2026-10-15 | FC1164 - 158 | 251607 | 9f130da4-2910-44f7-a054-172716c997b9.pdf |
| D-252535 | 2026-12-21 | ARDIR2026-01 - 16 | 254174 | 03591ca1-48bc-457e-b909-b5127b514e3d.pdf |
| D-246244 | 2026-07-31 | FC1130 - 827, FC1155 - 185 | 247848 | 378bd311-5cbf-48af-a545-7bc4584c7840.pdf |
| D-216562 | 2025-02-03 | FC1130 - 805, FC1155 - 165 | 218012 | 18404bf4-c8e8-4ca6-aaaa-66ddc182779f.pdf |
| D-225812 | 2025-07-31 | FC1130 - 812, FC1155 - 170 | 227331 | 035e6b63-2117-40ac-aa47-e69ef20a539e.pdf |
| D-207213 | 2024-08-01 | FC1130 - 802, FC1155 - 158 | 208626 | f965be1c-e8fa-4672-8efa-99b487053328.pdf |
| D-198702 | 2024-02-01 | FC1130 - 771, FC1155 - 142 | 200064 | 437b714a-3c71-431f-b13a-5967e96e2e37.pdf |
| D-250086 | 2026-10-20 | PEPAMIR2026-01-E - 3 | 251710 | ebbe41fa-f482-4cc5-9917-28771b6f7ade.pdf |
| D-238584 | 2026-03-20 | FC1086 - 136, FC1119 - 2035 | 240137 | 4ee53128-e4a7-492f-9fe6-4384e8f2072f.pdf |
| D-219516 | 2025-04-01 | FC1086 - 135, FC1119 - 2012 | 220990 | 44e2efe0-4609-45ea-bbdb-13e72e149852.pdf |
| D-201588 | 2024-03-29 | FC1086 - 134, FC1119 - 1993 | 202966 | 63ed7100-1eaf-4559-b662-5c2e061fc1aa.pdf |
| D-250845 | 2026-10-30 | FC1050 - 634 | 252473 | 3a8b6eb4-a6c1-4a68-acc2-59331fc39994.pdf |
| D-239002 | 2026-03-30 | FC1119 - 2036, FC1050 - 576 | 240559 | 44789039-d2c7-4b0b-a760-77655c5933ef.pdf |
| D-241930 | 2026-05-27 | FC1017 - 1115 | 243514 | 07ba66ae-067a-4fa1-b358-4bde3156f958.pdf |
| D-252096 | 2026-11-30 | PEPBSAR2026-01-E - 18, FC1176 - 735 | 253732 | ff2bf781-f7e1-4907-a380-3eafe06efbfd.pdf |
| D-238965 | 2026-03-27 | FC1149 - 65, FC1176 - 578 | 240522 | 6ac6552b-2464-41aa-acab-6c21a943c39b.pdf |
| D-231328 | 2025-11-13 | FC1149 - 58, FC1176 - 529 | 232858 | 5289d205-aba6-4614-9a14-d551772419a3.pdf |
| D-252147 | 2026-12-01 | FMAER2026-01-E - 116 | 253783 | 7725b455-2d0a-48c1-8fb5-efab910b32fb.pdf |
| D-223082 | 2025-06-10 | FC1171 - 185 | 224576 | 9afcbf76-4c1a-4e54-8e17-e623f2f0f748.pdf |
| D-248787 | 2026-09-21 | DR1176 - 260 | 250405 | 01a675a0-052e-48ba-b6d9-2ad4fb4f23c9.pdf |
| D-230982 | 2025-11-05 | FC1163 Order 22734 | 232512 | 1277c59a-0011-4e96-88cf-a5ebd688a631.pdf |
| D-108974 | 2020-09-03 | FC1130 - 603 | 107307 | e46285bd-d53c-48f0-8efe-fbf81beddd31.pdf |
| D-235373 | 2026-01-14 | SO2026-01-E - 4 | 236913 | 1fccb063-86f2-4711-bcde-771cbf6b4241.pdf |
| D-215555 | 2025-01-14 | SO2025-01-E - 6 | 217001 | fcb5ea4e-6aab-4851-abb4-32d5d42775a4.pdf |
| D-197190 | 2024-01-16 | SO2023-01-E - 112 | 198544 | 14c894e9-8f90-473f-b4a2-76654cb468c4.pdf |
| D-183722 | 2023-01-17 | SO2022-01-E - 78 | 185006 | d3961a60-4315-4f19-928b-723185f5bf74.pdf |
| D-143833 | 2022-01-14 | SO2021-01-E - 15 | 145027 | 04db9737-a1f9-47f6-8ffc-b469d480c745.pdf |
| D-113215 | 2021-01-15 | SO2020-01-E - 14 | 111570 | 844f0a1d-3550-47b6-9279-49f4de610f08.pdf |
| D-91463 | 2020-01-15 | SO2019-02-E - 10 | 89774 | ad8210e4-609a-4f4e-9b9d-4fb029fad70b.pdf |

Consumer Bill of Rights, 2026: https://dcpsc.org/PSCDC/media/PDFFiles/District-of-Columbia-Consumer-Bill-of-Rights-(2026).pdf

Lane A files used for tests: `data/pepco-public/A/` (crosswalk, cross-border customers, substation customers) and the annual reports it downloaded.

## Check

Independent check, 2026-12-24. Scripts: `analysis/D-D-check/`. The parsed text of lane D's downloads was reused; the index, the customer calculation and the comparisons were rebuilt separately.

**Verdict: passed with corrections.** The index is complete, the extracted numbers match their sources, and the customer calculation works. Five things must change: the "not public" line for ratings and solar, the coverage figure for feeders, the ward crosswalk, the sales total to calibrate to, and the solar-by-quadrant table.

### Claims checked

- **Datasets:** 19 of 20 opened or tested against source text or image. D8 was opened but its 310-meter count was not recounted. D12's apartment and total customer counts match (51,405 and 404,842). D13 was tested through its table. D20 was checked only for page count.
- **Tables:** 24 CSVs. Ten were sampled against source text, two against page images, and most others recomputed or tested by join. `pepco-dockets.csv` was checked for counts only.
- **Not reached:** 2024 half-year EV tables, the 2024 control-event image, and D.C. Code § 34-1507 (still blocked).

### 1. The index: holds

| Sample | All filings, all filers | Pepco filings found | In lane D's index | Missing or extra |
|---|---|---|---|---|
| May 2024, day by day | 1,525 | 44 | 44 | 0 |
| October 2025 | 1,338 | 50 | 50 | 0 |
| March 2026 | 2,012 | 71 | 71 | 0 |
| FC1156, FC1171, FC1050 | 66, 283, 249 | 46, 104, 152 | same | 0 |

Each month's pull equals the site's reported count. The totals (1,919 filings, 194 dockets, 210 confidential, and every per-docket count) recompute exactly. The index covers filings *by* Pepco. Pepco data inside orders and other parties' filings is outside it.

### 2. Problems

| Claim | What is wrong | Severity |
|---|---|---|
| "Still not public: feeder load, feeder ratings, solar by feeder" | True of these dockets only. Pepco's public maps give a rating and spare capacity for 670 DC feeders, and active generation in kW for 174 radial feeders (lane C, C1 and C2; `C/map-derived/`). Pepco describes the load and heat maps itself in filing 213424. Load over time is still not public. | Changes the answer |
| "258 of 302 recently active feeders" | 302 counts only feeders that had an outage. The DC map has 670. Of those, 211 have a customer estimate: 174 of 250 radial, 37 of 420 network. The other 47 estimates are for feeders not on the DC map. | Changes the answer |
| Two sales totals "not explained" | Largely explained below. Calibrate to about 10.1–10.2 TWh, not 9.1. | Changes the answer |
| Crosswalk `n_outages` (776 outages) | Outages in both the yearly list and their own filing count twice. There are about 602 distinct feeder-days. The median feeder has 2, not 3, and 64 of 205 feeders rest on one. Main ward becomes a tie on 11 feeders. | Changes a figure |
| `interconnected_solar_by_quadrant_monthly.csv` | Includes 19.3 MW that is not solar (below). | Changes a figure |
| Control devices, 2025 | The feeder and substation tables for Q1 and Q2 2025 repeat Q4 2024 (27,546). A summary table in D-251503 gives the refreshed totals: 27,442 and 27,286. | Changes a figure |
| "We did not find a report for the second half of 2025" (EV) | It is in lane D's own index: filing 236190, 28 January 2026. It has 2025 kWh by quarter and ward, and 11,727 battery-electric vehicles in December 2025. | Changes a figure |
| Feeder customers | 17 of the 258 "latest" values are from 2020–2024. Old columns hold impossible values: 79,569 for feeder 00387 in 2021, 8,768 for 00208 in 2020. | Changes a figure |
| DER additions, Q1 2024 | 51 substation names carry a stray `s` prefix ("s     Veazey East"). Joins on name will fail. | Minor |
| `interconnection_requests_quarterly.csv` | Approvals to install are blank for Q3 2024 to Q1 2025, but are printed: 1,117, 1,303 and 916. Level 1 for Q1 2026 is 581. | Minor |
| "No home charging load is published" | True citywide. One small exception: two apartment chargers used 1,292 kWh and added 12 kW in the first half of 2025 (filing 227569). | Minor |

### 3. Extracted tables

| Table | Rows tested | Errors |
|---|---|---|
| Outage events | 62, plus a full re-parse: 16,149 rows both times | 0 |
| Reliability indices | 62 | 0 |
| Control devices, feeder / substation | 62 / 42 | 0 / 0; feeder rows short in Q4 2023, Q1 2024 and Q2 2026, as disclosed |
| DER additions | 62 | 0 in values; 2 bad names |
| Solar peak reduction | 42 | 0 |
| Customers, sales, demand | 62 | 0 |
| Arrears | 62 values | 0 |
| Payment plans | 62 | 0; three zeros are blanks or dashes in the source |
| Smart meters | 36 values | 0 |
| EV kWh, 2022 to Q2 2026 (image) | All annual, Q1 and Q2 2026 values | 0 |
| ZIP chart (image) | All 21 | 0 |
| Control events | 11 of 13 | 0 |
| Interconnection requests | All 12 request counts | 0; blanks as above |

No table is wrong throughout. **Do not use as they stand:** the ward crosswalk as a location, the quadrant table as solar, and the Q1–Q2 2025 control-device rows.

### 4. Customers per feeder: holds, with limits

**Re-derived** with a separate parser and a simpler rule for major-event days (drop days above one threshold of customer minutes). Against lane D's values: 831 feeder-years, median gap 0.02%, 806 within 5%, 817 within 10%.

| Test | Result |
|---|---|
| Pepco's own counts, same year (lane A's priority-feeder table, 52 feeder-years) | 47 within 1%, all within 4% |
| DC plus Maryland customers on cross-border feeders, nearest year-end (122 feeder-years) | Median gap 6%; 82 within 10%, 106 within 20% |
| Same, by lane D's label | High 4%, medium 6%, low 11% |
| Substation totals, where every listed feeder has an estimate | Fort Slocum 1.02 of Pepco's DC total; 52 is 0.90; 168 is 0.87; 146 is 0.82 once Maryland is removed |
| A feeder cannot lose more customers than it has | Broken in 31 of 831 feeder-years by over 5%, and in 7 by over 50% |

The Pepco statements cover only the *worst* feeders, where many outages make the arithmetic tight. The 0.02% should not be quoted for the rest. The cross-border test is the fairer guide.

**Error to attach:** high ±5%, medium ±10%, low ±25% or leave out. Drop any value below the largest single outage on that feeder.

**A modeller may** use the totals to size radial feeders, weight feeders within a substation, and check a synthetic building-to-feeder assignment.

**A modeller may not** use them to split homes from businesses, count apartments (a master-metered building is one customer), describe downtown network feeders, add them up to a citywide total, or read year-to-year change as growth, since Pepco switches load between feeders. Cross-border values include Maryland.

### 5. Feeder to ward: do not use as a location

- **Thin.** 108 of 205 feeders have two or fewer distinct outages.
- **Against the feeder lines on Pepco's map** (lane C): 170 feeders can be compared. The main ward agrees on 132 (78%). On 10 feeders, none of the line is in the ward we assigned.
- **Feeders cross wards.** 64 of the 170 have over 5% of their line in two or more wards. The crosswalk calls 133 single-ward, and 39 of those are not.
- **Other sources:** tree-trimming schedules agree on 105 of 117 feeders, and city work permits naming one feeder on 82 of 94.
- **Pepco's own ward field is sometimes wrong.** At least 26 rows pair a ward with a quadrant it does not reach. The source prints 17th and Franklin St NE as Ward 1.
- **Use instead** `C/map-derived/dc_feeder_ward_shares.csv`: shares by ward, 670 feeders. Keep the outage table only for feeders not on that map. `feeder_master.csv` carries the weaker ward.

### 6. Air-conditioner control: what is measured

- **Counted:** premises and devices listed as *active in the program*, by cycling level, at quarter-end. That is not devices that responded.
- **Assumed:** 0.85, 0.99 or 1.105 kW a device. The same factors apply to every substation and quarter, with no weather, time or response rate. The 22.9 MW is this product.
- **Events:** date, start, end and type only. No load drop, participation or override rate. The reports also give PJM revenue ($123,645 in 2023, $94,669 in 2024, $154,009 in 2025), which is not a load measurement.
- **Looked for a measurement:** Pepco's 2014 evaluation and its correction (filings 49718 and 51421) contain no metered kW per device. "Not published" stands on what we opened.

### 7. Community solar output: holds, use the right column

- 7,776 rows, 259 sites, no duplicate site-months. Site meters total 76.0 GWh and Pepco meters 76.9 GWh. Where both read, 5,874 of 6,957 pairs agree within 5%.
- **The Pepco column is not a clean monthly series.** On 272 rows, at 113 sites, it is zero while the site meter ran. On 216 rows it is over 1.5 times the site meter, often a catch-up reading. Use the site meter for monthly shape and either for site totals.
- **Yield holds:** 1,285 kWh per AC kW by our method (214 site-years, 133 sites), against 1,283. Lane C's 1,072 in 2022 is per DC kW, so the two are not in conflict.
- These are community solar sites only. Do not apply the yield to small home systems without a check.

### 8. The 9.1 and 10.1 TWh

| Year | Market report (D11) | EIA-861, Pepco DC | Rate case, actual sales |
|---|---|---|---|
| 2020 | 8,834 GWh | 9,782 | 9,860 |
| 2021 | 8,936 | 10,080 | 10,159 |
| 2022 | 9,115 | 10,238 | 10,186 |
| 2025 | 9,097 | 10,248 | not available |

- **The market report is the odd one out,** about 1.0–1.1 TWh low every year. The 10.14 TWh in D-248787 fits the other two. All three come from Pepco, so this shows consistency, not independent measurement.
- **Where the gap is.** In 2025, Standard Offer sales nearly agree (3,110 against 3,232). Competitive supply does not (5,987 against 7,006). Almost all the gap is in energy bought from other suppliers.
- **Homes.** The market report's residential line equals schedules R and RAD within 1% (7,493 against 7,540 GWh over 41 months). It leaves out master-metered apartments, about 240–260 GWh a year.
- **The rest is not proven.** Metro (about 330 GWh) and one industrial customer (about 200 GWh) appear in EIA and may be missing from the report. Our matching of schedules could not settle it.
- **Use:** about 10.1–10.2 TWh for the city total. Use the market report only for homes on R and RAD.

### 9. The 19 MW that is not solar: confirmed

- The December 2026 list holds seven generators totalling **19.27 MW**: co-generation, combined heat and power, and natural gas. DD2 counts eleven entries in the October list, which we did not reconcile; the megawatts agree.
- December 2026 breaks down as 292.8 MW solar (24,243 systems), 19.3 MW generators, 2.4 MW storage or storage with solar, and 0.03 MW other. The total is 314.5 MW.
- **The amount changes over time,** so do not subtract 19 MW from every month: 8.6 MW to June 2025, 12.3 MW in August 2025, 19.3 MW in the June, October and December 2026 lists.
- By quadrant in December: 9.4 MW northwest, 0.2 southwest, 9.7 with no quadrant found.
- The findings text does say "including a few generators and batteries". The file name and column guide do not.

### 10. Joins

- **Feeder number, lanes D and C:** works after removing leading zeros. 255 of 302 active feeders are on the DC map; the other 47 are not.
- **Feeder master:** no duplicate feeders. The counts of 275, 225 and 258 recompute. Substation numbers agree with lane A on 103 of 107; the four that differ are 00128, 00365, 14896 and 14900.
- **Veazey "1.52":** explained by Maryland customers. It falls to 0.82 without them.

### 11. Publication care

- **No names, account numbers or house numbers** were found in the extracted tables. Community solar rows keep an installation number that links to an owner name and address in the public filing. Consider replacing it with a random number.
- **Confidential filings:** 210, listed by title with no link or content.
- **Small counts:** some feeders have fewer than ten customers or control devices. Do not show them in a product.
- **Market report:** its cover letter carries standard "should be designated as confidential" wording, but the copy used is marked PUBLIC and holds only the aggregate.

### What the synthesis may rely on, and what it must not

**May:** the index; every extracted value outside the exceptions above; customers on radial feeders with the errors given; community solar output from the site meter; 10.1–10.2 TWh.

**Must not:** say ratings or solar by feeder are not public; quote 0.02% as the general error; use the outage-based ward as a location; call the 22.9 MW measured; use the quadrant table as solar; calibrate the city to 9.1 TWh.
