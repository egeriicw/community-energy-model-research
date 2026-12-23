# Q5a — Pepco's public hourly load by class for DC

**Prompt:** follow-up to `findings/Q5.md` and `methods/M10-use-method-bill-impact.md` (Check)
**Date:** 2026-12-23
**Check status:** unchecked

## Answer
The site opens and has the data, without a login. It publishes total hourly kWh for all of Pepco DC in three classes, from 1 March 2020 to 20 December 2026. It also has something the project had not opened: hourly load profiles for eight or so DC customer types, including two that appear to be homes with and without electric heating. DC homes used 2,458 GWh in 2025 and peaked at 637 MW in summer and 583 MW in winter. The hourly residential total is within 1–3% of federal (EIA) sales each year from 2021 to 2025. Pepco's own filed monthly series is about 11% below it. So a **city-level** hourly check is now possible. A neighborhood check still is not.

## Confidence
**High** on what is published and on the arithmetic. **Medium** on coverage, losses and what the profile codes mean: the site defines none of them. **Low** on reuse rights: the linked terms could not be opened.

## What the site publishes
All pages below were opened on 2026-12-23. Each is a form that returns an HTML table. There are no downloadable files, file names or data dictionary.

### 1. "Sales Without UFE" (class totals) [S1]
UFE is "unaccounted for energy": the gap between summed customer load and the metered zone.

| Item | What was found |
|---|---|
| Choices | Date range; PEPCO DC, PEPCO MD, DPL DE, DPL MD, or All |
| Columns | Date, JURISDICTION, SERVICE TYPE, HOUR_1 to HOUR_24 |
| Classes | RESIDENTIAL, SMALL, LARGE. No definitions, no rate schedules |
| Span | 1 Mar 2020 to 20 Dec 2026: 2,486 days, none missing. A request for Jan 2019–Feb 2020 returned "No data Available" |
| Units | Not stated. The size of the numbers shows total kWh in each hour |
| Customer counts | None |

### 2. "Pepco Profile data" (profiles by customer type) [S2]
Choices are a date range and "Initial" or "Final". Columns are Date, Settlement Type, Profile Code, and HOUR_1 to HOUR_25, so the repeated autumn hour is included. A July 2013 date returned data; January 2013 did not. Final data ran to 30 September 2026 and Initial to 21 December 2026.

No units or code list are given. The meanings below are **my inference** from the codes and the size of the values, read as kWh per customer.

| Code | Likely meaning | 2025 kWh | 2025 peak, kW |
|---|---|---|---|
| RDNS | DC home, no electric space heating | 6,649 | 1.94, 24 Jun, hour 20 |
| RDSH | DC home, electric space heating | 7,541 | 2.50, 22 Jan, hour 9 |
| DCMMA | DC master-metered apartment account | 230,877 | 53.0, 30 Jul, hour 21 |
| DCND | DC small commercial, no demand charge | 12,486 | 2.65, 22 Jan, hour 12 |
| DCGS | DC general service | 109,597 | 21.3, 25 Jun, hour 16 |
| DCGT | DC large, time-metered | 1,614,524 | 298, 31 Jul, hour 12 |

DRTM (probably DC residential time-metered), MMA1 and others also appear. In 2023, both home profiles lack all of April, so their 2023 annual sums must not be used.

### Losses, unbilled energy and coverage
- **UFE is excluded**, by the page's title.
- **Losses: not stated.** Pepco's Maryland supplier tariff adds losses to customer load before comparing it with the zone [S5, §§8.5–8.6]. The DC totals sit at or slightly below EIA retail sales, so losses are probably **not** included (judgment).
- **All customers, not only standard offer service** (judgment). For 2023 the residential total is 2,299 GWh; Pepco's filing puts its standard offer homes at 1,806 GWh (my sum of [S4]).
- **Net of customer solar**, according to Switchbox [S6]. I did not confirm this for DC.

**Not found on the public pages:** peak-load contributions, weather-response files, or a methodology. A supplier sign-in exists on the landing page [S3]. I did not try it, so more may sit behind it.

## Terms of use
The class-total page says the data is "for informational proposes only in response to the COVID-19 pandemic event", "AS IS", with no warranty and no duty to correct errors [S1]. It neither grants nor forbids republication or public analysis. The profile page has no such notice. Both link to Exelon's general terms, https://www.exeloncorp.com/terms-and-conditions, which this session's network blocks.

**Until those terms are read or Pepco agrees,** do not republish the raw data. Treat publication of derived figures as unresolved. No raw data is in this repository.

## Computed figures
"Hour 17" means the hour ending 5 p.m. local time. Summer is June–September; winter is January, February and December of the same calendar year. Load factor is average load divided by annual peak.

**2025, the latest complete year**

| Class | GWh | Summer peak, MW | Winter peak, MW | Load factor |
|---|---|---|---|---|
| Residential | 2,458.2 | **637**, 24 Jun, hour 20 | **583**, 22 Jan, hour 21 | 0.44 |
| Small | 299.6 | 51, 25 Jun, hour 16 | 60, 19 Feb, hour 13 | 0.57 |
| Large | 7,202.9 | 1,316, 31 Jul, hour 13 | 1,154, 15 Dec, hour 9 | 0.63 |
| **Total** | **9,960.7** | **1,904**, 24 Jun, hour 17 | **1,697**, 23 Jan, hour 9 | 0.60 |

At the 2025 total peak: residential 570 MW, small 50, large 1,283. At the winter total peak: 539, 53 and 1,105.

**2023**

| Class | GWh | Summer peak, MW | Winter peak, MW | Load factor |
|---|---|---|---|---|
| Residential | 2,299.3 | 568, 6 Sep, hour 19 | 484, 3 Feb, hour 21 | 0.46 |
| Small | 324.6 | 56, 6 Sep, hour 21 | 57, 3 Feb, hour 19 | 0.65 |
| Large | 7,169.8 | 1,238, 28 Jul, hour 15 | 1,028, 7 Feb, hour 9 | 0.66 |
| **Total** | **9,793.7** | 1,824, 28 Jul, hour 17 | 1,452, 3 Feb, hour 18 | 0.61 |

At the 2023 total peak: residential 544 MW, small 49, large 1,231.

**Monthly energy, GWh**

| Month | 2023 Res. | Small | Large | 2025 Res. | Small | Large |
|---|---|---|---|---|---|---|
| Jan | 206.3 | 29.6 | 602.5 | 281.0 | 34.0 | 635.1 |
| Feb | 176.8 | 25.3 | 533.5 | 215.5 | 27.5 | 543.2 |
| Mar | 178.3 | 26.4 | 575.7 | 170.8 | 23.6 | 560.7 |
| Apr | 148.6 | 23.0 | 553.0 | 151.0 | 21.6 | 548.7 |
| May | 152.2 | 22.9 | 567.6 | 164.1 | 21.8 | 585.3 |
| Jun | 188.0 | 24.8 | 580.7 | 236.0 | 24.6 | 650.3 |
| Jul | 272.8 | 30.2 | 679.4 | 290.2 | 28.3 | 737.8 |
| Aug | 242.5 | 29.3 | 701.4 | 214.1 | 24.9 | 652.5 |
| Sep | 201.9 | 27.5 | 644.8 | 180.5 | 22.7 | 601.8 |
| Oct | 162.4 | 26.9 | 603.7 | 149.0 | 21.2 | 549.5 |
| Nov | 171.9 | 27.7 | 550.8 | 166.5 | 21.5 | 523.3 |
| Dec | 197.5 | 31.0 | 576.5 | 239.2 | 27.8 | 614.9 |

## Comparisons

### Annual, against EIA and Pepco's filing

| GWh | Hourly site [S1] | EIA-861M [S7] | Pepco filing [S4] | Site ÷ EIA |
|---|---|---|---|---|
| Residential 2023 | 2,299 | 2,372 | 2,046 | 0.97 |
| Residential 2025 | 2,458 | 2,490 | Not available | 0.99 |
| Non-residential 2023 | 7,494 | 7,508 | 6,850 | 1.00 |
| Non-residential 2025 | 7,503 | 7,761 | Not available | 0.97 |
| Total 2023 | 9,794 | 9,880 | 8,895 | 0.99 |
| Total 2025 | 9,961 | 10,251 | Not available | 0.97 |

EIA non-residential here includes transportation. The last filing opened stops at May 2025.

### Mismatches and likely causes (causes are judgment)

| Mismatch | Likely cause |
|---|---|
| Residential months differ from EIA by 5.7% on average, 2021–2025. September 2023 is 24% lower on the site; March 2025 is 17% lower | Billing timing. EIA months appear to follow bills, the site follows the calendar. Mixing in 25% of the previous month cuts the gap to 4.2%, so timing explains only part |
| Pepco's filing is 9–12% below the site for homes in every year 2021–2024 (leaving out November 2024, whose filed row is wrong), and 3–11% below for non-residential | The filing looks incomplete or differently defined. Missing customers are unlikely: it counts 324,052 homes in May 2025, against EIA's 324,739. Cause not established |
| 2026 filing, January–October: 1,843 GWh residential (Q10 Check), against 2,046 on the site and 2,115 in EIA's preliminary data | The same roughly 10% shortfall continues |
| 2021 non-residential is 9% below EIA | Unexplained. Avoid 2021 |

The site and EIA agree, but both rest on Pepco's records. This is good evidence, not independent proof.

### Against the library's DC homes
The library gives 2,943 GWh, or 9,205 kWh per dwelling, for 2018 weather [M7 Check].

- **Energy.** The site gives 7,347 kWh per EIA customer in 2023 and 7,569 in 2025. EIA's own figure fell from 9,440 in 2018 to 7,667 in 2025, while customers rose 18%. The library matched 2018 per home. It is about 20% above 2025 per home. Likely causes: milder weather, more small new apartments, efficiency and rooftop solar. I did not separate them.
- **Peak.** The uncalibrated library peaks in winter at 829 MW, or 713 MW after correcting the home count [M7, M7 Check]. The metered class peaked in **summer** in every year from 2021 to 2025, and its highest winter hour was 583 MW. The weather years differ, so this is a warning, not a measured error.

## What this data can and cannot validate

| Can | Cannot |
|---|---|
| City hourly shape, daily and seasonal, for homes as a group | Any neighborhood, feeder or building |
| Size and timing of city class peaks | Individual rate schedules: no R, MMA, GS or GT split in the totals |
| City residential energy by calendar month | Spread of use between customers, or bills |
| Weather response, using several years | End uses, or commercial building types |
| With the profiles, and once codes are confirmed: average shape of homes with and without electric heating | Peak of a small group: averages hide diversity |

**Test design matters.** Compare only after rerunning the model on the same year's weather. Fit on some years and hold others back.

**Class boundary.** Residential may include master-metered apartments. In 2025, the two home profiles alone cannot reach 7,569 kWh per customer, since the higher one is 7,541. This is suggestive only.

## What changes in `synthesis/recommendation.md`

1. **Section 3, "Public data can fix energy totals, not hourly shape", is too broad.** Suggested: "Public data can check hourly shape by class for the whole city. It cannot check a neighborhood."
2. **Pepco feeder request.** It is described as "the only route found to a local hourly check". That stands for neighborhoods, not the city.
3. **Request for Exhibit E-12 class curves.** Mostly met by the profile page. Ask instead for the code list, units, class definitions and permission to publish.
4. **The open residential total** (library 2.94 TWh, EIA 2.37, Pepco 2.05). Largely narrowed. The site supports EIA's level; Pepco's filed series is the outlier. The library reflects 2018 weather and more dwellings. Why the filing is low remains open, but need not block calibration.

## Limits
- **Clock changes.** The spring hour is printed as zero and I counted it as zero. The autumn table has no 25th hour, so one hour a year is missing. The effect on annual energy is about 0.01%.
- **Bad hours.** I flagged hours more than 20% from the average of their neighbors. Residential 2024 has 15 (for example 17 November and 7 December); 2025 has one; 2023 has none. SMALL has 407 in 2022 and 455 in 2023, some of which may be real switching of lights. SMALL shows an implausible 200 MW on 27 August 2021. No data was corrected; the 2023 and 2025 residential and total peaks are not flagged.
- **Estimates.** Customers without usable interval data may be estimated from profiles, as Maryland's tariff describes [S5, §9.5.1]. DC's share is unknown.
- The site could be withdrawn: its stated reason is the pandemic.

## Implications for the specification

| Choice | Status |
|---|---|
| Add a city-level hourly residential check against this series | Supported |
| Use EIA's level, not Pepco's filed series, as the residential energy total | Judgment, now with two agreeing series |
| Use the calendar-month class totals for monthly calibration | Judgment |
| Use 2023 or 2025; avoid 2021, and clean 2024 | Supported for residential |
| Use home profiles to test electric-heating shape | Open until codes are confirmed |
| Keep "not locally validated" on neighborhood hourly results | Supported |
| Publish results derived from this data | Open: terms unread |

## Log of attempts
- `https://supplierrt.pepcoholdings.com/`: opens, returns 403 from the site itself. Pages under `/login/suppliersupport/` return 200 despite the folder name.
- Class totals and profiles: retrieved with curl by submitting the public forms. No sign-in or registration tried. Profiles were pulled in full for 2023 and 2025 only.
- **Blocked host:** `www.exeloncorp.com`, refused by the session proxy; not retried. A web search did not return the terms.
- DC supplier tariff [S8]: the copy opened has only a contents entry for load profiles, losses and UFE, so the Maryland tariff was used.
- A search for the profile codes found no definitions.
- Scripts are in `analysis/Q5a-tests/`. Raw data stays in temporary storage. Order: `fetch.py`, `parse.py`, `analyze.py`, `compare.py`, `outliers.py`; `fetch_prof.py`, `profiles.py`.

## Sources
All accessed 2026-12-23.

| # | Title | Author / organization | Type | Date | URL |
|---|---|---|---|---|---|
| S1 | Sales Without UFE | Pepco Holdings | Industry data | Data to 20 Dec 2026 | https://supplierrt.pepcoholdings.com/login/suppliersupport/SalesWithoutUFE.aspx |
| S2 | Pepco Profile data | Pepco Holdings | Industry data | Data to 21 Dec 2026 | https://supplierrt.pepcoholdings.com/login/suppliersupport/ProfileData.aspx?cmp=Pepco |
| S3 | Retail Energy Supplier landing page | Pepco Holdings | Industry | Undated | https://supplierrt.pepcoholdings.com/login/suppliersupport/default.aspx |
| S4 | May 2025 Monthly Market Monitoring Report, customer and energy tables | Pepco | Regulatory filing | 13 Jun 2025 | https://edocket.dcpsc.org/apis/api/Filing/download?attachId=224666&guidFileName=ce58dded-0a10-4ffc-a552-99aa6973c7de.pdf |
| S5 | Maryland Electric Supplier Coordination Tariff, §§8.2–9.5 | Pepco | Regulatory filing | Eff. 1 Jul 2024 | https://www.pepco.com/cdn/assets/v3/assets/bltbb7c204688a1a6a8/blt8d284546a2ec90cd/6687db009964731dae53e697/Pepco_MD_CURRENT_Clean_Supplier_Tariff_updates_effective_070124.pdf |
| S6 | PHI "Sales Without UFE" hourly loads | Switchbox | GitHub repository | Current branch | https://github.com/switchbox-data/rate-design-platform/blob/main/context/code/data/phi_sales_without_ufe.md |
| S7 | EIA-861M sales and revenue, monthly by state | US Energy Information Administration | Government | 2023 and 2025 final; 2026 preliminary | https://www.eia.gov/electricity/data/eia861m/xls/sales_revenue.xlsx |
| S8 | DC Electric Supplier tariff, amended pages | Pepco | Regulatory filing | 18 Jun 2019 | https://edocket.dcpsc.org/apis/api/filing/download?attachId=85670&guidFileName=500a9aa8-14f8-427e-9b22-ec6c1113ad9b.pdf |

Internal: `findings/Q5.md`, `findings/Q10.md`, `methods/M7-method-hybrid-and-calibration.md` and `methods/M10-use-method-bill-impact.md`, each with its Check.
