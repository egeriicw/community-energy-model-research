# What year the data represent, and how to update them

**Date:** 30 December 2026. Covers `S1-residential-stock.xlsx` and `S2-commercial-institutional-stock.xlsx`, both version 1.1. Scripts: `analysis/S-refresh/`. Not independently checked.

## Answer

1. **S1 (homes) represents 2025. S2 (commercial and institutional) represents 2024.** Where the two are combined, both use 2024.
2. **Neither is one year throughout.** S1 rests on simulated homes from a stock of about 2019 run on 2018 weather. S2 puts floor area from December 2026 against 2024 energy, with federal plant gas from 2023.
3. **S1 is already as current as public data allow for a full year.** We re-pulled its EIA and NOAA files on 30 December 2026 and they were byte-identical. The data for 2026 run only to August (gas) or October (electricity).
4. **A consistent 2025 edition of both can be built once the locked 2025 benchmarking records have been used for their one test.** Every other main 2025 input is already public except federal plant gas, which stays at 2023.
5. **A consistent 2026 edition is possible from about December 2027.** The last input is EIA's Natural Gas Annual, next due November 2027.
6. **Run the yearly update in December.** Dry runs on copies worked: one needed two lines changed, another four, and one check changed result (S2's unexplained gas).

## 1. Vintage table

Builders fetched the files on 28 December 2026 unless noted. Letters are the blocks on each `Inputs` sheet.

### S1, homes

| Block: what it is | Source | Period | What depends on it |
|---|---|---|---|
| B: homes | Census CO-EST2025-HU-11 | 1 July each year, to 2025 (371,606) | Every total |
| B: electricity by class | Pepco filings, Formal Case 1017 | Calendar years; 2023–2025 from billing determinants | Electricity factor, all kWh |
| B: Schedule R customers | Pepco monthly filing B08 | 2025 average (323,828) | Use per billed home |
| B, K: sales, solar | EIA-861M | Calendar 2018, 2023–2025; monthly 2023–2025 | Solar added back, regression |
| B, K: gas, heat content | EIA | Calendar 2018–2025; monthly 2023–2025 | Gas factor, all therms |
| C, D, E: type, age, heating fuel | Census ACS 1-year | Collected through 2025 | Mix of homes |
| F, G: use per home | ResStock 2025 Release 1 | Stock about 2019; weather 2018 | End-use split, use by segment |
| H: master-metered buildings | Pepco account list | 2014–2016, scaled to 2025 units | Which homes are master-metered |
| I: gas by class | Washington Gas, FC1180-2025-G-258 | 12 months to March 2024, normal weather | Split between houses and flats |
| J: degree days | NOAA USW00013743 | 1991–2025 | Weather step, normal year |
| L: all-electric customers | Pepco filings | 2009–2022 | Evidence only |
| L: class averages | Pepco supplier site | 2025 | Evidence only |
| M: homes by ward | Census ACS 5-year | 2020–2024 | Ward split only |
| N: benchmarked flats | DC benchmarking | 2024 reports | Evidence only |

### S2, commercial and institutional

| Block: what it is | Source | Period | What depends on it |
|---|---|---|---|
| B: electricity by class | Pepco filings | Calendar 2022–2025; **2024 used** | Electricity factor |
| C: gas by class | EIA | Calendar 2022–2025; **2024 used** | Unexplained gas |
| D, F: measured buildings | DC benchmarking | 2024, plus 263 records from 2023 and 99 from 2022 | 62% of stock electricity; the regression |
| H, I, J: floor area | DC assessor and tax lots | Snapshot 28 December 2026 | All unmeasured buildings |
| L: library use per sq ft | ComStock 2025 Release 3; ResStock 2025 Release 1 | Stock about 2018 and 2019; weather 2018 | Buildings under 25,000 sq ft |
| L: national survey | EIA CBECS | 2018 | Federal, food service, worship |
| M: federal buildings | GSA | 30 September 2024 | Federal floor area |
| O: federal plant gas | EPA | 2023 (37.1 million therms) | Commercial gas, steam |
| O: plant generation | EIA-923 | 2024 (99 GWh) | Steam and electricity |
| O: plant electricity | Benchmarking records | 2018–2023 (200 GWh) | Electricity total |
| Overlap lines | S1 | 2024 | Combined total |

### How much the mixing could matter

| Mismatch | Size |
|---|---|
| S1 at 2025 beside S2 at 2024 (as each opens) | Schedule R +34 GWh (1.5%); home gas +10.2 million therms (9.7%). Adding S1 for 2025 to S2 for 2024 gives 10,144 GWh against 10,213 billed in 2025 (−0.7%). The Combine sheets avoid this by using 2024 for both |
| S2's older benchmarking records | 628 GWh, 12% of measured electricity. The same buildings used 1.4% more in 2024 than 2023, and 1.7% less than 2022, so the effect is under 10 GWh |
| S2 at 2025 billed sales, 2024 measured energy | Factor 0.969 becomes 0.988 |
| Federal plant gas from 2023 | 25% of 2024 commercial gas. Total commercial gas rose 5.7% from 2024 to 2025, so this can matter |
| Floor area from late 2026 | Not measured. It counts buildings finished after 2024 and misses those demolished |
| Library stock and weather | Section 3 |

**S1's default report is not an actual year.** It shows 2025 homes and use at normal (1991–2020) weather: 2,477 GWh and 120.2 million therms. The 2025 calibrated figures are 2,453 GWh and 116.0 million therms.

## 2. Release calendar

Dates were read on 30 December 2026. "Pattern" means inferred from past dates, not announced.

| Source | Latest now | Next | Lag and evidence | Changes seen, and what to watch |
|---|---|---|---|---|
| **Pepco kWh by class** (FC1017, retail transmission rates) | 2025, filed 10 July 2026 | July 2027 (pattern) | 6–7 months. Filed 1–18 July every year 2021–2026 [1] | Corrections followed in 2023, 2024 and 2025; check for errata. Excludes the first 30 kWh a month for homes. 2022 on this basis is 2.4% low for R and 5.9% high for MMA |
| **Pepco customers** (B08, PEPBSAR dockets) | October 2026, filed 30 November | November 2026 data, about now | About one month [1] | Customers and revenue, no kWh |
| **Pepco discount filing** (PEPRADR) | April 2026 | April 2027 (pattern) | Yearly; errata on 24 September 2026 [1] | Independent total: 10,233.7 GWh for 2025 |
| **Pepco supplier site**, hourly by class | To 20 December 2026 at last access (`findings/Q5a`) | Continuous | Days | Reuse terms unread. Do not commit raw data |
| **EIA-861M** sales | October 2026 | End of January 2027 | About 8 weeks [2] | 2026 is "Preliminary"; 2018–2025 "Final" |
| **EIA-861** annual | 2025 final, 7 October 2026 | Early 2026 data August 2027; final about October (pattern) | 9–10 months [3] | 2025 DC total equals the EIA-861M sum (10,251 GWh). 2024 and 2025 sales sheets have the same headings |
| **EIA small-scale solar, net metering** | October 2026 | End of January 2027 | As EIA-861M [2] | **Definition changed January 2025:** community solar entered. Row order flipped between the 2023 and 2024 files. The file moves from `/xls/` to `/archive/xls/` after year-end |
| **EIA gas, monthly** | August 2026 | 31 December 2026 | About 2–3 months [4] | September 2026 is in the DC file but **blank** |
| **EIA gas, annual** (form EIA-176) | 2025, 30 November 2026 | November 2027 | 11 months [5] | EIA notes a possible error in Louisiana industrial data, not DC |
| **Washington Gas by class** | Year to March 2024 | None known | Filed only in a rate case | No schedule found |
| **Census housing estimate** | July 2025 | May 2027 (pattern) | 10–11 months; files dated mid to late May 2022–2025 [6] | Each edition restates every year back to 2020. Replace the whole series |
| **Census ACS 1-year** | 2025, 29 October 2026 | September–October 2027 (pattern) | 9–10 months; mid-September for 2021–2024 [6] | From 2022 only the table-based files exist; older sequence files stopped |
| **Census ACS 5-year** | 2020–2024, 29 January 2026 | **21 January 2027** (2021–2025) [7] | 13 months | Needed for wards only |
| **DC benchmarking** (layer 45) | 2025 records are public; **energy locked here** | 2026 records: owners' data due about May 2027 [8] | Publication date not confirmed | Records are edited constantly: "last update" stamps on every year from 2018 run to late December 2026. Keep a dated copy |
| **DC assessor, tax lots** (layers 23, 24, 53) | Daily | Daily | Layer text: "updated daily" | No history kept. A snapshot not saved is lost |
| **NOAA daily, USW00013743** | 11 December 2026 | Daily | About 2–3 weeks for this station | Recent days can be revised |
| **EIA-923** plants | 2025 final, 14 September 2026 | 2026 final, September 2027 [9] | 8–9 months | 2023 was reissued in August 2025 |
| **EPA plant gas** | **2023** | Unknown | See below | EPA proposed ending most reporting in 2025 |
| **ResStock, ComStock** | ResStock 2025 Release 1; ComStock 2026 Release 1 | ResStock 2026 Release 1 is being uploaded | One to three a year | Section 3 |
| **CBECS** | 2018 | No date published | EIA says only that it is designing the next survey [10] | – |
| **RECS** | 2020 use; 2024 housing characteristics | More 2024 tables, spring 2027 [11] | 2–3 years | Date for 2024 energy use not found |
| **District energy** | None found | – | – | Steam in S2 stays a placeholder |

**EPA.** Owners' 2025 reports were due 31 March 2026. EPA moved that to 30 October 2026 and then to 10 March 2027 [12]. The latest public data are for 2023, released October 2024 [13]. We found no release of 2024 data. Plan to hold federal plant gas at 2023 and flag it.

**Can the 1-year ACS replace the 5-year?** Citywide, yes, and S1 already does this. For wards, no: the ward split comes from a 5-year table, and the 1-year survey does not cover areas that small. The ward figures affect only the allocation.

**How to recognise new data.** For EIA files, look at the last row with a value, not the last row. For filings, sort the docket by date and look for "Retail Transmission Rates". For Census files, look for the new year in the folder name.

**Addresses**

- EIA-861M: `https://www.eia.gov/electricity/data/eia861m/xls/sales_revenue.xlsx`; solar: `.../xls/small_scale_solar_2026.xlsx`, older years in `.../archive/xls/`
- EIA-861: `https://www.eia.gov/electricity/data/eia861/zip/f8612025.zip`
- EIA gas: `https://www.eia.gov/dnav/ng/hist_xls/` + `N3010DC2m.xls`, `N3020DC2m.xls`, `N3010DC2a.xls`, `N3020DC2a.xls`
- Pepco filings: `https://edocket.dcpsc.org/apis/api/Filing/GetFilings?caseNumber=FC1017&...` (full recipe in `findings/DB-pepco-rate-cases.md`)
- Census: `https://www2.census.gov/programs-surveys/acs/summary_file/2025/table-based-SF/data/1YRData/` and `https://www2.census.gov/programs-surveys/popest/tables/`
- NOAA: `https://noaa-ghcn-pds.s3.amazonaws.com/`, station USW00013743
- DC layers: `https://maps2.dcgis.dc.gov/dcgis/rest/services/DCGIS_DATA/`

## 3. ResStock and ComStock: old stock, old weather

**The concern is right. Neither library describes the current year.** The workbooks use them to divide energy between end uses and to fill gaps. Bills set S1's totals and S2's electricity total. The library's remaining errors therefore sit in the split between end uses and in small buildings.

### 3.1 What year each one represents

| | ResStock 2025 Release 1 (S1; flats in S2) | ComStock 2025 Release 3 (S2) |
|---|---|---|
| Building stock | "approximately 2019" for housing, about 2020 for appliances [14] | "as it looked in 2018" [15] |
| Main sources | ACS 5-year 2019 microdata; unit counts from ACS 5-year 2016; RECS [14] | CoStar and federal building data, scaled to CBECS 2018 floor area [15] |
| Newer pieces | Rooftop solar and electric cars at 2023 levels [16] | Utility prices about 2022 (not used here) |
| Weather in the file used | Actual 2018 | Actual 2018 |
| Whose weather | Reagan National for every DC home | **Reagan National for 49.7% of DC floor area.** The rest uses 56 other stations, as far as Georgia (`methods/M4` Check; recounted here) |

- **The stock years are close, not identical.** NREL's own FAQ says 2018 for both [17]; the ResStock guide says about 2019. The weather year is the same.
- **The public archive has only three weather years:** actual 2018, actual 2012, and a typical year (TMY3) [18]. No release uses weather after 2018.
- **ComStock's weather mixing is deliberate.** Since 2024 Release 2 it reuses models across a region "without consideration for weather" [15]. It matters most for peaks, which the workbooks do not use.

### 3.2 Where the workbooks use them, and what is corrected

| Use | Corrected today | Not corrected |
|---|---|---|
| **S1: use per home, 41 segments, by end use** | Count raised from 319,665 to 371,606. Type, age and fuel mix set to 2025 Census. Heating and cooling scaled to 2025 degree days. On-site solar added back. Total fitted to bills | Heat pump share of electric homes (41%, from the library). Efficiency gains since about 2019. New homes after 2018 use the "2000 on" averages. Non-weather uses |
| **S2: electricity per sq ft, buildings under 25,000 sq ft** | Middle of three estimates; then the electricity factor | **Weather.** 2018 library values sit beside 2024 measured ones |
| **S2: food service** | Averaged with CBECS 2018 | Weather, stock year |
| **S2: district steam per sq ft** | None | Weather, stock year |
| **Hourly profiles** | Not used in either workbook | – |

### 3.3 How large the error is

**S1: leaving out the weather step would mislead, so it is worth having.** Library stock scaled to 2025 homes, both rate classes, before calibration:

| Weather | Heating degree days (60°F) | Cooling degree days (65°F) | Electricity, GWh | Gas, million therms |
|---|---|---|---|---|
| 2018, as in the library | 2,909 | 2,009 | 3,342 | 92.2 |
| 2024, billing months | 2,201 | 1,984 | 3,176 (−5.0%) | 74.9 (−18.8%) |
| 2025, billing months | 2,648 | 1,673 | 3,148 (−5.8%) | 85.8 (−6.9%) |

- **Calibration factor, 2025.** Electricity is 0.856 with the step and 0.806 without. Gas is 1.352 with it and 1.259 without.
- **The split between uses.** Without the step the 2025 total is unchanged, because it is fitted. Cooling would be overstated by about 76 GWh (13%) and electric heating by 18 GWh (4%). Other uses would be understated by 94 GWh (6%).

**Weather is not the main problem.** Even in 2018, on the same weather, the library was 13.5% above EIA sales in total and about 16% higher per home (range 11–22%). Per home, the library's 9,205 kWh falls to 6,613 billed in 2025: 1,303 is that existing gap, 459 is milder weather, about 475 is solar, and 355 is unexplained (`synthesis/check-residential-gap.md`). The factor absorbs all of it without saying which end use is wrong.

**S2: the missing weather step is small for electricity.** We scaled its library values to 2024 degree days on a copy:

| | As delivered | With weather step |
|---|---|---|
| Modelled electricity before calibration | 7,644 GWh | 7,630 GWh |
| Electricity factor | 0.969 | 0.973 |
| Stock gas | 130.0 million therms | 129.4 |
| Unexplained commercial gas (limit 25%) | 24.8%, pass | **25.3%, flag** |

This test used citywide end-use shares and treated all ComStock area as if it were on Reagan National weather.

**Changing release moves the answer more than weather does.** On the same 2018 weather, ResStock DC homes fell from 3,164 to 2,943 GWh (−7%) between 2024.2 and 2025.1. ComStock DC rose from 6.16 to 6.86 TWh (+11%) between 2025.3 and 2026.1.

### 3.4 Options

| Option | Cost | What it fixes | What it leaves |
|---|---|---|---|
| **A. Scale heating and cooling by degree days** | None for S1 (done); a small script change for S2 | Annual weather | Stock year, equipment, efficiency, hourly shape |
| **B. Measured data lead; library supplies only shares and shapes, reweighted** (the research method) | Partly built: totals are fitted now. The rest needs monthly fits by building type | Weather and level together; keeps the current year | End uses still rest on the library's split |
| **C. Use a newer-weather release** | Free, if one existed | – | None is published |
| **D. Run the models on current weather** | About $4 of computing for 10,000 homes, capped at $500 a round, after a 100-model pilot (`findings/Q13`). Staff time is extra. NREL does not publish its 2018 weather files in runnable form [17], so ours must be built | Weather year, DC weather for every building, hourly shape | **Stock year stays about 2018–2019** unless inputs are edited too |

**Recommendation: A now, for both workbooks, moving to B.** A is cheap, and it corrects the one part of the gap with a known cause. B lets current bills override an old stock. D is worth paying for only when hourly peaks are needed, because it does not fix the stock year.

### 3.5 When a new release appears

A new release usually keeps 2018 weather but changes the baseline models. It is a change of method, not a new year.

1. **Pin the release.** Do not change it in the same run as a year update.
2. **Run both releases on the same calibration year** and publish both sets of factors.
3. **Restate earlier years** on the new release, or mark a break in the series.
4. **Never read the step as a change in DC's buildings.**
5. **Adopt ComStock 2026 Release 1 only after a check.** Earlier work here found it probably overstates school heating and cooling. ResStock 2026 Release 1 has no README yet.

## 4. Update procedure

**Before starting:** save every raw file with its date, checksum and source ID. Run `analysis/S-refresh/check_layouts.py`. Rebuild the current edition and confirm it matches the delivered workbooks.

| Step | S1 | S2 |
|---|---|---|
| **1. Control totals** | Add the new year to `class_table_annual.csv`. Replace EIA sales, solar, gas, heat content and the whole Census housing series | Same class table and annual gas files |
| **2. Weather** | Extend the NOAA ranges | Use the same degree days |
| **3. Stock** | New ACS 1-year files; new 5-year for wards | New assessor and tax-lot snapshot, dated as near year-end as possible; GSA list |
| **4. Measured energy** | Benchmarked flats | New benchmarking year, subject to the lock below |
| **5. Year settings: scripts** | `prep_inputs.py`: solar years, NOAA ranges and day count, monthly window, ACS file names, Census year range, B08 year. `build_workbook.py`: default years, titles, solar share by year | `1_download.py`: reporting years. `2_aggregate.py`: base and carried years. `3_build_workbook.py`: year columns, control year, heat content, EIA total, EPA and plant figures. `exchange.py`: the typed year |
| **6. Refit** | Factors, regression, on-site solar share, raking | Regression coefficients, size trial, electricity factor |
| **7. Rebuild** | `analysis/S-combine/rebuild.sh` builds both and exchanges totals | Same |

**Carries over unless new evidence appears:** library release, heat pump share, master-metered building list, Washington Gas class split, CBECS intensities, steam assumptions.

**The 2025 benchmarking lock.** Keep the energy filter in `1_download.py` at 2024 until the gate has been scored and recorded. Counts by status are allowed. After scoring, specification 2.4 lets you refit on everything, 2025 included. The 2026 records then become the next locked test set, so do not open them during the 2026 update until their own test is done.

**Checks**
- All `Identity` and `Fitted` rows must hold. A failure is an error in the workbook.
- These must pass: overlap line, master-metered sales, class totals across workbooks, class table against EIA, and regression against control total.
- These gaps exist today and may stay, if explained: S1's home count (3,958), all-homes gas factor (at limit) and apartment gas (17.9 million therms); S2's three flags on small buildings and flat counts.
- Any other change of result needs a written reason.

**Real change or data artefact?** Test in this order:
1. **Did the definition change?** Community solar added 45 MW to DC residential solar in one month, January 2025. Virtual capacity is reported separately, so take on-site only: 141 of 190 MW in December 2025, 155 of 208 MW in October 2026 (74% both times).
2. **Is it preliminary, or was it restated?** Compare with last year's saved file.
3. **Does it survive weather adjustment?**
4. **Does a second source show it?** Compare Pepco class kWh, the discount filing and EIA.
5. **Did customers move between classes?** Master-metered flats counted as residential by one source and commercial by another can look like growth.

**A live example.** For January–August 2026, home gas per heating degree day is 13% below 2025 and the lowest since 2018. Commercial gas is 17% below. Electricity is within 0.3% of what weather predicts. The gas figures are preliminary, so do not report a fall in gas use until the November 2027 annual figures confirm it.

**When to run.** Early December. By then the Census, EIA-861, EIA-923, Pepco and Natural Gas Annual releases are normally all out. The new 5-year ACS now arrives in January, so refresh the ward split then.

| Edition | Ready | Held back by |
|---|---|---|
| S1, 2025 | Now (delivered) | Ward split updates after 21 January 2027 |
| S2, 2025 | When the 2025 gate is scored | The lock; EPA stays at 2023 |
| S1, 2026, provisional | July–October 2027 | Pepco kWh (July), then ACS 1-year |
| S1 and S2, 2026 | About December 2027 | Natural Gas Annual (November 2027); 2026 benchmarking records and their gate; EPA uncertain |

## 5. Dry run

All runs used copies. The repository's workbooks and scripts were not changed. `dry_run.sh` repeats them.

| Run | Change needed | Result |
|---|---|---|
| **Baseline:** rebuild from re-pulled files | None | Same inputs file; both workbooks match cell for cell (24,887 and 8,548 cells) |
| **A. Add January–August 2026 to S1's monthly regression** | Two lines in `prep_inputs.py`, plus a new solar file saved as `s2026.xlsx` | **All check results unchanged.** S1 still has 10 passes and 3 known gaps; S2 did not change |
| **B. Move both control years to 2025** | Four values in three scripts | S1 unchanged. **S2: one check now fails:** unexplained gas 29.0% against a 25% limit |
| **C. Weather step for S2's library values** | Aggregates file only | One flag: unexplained gas 25.3% |

**What run A showed**
- **First attempt crashed.** Electricity ran to October but gas stopped in August. The script assumes every series ends in the same month.
- **Slopes moved.** Electric heating fell 4.2%, cooling 1.3% and gas heating 5.3%. The gas shift comes from the doubtful 2026 figures above.
- **Headline results did not move,** because the regression is only a cross-check in the default method.
- **Labels went stale.** The sheet still says "36 months" when it holds 44.

**What run B showed.** Changing the control year does not make a 2025 edition. Measured energy is still 2024, so S2's titles would be wrong. The gas check fails because 2025 gas sales rose 5.7% while the measured gas did not move.

**A label to fix.** S2's check "Billed sales = EIA total for DC, 2025" uses 10,237.9 GWh, which is EIA's figure for Pepco. EIA's total for DC is 10,250.9 GWh. The check passes either way.

## 6. Proposed improvements (not made)

1. **One `YEAR` setting read by every script.** Ends the hunt for typed years across seven files.
2. **Source registry sheet** with period, fetch date, checksum and next release. Answers "what year is this?" in the workbook.
3. **"Data as of" banner on every sheet,** driven by the registry. Stops 2024 and 2025 figures being mixed by eye.
4. **Automatic layout and last-month check before each build.** Catches blank months and moved columns, as in run A.
5. **Dated raw snapshots with checksums,** above all for benchmarking and assessor layers. They are overwritten daily.
6. **Weather step for S2's library values, with a switch.** Puts both workbooks on the same basis.
7. **Changelog sheet with factors by edition and library release.** Separates real change from a change of method.
8. **A lock flag that stops the build** if locked benchmarking energy is present before the gate is recorded. Protects the one test.

## 7. What could not be confirmed

- **Blocked by this session's network:** `www.census.gov`, `nrel.github.io`, `natlabrockies.github.io`, `buildinginnovationhub.org`, `dc.beam-portal.org`. The 5-year ACS date and the first EPA extension come from search summaries of official pages, not the pages themselves.
- **Not found on DC's site (404):** `doee.dc.gov/energybenchmarking`, `/benchmarking`, `/service/building-energy-benchmarking`, `/service/benchmarking`, `/BEPS`. The benchmarking publication date is therefore unknown.
- **Benchmarking deadline.** DOEE says May 2027 for the performance standards. A law firm gives 3 May 2027. We did not find a separate benchmarking rule.
- **Supplier site.** `https://supplierrt.pepcoholdings.com/` returned 403 at its root. Reuse terms remain unread.
- **Size of EIA's revisions from preliminary to final.** We had no saved preliminary file to compare.
- **Undated files:** the DC tax-lot layer (53) and the master-metered account list, which is dated only by its filings.
- **Library stock change since 2018–2019** (heat pumps, efficiency). No DC measurement was found, so the error is described, not sized.

## Sources

1. DC Public Service Commission e-docket, listings for FC1017, PEPBSAR2025-01-E, PEPBSAR2026-01-E and PEPRADR2026-01-E.
2. EIA, Form EIA-861M: https://www.eia.gov/electricity/data/eia861m/
3. EIA, Form EIA-861: https://www.eia.gov/electricity/data/eia861/
4. EIA, Natural Gas Monthly: https://www.eia.gov/naturalgas/monthly/, and the DC series files.
5. EIA, Natural Gas Annual: https://www.eia.gov/naturalgas/annual/
6. Census file server dates: https://www2.census.gov/programs-surveys/
7. Census tip sheet, 23 December 2026: https://www.census.gov/newsroom/tip-sheets/2026/tp26-26.html (search summary only).
8. DOEE release, 11 August 2026: https://doee.dc.gov/node/1841881. Holland & Knight, 26 October 2026: https://www.hklaw.com/en/insights/publications/2026/10/the-finish-line-approaches (search summary only).
9. EIA, Form EIA-923: https://www.eia.gov/electricity/data/eia923/
10. EIA, CBECS status: https://www.eia.gov/consumption/commercial/
11. EIA, 2024 RECS tables: https://www.eia.gov/consumption/residential/data/2024/
12. EPA interim final rule, signed 8 October 2026: https://www.epa.gov/system/files/documents/2026-10/ry2025_reporting_deadline_extension_prepub.pdf
13. EPA: https://www.epa.gov/newsreleases/epa-releases-2023-data-collected-under-greenhouse-gas-reporting-program and https://www.epa.gov/ghgreporting/find-and-use-ghgrp-data (search summary only).
14. ResStock Technical Reference Guide, 2025 Release 1, PDF pages 26, 31, 39, 51 and 64: https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/2025/resstock_amy2018_release_1/ResStockTechnicalReferenceGuide_2025_1.pdf
15. ComStock reference documentation, 2025 Release 3, PDF pages 21, 24, 38, 39 and 132, file `comstock_reference_documentation_2025_3.pdf` in the 2025 Release 3 folder of the same archive.
16. ResStock 2025 Release 1 README, OEDI data lake.
17. ComStock FAQ, which covers both libraries: https://raw.githubusercontent.com/NatLabRockies/ComStock.github.io/main/docs/faq.md
18. OEDI data lake listing: https://oedi-data-lake.s3.amazonaws.com/ under `nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/`, years 2021–2026.
