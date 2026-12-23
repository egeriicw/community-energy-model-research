# Community energy model: specification

**Date:** 2026-12-23 · **Status:** second draft, for the principal's approval. Read with `synthesis/recommendation.md`.
**Basis:** checked findings Q1–Q13, Q5a and method studies M1–M11, as corrected by their Checks. M3b is excluded (unchecked).
**Labels:** **E** = rests on checked evidence, cited. **J** = judgment. **U** = unchecked figure from the first challenge [RT1, `synthesis/red-team-1.md`]. An uncited design detail is J. Every numeric threshold carries a label.

**Terms**

| Term | Meaning |
|---|---|
| Library | Published ResStock (homes) and ComStock (commercial) load profiles |
| State | A profile's condition: baseline, one published upgrade, or a calculated heat pump |
| Effective sample | `(Σw)² ÷ Σw²` over *unique* library profiles; the real sample size once weights are uneven |
| Class curve | Pepco's hourly settlement estimate for residential, small and large classes |
| Residual | Control total minus modelled load |
| Snapback | Extra load just after a flexibility event |

## 1. Purpose and non-goals

**Purpose.** Let one consultant with AI agents and open tools answer planning, grid, VPP, microgrid, bill and targeting questions for a US city and its neighborhoods. DC is the test case.

**Non-goals**
- Results for a named building, customer or address [Q4, Q11]. *One exception:* a metered site whose owner consents.
- Feeder or transformer overload findings without measured load and ratings [Q9].
- Customer settlement, real-time control, firm capacity offers to PJM, or microgrid engineering design [Q7, Q8].
- Adoption forecasts (scenarios are "what if" [Q6]) or a new simulation engine.

## 2. Architecture

```
Sources → registry → stock + unit count → match library → reconcile → shared tables
Benchmarking sets large-building level ↗        Sales, gas, class curves ↗
Shared tables + scenarios + tariffs → GRID | VPP | MICROGRID | BILLS | TARGETING
```

Tools share tables, never each other's code. Each can run and be reviewed alone. **They do not share one base load.** Each names its own:

| Tool | Base load |
|---|---|
| Grid, city | Class curve. Pepco substation or feeder load replaces it on arrival |
| VPP | Published flexibility runs, weighted; compared with the class curve |
| Microgrid | The site's own meter or bills |
| Bills, filing-grade | Filed usage levels; no building load |
| Bills, illustrative | Weighted library homes |
| Planning and targeting | Reconciled stock model |

Files are Parquet, queried with DuckDB, on a laptop; twelve home states reduce to an estimated 5.5 GB. Cloud is for custom simulation only, capped at $500 a round (J) [Q13].

**Stack:** Python, DuckDB, GeoPandas, SciPy (or `empirical_calibration`), Snakemake, pytest, Quarto. Pin `nlr-pysam` 8.0.0, REopt.jl 1.1.0 with HiGHS, OpenDSSDirect.py 0.9.4 [Q2]. REopt.jl has not been run in this programme.

## 3. Inputs

### 3.1 Library

| Source | Use | Access and cautions |
|---|---|---|
| ResStock 2025.1 | Homes | OEDI data lake, folder `2025/resstock_amy2018_release_1`. DC: 1,259 homes, 319,665 dwellings, 2.94 TWh [Q2]. Weather year 2018 |
| ComStock 2025.3 (DC default, J) | Commercial shapes | Same data lake. DC: 1,662 unique models [Q4]; about 6.16 TWh (U). Release 2026.1 (1,680 models, 6.86 TWh) likely overstates school heating and cooling, and lacks humidification in many large offices [Q2, Q13]. Run it as a comparison |

Rules:
- Never use the library's bill columns [Q2].
- A ComStock weight is a **count of buildings**, not floor area [M4].
- Accept an upgrade only if the upgrade's *metadata* lists the sample. The heat pump folder holds 1,259 files, but only 797 homes were changed [Q13].
- Keep 15-minute totals plus heating, cooling and water heating; keep other end uses hourly [Q13].

### 3.2 DC sources

| Source | Fills | Access and cautions |
|---|---|---|
| Assessor tables (CAMA), tax extract | Use, area, vintage; heating type for homes only | DC GIS services, `maps2.dcgis.dc.gov`, `Property_and_Land_WebMercator` layers 23–25, 53. Commercial area is zero in 7% of records [Q3] |
| Unique Building Identifier layer | Joins | `Facility_and_Structure_WebMercator` layer 17; 185,695 rows. Exact match: 96% of residential, 57% of commercial records, no condominium units [Q3] |
| Energy benchmarking | Monthly electricity (about 2,600 buildings) and gas (about 2,100), from 2018 | `Environment_Energy_WebMercator` layer 45. Self-reported; campuses are single records [Q3] |
| GSA, campus, hospital, affordable housing, District layers | Institutional and critical sites | DC Open Data [Q3] |
| EIA-861M | Monthly electricity sales, customers | `eia.gov/electricity/data/eia861m`. Final DC data seen for 2018 and 2022–2025 [Q5] |
| EIA DC gas, residential and commercial | Monthly gas | `N3010DC2` and `N3020DC2` files [RT1]; verify on download |
| Pepco class curves and profiles | Hourly test and city base | `supplierrt.pepcoholdings.com`, `SalesWithoutUFE.aspx` and `ProfileData.aspx`. **Keep raw data out of the repository.** Reuse terms unread [Q5a] |
| Pepco rate case (FC1176) and tariff | Rates, ladder, class totals, sample bills | Totals are a forecast. Transcribe; OpenEI's copy lags [Q10] |
| Supply (FC1017-2026-E-1116) and 2022–2023 supply and rider rates | Total bills | The filed total-bill exhibit uses the *older* rates [Q10] |
| Washington Gas FC1180-2025-G-258 | Gas rates, class therms | Untested [Q10] |
| Exhibit E-11 | Feeder peak hours | U; verify first |
| NOAA daily records, station USW00013743 | Cold-weather cases | Free download [M11] |
| Cambium, eGRID, AVERT | Emissions | Store local copies [Q11] |

### 3.3 Any other US community

| Need | DC's advantage | Elsewhere |
|---|---|---|
| City sales | DC reports as a state | Ask the utility for city totals by class. Without them, report per-building results only |
| Large-building energy | Monthly law since 2018 | Annual disclosure, or national intensities by type, flagged |
| Hourly check | Pepco page | Utility class profiles if posted; otherwise no hourly claims |
| Stock | Near-complete assessor | Assessor, then Overture footprints, then census [Q3] |
| ComStock weights | Not affected | 2025 releases overstate 27 states; use another release there [M4] |

Keep ODbL-licensed layers separable [Q3]. Use one configuration folder per jurisdiction.

## 4. Data model

Units sit in field names. Timestamps are interval-ending, local standard time, with offset.

| Table | Key | Main fields |
|---|---|---|
| `source` | source_id, snapshot_date | URL, checksum, licence, confidentiality class |
| `parcel`, `building`, `building_parcel` | own IDs; UBID, tax lot | use, area_sqft, year_built, stories, tract, heat type, units; source and confidence per field |
| `unit_count` | geography, definition, year | dwellings, vacant, master_metered, billed_customers |
| `building_energy`, `building_fit` | building_id, fuel, month | kWh or therms, flags; base, slopes, balance points, error |
| `profile` | release, sample_id, state_id | traits, base weight, weather station, **upgrade_applies**, contradictory_setpoint |
| `load` | profile key, timestamp | kWh by end use and fuel |
| `weight` | run_id, draw, group_id, profile key | weight, donor area |
| `control_total` | geography, class, fuel, month, source_id | value; basis: actual, forecast, weather-adjusted |
| `class_curve` | utility, class, timestamp | kWh, quality flag (restricted store) |
| `factor`, `residual` | run_id, class, end use, month; run_id, class, fuel, timestamp | value, at_limit; kWh, method |
| `state`, `scenario_share` | state_id; scenario, year, segment, area | package, method (published, calculated), cost; share |
| `overlay`, `growth` | overlay_id, timestamp; scenario, year, class | kW per unit, units; new and removed units and area |
| `measured_load`, `grid_node`, `grid_assignment` | node_id, date | kW, transfers; parent, rating, radial or network; method, confidence |
| `account_group` | account_group_id | schedule, accounts, discount and supplier status, payer |
| `tariff`, `class_determinant` | jurisdiction, fuel, schedule, version | charges, blocks, riders, dates, legal status; customers, kWh by block, kW, basis |
| `program_rule`, `enrollment`, `event` | program, version; segment; event_id | limits, prices; shares; start, length, target peak |
| `site`, `critical_load` | site_id; tier, end use | owner, customers, meters, crossings, power sales; share |
| `emission_factor` | region, year, hour, metric, scenario, gas | value, source |
| `result`, `run` | run_id, use, area, metric | low, mid, high, effective sample, borrowed share, label; version, inputs, seed, tests |

## 5. Processing steps

### 5.1 Stock and unit count (first)

**Inputs:** assessor, UBID layer, condominium lots, census, EIA customers, Pepco determinants.

1. Snapshot each source. Check rows, units and duplicates.
2. Join by tax lot; then lot history; then address; then nearest footprint. Record the method.
3. Flag outbuildings and structures under 40 m² for removal.
4. Set dwelling units from condominium records, then commercial-table units, then address units.
5. Choose floor area by preferring the source that agrees with footprint × stories. Never drop a building for area mismatch [Q3].
6. Set the stock date to end-2025. Keep `year_built` so a 2018 stock can be cut for a back-cast.
7. **Settle the unit count.** Complete this identity for 2018 and 2025:
   `dwellings − vacant − units behind a master meter = individually billed customers`

The library holds about 45,000 more dwellings than EIA had customers in 2018 [M7]. Pepco's 2026 forecast bills master-metered apartments for about 51,000 a month [Q10; my arithmetic], and Q10 infers these are apartments, not buildings. A lead to test, not an answer.

| Test | Pass mark |
|---|---|
| Commercial floor area joined to a building | ≥ 90% (J); start is 57% of records on exact text [Q3] |
| Unit identity closes, 2018 and 2025 | Within 3% (J) |
| kWh per unit, library against EIA, on the *same* definition | Within 5% (J); 2.3% on unlike definitions [M7] |

**If it fails:** publish both counts; report per-dwelling results and shapes only; no city home MW.

### 5.2 Clean and weather-align the class curves

1. Remove 2024 from fitting unless its faults are repaired: 15 bad hours, 7 December and 16 January [Q5a]. Avoid 2021 non-residential and 2022 profiles.
2. Fill and flag the lost autumn hour.
3. Fit each class: `kWh(h) = hour-of-week effect + piecewise temperature response × day part + 24-hour lagged temperature + holiday`.
4. Fit on 2023, predict 2025, and record the error. Then refit on both.
5. Predict the class curve for 2018 weather. This puts the library and the curve on one weather year.

**Pass:** 2025 predicted top-10-day peak within 7% and annual energy within 3% (J). If it fails, the curve cannot judge the model.

### 5.3 Library import and segments

**Homes key (J, informed by [Q4]):** type (detached, attached, 2–4 units, 5+ units) × heating (electric, fuel) × area (under 750, 750–1,249, 1,250–1,999, 2,000+ sq ft) × vintage (before 1950, 1950–1979, 1980 on). DC's homes leave many of these 96 cells nearly empty, so use margins (5.4), not cells [M7]. **Vintage is required:** without it one group's peak was 22% too high [Q4].

**Commercial key:** building type × heating fuel × size (under 25,000; 25,000–99,999; 100,000+ sq ft).

**Test:** counts and annual energy match the chosen release exactly after rounding (E for ResStock 2025.1 and ComStock 2026.1 [Q2]). For 2025.3, verify 6.16 TWh independently before locking it.

### 5.4 Match and weight homes

For each neighborhood:

1. Build target margins: type × heating, area band, vintage band, total dwellings. Where fuel is unknown, use probabilities from the census and heat type.
2. Take all DC homes as donors, with base weight `d`.
3. Solve for weights nearest to `d`: minimize `Σ [w ln(w/d) − w + d]` subject to the margins and `0.2 ≤ w/d ≤ 5` (J). With limits, `w = d · min(5, max(0.2, exp(x·λ)))`; re-solve `λ` after each clip [M7].
4. **If it does not solve, or the effective sample is under 100,** relax in this order and log each step: (a) merge neighboring area bands; (b) add Maryland and Virginia homes on the same or a neighboring weather station; (c) merge neighborhoods. Never drop type, heating or vintage.
5. Bootstrap donors 50 times and re-solve. Store every draw.
6. Force neighborhoods to add to the city with the tilt in M7, then check both sets of margins.

DC, Maryland and Virginia hold only 811 pre-1950 rowhouses in all [Q13], so some neighborhoods will never reach 1,000.

| Diagnostic | Pass | Caution | Basis |
|---|---|---|---|
| Margin error | ≤ 1% | – | J |
| Effective sample, whole group *and* each segment over 20% of homes | ≥ 1,000 | 100–999 | NREL count rule [Q2] applied to effective size: J |
| Borrowed from outside DC | ≤ 25% | above, labelled | J |

**Matching fails, as a method, if any of these holds (J unless noted):**
- F1. The unit count fails (5.1).
- F2. On held-back benchmarked *apartment* buildings, matched profiles predict annual energy worse than a simple type average does. (Across all types, that average missed ward totals by 8% typically and 17% in the bad case: E [M5].) Houses have no such test.
- F3. City home top-10-day peak misses the weather-aligned curve by over 25% in either season, at equal annual energy.
- F4. Modelled home energy exceeds the control total by over 5% after the unit count is settled.
- F5. Monthly factors sit at a limit in three or more months.

**Then:** withdraw neighborhood home loads, bill distributions and home VPP potential. Keep the class curve plus change, the benchmarking layer, filed bills and single metered sites.

**Limit.** Nothing public tests a neighborhood's hours, so passing does not validate one.

### 5.5 Reconcile electricity and gas

**Control total for today's stock.** Following the form NREL chose [M7], regress monthly sales on degree days and evaluate at 2018 weather. NREL used ten years; we start with 2022–2025, because that is what was inspected. Allow a half-month billing lag.

1. Use weights for **counts only**. Do not reweight to chase energy: within limits, that still missed the worst month by 8.8–9.5% [M7].
2. Fit and publish heating and cooling factors by month, class and fuel, each within 0.5–2.0 (limits E, NREL precedent [M7]). Flag any outside 0.8–1.25 (J).
3. Leave other end uses unchanged. Precedents conflict here [M7]; run EIA's "spread by uncertainty" as a sensitivity.
4. A **negative** residual means the model is too high: fix it, never absorb it [M7].
5. Repeat for gas, using EIA series, benchmarked gas and the utility's filed therms.
6. **Test the heating mix.** Compare modelled electric-heat share with the census; with Brattle's 41% (resistance plus heat pump) [Q6]; and with the share implied by Pepco's two home profiles. ResStock says 44% [Q3].

| Test | Pass mark |
|---|---|
| Held-out 2025 electricity by class (fit on 2022–2024) | Annual ≤ 5%, monthly error ≤ 15% (J) |
| 2018 back-cast: 2018 stock, actual 2018 sales | Annual ≤ 7% (J) |
| Residential gas, annual | ≤ 10% (J). Unchecked start: 29% low (U) |
| Commercial gas, annual | ≤ 20% (J); otherwise claim savings only for benchmarked buildings |
| Electric-heat share | Sources within 5 points (J); otherwise run low and high mixes throughout |

Passing means *fitted*. Only the held-out year and back-cast are tests, and neither is independent of Pepco's records.

### 5.6 Large, commercial and institutional buildings, and the residual

1. **Screen** benchmarking: zeros, extreme intensity, incomplete status, parent records.
2. **Fit** each building and fuel: `monthly use = base + heat slope × HDD(T₁) + cool slope × CDD(T₂)`, on at least two years including a cold winter. Test on 2024, then refit.
3. **Benchmarked buildings keep their own level.** Model the largest individually: 10% of buildings use half the benchmarked electricity [M5].
4. **Unbenchmarked:** intensity regression on type, size, vintage and fuel, times area. Type averages run 21% too high for small buildings [M5]; keep them as a cross-check.
5. **Shape:** average at least seven ComStock models per cell (E [M7]). If short, merge size, then fuel; never type. Scale base, heating and cooling separately to the fit. That split moves about 8 points per building [M5], so run it at both ends.
6. **Weather:** use only models simulated on Washington National weather for any peak. Only half of DC's floor area is [M4]. Where a cell has fewer than seven, use the others for annual shape and flag its peak.
7. **Campuses, worship, laboratories:** benchmarked level with the nearest ComStock type's shape, labelled "borrowed shape". Without benchmarking, leave them in the residual.
8. **Apartments:** compare the whole-building meter with matched dwellings; the difference estimates common-area load. Apply its median per unit elsewhere (J).
9. **Residual by hour:** class curve minus modelled load, at 2018 weather. With no curve, spread it flat, then in proportion to modelled load, as two cases. It enters city totals, peaks and emissions. It never enters neighborhoods, sites or bills. Hold it constant in scenarios; also run it growing with its class.

| Test | Pass mark |
|---|---|
| Next-year monthly error, median building | ≤ 12% electricity, ≤ 24% gas (E [M5]) |
| Annual energy by ward, wards left out | ≤ 10% typical, ≤ 20% bad case (J; study found 8% and 17%) |
| Non-residential residual | ≤ 15% of class sales (J); above, label city commercial results "partial" |
| City non-residential top-10-day peak against curve | ≤ 15% each season (J) |

### 5.7 Scenario engine

`Load = Σ states (units in state × state load) + residual + overlays + growth`. Mix states by share; **never add separate measure savings** [Q6].

**States**

| State | Homes | Commercial and institutional |
|---|---|---|
| Baseline | Matched profiles | 5.6 |
| Published | Ducted heat pump (797 of 1,259 homes); heat pump water heater (1,256) [Q13] | ComStock heat pump packages; count eligible DC models from metadata first |
| **Calculated** | Homes with no published state | Any building with a gas fit, including campuses and central systems |
| Later | Heat pump plus envelope; flexible new heat pumps (custom runs) | Same |

**Calculated heat pump [M2, M6, M11]:**
1. Useful heat = gas heating × existing efficiency, or resistance kWh, by hour from the baseline shape.
2. Heat pump output = the lesser of need and capacity at that temperature.
3. kWh = output ÷ COP(temperature), plus backup for the shortfall, plus fans.
4. Compute by building type, *then* average. Averaging first understates backup [M11].
5. Run four equipment cases: cold-climate sized to heat load; standard sized to cooling with resistance backup; hybrid; heat pump with envelope [M11]. Use a field COP penalty of 17–30% (J) [M11].

The evidence does not show simulated change to be better than this calculation [M2]. **Test:** on the 797 homes with both, the group peak agrees within 15% (J).

**Factors in upgraded states (J).** Base and cooling factors carry over. A new heat pump takes the *gas* heating factor if it replaces gas, and the electric factor if it replaces resistance [M7]. Rerun with all factors at 1; report both.

**Overlays**

| Overlay | Source |
|---|---|
| Rooftop solar | PySAM; PSC system list, less thermal and community systems [Q6] |
| Home vehicles | ResStock vehicle runs diluted by ownership [Q6]; arrival, managed and finish-by-morning cases [M11] |
| Storage | REopt or PySAM dispatch |

**Adoption.** Stock turnover with stated sales shares, low, middle and high. DC's replacement cap is unknown [Q6]. Below 90% adoption, cluster by housing type and tenure; near 90%, even spread is acceptable [M2, M6].

**Growth is its own input.** Pepco expects 48% more residential customers by 2040 [Q6]. List new buildings separately, at current-code intensity (J).

**Tests:** units in = units out; coverage printed by sector.

### 5.8 From buildings to billed customers

1. Mark each apartment building master-metered or not. If unknown, use a probability that meets the filed master-metered count.
2. Give an individually metered dwelling one Schedule R account.
3. Give a commercial building one account, unless records show tenants; then split by floor area.
4. Assign the commercial schedule from modelled 30-minute demand (25, 100 and 1,000 kW steps) [Q10]. Voltage is unknown; assign by filed shares.
5. Adjust weights to filed customers, seasonal kWh and block kWh.
6. Compare billed kW and load factor. **Do not fit to kW.**
7. Set discount status in three groups: enrolled, eligible but not enrolled, not eligible. Sources put enrollment anywhere from 17,000 to 26,000 [M10]; run both.
8. Set supplier status by class share. Suppliers serve 83% of non-residential energy, at unknown prices [Q10]; default-service rates are a proxy.

**Pass:** customers and kWh within 1% by schedule, season and block (J). Load factors within 0.10 of filed-sample medians: 0.49 GS LV, 0.56 MGT LV, 0.57 GT LV, 0.72 GT 3A (medians E [Q10]; tolerance J). **Status: illustrative always**, until the bill-frequency table arrives.

## 6. Calibration and validation plan

| Data | Role | Held back |
|---|---|---|
| EIA electricity and gas | Calibrate level | 2025, then refit; 2018 back-cast |
| Benchmarking | Set building level | 20% of buildings; each ward in turn; 2024 |
| Class curves | **Test first.** Only after results are recorded may they set the residual | 2025 for the weather fit |
| Substation peaks and accounts | Compare in summer only; not simultaneous [Q9] | All |
| Exhibit E-11 | Peak-hour timing, once verified (U) | All |
| Feeder load, if supplied | Grid base | One winter and one summer month |

**Measures.** Report separately, by season: annual energy, monthly error, top-10-day peak, peak hour, daily minimum [Q5].

**Class-curve test** at equal annual energy (J; the nearest home evidence is +10% summer, +22% winter in Baltimore [Q1]). Peak error up to 15% and peak hour within 2: pass, "city shape tested". From 15 to 25%: print the error beside results. Above 25%: fail (F3).

The small and large classes are undefined [Q5a], so test non-residential as one sum first. Run with and without master-metered apartments.

**SynCity-style cross-check [M5a].** Fit each class curve as a bounded mix (0.5–2.0 × floor-area share) of library type shapes.
- Fit homes, small and large separately; use full years; hold out one year.
- Report both seasonal peaks. Add no temperature terms: the shapes carry them.
- Refit on resampled weeks; do not interpret any share that moves more than 25% (J).
- Large gaps from floor-area shares show where stock or shapes may be wrong. The fit never replaces measured building energy.

**Circularity rule.** A figure used to fit is never reported as evidence of accuracy.

## 7. Use modules

### 7.1 Grid impact

`Future(h) = [Base(h) − replaced electric heat(h)] × growth + new load(h) − new solar(h) ± flexibility(h)`

1. **Base:** 2025 class curve (city), or substation and feeder-group load on arrival.
2. **Existing electric heat:** estimate twice, from equipment counts and from the temperature fit; report the gap [M6].
3. **Weather:** apply one weather year to base and change; report each season's peak and hour. Winter cases at 16, 13, 10 and 6°F, using the class fit (extrapolated below observed cold; say so). 6°F is the checker's one-in-ten estimate [M11].
4. **On Pepco data:** group feeders that exchange load. Brattle reduced 299 to 44 groups [Q9]. Assign downtown network buildings to a substation or network group, never one feeder. Never use solar hosting capacity as load headroom [Q9].
5. Run OpenDSS only on a real network model, or a SHIFT one labelled synthetic.

**Tests:** a zero-change scenario returns the base exactly. Compare with Brattle's 2040 peak of 3,040–3,210 MW [M11]; explain differences, do not tune to it.

### 7.2 VPP

`kW(h) = homes × eligible × enrolled × delivered × kW per device(h)`

1. **Home cooling and heating:** ResStock upgrades 24–28, vehicles 22–23, minus baseline, on event days only. Shed runs last **one hour**; claim nothing longer [Q13].
2. **Flag** the 34% of DC homes the model holds at one temperature because their setpoints conflict [M4].
3. **Water heaters and batteries:** borrowed per-device values, labelled [Q7].
4. **Commercial:** ComStock shed measures, scheduled on the *grid* peak and derated [Q7]. The derating is open.
5. **Enrollment cases for heating control:** 5, 12.5 and 25% (Brattle's assumptions [Q7]). Pepco's 23,887 active cooling devices are a floor, about 7.5% of customers, not an achievable rate [M8].
6. **Payback:** return 40% of cooling energy, 100% of heating and 118% of battery discharge [M8]. Fail an event design that makes a new peak.
7. **Report** system and local peaks separately. Count distribution value only for a named constraint, capped at the overload [M8].
8. **Dollars:** societal test first; total resource and utility tests beside it. Carry PJM's falling capacity credit, 91% in 2028 to 75% in 2036 [M8].
9. **Rules file:** 100 kW minimum; components to 5 MW; one pricing node, with a limited exception; February 2028 start [Q7].

**Tests:** reproduce DC upgrade-26 averages, −0.94 kW July and −0.39 kW January for attached homes (E [Q7]). Below about 1,000 enrolled homes, add random draws [M8]. **Not used:** OCHRE (window error, no central systems) [Q2].

### 7.3 Microgrid

**City list (screen).** Must pass: one customer, one meter; monthly energy known. Then tier, without scores:

| Tier | Test |
|---|---|
| A | Serves a critical need (hospital, shelter, affordable housing, District facility); usable roof; owner contact |
| B | Critical need; one item missing |
| C | Everything else |

**One site, in this order [M9]:**
1. **Legal and grid gate.** Record customers, meters, street crossings and power sales. Several customers mean utility status and a certificate; a sale of power also triggers a public-interest finding [Q8]. Ask Pepco about interconnection. Stop if blocked.
2. **Load.** Metered hourly data, or monthly bills with library shape (screening only).
3. **Critical load.** Named services by tier. A flat fraction is for screening only.
4. **Size** with REopt.jl, forcing survival through `min_resil_time_steps` [Q8]. REopt sees buildings as one point, which is optimistic for several.
5. **Test** the design from all 8,760 starting hours. Add failing starts and resize until it passes.
6. **Four cases:** bills only; first tier; first two tiers; first two plus a generator.
7. **Report** survival at 24, 72 and 96 hours by season, with and without equipment failure, and with critical load 10 and 25% higher.
8. **Value.** Recompute bills in PySAM. Keep resilience out of net value. Report the break-even value, with outage frequency stated. REopt counts its outage cost every year, so scale it. Its $1/kWh default is a placeholder [M9]. Do not use ICE values beyond 24 hours.

**Test:** no battery and no solar gives zero survival; energy balances each hour within 0.1% (J). **Stop at early feasibility;** an engineer takes over.

### 7.4 Bills

**Filing-grade.** Revenue requirement → class allocation → determinants → rates → proof of revenue → ladder [M10].

| Test | Must equal |
|---|---|
| Schedule R 2025 proof | $135,290,025, against target $135,280,756 (E [M10]) |
| Schedule R 2026 revenue | $152,002,093 (E [Q10]) |
| 2025 ladder at 614 kWh | $24.64 → $32.16 (E [M10]) |
| MGT LV, 400 kW × 400 hours | $11,606.59 (E [Q10]) |
| Filed *total* bill | To the cent, using 2022–2023 supply and rider rates (E data, untested) |

Never mix forecast and actual totals. Build riders as their own dated layer, including the two underground charges and three-period supply [Q10]. Keep a rollback case, because rates are provisional. Until supply, riders and gas pass, title every output "distribution charge change", never "bill impact".

**Illustrative.** Weighted homes from 5.4 and 5.8.
- Show median, quartiles and share paying more, always beside the 35–90% bound [M10]. Add tenant utility allowances for affordable housing.
- For electrified homes include gas savings and the gas customer charge, but only if water heating and cooking also switch [M10].
- Split Schedule R from master-metered apartments: they earned −3.86% and +9.09% in the 2021 test year [M10].

**Cost-shift tests.** Class rate of return and relative return, from filings (filing-grade). Bill Alignment Test with at least two ways of splitting fixed cost (illustrative).

**May claim without Pepco's table:** bills at stated usage, class revenue, break-even kWh. **May not claim:** how many customers win or lose.

### 7.5 Targeting, emissions and equity

**Targeting table**, by tract and housing type: eligible homes, coverage, annual kWh and therm change, energy burden, tenure. Income is modelled; never report by address [Q11].

**Emissions**

| Use | Factor |
|---|---|
| Inventory | Annual average, eGRID RFC East |
| Lasting load change | Long-run marginal, hourly (Cambium 2024 mid-case as general default) |
| DC regulatory case | Cambium 95%-by-2050 case, by year |
| NOx, SO2 | AVERT |

Never mix the first two in one total [Q11]. For very large changes show a scenario range [Q11]. **Test:** reproduce the mid-case averages of 257 (average) and 289 (marginal) kg/MWh (E [Q11]).

**Benefit-cost:** societal test at 2%, with $160/t CO2e (2023$) and the EPA-based series as settings. Never test against the PSC workbook: its 2025–2029 CO2 rates are wrong [Q11-workbook-verification]. DC measure costs are unverified [Q11].

## 8. Accuracy and uncertainty reporting

Every result prints low, middle, high, effective sample, borrowed share, coverage and one label: *tested*, *fitted*, *borrowed* or *illustrative*. List error sources separately. **Do not add them into one number:** neighborhood model error is unknown. As a warning, a model trained on interval data still missed hourly load for 2,500 homes by 28.8% [Q1].

| Use | Target | Basis |
|---|---|---|
| City energy by class; top-10-day peak | 5%, held-out year; 15% | J |
| Neighborhood annual change | Range from draws; no target | Open |
| Neighborhood kW | None until matching passes; then a range from 100 effective samples | J |
| Feeder-group peak, with data | 15%, held-back months | J |
| VPP | Low to high cases; no target | Open |
| Microgrid | Survival within 5 points under load +10%; otherwise resize | J |
| Filed bills | To the cent | E |

**Home peak, sampling error only, 95% of draws [Q4]:** 100 samples ±28%; 200, ±21%; 1,000, ±9%. These were equal-weight draws, so read them against the *effective* sample.

**Commercial peak shape, 2021 ComStock against Pepco meters, equal energy [Q5].** In-sample, by type; not a city error.

| Type | Summer | Winter | Type | Summer | Winter |
|---|---|---|---|---|---|
| Small office | +30% | −11% | Primary school | +56% | +48% |
| Medium office | +34% | −6% | Hospital* | +44% | +50% |
| Large office | +11% | −24% | Outpatient* | +45% | +12% |
| Retail | +33% | +14% | Large hotel | +26% | +5% |
| Strip mall | +27% | +7% | Full-service restaurant | +6% | +23% |
| Warehouse | +19% | +34% | Quick-service restaurant* | +21% | +28% |

*Few samples.

No evidence supports a commercial sample rule for peaks. Use seven models per cell as a floor, and print this table.

## 9. Build order

Days are the principal's, asserted, and could double; they regroup Q13's estimates with allowances for added work. NREL estimated about 12 months for a lab-led team [Q12].

| Version | Contents | May claim | Days (J) | Exit test |
|---|---|---|---|---|
| **v0** | Registry; tariff engine and filed ladder; library import; class-curve cleaning; **unit count** from area totals | Class bills at stated usage | 8–15 | Filed bills to the cent; unit identity and 5.2 decided. **Principal reviews: go or stop** |
| **v1** | Stock; benchmarking layer; matching; electricity and gas fit; published *and calculated* heat pumps for all sectors; emissions; city class curve plus change | City planning by sector; neighborhood annual change; no kW | 20–35 | 5.4 fail conditions clear, or fallback adopted in writing |
| **v2** | VPP screen; vehicles, solar; one microgrid site and city list; supply, riders, gas bills; illustrative distributions | One-hour VPP range; site early feasibility; total bills at stated usage | 27–45 | Module tests in 7 pass |
| **Pepco add-on** | Feeder and substation base | Feeder-group results | 8–15 | Held-back months within 15% |
| **Later** | Custom packages; flexible new heat pumps; central apartment systems; detailed campus models | Fuller electrification | 15–30 | 100-model pilot matches the published baseline |

**Coverage by version.** ● covered; ◐ partial or labelled; ○ not covered.

| Sector | City planning | Grid (city) | VPP | Microgrid | Bills |
|---|---|---|---|---|---|
| Single-family homes | ● v1 | ● v1 | ◐ v2 | ○ | ● class v0; ◐ spread v2 |
| Apartments (weakest) | ◐ v1 | ◐ v1 | ◐ v2, in-unit only | ◐ v2, metered site | ◐ v2 |
| Commercial | ● v1 where ComStock has the type | ● v1 | ◐ v2: offices, schools, warehouses | ◐ v2, metered site | ◐ v2, demand illustrative |
| Institutional | ◐ v1, borrowed shape | ◐ v1 | ○ | ◐ v2, metered site | ○ |

**Controls on AI-written code [Q13]**
- The principal enters reference values from sources, in a file agents cannot edit.
- Write each table contract before its code. Transcribe tariffs twice, independently. A fresh agent reviews contract and output only.
- Pin software and seeds. A second person reruns before any filing. Restricted data stays out of hosted AI unless its terms allow it.

**Drop first:** synthetic networks; custom simulation; demand-charge spreads; cost tests. **Never drop:** registry, unit count, sample counts, filed-bill test, run record.

## 10. DC test cases

These add to the tests in sections 5–7.

| # | Case | Expected result |
|---|---|---|
| 1 | Heat pump import | 797 homes changed, not 1,259 |
| 2 | One rowhouse and one apartment neighborhood on radial feeders | Effective sample, borrowing and annual change; **no kW** |
| 3 | Ten largest benchmarked buildings, 2024 held out | Median monthly error ≤ 12% |
| 4 | Full electrification, 2040, all sectors | Compared with Brattle; differences explained |
| 5 | Hand-made 10-home, 3-month city | Matches a spreadsheet the agents did not write |
| 6 | Second city, using only its jurisdiction folder | Runs after v2; gaps listed |

## 11. Deliberately left out

- **Tools:** CEA (no US data), UMI (needs commercial software), CityBES (no public code found), CAIRO (private code) [Q2]; DER-CAM and MDT (not confirmed open) [Q8]; dGen and Scout [Q6]. URBANopt is optional; it cannot read outside profiles [Q2].
- **Loads:** workplace and fleet charging; transit; data centers as a modelled type. They stay in the residual or measured base.
- **Methods:** hourly machine learning (needs interval data); tuning building inputs (the library's are fixed); feedback from bills to adoption.
- **Data:** raw Pepco supplier data and restricted material never enter the public repository.

## 12. Open questions

| # | Question | Closes with |
|---|---|---|
| 1 | What are the extra 45,000 dwellings? | 5.1; Pepco |
| 2 | May class-curve results be published? | Exelon terms; Pepco |
| 3 | How far can donors be borrowed? | Repeat Q4's test on nearby states |
| 4 | How many DC models does each ComStock heat pump package cover? | Metadata count, start of v1 |
| 5 | Is DC's modelled gas really this low? | Verify U figures; 5.5 |
| 6 | Does a 2023–2025 temperature fit hold at 6°F? | A colder year; Pepco history |
| 7 | What does the final microgrid rule say? | Docket RM48-2022-01; counsel |
| 8 | Move to ResStock 2026? | Wait for its documentation; run side by side |
| 9 | Are the J thresholds right? | Revise once, after v1 and before any client use |
