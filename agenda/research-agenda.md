# Research agenda

**Status: scope set; questions in draft — not approved.**

## Scope (set by the principal, 2026-12-23)

- **Purpose.** A community energy model that serves: decarbonization
  planning; grid load impacts of electrification; program design and
  targeting; resilience; a community virtual power plant (VPP); a community
  microgrid; and bill impact analysis arising from regulatory proceedings.
- **Scale.** Neighborhood and city-wide.
- **Sectors.** Residential, multifamily, commercial, and institutional.
- **End product.** A method and tool recommendation, and a specification
  for a working model.
- **Place.** A transferable method for any US community, with Washington,
  DC as the test case.
- **Data.** Public data, aggregated utility data, and grid data (feeder
  maps, hosting capacity, substation load). No customer-level interval data.
- **Tools.** Open-source only.
- **Builder.** The principal, working with AI agents. The specification must
  be buildable without an engineering team.
- **Time.** Six hours from 2026-12-23 for the research and recommendation.
- **Coverage.** All questions, with most effort on the six that most shape
  the specification: Q1, Q2, Q3, Q5, Q7, Q10.
- **Computing.** Laptop for testing; cloud for full runs.

## Candidate questions (draft, for the principal's edits and approval)

| ID | Question | Priority | Status |
|---|---|---|---|
| Q1 | What modelling approaches exist for community-scale building energy (top-down, bottom-up physics-based archetypes, data-driven, hybrid), and which fit a model that must serve planning, VPP, microgrid, and bill-impact uses at once? | | draft |
| Q2 | Which open-source tools and platforms are available (for example ResStock, ComStock, URBANopt, OpenStudio/EnergyPlus, CityBES, CEA, OCHRE, REopt, OpenDSS), how do they compare on inputs, outputs, resolution, skill and computing needed, and can one person with AI agents run them? | | draft |
| Q3 | What public data characterizes a building stock across the four sectors (assessor and parcel records, footprints, LiDAR, census and housing surveys, benchmarking disclosures), and what are its gaps and quality problems? Test case: what DC publishes. | | draft |
| Q4 | How are building archetypes or segments defined and assigned to real buildings, and how many are needed at neighborhood versus city scale? | | draft |
| Q5 | How can a model be calibrated and validated without customer-level interval data, using aggregated utility data, benchmarking data, and feeder or substation load, and what accuracy is achievable at each scale? | | draft |
| Q6 | How are measures and scenarios (efficiency, electrification, solar, storage, electric vehicles, demand flexibility) represented, including adoption over time? | | draft |
| Q7 | What does a community VPP require of the model (hourly or sub-hourly flexible load and distributed resource dispatch, aggregation, program and market rules), and which open tools provide it? | | draft |
| Q8 | What does community microgrid analysis require (critical loads, islanding, sizing of generation and storage, resilience value), and which open tools provide it? | | draft |
| Q9 | How are building loads mapped to feeders and substations, and what can be done with public hosting-capacity and feeder data alone? | | draft |
| Q10 | How is bill impact analysis done for regulatory proceedings (customer-class and segment load shapes, tariff engines, rate design and cost-shift tests), and what must the model produce to support it? Test case: Pepco DC tariffs and DC Public Service Commission proceedings. | | draft |
| Q11 | How do building-level results roll up to emissions, cost, and equity outputs? | | draft |
| Q12 | What have comparable communities and utilities built, at what cost and effort, and what went wrong? | | draft |
| Q13 | What architecture, data model, and upkeep does a working model need so that one person with AI agents can build, run, and update it? | | draft |

## Status of questions

As of 2026-12-23. All 27 files passed their independent check **with corrections**; the answers below include those corrections. The webinar note (`methods/M3b-zero-cities-webinar.md`) is unchecked and has no row, because the video has not been watched. The "draft" labels in the table above predate this work.

| ID | File | Check verdict | Answer in one sentence, as corrected |
|---|---|---|---|
| Q1 | `findings/Q1.md` | Passed with corrections | Use a layered hybrid built on the published ResStock and ComStock profiles. This is a reasoned judgment: no family of methods is proven more accurate, and physics simulation is not strictly required for electrification planning. |
| Q2 | `findings/Q2.md` | Passed with corrections | The published ResStock and ComStock profiles, re-weighted to local records, are the right open base for one person; DC's home sample is too thin below city level or by housing type, and OCHRE is usable only once known faults are fixed. |
| Q3 | `findings/Q3.md` | Passed with corrections | Local assessor files give location, use, area and age well, but envelope and equipment must be filled in; DC also publishes *monthly* electricity and gas for about 2,600 and 2,100 large buildings. |
| Q4 | `findings/Q4.md` | Passed with corrections | Match buildings to library samples on type, heating fuel, floor area *and age*, draw many different samples, and add them up; the library has no institutional types, and matching has not been tested against meters. |
| Q5 | `findings/Q5.md` | Passed with corrections | Fit monthly energy by customer class, then test the hourly shape. The 10–35% peak error applies to commercial types only (some are worse), federal monthly sales data does cover DC, and nobody has published an hourly error for a neighborhood. |
| Q5a | `findings/Q5a-pepco-hourly-class-load.md` | Passed with corrections | Pepco's public supplier site gives hourly settlement estimates for three DC classes since March 2020, enough for a citywide hourly check but not a neighborhood one; the reuse terms are unread. |
| Q6 | `findings/Q6.md` | Passed with corrections | Represent each measure as a building state and each scenario as the share of buildings in each state, with equipment replaced as it wears out; some heat-pump-plus-envelope and full-electrification states need custom runs, and DC lacks the history for a simple solar adoption fit. |
| Q7 | `findings/Q7.md` | Passed with corrections | A VPP needs its own layer for flexible load and program rules: screen homes with ResStock's flexibility runs, then use OCHRE at one-minute steps for duration. No DC VPP was found operating, and rules for taking part in the PJM market are not in force. |
| Q8 | `findings/Q8.md` | Passed with corrections | Microgrid work needs hourly load by end use, with critical load in tiers; REopt suits sizing and can force survival of outages, but does not cover several buildings joined by wires, and serving several customers can make the owner a public utility in DC. |
| Q9 | `findings/Q9.md` | Passed with corrections | Map buildings to the nearest line and check at substation level, never to a single feeder downtown; the check cannot run until a feeder-to-substation table is obtained. |
| Q10 | `findings/Q10.md` | Passed with corrections | Filed billing quantities × rates reproduce Pepco's distribution bills to the cent, but distribution is only about a quarter of a home bill; supply and surcharges are unverified and the 2026 filed totals are forecasts. |
| Q11 | `findings/Q11.md` | Passed with corrections | Use average emission factors for inventories and long-run marginal factors for lasting changes, and report income by area, not address; do not reuse the 2025–2029 CO2 values in the DC Commission's draft workbook, which are wrong (`findings/Q11-workbook-verification.md`). |
| Q12 | `findings/Q12.md` | Passed with corrections | No precedent found serves all the uses at once; DOEE's Roadmap is the closest for DC, and Zero Cities also assessed DC's stock. That one person can build this is a judgment. |
| Q13 | `findings/Q13.md` | Passed with corrections | Plain files, with profiles × weights, run on a laptop; the published heat-pump case covers only 63% of DC sample homes, bills cover distribution only, and the data model needed added tables and numeric accuracy limits. |
| M1 | `methods/M1-end-to-end-method-guide.md` | Passed with corrections | Nine steps run from scope to uncertainty; a few cases link annual error to building descriptions and hourly error to load shapes, but no source divides the error by step. |
| M2 | `methods/M2-case-methods-labs-and-consultancies.md` | Passed with corrections | Real studies either simulate the stock, start from measured load and add change, or multiply area by typical use; the evidence favors measured load plus change, while simulating that change is a judgment. |
| M3 | `methods/M3-case-methods-cities-and-universities.md` | Passed with corrections | Building-by-building models predict single buildings poorly, though totals can fit; Clean Energy DC's area × typical use, adjusted to utility totals, transfers most easily but is annual only. |
| M3a | `methods/M3a-zero-cities-stock-method.md` | Passed with corrections | Zero Cities is an annual spreadsheet inventory: metered energy where held, otherwise area × typical use. It reports no calibration, error or hourly load, and its DC charts are undated. |
| M4 | `methods/M4-method-physics-based-archetypes.md` | Passed with corrections | Draw synthetic buildings from linked tables, simulate, weight (a count of buildings) and add by hour; ComStock's 2018 profiles do not share one local weather, and sample size drives neighborhood peaks. |
| M5 | `methods/M5-method-statistical-and-data-driven.md` | Passed with corrections | Monthly fits typically predict a DC building's next year within 10–12%; records explain about 40% of differences between buildings. Zip-size areas typically miss by 6–8%, and 20% or more in bad cases, before floor-area error. Nothing here gives an hourly shape. |
| M5a | `methods/M5a-syncity-paper.md` | Passed with corrections | SynCity is a real precedent for the structure, with 6.41% error on held-out hours for citywide shape, but it tested only 1,000 hours and nothing hourly below city level, by season, or at peak. |
| M6 | `methods/M6-method-measured-load-plus-change.md` | Passed with corrections | Measured load, minus replaced uses, plus growth and new device shapes, is sound for grid questions but not for single buildings or bills; no finished forecast found states its accuracy. |
| M7 | `methods/M7-method-hybrid-and-calibration.md` | Passed with corrections | Use weights for building counts, limited output factors for energy, and a visible remainder. Settle the unit count first. The Check's view that the home gap was mostly a count was later overturned: it is energy per home (`synthesis/check-residential-gap.md`). |
| M8 | `methods/M8-use-method-vpp-potential.md` | Passed with corrections | Count devices × kW × enrolment, dispatch with payback, then value; enrolment moves kW most, and ties with capacity price for dollars. DC's framework looks first to the societal test, then the total resource cost test. |
| M9 | `methods/M9-use-method-microgrid-feasibility.md` | Passed with corrections | Screen law and grid connection first, then set critical load, size, and test every outage start hour in a loop; whether a generator is allowed changes the answer greatly, and no resilience value is generally accepted. |
| M10 | `methods/M10-use-method-bill-impact.md` | Passed with corrections | Share revenue among classes, set rates, then compute each bill twice; matching class and block totals is necessary but does not show who pays more. |
| M11 | `methods/M11-use-method-electrification-load-forecasting.md` | Passed with corrections | Nine steps run from weather to equipment ratings, modelling heat need, capacity, efficiency and backup by home type over many weather years. DC's one-in-ten-year cold is nearer 6°F than 10°F, and Brattle's growth figures conflict. |

## Open questions and data requests

Compiled from the Check sections, `synthesis/red-team-3.md` and `synthesis/check-residential-gap.md`. The Pepco list also draws on the request table in `methods/M6-method-measured-load-plus-change.md`.

### Requests only the principal can make

| # | Who | What to ask for | What it would unlock |
|---|---|---|---|
| 1 | Pepco | Hourly load by feeder and by substation for 2024, plus earlier years (2018 if held), with units and flags for estimated values. If only one thing is given, the 41 substations' hourly load | Every neighborhood hourly result, and the only real test of one (Q5, M6) |
| 2 | Pepco | Feeder-to-substation table, network flags, switching log, seasonal ratings, solar and customers by feeder | The substation check on building mapping; the overload test (Q9, M6) |
| 3 | Pepco | For its public hourly page: class definitions, whether values are metered or estimated, treatment of losses and solar, and permission to reuse | Publishing the class curve or anything drawn from it (Q5a) |
| 4 | Pepco | Whether vacant homes hold accounts; how many master-metered apartments sit on residential and on commercial schedules | The home count, true use per home, and no double counting of apartments (residential gap check, red team 3) |
| 5 | Pepco | Customers by kWh band and season, and by kW and load factor; why the filed figures and the public sales data differ | Who pays more under a new rate, not just the class average (Q10, M10) |
| 6 | Pepco | Measured kW per device from its load control program | VPP potential based on DC results, not borrowed ones (Q7, M8) |
| 7 | Pepco and Brattle | Which growth figure is right (52% by 2040, or 2.3% a year); weather basis; any test against past load; treatment of solar | Whether the 2025 study can be used as a benchmark (M2, M11) |
| 8 | DOEE | Clean Energy DC workbook; Roadmap building types and model data; the DC Zero Cities building file, with its base year | A second, independent count of DC's stock and heating equipment (Q12, M3, M3a) |
| 9 | Architecture 2030 | The Zero Cities spreadsheet and DC file; sources for its typical energy use; why its DC charts disagree; any check against utility data | Reuse of the method, and a judgment on its DC numbers (M3a) |
| 10 | USDN or Architecture 2030 | The December 2020 webinar recording and the workbook shown, or have someone watch and save it | Closes the one unread Zero Cities source (M3b) |
| 11 | DC Public Service Commission staff | Correction of the 2025–2029 CO2 values in the draft benefit-cost workbook; avoided-cost inputs; outcomes of the VPP and microgrid pilots, the second proposed microgrid rule, and the grid data working group (FC 1182) | DC cost tests; current rules for VPPs and microgrids (Q7, Q8, Q11) |
| 12 | DC's GIS office or transport department | The "PEPCO Feeder" map layer: whether it still exists, its date and terms | Feeder lines directly, in place of inference (Q9) |
| 13 | Washington Gas, DOEE | Annual and monthly gas by class for areas smaller than the city | A check on heating load below city level (Q3, Q5) |
| 14 | GSA, universities, district energy plants | Annual energy and steam by building | Federal and campus buildings, and plant efficiency, now untested or assumed |
| 15 | A building or campus owner | Meter data, critical services, electrical one-line diagram | A first real microgrid study, and the sizing error from modelled load (Q8, M9) |
| 16 | The SynCity authors | Hourly results for the held-out hours, code, and its licence | Whether the method holds at peak and in other seasons (M5a) |
| 17 | DC utility counsel; a rates expert; a licensed power engineer | Reuse of Pepco's page; when a microgrid becomes a utility; review before contested or design use | Safe use in proceedings and with clients (Q5a, Q8) |

### Decisions waiting for the principal

Raised by red team 3. The recommendation's own decision table (`synthesis/recommendation.md`) carries the full list.

- Whether to take down the derived Pepco figures already in this repository, until its terms are read.
- What happens if a locked test fails.
- Whether to give up bill spreads if version 1B is dropped.
- Who may see results marked "trial only".

### Still unanswered, with no request needed

| Question | What would answer it | Source |
|---|---|---|
| Which weather year can the hourly city result use? | A passed weather test, after correction 1 in red team 3. The locked test needs Pepco's page after winter 2026–27 and summer 2027 | Red team 3 |
| How wrong is the size-based estimate in buildings under 25,000 sq ft? | Scoring that band on its own; the reviewer saw misses of about a third in 91 buildings | Red team 3 |
| Does matching buildings to library samples work against real meters? | A test on DC's benchmarked buildings | Q4 |
| Which end uses make the library run high in DC homes? | Unknown; no public source found | Residential gap check |
| How many homes did DC have in 2018, and are federal sales figures net of solar? | Census and federal energy pages that were blocked | Residential gap check |
| How large is the hourly error in a neighborhood? | Nobody has published one; needs request 1 | Q5, M5a |
| Can OCHRE represent shared heating in DC apartments? | Not today: no support for central heating or hot water | Q2 |
| What does FEMA now use to value avoided outages? | Its current guidance, which was blocked | M9 |

## Decisions log

| Date | Decision |
|---|---|
| 2026-12-23 | Purpose, scale, sectors, and end product set. |
| 2026-12-23 | Method to be general with Washington, DC as test case; public, aggregated utility, and grid data only; open-source tools only; built by the principal with AI agents. |
| 2026-12-23 | Six hours maximum; all thirteen questions, the six most consequential first; laptop for testing, cloud ultimately. All agents run on Opus. |
| 2026-12-23 | Methodology studies M1–M11 approved and run; all checked. |
| 2026-12-23 | **Measured data has two roles** (principal's direction): large-building annual energy (benchmarking) and measured grid load are used (1) to calibrate the synthetic model, and (2) to replace synthetic data wherever measured data is available. Synthetic profiles fill what is not measured. |

| Date | Decision (continued) |
|---|---|
| 2026-12-24 | Pepco DC public data survey (series D) approved: annual reports, all filings of the last 2–3 years, the MEDSIS back files; combine into one account of what is public. |
| 2026-12-24 | Time limit lifted: work continues without stopping for approvals until at least 6 am Eastern on 2026-12-24, ending in one report to the principal. |
| 2026-12-24 | Repository history left as it is: earlier commits that hold map-derived atlas tables and single permit addresses are not erased. Pepco map reuse terms remain unread. |
