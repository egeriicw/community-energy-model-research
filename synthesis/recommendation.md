# Community energy model: method and tool recommendation

**Date:** 2026-12-23 · **Status:** draft for the principal's approval
**Basis:** findings Q1–Q13, each as corrected by its Check. Citations name the
finding, for example [Q5] or [Q5 Check].
**Labels:** *Supported* = a checked finding backs it. *Judgment* = reasoned
from the evidence, not demonstrated. *Open* = not settled.

## Recommendation

Build one shared set of hourly building loads from the published ResStock (homes)
and ComStock (commercial) load profiles, weighted to match local building records and
reconciled to public monthly energy totals. Run planning, virtual power plant
(VPP), microgrid, and bill calculations from that same set. Use existing open tools
for the specialist steps: PySAM for bills, REopt.jl for microgrid sizing, and
OpenDSS only where a real or synthetic network is needed. Ask Pepco now for its
hourly feeder loads. If they arrive, they become the base for grid results
and the model supplies only the change. Until then, report city totals with
confidence, neighborhood hourly results as "not locally validated", and no
single-building predictions.

This is a reasoned judgment. No precedent was found for one model serving all
four uses, or for one person building one of this scope [Q1 Check, Q12 Check].

## Supporting points

### 1. Published profiles are the right base, though not the only route
**Supported as the base; judgment as the overall design.**

- The developers themselves direct users to the published results rather than to
  running the tools [Q2]. The library supplies 15-minute end-use loads and
  simulated upgrades, and suits a laptop [Q2, Q13 Check].
- Customer-level bills from ResStock homes are an established method, including
  a 2026 RMI study covering Pepco Maryland [Q1 Check, Q10 Check].
- The reason to use physics-based profiles is that they can represent
  upgrades, bills, and flexible load. It is not accuracy: no ranking of
  physics, statistical, and hybrid methods has been shown [Q1 Check].
- A simpler rival works for grid planning. Brattle projected Pepco DC's feeder
  loads to 2040 from measured load plus equipment shapes, without
  simulating buildings [Q1 Check, Q5 Check].

### 2. The critical step is turning library homes into a credible local load
**The need is supported; the method is judgment and untested against meters.**

- Match homes on type, heating fuel, floor area, **and vintage**, then draw many
  library homes per group. Never scale up one typical home [Q4 Check].
- The limit is the number of *unique* library homes, not real homes. DC has
  1,259 in all and 208–350 per Census area [Q2]. The developers recommend at
  least 1,000 [Q2, Q5 Check].
- DC, Maryland, and Virginia together hold only 811 pre-1950 rowhouses, so an
  older rowhouse neighborhood cannot meet that rule [Q13 Check].

### 3. Public data can fix energy totals, not hourly shape
**Supported.**

- DC is unusually rich in data: near-complete assessor vintage and floor area,
  and monthly electricity for about 2,600 large buildings and gas for about
  2,100 [Q3 Check].
- Many different weightings can match twelve monthly totals. A good match says
  little about the peak hour [Q5, Q13 Check].
- Hourly data exists for 812 of Pepco's 827 DC feeders and 41 of 45
  substations. The published reports do not include it [Q5 Check].

### 4. Open tools cover the specialist steps, with firm conditions
**Supported for tool functions; most tools were not run in this programme.**

| Use | Tool | Condition |
|---|---|---|
| Bills | PySAM `Utilityrate5` | Matches Pepco's filed distribution bills to the cent for Schedule R and MGT LV. Supply, riders, and total bills are unverified [Q10 Check] |
| VPP | ResStock upgrades 22–28 and ComStock load-shed results first | Home shed runs last one hour. OCHRE is conditional on fixing a window error, a check against ResStock, and another method for shared systems [Q2 Check, Q7 Check, Q13 Check] |
| Microgrid | REopt.jl with the HiGHS solver, run locally | Does not model outages across several buildings joined by wires. Treating them as one point is optimistic and unvalidated [Q8 Check] |
| Grid | Substation or feeder-group totals | The feeder-to-substation table needed for the mapping is missing [Q9 Check] |

### 5. One consultant can start, in stages
**Judgment.** Data volume and arithmetic were tested and fit a laptop [Q13
Check]. Effort was not: the day counts are asserted. NREL estimated six months
to build and six to refine a city model, for a laboratory-led team [Q12 Check].
The first version should cover city planning and one indicative neighborhood.
It should not be offered as a bill-impact tool [Q13 Check].

## What we do not know

| Limit | What the evidence shows |
|---|---|
| **Neighborhood hourly error** | No figure was found for a model built without interval data [Q5 Check]. As a warning, one model *trained on* interval data still had mean hourly errors of 28.8% (electricity) and 24.6% (heating) for 2,500 homes [Q1 Check] |
| **Home peaks, best nearby evidence** | After calibration, ResStock was 10% too high in summer and 22% in winter for homes across Baltimore's utility area [Q1 Check] |
| **DC commercial peaks** | By building type, peak-shape error ran from 5% to 56%. This used the 2021 model and data that also helped calibrate it, so new-case error could be larger [Q5 Check] |
| **Sampling error alone** | 95% of draws miss the peak by up to ±28% with 100 unique homes, ±21% with 200, and ±9% with 1,000 [Q4 Check]. Model error comes on top |
| **Heat-pump coverage** | The published ducted heat-pump package covers 797 of DC's 1,259 sample homes (63%), and 49% of those in buildings of five or more units [Q13 Check] |
| **Bill coverage** | Verified distribution charges are about $38 of a $149.69 average monthly bill, about a quarter [Q10 Check]. Gas savings are not yet in the design [Q13 Check] |
| **Load outside the library** | ComStock covers about 63% of commercial floor area nationally; universities, laboratories, and worship are missing [Q3, Q4 Check]. DC's share is unknown |
| **VPP potential** | No DC per-device measurement was found. Participation and per-device values are borrowed [Q7 Check] |
| **Microgrid sizing** | No source quantifies the error from using modelled rather than metered load [Q8] |
| **Adoption** | Stock turnover is accepted practice, not a validated forecast. No DC heat-pump adoption history was found [Q6 Check] |

No use has a supported numeric accuracy limit at either scale [Q13 Check].

## Where findings conflict or were overturned

| Subject | Earlier statement | What stands |
|---|---|---|
| Need for physics | Physics is needed for electrification scenarios | **Overturned.** Brattle did it without building simulation. Physics is better supported for retrofits, bills, and control [Q1 Check] |
| Home matching | About 30 segments, without vintage | **Overturned.** Without vintage, one test group's peak was 22% too high, worse than no matching. Include vintage [Q4 Check] |
| Sample rule | 1,000 homes | **Corrected** to 1,000 *unique library samples* [Q4 Check] |
| DC benchmarking | Annual energy only | **Overturned.** Monthly electricity and gas are published from 2018 [Q3 Check] |
| Federal sales data (EIA-861M) | Has no DC data | **Overturned.** It covers DC, and disagrees with Pepco's filing by about 10% for 2023 [Q5 Check] |
| Home VPP modelling | Start with OCHRE at 15-minute steps | **Overturned.** Start with ResStock's flexibility runs. OCHRE at 15 minutes overstated duration and rebound in a one-home test [Q7 Check] |
| Microgrid survival rule | Requires REopt's single-outage inputs | **False.** Use `min_resil_time_steps` with multiple outages [Q8 Check] |
| Calibration | Q5: vary building inputs. Q13: adjust weights | **Q13 stands** for a fixed library, as judgment; untested [Q13] |
| DC's grid outlook | The city's 2023 Roadmap and Brattle's 2025 study seemed opposed | **Largely resolved.** Both find wide headroom with local overloads [Q12 Check] |
| Version 1 | Smallest useful version includes bill impacts | **Narrowed.** Bill impacts wait for supply charges, riders, and gas [Q13 Check] |

One conflict appears only when findings are read together. The library puts DC
homes at 2.94 TWh a year [Q2]. EIA reports 2.37 TWh and Pepco 2.05 TWh for
2023 [Q5 Check]. The years differ, and apartments on one meter may be classed
differently, so this is a question rather than an error. **It must be explained
before calibration. Open.**

## Decisions for the principal

Every default below is judgment.

**1. Base load: library or measured feeders?**
- *Options:* (a) library only; (b) measured feeder load plus modelled change;
  (c) library now, with measured load replacing it for grid results on arrival.
- *Evidence:* (b) has a direct DC precedent but does not show who wins or loses
  on bills, or place buildings on feeders [Q5 Check, Q13]. Data under a
  non-disclosure agreement could limit publication and AI use [Q13].
- *Default:* **(c)**, and accept a non-disclosure agreement only if derived
  feeder-group results may be published.

**2. Which monthly control total governs?**
- *Options:* EIA-861M; Pepco's monthly filing; Pepco's rate-case forecast.
- *Evidence:* for 2023, Pepco's filing is 14% lower than EIA for homes and 9%
  lower for other customers, cause unknown [Q5 Check]. The rate-case totals are
  forecasts; actual 2026 residential use was running about 12% lower [Q10
  Check].
- *Default:* **EIA-861M for the baseline**, because it has final DC data for
  2018, the library's weather year. Show Pepco's filing as a sensitivity. Use the
  forecast only to replicate a rate case.

**3. What is the minimum sample for reporting a peak?**
- *Options:* 100, 200, or 1,000 unique library homes.
- *Evidence:* see "Sampling error alone" above. No equivalent test exists for
  commercial buildings [Q2 Check, Q4 Check].
- *Default:* **no peak below 100 unique samples; a labelled range from 100 to
  999; a headline value only at 1,000 or more.** Most single neighborhoods
  will show ranges.

**4. What should version 1's electrification case be?**
- *Options:* (a) the published heat pump, leaving 37% of sample homes unchanged;
  (b) lend those homes another home's result; (c) wait for custom simulations;
  (d) add the heat pump water heater, which covers 1,256 of 1,259 [Q13 Check].
- *Default:* **(a) plus (d)**, labelled "partial heating electrification", with
  coverage printed on every result. Custom simulations follow.

**5. Which test neighborhood, and which microgrid site?**
- *Evidence:* downtown customers sit on an interconnected network and cannot be
  assigned to one feeder [Q9 Check]. A microgrid serving several customers is a
  public utility in DC; being a campus or having one owner does not by itself
  avoid that [Q8 Check].
- *Default:* **choose them separately:** a neighborhood on radial feeders, and a
  one-customer, one-meter microgrid site whose owner will share meter data.

## Data requests only the principal can make

Ranked by value.

| # | Ask | For | Unlocks |
|---|---|---|---|
| 1 | **Pepco** (directly, or through Formal Case 1182) | 2024 hourly load by feeder and substation; customer counts by class; **feeder-to-substation table**; building- or block-to-feeder table; ratings; transfer dates; solar per feeder; permission to publish derived results | The only route found to a local hourly check; grid results below city level; headroom, if ratings are included [Q5 Check, Q9 Check, Q13] |
| 2 | **Pepco** | Why its monthly filing is below EIA-861M; how one-meter apartment buildings are classed | Settles the control total [Q5 Check] |
| 3 | **Pepco** | Count of bills by usage and load-factor band; Exhibit E-12 class load curves as numbers | Bill distributions; class hourly check [Q10] |
| 4 | **DOEE** | Roadmap building types and GIS files; Clean Energy DC workbook; Zero Cities DC stock assessment; any audit records in aggregate | Less stock-building work; equipment evidence [Q3, Q12 Check] |
| 5 | **Site owner** | Meter data and critical services for one microgrid site | Moves from screening to early feasibility [Q8 Check] |
| 6 | **DDOT or the DC GIS office** | The "PEPCO Feeder" line layer and its terms | Mapping by nearest line; the old service no longer responds [Q9 Check] |
| 7 | **PSC staff** | The workbook error below; the carbon value to use; status of the VPP and microgrid pilots | Safe use in filings [Q11 Check] |
| 8 | **DC Sustainable Energy Utility and permit office** | Heating replacement and program counts | A local cap on replacement rates [Q6] |

## The error in the PSC benefit-cost workbook

An independent check **confirmed** an error in the Commission's draft Excel
model, version 20250218.03. The electricity CO2 rates it prices for 2025–2028
are exact copies of its 2030, 2035, 2040, and 2045 rates, and 2029 carries the
implied 2050 rate. Avoided CO2 value is understated by **41–68%** in those
years. For equal yearly savings, that is about 34% over 2026–2035 and 20% over
2026–2045 [Q11-workbook-verification].

*Limits.* The cause (a pasting error) is an inference. The rates were not
compared with NREL's source data. No real program was tested, and gas CO2 was
not checked. Whether the Commission already knows is not established: the docket
was not searched. The workbook's NOx and SO2 rates are also unsuitable, since
they describe the small amount of generation inside DC [Q11 Check].

*Consequence.* Do not use the workbook in a filing without raising this with
PSC staff, and do not treat a match to its totals as proof our version is right.

## Excluded or unverified

- **No finding was excluded.** All thirteen passed with corrections.
- **Unconfirmed or not checked:** the Berkeley Lab statement on simulated bills
  [Q10 Check]; Berkeley Lab's Sacramento and Fort Collins feeder work [Q5
  Check]; federal guidance figures behind [Q1]'s coverage and gas advice.
- **Not to be quoted:** NREL's monthly and hourly Fort Collins errors [Q1 Check];
  Oak View as proof for mixed-use neighborhoods [Q2 Check]; Chicago's 1.1% bias
  without its 51% building-level spread; $300,000 as the Roadmap's cost
  [Q12 Check]; the Roadmap's 3,650 MW peak as a control total [Q6 Check].
- **Leads only:** measure-cost data for DC [Q11 Check]; the St. Elizabeths
  microgrid [Q8 Check]; MIT's GLOBI tool [Q2 Check].
- **Not obtained:** the second proposed DC microgrid rule [Q8 Check]; Pepco's
  live feeder maps [Q9 Check].

The build is set out in `synthesis/model-specification.md`.
