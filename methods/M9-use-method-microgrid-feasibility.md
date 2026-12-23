# M9 — Use-specific method: community microgrid feasibility

**Prompt:** `prompts/M9-use-method-microgrid-feasibility.md`
**Date:** 2026-12-23
**Check status:** passed with corrections

## Answer
A community microgrid feasibility study decides which services must stay on, for how long, and at which sites. It then builds hourly loads, finds the least-cost equipment that serves those loads through chosen outages, and tests that design against an outage starting in every hour of the year. Electrical, legal, and benefit-cost checks follow.

The hypothesis is **supported, with three changes**:

1. **Legal and interconnection limits come before sizing, not after.** Sandia's method puts policy limits in its first phase [S1].
2. **No dollar value of resilience is generally accepted** [S2, S3]. Show survival first and dollars as a range.
3. **Whether a fuelled generator is allowed matters as much as the critical load.** It dominated cost in the worked example here. At a Maine fire-station hub, a 20 kW generator raised energy availability from 87.7% to 99.4% for about $25,000 more capital [S4].

In the example, the critical-load rule and the outage length moved battery size by 52% and 103%. A 30% change in battery price did not move its energy size at all.

## Confidence
- **High** on the sequence and the optimization: read in two Sandia method documents, three applied studies, and REopt's source code.
- **Medium** on valuation. The main review dates from 2022, and FEMA's current values were not opened.
- **Low to medium** on stage cost and duration outside New York and Wisconsin. State program pages were blocked, so those figures come from search extracts and are marked **lead**.
- **Low** on the sizing error caused by unmetered loads. I found no published measurement.

## Terms
- **Critical load:** the hourly demand that must be served in an outage.
- **Islanding:** running while disconnected from the grid.
- **Design basis threat:** the event the system must withstand, with its duration.
- **Survivability:** the share of outage start times for which critical load is fully served for a given duration.
- **Value of lost load:** dollars of harm per kWh not served.
- **Customer damage function:** harm as a function of outage duration, not a flat rate.

## The method, step by step

The order below is my synthesis (judgment). It rests on Sandia's two-phase conceptual method [S1], Sandia's fuller design method [S5], and the practice in [S4, S6, S7].

| Step | Goes in | Operation | Comes out | Modeller's choice |
|---|---|---|---|---|
| 1. Goals, boundary | Map, stakeholders, outage history | Draw the boundary; list services | Site list, service list | Which buildings |
| 2. Legal and grid screen | Ownership, meters, streets, hosting capacity | Assign regulatory class; ask the utility about limits | Go, change, or stop | One meter or several |
| 3. Outage scenarios | Threats, past events | Rank by likelihood and harm; set durations | Outage set with frequencies | Worst case or a spread |
| 4. Hourly loads | Bills, area, building type, weather | Scale an hourly shape to annual or monthly energy | 8,760 values per building | Shape source, weather year |
| 5. Critical load | Step 4 by end use; services | Apply a tier rule to each end use | Hourly series by tier | What is kept, and when |
| 6. Sizing | Steps 3–5, tariff, costs, site limits | Minimize life-cycle cost, subject to serving critical load | Sizes, dispatch, cost | Hard requirement or priced shortfall |
| 7. Survivability | Sizes, charge levels, loads | Simulate an outage from every hour | Survival curve | Pass mark; equipment failure |
| 8. Electrical check | One-line diagram, sizes | Power flow, protection, island study | Upgrades, extra cost | How much now, how much later |
| 9. Ownership and tariff | Class, tariff, revenue | Cash flow for each party | Who pays, who benefits | Business model |
| 10. Benefit-cost | All of the above | Compare with a base case; value resilience | Ratio or net value, with a range | Whose benefits count |

The study loops. If no design works, Sandia sends the team back to phase one [S1].

### Steps 1–3: boundary, limits, outages
**Boundary.** Sandia starts with the area, the stakeholders, and the services wanted. The critical-load review can then redraw the boundary, for example when a hospital depends on a water plant outside it [S1].

**Legal screen.** In DC this step can end the study. A microgrid serving several customers is treated as a public utility. The campus class covers one customer on one meter (Q8, Check). Multi-customer systems also face limits on crossing public streets in most jurisdictions (Q8, Check).

**Outages.** For each threat, record likelihood, severity, and restoration time. Where the threat is rare, Sandia accepts a "reasonable worst-case estimate" [S1]. One worked military case ranked these [S5]:

- a 3-day outage from extreme rain, once in 50 years;
- a 4-hour equipment failure, once in 15 years;
- a 1-hour heat brownout, once in 1.5 years.

Stakeholders designed for at least three days.

**Error here.** Utility reliability averages usually leave out major storms [S4]. New York's guidance used such figures, which understates resilience value [S8]. Check them against the community's own outage record.

### Step 4: hourly loads without interval meters
Metered hourly data is the best source [S1]. Without it, published studies do this:

1. **Get annual or monthly kWh** from bills. If there are none, multiply floor area by energy intensity for that building type.
2. **Spread it over 8,760 hours** with a reference building shape:

   `load(h) = annual kWh × shape(h) ÷ sum of shape`

3. **Split out heating and cooling.** Estimate heating from fuel use or degree-days, then divide by heat-pump efficiency if it will be electrified.
4. **Add planned changes**, such as vehicles or a renovation.

**Real case: three-building hub, Southwest Harbor, Maine** [S4]. The hub joins a town office with police station (8,400 sq ft), a pharmacy (4,800 sq ft), and a library (10,100 sq ft).

- Only the town office's bills were available. The other two were scaled by floor area and national survey intensity.
- REopt supplied the hourly shape.
- Heating was estimated from survey fuel intensity and degree-days, then converted at a heat-pump efficiency of 3.

Another hub in the study had no meter or fuel data, so its load came wholly from survey averages: 7,000 sq ft × 13.2 kWh = 92,400 kWh a year [S4].

**Error here.** Survey averages give energy, not a load profile [S1]. The largest US calibration study implies hourly errors of roughly 10–35% by commercial building type at city scale, with worse cases (Q5, Check). One building could be worse (judgment). The Wisconsin authors call interval data "vital" when backup power is required, or else an estimate calibrated to actual use [S6].

**Check.** Match monthly bills. Compare peak kW with billed demand. Then rerun steps 6 and 7 with loads 10% and 25% higher.

### Step 5: critical load
Two methods are in use.

**Flat fraction.** `critical(h) = f × load(h)`. A 2026 laboratory study for a California utility site used 35% of building load plus 80% of vehicle charging, both supplied by the owner [S7]. This suits screening only (Q8).

**End-use tiers.** `critical(h) = Σ over end uses of keep-fraction(end use, tier) × load(end use, h)`. The procedure:

1. List the services the site must provide, by outage length.
2. For each service, name the rooms and equipment.
3. Place each end use in a tier. Wisconsin used three: always on; on if tier 1 is not threatened; everything else [S6].
4. Set a keep-fraction for each end use and tier, with facility staff.
5. **Reset the schedule.** A hub open all night does not follow its normal timetable (judgment).
6. Confirm that the wiring can separate the tiers. If it cannot, the whole panel is critical (judgment).

**Error here.** This is the least measured input. Tier names and shares are not standard (Q8). Common mistakes (judgment):

- applying a flat fraction to a building that will change use in an outage;
- counting existing heating as electric when it burns gas, or forgetting the fans and pumps;
- leaving out starting current for motors, which hourly energy models do not see.

**Check.** Walk through with facility staff, then submeter key circuits before design.

### Step 6: what the optimizer does
REopt is the reference because its code is open (Q8). In plain terms:

**It chooses** the size of each technology, and what each does in every hour.

**It minimizes** life-cycle cost [S9]:

`capital + present value of (maintenance + fuel + utility bill) − incentives`

With several outages modelled, it adds `expected outage cost + islanding upgrade cost + outage fuel` [S9].

**Subject to:**

| Constraint | Meaning |
|---|---|
| Hourly balance, grid on | Grid + solar + generator + battery discharge = load + charging + export + curtailment |
| Hourly balance, grid off | The same without the grid; load becomes **critical load** |
| Battery | Charge now = charge before + efficiency × charging − discharging ÷ efficiency; limited by kW and kWh |
| Site | Solar no larger than roof or land allows |
| Fuel | Outage fuel no more than the tank holds |

Because sizes and dispatch appear as linear terms with some yes/no choices, the problem is a mixed-integer linear program.

**Two ways to model outages** [S9]:

- **One fixed outage.** The user gives start and end hours. Critical load *must* be met. The model knows the outage is coming, so the battery can charge beforehand.
- **Many outages.** The user gives start times, durations, and probabilities. Shortfall is allowed but priced:

  `unserved(h) = critical load(h) − on-site supply(h)`

  A separate setting, `min_resil_time_steps`, forces zero shortfall for a set number of hours (Q8, Check). Charge at the outage start cannot exceed the level in normal operation.

**Three traps, from my reading of the code** [S9]:

1. **Outage cost is counted every year.** Probabilities must sum to 1, and the cost is multiplied by a multi-year present-value factor. A one-in-ten-year outage entered at full value is therefore overstated about tenfold. Scale the value of lost load by the true frequency.
2. **The cost used is the worst start time**, not the average.
3. **The default value of lost load is $1 per kWh.** That is a placeholder.

**An alternative.** Sandia's toolkit does not return one least-cost answer. It searches a menu of sizes against random outages and equipment failures and returns the trade-off frontier between cost, availability, and renewable share [S4]. The toolkit is not confirmed open-source (Q8). The idea can be copied by running REopt over a grid of requirements.

**Error here.** Perfect foresight makes results an upper bound. The California study also left out islanding hardware and utility upgrades [S7]; check for the same omission elsewhere.

### Step 7: survivability
**Operation** [S9]. For each of 8,760 start hours:

1. Set the battery to its normal charge level for that hour.
2. Subtract solar output from critical load.
3. Serve the rest from the generator, within its size and fuel, then the battery.
4. Charge the battery from any surplus.
5. Stop at the first hour not fully served. Record the hours survived.

Then: `survival probability(d) = starts surviving at least d hours ÷ 8,760`.

**Equipment failure.** A second REopt function treats generators as working or failed and updates the odds hourly. In plain form:

`P(generator runs t hours) = availability × (1 − failure to start) × (1 − 1/MTTF)^t`

MTTF is mean time to failure. Using the laboratory's inputs of 99.5% availability, 0.94% failure to start, and 1,100 hours [S7], my calculation gives **92% for 72 hours**. Two independent generators, each able to carry the load alone, give 99.4%.

**Real case: the bill-optimal design is not a resilient one** [S7]. Results for the California building meter:

| Design | Solar and wind (kW) | Battery (kW / kWh) | Net present value | Longest outage survived at ≥95% |
|---|---|---|---|---|
| Lowest cost | 167 | 45 / 323 | $431,736 | 1 hour |
| 48-hour requirement | 211 | 103 / 994 | $314,719 | 48 hours |

Raising the inverter from 100 to 250 kW with 609 kWh left 48-hour survival at 88%. A second battery took it to 96%. Energy, not power, was the limit.

**Choose the measure with care.** "Survival" fails a design for one missed kWh. "Energy availability" averages over the outage: in the Maine hub, 98.3% against 99.6% was about 94 minutes more service in five days, for about $0.5 million [S4]. Report both.

### Step 8: electrical design and interconnection
Sizing treats all buildings as one point. This step asks whether the wires, switches, and protection agree.

- **Conceptual design** is 10–20% complete: feeders and switches sketched, major equipment sited [S1]. Options include a new dedicated feeder, reconfiguring an existing one, or shedding non-critical buildings [S1].
- **Final conceptual design** is about 30% complete and adds steady-state and dynamic simulation, before an engineering firm takes over [S5].
- **Utility studies.** California's program pairs an interconnection study with a microgrid island study **(lead, L4)**.

Raise interconnection at step 2 and study it here. The laboratory study lists utility upgrades as a cost still to come [S7].

**What public data cannot do:** building-level wiring, protection settings, and fault levels are not public (judgment; see Q9). Our model stops before this step.

### Step 9: ownership and tariff
For each party, compute yearly cash flow: energy sold, bills avoided, standby charges, grid services, and debt. The main forms are owner-operated, third-party, and mixed [S1]. DC questions that decide the result are the regulatory class, standby charges, and the pilot's rule that customers pay no more than comparable Pepco default service (Q8). Bill mechanics belong to M10.

### Step 10: benefit-cost
1. **Define the base case.** Usually this is today's grid plus any existing generators.
2. **State whose view it is:** owner, ratepayers, or society.
3. **Present the bill-only result first.**
4. **Add resilience:** `annual value = Σ over outage types of (outages per year × harm avoided per outage)`.
5. **Subtract what the design still fails to serve.**
6. **Report the break-even value:** the dollars per kWh at which the project pays.

## Valuing resilience

| Method | How it works | Suited to | Limits | Where accepted |
|---|---|---|---|---|
| **Physical measures only** | Survival, critical kWh served, people served | Every study | No dollars | No regulator had used a quantitative resilience value to decide on a microgrid as of 2022 [S2] |
| **Constant value of lost load** | $/kWh × unserved kWh | Sensitivity tests | Published range $1–$300 per kWh [S3] | Common in research, not a standard |
| **ICE Calculator (LBNL)** | Survey-based damage functions by customer class, usage, and duration | Local outages up to 24 hours | Not designed for outages over 24 hours or wide areas [S10] | Industry standard for short outages [S2]; used in NY Prize |
| **Facility damage function** (NREL calculator) | Fixed + hourly + spoilage costs from the owner's own answers | One building or campus | Self-reported; excludes the wider community | Owner decisions |
| **FEMA benefit-cost** | People × days × standard value, plus lost police, fire, and medical service | FEMA grants | Assumes harm is proportional to people and days, with no escalation [S11] | FEMA mitigation grants, which must show cost-effectiveness [S2, S11] |
| **ICE + FEMA** (New York) | ICE for businesses, FEMA for emergency services | Mixed public and private hubs | Risk of double counting | NY Prize [S2] |
| **Social burden** (Sandia) | Effort to reach services ÷ ability to reach them | Choosing sites fairly | Not in dollars | Pilots; used in Maine [S4] |
| **Regional economy models** | Lost output spreads between sectors | Long, wide outages | Costly; not additive to the methods above | Research; one NY Prize test [S2] |

**Damage-function form** [S3]: `cost(d) = fixed + flow × d + spoilage(d)`. For a Miami office with half its load critical, using this form rather than an equal flat rate raised optimal solar by 13% and battery by 16% [S3].

**Current ICE averages** (2025 dollars, [S10]):

| Outage | Residential, per event | Residential, per kWh unserved | Non-residential, per event | Non-residential, per kWh unserved |
|---|---|---|---|---|
| 2 hours | $10.91 | $5.03 | $3,571 | $100 |
| 8 hours | $26.62 | $3.07 | $7,708 | $52 |
| 24 hours | $56.66 | $2.18 | $13,878 | $31 |

The value per kWh falls as the outage lengthens, so one flat figure cannot serve both short and long outages.

**FEMA's figure.** A 2019 FEMA presentation gives $148 per person per day for electricity [S11]. Search extracts show $174 in later guidance **(lead, L5)**. Confirm the current value before any grant work.

**Regulators.** Maryland rejected community microgrids proposed by Pepco and BGE, citing unquantified or uneven ratepayer benefits. Pepco had used the ICE Calculator and conceded it could not cover long outages. Illinois approved ComEd's Bronzeville project without a quantified value, citing learning benefits [S2]. The lesson for DC: a dollar figure alone did not carry Pepco's case next door.

## Worked example: three-building hub (illustrative)
**Everything here is invented** except the equipment prices, which come from [S7] before incentives. I built the hourly loads, weather, and solar as synthetic series. I then wrote and ran a simplified version of steps 4–7 with the open HiGHS solver. It is **not** a REopt run and not a DC estimate.

**Site.** One owner, one meter. Solar limit 300 kW. Energy $0.13/kWh, demand $12/kW-month, export $0.05/kWh. The analysis runs 25 years at a 6.24% discount rate.

| Building | Area (sq ft) | Annual kWh | Normal average kW | Tier 1 average kW | Tier 2 average kW |
|---|---|---|---|---|---|
| Recreation center (refuge) | 25,000 | 300,000 | 34.2 | 3.6 | 11.6 |
| Library (closed in outage) | 15,000 | 180,000 | 20.5 | 1.0 | 0.0 |
| Clinic | 5,000 | 80,000 | 9.1 | 1.1 | 6.1 |
| **Total** | 45,000 | 560,000 | 63.9 | 5.7 | 17.6 |

**Critical load.** Example rule for the recreation center: keep all refrigeration, 50% of cooling, 50% of heating, 40% of ventilation, 33% of lighting, 30% of plug load, and 50% of hot water. For simplicity the example keeps the normal daily timetable, which step 5 warns against for a real hub. Tiers 1 and 2 together come to **36%** of normal energy, against 50% under the flat rule.

**Sizing.** Critical load must be fully met for 85 outage start times, including the 25 hardest. Survival is then tested from all 8,760 hours, with equipment assumed not to fail.

| Case | Solar (kW) | Battery (kW / kWh) | Generator (kW) | Capital | Net present value | Survives 24 h | Survives 72 h |
|---|---|---|---|---|---|---|---|
| Bills only, no resilience | 107 | – | – | $236,000 | +$30,000 | 0% | 0% |
| Tiers 1+2, 24 h | 249 | 68 / 598 | – | $988,000 | −$464,000 | 87% | 72% |
| **Tiers 1+2, 72 h** | 300 | 85 / 1,211 | – | $1,274,000 | −$685,000 | 100% | 97% |
| Tier 1 only, 72 h | 199 | 47 / 243 | – | $768,000 | −$345,000 | 90% | 90% |
| Flat 50%, 72 h | 300 | 108 / 1,836 | – | $1,454,000 | −$909,000 | 100% | 94% |
| Tiers 1+2, 72 h, generator allowed | 130 | – | 76 | $337,000 | −$47,000 | 100% | 100% |

The generator case drops to about 92% at 72 hours once failure is counted (step 7). It also ignores minimum generator loading and relies on solar output to trim the peak. All cases exclude switchgear, controls, and wiring between buildings, which can be large.

**What moved the answer** (72-hour, no-generator case):

| Change | Battery energy | Effect |
|---|---|---|
| Flat 50% instead of tiers | +52% | Capital +$180,000 |
| 72 hours instead of 24 | +103% | Capital +$285,000 |
| Generator allowed | None needed | Capital −$936,000 |
| Battery price ±30% | 0% | Energy size unchanged; power size 73–96 kW |
| Real load 25% above the model | Not resized | 72-hour survival falls from 97% to 79% |
| Resized for that load | +39% | Survival restored |

The battery-price result depends partly on solar being at its site limit. The general point is that a hard survival rule leaves the optimizer little freedom.

**Resilience value.** Assume one 72-hour outage every ten years. Average critical energy is 1,678 kWh per event, and the present-value multiplier is 1.62 events.

| Method | Calculation | Present value |
|---|---|---|
| $1 per kWh | 1,678 × 1 × 1.62 | $2,700 |
| ICE, 24-hour event cost, 3 average customers | 3 × $13,878 × 1.62 | $68,000 (first day only) |
| $100 per kWh | 1,678 × 100 × 1.62 | $272,000 |
| FEMA 2019 value, 300 people (assumed) | 300 × 3 × $148 × 1.62 | $216,000 |

**Break-even against the bills-only case:** the generator design needs about **$28 per kWh** and solar-plus-storage about **$263 per kWh**. The method chosen spans a hundredfold range, so it decides the headline. That is why the break-even value is the more honest result.

## Stages, cost, and duration

| Stage | Deliverable | Cost and time evidence |
|---|---|---|
| Screening | Ranked sites | None found; days per batch with a model (judgment) |
| Feasibility or conceptual | Steps 1–10; cost estimate | Wisconsin: six months for two sites [S6]. New York Stage 1: cost estimates ±30% [S12]; about $100,000 a study **(lead, L1)**. Massachusetts: up to $75,000 **(lead, L2)** |
| Preconstruction planning | Feasibility, preliminary design, financial model, barriers | Maryland: up to $125,000 **(lead, L3)** |
| Utility studies | Interconnection and island studies | California: consultation about 6 months, application 2–3, studies 12–18 **(lead, L4)** |
| Detailed design | Drawings, permits | Rule of thumb: 12.5% of equipment cost [S1] |
| Construction | Built system | Management about 20% of equipment, plus 25% contingency at concept stage [S1]; California 18–36 months **(lead, L4)** |

**Falloff.** New York funded 83 Stage 1 studies and advanced 11 to Stage 2 [S12].

**Capital check.** A 2018 national survey put community microgrids at an average of $2.1 million per MW, with half between $1.4 and $3.3 million [S12]. It is old and generator-heavy, so use it only to catch gross errors.

**A caution on Sandia's cost example.** Its formula gives $1,325,000 before contingency and about $1,656,000 after 25%. The printed total is $1,500,000 [S1]. Use the formula, not the example.

## What it cannot do, and common misuse
- **It does not prove a system will island.** Hourly energy balance says nothing about voltage, frequency, motor starting, or protection.
- **One typical weather year hides bad runs.** Use several actual years, or stress the worst weeks (judgment).
- **Pooling buildings assumes free sharing** of power, which flatters survival (Q8, Check).
- **Common misuses:** quoting average hours survived; using ICE for a three-day outage; adding regional economic loss to customer loss; hiding resilience value inside one net present value; and calling a bill-saving battery resilient.

## What it takes
Data: bills or area, tariff, roof area, outage history, and two or three working sessions with staff. Tools: REopt with HiGHS, plus OpenDSS if network data exists. Skill: energy modelling, facilitation, and utility regulation, with a licensed engineer from step 8. The six months in Wisconsin included stakeholder work [S6]. I expect data and decisions, not computing, to set the pace (judgment).

## What contradicts or complicates the answer
- **Two studies disagree with "resilience always costs more".** The California 48-hour design still had positive value, helped by high demand charges, tax credits, and replaced heating equipment [S7]. My example had neither credits nor such rates.
- **Methods can agree.** In New York, ICE plus emergency services gave $9.7 million for a one-day outage. A regional model gave $5 million in lost sales and $3.1 million in regional product, but the authors say these are distinct and not additive [S2].
- **Metered input is still partial.** The California study had only six months of interval data and filled in the rest [S7].

## Gaps
- **New York evaluation and study reports, FEMA's current values, the Maryland, Massachusetts, and California program documents, and the REopt manual** were blocked. Close by allowing `nyserda.ny.gov`, `fema.gov`, `energy.maryland.gov`, `masscec.com`, `pge.com`, and `reopt.nrel.gov`.
- **Stage 2 cost and duration in New York:** not found.
- **Sizing error from modelled loads:** no published test. Run steps 6–7 on both modelled and metered loads for a few District buildings.
- **DC outage frequencies for 24–96 hours:** not researched here.

## New questions raised
- Would DC permit or fund a fuelled generator at a resilience hub? It decides cost more than any modelling choice.
- What survival level should a DC hub meet, and who sets it?
- How would the DC Commission treat resilience value, given Maryland's rejection?

## What this means for our model

| Step | What our model must supply | Status |
|---|---|---|
| 1 | Candidate clusters with building use, owner, and services | Supported |
| 2 | Meter count, owner, street crossings, tariff class, feeder | Supported (Q8) |
| 3 | Outage table: duration, season, frequency, source | Supported |
| 4 | 8,760-hour load by building and end use, matched to bills where held; low, central, and high versions | Supported; the range itself is judgment |
| 4 | Solar output from the same actual weather year | Judgment |
| 5 | Editable tier table (building type × end use × tier) with an outage schedule | Supported on tiers; judgment on the schedule |
| 6 | Tariff, costs, roof limit, generator-allowed flag | Supported; the flag is judgment |
| 7 | Charge levels and critical loads for every start hour | Supported |
| 8 | Peak kW by building and season, handed to the engineer | Judgment |
| 9 | Bills with and without the microgrid, by customer | Supported (Q8, M10) |
| 10 | Unserved critical kWh, people served, break-even value | Judgment |

**Method choices**

| Choice | Status |
|---|---|
| Follow the ten steps, with the legal and grid screen before sizing | Supported on content; the order is judgment |
| Use a flat fraction for screening and end-use tiers for feasibility | Supported |
| Size with a hard survival requirement over many start times, not a priced shortfall | Judgment |
| Scale outage value by real frequency when using REopt's multiple-outage mode | Supported by code reading; test before relying on it |
| Always run four cases: bills only; tier 1; tiers 1+2; tiers 1+2 with a generator | Judgment |
| Report survival at 24, 72, and 96 hours, by season, with and without equipment failure | Judgment |
| Rerun survival with critical load +10% and +25% | Judgment, needed because loads are not metered |
| Use ICE only up to 24 hours; FEMA values for grant work | Supported |
| Report break-even value per kWh, not one net present value | Judgment |
| Stop at early feasibility; require submetering and an engineer beyond it | Judgment, consistent with Q8 |
| Default survival pass mark (95% is one laboratory precedent [S7]) | Open; for the principal and the District |

## Sources
All accessed 2026-12-23. Sources S1–S12 were downloaded and their relevant sections read. L items are **leads**: search extracts only, original not opened.

| # | Title | Author / organization | Type | Date | URL |
|---|---|---|---|---|---|
| S1 | Microgrid Conceptual Design Guidebook, SAND2022-4842R | Broderick, Garcia, Horn, Lave; Sandia | Laboratory | 2022-03 | https://www.osti.gov/servlets/purl/1863659/ |
| S2 | Valuing Resilience for Microgrids | Rickerson, Zitelman, Jones; NARUC and NASEO | Industry body | 2022-02 | https://www.osti.gov/servlets/purl/1984433 |
| S3 | Integrating the Value of Electricity Resilience in Energy Planning and Operations Decisions | Anderson et al., IEEE Systems Journal | Peer-reviewed | 2019-12 | https://www.osti.gov/pages/servlets/purl/1592397 |
| S4 | Optimally sited microgrids for energy resilience in Mount Desert Island, ME, SAND2025-08568 | Garcia, Wachtel, Mammoli; Sandia | Laboratory | 2025 | https://www.osti.gov/servlets/purl/3366740 |
| S5 | Energy Surety Design Methodology (selected sections) | Broderick et al.; Sandia, SAND2019-11463 | Laboratory | 2019 number; title page says 2015 | https://www.osti.gov/servlets/purl/1567837 |
| S6 | Weathering the storm: Microgrid feasibility studies for municipal applications | Koolbeck, Shaver, LeZaks; ACEEE Summer Study | Conference | 2022 | https://www.aceee.org/wp-content/uploads/2026/10/weathering-the-storm-microgrid-feasibility-studies.pdf |
| S7 | Microgrid Analysis for a PG&E Service Center, NLR/PR-7A40-101590 | Li; NLR (formerly NREL) | Laboratory | 2026 | https://www.osti.gov/servlets/purl/17273332 |
| S8 | Valuing Resiliency: How Should We Measure Risk Reduction? (NY Prize section) | Chittum; ACEEE Summer Study | Conference | 2016 | https://www.aceee.org/wp-content/uploads/proceedings-1980-2020/2016/11_133.pdf |
| S9 | REopt.jl source: `reopt.jl`, `load_balance.jl`, `outage_constraints.jl`, `electric_utility.jl`, `financial.jl`, `outage_simulator.jl`, `backup_reliability.jl` | NLR | GitHub repository | current branch | https://github.com/NREL/REopt.jl/tree/master/src |
| S10 | ICE Calculator 2: Final Report for Phase 1 and 2 | Larsen et al.; LBNL | Laboratory | 2026-02-27 | https://www.osti.gov/servlets/purl/3021993 |
| S11 | Demonstrating Value: Benefit-Cost Analysis for Energy Mitigation Projects (webinar slides) | Seibold, FEMA; US DOE | Government | 2019-11-12 | https://www.energy.gov/sites/default/files/2019/11/f68/DOE-FEMA-Webinar-Part-2.pdf |
| S12 | Phase I Microgrid Cost Study | Giraldez et al.; NREL | Laboratory | 2018 | https://www.osti.gov/servlets/purl/1477589 |
| L1 | NY Prize Stage 1 report, Red Hook | NYSERDA | Lead | n.d. | https://www.nyserda.ny.gov/-/media/Project/Nyserda/Files/Programs/NY-Prize/studies/17-Red-Hook-Brooklyn.pdf |
| L2 | Community Microgrids RFP, technical consultant | MassCEC | Lead | 2017 | https://www.masscec.com/sites/default/files/documents/community_microgrids_-_request_for_proposals_-_feasibility_assessment_technical_consultant.pdf |
| L3 | FY25 Resilient Maryland, AOI 1 funding announcement | Maryland Energy Administration | Lead | FY2025 | https://energy.maryland.gov/business/SiteAssets/Pages/ResilientMaryland/1.%20FY25%20Resilient%20MD%20AOI%201%20FOA%20-%20final.pdf |
| L4 | Microgrid Incentive Program webinar deck; SCE handbook | PG&E; SCE | Lead | 2023-10 | https://www.pge.com/assets/pge/docs/save-energy-and-money/rebate-and-incentives/MIP-Technical-Webinar-Deck-10.24.2023.pdf ; https://www.sce.com/sites/default/files/custom-files/PDF_Files/SCE_MIP_Handbook_Final_20231019.pdf |
| L5 | BCA webinar slides, spring 2022 ($174 value) | New York State DHSES | Lead | 2022 | https://www.dhses.ny.gov/system/files/documents/2023/05/bca-webinar-slides-spring-2022-3.pdf |
| Q5, Q8 | Earlier findings, with their Check sections | This programme | Findings | 2026-12-23 | `findings/Q5.md`, `findings/Q8.md` |

## Check
**Checked:** 2026-12-23, by an independent source-checker.

**Verdict:** passed with corrections. The ten steps, the optimizer explanation, and the arithmetic hold. The corrections concern how the California study is read, how the valuation table is interpreted, and how much weight the invented example carries.

**Claims checked:** every figure and nearly every sourced claim outside the L items, plus all worked-example calculations. I did not keep an exact count.
- S1–S8, S10, and S11 were re-downloaded and compared with the text.
- S12's link now redirects to a blocked host (`www.nlr.gov`). I checked it against the researcher's saved copy.
- S9 was read in the current code, plus `site.jl`.
- **Not checked:** L1–L5 (hosts still blocked), so every "lead" figure remains a lead. S5 was read only in the sections cited. DC rules were compared with `findings/Q8.md`, not with the orders.

### Problems

| # | Claim | Source | What is wrong | Severity |
|---|---|---|---|---|
| 1 | "Two studies disagree with 'resilience always costs more'. The California 48-hour design still had positive value" | S7, slides 6, 36, 39 | Only one study is given, and it does not disagree. The 48-hour design is worth **$117,000 less** than the lowest-cost design ($314,719 against $431,736). Its value is positive because the base case already includes a 160 kW diesel generator ($104,000 up front, $3,200 a year); the authors call it a "diesel-only alternative". The study names other reasons but not this one | Reverses one listed contradiction |
| 2 | The "Real case" table for S7 leaves out the diesel base case | S7, slides 36–37 | The diesel generator alone survived **40 hours** at 95% or better, and 94% of 48-hour outages. The lowest-cost solar and battery design survived 1 hour. This is the best real evidence for the Answer's third point, and it is missing | Changes the evidence for a main point |
| 3 | "The method chosen spans a hundredfold range, so it decides the headline" | Own table | The hundredfold span is one method, a flat value of lost load, run at $1 and at $100. The study itself calls $1 a placeholder. Without it the range is $68,000 to $272,000, about fourfold, and the low end counts only the first day. The $100 and the 300 people are also assumed. What is shown is sensitivity to the *input*, not to the method | Changes a stated conclusion |
| 4 | "FEMA 2019 value, 300 people (assumed): $216,000" | S11, slide 29 | Doubtful use. FEMA's own example counts people whose electric service is protected (20 homes × 2.81 people). Visitors to a hub still have no power at home. The method table and example should say who may be counted | Changes a figure; misleading as a lesson |
| 5 | "Generator allowed: battery energy none needed" | `sim.py`, `run2.py` | The script **priced the battery out** for this row and for "Bills only". That is not disclosed. With a battery allowed, the linear model picked a small one (18 kW / 50 kWh). It adds the $222,115 fixed battery cost only afterwards, which makes that design dearer ($597,000). Leaving the battery out is the cheaper of the two, but it was imposed, not found | Minor to the result; must be disclosed |
| 6 | Break-even "$28" and "$263 per kWh" | Own calculation | Conditional on two inputs the reader is not told clearly. The one-in-ten-year outage is an assumption: at one in five years both values halve. The 1.62 multiplier also grows outage harm by 2.5% a year. With no growth it is 1.25, and the values become **$36 and $341** | Changes a figure |
| 7 | "Survives 72 h" compared across cases | Own table | Each case is tested against its **own** critical load, which the table does not say. "Flat 50%: 94%" and "Tier 1: 90%" are not the same test | Minor; misleading if read across |
| 8 | Survival of 97% for the main case | Researcher's own run | An annual average that hides winter. The same run gives 91% for December–February at 72 hours, and **61% in December at 96 hours**. The text recommends reporting by season but omits its own seasonal result | Moderate |
| 9 | REopt trap 1: "Scale the value of lost load by the true frequency" | S9, `outage_constraints.jl` | Correct for unserved load, but incomplete. Outage fuel cost is added **once**, not multiplied over the years, so scaling lost load does not put fuel on the same footing. Probabilities are shares across outage *durations*, not annual frequencies | Minor; add to the trap |
| 10 | Example inputs | `sim.py` | Not stated: 1.66% a year electricity growth, 2.5% a year maintenance growth, 2.5% a year battery upkeep, a 500-gallon tank, and outage fuel left out of the cost | Minor; needed to reproduce |
| 11 | "FEMA mitigation grants" row | S2, section 3.1.4 | Omits FEMA's pre-calculated hospital-generator benefit ($6.95 per sq ft urban, $12.62 rural, 2021). An eligible hospital can use it instead of a full analysis | Minor omission |

### Reasoning weaknesses
- **The Answer leans on the invented example.** "It dominated cost in the worked example" and the 52%, 103%, and 0% figures are labelled as from the example, but they are the main support for the third change to the hypothesis. The claim that critical load matters more than the optimizer has **no published test** behind it. Treat it as judgment. The Maine and California generator results are the real evidence.
- **The recommended sizing rule does not guarantee the survival target.** Every case had to meet its load at all 85 design start times. Tested from every hour, the three 72-hour solar and battery cases survived 72 hours 90% to 97% of the time, and the 24-hour case survived 24 hours only 87% of the time. The procedure needs an explicit loop: size, test all 8,760 starts, add the failing starts, and size again.
- **The fuelled generator looks better than it should.** It is credited with 100% in the table; 92% appears only in the text. The minimum running level, outage fuel, refuelling, and air permits are left out.
- **"Break-even is the more honest result"** holds only if the assumed outage frequency is shown beside it.

### Calculations rerun
The study left no script in `analysis/`. I found the researcher's scripts in the session scratch folder (`M9sim`) and reran them. They should be moved to `analysis/M9-tests/`, or the example cannot be reproduced later.

| Test | Result |
|---|---|
| Worked-example tables: sizes, capital, net value, survival, sensitivities | All reproduce to the rounding shown |
| Generator reliability | 92.3% for one unit, 99.4% for two: correct |
| Break-even, resilience values, Sandia cost example, 94 minutes | Correct as calculated |
| Battery price ±30% with the solar limit raised to 1,000 kW | Battery energy moves by +7% and −4%. The "0%" comes from the solar limit, but the conclusion that price matters little holds |
| Second set of random weather (main case) | 1,251 kWh against 1,211; 72-hour survival 95% against 97%. The pattern is stable |

These runs use the researcher's model, so they confirm the arithmetic, not the model's realism.

### Six-part standard
Purpose, steps, worked example, limits, and misuse are met. Two parts are thin:
- **Size of error:** published evidence is given for load shape only. Steps 3, 5, 8, 9, and 10 name errors without a size, and mostly do not say that none was found.
- **What it takes:** no published cost for steps 1–10 beyond leads, and no staff-time estimate.

### New evidence from newly reachable sources
- **NARUC, User Objectives and Design Approaches for Microgrids (January 2021)**, https://pubs.naruc.org/pub/E1F332D4-155D-0A36-31CB-889ABED753D5
  - Supports the early screen. It puts critical-load tiers first and interconnection inside the feasibility study.
  - It says feasibility cost and time rise with complexity, and that an interconnection study adds to both. It gives no figures, so the cost gap stays open.
  - **A DC case the study missed:** Maycroft Apartments has 62 kW of solar and 46 kW / 56 kWh of storage, described as able to island for up to three days. Pepco and the District's energy department supported it. It is a useful real comparison for a small critical load.
- **FEMA's current value:** still not confirmed. A search extract points to $174 per person per day in FEMA's July 2020 toolkit notes, and to a 2023 methodology report with later updates. Both hosts were blocked. **Lead only.**

### What the synthesis may rely on
- The ten steps, with the legal and grid screen before sizing. The order is judgment, consistent with S1 and NARUC.
- The plain-language account of REopt: objective, constraints, two outage modes, `min_resil_time_steps`, and the three traps with problem 9 added.
- ICE for outages up to 24 hours only, and the 2026 ICE averages.
- The Maine results, and the California results **with the diesel base case shown**.
- Flat fraction for screening; end-use tiers for feasibility.

### What it must not rely on
- Any number from the three-building example as evidence, including 52%, 103%, $28, and $263.
- "A hundredfold range" as a finding about valuation methods.
- The California study as evidence that resilience can cost nothing extra.
- The $216,000 FEMA figure, or counting hub visitors at FEMA's electricity value.
- Any L1–L5 cost, duration, or value until the original is opened.
