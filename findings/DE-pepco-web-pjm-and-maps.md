# DE: Pepco's website, PJM, federal data and maps

**Lane:** E of the Pepco public data survey (`prompts/_data-common.md`)
**Date:** 2026-12-24
**Check status:** passed with corrections

## Answer to the hypothesis for this lane
1. **Right.** Pepco's data is public but scattered, and the pieces join on feeder number, substation number, tariff class and zip code.
2. **DC can be separated from Maryland, hour by hour, although PJM never does it.** Pepco's own loss study prints the split. We reproduced it for 2020 to 2026: DC is about 36% of the zone's energy and 30% to 33% of its peak.
3. **The supplier-site codes are mostly settled** from a 2013 filing. The key pair, homes with and without electric heating (RDSH, RDNS), is still a strong inference.
4. **Feeders can be tied to places from three new sources:** city construction permits (159 feeders, by block), Pepco's neighborhood lists (182 feeders) and FERC's substation list. None says which buildings a feeder serves.
5. **A customer count by zip code exists** since 2020, in the city's copy of Pepco's outage map. We found it nowhere else.

**Confidence:** high on the extracted numbers that match a printed total (listed below); medium on the DC share, which rests on 2011 loss factors; medium on "not found" statements.

## Access recipe
- **pepco.com pages** are an empty shell; the text comes from `eudapi.pepco.com`, which is not on our approved list and was not tried. PDFs open directly under `https://www.pepco.com/cdn/assets/v3/assets/bltbb7c204688a1a6a8/<file id>/<version id>/<name>`. Find them by web search.
- **E-docket:** see lane C's recipe (`findings/DC-medsis-and-grid-modernization.md`). Numbers below such as "59805" are `attachId` values.
- **Supplier site** `https://supplierrt.pepcoholdings.com/`: plain `curl` works; a browser user-agent without cookies is rejected.
- **EIA:** plain `curl` works; a browser user-agent returns 403.
- **PJM:** planning files open under `https://www.pjm.com/-/media/DotCom/planning/res-adeq/load-forecast/`.
- **DC GIS:** `https://maps2.dcgis.dc.gov/dcgis/rest/services/<layer>/query?where=…&f=json`.
- **Pepco map items:** use the `hub.arcgis.com` download route in lane C's recipe.

## How DC can be separated from the Pepco zone
**What PJM publishes.** Everything is for the PEPCO zone: Pepco DC, Pepco Maryland and the SMECO cooperative. PJM shows SMECO apart in two places: the five peak hours, and the large-load additions. It never shows DC.

**The method**
1. Take hourly DC load for the three classes on the supplier site.
2. Multiply by the DC loss factors in the supplier tariff (28566, p.40): 1.0572 for homes and small commercial. For the large class we used 1.0472, a blend weighted by 2011 sales.
3. Divide by the zone's hourly load from EIA-930.
4. The remainder is Maryland, SMECO and unaccounted energy.

**Result (our calculation)**

| Year | DC at zone level, GWh | Zone, GWh | DC share of energy | Zone peak | DC share at that hour |
|---|---|---|---|---|---|
| 2020 (March on) | 8,309 | 22,726 | 36.6% | 6,041 MW, 20 Jul, hour 17 | 30.4% |
| 2021 | 9,845 | 28,491 | 34.6% | 5,935 MW, 12 Aug, hour 18 | 31.0% |
| 2022 | 10,673 | 28,961 | 36.9% | 6,036 MW, 9 Aug, hour 18 | 32.3% |
| 2023 | 10,233 | 27,767 | 36.9% | 6,069 MW, 28 Jul, hour 18 | 31.5% |
| 2024 | 10,329 | 28,346 | 36.4% | 6,251 MW, 16 Jul, hour 18 | 30.9% |
| 2025 | 10,435 | 28,811 | 36.2% | 6,113 MW, 24 Jun, hour 18 | 32.7% |
| 2026 (to Dec) | 10,002 | 27,523 | 36.3% | 5,925 MW, 2 Jul, hour 18 | 33.1% |

**Pepco's own split supports it**

| Period | DC | Maryland | SMECO | DC share | Source |
|---|---|---|---|---|---|
| Peak, 22 July 2011, hour 15 | 2,461.6 MW | 3,699.4 MW | 815.2 MW | 35.2% of 6,999.0 MW | 59805, Exhibit 4B, PDF p.48 |
| 2011 energy | 12,084 GWh | 16,073 GWh | 3,655 GWh | 37.8% of 31,968 GWh | 59805, Exhibits 2C and 4A, PDF pp.20, 46 |
| 2015 energy | 11,574 GWh | 15,102 GWh | not noted | 38.0% of 30,417 GWh | 86380, OPC request 6-36, Att. R, p.2 of 28 |

**Limits.** DC's share falls in late afternoon and evening (38% at midday, 34% at hour 21) and in January (34%), so one fixed percentage is wrong. We used energy factors at the peak; the peak factors are 2% to 4% higher. Hours with a share outside 20% to 65% were dropped as bad data. The 2021 share is low and unexplained.

## Supplier-site code definitions
**Primary document:** Pepco's Supplier Coordination Tariff filing of 30 August 2013 (FC945-2013-E-2802, 59805). Exhibit 4A, PDF p.46, prints class codes beside class names. Page 10 says the class demands come from Pepco's Load Settlement System.

| Codes | Meaning | Basis |
|---|---|---|
| DRTM, DCMMA, RAD | Time-metered homes; master-metered apartments; Residential Aid Discount | Printed as DCRTM, DCMMA, DCRAD |
| DCND, DSGT | General Service without, and with, a demand meter | Printed as DCDSND, DCDSGT |
| DCGT, DCGTHV | Large time-metered, low and high voltage | Printed |
| SL, TS, TN | Street lights; traffic signals; telecom network | Printed |
| RDNS, RDSH | Homes without, and with, electric space heating | **Inference.** Their curves were identical to RAD and RADAE from 2014 to July 2017. DCRADAE is a printed code for the aid discount's all-electric class (86380, PDF p.46). The old tariff ties all-electric service to space heating (2014 book, p. R-4) |
| DCGS | General Service with a demand meter | Inference; the code alone is not printed |

Pepco's own list, "Rate Class/Load Profile Information", is linked on its Registered Suppliers page. We could not fetch it. All 26 codes are in the CSV.

**The site offers DC two public forms only:** profiles by code, and hourly totals for three classes. We found no loss factors, weather response, peak-load contributions, calendars, customer counts or zip files without a login.

## Catalogue
| ID | Title and place | Date | File | Measures (units) | Granularity and rows | Keys, with examples | How often; earlier years | Public? | Model need and join | Quality notes |
|---|---|---|---|---|---|---|---|---|---|---|
| **E-T02 to E-T14** | DC rate schedules: archived and current books on pepco.com, plus compliance filings 17144, 19237, 23994, 80388, 184833 | 2010 to 2026-10-01 | PDF; current book 504 KB | Customer, energy and demand charges | 18 schedules, 10 effective dates | `R`, `MMA`, `GS ND`, `MGT LV` | On each rate order; four older books still open | Public | Bill impact; apartment schedule | See checks and gaps |
| **E-T15** | Riders and surcharges, one-page sheet and filings | 2000 to 2026-10-13 | PDF, 144 KB | $/kWh | Rider by schedule | `PSOS`, `RADS`, `SETF`, `UPC` | On change; old versions overwrite the same link | Public | Bill impact | SETF steps for 2020 to 2023 not found |
| **E-T16** | Standard Offer Service energy and transmission rates | June 2014 to May 2027 | PDF filings | $/kWh, $/kW | Schedule and period | `Schedule R` | Yearly, with mid-year changes | Public | Bill impact | Two gaps for Schedule R |
| **E-LOSS** | Loss factors, Supplier Tariff Schedule 2 (59805, 28566) and component study | 2013-08-30; 2014 | PDF scan, 68 pp., 21.0 MB | Multiplier, % | Class; circuit type | `General Service Low Voltage` | Rare: 2000, 2011 studies for DC | Public | Losses; joins by class | Maryland moved to a 2024 study in July 2026. No DC filing of it found |
| **E-ZONE** | Zone split by jurisdiction and class (59805; 86380) | 2011; 2015 | PDF | kW, kWh | Class | `DCRESIDNTL`, `MDGT-LV` | With each loss study | Public | Separates DC from the zone | Read from page images |
| **E-SEG** | Supplier site profile forms; code list from 59805 | 2013 to now | Web form | kWh per customer by hour | 17 codes in use, hourly | `RDNS`, `DCMMA`, `DRTM` | Daily; from about July 2013 | Public; terms unread | Class load shape | Described only. A 12 August 2026 request returned no rows |
| **E-DR615** | Monthly kWh by detailed class (86380, PDF pp.46-48) | 2019 | PDF | kWh, actual and weather-corrected | 2016 to 2018, monthly | `DCAE`, `DCRADAE`, `DCMMAAE` | On request | Public | **Electric-heating split** | 2016 General Service and time-metered rows hold large reclassifications; use 2017 on |
| **E-EIA930** | Hourly demand by PJM sub-region, `https://www.eia.gov/electricity/gridmonitor/sixMonthFiles/EIA930_SUBREGION_2025_Jan_Jun.csv` | July 2018 on | CSV, about 26 MB per half-year | MW | Pepco zone, hourly; 72,259 hours | `Sub-Region` = `PEP` | Daily; 17 half-years | Public | Hourly zone load, no PJM account | Whole zone. Missing from about 9 July to mid-September 2018, and about a day around most clock changes |
| **E-PJM** | 2026 Load Forecast and data files | Jan 2026 (table B-9 revised Feb) | XLSX | MW, GWh | Zone, by year and month to 2046 | `PEPCO` | Yearly; reports from 2007 in one ZIP | Public | Growth, solar, vehicles, batteries | Zone only |
| **E-PJM-H** | Hourly forecast for the zone, `pepco-hourly-forecast.zip` | Dec 2025 | ZIP, 354 MB | MW | Hourly, 2026 to 2046, 21 workbooks | zone | Yearly | Public | Future load shape | Not extracted |
| **E-5CP** | `summer-2026-peaks-and-5cps.pdf` | 2026-11-16 | PDF | MW | Five hours; SMECO shown | `PEPCO`, `SMECO` | Yearly | Public | Peak check | |
| **E-PJM-DR** | 2026 Demand Response Activity Report | Dec 2026 | PDF | MW, locations | Zone: 792 load-management locations, 153.3 MW | `PEPCO` | Monthly | Public | Virtual power plant ceiling | DER report is PJM-wide only |
| **E-861** | EIA-861, Pepco DC (utility 15270) | 2020 to 2025 | ZIP of XLSX | Sales, revenue, customers, solar, meters, circuits, reliability | Utility and state, yearly | `15270`, `DC` | Yearly; back to 1990 | Public | Outside check on totals | Peak demand and losses include Maryland |
| **E-861M** | EIA-861M utility rows | Jan 2013 to Oct 2026 | XLSX | Sales, revenue, customers, solar MW | Utility and state, **monthly** | `15270`, `DC` | Monthly | Public | Monthly calibration | Delivery-only rows start in 2020 |
| **E-FERC1** | FERC Form 1, filed with the PSC: 102772, 124207, 168145, 188530, 204128, 222062, 241993 | 2019 to 2025 data | PDF, 137 to 250 pp. | Substation capacity (MVA), transformers, monthly peaks, sales by schedule | Substation; company | `Substation No. 10, Washington, DC` | Yearly | Public | Ratings; joins on substation number | Text is scrambled in at least four filings from 188530 on. Sales by schedule combine DC and Maryland |
| **E-TOPS** | DC construction permits, `DDOT/TOPS/MapServer/0` | 2007 to now | REST | Location, work text | 572,051 permit locations; 57,420 Pepco | `FEEDER 14023`, `BLOCK OF RHODE ISLAND AVENUE NE` | Live | Public | **Feeder to street block, ward, zip** | Work text holds staff names and emails: not copied |
| **E-NBHD** | Feeder neighborhoods in annual reports (78934 pp.24, 82-85; 58518; 221776 and others) | 2012 to 2025 | PDF | Names | 182 feeders | `15001`, `16th Street Heights`, `Fort Slocum` | Yearly for some feeders | Public | Feeder to neighborhood | Covers selected feeders |
| **E-OUTZIP** | Outage map copy, `DCGIS_APPS/PepcoPowerOutages2020/MapServer/1`, `/4` | Aug 2020 on | REST | Customers by zip, customers out | Zip group; 1,072,574 archived rows | `20017`: 9,387 | Frequent snapshots | Public | **Customers by place** | Zips are grouped; Maryland zips are labelled DC |
| **E-GIS-1** | Pepco street projects, `DDOT/PTP/MapServer/25` to `27` | 2022 on | REST | Lines, dates | 116 Pepco | `Fdr 14787 - Morse St.` | Live | Public | New capacity | Few name a feeder |
| **E-ENV** | Older street projects, `DDOT/Envista/MapServer/1`, `/2` | About 2014 to 2015 | REST | Lines | 125 Pepco rows | `Pepco Feeder 15183` | Not updated | Public | As above | Not extracted |
| **E-QUEUE** | Interconnection queue map, item be2411fe989849a0bdccec8bd386e193 | 2024 Q4 | JSON | kW | 26 projects, 21 with a feeder | `8__Feeder` 14093, `129CN` | One release | Public | Solar by feeder and zip | `129CN` and similar look like network group codes |
| **E-PLUG** | DC PLUG feeders, items 72ecd3657a2f43b4887f3b8f2a2536a3 (6 outlines) and 94c082bdda7140d593e515108b2cfb69 (20 points) | 2021; edited 2024 | CSV | Status, plan | Feeder | `Feeder 14758`, `WardNumber` 8 | Irregular | Public | Undergrounding | Statuses in the two layers disagree |
| **E-SUB1999** | Electric substations, `DCGIS_DATA/Planimetrics_1999/MapServer/25` | 1999 | REST | Outline | 19 | none; name field blank | Once | CC BY 4.0 | Substation place | Old |
| **E-UBID** | Building footprints with UBID, `DCGIS_DATA/Facility_and_Structure_WebMercator/MapServer/17` | Current | REST | Outline | 185,695 | `UBID`, `SSL` | Updated | Public | Building key | See joins |
| **E-EUDS** | Pepco Energy Usage Data System (whole-building totals) | FAQ, 2024 | PDF, web form | kWh by building | Building, monthly | address | On request | Owner only | Measured building load | Tenants must consent when a building has four or fewer accounts |
| **E-SOS** | Overview of the SOS bidding process | Sept 2024 | PDF | DC peak contributions (MW) | Three service types | `Residential`, `Small`, `Large` | Yearly | Public | DC peak check: 2,091.6 MW | |

The feeder rating, hosting-capacity and heat-map layers belong to lane C. Its `map-derived/` tables hold all 670 DC feeders.

## Extracted tables and what they show
**Rates**
- **Schedule R delivery rates rose sharply in 2025 and 2026.** Summer use above 400 kWh went from $0.03011 in 2023 to $0.04895 in 2025 and $0.05659 in 2026. The customer charge went from $16.09 to $18.09.
- **Master-metered apartments now pay the reverse shape.** Their customer charge fell from $11.84 to $1.78 a month between 2021 and 2026, while the energy charge reached $0.05928 per kWh, flat all year.
- **Schedules AE and R-TM were folded into R on 13 August 2018.** After that date the tariff no longer identifies electrically heated homes.
- **Standard-offer energy for Schedule R above 30 kWh** was $0.07207 in June 2014, $0.128 in June 2025 and $0.14795 in November 2026.

**Electric heating.** All-electric homes (DCAE) used 494 GWh in 2017, against 1,387 GWh for other Schedule R homes. That is 26% of the residential total outside the aid discount.

**Losses.** DC multipliers are 1.0572 for energy and 1.0963 at peak for homes. By component at peak, a 13 kV overhead feeder loses 2.7% and an underground one 0.3%.

**Zone outlook.** PJM has the zone near 6,000 MW through 2029, then 8,170 MW in 2046. Large loads add 1,064 MW from 2036: 729.6 MW in the Pepco area and 334.4 MW in SMECO. PJM does not say how much of the 729.6 MW is in DC.

**Solar.** Net-metered solar in DC grew from 37.5 MW in December 2017 to 207.9 MW in December 2025.

**Customers by zip.** The zip counts for the second half of 2026 add to 317,000 to 322,000. The map's own District total is 324,393.

### Checks against printed totals
| Table | Result |
|---|---|
| 2011 peak, 13 DC classes | Match: 2,281,372 and 2,461,642 kW. Jurisdictions also add to 6,507,550 and 6,999,000 |
| DC energy, 2011 and 2015 | Match: 11,562,055,412 and 11,289,763,243 kWh |
| Monthly kWh by class, 2016 and 2017 | All 48 months match the printed DC total within 1 kWh |
| FERC substations | Match both years: 33,367 MVA and 438 transformers, whole company |
| PJM monthly forecast | 2026 months add to 28,552 GWh, as in table E-1 |
| EIA-861M against EIA-861 | 2025 match: 3,231,861 MWh bundled, 7,006,085 MWh delivered |
| Distribution rates | Against a second document: 264 match, 4 do not, 189 had no second copy. One mismatch is a scanning error in the second copy; three are 2022 apartment rates later revised (143918) |
| Zone hourly load | At the five 2026 peak hours EIA-930 is within 1.5% of PJM's settled values |
| Loss factors, neighborhoods, riders, projects | No printed total to test |

## Surprises
1. **An hourly metered series for the zone needs no PJM account.** EIA publishes it as plain CSV.
2. **City permits name Pepco feeders by street block.** Pepco's permit writers put feeder numbers in the work text.
3. **DC appears still to use 2011 loss factors.** We found no newer DC filing. Maryland changed in July 2026: its low-voltage peak factor is 1.0687, against DC's 1.0964, but its energy factor is slightly higher, 1.0614 against 1.0572. If DC follows, its share of the zone peak falls by about 2.5%.
4. **FERC Form 1 gives substation capacity by number**, though recent copies cannot be searched as text.
5. **The District's outage archive holds Maryland zips marked "DC".** Filter on the zip, not the state field.

## Joins tested
| Join | Result |
|---|---|
| Permit feeders to lane C's map | 901 locations tested; 97.4% fall in a ward the feeder's mapped line crosses. For permits naming one feeder, 618 of 628 (98.4%) |
| Permit feeders not on the 2026 map | 42 of 159, mostly older 4 kV numbers; probably retired (judgment) |
| Neighborhood feeders to the map | 121 of 182 are on the 2026 map |
| FERC substations to lane A | 27 of lane A's 33 numbers match a "Washington, DC" entry. Not matched: 27 (Takoma, listed in Maryland), 38-5, 93, 98, 230 and B |
| FERC capacity to lane C's ratings | Same order of size but different measures; FERC adds up all transformers. Harvard (13) and Harrison (38) are far lower in 2020, which predates rebuilding |
| Queue feeders to the map | 15 of 21 match |
| BEPS buildings to footprints by UBID | **Fails.** The `UBID` field is empty in all 1,984 rows. Use `SSL`, `MAR_ID` or coordinates |
| Profile codes to tariff classes | Work through `segment_code_dictionary.csv` |

## What is still missing
- Any public table tying buildings or addresses to the feeder that serves them.
- DC shown apart from Maryland in any PJM file.
- Secondary network boundaries as areas.
- **Tariff gaps:** steps before 2010; the 2008, 2009 and one 2010 filing are unreadable scans; the SETF steps for October 2020 to 2023; Schedule R energy rates for June 2017 to May 2018 and June 2019 to May 2020. The Bill Stabilization Adjustment, Procurement Cost Adjustment, street-light lamp rates and Community Renewable Energy rider are not in the CSVs. So the tariff history is **not complete** for every rider.
- Whether Pepco will file the 2024 loss study in DC.
- Pepco's profile code list, and the site's terms of use.
- PJM's rules for small aggregated resources (FERC Order 2222) and their data duties were not reviewed.
- Pepco's electric-vehicle, climate and reliability web pages could not be read (see the recipe). Lane C covers the filed versions.

**Hosts worth approving, most useful first:** `eudapi.pepco.com` (page text and the code list), `services3.arcgis.com` (live Pepco map layers), `dataminer2.pjm.com` (metered zone load back to 1993; needs an account), `psc.maryland.gov` (a 2024 FERC Form 1 that may be readable), `maps.exelonutilities.com`.

## Log of attempts
| Tried | Result |
|---|---|
| `https://services3.arcgis.com/…`, `https://services1.arcgis.com/…`, `https://www.arcgis.com/…` | Blocked by the session proxy (403) |
| `services7.arcgis.com`, `maps.exelonutilities.com`, `eudapi.pepco.com`, `dataminer2.pjm.com` | Not on the approved list; not tried |
| `https://www.pjm.com/-/media/DotCom/markets-ops/ops-analysis/historical-load-data/2015-hourly-loads.xls` and 2016, 2017 | Returned the site's web page, not a file |
| `https://www.pjm.com/pub/account/loadhryr/2014.xls`, `2004.zip` | 404 |
| `https://maps2.dcgis.dc.gov/dcgis/rest/services/DDOT/SmoothStreets/…` | Service not found |
| `https://hub.arcgis.com/api/v3` search | 410, retired |
| `https://opendata.dc.gov/api/search/v1/collections/all/items?q=…` | "pepco", "feeder", "electric utility", "solar permits": nothing. "substation": the 1999 layer |
| All 268 map services and 2,758 layers on `maps2.dcgis.dc.gov` | Field names read; no Pepco feeder or network layer |
| Item searches for owners Pepco, PHI and DC GIS | Layers listed above and in lane C |
| PJM zip-code and sub-zone workbooks | No Pepco sheet |
| 146913 (third undergrounding plan) | Cover letter only, 3 pages |
| 74710 (order for a feeder service-area map) | The map it orders was not found. Priority-feeder pages in the annual reports carry map images only |

## Sources
All accessed 2026-12-24. E-docket files: `https://edocket.dcpsc.org/apis/api/Filing/download?attachId=<number>&guidFileName=<name from the listing>`. Below, "assets" stands for `https://www.pepco.com/cdn/assets/v3/assets/bltbb7c204688a1a6a8`.

- Current DC tariff: assets`/blt1592c0ff5185f738/6ae4c0f1649b08a6166fb854/Pepco_DC_Current_Tariff_as_of_October_1_2026_v01.pdf`
- Surcharges: assets`/bltc885fc58885f93bd/6acfcdafb39d884ac14920cd/DC_Applicable_Surcharges_for_Web_10.13.2026_.pdf`
- Archived book, 2010: assets`/blt797b91214d88ad1c/6475e80600107ec5fac40dad/DC_Current_Rate_Schedule_Effective_032310.pdf`
- SOS overview: assets`/bltabfeebb37859927e/66fef71b4c601d73be50f1c4/Pepco_DC_Overview_of_the_RFP_Process.pdf`
- Energy usage data FAQ: assets`/blt99939ff5392c34fb/66f698ddff3a34540f90b973/PHI-BGE_Frequently_Asked_Questions_Final.pdf`
- Supplier site: `https://supplierrt.pepcoholdings.com/ProfileData.aspx?cmp=Pepco`, `https://supplierrt.pepcoholdings.com/SalesWithoutUFE.aspx`
- EIA-861: `https://www.eia.gov/electricity/data/eia861/zip/f8612025.zip` and `/archive/zip/f861<year>.zip`
- EIA-861M: `https://www.eia.gov/electricity/data/eia861m/archive/xls/Energy_Delivery_2025.xlsx`, `…/xls/sales_ult_cust_2026.xlsx` and sister files
- EIA-930: `https://www.eia.gov/electricity/gridmonitor/sixMonthFiles/EIA930_SUBREGION_<year>_<Jan_Jun or Jul_Dec>.csv`
- PJM: `2026-load-report-tables.xlsx`, `2026-load-report-data.xlsx`, `total-load-adjustments-breakdown.xlsx`, `distributed-solar-battery-nameplate.xlsx`, `weather-normalized-peaks.xlsx`, `pepco-hourly-forecast.zip`, `previous-load-forecast-reports.zip`, in the folder given in the recipe
- DC GIS and map items: paths and item numbers in the catalogue
- Data dictionary: `data/pepco-public/E/README.md`. Scripts: `analysis/D-E/`

## Check
Independent check, 2026-12-24. Scripts: `analysis/D-E-check/`.

**Verdict:** passed with corrections. The extracted numbers are sound. Four statements are out of date or wrong: DC's loss factors, the peak share, the "inference" label on the heating codes, and "None says which buildings a feeder serves".

**Claims checked:** every point named in the check brief, all 22 tables, and the high-value catalogue rows. "Look-up" below means the value was found on the cited page; it does not prove the label beside it, except where I read the page image or the rate table.

### Problems
| Claim | Source | What is wrong | Severity |
|---|---|---|---|
| "DC appears still to use 2011 loss factors. We found no newer DC filing"; "Whether Pepco will file the 2024 loss study in DC" | E-docket ET2026-02, attachId 247047, 10 July 2026, 59 pp. (lane D2 lists it as D2-8) | **Pepco filed it in DC on 10 July 2026**, proposed effective 1 September 2026. Homes and small commercial: 1.06143 energy, 1.06867 peak. All large time-metered: 1.03435 and 1.03933. It covers 2022 load. The docket holds only the proposal, so I found no approval | Changes the answer |
| Loss studies for DC: "Rare: 2000, 2011" | 86380 PDF p.201; 192317 | A 2015 study is in a file this finding cites for its 2015 split. A 2017 study is in lane B's tables | Changes a figure |
| DC is "30% to 33%" of the zone peak | `dc_share_of_pepco_zone_by_year.csv` | Uses energy loss factors at the peak hour, and a class series that is missing load. Better range: **32% to 35%** (below) | Changes a figure |
| "The 2021 share is low and unexplained" | EIA-861 against supplier site | **Explained.** The supplier-site total is only 93% of EIA retail sales in 2021, against 97% to 100% in 2022 to 2025. Scaled to EIA, 2021 is 37.1%, like the other years | Changes a figure |
| RDSH and RDNS are "still a strong inference" | 15229 (FC945, 2 May 2001, Appendix A); 31976 (FC1087, 25 Oct 2011, PDF p.8) | **Settled.** Pepco prints both codes: residential non-space heating, and residential electric space heating | Changes the answer (strengthens it) |
| "None says which buildings a feeder serves" | Outage and manhole-event reports, for example 143833, 59862, 21994 | Overstated. Hundreds of report lines print one street address beside one feeder (below). No complete table exists | Changes the answer (softens it) |
| "hourly metered series" | EIA-930 instructions | Same zone, but not PJM's settled series (below) | Changes how it is used |
| Rates given with no caveat | `findings/Q10.md`, S11 | The 2025 and 2026 rates are in force but provisional after the March 2026 court ruling. The monthly billing credit ($0.62 on R and MMA, $0.75 on several commercial schedules) is on the tariff sheets but not in the CSV | Changes how it is used |
| PIV-Green rider, page 90 | Tariff book, 1 October 2026 | The value is on PDF p.89 | Minor |

### DC's share of the zone, re-derived
I rebuilt the hourly match from the raw files. The finding's yearly shares reproduce to four decimals, and so do its peak hours.

**Loss treatment in the finding:** 2011 energy factors at every hour, 1.0572 for homes and small commercial and 1.0472 for large. These also gross up for Pepco's own use. Pepco's 37.8% does not, a difference of about 0.4% of the share.

| Year | As published | Scaled to EIA sales, 2011 factors | Scaled, 2024 factors | Peak hour: published | Peak hour: scaled, 2011 peak factors | Peak hour: scaled, 2024 peak factors |
|---|---|---|---|---|---|---|
| 2021 | 34.6% | 37.1% | 36.8% | 31.0% | 34.5% | 33.3% |
| 2022 | 36.9% | 36.9% | 36.6% | 32.3% | 33.5% | 32.3% |
| 2023 | 36.9% | 37.1% | 36.8% | 31.5% | 32.8% | 31.7% |
| 2024 | 36.4% | 37.3% | 37.1% | 30.9% | 32.7% | 31.6% |
| 2025 | 36.2% | 37.2% | 36.9% | 32.7% | 34.7% | 33.6% |

- **Use 37% for energy, plus or minus 1 point.** This is close to Pepco's 37.8% (2011) and 38.0% (2015).
- **Use 33% at the zone peak, plus or minus 2 points.** Scaling the peak hour by the annual sales gap assumes the missing load has the same shape. That is untested.
- **Newer Pepco peak data exist.** 86380, PDF pp.90-91, gives DC's load at the system peak by class for 2014 to 2018: 2,165 to 2,355 MW at generation level. The file totals leave out SMECO for most years. Only 2014 appears to include it, and there DC is 35.5%.
- **A second test points higher.** DC peak contributions of 2,091.6 MW are 35% of PJM's 2024 weather-normalized zone peak (6,015 MW). The bases differ, so treat this as an upper check.

**Error to attach if zonal hourly load is scaled to DC** (my test against the supplier-site series, 2021 to 2026):

| Method | Typical hourly error | Worst 5% of hours | At the peak |
|---|---|---|---|
| One fixed yearly share | 7% to 9% | above 15% to 20% | Annual DC peak **10% to 18% too high**; 10% to 17% too high in the zone's top 100 hours |
| Share by month, hour and weekday or weekend, fitted on other years | 4% to 6% | not computed | 0% to 13% too high on average in DC's top 20 hours |

Add about 1 to 2 points for losses and missing load. Do not size grid equipment from a scaled zone load. Where rights allow, use the DC class series directly.

### EIA-930 against PJM
- **Confirmed:** series `PEP`, named "Potomac Electric Power zone" in EIA's reference tables; hourly from 1 July 2018; 72,259 hours with a value and 2,046 without.
- **Definition:** PJM reports sub-region demand to EIA within one month of the operating day. I found no statement that later PJM settlement changes flow through.
- **Not identical to PJM's figures.** At the five 2026 peak hours EIA is 0.6% below to 1.4% above PJM. PJM's five values are "unrestricted" (reduced demand added back), so they are not plain metered load either.
- **Not tested:** hour-by-hour agreement with PJM's metered zone load, which sits behind an account. Attach about 1.5% until someone does.

### Segment codes
| Status | Codes |
|---|---|
| Printed as the exact code in the 2001 list | DRTM, DSGT, RDNS, RDSH, MMA1, DCND (includes temporary service), DCHV, SL, TS (then covered traffic signals and telecom) |
| Matched to a class name in the 2013 exhibit, code spelled differently | RAD, DCMMA, DCGT, DCGTHV, TN, MDMGT, MDGT |
| Printed in the 2011 response | RDNS, RDSH, DRTM, DCND, MRTMNS, MRTMSH, RMNS, RMSH, MDND; "MMAI" is probably MMA1 |
| Class code printed in 86380 | RADAE, as DCRADAE |
| Still inference | MMA2, DCNDT, DCGS, MGTLV |

- **Correction to the CSV:** DCHV is high-voltage time-metered service (Schedules GT 3A, GT 3B and GS 3A), printed.
- **Age:** no document found redefines these codes after 2011. Schedule AE closed in August 2018, so who is in RDSH since then is unconfirmed.

### Feeder locations from city permits
- **Method holds.** A fresh read of all 57,420 Pepco permit records finds the same 159 feeders. A sample of 25 rows all match the source.
- **Ward agreement reproduces:** 878 of 901 locations (97.4%). Shuffled wards agree 20% of the time, so the match is real. Counted by feeder it is 94.8%, and 101 of 117 feeders have no miss.
- **Placed by one permit only: 24 feeders,** of which 14 are on the 2026 map. Treat those as leads.
- **Coverage is thin:** 117 of the map's 670 feeders (17%). Permits and neighborhood lists together place 166 (25%).
- A location shows where Pepco worked, not whom the feeder serves.

### Tables
| Table | Test | Errors |
|---|---|---|
| Distribution rates | All 457 looked up on the cited page. All 2025 and 2026 rates for 11 schedules, and the 2021 to 2023 dates for R and MMA, read directly | 0 |
| Same, against `Q10.md` | All 22 rates in Q10's inventory table, effective 1 January 2026 | 0 |
| Riders | All 440 | 1 wrong page number |
| Standard-offer energy and transmission | All 1,649 | 0; 108 rows carry a disagreeing copy, so check those before use |
| FERC substations | 40 capacity rows read from the page image; totals 33,367 MVA and 438 match | 0 |
| Loss factors | Component losses and 2011 DC tariff factors read from source | 0, but **the 2024 DC factors are missing** |
| Zone split | 2011 peak read from the image; all 19 values for 2015 found | 0 |
| Class kWh, 2016 and 2017 | All 924 | 0 |
| EIA-861 | All values except meters and net metering for 2021 to 2024 | 0 |
| EIA-861M sales | 40 | 0 |
| PJM monthly; annual | All 252; four of the measures | 0 |
| Neighborhoods | 355 of 356; one row has no neighborhood | 0 |
| Customers by zip | 8 archived rows queried live | 0 |

**Do not use as is:** `dc_share_of_pepco_zone_by_year.csv` (use the table above) and the `basis_of_meaning` column of `segment_code_dictionary.csv`.

**Not value-checked:** net-metered solar by month, street projects, 1999 substations, and the queue (join only).

### FERC capacities
The numbers are right, with three limits:
- The 2019 and 2020 rows are identical, so they are one snapshot, not a trend.
- DC rows add to 6,491 MVA, but that includes transmission substations. Distribution rows alone are 5,013 MVA.
- Against lane C's 2026 ratings, 13 kV capacity is typically 0.9 to 1.4 times the rating. Harvard and Harrison are 0.46 and Waterfront 0.78. **Do not use FERC capacity as a firm rating.**

### Joins
All reproduce: neighborhoods 121 of 182, queue 15 of 21, substations 27 of 33, permits 117 of 159. Keep feeder numbers as text; zeros matter. In lane C's names, "Georgetown Sub. 12-13kV" is substation 12, and a simple number match reads it as 13. The UBID failure was not retested.

### "Not public" claims
- **Feeder to building: partly public.** A text search of filings already downloaded found about 417 distinct street addresses printed beside one mapped feeder, across 178 feeders. In 14 I read, all were real report lines, but some are the site of a fault or manhole, not a customer served. This could test a feeder assignment; it cannot build one. The count is unvalidated beyond that sample.
- **DC loss study and code list: public,** as above.
- **DC apart from Maryland in a PJM file:** nothing found to contradict it.

### Publication care
- **Address-and-feeder pairs may be private homes.** I stored none. Do not publish them.
- `dc_share_of_pepco_zone_by_year.csv` derives from the supplier site, whose terms are unread. The yearly shares in this file and above have the same origin.
- `customers_by_zip_from_outage_map.csv` is listed in `.gitignore`, as intended.
- Permit and street-project tables hold no emails or phone numbers. Permit rows do hold block addresses.

### What the synthesis may rely on
- The rate history, with the provisional-rates caveat and the billing credit added.
- 37% (plus or minus 1 point) of zone energy and 33% (plus or minus 2) at the peak.
- EIA-930 as zone load, to about 1.5% at the peak hours tested.
- RDSH and RDNS as homes with and without electric space heating.

### What it must not rely on
- 2011 loss factors as the latest DC filing, or the 2024 factors as approved.
- A single share for hourly or peak DC load.
- Permits as proof of which customers a feeder serves.
