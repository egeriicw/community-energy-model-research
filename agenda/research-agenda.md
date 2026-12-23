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

## Decisions log

| Date | Decision |
|---|---|
| 2026-12-23 | Purpose, scale, sectors, and end product set. |
| 2026-12-23 | Method to be general with Washington, DC as test case; public, aggregated utility, and grid data only; open-source tools only; built by the principal with AI agents. |
| 2026-12-23 | Six hours maximum; all thirteen questions, the six most consequential first; laptop for testing, cloud ultimately. All agents run on Opus. |
| 2026-12-23 | Methodology studies M1–M11 approved and run; all checked. |
| 2026-12-23 | **Measured data has two roles** (principal's direction): large-building annual energy (benchmarking) and measured grid load are used (1) to calibrate the synthetic model, and (2) to replace synthetic data wherever measured data is available. Synthetic profiles fill what is not measured. |
