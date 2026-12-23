# Community energy model: specification

**Date:** 2026-12-23 · **Status:** draft for the principal's approval
**Basis:** findings Q1–Q13 as corrected by their Checks. Read with
`synthesis/recommendation.md`.
**Labels:** *Supported* = a checked finding backs it. *Judgment* = a design
choice reasoned from the findings. *Open* = unresolved. A design detail with no
citation is judgment.

**Terms, used the same way throughout**

| Term | Meaning |
|---|---|
| Library | The published ResStock and ComStock load profiles |
| Profile | One simulated library home or building, for one full year |
| State | A profile's condition: baseline, or with one published upgrade package |
| Weight | How many real dwellings (or how much floor area) one profile stands for |
| Unique samples | The number of different library profiles behind a result |
| Draw | One random selection of profiles for a group; repeated draws give a range |
| Control total | A published energy total that the model must match |
| Residual | Control total minus modelled load; load the library does not explain |
| Overlay | Solar, storage, or vehicle load added on top of a building's state |
| Snapback | Extra load just after a demand-response event ends |
| Feeder group | Feeders that exchange load and so must be read together |
| Case A / Case B | Public data only / plus Pepco's hourly feeder loads and customer counts |

## 1. Purpose, users, and questions

**Users.** The principal builds and runs it, with AI coding agents. Readers are
city staff, program designers, community groups, and parties to regulatory
proceedings (judgment).

| Use | Neighborhood | City |
|---|---|---|
| **Planning** | How might load and emissions change if these homes electrify? Indicative | What do efficiency and electrification do to annual energy, monthly energy, and emissions? |
| **VPP** | What is the technical potential by season? Indicative | How much load could enrolled devices shed for one hour, and what is the snapback? |
| **Microgrid** | For one site: what solar and storage serves critical load, and with what chance of surviving an outage? | Which sites merit study? (A ranked list; no city output was defined in the findings [Q13 Check]) |
| **Bill impact** | How do bills change across modelled customers? Illustrative | How are bill changes spread within a rate class? |

## 2. Scope and non-goals

**In scope.** Residential, multifamily, commercial, and institutional buildings;
electricity and gas; neighborhood and city scale; open-source tools; any US
community, with DC as the test case.

**Not in scope**
- Predictions, bills, or incomes for a named building, customer, or address
  [Q4 Check, Q10, Q11 Check].
- Customer baselines, settlement, real-time dispatch, or a firm capacity offer
  to PJM, the regional grid operator [Q7].
- Feeder overload findings without measured loads and equipment ratings [Q9].
- Microgrid engineering design, protection, or interconnection [Q8].
- A forecast of adoption. Scenarios are "what if" cases [Q6 Check].
- A new simulation engine [Q12].
- PJM regulation service [Q7].

## 3. Requirements

P = planning, V = VPP, M = microgrid, B = bill impact.

| ID | Requirement | Use | Source | Status |
|---|---|---|---|---|
| R1 | Use published ResStock 2025.1 and ComStock profiles as the library; never use their bill columns | All | Q2 Check | Supported |
| R2 | Accept an upgrade profile only if the upgrade's metadata lists that sample; a file's existence is not proof | P, V, B | Q13 Check | Supported |
| R3 | Match homes on type, heating fuel, floor area, and vintage | All | Q4 Check | Need for vintage supported; full method untested |
| R4 | Match commercial buildings on type, then heating fuel, with at least six models per segment | All | Q4 Check | Judgment; tested on annual use only |
| R5 | Print unique samples, control-total basis, and validation label on every result | All | Q4 Check, Q5, Q13 Check | Supported |
| R6 | Carry any gap between control total and modelled load as an explicit residual | P, B | Q1, Q5 | Judgment |
| R7 | Test peak size, peak timing, and shape separately from annual energy, in summer and winter | P, V | Q1 Check, Q5 Check | Supported |
| R8 | Switch to measured load plus modelled change wherever a measured curve exists | P, V | Q5 Check | Supported (Brattle precedent) |
| R9 | Never add savings from separate measures; mix whole states by share | P | Q6 Check | Supported |
| R10 | Keep flexibility enrollment separate from adoption; add event days to the baseline, never annual totals | V | Q6 Check, Q7 Check | Supported |
| R11 | Report VPP shed and snapback for summer and winter, at the grid peak and the local peak | V | Q7 Check | Supported |
| R12 | Store tariffs as dated versions, with a rollback case | B | Q10 Check | Supported |
| R13 | Reproduce filed distribution bills to the cent before any bill result is released | B | Q10 Check | Supported for Schedule R and MGT LV |
| R14 | Include supply, riders, and gas before calling any output a "bill impact" | B | Q10 Check, Q13 Check | Supported |
| R15 | Produce 30-minute load for demand-billed classes | B | Q10 | Supported |
| R16 | Build microgrid critical load from end uses and named services; use one fraction only for screening | M | Q8 Check | Supported |
| R17 | Impose hard outage survival with `min_resil_time_steps` | M | Q8 Check | Supported |
| R18 | Record customers, meters, owner, street crossings, and power sales for each microgrid boundary | M | Q8 Check | Supported |
| R19 | Use average emissions factors for inventories and long-run marginal factors for lasting load changes; never in one total | P, V | Q11 Check | Supported |
| R20 | Report income and energy burden by tract or neighborhood, never by address | P, B | Q11 Check | Supported |
| R21 | Never use solar hosting capacity as room for heat pumps or vehicles | P | Q9 Check | Supported |
| R22 | Give every published number a run ID, with frozen inputs | All | Q13 Check | Supported as practice |
| R23 | State an accuracy limit per use and scale | All | Q13 Check | **Open:** no numeric limit is supported (Section 8) |

## 4. Architecture

A file-based pipeline. A fixed library is combined with a table of weights; the
result is reconciled and stored once as the **adjusted load**; every use reads
that table. Tables are Parquet files queried with DuckDB on a laptop. The cloud
is used only for custom simulations [Q13 Check].

**Two rules (judgment).** Modules exchange only the tables in Section 5.
Modules 6–10 all read the same adjusted load. This prevents inconsistent
answers, but spreads any single error to all four uses [Q13].

| # | Module | Inputs | Method | Outputs | Candidate tool | Known limit |
|---|---|---|---|---|---|---|
| 0 | **Source registry** | Downloads, filings | Dated snapshot, checksum, row and unit checks | `source` | Python | DC tables change daily [Q3] |
| 1 | **Stock** | Assessor, footprints, benchmarking, census | Layer local records, then Overture, then imputation; flag source and confidence for each attribute | `parcel`, `building`, `building_parcel`, `dwelling_group`, `account_group` | DuckDB, GeoPandas | On exact text, only 57% of commercial records join DC's building-identifier layer, against 96% of residential; condominium units need a parent-lot step [Q3 Check] |
| 2 | **Profile library** | ResStock 2025.1; ComStock 2026.1 or 2025.3 | Choose samples from metadata; apply R2; reduce columns | `profile`, `load`, `state` | DuckDB, `buildstock-fetch` | 2026.1 likely overstates school heating and cooling, and lacks humidification in many large-office models [Q13 Check] |
| 3 | **Matching and weights** | 1, 2 | Draw several profiles per group; widen the pool if thin; repeat | `weight` | Own Python | **Weakest link.** No written algorithm or trial exists [Q13 Check] |
| 4 | **Reconciliation** | 3; control totals; measured load if present | Adjust weights, then bounded scale factors; compute the residual | `scale_factor`, `residual`, `adjusted_load` | Own Python | Twelve monthly totals cannot confirm hourly shape |
| 5 | **Scenarios** | Turnover, choice, and placement tables | Stock turnover with stated sales shares; local propensity; repeated draws | `scenario_share`, `overlay_share` | Own Python; YAML files | Not a forecast; DC replacement cap unknown [Q6 Check] |
| 6 | **Grid** | 4, 5, grid tables | Sum by area; Case B adds change to the measured curve | `result` by node | Own Python; OpenDSSDirect.py later | Case A mapping cannot run without a feeder-to-substation table [Q9 Check] |
| 7 | **VPP** | 4, 5, enrollment, program rules | Eligible × enrolled × available × response, with staggered release | Shed and snapback | Published flexibility runs; OCHRE later | Home shed runs use a one-hour window, on existing equipment only [Q13 Check] |
| 8 | **Microgrid** | Site load, critical-load rules, boundary | Size solar and storage; test outages from every hour of the year | Sizes, survival probability, unserved critical kWh | REopt.jl with HiGHS | Buildings treated as one point: optimistic, unvalidated [Q8 Check]. HiGHS run time untested |
| 9 | **Bills** | 4, 5, tariffs | Bill each modelled customer, before and after | Distribution, usage ladder, class totals | PySAM `Utilityrate5`; own rider and gas layer | Riders are a substantial task [Q10 Check] |
| 10 | **Emissions, cost, equity** | Load change; factor tables; bills | Hourly load × factor; cost tests; bills ÷ income | Emissions, tests, burden by tract | Own Python; DOE LEAD tract cells | Measure-cost data unverified [Q11 Check] |
| 11 | **Run record and reports** | All | Tests, manifest, labelled tables | `run`, reports | Snakemake, pytest, Quarto | — |

**Pinned versions seen in the findings:** `nlr-pysam` 8.0.0, REopt.jl 1.1.0,
OCHRE 0.9.2, OpenDSSDirect.py 0.9.4, `nrel-ditto` 0.1.9, SHIFT 0.9.0,
URBANopt 1.3.0 [Q2 Check, Q9]. Only EnergyPlus, OCHRE, and PySAM were run in
this programme; OpenDSS was only loaded [Q2, Q10 Check].

**Excluded:** CEA (no US data), UMI (needs commercial software), CityBES (no
public code found), CAIRO (private code) [Q2 Check, Q10]; DER-CAM and Sandia MDT
(not confirmed open) [Q8 Check]; dGen and Scout as running components [Q6].
**Optional:** URBANopt, for one or two study areas; it cannot read outside load
profiles [Q2].

### Method for modules 3 and 4 (first draft, to be tested in version 1)

Judgment, assembled from [Q4 Check], [Q5], [Q13 Check].

1. Limit the calibration stock to buildings standing in 2018, the library's
   weather year. Otherwise later growth is hidden inside the weights.
2. Group dwellings by type × heating fuel × floor-area band × vintage band.
   Where fuel is unknown, assign probabilities, not one guess.
3. List the unique DC profiles in each group. If there are too few, add profiles
   from nearby areas and log each addition. **Keep vintage.** An earlier order
   that relaxed vintage first must not be used.
4. Draw profiles for each group. Start with 50 repeats.
5. For commercial buildings, draw several models of the same type and size, and
   scale by floor area.
6. Model campuses and other uncovered buildings from benchmarked energy where it
   exists. Otherwise leave them in the residual.
7. Sum all groups to the city and compare with monthly control totals by
   sector. Adjust weights within limits, then apply disclosed monthly scale
   factors by class and broad end use.
8. Keep every set of weights that passes, not only the best one.
9. Record the residual by month. If modelled load *exceeds* the control total,
   stop and explain it; do not hide a negative residual.

### Case A and Case B

One code path. Module 4 checks whether measured load exists for a grid node.

| Element | Case A | Case B |
|---|---|---|
| Base load | Weighted library, reconciled | Measured curve; the model adds only the change |
| Hourly results | "Not locally validated" | Tested by feeder group |
| Smallest headline grid result | City; named neighborhood as indicative | Substation or feeder group |
| Substations | Areas drawn around substation points: geometric estimates only [Q13 Check] | Reported, given a feeder-to-substation table |
| Weather | 2018 | 2024 feeder year; fit the modelled change to temperature, apply 2024 weather, and check with a few hundred reruns |
| Headroom | Not reported | Only if ratings are supplied |
| Bills and microgrid | Unchanged by Case B: feeder data shows neither individual customers nor a site | Same |
| Security | Public repository possible | Restricted store; outputs checked before release |

Case B does not place buildings on feeders by itself. Without a building- or
block-to-feeder table, each feeder can only be given average equipment shares,
as Brattle did [Q9 Check, Q13]. Load transfers made 299 Pepco feeders usable
only as 44 groups [Q5 Check].

## 5. Data model

Tables marked † were missing from the design in [Q13] and are added here to
close the gap its Check identified. Their fields are judgment.

| Table | Key | Main fields |
|---|---|---|
| `source` | source_id, snapshot date | Address, checksum, licence, confidentiality class, release |
| `parcel` | parcel_id (DC: square-suffix-lot, "SSL") | Use, owner class, geometry |
| `building` | building_id | UBID, footprint, use, floor area, vintage, stories, tract; source and confidence per attribute |
| `building_parcel` | building_id, parcel_id, date | Share, match method |
| `dwelling_group` | group_id | building_id, units, tenure, fuel probabilities |
| `account_group` | account_group_id | building_id, tariff class, estimated accounts, who pays |
| `profile` | release, sample_id, state_id | Traits, library weight, weather year, simulated location, **upgrade applies (yes/no)** |
| `load` | profile key, timestamp | kWh by end use and fuel, including gas |
| `state` | state_id | Package, upgrade number, release, cost, lifetime |
| `weight` | run_id, draw, group_id, profile key | Weight, unique samples |
| `control_total` | geography, class, period, source_id | Value; basis: actual, forecast, or weather-normalized |
| `scale_factor` † | run_id, draw, class, end use, month | Factor, limits, reason |
| `residual` † | run_id, geography, class, period | kWh, likely contents |
| `adjusted_load` † | run_id, scenario, year, draw, group_id, profile key | Final weight and factor references; hourly sums stored by area and class |
| `scenario_share` | scenario, year, segment, area, state_id | Share |
| `overlay_profile` † | overlay_id, timestamp | Solar, storage, or vehicle kW per unit; source |
| `overlay_share` † | scenario, year, segment, area, overlay_id | Units adopted |
| `measured_load` | node_id, timestamp | kW, quality flag, transfer group; empty in Case A |
| `grid_node` | node_id, date | Type (feeder, feeder group, substation, network group), **parent node**, voltage, rating |
| `grid_assignment` | building_id, node_id, date | Method, distance, runner-up, confidence |
| `enrollment` † | program, scenario, segment, device | Eligible, enrolled, opt-out, and failure shares |
| `event` † | event_id | Date, start, length, target peak, release rule |
| `program_rule` | jurisdiction, version, effective dates | Size, location, season, metering, price |
| `microgrid_site` † | site_id | Boundary, buildings, customers, meters, owner, street crossings, power sales, tariff, roof area, existing generation |
| `critical_load_rule` † | tier scheme, building type, end use | Tier, share; user-configurable |
| `tariff` | jurisdiction, **fuel**, schedule, version, effective dates | Charges, periods, riders, legal status |
| `emission_factor` | region, year, hour, metric, scenario, gas | Value, unit, source |
| `result` † | run_id, use, area, metric, period | Low, middle, high; unique samples; basis; validation label |
| `run` | run_id | Code version, configuration, sources, random seed, checks passed |

**Identifiers.** `building_id` is the model's own and permanent. UBID (an open
building identifier) and the parcel key are cross-references. In DC, start from
the 185,695-row UBID layer. It rests on footprints from 2019 or earlier and
includes some sheds and bus stops [Q3 Check].

**Units.** kWh for electricity and therms for gas; kW for average demand over a
stated interval; square feet; dollars with a stated year; kg of a named gas, or
CO2e. Unit names go in column names.

**Time.**
- Store interval-ending timestamps in local standard time, with the UTC offset.
  Convert to clock time only for tariffs and events.
- Keep hourly load for every end use. Keep 15-minute load for total electricity
  **and at least heating, cooling, and water heating**. Otherwise end-use factors
  cannot reach billing demand [Q13 Check].
- Record weather year and stock year separately. Never add profiles from
  different weather years at the same hour.

## 6. Data sources

### Any US community

| Source | Fills | Known problems |
|---|---|---|
| Local assessor | Use, floor area, vintage | Varies by county; may be incomplete |
| Overture footprints | Location, some height and use | In DC, height for 35% of buildings, use class for 65%; share-alike licence (ODbL), so keep separable |
| Census ACS | Units, vintage, fuel, tenure, income | Sampling error; fuel covers occupied homes only |
| ResStock 2025.1, ComStock | Loads and upgrades | Few local samples; reflects about 2018; ComStock covers about 63% of commercial floor area |
| EIA-861M | Monthly sales by sector and state | State level; elsewhere, utility totals are needed for a city |
| Benchmarking disclosures | Energy of large buildings | Self-reported; only where a law exists. Monthly data is not typical |
| DOE LEAD | Energy burden by tract | Modelled, not measured |
| Cambium, eGRID, AVERT | Emissions factors | Store locally; EPA gives no date for future eGRID editions |
| OpenEI rate database | First-pass tariffs | Can lag; replace with filed tariffs |
| Utility grid tables or maps, where published | Grid mapping | Use a utility table, then mapped lines, then areas around substations |

Sources: [Q2 Check, Q3 Check, Q9, Q10 Check, Q11 Check].

### Washington, DC

| Source | Fills | Known problems |
|---|---|---|
| Assessor tables (CAMA) | Homes: year built missing for 0.2%, floor area zero for 1.7%. Commercial: 3.8% and 7.2% | No heating field for commercial or apartment buildings [Q3 Check] |
| Benchmarking layer | Monthly electricity and gas, 2018 on, for about 2,600 and 2,100 buildings | Screen extremes; do **not** drop records for floor-area mismatch; campuses are single records; little useful data below 25,000 sq ft [Q3 Check] |
| GSA locations, tax records | Federal buildings | Little federal energy data [Q3 Check] |
| EIA-861M and Pepco monthly report | Control totals | Differ by about 10% in 2023; the gap for 2018 was not measured [Q5 Check, Q13 Check] |
| Pepco Annual Consolidated Report | Customers and peaks for 32 substations | Summer readings only; not simultaneous; ward labels follow the substation; customer count about 7% short of a later total [Q5 Check, Q9 Check] |
| Pepco tariff and compliance filings | Rates, filed bills, class totals | Rates are in force but provisional; class totals are a forecast [Q10 Check] |
| Exhibit E-13 sample bills | Demand and load-factor check | About 230 customer-months; exclude July 2021 residential entries [Q10 Check] |
| Washington Gas filing (FC1180-2025-G-258) | Gas rates and class totals | Not yet used in any test [Q10] |
| PSC cost-test order and workbook | Test rules | Workbook CO2 values wrong for 2025–2029; NOx and SO2 rates unsuitable [Q11 Check] |
| Brattle 2025 study | City peak, growth, flexibility cases | Assumptions, not measurements; no feeder tables [Q7 Check, Q12 Check] |

## 7. Calibration and validation

"Calibrate" means adjust to the data; "validate" means test without adjusting.

| Step | Data | Role | Pass mark | Basis |
|---|---|---|---|---|
| 1 | Library counts: 1,259 homes, 319,665 dwellings, 2.94 TWh; 1,680 commercial models, 6.86 TWh | Import test | Exact, after rounding | Supported [Q2 Check] |
| 2 | Buildings, dwellings, floor area, kWh in and out of each module | Conservation test | Exact, within rounding | Judgment |
| 3 | Settle the control total (recommendation, Decision 2) | Precondition | Written explanation or a declared choice | Supported need [Q5 Check] |
| 4 | Monthly 2018 sales by sector | Calibrate | Annual energy within 5%; monthly error, CV(RMSE), within 15% | **Judgment, no source.** The 5% is tighter than the 10% gap between the two totals |
| 5 | Benchmarked buildings | Calibrate intensity by type; hold back a random share as a test | None supported | Judgment |
| 6 | Pepco substation peaks | Hold back; summer comparison only | None supported | [Q5 Check] |
| 7 | Load factors from sample bills: medians 0.49 (GS LV), 0.56 (MGT LV), 0.57 (GT LV), 0.72 (GT 3A) | Plausibility test | None supported; report the difference | [Q10 Check] |
| 8 | Filed distribution bills | Engine test | To the cent | Supported for Schedule R and MGT LV [Q10 Check] |
| 9 | Case B: feeder-group load, one month held back | Validate hourly shape | Top-10-day peak within 15% | Judgment, no source |

CV(RMSE) is typical error as a share of average load. ASHRAE Guideline 14 limits
(15% monthly, 30% hourly) are reference points only. Report instead the measures
NREL used: annual energy, seasonal minimum and peak, top-10-day peak, and peak
timing [Q5 Check].

**Held-out year.** The library exists only for 2018 weather, so a second year
needs a temperature adjustment or custom runs. Untested [Q13].

**Comparison only, never pass or fail:** Brattle's 2024 system peak of about
2,110 MW; the Roadmap's 14 winter-peaking substations and 7 a.m. peak [Q5 Check,
Q12 Check]. Do not use the Roadmap's 3,650 MW [Q6 Check].

**What cannot be validated without interval or feeder data**
- Hourly shape, or peak timing, for any DC neighborhood.
- How far individual peaks overlap in a feeder or microgrid.
- End-use split by hour, and so flexible load.
- Response to events or time-varying rates.
- Who wins and loses on bills within a class.

## 8. Accuracy and reporting rules

**No use has a supported numeric accuracy limit at either scale** [Q13 Check].
Sampling error is known; model error is not.

| Use | Scale | May report | May not report | Accuracy limit |
|---|---|---|---|---|
| Planning | City | Annual and monthly energy and emissions, with residual; hourly peaks as indicative | Hourly peak as validated | No supported limit for hourly results. Monthly fit is reported as achieved |
| Planning | Neighborhood | Annual change as a range; peak under the sample rule | A peak below 100 unique samples | No supported limit |
| VPP | City | One-hour technical shed and snapback, by season; enrollment cases | Multi-hour shed from the library; firm capacity | No supported limit |
| VPP | Neighborhood | Indicative potential, as a range | Named customers | No supported limit |
| Microgrid | One site | Screening sizes and survival. Early feasibility only with the site's actual energy use | Design; several buildings as if wires were modelled | No supported limit |
| Microgrid | City | Site ranking | Aggregate sizing | No supported limit |
| Bills | City | Version 1: "distribution charge change" only. Later: modelled distribution | Actual winners and losers | Rate arithmetic to the cent; no supported limit for modelled loads |
| Bills | Neighborhood | Illustrative distribution, with sample count | A named customer's bill | No supported limit |

**Sample rule for home peaks.** Error shown is sampling error within the library
only, for 95% of draws [Q4 Check]. The reporting bands are judgment.

| Unique samples | Peak error | Treatment |
|---|---|---|
| Under 100 | Worse than ±28% | Do not report a peak |
| 100 | ±28% | Range, labelled |
| 200 | ±21% | Range, labelled |
| 1,000 or more | ±9% in the DC test; the developers say under about 15% | May be a headline value, still labelled for validation |

For commercial buildings, no peak sampling limit is supported. Six models per
segment is a minimum for energy comparisons, not a peak standard [Q4 Check].

**DC commercial peak error to print beside commercial peaks.** Model relative to
Pepco meters, with annual energy matched [Q5 and Q5 Check]:

| Type | Summer | Winter |
|---|---|---|
| Small office | +30% | −11% |
| Medium office | +34% | −6% |
| Large office | +11% | −24% |
| Retail | +33% | +14% |
| Strip mall | +27% | +7% |
| Primary school | +56% | +48% |
| Large hotel | +26% | +5% |
| Full-service restaurant | +6% | +23% |

These describe the 2021 model, by type, on data also used in calibration. They
cannot be applied to a city total or a feeder.

**Other rules**
- Label Case A hourly output "not locally validated".
- Print the coverage of any upgrade. The ducted heat pump applies to 797 of
  1,259 DC sample homes.
- If any group behind a result used borrowed out-of-DC profiles, say so.
- Show the value of resilience as a range, outside the headline net value [Q8].
- Emissions: do not use long-run marginal factors for very large changes, such as
  halving or doubling a county's load, without a scenario range [Q11 Check].

## 9. Build sequence

**Effort figures are asserted, not evidenced.** [Q13 Check] found no task
breakdown behind them. The one outside benchmark, about 12 months for a
laboratory-led team, is several times larger. Use them to compare versions, not to
commit. They are the principal's working days, from [Q13], and were made before
this specification added tables and gas tariffs.

| Version | Adds | Useful for | Days (asserted) | Move on when |
|---|---|---|---|---|
| **0. Skeleton** | Source registry; empty tables; checks; DC library; tariff test | Proving the pipeline | 5–8 | Tests 1, 2, and 8 pass |
| **1. Smallest useful** | DC stock; matching; reconciliation; baseline; ducted heat pump and heat pump water heater; emissions; Schedule R distribution charge; one indicative neighborhood | City planning | 15–25 | Control total settled; residual explained and published; sample counts on all results |
| **2. VPP and load growth** | Published flexibility runs; enrollment and rules; solar and vehicles; substation view only if the link table arrives | One-hour VPP screen | 12–20 | Both seasons, shed and snapback, shown as ranges |
| **3. Bills and microgrid** | Supply, riders, gas; demand classes; cost test; REopt for one site; city site ranking | First bill-impact use; site screening | 15–25 | A total bill matches a filed case; REopt runs on HiGHS |
| **4. Custom simulations** | Missing heat-pump states; packages; flexible load for newly electrified homes; OCHRE if its conditions are met; campuses | Full electrification cases | 15–30 | A 100-model pilot matches the published baseline |
| **B add-on** | Measured load; grid tables; weather adjustment | Feeder-group results | 8–15 | A held-back month passes test 9 |

If a proceeding needs bill impacts first, bring forward version 3's bill work
ahead of version 2 (judgment). Case B can join any time after version 1.
Try a second community after version 2; DC's monthly building data is unusual, so
the fallback path needs its own test [Q3 Check].

**Version 1 build order (judgment).** Registry and download checks; library
import with R2; stock table and joins; unique-sample count by group, **before**
any load is computed; matching; reconciliation; scenario states; emissions;
distribution charge; report.

**Notes for later modules**
- *VPP rules in PJM:* aggregation of at least 100 kW, components up to 5 MW, one
  pricing node with a limited exception; energy and ancillary services from
  1 February 2028. Residential groups may use a sample instead of interval
  meters [Q7 Check].
- *Commercial events:* schedule on the grid peak, not each building's own peak,
  and derate. The derating factor is open [Q7 Check].
- *OCHRE:* run at 1 minute for duration and snapback, and use setpoint signals
  [Q7 Check].
- *Microgrid outages:* test 4, 24, 72, and 96 hours (judgment). The 72-hour case
  has planning guidance behind it [Q8 Check].
- *Emissions in DC:* a regulatory case needs Cambium's 95%-by-2050 scenario,
  which is not among the listed ResStock files. The ResStock mid-case is a
  general default only [Q11 Check].
- *Solar adoption:* a ward history and a market-size step are needed before
  fitting a curve [Q6 Check].

**Computing.** The stored DC library for 12 residential states is estimated at
5.5 GB. For custom runs, [Q13]'s $4 per 10,000 homes is not a budget: an older
NREL figure implies about $50. Set a hard limit of $500 per round [Q13 Check].

**Upkeep (judgment).** Review the library's known-issues page monthly. Refresh
benchmarking, sales, and assessor data yearly. Do not follow new library
releases automatically. Add a dated tariff version whenever an order takes
effect.

## 10. Quality controls for AI-written code

Early evidence from other fields shows agents' own tests passing wrong science
[Q13]. So the controls compare with something the agent did not write.

1. **Protected reference values.** The principal enters expected values from
   sources. Keep them in a read-only file or protected branch that coding agents
   cannot change.
2. **Contract first.** Each module gets a written table contract (fields, units,
   keys, row counts) before any code.
3. **Automatic checks on every run.** Row counts, checksums, units, missing
   hours, duplicate keys, conservation (Section 7, test 2), and sample counts.
4. **The unchanged-home trap.** Test that no home lacking upgrade metadata is
   counted as upgraded. Row counts will not catch this: the heat-pump folder
   holds 1,259 files, but only 797 homes were upgraded [Q13 Check].
5. **Double entry for tariffs.** Two independent transcriptions, compared, then
   the filed-bill test.
6. **Fresh reviewer.** A second agent sees only the contract and the output.
7. **Reproducibility.** Pinned software in a container; fixed random seeds; one
   command to rerun; inputs archived for each filing. A named person other than
   the builder reruns it before any filing.
8. **Existing scripts.** Start from `analysis/Q4-sampling-test/`,
   `analysis/Q13-size-and-speed-tests/`, and `analysis/Q13-check/`.
9. **Reserved for the principal.** Choosing assumptions, setting tolerances, and
   accepting a calibration. Each is signed in a decisions log.
10. **Confidential data.** Material under a non-disclosure agreement does not go
    to a hosted AI service unless its terms allow it. Agents write that code
    against made-up data in the same format [Q13].

Do **not** test emissions by matching the PSC workbook. Use the Cambium and
AVERT averages reproduced in [Q11 Check].

## 11. Risks and what to drop first

| Risk | Effect | Response |
|---|---|---|
| Matching fails to give a credible local load | Every use is affected | Trial it first, in version 1; publish sample counts and ranges |
| Library homes already exceed the control total (2.94 TWh against 2.37 or 2.05) | Calibration would hide a real error | Resolve before calibrating (Section 12, item 1) |
| Too few samples for rowhouses and apartments | No headline neighborhood peaks | Widen the pool; report ranges; do not claim more |
| Large unexplained commercial and institutional load | Weak city peaks | Publish the residual; model campuses from benchmarking |
| A partial heat-pump case is read as full electrification | Load growth understated | Coverage label; custom simulations in version 4 |
| Bills quoted without supply, riders, or gas | Misleading evidence in a proceeding | R14 blocks release |
| Pepco data arrives late, or never | No hourly validation | Case A stands alone; send the request now |
| Rates change on remand | Results out of date | Versioned tariffs and a rollback case |
| One shared error across all uses | False consistency | Tests against outside values |
| One builder, limited expertise | Errors in network or legal judgments | Hire a power engineer for network studies and counsel for microgrid class and data terms [Q13 Check] |

**Drop in this order if time runs short** [Q13]: (1) feeder power flow and
synthetic networks; (2) OCHRE; (3) custom simulations; (4) commercial
demand-charge distributions; (5) cost tests; (6) microgrid sizing, done instead
as a one-off in REopt.
**Never drop:** source registry, sample counts, reconciliation, filed-bill test,
run record.

If only grid planning matters and Case B arrives, modules 1–3 can be much
thinner [Q13].

## 12. Open items

| # | Item | Closes with | Source |
|---|---|---|---|
| 1 | Why library homes total 2.94 TWh against EIA's 2.37 and Pepco's 2.05 for 2023. Years and class definitions differ | Compare 2018 with 2018; learn how one-meter apartments are classed | Q2 Check, Q5 Check |
| 2 | Which control total governs | Principal's decision; Pepco's explanation | Q5 Check |
| 3 | Pass marks and accuracy limits | Principal's decision; Case B test | Q5 Check, Q13 Check |
| 4 | Whether matching works on real buildings | Version 1 trial; feeder data | Q4 Check |
| 5 | How far the sample pool can widen before homes stop resembling DC's, and whether weather differs | Test on Maryland and Virginia profiles | Q4 Check, Q13 |
| 6 | Feeder-to-substation table and feeder line layer | Pepco; DDOT or DC GIS | Q9 Check |
| 7 | Terms for publishing feeder results and using AI tools on them | Pepco agreement | Q13 |
| 8 | Whether a temperature-fitted change matches a rerun with 2024 weather | A few hundred reruns | Q13 |
| 9 | Commercial peak sampling and matching | A test like the residential one | Q2 Check, Q4 Check |
| 10 | Shared heating and hot water in apartment buildings: flexibility method | Simple shed-and-recovery model | Q2 Check, Q7 |
| 11 | Common-area load in apartment buildings | Benchmarking data | Q4 Check |
| 12 | DC's share of load outside the library; ComStock office area looks high | Reconcile with assessor records | Q3 Check |
| 13 | DC replacement-rate cap and heat-pump history | Permits and program counts | Q6 Check |
| 14 | Full Pepco rider list, three-period supply prices, commercial supply prices | Transcribe filings; assumption for competitive supply | Q10 Check |
| 15 | REopt.jl, URBANopt, and BuildStockBatch untested here | One-day trials | Q2 Check, Q8 Check |
| 16 | Final DC microgrid rule, and standby charges | Docket RM48-2022-01; counsel | Q8 Check |
| 17 | Carbon value and correction of the PSC workbook | PSC staff | Q11 Check |
| 18 | DC measure costs | Buildings Technology Baseline [Q6] with local quotes | Q11 Check |
| 19 | Which ComStock release to use | Compare 2026.1 with 2025.3 for offices and schools | Q2, Q13 Check |
