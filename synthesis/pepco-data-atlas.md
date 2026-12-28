# The Pepco DC public data atlas

What is public about Pepco's DC system, how the pieces fit, and what they let a community energy model do without asking Pepco. Built 24 December 2026; body corrected the same day after the independent review at the end. **The corrected text has not been reviewed again.**

**Public by the principal's decisions of 2026-12-24 (push as is; history left alone).** This document prints figures worked out from Pepco's public map, whose reuse terms are unread. The map-derived tables themselves are held out of the repository.

**How to read it.** Source IDs (ACR2026, B07, C1 and so on) are those of the survey files `findings/DA` to `DE`, `DB2`, `DD2` and `Q5a`. "Atlas calculation" means worked out here from those sources. Grades: **A** measured or printed, and checked; **B** derived or taken from one filing, and checked; **C** inferred or forecast. Lanes DB2 and DD2 had no second reader when this was written: treat every B2 and D2 figure as unchecked.

## The answer

1. **The gap in public data is hours by place.** Customers, energy, yearly peaks, ratings, solar, outages and rates are public somewhere below the city level. Hourly load for a feeder or substation is not, apart from one day at one substation (C14).
2. **Pepco holds what is missing.** Its consultant received 2024 hourly load for 812 of 827 feeders and 41 of 45 substations (D2; 230552, technical appendix pp. 14–16). Asked for peak-day profiles in the 2019–2021 rate case, Pepco said it has hourly data on most feeders and does not release it "for security reasons" (DR1156-173 p. 50).
3. **One feeder table now exists.** It has 772 active DC feeders. Of these, 99% have a substation, 98% a main ward, 87% a public normal rating, and 34% a customer figure (atlas calculation). The feeder peaks are not published: we subtract spare capacity from rating, which assumes a power factor of 1, and infer the year, 2027. At least 26 of the 772 sit at 13 kV substations with no 2025 load, so stale entries are inside the count (3.3).
4. **Seventeen years of measured substation peaks are a test the model can run, and fail, now.** The bars are simple rules. Guessing the average peak misses by 36% (typical miss). Customer counts, fitted with a constant, miss by 28%. A model that sees no past peaks must beat both. Last year's peak misses by 4%. The map misses by 11%, but it is Pepco's own forecast, made knowing past peaks, and is scored on 21 substations after four that failed were removed (atlas calculation).
5. **Six areas of forecast growth need attention.** By 2035 the forecast puts 12th & Irving at 100% of its mapped normal rating, Alabama Avenue at 97%, Benning at 92%, Mt. Vernon at 90%, Georgetown at 86% and Waterfront at 85% (ACR2026 over C1). Pepco told the Commission in July 2024 that Alabama Avenue had no load constraint (207166).
6. **Battery and islanding work depends on which half of the grid a site is on.** Network feeders carry 61% of mapped feeder peak, from almost none in Ward 4 to 93% in Ward 2 (atlas calculation, C1).
7. **Billed city energy is about 10.2 TWh for 2025.** Three totals agree within 0.3%: 10,213 (B2-01), 10,234 (B13) and 10,238 GWh (EIA). All three start in Pepco's billing, so this shows consistency, not outside confirmation. The 10,213 includes 135 GWh we added by assumption; the filing prints 10,078. The monthly market report shows 9,097. Pepco said in 2011 that it leaves out customers billed separately by their supplier (D2; DR1087-81 p. 60); that this still explains the gap is likely, not confirmed.
8. **No kW figure for a group of feeders is defensible yet.** It is a hypothesis that a group of eight or more radial feeders at one substation can carry a yearly peak with a stated range. Eight groups could test it. In only two is every feeder radial, so that the sum can be checked now: Fort Slocum misses by −1.5% and Alabama Avenue by +23%. Hourly totals for the eight groups would settle it (Part 2, analysis 6).

## Part 3. The map of what exists

### 3.1 What is public, by place and time

Each cell gives period, source and grade. Blank means not found in public.

| | DC | Rate schedule | Ward | Zip | Substation | Feeder | Building |
|---|---|---|---|---|---|---|---|
| **Customers** | Monthly 2009–2026, B07, EIA, D11: A | Monthly 2009–June 2023 (B07) and 2025–Oct 2026 (B08): A | Yearly 2019–2025, by substation site (B2-13): A | One date, held back (E-OUTZIP): C | Yearly 2009–2025, homes and commercial (ACR): A | 280 feeders, mostly 2024–2026 (A4, D): B | |
| **Energy** | Monthly 2009–2026 (B07, B13, EIA): A | Monthly to June 2023 (B07): A; use per customer to April 2026 (B10): B; yearly to 2025 (B2-01): B, unchecked | | Yearly building totals only (benchmarking) | | | Yearly, benchmarked buildings |
| **Peak** | Yearly (PJM, Q5a): B | Class peaks 2018–2021 (B03): A; share of transmission peak 2019–2025 (B2-01): B, unchecked | Substation peaks by site ward 2017–2032 (B14): A | | Yearly 2009–2025 (ACR): A | 2027 forecast, worked out from the map, 670 feeders (C1): C | 2016, large service points, anonymous (B2-06): B, unchecked |
| **Hourly shape** | Zone, July 2018 on (EIA-930): A for the zone, C for DC. Hours near peak, all feeders together, 2019–2020 (E-11, FC1176-368): not extracted | Supplier page (Q5a, terms unread): C; homes and flats by clock hour 2014–16 (B2-04): B, unchecked | | | One day, Waterfront (C14): C | | |
| **Rating** | | | | | Map, normal rating (C1): B; a few in filings | Normal rating, 670 feeders (C1): B | |
| **Solar and batteries** | Monthly (D): A | | Additions by quarter since late 2023 (D): A | Queue, late 2024 (E): B | Yearly peak effect; quarterly additions (D): A | Active generation, 609 feeders, 388 of them zero, solar not separated (C3); hosting, 174 radial (C2): B | |
| **Flexibility** | Events 2013–2025 (D, D2): A; delivered kW **assumed** | | Atlas calculation: C | | Devices by quarter (D): A | Devices by quarter (D): A | |
| **Reliability** | Yearly: A | | Atlas calculation: C | | | Yearly 2019–2026, 374 feeders (ACR, D): B | |
| **Bills and usage spread** | Arrears monthly (D, B2-10): A | Homes, whole class in two use blocks, by month 2021–2022 (B06): A; quartiles 2012 (B15) and bands 2018 (B01), not for today's bills; large customers 2016 (B2-05); flats 2014–16 (B2-03) | Payment plans monthly (D): A | Senior and disabled credit 2025 (D): A | | | |
| **Location** | | | Ward shares, 670 feeders (C1): B | | Name and ward: A | Lines (C1); 298 approximate points (A): B | 58% of benchmarked buildings near radial lines have one candidate feeder (C22): B |
| **Losses** | Yearly, whole company (ACR): A | 2017 study (B04): A; 2026 factors (D2-8): B, unchecked | | | | | |
| **Forecast** | Yearly (PJM, Brattle) | Monthly 2025–2026 (C27): C | | | Ten years (ACR): C | 2027 only (C1): C | |

### 3.2 How the tables join

```
 account --(not public)--> building --(line within 60 m)--> FEEDER --> SUBSTATION --> DC total
                                                              |            |            |
                                                        length share    site ward    schedule
                                                              v            v            v
                                                            WARD         WARD       EIA sector
```

| Key | Format | Trap |
|---|---|---|
| Feeder | Text. Filings drop leading zeros; the map pads to five digits | Five digits means 13 kV and three or fewer means 4 kV: right for all 670 mapped feeders. Letters R and W mark halves of one feeder |
| Substation | Number in the reports, name on the map | Pad the number. Anacostia, Georgetown, Harvard and Harrison have 13 kV and 4 kV sides under one number |
| 4 kV substation | Own number | Those fed at 13.8 kV sit inside a 13 kV parent whose load already includes them (inference). The parent is not public. Never add them |
| Ward | 1 to 8 | Four meanings: customer address, substation site, feeder length, vehicle address. The place table says which |
| Schedule | `GT 3A`, `GT-3A`, `Time Meter GS-Primary Svc` | `MGT LV` was split from `GT LV` in August 2018. All-electric (`AE`) closed that month: its count does not measure electric heat |
| Master-metered (`MMA`) | "Customers" | Counts flats (51,736), not accounts (1,014). EIA residential excludes it to 2014 and includes it from 2015 |
| Month | Billing month | About half of a billing month's use falls in the month before. Compare years, not months |
| Total customers | – | Substation counts are at December; billing counts are averages |

### 3.3 Gaps between tables, 2025

| Quantity | Figures | Gap and likely cause (inference) |
|---|---|---|
| Customers | Feeders with a known count 232,069; substations 339,626 | **Feeders reach about 63%, not the 68% these figures suggest (C).** The sum counts 13,522 customers at substations that had none in 2025, about 1,600 at substations outside the DC table, and overshoots at Tenth Street and Fort Slocum. Network feeders rarely print a count, and 73 mapped radial feeders also lack one |
| Residential customers | Substations 310,487; Schedule R 323,828; EIA 324,762; market report 324,575 | Billing sources agree within 0.3%. Substations run 4% lower; cause unknown |
| Commercial customers | Substations 29,139; schedules 27,309; EIA 27,609 | Substations run 7% higher. Street lights and Metro explain little |
| Energy, GWh | Schedules 10,213; delivery sales 10,234; EIA 10,238; market report 9,097; supplier page 9,961 | The first three all start in Pepco's billing. Market report: dual-billed customers missing, as Pepco said in 2011. Supplier page: a settlement estimate, lower, cause unknown |
| Peak | Map feeders added 2,483 MW; substations added 2,151 MVA; class shares 2,046 MW; supplier page 1,904 MW | Falls as peaks are taken at the same hour. The map sum includes 211 MW at substations the DC Check says not to use. The supplier figure is at the meter; with losses it is about 1,999 MW (E-SHARE). The class figure may cover several peak hours |

**One conflict is unresolved.** Six feeders at Tenth Street add to 7,863 customers, against 5,933 printed for the whole substation. Older counts from before load was moved are the likely cause. The six are marked in the table.

**One match is partly luck.** The table finds exactly the 772 active feeders Pepco reports for December 2025. At least 26 of them sit at 13 kV substations with no load in 2025, seven more list substations outside the DC table, and ten have no substation, so stale and missing entries are cancelling. Pepco's consultant counted 827, including 72 for Metro and 35 grouped feeders; no document reconciles the two.

### 3.4 Reports that recur

| Report | Where | How often | What it gives | Next expected |
|---|---|---|---|---|
| Annual Consolidated Report | PEPACR | Yearly, 15 April | Substation customers, peaks, forecast; worst feeders; solar | April 2027 |
| Outage reports | SO-(year)-01 | Monthly | Outages by feeder | Mid-January 2027, covering 2026 |
| Rate-plan tracking metrics | FC1156 | Quarterly | Load-control devices by feeder; solar and storage by ward and substation; meters | February 2027 |
| Transmission rate filing | FC1017 | Yearly, July | Energy by schedule; class share of peak | July 2027 |
| Supply (SOS) rates | FC1017 | Yearly, plus rate changes | Generation and transmission rates | About May 2027 |
| Billing adjustment | PEPBSAR | Monthly, and April | Customers and billed revenue by schedule | January 2027 |
| Market monitoring | PEPEMMR | Monthly | Supplier share; do not use for total energy | January 2027 |
| Discount customers | PEPRADR | Yearly, 30 April | Discount customers; delivery sales by class | April 2027 |
| Arrears and shut-offs | ARDIR | Monthly | Accounts, arrears, disconnections | January 2027 |
| Payment agreements | FC1164 | April and October | Payment plans by ward | April 2027 |
| Interconnection | FC1050 | Monthly, quarterly, yearly | Approvals; "solar" by quadrant, which includes 19 MW of other generators | January 2027 |
| Electric vehicles | FC1130, FC1155 | January and July | Vehicles by ward; charging by start hour | End of January 2027 |
| Load control | FC1086 | Yearly, March | Events and participants | March 2027 |
| Smart meters | PEPAMIR | Quarterly | Meter counts | January 2027 |
| Community solar | RM9-2015-01 | Twice a year | Monthly metered output | 2027 |
| Usage quartiles, credit customers | FC1149, Order 23131 | Yearly | Average, median and quartile use | **First due 1 March 2027** |
| Integrated planning, phase one | FC1182 | Once | Planning data | **10 February 2027** |
| Load and hosting maps | Pepco's public map pages | Hosting ordered monthly | Ratings, spare capacity, hosting | Could be withdrawn: Pepco has opposed publishing substation names (217402) |
| EIA-861M and 861 | EIA | Monthly, yearly | Sales, customers, revenue | Rolling |
| EIA-930 | EIA | Hourly | Whole Pepco zone, DC and Maryland | Rolling |
| PJM load forecast | PJM | Yearly, January | Zone peak forecast | January 2027 |
| FERC Form 1 | FERC | Yearly, April | Substation transformers | April 2027 |

### 3.5 What still has to be asked

These revise the ranked list in `synthesis/recommendation.md`. The route for Pepco items is a data request in an open Commission case, through a party to it, rather than a letter: a party's request gets a written answer on the record. Which open case would accept the request needs DC counsel.

| Item on the list | Now public? | Narrowed request |
|---|---|---|
| **1a. Hourly load by feeder and substation** | **Still ask.** Yearly substation peaks 2009–2025 are public (A) | "Hourly load in megawatts for 2024, (i) for every DC substation, and (ii) for each of the eight attached groups of radial feeders, with a fixed feeder list, customers by class, and the date of each switching change. The Company supplied 2024 hourly load for 812 of 827 feeders and 41 of 45 substations to its consultant (Formal Case 1167, 230552, technical appendix pp. 14–16). Please also state whether the same data is held for 2025 and, if so, supply it." **Fallback if megawatts are refused:** the same series divided by its own yearly peak. That tests timing only |
| 1b. Ratings | **Visible, reuse not cleared,** for 670 of 772 feeders: normal ratings (C1, B) | Permission to reuse the map; firm ratings; ratings for the 102 unmapped feeders, 74 of them 4 kV |
| 1c. Transfers | **Partly.** Ten-year plans show some (ACR2026) | Dated list of load moved between substations since 2023, starting with Champlain, Harvard, Mt. Vernon and Northeast |
| 1d. Customers by class | **Yes** by substation (A). By feeder, a total for 280 (B) | Homes and commercial customers per feeder for 2024, which the consultant's file also held |
| 1e. Solar | **Partly.** 609 feeders have a figure (C3), but 388 read zero, 332 of them network. They total 226 MW against 314.5 MW of approved connections, and neither separates solar from other generation | **Keep.** Solar capacity by feeder, with other generation listed apart |
| 1f. Building to feeder | **Partly.** Proximity gives one candidate for 58% of radial buildings, 3% of network (C22) | Substation, not feeder, for benchmarked buildings, matched by the city's own building number |
| 2. Bills by use band and by kW | **Partly.** Homes, whole class in two use blocks, monthly 2021–2022 (B06), the best public evidence. Homes 2012 and 2018, not usable for today's bills. Large customers 2016; flats 2014–16. Nothing for `MGT LV`, 27% of energy | "Number of Schedule R customers and kWh by 100 kWh band, by month, 2025, for discount and other customers. The Company built a monthly database of every residential service point for 2014–2016 (DR1150-46 pp. 2–5)." Pepco has said a bill-frequency study "has not been performed" (DR1176, DR 4-18(b)), so ask for the counts, not a study. **And, for commercial:** "Number of `MGT LV` and `GT LV` customers and kWh by band of billed kW and of load factor, by month, 2025." Each band to hold at least five customers |
| 3a. How apartment buildings split between schedules | **Partly.** Flats behind master meters: 51,736 (B08) | Individually metered flats: count and kWh, 2025 |
| 3b. Vacant homes | **Partly.** 23,259 accounts had use and nobody billed in January 2015; 1,561 in September 2016 (B2-16) | One current count |
| 3c. Class definitions and losses | **Mostly** (E codes; B04; D2-8) | Two questions: what does the supplier-site code `MGTLV` cover, and were the loss factors filed in July 2026 approved? |
| 3d. Reuse terms for the hourly page | **Still ask** | Written permission, covering the maps too |
| 4–6. DOEE, Architecture 2030, GSA, campuses, a site owner | Not Pepco data | Unchanged |
| 7. Commission staff cost inputs | Not covered here | Unchanged |

**Getting past the security refusal.** Pepco gave the refusal in answer to a party in 2020. We found no Commission ruling on it. The request above narrows what it may object to: groups and substations, not lines; a past year, not live data. It asks for megawatts first, because shapes cannot establish a peak.

**Aggregation rule.** Filings describe D.C. Code § 34-1507(a)(3) as allowing release of data covering at least five accounts, none above 80% of the total (108974 pp. 12–14). **Unconfirmed:** nobody here has read the Code, and the quoted text ends at an exception we have not seen. Have counsel read it before citing it.

### 3.6 What changes in the model

Changes to make, not made here.

| Where | Change | Evidence | Test before relying on it |
|---|---|---|---|
| Specification 3.2, 4 | Internal use only until the map terms are read. Load `grid_node` from the feeder and substation tables; keep network feeders assigned to a substation | Atlas tables | Totals match ACR2026: 339,626 customers, 2,151.4 MVA |
| 5.1 | Use 51,736 flats behind master meters as a fixed count; do not use `AE` as a count of electric-heated homes | B08; tariff | Home count closes to Schedule R plus `MMA` |
| 5.2 step 4 | Compare the current 1.057 and 1.062 loss factors with 1.061 energy and 1.069 peak for homes, and 1.034 and 1.039 for large customers | D2-8, filed July 2026, approval not found | Do not adopt before approval is confirmed. Use about 1.022 and 1.031 at the feeder head (B04) |
| 5.3 | Set 2025 billed city energy at 10.24 TWh, homes at 2,488 GWh including master-metered. Never use the market report's total | EIA; B13; B2-01 | Yearly sums agree within 0.5% |
| 6, new gate before G8 | **Substation peak gate.** Predict yearly peaks for the 23 active 13 kV substations with customer data, leaving each out in turn. A model that sees no past peaks must beat 28% (customer counts with a constant) and 36% (the average peak). Print last year's peak (4%) beside it | Part 2, analysis 6 | Freeze the method and the substation list before scoring |
| 6, G8 | Keep it as the test for hours. Its rival, a class curve scaled by customers, is weak on commercial substations; add the measured peak as a second rival | Same | Needs the hourly request |
| 6, G5 and G6 | Report the class share of peak against B2-01: homes 582 MW, master-metered 46, `MGT LV` 539, `GT LV` 312 | B2-01, unchecked | Comparison only until checked |
| 7.1 | Replace "Nothing until Pepco's data arrives" with yearly headroom by substation, labelled normal rating, forecast, and Pepco's own. **No kW for feeder groups** | Part 2, analyses 1 and 6 | Feeder groups: the test in analysis 6, then the principal's approval. Never for equipment sizing |
| 7.2 | Set load control at 26,362 devices, and mark 22.9 MW as assumed. Set solar yield at about 960 kWh per kW (DC rating) for a whole fleet; 1,066 is for working systems only | D; C20 | Event-day meter data, which is not public |
| 7.3 | Ask first whether the site is on a network feeder | Part 2, analysis 4 | Pepco confirmation for the site |
| 7.4 | Use the tariff table with dates. Mark 2025–26 rates provisional. Add the monthly billing credit and the missing riders first | Atlas table e | Filed sample bills to the cent |
| Recommendation, request 1 | Replace with 3.5 | Above | – |

### 3.7 Limits and care

- The feeder and substation tables contain figures worked out from Pepco's maps, whose reuse terms are unread. `feeder_table_filings_only.csv` is a version without them. This document prints such figures too. **Decide this before publishing either.**
- Pepco's hosting maps show solar room, not room for new load.
- Nothing stamped confidential was used. Addresses paired with feeders in public outage reports were left out. Locations from city permits are kept as whole hundred-blocks or street corners. Counts under ten are withheld, usage bands are merged until each holds at least five customers, and the single customer on Schedule GT 3B is folded into GT 3A.
- Two source files list individual accounts. They were used only through summary figures already in DB2, marked † below.
- In the 2016 large-customer file, every `GT LV` April figure copies July. Yearly bands use the other eleven months.
- The forecasts are for one-in-ten-year heat. Pepco's 2016 report forecast 3,055 MVA for 2025; the measured sum was 2,151. The two are not like for like, but forecasts have run high.

## Part 2. What the combined data shows

### 1. Where the grid tightens

Forecast peaks rise from 2,151 MVA measured in 2025 to 2,548 in 2035 (ACR2026). Six 13 kV substations reach 85% or more of the normal rating shown on Pepco's map. Older filed ratings differ: 127 MVA for Alabama Avenue against the map's 165, and 137 for 12th & Irving against 134.

| Substation | Wards its lines cross | 2025 peak, MVA | % of rating | 2035 forecast, MVA | % of rating |
|---|---|---|---|---|---|
| 12th & Irving | 5 | 98.8 | 74 | 133.8 | 100 |
| Alabama Avenue | 8, 7 | 108.6 | 66 | 160.7 | 97 |
| Benning | 7, 5, 6 | 147.0 | 71 | 191.3 | 92 |
| Mt. Vernon | 6, 5, 2, 1 | 4.2 | 3 | 125.9 | 90 |
| Georgetown | 2, 3 | 94.2 | 71 | 113.7 | 86 |
| Waterfront | 6, 8 | 163.5 | 76 | 183.6 | 85 |

*Meaning (judgment).* If the forecasts hold, community programs with grid value belong first in Wards 5, 7 and 8. The forecasts give no peak hour. Mt. Vernon is new and takes load from others, so its growth is mostly transfer. Fort Slocum is the most loaded now (77%) but its forecast is flat. *Error:* measured peaks A; ratings B; 2035 figures C and probably high. *To make it firm:* Pepco's dated transfers and its firm ratings.

### 2. Solar has room almost everywhere it is mapped

Hosting figures cover 174 radial feeders. They show 1,235 MW allowed and 205 MW active in September 2026 (C2). Only one feeder has under 0.5 MW between the two. Active generation on those feeders has grown from 110 MW in 2022 (C2, C5).

| Main ward | Feeders | Allowed, MW | Allowed less active, MW |
|---|---|---|---|
| 1 | 6 | 60 | 56 |
| 2 | 18 | 126 | 122 |
| 3 | 28 | 208 | 194 |
| 4 | 19 | 166 | 123 |
| 5 | 24 | 193 | 143 |
| 6 | 23 | 174 | 158 |
| 7 | 26 | 148 | 115 |
| 8 | 30 | 160 | 118 |

*Meaning.* On these feeders, hosting capacity is not the visible limit on solar. What is, nothing here tests. The pressure is on daytime export: active generation tops the forecast peak on six feeders across the system (C3), which is where batteries help. *Error:* the method changed between releases, so do not read a trend in the allowed figure; Pepco defines hosting as thermal rating plus net minimum daytime load (217402), which does not say whether active systems are already taken off, so the last column may understate room. *To make it firm:* Pepco's method note, and network feeders, which are not covered.

### 3. Customers behind each radial feeder

On 135 radial 13 kV feeders with at least 100 known customers, the forecast peak per customer is 3.7 kW at the middle, with half between 3.1 and 5.8 kW. This is all load on the feeder, shops and offices included.

| Main ward | Feeders | Customers | Middle feeder, customers | Forecast peak per customer, kW |
|---|---|---|---|---|
| 1 | 19 | 32,528 | 1,672 | 2.8 |
| 2 | 13 | 18,826 | 1,581 | 3.2 |
| 3 | 17 | 11,899 | 632 | 6.9 |
| 4 | 19 | 29,112 | 1,400 | 4.4 |
| 5 | 24 | 33,070 | 1,294 | 4.1 |
| 6 | 13 | 19,058 | 1,612 | 3.8 |
| 7 | 14 | 19,002 | 1,752 | 3.7 |
| 8 | 16 | 23,895 | 1,574 | 4.0 |

For comparison, a Schedule R customer accounts for 1.8 kW of the transmission peak and a master-metered flat for 0.9 (B2-01, unchecked, losses included).

*Meaning.* A Ward 3 feeder reaches the same load with fewer than half the customers, but shops and offices are in the figure, so it does not show that fewer households are needed for a given share of load. *Error:* customers ±5–25%, single-feeder peak ±30% or worse, years mixed. *To make it firm:* customers by class for each feeder.

### 4. Network feeders set the rules downtown

| Ward | Share of mapped feeder peak on network feeders, feeders split by line length |
|---|---|
| 1 | 56% |
| 2 | 93% |
| 3 | 49% |
| 4 | under 1% |
| 5 | 40% |
| 6 | 82% |
| 7 | 10% |
| 8 | 18% |

Citywide, 420 network feeders carry 1,526 MW of mapped peak and 250 radial feeders carry 957 MW (C1). Known counts still put about 57% of customers on radial feeders (atlas calculation; mixed years; C).

*Meaning.* Network feeders share load, so one building cannot be tied to one feeder, and islanding a block or exporting power is harder (engineering judgment). A first microgrid study should favor Wards 4, 7 or 8. Ward 5 comes after them: by main ward its share is 24%, but split by line length it is 40%. *Error:* type is A for mapped feeders; load shares C. Leaving out the substations the DC Check rejects moves the citywide share from 61% to 63%. The 102 unmapped feeders are left out. *To make it firm:* Pepco's word on the specific site.

### 5. Who carries the burden, and who takes part

| Ward | Payment plans per 1,000 households | Load-control devices per 1,000 | Solar systems added per 1,000 single-family homes | Electric vehicles per 1,000 households | Outage minutes per household a year, 2022–25 |
|---|---|---|---|---|---|
| 1 | 42 | 43 | 57 | 25 | 27 |
| 2 | 1 | 32 | 31 | 29 | 51 |
| 3 | 4 | 81 | 36 | 64 | 119 |
| 4 | 37 | 60 | 80 | 59 | 44 |
| 5 | 75 | 108 | 80 | 45 | 41 |
| 6 | 6 | 34 | 51 | 34 | 30 |
| 7 | 62 | 112 | 80 | 22 | 45 |
| 8 | 81 | 117 | 73 | 16 | 47 |

Payment plans are September 2026; solar is October 2023 to September 2026; vehicles June 2026 (D, C12; households from the Census ACS 2020–24). Citywide, 81,587 residential customers owed $54.8 million in November 2026 (D).

*Meaning.* The wards with the most customers on payment plans already lead in load control and nearly lead in new rooftop solar. The clearest gap is in vehicles: Ward 8 has a quarter of Ward 3's rate. Ward 5 took 17.2 of the 25.3 MW of community solar added. Equity work can build on programs these households already use. *Error:* load control and outages are placed by feeder length (C), so treat differences under a third as nothing. Three quarters of Ward 3's outage minutes come from 2023, when one storm on 29 July dominated the city's year. Outage minutes include businesses. A payment plan is not the same as arrears, which are published only citywide. *To make it firm:* arrears by zip code, which Pepco says it can provide (FC1183-75 p. 2).

### 6. Which areas can carry a peak figure

**Substations: yes.** The measured yearly peak is public. Rules for predicting it, scored against 2025:

| Rule | Substations | Typical miss | Note |
|---|---|---|---|
| Same average peak for every substation | 23 | 36% | Each left out in turn |
| Two customer classes, with a constant | 23 | 28% | Each left out in turn |
| Pepco's map | 21 | 11% | Range −16% to +22%. Pepco's forecast; four that failed were removed |
| Pepco's 2027 forecast (ACR2026) | 23 | 8% | Made knowing past peaks |
| Last year's measured peak | 23 | 4% | Not a left-out test |

An earlier draft set customer counts at 51%. That rule had no constant and gave homes a negative load, so it was a poor rival and is withdrawn.

**Single feeders: no.** Error at least ±25–30%, unverified (DC Check).

**Groups of feeders: not yet.** The hypothesis is that eight or more radial feeders at one substation can carry a yearly peak with a stated range. An earlier draft gave 11–19%. That was derived from one spread figure and an assumption that feeder errors are independent; no group was compared with a measurement. It is withdrawn. These are the eight candidate groups:

| Substation | Radial feeders | Is every mapped feeder there radial? | All feeder peaks added, against measured 2025 peak | Customers known |
|---|---|---|---|---|
| Benning | 31 | No | +20% | 30,731 on 19 feeders |
| Alabama Avenue | 33 | **Yes** | **+23%** | 17,662 on 12 |
| Fort Slocum | 17 | **Yes** | **−1.5%** | 30,342 on 17 |
| Van Ness | 19 | No | +12% | 10,231 on 15 |
| 12th & Irving | 17 | No | +18% | 18,417 on 16 |
| Florida Avenue | 10 | No | +12% | 13,580 on 8 |
| Little Falls | 9 | No | +13% | 3,315 on 4 |
| Southwest | 8 | No | +11% | 3,412 on 4 |

Harvard (11) and Champlain (8) are left out because load has moved between them. The sums run 13.5% high on average, partly because feeders peak at different hours. Only the two "yes" rows test the group itself. Pepco's consultant had to merge 299 feeders into 44 groups because load is switched among them (230552, PDF p. 193); these groups take no account of that.

*Meaning.* "No neighborhood kW" stands. *The test that would change it:* hourly load in MW for all eight groups, with fixed feeder lists and dated switching. Freeze the method first. Then each group's predicted yearly peak must fall within 15% of the measured one and beat the class curve scaled by customers, the marks of G8 in the specification. Release would also need the principal's approval.

### 7. What a virtual power plant can count on

| Resource | Size | Grade |
|---|---|---|
| Load control | 26,362 devices in 23,354 homes; 22.9 MW, **assumed** at 0.85 to 1.1 kW a device (D) | Count A, kW C |
| Same, as a share of the class | 3.9% of the homes' 582 MW share of peak (atlas calculation) | C |
| Use so far | 4, 2 and 7 events in 2023, 2024 and 2025, of which two each year were tests (D) | A |
| Net-metered solar, peak effect | 121 MW in 2025, from 41 in 2020 (ACR2026) | A as printed |
| Community solar yield, 2022 | About 960 kWh per kW for the whole fleet; 1,066 for working systems only (C20) | B |
| Storage interconnected | 2.4 MW (D, December 2026) | A |
| Electric vehicles | 12,098 registered; about 35% of charging energy starts between 4 and 10 pm (C12; D2, unchecked) | A; C |

*Meaning.* The program is large in homes and small in megawatts, and enrolment has slipped from 28,337 devices at the end of 2023. Solar already lowers the peak five times as much as load control claims to. *To make it firm:* metered reductions on event days. No filing we read has them.

### 8. Who pays, against who drives the peak

| Schedule, 2025 | Share of energy | Share of transmission peak | Share of billed distribution revenue |
|---|---|---|---|
| Homes (R) | 22.0% | 28.5% | 19.3% |
| Master-metered flats | 2.4% | 2.2% | 2.1% |
| Small commercial (GS ND, GS LV) | 7.1% | 7.2% | 10.1% |
| Medium commercial (MGT LV) | 27.4% | 26.4% | 32.5% |
| Large, low voltage (GT LV) | 15.5% | 15.2% | 23.5% |
| Large, primary and high voltage (GT 3A, 3B) | 21.9% | 17.5% | 12.4% |

Energy and peak are B2-01 (unchecked); revenue is B08. Metro and street lights are left out of the revenue total.

*Meaning.* Homes pay a smaller share of distribution revenue than their share of the peak, but home bills are rising fastest at high use. Distribution charges on a 600 kWh summer bill went from $26.33 in 2023 to $37.34 in 2026, up 42%; at 1,200 kWh, up 61% (atlas calculation, before riders and credits; rates provisional). Among large low-voltage customers in 2016, the top tenth used 48% of the energy (B2-05†, unchecked), so a few buildings decide most outcomes. *Error:* transmission peak is not how distribution cost is allocated, so this is not a cost-of-service finding. *To make it firm:* a rates expert, and class peaks on the distribution system later than 2021.

**A use for flats.** In summer 2016 homes used 5.2% of the day's energy in the busiest hour and 3.1% in the quietest; master-metered flats 4.7% and 3.7% (B2-04, unchecked). Both peak in the hour ending 9 pm. Apartments need their own shape.

## Part 1. The tables

All are in `data/pepco-public/atlas/`; `README.md` there defines every column.

### a. Feeders: `feeder_table.csv`

907 feeder numbers: 772 active, 10 probably active, 73 retired or unconfirmed, and 52 that belong to Maryland or are listed there.

| Field | Active or probable (782) | % of Pepco's 772 | % of Brattle's 827 |
|---|---|---|---|
| Substation | 770 | 99.7 | 93.1 |
| Main ward | 767 | 99.4 | 92.7 |
| Network or radial; normal rating; peak worked out from it | 670 | 86.8 | 81.0 |
| Outage indices | 374 | 48.4 | 45.2 |
| Customers known | 284 | 36.8 | 34.3 |
| Load-control devices, ten or more | 232 | 30.1 | 28.1 |
| Solar hosting | 174 | 22.5 | 21.0 |
| Neighborhood name | 172 | 22.3 | 20.8 |

The customer row counts feeders with a source; 260 active feeders (34%) show a figure, because small counts are withheld. Percentages count the ten probable feeders, so they run up to 1.3 points high against 772. Four feeders have conflicting substations (128, 365, 14896, 14900); the annual report and map were kept. Twenty calculated customer counts were dropped because a single outage on that feeder had hit more customers than the count allowed.

### b. Substations: `substation_table.csv`, `substation_long.csv`

52 rows, one per substation and voltage. Customers, peaks and forecasts add to the printed totals exactly (339,626; 2,151.4 MVA; 2,548.1 MVA). Solar and load-control figures match printed totals once Maryland and unplaced entries are counted. **Omitted:** benchmarked building load by substation, because 16% of radial buildings and 29% of network buildings have more than one candidate substation. The map is marked unusable for Naval Research Lab, Champlain, Mt. Vernon and Harvard.

### c. Schedules: `class_table_monthly.csv`, `class_table_annual.csv`

Monthly customers, energy, kW and revenue from January 2009, with EIA alongside. Actual energy by schedule stops in June 2023. The yearly table fills 2023 to 2025 from B2-01. The rules used:

- Billing totals and EIA agree within 1.3% in every year from 2009 to 2022 except 2016 (2.9%).
- Delivery sales (B13) and EIA agree within 0.5% in most months since 2024, and by up to 8% in single months of 2021.
- **An error found in B13:** December 2022 is printed again as January 2023. Dropping it brings 2023 to 9,845 GWh against EIA's 9,856.
- B2-01 can differ from B07 by several percent for 2022, by schedule. Use B07 where both exist.
- To move from the meter to PJM's boundary, use the D2-8 factors; to the feeder head, about 1.022 for energy (B04).

### d. Places: `place_table_long.csv`, `ward_summary.csv`

Customers, solar, storage, vehicles, chargers, payment plans, load control, outages and feeder load by ward, and one credit series for 21 zip codes. Between 89% and 98% of outage minutes could be placed in a ward each year.

### e. Rates: `tariff_table.csv`

2,546 dated values: 457 distribution, 440 rider, 1,211 supply and 438 transmission. For 108 supply rates the filed copies disagree. Missing: supply rates for June 2017 to May 2018 and June 2019 to May 2020; the Sustainable Energy Trust Fund rider for October 2020 to 2023; the revenue and power cost adjustments; street-light and community-solar credits; and the monthly billing credit.

## Not reached

- Pepco's table of hours when feeders run near their peak in 2019 and 2020 (FC1176-368 pp. 977–978). It covers all feeders together, without names, and is still the best public clue to feeder timing. It should be next.
- Manhole events and cable splices in the annual reports; ten further tables listed in the lane files.
- Joining feeders to the recommendation's tract-based neighborhoods, and a full zip table.
- Two of EIA's history files must be downloaded again to rebuild table c.

## Independent review

Fresh reviewer, 24 December 2026. Scripts: `analysis/atlas-check/`. The reviewer was not given the author's reasoning and changed nothing above this line.

**Verdict: sound with named corrections.** The tables rebuild exactly and most figures are right. Four things must change before anyone relies on this: the test in answer 4, the error band in answer 8, the claim that three energy sources are independent, and what is safe to publish.

### Problems, most serious first

1. **The 51% is the score of a badly built rival, not of customer counts.** The regression has no constant and gives homes a negative load (−0.6 kVA each).

   | Rule, same 23 substations, each left out in turn | Typical miss |
   |---|---|
   | Two customer classes, no constant (atlas) | 51% |
   | Same average peak for every substation | 36% |
   | Two customer classes, with a constant | 28% |
   | Pepco's own 2027 forecast (ACR2026) | 8% |
   | Last year's measured peak, not a left-out test | 4% |

   A model could "beat 51%" and still be worse than guessing the average. The map's 11% is not a neutral target either: it is Pepco's forecast, made knowing past peaks, and scored on 21 substations after four that failed were removed. **Fix:** withdraw 51% as a finding. Set the gate at better than 28% and 36% for a model that sees no past peaks. Show last year's peak beside it.

2. **The 11–19% band for eight radial groups is assumed, not tested, and one-sided error is ignored.**
   - It is derived from one spread figure and the assumption that feeder errors are independent. No group was compared with a measurement.
   - "The truth lies between" does not follow. If Pepco fits feeder forecasts to a substation total, feeder errors offset each other, and a part can be worse than the independent case.
   - It scores the map's substation figure, but the groups are sums of feeder peaks. At the eight substations, all feeder peaks added run **13.5% above** the measured 2025 peak on average, and above it at seven of eight.
   - Two groups can be tested directly, because every feeder there is radial. Fort Slocum misses by −1.5%. **Alabama Avenue, with 33 feeders, misses by +23%.** The atlas rule would give a group that size about 9 to 11%.
   - Pepco's consultant had to merge 299 feeders into 44 groups because load is switched among them often (230552, PDF p. 193). The atlas groups take no account of this.

   **Fix:** replace "defensible" with "an untested planning range". Say it runs high, and quote about −5% to +25% for the two groups that can be checked (reviewer's judgment). The other six have no test. Answer 8 should lead with eight groups and 669 MW, not ten and 744, since two fail the atlas's own check.

3. **Publication: addresses, small counts and map values are still exposed.**
   - `feeder_table_filings_only.csv` is offered as the safe version and is not in `.gitignore`. Its `street_block_example` column pairs a feeder with a location on 159 rows; **about 60 are single house numbers.** Section 3.7 says addresses in outage reports were left out, but these come from city permits. The DE Check says address and feeder pairs may be private homes.
   - `md_customers` shows counts under ten on 11 rows of both feeder tables, against the stated rule.
   - `B2/large_customer_annual_kwh_bands_2016.csv` is not in `.gitignore`. Two of its bands hold one customer each, with that customer's yearly use. A third holds two.
   - This document prints per-substation and per-ward figures worked out from the map, while the tables holding them are held back. The DC Check says not to redistribute them until terms are settled. Section 3.7 covers only the tables.

   **Fix:** drop the street column, or keep block ranges only. Blank the small counts and merge the small bands. Treat this document as held back too, or remove the map figures.

4. **"Three independent routes agree" is wrong.** All three start in Pepco's billing. The DB and DD Checks both say so. The 10,213 also contains 135 GWh the atlas added by assumption (30 kWh per customer-month); the filing prints 10,078. **Fix:** "Three Pepco-sourced totals agree within 0.3%, which shows consistency, not outside confirmation."

5. **The map's "forecast peak" is never explained.** Pepco does not publish it. It is rating minus spare capacity, which assumes a power factor of 1, and the year 2027 is inferred (DC Check). Answer 3 calls it public. **Fix:** say "public rating; peak worked out by subtraction". Also say the rating is the *normal* rating, not firm capacity.

6. **Dropping the solar request is not justified.** Of the 609 feeders, **388 show zero**, 332 of them network feeders. The mapped total is 226 MW, against 314.5 MW of approved connections (DD Check, section 9). That approved total includes 19 MW of generators that are not solar, and the map field does not separate them either. **Fix:** keep a narrow request: solar capacity by feeder, with other generation split out.

7. **The main data request contradicts itself.** Section 3.5 asks for shapes divided by the group's own peak, "not megawatts". Analysis 6 says hourly totals for these groups will firm up the kW. Shapes cannot do that. The request also leaves out downtown, which carries 61% of mapped peak. **Fix:** ask for MW first, with shapes as the fallback. Add hourly load by substation, which covers network areas and which the consultant received for 41 of 45. Ask for fixed feeder lists and dated switching. The evidence covers 2024 only, so ask separately whether 2025 is held.

8. **Feeder customers are added up when the DD Check says not to.** The 232,069 includes 13,522 customers at substations that had no customers in 2025 (Champlain, Anacostia, Buzzard Point), about 1,600 at substations outside the DC table, and overshoots at Tenth Street (1,930) and Fort Slocum (633). Without them the reach is about **63%, not 68%**. The same sum supports "about 60% of customers are on radial feeders". **Fix:** correct both and mark them C.

9. **The match to 772 is weaker than stated.** At least **26** active feeders, not 14, sit at 13 kV substations with zero 2025 load. Seven more list substation numbers or names outside the DC table, and ten have no substation. **Fix:** carry this caveat into answer 3.

10. **Ward shares change with the method.** Ward 5's network share is 24% by main ward but **41%** when feeders are split by length; the atlas's own `ward_summary.csv` has 40%. Ward 5 is one of the four wards recommended for a first microgrid. **Fix:** use the length split, and move Ward 5 down the list or explain.

11. **A dated explanation is given as current fact.** That the market report omits dual-billed customers is a 2011 statement, and DD2 rates it medium confidence for today. **Fix:** add the date.

12. **Smaller corrections.**
    - The consultant *received* load for 812 feeders. It dropped some and merged others, so "used" is wrong.
    - In `feeder_table_filings_only.csv`, 359 feeders are labelled "not on map" although they are on it. Reword the status.
    - The matrix puts "hours near peak, 2019–2020" in the Feeder column. The DB Check says it covers all feeders together, with no names.
    - Usage blocks for the whole R class in 2021–2022 (B06) are missing from the matrix and request 2. The DB Check calls them better evidence than the 2012 or 2018 tables.
    - Alabama Avenue's older filed rating is 127 MVA and 12th & Irving's is 137. State that the table uses the map.
    - "Use so far" counts events; 2 of 4, 2 of 2 and 2 of 7 were tests.

### Headline numbers

| Figure | Result |
|---|---|
| 10,213, 10,234 and 10,238 GWh | Reproduced; not independent (problem 4) |
| 12th & Irving 100%, Alabama Avenue 97%, Benning 92% | Reproduced: 133.8 of 134, 160.7 of 165, 191.3 of 208 MVA |
| Alabama Avenue 66% now | Consistent: 108.6 of 165 now and 160.7 of 165 in 2035 |
| Network feeders 61% | Reproduced. 63% without the substations the DC Check says not to use |
| Map within ±22%, typical miss 11% | Reproduced on 21 chosen substations |
| Customer counts miss by 51% | Arithmetic reproduced; **the finding fails** (problem 1) |
| Eight groups, 669 MW | Reproduced |
| 11–19% error | Arithmetic reproduced; **the band fails** (problem 2) |
| 772 active; 99%, 98%, 87%, 36% | Reproduced: 762, 759, 670 and 280. Only 260 show a customer figure (34%); 46 of the 280 are grade C |

All seven table scripts, run in a separate folder, rebuilt all eleven generated tables **byte for byte**. Also reproduced: solar room (1,235 and 205 MW), 135 radial feeders at 3.7 kW, load control (26,362 devices, 22.9 MW), arrears, the hourly shares for flats, the top-tenth share (48%), the peak and revenue shares, and the 600 and 1,200 kWh bills.

### Were the Checks obeyed?

| Instruction | Obeyed? |
|---|---|
| Outage-based ward crosswalk not used as a location | Yes |
| Solar by quadrant includes generators | Partly: not used, but listed in 3.4 without the warning |
| Control-device rows for early 2025 | Yes: the latest quarter is used |
| 2020 CAIDI | Yes: not carried |
| Benchmarked load by substation | Yes: left out |
| One fixed DC share of the zone | Yes: not used |
| 2012 quartiles for today's bills | Yes, but 3.5 should repeat the warning |
| Discount-customer averages; 2009–2016 residential zeros | Yes: replaced by B07 and by subtraction |
| Feeders 14896 and 14900 | Yes: both at Harrison |
| Single-feeder peaks at ±25–30% or worse | Yes. The table's flat 30 should read "at least 30, unverified" |
| 670 feeders are not all of DC | Yes |
| Do not use Champlain, Harvard, Mt. Vernon, Naval Research Lab or two 4 kV networks | **Partly:** left out of the error test, but 211 MW of them remain in analysis 4 and table 3.3 |
| Do not add feeder customers to a city total | **No** (problem 8) |
| Agreement among Pepco files is not independent | **No** (problem 4) |
| Quote 960 kWh per kW for the whole solar fleet | **No:** only 1,066, for working systems, is given |
| 2024 loss factors not approved; 2025–26 rates provisional | Yes |
| Control kW assumed; 2016 forecast not like for like | Yes |
| Do not redistribute map values | **No**, in this document (problem 3) |

### Feeder table

No duplicates, before or after leading zeros are removed. Thirty random rows were traced on substation, ward, peak, customers and outage index, with no errors. The four conflicts are resolved as the Checks direct, and inferred voltage and customers are labelled.

### Reconciliations

Substation totals match the annual report. Billing and EIA agree on homes. The causes offered for the 4% residential and 7% commercial gaps are honestly marked unknown. "Most of the rest is on network feeders" is plausible but not shown: 73 mapped radial feeders also lack a count.

### Requests

- **Class definitions and losses:** dropping them is premature. The `MGT LV` code, 27% of energy, is still an inference in the DE Check, and approval of the 2026 loss factors was not found. Ask one question on each.
- **Request 2** lost its commercial half, bills by kW and load factor. Nothing public covers `MGT LV`.
- **Ratings:** "Yes" should read "visible, reuse not cleared".
- **Evidence that Pepco holds the data:** the 2024 load and customer counts (230552, PDF p. 193), the security refusal (DR1156-173 p. 50) and the no-constraint statement (207166) were opened and are cited correctly.
- **Aggregation rule:** correctly shown as unconfirmed.

### Overreach

- "Community programs with grid value belong first in Wards 5, 7 and 8" rests on one-in-ten-year forecasts the atlas calls probably high, with no peak hour. Label it judgment.
- "Roofs and money limit solar more than wires do" has no evidence here on roofs or money.
- A Ward 3 feeder "needs fewer households" for a given share of load ignores shops and offices, which are in the figure.

The large-customer filing (DR1150-19) carries no confidential stamp in its text. Other sources were not tested for this.

### Proposed model changes

| Change | View |
|---|---|
| Load the feeder and substation tables (3.2, 4) | Supported, internal use only until map terms are read |
| 51,736 flats as a fixed count; no `AE` (5.1) | Supported |
| Loss factors (5.2) | Comparison supported; adoption needs approval first |
| 10.24 TWh; homes 2,488 GWh (5.3) | Supported |
| Substation peak gate at 51% and 11% (6) | **Not supported as set.** The gate is a good idea; reset the bars (problem 1) |
| Measured peak as second rival in G8 | Supported |
| Class shares of peak (G5, G6) | Comparison only, as stated |
| Yearly headroom by substation (7.1) | Supported if labelled normal rating, forecast and Pepco's own |
| kW range for groups of eight or more feeders (7.1) | **Not supported.** Test first. It also departs from the "no kW" default in decision 6, so it needs the principal's approval |
| Load control count and assumed kW (7.2) | Supported |
| Solar at 1,066 kWh per kW (7.2) | Only for working systems; use about 960 for a fleet |
| Ask about network feeders first (7.3) | Supported |
| Dated tariff table (7.4) | Supported once the billing credit and missing riders are added |
| Replace request 1 | **Not as worded** (problems 6 and 7) |

### Not reached

The two unchecked lanes were not checked at source beyond the pages named above. Also not reached: most dates in table 3.4; vehicle and payment-plan rows at source; the full tariff table; and whether git already tracks the files in problem 3, since git was off limits.

## Response to review

Written by the editor, 24 December 2026. Numbers follow the review. The corrected text has not been reviewed again. The reviewer's rival rules, group sums and customer deductions were rerun and reproduced (`analysis/atlas/p2_analyses.py`, `r_reconcile.py`).

| # | Response |
|---|---|
| 1 | Applied as written: 51% withdrawn; bars reset to 28% and 36%; last year's 4% shown beside them (answer 4, 3.6, analysis 6) |
| 2 | Applied with change. The review offers "an untested planning range" of about −5% to +25%. We state no range, because two groups cannot set one. It is now a hypothesis with a test, and the MW column is gone (answer 8, 3.6, analysis 6) |
| 3 | Applied with change. Locations are whole hundred-blocks or corners; Maryland counts under ten are withheld. The large-customer bands are merged, and so are the master-metered bands, which the review did not name. The map figures stay, so this document is marked "hold back"; whether to commit it is the principal's decision |
| 4 | Applied as written (answer 7, 3.3) |
| 5 | Applied as written (answers 3 and 5, 3.1, 3.5) |
| 6 | Applied as written: the solar request is kept and narrowed (3.1, 3.5) |
| 7 | Applied as written: megawatts first, shapes as fallback, substations added, 2025 asked separately (3.5) |
| 8 | Applied as written: about 63%, grade C; radial share recalculated on the same basis, 57% (3.3, analysis 4) |
| 9 | Applied as written (answer 3, 3.3) |
| 10 | Applied as written: length split used; Ward 5 moved down (answer 6, analysis 4) |
| 11 | Applied as written (answer 7, 3.3) |
| 12 | Applied as written, all six points |
| Requests, Overreach, Proposed model changes (not numbered) | Applied: `MGTLV` and loss-factor questions kept; commercial half of request 2 restored; three claims softened; 3.6 limited to what the review supports |
