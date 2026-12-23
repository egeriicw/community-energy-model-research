# Check: is the DC residential gap a count of homes or energy per home?

**Checker:** independent, 2026-12-23. All data downloaded again from source; own scripts in `analysis/check-residential-gap/`. No existing file was changed.

## Verdict

**The third draft is right for 2018: the gap is energy per home, not a count.** The library uses about 16% more per home (sampling range about 11–22%), and the counts differ by 2.6%.

**Its 2025 sentence is misleading.** "Cut by about a quarter" is correct only after raising the home count by 18%. Applied to the library's own total, the cut is about 10%. The quarter already allows for weather, but it also contains rooftop solar, which is not an error in the library.

## Reconciliation table

| Source, year | Unit counted | Units | GWh | kWh per unit |
|---|---|---|---|---|
| Library 2025.1, 2018 weather [S1] | Dwelling, occupied or vacant | 319,665 | 2,943 | 9,205 |
| – occupied only | Occupied dwelling | 287,927 | 2,854 | 9,912 |
| – vacant only | Vacant dwelling | 31,738 | 89 | 2,800 |
| Pepco K-1, 2018, Schedule R [S2] | Individually metered customer | 273,633 | 2,188 | 7,995 |
| Pepco K-1, 2018, Schedule MMA [S2] | Apartment behind a master meter | 54,416 | 295 | 5,422 |
| Pepco K-1, 2018, both | Billed home | 328,049 | 2,483 | 7,568 |
| EIA, 2018 [S3, S4] | Customer account | 274,613 | 2,592 | 9,440 (**units do not match**) |
| EIA sales ÷ K-1 billed homes, 2018 | Billed home | 328,049 | 2,592 | **7,902** |
| EIA, 2023 | Account; billed home* | 312,981; 365,370 | 2,372 | 7,578; 6,491 |
| EIA, 2024 | Account; billed home* | 318,780; 370,842 | 2,446 | 7,672; 6,595 |
| EIA, 2025 (final) | Account; billed home* | 324,762; 376,497 | 2,490 | 7,667; 6,613 |
| Pepco supplier site, 2023, 2024, 2025 [S5] | No count published | – | 2,299; 2,421; 2,458 | – |

*EIA accounts plus K-1's master-metered apartments. K-1 is actual data to September 2022 and forecast after. Its later sales forecasts run 7–12% above EIA, so do not use them.

## Do the two key readings hold?

**The 54,416 are apartments, not accounts. Confirmed.** K-1 calls them "MMA Cust", but Pepco's rate exhibit prices them by a "Per Dwelling Unit Charge" (PDF p. 845). It bills 624,743 such charges in 2024 (p. 866). Divided by 12, that is 52,062, exactly K-1's 2024 figure (p. 2085).

**EIA's sales include them but its customer count does not. Strongly supported, by inference.**

- *Sales:* over 2017–2022, EIA totals 15,034 GWh and Schedules R plus MMA total 15,024. Schedule R alone gives 13,343. Single years differ by up to 4%.
- *Customers:* EIA is within about 1,100 of Schedule R in each of those years. The small excess in most years would fit one account per master-metered building.

## Decomposition, 2018

The library is 350 GWh (13.5%) above EIA.

| Piece | GWh | Status |
|---|---|---|
| Count: library has 8,384 **fewer** homes | −66 | Computed |
| Higher use per home | **+417** | Computed |
| Weather year | 0 | Both are 2018 |
| **Total** | **350** (rounded) | |

What might sit inside the +417 (these overlap; do not add them):

| Possible cause | Size | Status |
|---|---|---|
| Vacancy | Vacant homes use 89 GWh in the library. Even at zero use, 261 GWh of the total gap remains | Upper bound |
| Master-metered apartments billed as commercial | Most are in Pepco's *residential* class. Some buildings served commercially before 1983 remain on commercial schedules (pp. 1014, 1032–1036) | Unknown |
| Shared heating and cooling | The library charges about 153 GWh of this to dwellings. Some may be on a commercial building meter | Upper bound; inference |
| Rooftop solar; electric cars | About 27 GWh; 7 GWh | Small |
| Sampling error (1,259 homes) | ±2.2% standard error, about ±65 GWh | Computed |
| Unexplained | The rest | Unknown |

The library's published outputs have no common-area item. Master-metered sales probably include hallways and laundry, which would make the true per-home gap slightly *larger* (inference).

**If K-1 sales replace EIA's**, the per-home excess is 22%, not 16%.

**Library release matters.** All releases run high:

| Release, weather | Dwellings | GWh | kWh per dwelling |
|---|---|---|---|
| 2022.1.1, 2018 | 306,054 | 2,918 | 9,535 |
| 2024.2, 2018 | 319,162 | 3,164 | 9,914 |
| **2025.1, 2018** (used) | 319,665 | 2,943 | 9,205 |
| 2025.1, 2012 | 319,665 | 2,814 | 8,802 |

## Decomposition, 2025, per home

| Step | kWh |
|---|---|
| Library | 9,205 |
| Gap already present in 2018 | −1,303 |
| 2025 weather milder than 2018 (my regression) | −459 |
| Growth in on-site solar since 2018 | about −475 |
| Remaining: smaller new homes, efficiency, other | about −355 |
| **EIA 2025 per billed home** | **6,613** |

Solar is an estimate and close to an upper bound. EIA puts DC residential solar at 285 GWh in 2025, against 29 in 2018 [S6]. I counted the 74% of capacity on site [S7] and assumed all of it lowers recorded sales.

At 2018 weather, using 2022–2025 sales:

| What is scaled | Multiply library by |
|---|---|
| Library total, its own 319,665 homes | **0.90** |
| Each home, after raising the count to 376,497 | **0.76** |

Applying 0.76 without raising the count would put the total about 15% too low.

## The three earlier statements

| Statement | Finding | Why it differed |
|---|---|---|
| **M7 Check:** mostly a count mismatch; EIA 2% higher per dwelling | **Wrong**, though its arithmetic is right | Unit definition. It divided sales that include master-metered apartments by a count that leaves them out. The "extra" 45,052 = 54,416 apartments − 980 other accounts − 8,384 homes the library is *short* |
| **Red team 2:** 31,738 vacant homes cover about 70% of the extra | **Partly right** | The count reproduces, and it was right to challenge "mostly a count". But vacancy does not explain the extra homes; metering does. Its "5% above EIA" repeats the unit error. Its 14% shortfall used a 2026 forecast; with 2018 data it is 15% |
| **Third draft:** counts within 3%, 16% more per home, cut by a quarter | **Right on 2018; incomplete on 2025** | Rec 3 omits that the quarter follows an 18% higher count (Spec 5.1 implies it). Neither section counts solar in the gap |

All three used the same release and weather year. The dispute was about units.

## What the model should do first

1. **Settle the count, then scale use per home. Both are needed, in that order.** The reason is not that count explains the 2018 gap. It is that the factor depends on the count: 0.90 or 0.76.
2. Use a 2025 count of about 372,000–376,000. A search result quoting Census QuickFacts gives 371,606 housing units for July 2025 [S8]; I could not open the page.
3. Add solar explicitly before scaling. Otherwise a correction for solar will wrongly shrink household use at night and in winter.

**Suggested wording:** "In 2018 the library used about 16% more per home than Pepco billed. For 2025, raise the home count by about 18%, then cut use per home by about a quarter; the net change in the total is about −10%. Part of that cut is rooftop solar."

## What remains unknown

- **Whether vacant homes hold accounts.** If none do, the library has 12% too few occupied homes and the per-home excess is 25%, not 16%. Either way it is energy per home.
- **The true 2018 dwelling count.** Billed homes exceed the library's whole stock by 8,384. Either the library count is low or some accounts are not homes. Census hosts were blocked.
- How many apartments, and how much shared heating and cooling, sit on commercial schedules.
- Which end uses are too high, and whether EIA's sales are fully net of solar.

## Sources

All opened 2026-12-23 except S8.

| # | Source | URL |
|---|---|---|
| S1 | ResStock DC baseline files, six release and weather sets (2025.1, 2024.2, 2022.1); 2025.1 README | https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/2025/resstock_amy2018_release_1/README.md |
| S2 | Pepco, FC1176 filing: Exhibit K-1 Tables 10.1a–b (PDF pp. 2084–2085); rate exhibits (pp. 845, 866); tariff (pp. 1010, 1014) | https://edocket.dcpsc.org/apis/api/Filing/download?attachId=209145&guidFileName=5d3b6ca4-24f2-40c2-8eb6-41198d444ccf.pdf |
| S3 | EIA-861M sales and customers | https://www.eia.gov/electricity/data/eia861m/xls/sales_revenue.xlsx |
| S4 | EIA-861 annual files, 2018 and 2023–2025; they agree with S3 | https://www.eia.gov/electricity/data/eia861/ |
| S5 | Pepco "Sales Without UFE"; reproduces Q5a's totals | https://supplierrt.pepcoholdings.com/login/suppliersupport/SalesWithoutUFE.aspx |
| S6 | EIA small-scale solar estimates, 2018 and 2025 files | https://www.eia.gov/electricity/data/eia861m/archive/xls/small_scale_solar_2025.xlsx |
| S7 | EIA-861M net metering, 2025: 141 MW on site, 49 MW virtual | https://www.eia.gov/electricity/data/eia861m/archive/xls/net_metering2025.xlsx |
| S8 | Census QuickFacts, **search summary only, not opened** | https://www.census.gov/quickfacts/fact/csv/DC/HSG010225 |

Weather: NOAA daily record, Reagan National, https://noaa-ghcn-pds.s3.amazonaws.com/csv.gz/by_station/USW00013743.csv.gz
