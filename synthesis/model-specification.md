# Community energy model: specification

**Date:** 2026-12-28 · **Status:** third draft, updated for the Pepco public data atlas, then **corrected after the fifth review on 2026-12-28; the corrected text has not been re-reviewed**. For the principal's approval
**Basis:** checked findings Q1–Q13, Q5a and method studies M1–M11, series D (DA to DE, DB2, DD2) and the atlas, as corrected by their Checks. M3b is excluded (unchecked).
**Labels:** **E** = checked evidence. **C** = a checker's own calculation. **N** = calculated for the third draft (`analysis/synthesis-3/`), rerun by the third reviewer. **RT2**, **RT3**, **RV4**, **RV5** = calculations by the second to fifth reviewers: RT2 reproduced here; RT3 *unchecked*; RV4 rerun on freshly downloaded data where marked *reproduced* (`analysis/review-4/`, `analysis/edit-4/`); RV5 rerun with separate code (`analysis/edit-5/`). **[Gap]** = `synthesis/check-residential-gap.md`, one independent check, rerun in review 4. **J** = judgment, as is any uncited design detail. **[Atlas]** = `synthesis/pepco-data-atlas.md`; it also marks edits made from it.

**Terms**

| Term | Meaning |
|---|---|
| Library | ResStock (homes) and ComStock (commercial) load profiles |
| State | A profile's condition: baseline, one published upgrade, or a calculated heat pump |
| Effective sample | `(Σw)² ÷ Σw²` over *unique* library profiles |
| Class curve | Pepco's hourly settlement estimate for residential, small and large classes |
| Billed units | Schedule R customers plus master-metered apartments (Schedule MMA, billed per dwelling) |
| Neighborhood | Adjoining census tracts with at least 1,000 dwellings and 20 benchmarked buildings (J; see 8). Start from tracts. Merge the smallest failing area with the neighbor sharing the longest border until all pass |
| Residual | Control total minus modelled load |

## 1. Purpose and non-goals

**Purpose.** Let one consultant with AI agents and open tools answer planning, grid, VPP, microgrid, bill and targeting questions for a US city and its neighborhoods. DC is the test case.

**Non-goals**
- Results for a named building, customer or address [Q4, Q11]. *Exceptions:* a metered site whose owner consents, and already-published energy.
- Feeder or transformer findings without measured load and ratings [Q9].
- Customer settlement, real-time control, firm capacity offers to PJM, or microgrid engineering design [Q7, Q8].
- Adoption forecasts (scenarios are "what if" [Q6]).
- **Wider resilience, in the first versions:** indoor temperatures in an outage, hub catchments, neighborhood need. The library reports load, not survivable conditions, and OCHRE is not ready for DC homes [Q2]. Only a metered site is served (7.3).

## 2. Architecture

```
Sources → registry → stock → MEASURED LAYER ─┐
                      └→ calibrated synthetic ┴→ shared tables → GRID | VPP | MICROGRID | BILLS | TARGETING
```

Tools share tables, not code. Each names its own base load:

| Tool | Base load |
|---|---|
| Grid, city | Class curve. Substation or feeder load replaces it on arrival |
| VPP | Published flexibility runs, compared with the class curve |
| Microgrid | The site's own meter or bills |
| Bills, filing-grade | Filed usage levels; no building load |
| Bills, illustrative | Weighted library homes |
| Planning, targeting | Measured buildings plus calibrated synthetic |

**Stack:** a laptop; cloud only for custom simulation, capped at $500 a round (J) [Q13]. Parquet, Python, DuckDB, GeoPandas, SciPy, scikit-learn, Snakemake, pytest, Quarto. Pin `nlr-pysam` 8.0.0, REopt.jl 1.1.0 with HiGHS, OpenDSSDirect.py 0.9.4 [Q2]. REopt.jl is untried here.

### 2.1 Design principle: measured data has two roles

Set by the principal. Large-building energy and grid load (1) **calibrate** the synthetic model and (2) **replace** synthetic data wherever a measurement exists. Synthetic profiles fill only the rest.

**Order of precedence.** Use the first source available.

| Quantity | First | Second | Third | Last |
|---|---|---|---|---|
| Annual energy, building | Its screened benchmarking record | Its record from another year, weather-adjusted | Size regression × floor area (under 25,000 sq ft, see 2.2) | Library intensity |
| Monthly energy, building | Its measured months | Gaps filled by its own weather fit (5.4) | Annual × the type's fitted base, heating and cooling | Library months |
| Hourly shape, building | Owner's interval meter | Library shape scaled to measured months | Library shape scaled to regression | Library shape |
| Hourly shape, group | Feeder or substation load | Class curve (city only) | Sum of buildings | – |
| Peak, group | Feeder or substation load | Class curve (city only) | Sum of building *hours*, with range; never added peaks | – |
| Homes, energy | Benchmarked apartment buildings, whole building (2.3) | Residential sales, solar added back, ÷ billed units (5.1) | – | Library |

### 2.2 Carrying calibration to unmeasured buildings

1. For each measured building and fuel, fit base, heating and cooling (5.4).
2. Regress log energy intensity on type, log floor area, type × log area, vintage and fuel, with a penalty (ridge). Use no location input. Correct the back-transform by type so that measured energy is recovered. Predict total intensity; split it by month and by base, heating and cooling with the type's average shares.
3. **Handle size.** Large-building averages overstate buildings of 10,000–50,000 sq ft by 21%; a regression with size errs by −2% (E [M5]). Between 25,000 and 50,000 sq ft use the regression.
4. **Below 25,000 sq ft use the middle value of the three: regression, type average and library. Print all three as the range, and flag U.** An unchecked trial put the regression 29–37% low there when trained on 50,000+ sq ft (RT3; about 100 unusual buildings).
5. Pool types with fewer than 15 measured buildings (J).
6. Apply the type-average shares of base, heating and cooling to the library shape.
7. Assessor floor area raises the typical single-building miss from a quarter to a third [M5]. Run both where both exist.

**Expected error, zip-code-sized area:** section 8, before floor-area error and for benchmarked types only. Federal buildings, houses and buildings under 25,000 sq ft have no accuracy evidence [M5].

### 2.3 No double counting

For each class, fuel and month (homes and non-residential as one sum for now, see Apartments): `control total = Σ measured + Σ synthetic (unmeasured only) + residual`.

- Every building carries one ID and one source per quantity. When a measurement arrives, its synthetic record is **deleted**, not adjusted.
- Non-residential: subtract measured energy from the control total *first*, then weight and calibrate the library to the remainder. Homes: fit on the whole class, because the share of benchmarked apartments billed there is unknown.
- Bring both sides to one weather year first.
- A campus parent record replaces its children, never adds to them.
- **Apartments.** Compute homes in two groups. (a) Benchmarked apartment buildings: measured energy, whole building. (b) All other dwellings: assessor dwellings minus dwellings in (a), times library use per dwelling *for their housing type*, times the home factors in 5.3. In 1A, an unbenchmarked apartment building of 25,000 sq ft or more uses the regression and its dwellings leave (b). All other dwellings stay in (b). Until Pepco gives a class split, reconcile homes and non-residential as **one sum**; report sectors by building use, not billing class.
- Measured grid load *replaces* the sum of buildings, which then only divide it up.

**Tests.** (1) No building ID or tax lot appears in both the measured and synthetic layers. (2) Every benchmarking record is joined to an assessor record or listed by hand; unjoined records hold under 2% of benchmarked kWh (J). (3) With the residual *excluded*, replacing one synthetic building changes the total by exactly the measured minus the synthetic value.

### 2.4 Hold-out rule

Data used to calibrate or replace is never also the test. The locked set is recorded *before any fit* and opened once.

| Measured data | Calibrates | Locked for testing |
|---|---|---|
| Benchmarking | 2022–2024 | **Time:** all 2025 records. **Place:** each zip code is predicted with its own buildings left out of the fit. |
| Class curve | 2022, 2023, 2025; 2026 to November | **Time:** winter 2026–27 and summer 2027 |
| Feeder load, if supplied | All feeder groups except the one being scored | **Place:** each group in turn. **Time:** one winter and one summer month everywhere |
| Pepco filings | Customers, kWh, blocks | Billed kW and load factors |
| **[Atlas]** Substation summer peaks | None; peaks to 2025 are already seen | **Time:** summer 2026 (G10) |

**Already spent.** The trials ("Trial record" in `synthesis/response-to-challenges.md`) used 2022–2024 benchmarking and the class curve to February 2026. They are *not* passes. The 2025 records were counted, not analyzed.

**One look per year.** G1–G3 and targeting use 2025 records, opened once, in 1A. If a gate fails, the model may be revised, but it cannot be passed again until 2026 records are published. Set all J thresholds before opening.

**G4 runs later, in 1B, after those records are opened.** Keep the 1A fit made on 2022–2024 only; it is G4's rival. Matching, its allowance and its thresholds are fixed before scoring and use no 2025 record. Label G4 "place test only". If this cannot be shown, use 2026 records.

After results are recorded, refit on everything and release. Measured records, *including* locked ones, then replace synthetic ones. The recorded error describes unmeasured buildings only. Next year's data replaces an opened set.

**Provenance.** Every output record carries, separately for annual, monthly, hourly and peak: **M** measured, **C** calibrated synthetic, or **U** uncalibrated synthetic. A benchmarked office is M for energy, C for hours. Totals print kWh shares.

## 3. Inputs

### 3.1 Library

| Source | Use | Access and cautions |
|---|---|---|
| ResStock 2025.1 | Homes | OEDI data lake, `2025/resstock_amy2018_release_1`. DC: 1,259 homes, 319,665 dwellings, 2.94 TWh [Q2], of which 31,738 dwellings are vacant (RT2) |
| ComStock 2025.3 (DC default, J) | Commercial shapes | Same data lake. DC: 1,662 unique models [Q4]; 6.16 TWh (first review's figure, rerun). Release 2026.1 (6.86 TWh) likely overstates school heating and cooling [Q2, Q13] |

- Never use the library's bill columns [Q2]. Use *total* columns, not net of solar.
- A ComStock weight counts **buildings**, not floor area [M4].
- Accept an upgrade only if its *metadata* lists the sample: the heat pump folder holds 1,259 files, but 797 homes changed [Q13].
- Keep 15-minute totals plus heating, cooling and water heating; keep other end uses hourly [Q13].

### 3.2 DC sources

| Source | Fills | Access and cautions |
|---|---|---|
| Assessor tables (CAMA), tax extract | Use, area, vintage; heating type for homes only | `maps2.dcgis.dc.gov`, `Property_and_Land_WebMercator` layers 23–25, 53. Commercial area is zero in 7% of records [Q3] |
| Unique Building Identifier layer | Joins | `Facility_and_Structure_WebMercator` layer 17. Exact match: 96% of residential, 57% of commercial records, no condominium units [Q3] |
| Residential Units layer | Dwelling counts (5.1, step 3) | [DC Open Data](https://opendata.dc.gov/maps/c3c0ae91dca54c5d9ce56962fa0dd645_68) [Q3] |
| Energy benchmarking | Monthly electricity (about 2,600 buildings) and gas (about 2,100), from 2018; owner of record | `Environment_Energy_WebMercator` layer 45. Self-reported [Q3] |
| GSA, campus, hospital, affordable housing, District layers | Institutional and critical sites | DC Open Data [Q3] |
| EIA-861M; EIA gas `N3010DC2`, `N3020DC2` | Monthly sales and customers | [Q5]; gas files opened and rerun (N) |
| EIA small-scale solar estimates and net metering files | Monthly on-site solar by sector | Links in [Gap], S6 and S7. For homes in 2025 count 74% as on site (RV4, reproduced); the rest is virtual |
| Pepco class curves and profiles | Hourly base and test | `supplierrt.pepcoholdings.com`. **Keep raw data out of the repository.** Terms unread [Q5a]. **[Atlas]** Homes with and without electric space heating have separate hourly profiles (`RDSH`, `RDNS`); compare them for 5.3(5) and 7.1(2). Assignment may follow an old rate code |
| **[Atlas]** Substation series | Substation layer and G10 (7.1) | Public: `data/pepco-public/atlas/substation_long.csv`, customers and summer peaks 2009–2025 (A) and ten-year forecasts for one-in-ten heat (C). `substation_table.csv` adds map columns and is local only. **Use customers as shares, scaled to the class total**: residential counts run 4–7% below Schedule R, commercial 7% above in 2025. Do not read ward growth from them; whole stations move. **Map-derived peaks (C):** ±15% for 13 kV (judgment; 18 of 21 within it), total 3–4% high on usable substations (RV5). Do not use Naval Research Lab, Champlain, Mt. Vernon, Harvard, or the Northwest and Benning East 4 kV networks. Single-feeder peaks are not usable |
| **[Atlas]** Feeder-to-substation and ward tables | `grid_node` | Public: `feeder_table_filings_only.csv`, no map values. `feeder_table.csv` and `ward_summary.csv` use the map and are local only. The map holds 670 of 772 active feeders; most of the other 102 are 4 kV. At least 26 "active" entries sit at substations with no 2025 load |
| **[Atlas]** Schedule R use blocks, 2021–2022 | Bounds the bill spread (7.4); does not show it | `data/pepco-public/B/billing_determinants_blocks_rad_2021_2022.csv`: whole class, two totals a month (first 400 kWh, and above). Blocks are not split by discount status |
| Pepco rate case FC1176: tariff; Exhibits E-11, E-12, E-13; **K-1, Tables 10.1a–b** | Rates, ladder; feeder peak hours; 2017–2021 class charts; load factors; **customers and kWh by schedule, 2017–2026** | Same filing as [Q10, S6]. Actual to September 2022, forecast after; later sales forecasts run 7–12% above EIA, so do not use them [Gap]. E-11: FC1176-368 pp. 977–978; 2019–2020; all feeders together, no names, no kW; **not yet extracted** |
| FC1176 compliance filing, Attachment D | Determinants and proof of revenue (7.4) | FC1176-2024-E-397 [M10, S2] |
| Older supply and rider rates | Filed *total* bills | FC1176 compliance filing, Attachment F, p. 1 [Q10, S2] lists each rate's effective date, 2000–2023; pull those tariff sheets |
| Current supply FC1017-2026-E-1116; Washington Gas FC1180-2025-G-258 | Current total bills; gas rates | Untested [Q10] |
| PSC renewable system list | Existing solar | 312.7 MW, less 72.7 MW community solar and thermal systems [Q6] |
| Weather | Fits, shapes, heat pumps, microgrid | Daily: NOAA station USW00013743, free download [M11]. Hourly temperature and sunlight, 2018 only: OEDI, `2025/resstock_amy2018_release_1/weather/state=DC/G1100010_2018.csv`. Other years to 27 August 2025: NOAA hourly records, `noaa-isd-pds.s3.amazonaws.com/data/{year}/724050-13743-{year}.gz` (opened in review 4; the 2025 file stops on that date). After that: the daily minimum and maximum with 2018's average daily shape. **Hourly sunlight for other years has no registered source** |
| Census vehicles-available and heating-fuel tables | Vehicle ownership; fuel margins | Host blocked here |
| DOE LEAD | Modelled energy burden by tract (7.5) | [Q10, S19]. Averages, not bills |
| Cambium, eGRID, AVERT | Emissions | Store local copies [Q11] |

**What is public [Atlas].** Pepco's map and hourly-page reuse terms are **unread**. By the principal's decision the atlas and survey text stay public, map-derived figures included. `.gitignore` holds back:
- raw map extracts (`C/map-derived/`) and the customers-by-zip file from the outage map (`E/`);
- five atlas tables: `feeder_table`, `substation_table`, `place_table_long`, `ward_summary`, `reconciliation_2025`;
- four `B2/` tables with account-level or single-customer values: three on large customers in 2016, one on master-metered accounts.

Raw supplier-site data are never stored here; figures worked out from them are public (Q5a; 5.2(7); `E/dc_share_of_pepco_zone_by_year.csv`). Repository history is left as it is.

### 3.3 Any other US community

- **City sales:** DC reports as a state; elsewhere, utility totals by class, or per-building results only.
- **Large-building energy:** monthly since 2018. Elsewhere, annual disclosure (2.1–2.4 work annually); with none, everything is flagged U.
- **Hourly check:** Pepco's page. Elsewhere, posted utility class profiles, or no hourly claims.
- **ComStock weights:** DC is unaffected; 2025 releases overstate 27 states [M4].

Keep ODbL-licensed layers separable [Q3].

## 4. Data model

Units sit in field names. Timestamps are interval-ending, local standard time, with offset.

| Table | Key | Main fields |
|---|---|---|
| `source` | source_id, snapshot_date | URL, checksum, licence, confidentiality class |
| `geography` | area_id, version | type, boundary, member tracts |
| `parcel`, `building`, `building_parcel` | own IDs; UBID, tax lot | use, area_sqft, year_built, tract, fuels (including district heat), units; source per field |
| `unit_count` | geography, definition, year | dwellings, vacant, master_metered, billed_customers |
| `measured` | building or node, quantity, fuel, period | value, screen result |
| `source_choice` | building or group, quantity, run_id | chosen source, **provenance M/C/U**, extrapolated |
| `lock` | set_id, member | seed, date drawn, date opened |
| `building_fit`, `transfer_model` | building_id, fuel; run_id, fuel, component | base, slopes, balance points; coefficients |
| `weather` | station, year, hour | temperature, irradiance |
| `profile`, `load` | release, sample_id, state_id (+ timestamp) | traits, weight, weather station, upgrade_applies; kWh by end use and fuel |
| `control_total` | geography, class, fuel, month, source_id | value; actual, forecast or weather-adjusted |
| `class_curve` | utility, class, timestamp, **weather_case, solar_basis** | kWh, quality flag (restricted store) |
| `factor` | run_id, class, **fuel**, end use, month | value, at_limit |
| `residual` | run_id, class, fuel, timestamp | kWh, method |
| `state`, `scenario_share` | state_id; scenario, year, segment, area | package, method, cost; share |
| `cop_curve` | equipment, temperature | COP, capacity |
| `grid_node`, `grid_assignment` | node_id, date | parent, rating, radial or network; confidence |
| `tariff`, `class_determinant` | schedule, version | charges, dates, legal status; customers, kWh by block |
| `emission_factor` | region, year, hour, component | value, source |
| `result`, `run` | run_id, use, area, metric, **scenario, year, weather_case** | low, mid, high, effective sample, shares M/C/U, label; version, seed, tests |

Detailed when their version starts: `weight` (1B: run, draw, area, profile, donor area); `account_group` (discount and supplier status), `device`, `overlay`, `growth`, `program_rule`, `enrollment`, `event`, `avoided_cost`, `site`, `critical_load`, `outage` (v2).

## 5. Processing steps

### 5.1 Stock and unit count (first)

1. Snapshot and check each source.
2. Join by tax lot; then lot history; then address; then nearest footprint. Record the method. Remove structures under 40 m².
3. Set dwelling units from condominium records, then commercial-table units, then address units.
4. Choose floor area by preferring the source that agrees with footprint × stories. Never drop a building for area mismatch [Q3].
5. Date the stock end-2025. **[Atlas]** Hold flats behind master meters at Pepco's 51,736. Never count electric homes from Schedule AE, closed since 2018.
6. Map assessor use codes to benchmarking property types in a table reviewed by hand; list unmapped codes and their floor area.

**2018 [Gap].** The library is 350 GWh (13.5%) above EIA: 2.6% *fewer* homes than Pepco billed, but **16% more per home** (22% on Pepco's filed sales). **The gap is energy per home, not a count.** Parts, bounds and sampling error (±65 GWh, one standard error) are in [Gap].

**2025.** Billed units are about 376,500, 18% above the library. The factor depends on the count (2018 weather, 2022–2025 sales):

| What is scaled | Multiply library by |
|---|---|
| Library total, on its own 319,665 dwellings | **0.90** |
| Each home, after raising the count to 376,497 | **0.76** |

Using 0.76 without raising the count puts the total about 15% too low. **With on-site solar added back, the per-home factor is about 0.80 (2023–2025 pooled) to 0.83 (2025 alone); 2018 gives 0.87** (RV4, reproduced; rests on EIA's solar estimate). Part of both cuts is rooftop solar (up to about 475 kWh per home since 2018), not library error. By month the per-home factor runs 0.67 to 0.80 (N), so the gap is in everyday use as well as heating.

**Order of work**
1. **Settle the count.** Take dwellings from the assessor, not library weights; expect about 372,000–376,000 in 2025.
2. **Add solar back** to sales (5.3). Otherwise a solar correction wrongly shrinks use at night and in winter.
3. **Then scale use per home.** Recompute the factor: 0.90 and 0.76 still contain solar. Never apply 0.76 after adding solar back.

**Unknown:** see Rec 3; the main one is whether vacant homes hold accounts.

| Test | Pass mark | A wrong model |
|---|---|---|
| Commercial floor area joined to a building | ≥ 90% (J) | Exact joins alone: 57% of records [Q3] |
| Stock dwellings against billed units, 2025 | Within 5% of billed units, or between billed units and billed units plus 11%, the library's vacancy (J). The wider band closes once Pepco says whether vacant homes keep accounts | Raw library count fails (−15%) |

**If it fails:** publish both counts; give results per dwelling only.

### 5.2 Prepare the class curves

1. Convert prevailing clock time to standard time. Flag the lost autumn hour.
2. **Years.** Use 2022, 2023, 2025 and 2026. Leave out 2024 unless repaired, 2021 non-residential, and 2022 *profiles* [Q5a].
3. **Solar.** The curve is net of customer solar [Q5a]. Build existing output hour by hour (PySAM, dated capacities) and add it back for temperature fits and any comparison with the library. *Open:* this needs hourly sunlight for the curve years, which has no registered source (3.2). Until a sunlight source is registered, fit the *net* curve, as the trial did, and say so. Future load subtracts only *new* solar from the net curve.
4. **Missing load, then losses.** The page holds 97% of EIA's 2025 sales and 93% in 2021 [DE Check]. Scale each class to EIA annual sales and print the ratio. This assumes that the missing load has the same shape (untested). The page probably excludes losses [Q5a]. **[Atlas]** Use one set, the 2017 study (energy, then peak):
   - to the feeder head: about 1.022 and 1.031 (secondary customers);
   - to the transmission boundary: secondary 1.0336 and 1.0467; primary 1.0183 and 1.0327.

   It covers DC and Maryland, technical losses only. Sensitivity: the July 2026 filing, homes and small commercial 1.061 and 1.069, large 1.034 and 1.039; approval not found. The peak factor closes at most about a third of the gap to Brattle's 2024 peak (RV5 rerun: 29–32%), so compare *growth*, not level.
5. Fit two daily models per class, as in `analysis/synthesis-3/s5_curve_peak.py`: daily peak and daily energy, on heating and cooling degrees, the previous day's temperature, weekend and season, per customer, on the net curve for now. Shape hours from the average profile of the same day type and temperature band. An hour-by-hour model may replace this only after it passes G5. The lag is of *temperature*, never of load.
6. Predict 2018 weather, so library and curve share a year. Classes that have not passed G5 are labelled "trial only", and the 5.4(8) residual is not computed for them.
7. **[Atlas] Zone load** (EIA-930, hourly). DC is 37% (±1) of Pepco-zone energy and 33% (±2) of its peak; the 33% assumes that load missing from the class series has the same shape as the rest. Never scale hours by one fixed share: it puts DC's yearly peak 10–18% too high.

**How cold is the evidence?** 2018 reached 8°F (RT2). The page holds a 9°F day (24 December 2022) and a 10°F day (24 January 2026) (N), leaving 2018 about 1°F beyond the data. A 6°F case extrapolates: label it. Fitted without days under 15°F, the city peak on ten such days was missed by +4% on average, from −6% to +17% (N).

**Colder cross-check.** Exhibit E-12 charts 2018 for Schedule R: about 550 MW in winter and 560 MW in summer, read by eye, probably without master-metered apartments. At equal annual energy the raw library is 12% high in winter and 5% low in summer on the single highest day, 2% high and 9% low on the top ten days (RT3 script; RV4, reproduced). Advisory only: the chart shows undated hourly maxima.

### 5.3 Reconcile electricity and gas

1. **Control total. [Atlas]** *The fitting target* is monthly EIA-861M sales plus estimated on-site solar, because EIA sales are net of customer solar and the library is not. Regress monthly sales on days and degree days with a half-month billing lag; evaluate at 2018 weather. For homes expect about 2.6 TWh before solar and 2.8 to 2.9 after (RV5). Subtract solar again in results. *Check figure, not the target:* 2025 as billed, 10.2 TWh, homes 2,488 GWh with master-metered. Do not use the market report's 9.1. Pepco said in 2011 that it mainly omits customers billed separately by their supplier; that this still explains the gap is likely, not confirmed. Subtract measured buildings (2.3) *for non-residential only*. For homes, fit on the whole class (2.3).
2. Library weights set **counts only**. Reweighting for energy, within limits, missed the worst month by 8.8–9.5% [M7].
3. Fit factors by class, fuel, month and *base, heating and cooling*, each within 0.5–2.0 (limits E, NREL precedent [M7]). Set home factors on use per billed unit (5.1). **Fit two: Schedule R and master-metered.** In 2025 they used about 6,910 and 4,670 kWh a home (RV5; the second includes an atlas assumption of 30 kWh a month). If the factors differ by more than the sampling error, keep both. Compare apartment shape with `B2/residential_and_mma_kwh_by_hour_2014_2016.csv`, shape only. The closing check on sales is one sum (2.3). Homes need a base factor: heating and cooling cuts cannot absorb the gap in 5.1. Precedents conflict on correcting other end uses [M7]; print both ways.
4. A **negative** residual means the model is too high: fix it [M7].
5. **Heating mix.** ResStock's 44% electric share [Q3] and Brattle's 41% are not independent: Brattle drew on ResStock. **No test method is written yet. Always run both mixes (41% and 44% electric, plus the count-weighted assessor mix) and print the range.** **[Atlas]** Add a low case of 28%: the all-electric share of individually billed homes in 2017, before that schedule closed. It is a floor; do not use later counts. *Check, not a gate:* compare the modelled electric-minus-other winter peak with Pepco's 2014 load research (3.25 against 1.54 kW per customer, 7 January; `B/load_research_2014_residential_apartments.csv`) and with `RDSH` less `RDNS`. The groups also differ in size and type.
6. **Gas.** Library gas is 0.71 of EIA sales for homes and **0.35 for commercial** (rerun, N). The 0.71 compares 2018 homes with 2018 sales. **Do not use 1 ÷ 0.71 = 1.41 as the homes' gas factor.** First set the 2025 count of gas-heated homes, then fit against 2022–2025 gas sales at 2018 weather. If gas homes grew like all homes, it is about 1.15 (RV4, reproduced). It sizes every home heat pump result. Commercial would need a factor of about 2.9, beyond the 2.0 limit. So do not scale commercial gas. Set it from benchmarked gas through 2.2, report the rest as "unexplained gas", and claim savings only for the modelled part.
7. **District heat** is a separate fuel. It serves about 20% of ComStock's DC floor area (RT2), yet only 12 benchmarking records report steam or hot water in 2024 (N). "No gas" never means "electric". Check GSA and campus buildings by hand. Run two cases: electrify the building, or the plant.

**Bookkeeping, not proof**: totals match because they are fitted.

### 5.4 Large, commercial and institutional buildings

1. **Screen** benchmarking: zeros, extreme intensity, incomplete status, parent records.
2. **Fit** `monthly use = base + heat slope × HDD(T₁) + cool slope × CDD(T₂)`, on at least two years including a cold winter.
3. Measured buildings keep their own level: 10% of them use half the benchmarked electricity [M5].
4. Unmeasured buildings: 2.2.
5. **Shape and weather.** Peaks may use only models simulated on Washington National weather, at least seven per cell (NREL's weighting floor [M7], unproven for peaks). Only **8 of 93** cells qualify, holding 77% of floor area (RT2): large offices (three fuels), large hotels (two), medium offices (two), small electric offices. Other types get no peak.
6. **Campuses, worship, laboratories:** benchmarked level, nearest type's shape, flagged "borrowed shape". Without benchmarking, leave them in the residual.
7. **Apartments:** two groups (2.3). The regression from 2.2 is G4's rival and fallback. It includes common areas, which neither library does [Q4].
8. **Residual by hour:** class curve (solar added back) minus modelled load, with non-qualifying cells carried as flat monthly energy so that other cities' weather does not enter. It is a diagnostic inside the measured city curve, never for neighborhoods, sites or bills. In scenarios hold it constant, and also grow it with its class.

**Blind spot, to print:** the 55% of non-residential electricity with no building-level evidence (Rec 2).

### 5.5 Match and weight homes (version 1B only)

**Key (J, informed by [Q4]):** type (4) × heating (electric, fuel) × area (under 750, 750–1,249, 1,250–1,999, 2,000+ sq ft) × vintage (before 1950, 1950–1979, 1980 on), used as margins, not cells [M7]. Without vintage one group's peak was 22% too high [Q4].

1. Build target margins by neighborhood. Unknown fuel: use census probabilities.
2. Take all DC homes as donors, base weight `d`. Minimize `Σ [w ln(w/d) − w + d]` subject to the margins and `0.2 ≤ w/d ≤ 5` (J). `w = d · min(5, max(0.2, exp(x·λ)))`; re-solve `λ` after each clip [M7].
3. If it does not solve, or the effective sample is under 100, relax in order: merge area bands; add Maryland and Virginia homes on nearby weather stations; merge neighborhoods. Never drop type, heating or vintage.
4. Bootstrap donors 50 times.
5. Tilt neighborhoods to the city total: run once, on artificial groups with one control [M7]; **untried with limits or several controls**. Test it on the hand-made city first.

**What cannot be reached.** At 25% borrowed weight, DC's 307 attached homes give an effective sample of at most about 546, and its 210 pre-1950 rowhouses about 373 (RT2). Rowhouse areas **cannot** reach NREL's 1,000 for peaks [Q2]. For annual results the floor is 100 (J), always printed.

### 5.6 Scenario engine

`Load = Σ states (units × state load) + residual + overlays + growth`. Mix states by share; **never add separate measure savings** [Q6].

| State | Homes | Commercial and institutional |
|---|---|---|
| Published (1B) | Ducted heat pump (797 of 1,259 homes); heat pump water heater (1,256) [Q13] | ComStock heat pump package, upgrade 55: 1,393 of 1,662 DC models, 78% of floor area (RT2). Upgrade 55 also replaces lighting with LEDs. Take its heating, cooling and fan end uses only; keep baseline lighting. Report the lighting saving as a separate measure |
| **Calculated** | All homes in 1A; the uncovered in 1B | Any building with gas or district heat |

**Calculated heat pump [M2, M6, M11]**
1. Useful heat = gas heating × existing efficiency, or resistance kWh, by hour.
2. Output = the lesser of need and capacity at that temperature. kWh = output ÷ COP(temperature), plus backup, plus fans.
3. Compute by type, *then* average; averaging first understates backup [M11].
4. Home equipment cases: cold-climate sized to heat; standard with resistance backup; hybrid; with envelope [M11].
5. **Commercial equipment.** Rooftop units: heating COP by temperature from paired ComStock baseline and upgrade-55 runs, using the *heating* end use only. Boilers: the same from upgrade 15, "HP Boiler, Electric Backup" (403 DC models; annual COP about 2.5, reviewer's unchecked figure). District plants: borrow the boiler curve, flagged "borrowed"; run 2.0 and 3.0 as the range.
6. **Field penalty.** A 17–30% COP cut (J) [M11] raises compressor kWh by 20–43%. Apply it as a sensitivity to published *and* calculated states alike. **Turn it off for the test.**

**Inputs to register before coding:** existing gas efficiency (0.80, J); capacity and COP by temperature from [M11]; size to the 2018 design-day need. Brattle's commercial shares (26% gas, 29% resistance, 22% heat pump) leave 23% unassigned: carry it as "other", do not spread it.

A new heat pump takes the *gas* heating factor if it replaces gas, the electric one if it replaces resistance [M7]. Rerun with factors at 1.

**Overlays (v2):** rooftop solar (PySAM; **[Atlas]** check against about 960 kWh per kW DC (2022, community solar only; possibly low) to 1,066 for working systems. No rooftop figure is public); home vehicles (ResStock runs diluted by census ownership [Q6]; three charging cases [M11]); storage.

**Adoption and growth.** Stock turnover with stated low, middle and high sales shares; DC's replacement cap is unknown [Q6]. Below 90% adoption, cluster by housing type and tenure; near 90%, an even spread is acceptable [M2, M6]. List new buildings separately.

### 5.7 From buildings to billed customers (v2)

Not needed for v0 or 1A. The steps and pass marks are in the Appendix.

## 6. Acceptance gates

The model must beat a naive rival on locked data. Trials on data already seen show that a gate can be passed and failed; they are not passes (trial record).

| Gate | Test and rival | Unlocks; if it fails |
|---|---|---|
| **G1 Place and time** | 2025 zip-code totals by fuel, annual and monthly, from a fit on earlier years without that zip. Mean absolute error below *each* of: citywide average, type average, unweighted library. The 90% bootstrap interval of each gain excludes zero. Also require a mean absolute error of 10% or less, annual (J). Electricity and gas pass or fail separately; a fuel that fails is reported for benchmarked buildings only | Neighborhood annual and monthly energy, benchmarked types. Fail: reporting buildings only |
| **G2 Size** | Train at 50,000+ sq ft. Score 25,000–50,000 sq ft on 2025 records (about 707 usable). Bias within 10% (J). **The 10,000–25,000 band has only 17 usable 2025 records, against 92 in 2024 (RV4, reproduced, counts only): too few to test. It stays flagged U.** If a later year has at least 50, score the method actually used there, the middle value of the three | 25,000–50,000 sq ft only. Fail: flag U |
| **G3 Next year** | Median building's monthly error below reusing last year's bills. Score every building with usable 2022–2024 and 2025 records, each predicted from its own 2022–2024 fit. The 90% bootstrap interval of the gain excludes zero | Weather adjustment. Fail: use last year's bills |
| **G4 Matched apartments** | On 2025 records, with left-out zips: matched homes, after one common-area allowance fitted on other zips and *not below zero*, must beat **the size regression** (trial 8.8%), not only the averages. The rules in 2.4 apply: "place test only" | Matched apartments (1B). Fail: withdraw matching; keep regression |
| **G5 Class-curve weather** | Top-10-day peak in the locked seasons, at equal energy. Beat copying the last year; within 10%, and not more than 5% low (J) | Weather-shifted city curves, by class and season. Print the trial bias (trial record, G5) beside every city peak. Fail: keep the observed 2025 curve and move the change to 2025 weather (7.1). Until the locked seasons arrive, label results "trial only" |
| **G6 City home shape** | **Not a gate until the locked seasons.** Then, for the same season and weather: winter top-10-day peak within 10%, summer within 10% (J), and closer than the unweighted library. Until then report the comparison and label home hours "trial only" | City home hours by end use. Fail: use the unweighted library, labelled U |
| **G7 Heat pump** | On the 797 homes with both, penalty off: group winter peak within 15% (J) and closer than a constant COP of 3.0 | Calculated home states. Fail: annual change only |
| **G7c Commercial heat pump** | Split by *building*: the same 403 boiler models appear in both upgrades (RV4, reproduced). Fit the COP curve on half of the upgrade-15 and upgrade-55 models and predict the other half, penalty off. Added heating peak within 15% (J) and closer than a constant COP of 3.0 | Commercial calculated states. Fail: annual change only |
| **G8 Feeder groups [Atlas]** | **Future gate; needs data request 1.** Eight frozen groups of eight or more radial feeders: Benning, Alabama Avenue, Fort Slocum, Van Ness, 12th & Irving, Florida Avenue, Little Falls, Southwest. Each is left out in turn, plus held-back months. Every group's yearly peak within 15% (J). Median miss below (a) the class curve scaled by customers and (b) the substation's peak **from the year before**, shared by customers. Hours are reported, not released. Pepco's own map sums miss by −1.5% (Fort Slocum) and **+23%** (Alabama Avenue), the two groups that can be compared; that does not test the model | Nothing until passed; then a yearly peak with a range, **if the principal approves** |
| **G9 Arithmetic** | Zero-change scenario returns the base; units in = units out; tests in 2.3; filed bills to the cent (7.4) | Every release |
| **G10 Substation peaks [Atlas]** | **Trial on 2025; the gate is the summer 2026 peaks, not yet seen, due April 2027.** Predict each active 13 kV substation's peak by 7.1(5), seeing no past peak. Median miss below *each* rival tabled below, refitted on the scored year and list, each substation left out in turn. The 90% bootstrap interval of each gain excludes zero. Print the mean miss, last year's peak and Pepco's map beside it. Leave out substations with a load transfer that year, named from filings before scoring. Freeze list and method first | Modelled substation peaks. Fail: use the published peak |

**G10's rivals on 2025 peaks (RV5): median miss (mean).** Guides only; the bars that count are recomputed at scoring.

| Rule | All 23 | Without Harvard and Naval Research Lab |
|---|---|---|
| Average peak | 36% (72%) | 24% (56%) |
| Customers by class, with a constant | 28% (57%) | 23% (42%) |
| Transformer capacity (FERC 2020, not firm ratings) × one factor | 19% (32%) | 18% (26%) |
| Number of 13 kV feeders (needs Pepco's map; some entries may be stale) × one factor | **8% (22%)** | **9% (16%)** |

Last year's peak misses by 4%; Pepco's map by 11% (on 21).

**Withdraw matching** if G4 fails (G6 joins this rule when the locked seasons arrive), if the stock-dwelling test (5.1) fails, or if home factors sit at a limit in three or more months (J). What remains is v1A, filed bills and metered sites.

**No gate releases neighborhood hours.** Nothing public tests them, so neighborhood kW is withheld. At most it leaves as "unvalidated, with stated range", never for equipment decisions. **[Atlas] What would validate it:** Pepco's hourly load, run through G8.

**Two reports that are not gates** (reasons in the trial record): city annual sales and the 2018 back-cast. As the control total, use the better by class of weather-adjusted repetition and degree-day regression.

**Measures.** Report by season: monthly error, top-10-day peak, peak hour, daily minimum [Q5]. Exhibit E-11's feeder peak hours (all feeders together; not yet extracted) test *timing* only.

**Cross-check [M5a].** Fit each class curve as a mix of library type shapes, over full years with one held out.

## 7. Use modules

### 7.1 Grid impact

`Future(h) = [Base(h) − replaced electric heat(h)] × growth + new load(h) − new solar(h) ± flexibility(h)`

1. **Base:** 2025 class curve, net of existing solar; or substation and feeder-group load on arrival.
2. **Existing electric heat:** estimate twice, from equipment counts and from the temperature fit; report the gap [M6].
3. **Weather:** one weather year for base and change. Winter cases at 16, 13, 10 and 6°F. These need a shifted base, so they are "trial only" until G5 passes. 6°F is the checker's one-in-ten estimate [M11] and extrapolates. **If G5 has not passed for a class, keep the observed 2025 curve as the base and move the *change* to 2025 weather:** for each library type, tabulate 2018 useful heat by hour of day and 5°F band of daily mean temperature, then read it for each 2025 hour. Never add a 2018-weather change to a 2025 base.
4. **Substation layer [Atlas], in v1A.** Show each substation's measured summer peak and forecast against its map rating. Label it "normal rating, Pepco's own forecast": not firm capacity, not a neighborhood result. Rating tables stay local (3.2).
5. **Modelled substation peak (G10 only; untested).**
   - *Base.* For each summer hour of the scored year, share out the class curves: homes by residential customers, other classes by commercial customers, shares scaled to the class total. Using that year's curve avoids the library's 2018 weather. Stations of 4 kV fed at 13.8 kV already sit inside a 13 kV parent; count them once.
   - *Building detail, radial areas only.* Assign a benchmarked building to a substation when all feeder lines within 15 m lead to one (84% of radial buildings; needs the local map files). Its measured energy, on the class shape, replaces average commercial customers there; rescale to the class total. All others stay in the base.
   - *Peak.* Take the highest hour. Multiply by 1.031 (5.2(4)) and divide by a power factor of 0.95 (J) to get MVA.
   - *Limits.* No public record shows which substation serves a building, so the join's error is unknown. Six substations are all network and get no building detail: O Street, L Street, F Street, Ninth Street, 22nd Street, I Street. Commercial customers differ hugely in size (F Street: 26 customers, 38 MVA), so the base alone will probably fail. Request 4's building-to-substation table would fix this.
6. **On Pepco data:** group feeders that exchange load [Q9]. Assign downtown network buildings to a substation, never one feeder. Solar hosting capacity is not load headroom [Q9].

**Comparison, not a test:** Brattle's 2040 range, 3,040–3,210 MW [M11], includes vehicles and losses. Compare heating growth in v1 and totals only in v2, after losses.

### 7.2 VPP (v2)

`kW(h) = homes × eligible × enrolled × delivered × kW per device(h)`

1. **Homes** (library homes scaled to assessor counts by type; 1B not needed): ResStock upgrades 24–28 and 22–23, minus baseline, on event days only. Shed runs last **one hour**; claim nothing longer [Q13]. Flag the 34% of DC homes held at one temperature [M4].
2. **Water heaters, batteries:** borrowed per-device values, labelled [Q7]. **Commercial:** ComStock shed measures, on the *grid* peak, derated; the derating is open [Q7]. **[Atlas]** No measured load-control reduction or citywide home EV charging is public in DC. Use counts only: 26,362 load-control devices (third quarter of 2026; 28,337 at the end of 2023) in 23,354 homes; Pepco's 22.9 MW is assumed.
3. **Enrollment:** 5, 12.5 and 25% for heating control (Brattle's assumptions [Q7]). **[Atlas]** The current program sits at about 7% of Schedule R customers and is shrinking (RV5); print it beside the three levels.
4. **Payback:** 40% of cooling energy, 100% of heating, 118% of battery discharge [M8]. Fail an event design that makes a new peak.
5. **Rules file, in DC's order of use [Q7]:** local peak shaving, PJM demand response, then PJM aggregation. The rules to encode are in the Appendix.
6. **Dollars.** Report revenue at stated PJM prices only. **The societal and total resource tests are withdrawn** until three inputs are in hand: hourly avoided costs (the 2023 DC value-of-DER study behind the PSC guide [Q11]), program costs, and DC measure costs [Q11, unverified].

**Check:** within 5% (J) of the upgrade-26 averages of −0.94 kW (July) and −0.39 kW (January) for attached homes (C [Q7]: a quick look over all days, not event days). Below about 1,000 enrolled homes, add random draws [M8].

### 7.3 Microgrid (v2)

**City list (screen).** Must pass: one customer, one meter; monthly energy known. Tier A: serves a critical need (hospital, shelter, affordable housing, District facility) *and* roof solar at 40% of footprint (ComStock's convention [Q6]) covers at least 25% of annual use (J). Tier B: critical need only. Tier C: the rest. Name public-record owners.

**One site, in this order [M9]:**
1. **Legal and grid gate.** Several customers mean utility status and a certificate; a sale of power also triggers a public-interest finding [Q8]. **[Atlas]** First ask whether the site is on a network feeder, as most of downtown is. Ask Pepco about interconnection.
2. **Load.** Metered hourly data, or monthly bills with library shape (screening only). Name critical services by tier.
3. **Size** with REopt.jl, forcing survival through `min_resil_time_steps` [Q8]. It treats buildings as one point, which is optimistic.
4. **Test** from all 8,760 starting hours in **2018, and at least four further years once a sunlight source is registered**, plus a storm case with three days of low sun (J). Until then label "one weather year" and do not state a pass.
5. **Pass mark**, set by the owner; default (J): critical load served for **72 hours from at least 95% of starting hours in each season**. National hub guidance (USDN) plans for up to 72 hours [Q8]. If it fails, add failing starts and resize.
6. **Report** 24, 72 and 96 hours, with equipment failure, and with critical load 10 and 25% higher. Always show a generator-only case: in California diesel alone lasted 40 hours [M9].
7. **Value.** Recompute bills in PySAM. Report a break-even value with outage frequency; keep resilience out of net value. Ignore REopt's $1/kWh placeholder [M9].

**Test:** no battery, no solar **and no generator** gives zero survival; energy balances each hour within 0.1% (J). Stop at early feasibility: **a licensed engineer takes over.**

### 7.4 Bills

**Filing-grade.** Revenue requirement → class allocation → determinants → rates → proof of revenue → ladder [M10].

| Test | Must equal |
|---|---|
| Schedule R 2025 proof | $135,290,025, against target $135,280,756 (E [M10]) |
| Schedule R 2026 revenue | $152,002,093 (E [Q10]) |
| 2025 ladder at 614 kWh | $24.64 → $32.16 (E [M10]) |
| MGT LV, 400 kW × 400 hours | $11,606.59 (E [Q10]) |
| Filed *total* bill | To the cent, at the rates dated in Attachment F (untested) |

Never mix forecast and actual totals. Build riders as a dated layer, with both underground charges and three-period supply [Q10]. Keep a rollback case. **[Atlas]** Dated rates are in `atlas/tariff_table.csv`; add the monthly billing credit and missing riders, and mark 2025–26 provisional. The table alone gives $31.27 (winter) and $34.43 (summer) at 614 kWh in 2025, not the filed $32.16: net off the filed tax credit first [Q10]. Total bills cannot be tested for June 2017 to May 2018 or June 2019 to May 2020, where supply rates are missing. Until supply, riders and gas pass, title outputs "distribution charge change", never "bill impact".

**Illustrative (v2; needs 1B).** **[Atlas]** The 2021–2022 blocks **bound** the spread; they do not show it. Fit at least three curves (lognormal, gamma, and lognormal with 10% near-zero use) to customers and both blocks, by month, and print the range beside the bound. All three match January 2022 exactly, yet put 61%, 66% and 70% of homes above 400 kWh (RV5). The 2012 quartiles and 2018 bands are not usable for today's bills. Report median and share paying more, beside a bound **recomputed for the rate change in question** with the checker's method: filed customers and blocks held exact, usage 100–2,000 kWh, seasons within a factor of two. For homes leaving gas, credit the gas customer charge only if water heating and cooking also switch [M10].

**Cost-shift tests.** Class rate of return comes from filings. The Bill Alignment Test needs marginal costs, and tenant utility allowances need the housing authority's schedule: both are out until supplied.

**Without Pepco's table** we never claim how many customers win or lose.

### 7.5 Targeting, emissions and equity

**Targeting, large buildings (1A).** Rank reporting buildings by measured use above the size regression. **Gate:** The list is 100 buildings (J), fixed before opening. The list from 2022–2024 must hold more of 2025's excess kWh than *each* of: the same number of buildings with the highest total use; and with the highest use per sq ft for their type. The 90% bootstrap interval excludes zero. Excess is not savings. Untried. **Targeting, homes (1A):** tract table of housing type, vintage, heat type, tenure and modelled energy burden (LEAD). It shows where eligible homes are likely, not who would save. Untestable publicly: label U. No home addresses [Q11].

**Emissions** (never mix the first two rows in one total [Q11])

| Use | Factor |
|---|---|
| Inventory | Annual average, eGRID RFC East |
| Lasting load change | Long-run marginal, hourly (Cambium 2024 mid-case) |
| DC regulatory case | Cambium 95%-by-2050 case, by year |
| NOx, SO2 | AVERT |

**Test:** reproduce mid-case averages of 257 (average) and 289 (marginal) kg/MWh (E [Q11]). Never use the PSC workbook's 2025–2029 CO2 rates [Q11-workbook-verification].

## 8. Accuracy and uncertainty reporting

Every result prints low, middle, high, effective sample, shares M/C/U and one label: *measured*, *tested*, *fitted*, *borrowed*, *illustrative* or *unvalidated*. **Never add error sources into one number.**

| Use | What may be stated | Basis |
|---|---|---|
| Neighborhood annual energy, benchmarked types | 6% on average, about 15–18% in a bad case (ridge regression, zip codes left out of the fit). Checked figures for other models: Rec 2 | N; for areas with 50+ such buildings; smaller areas, 15–24% (RT3) |
| Neighborhood annual energy, houses | Fitted to the city only; no local error known | – |
| Neighborhood annual *change* | Range from heating mix, COP, floor area | J |
| City hourly | G5 and G6 results, by class and season | N |
| Neighborhood kW | None, or "unvalidated, with stated range" | – |

**Why this neighborhood size.** See Rec, Decision 5. DC's eight wards are too few to separate good models from naive ones (N): report them, but do not gate on them.

**Home peak, sampling error only, 95% of draws [Q4]:** 100 samples ±28%; 200, ±21%; 1,000, ±9%. M4's winter-only draw at 100 gave −18% to +35%.

**Commercial peak shape** was off by 5% to 56% by building type [Q5]; the table is in the trial record.

## 9. Build order

Principal's days, asserted (J); they could double.

| Version | Contents | May claim | Days | Exit |
|---|---|---|---|---|
| **v0** | Registry; tariff engine, filed ladder; locked sets drawn; class-curve cleaning | Class distribution bills at stated usage | 8–15 | Bills to the cent; G5 trial rerun. **Principal reviews** |
| **v1A (lite)** | Stock; measured layer; size regression; unweighted library shapes; gas and district heat; Brattle's published equipment shares; calculated heat pump; emissions; large-building targeting; **published substation peaks and forecasts (7.1(4))** | City planning by sector (building use); neighborhood annual energy; neighborhood change as an untested range; city hourly *heating* change on the class curve ("trial only" until G5 passes) | 10–15 | G1–G3, G7 (reads the published runs for the 797 homes only), G7c, 5.1; 7.5 targeting gate; G9. G10's 2025 trial is reported, not an exit. **Principal reviews: is 1B needed?** |
| **v1B (full)** | Matched homes; published states; end uses | Adds home hours by end use, housing-type savings; base for bill spread | 12–22 | G4, or fallback in writing; G6 when the locked seasons arrive |
| **v2** | VPP city screening, on library homes scaled to assessor counts by type (**does not need 1B**); vehicles, solar; site and city list; supply, riders, gas bills; illustrative bill spreads (**need 1B**) | One-hour VPP range; site feasibility; total bills at stated usage | 27–45 | Section 7 tests |
| **Pepco add-on** | **Hourly** feeder and substation base | Feeder-group yearly peak, if approved | 8–15 | G8 |
| **Later** | Custom packages; central apartment systems; outage temperatures | Fuller electrification and resilience | 15–30 | 100-model pilot matches the baseline within 5% (J) |

v0–v1A: 18–30 days. Through v2: 57–97. Through v2 without 1B: 45–75. Everything: 80–142. The substation layer was added to v1A without re-estimating its days.

**Coverage gaps by sector.** Federal: stock only, inside the city curve. Institutional: planning and targeting where buildings report, a v2 microgrid screen, no VPP or bills. Single-family: no microgrid. Apartments: VPP in-unit only; planning is partial.

**Controls on AI-written code [Q13].** Reference values and the lock table sit in a file agents cannot edit. Transcribe tariffs twice. A fresh agent reviews. Pin software and seeds. A second person reruns before any filing. Keep restricted data out of hosted AI unless terms allow.

**Drop first:** 1B (what goes with it: Rec, Decision 2). **Never drop:** registry, locks, provenance flags.

## 10. DC test cases

| # | Case | Expected result |
|---|---|---|
| 1 | Heat pump import | 797 homes changed, not 1,259 |
| 2 | One rowhouse and one apartment neighborhood | Annual change, shares M/C/U; **no kW** |
| 3 | Hand-made 10-home, 3-month city: two areas, three controls, limits, one measured building | Weights, tilt, factors and replacement match a spreadsheet the agents did not write |
| 4 | Two deliberately wrong models: citywide average; all homes electric | The citywide average **fails** G1. All homes electric **fails** the homes' gas total by more than 10% (J) |
| 5 | Second city, after v2 | Runs from its jurisdiction folder; gaps listed |

## 11. Deliberately left out

- **Tools:** CEA (no US data), UMI (commercial), CityBES (no public code found), CAIRO (private) [Q2]; DER-CAM, MDT (not confirmed open) [Q8]; dGen, Scout [Q6].
- **Loads:** workplace and fleet charging, transit, data centers as a type. They stay in the measured base.
- **Methods:** hourly machine learning (needs interval data); tuning building inputs.

## 12. Open questions

1. Why the library uses about 16% more per home than EIA's 2018 sales imply: Rec 3; Pepco on vacant-home accounts and apartments billed commercially.
2. Whether class-curve results may be published: Exelon terms; Pepco.
3. Why library gas is so low in commercial buildings: district plants; benchmarked gas.
4. The final microgrid rule: Docket RM48-2022-01; counsel.
5. Whether the J thresholds are right: revise once, before any locked set is opened.

## Appendix. For version 2

### Rules for each VPP route (7.2, step 5)

| Route | Rules to encode |
|---|---|
| Local peak shaving (first) | No DC tariff yet: event limits are user inputs. Report shed at feeder and grid peaks |
| PJM demand response (open now) | Capacity credit 92% for 2027/28. Interval-meter rule for homes is before FERC |
| PJM aggregation (energy, 1 February 2028) | 100 kW minimum; components to 5 MW; one pricing node, with a limited exception; hourly kWh per account, or a representative sample for homes without interval meters; no telemetry below 10 MW if energy-only |

### From buildings to billed customers (5.7)

1. Mark each apartment building master-metered or not, using a probability that meets the filed unit count.
2. Give an individually metered dwelling one Schedule R account; a commercial building one account unless records show tenants.
3. Assign commercial schedules from modelled 30-minute demand [Q10].
4. Adjust weights to filed customers, seasonal kWh and block kWh. **Do not fit to kW.**
5. Set discount status in three groups. Enrollment sources range from 17,000 to 26,000 [M10]; run both.

**Pass:** customers and kWh within 1% (J). Load factors within 0.10 (0.15 for GT 3A) (J) of filed-sample medians: 0.49 GS LV, 0.56 MGT LV, 0.57 GT LV, 0.72 GT 3A (C [Q10]; 50 customer-months each). **Always illustrative** until the bill-frequency table arrives.
