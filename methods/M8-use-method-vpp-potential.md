# M8 — How to estimate the potential and value of a community virtual power plant

**Prompt:** prompts/M8-use-method-vpp-potential.md
**Date:** 2026-12-23
**Check status:** passed with corrections

## Answer

The accepted method is a demand response (DR) potential study extended to batteries and vehicles. Count the eligible devices, multiply by the kW each can move in the hours that matter, multiply by enrolment and delivery, dispatch the result against a need with the energy paid back, then value it hour by hour. The hypothesis is largely supported. In the one full sensitivity test I found, participation moved New York's potential by −44% to +59%, against −34% to +20% for per-device impact [S5]. That holds for **kW**. For **dollars**, the avoided capacity price can matter more than enrolment [S7]. At neighborhood scale three further things matter that state studies average away: the feeder's own peak hour, the small number of devices, and fixed program cost.

## Confidence

**Medium-high** on the sequence: Brattle, LBNL and RMI all use versions of it [S1, S4, S9, S12]. **Medium** on participation being the largest driver of kW: it rests on one firm's model, with input ranges the authors chose. **Low** on any specific enrolment figure for a DC neighborhood. No published study of a VPP at neighborhood scale was found that runs all the steps. The community adaptations below are therefore mostly judgment.

## The method, step by step

### What it is for

A **virtual power plant (VPP)** is a group of customer devices controlled together to act like a power plant. The method answers three questions: how many kW, in which hours, and worth how much. Three terms carry the logic:

| Term | Meaning | Core arithmetic |
|---|---|---|
| **Technical potential** | Every eligible device takes part | homes × eligible share × kW per device in the need hour |
| **Economic potential** | Only measures whose benefits exceed costs | technical potential of measures that pass the cost test |
| **Achievable potential** | What a real program would get | economic potential × enrolment × delivery, after overlap and dispatch limits |

The one-line form, for device type *d* in hour *h*:

> **kW(d,h) = homes × eligible share(d) × enrolment(d) × delivery(d) × kW per device(d,h)**

*Enrolment* is a share of eligible customers. *Delivery* is the share of enrolled devices that respond (online and not opted out).

### Step 1. Define the need

- **Input:** hourly load for the system and, separately, for the local feeder or substation.
- **Operation:** choose the hours the VPP must serve. Real Reliability ranked hours by net load (load minus wind and solar) for a 400 MW need. The VPP had to perform in 63 hours a year, in summer and winter, including one seven-hour stretch [S1]. New York used three-hour windows: 6–9 pm May–October and 5–8 pm November–April [S4].
- **Output:** a list of hours with season, duration and MW needed.
- **Modeller's choice:** *whose* peak. This choice comes first because every later kW figure is conditional on it.

### Step 2. Count eligible devices

- **Input:** building stock, equipment saturation, adoption forecast.
- **Operation:** homes × share with a controllable device. Real Reliability assumed 67% of homes for summer thermostats, 35% for winter, 50% for water heating, 15% for EVs and 1% for batteries [S1].
- **Output:** devices by type, building type and year.
- **Choice:** the adoption year. New York's eligible share for heat-pump water heaters goes from 11% in 2030 to 83% in 2040 [S4].

### Step 3. Estimate kW per device, by hour

There are three routes. Use a measured value where one exists, and use the others to give it an hourly shape.

1. **Load shape × controllable fraction.** Take average device load in the hour and multiply by the share that can be curtailed. New York used 95% for water heating (5% opt out), 90% for EV charging and 40% for heating [S4].
2. **Physics.** Simulate the home with and without a setpoint change; the difference is the shed. ResStock and OCHRE do this (Q7).
3. **Field measurement.** Compare treated and control homes on event days.

| Device | Calculation | Main trap |
|---|---|---|
| Thermostat | Load with normal setpoint − load with event setpoint | Falls through the event and depends on temperature |
| Water heater | Average hourly draw × curtailable share | Using the element's rated kW (4.5) instead of average draw (about 0.3–0.5) |
| EV | *Fleet-average* charging kW in the hour × curtailable share | Using charger rating; most cars are not charging at a given moment |
| Battery | Lesser of inverter kW and (usable kWh − reserve) ÷ event hours | Quoting inverter kW for a long event; ignoring what it would have done anyway |
| Commercial load | End-use load × shed fraction, on the *grid's* peak hours | Scheduling on the building's peak (Q7) |

*Battery example:* 13.5 kWh, 20% reserve, three hours: 13.5 × 0.8 ÷ 3 = 3.6 kW [S6].

**Temperature and duration.** In Sacramento's 2013 controlled-thermostat pilot, the reduction was about 0.6 kW at 90°F, 1.0 at 100°F and 1.5 at 110°F. In a typical-weather year it fell from 1.58 kW in the first hour to 1.23 in the third [S8]. A single "1 kW per thermostat" hides both effects.

### Step 4. Technical potential and coincidence

- **Operation:** multiply Steps 2 and 3 for each need hour, then sum *within* the hour. Never add each device's own best hour.
- **Coincidence factor:** capacity available at the peak hour ÷ the device's best single hour. RMI used 48% for HVAC, 49% for water heating, and 100% for EVs and batteries [S12].
- **Check:** in Real Reliability, 1.75 million homes × 67% × 30% × 1 kW is about 352 MW of enrolled thermostats (my calculation). The study reports 204 MW controllable at peak [S1, S2]. I did not find the reconciliation spelled out, but installed and at-peak capacity are clearly not interchangeable.

### Step 5. Economic screen

- **Operation:** annual cost per participant ÷ kW per participant = $/kW-year. Compare with avoided cost. Spread one-time costs over program life.
- **Worked example (RMI, water heating):** $81.1 per participant-year ÷ 0.51 kW = $159/kW-year gross. Subtract $45 for deferred grid investment = $114 net [S12].
- **Choice: whose costs and benefits count.** Report at least the first two tests [S20]:

| Test | Perspective |
|---|---|
| Utility cost test (UCT) | Utility system costs and benefits |
| Societal cost test (SCT) | Society, including emissions |
| Total resource cost (TRC) | Utility plus participants |
| Participant cost test (PCT) | The enrolled customer |
| Rate impact measure (RIM) | Effect on rates |

Incentives are a cost to the utility [S20]. New York and Real Reliability's headline comparison take the utility's side [S2, S4].

### Step 6. Enrolment and delivery

This is the step with the weakest evidence and the greatest effect on kW.

- **Benchmark route:** take low, middle and high enrolment from comparable programs.
- **Incentive-curve route (New York):** find each measure's net benefit before incentives. Set the highest incentive that is still cost-effective, holding back 10% of benefits for ratepayers. Read participation off a curve of enrolment against incentive, built from market research [S4].
- **Statistical route (LBNL):** regress past enrolment on sector, climate, building type, size and incentive, then predict the probability for each customer cluster [S9].
- **Overlap:** remove customers counted in two programs. New York assessed programs one at a time, then adjusted the portfolio [S4].
- **Delivery:** multiply by the share online and not opted out. **Do not do this twice.** If the kW figure is an average over *all enrolled* homes, opt-outs are already inside it.

**Denominators are the commonest error.** "20% participation" may mean 20% of eligible customers, of all customers, or of device owners. Thermostat programs reporting enrolment to LBNL reached under 0.1% to 5.7% of *all customers in the class* [S10]. That is not comparable with a 30%-of-*eligible* assumption.

### Step 7. Dispatch, with limits and payback

- **Input:** need hours, enrolled kW by hour, event limits (number, length, season).
- **Operation:** choose event hours that maximise avoided cost within the limits. Then **add the energy back**. The jump after an event is **snapback**; load added beforehand is pre-cooling or pre-heating.

| Device | Energy returned, as share of energy shed | When | Limit assumed |
|---|---|---|---|
| Cooling | 40% | 2 h before, 4 h after | 15 events × 4 h |
| Heating | 100% | 2 h before, 3 h after | 15 events × 3 h |
| Water heating, EV | 100% | Other hours | Daily |
| Battery | 118% (85% round-trip efficiency) | Off-peak | 100 events × 3 h |

Source: New York study assumptions [S4]. In measured data, Sacramento load rose about 0.55 kW per home in the first hour after an event [S8].

- **Output:** net load change in every hour, not only event hours.
- **Check:** recompute the peak *after* dispatch. If a new peak appears later, stagger the release or shrink the event. Peak reduction is old peak − new peak, not the size of the shed.

### Step 8. Accredit the capacity

**Accreditation** is the share of installed kW that counts as firm capacity. The main method, effective load carrying capability (ELCC), compares the outage reduction from adding the resource with that from adding perfect capacity [S19].

- PJM's preliminary outlook has DR falling from 91% in 2028 to 75% by 2036, and four-hour storage from 59% to 22% [S19]. DR falls because risk moves to winter, when DR is assumed to deliver less.
- A 2026 Brattle study dispatched a VPP against ten weather years. Its credit averaged 76% and ranged from 53% to 100%, driven by how long the need lasted [S6].
- **Simple version for us:** firm share = peak reduction achieved after dispatch ÷ enrolled kW, repeated over several weather years. This approximates ELCC; it is not ELCC.

### Step 9. Value it

Build one price for each hour, then multiply by the hourly load change from Step 7.

| Stream | How it becomes an hourly value | Published figure |
|---|---|---|
| Energy | Hourly price, charged on payback hours too | Market or Cambium prices |
| Generation capacity | $/kW-year spread over top net-load hours (New York: top 50 per season) | $132/kW-year in 2030 [S4]; about $119 at PJM's capped price (Q7) |
| Transmission | Spread over top 100 utility hours | $15/kW-year [S1] |
| Distribution | Spread over the *local* peak hours, only where an upgrade is pending | $35/kW-year [S1]; about $50–220 [S4] |
| Losses | Gross up | 5–8% [S1, S6] |
| Emissions, resilience | Separate lines, societal test only | $100/t; $1,000/MWh [S1] |

- **Do not double count.** One kW cannot serve two needs at different hours. A single co-optimised dispatch prevents this. Adding up separately calculated values does not.
- **Distribution value needs a real constraint.** New York credited it only at substations forecast to exceed rating, and only up to the overload [S4]. The 2026 Brattle study gave batteries and EVs credit for 50% of distribution peaks and thermostats 25%, because local and system peaks often differ [S6].
- **Published result:** for 400 MW, net annual cost was $17.1 million for a VPP, $27.5 million for batteries and $41.4 million for a gas peaker [S1]. That is roughly $43, $69 and $99/kW-year (my division). Changing the combined grid-deferral value from $50 to $15 or $75/kW-year moved the VPP figure to $27.6 or $6.6 million [S1].

### Step 10. Test the ranges, then plan measurement

Run low, middle and high for each input, one at a time, then all low and all high together. Report a range, not a point.

After launch, performance is measured against a **baseline**: an estimate of what load would have been without the event.

| Method | How it works | Evidence |
|---|---|---|
| Day-matching (e.g. 10-in-10) | Average recent similar days, adjusted to pre-event load | California aggregates: average error 3–5% for steady groups, 26–48% for volatile ones with solar, storage and EVs [S17] |
| PJM standard | Three similar days with an additive adjustment; error must be ≤20% | [S18] |
| Control group | Compare with similar homes not called | Used in Sacramento [S8]; stronger, but needs enough homes |
| Device telemetry | Read battery or charger output | Simple, but raw output is not *incremental*: California subtracts normal discharge [S16] |

### Worked example: 500 homes (illustrative)

**Every neighborhood input here is invented** to show the arithmetic. Per-device values are chosen to sit near the published ranges below. Need: three hours, summer 5–8 pm and winter 6–9 am.

| Device | Eligible homes | Enrolment low / mid / high | Delivery | Avg kW summer | Avg kW winter |
|---|---|---|---|---|---|
| A/C thermostat | 300 (60%) | 10 / 20 / 34% | 95% | 0.87 | 0 |
| Heat-pump thermostat | 125 (25%) | 5 / 12.5 / 25% | 95% | not counted | 0.80 |
| Electric resistance water heater | 150 (30%) | 10 / 20 / 39% | 95% | 0.33 | 0.38 |
| EV | 75 (15%) | 10 / 20 / 32% | 90% | 0.63 | 0.63 |
| Battery | 10 (2%) | 20 / 40 / 50% | 95% | 3.6 | 3.6 |

**1. Technical potential.** Summer: 300×0.87 + 150×0.33 + 75×0.63 + 10×3.6 ≈ **394 kW**. Winter: **241 kW**.

**2. Achievable (mid).** A/C: 300 × 20% × 95% × 0.87 = 49 kW. All devices:

| | Low | Mid | High |
|---|---|---|---|
| Summer kW | 41 | **81** | 133 |
| Winter kW | 21 | **45** | 76 |

**3. What drives it.** In winter, enrolment moves the answer from 21 to 76 kW. Changing every per-device kW by ±25% moves it only from 34 to 56 kW.

**4. Payback check (winter, mid).** The shed is 45 kW. If all 13.5 responding EVs restart together at 7.2 kW, they add up to 97 kW. If all 28.5 water heaters restart at 4.5 kW, they add up to 128 kW. A badly released event makes a bigger local peak than it removed, so release must be staggered.

**5. Accredit (winter binds).** 45 × 75% × 1.05 losses = **35 kW**.

**6. Value and cost (mid, per year).** Costs use Real Reliability's per-participant figures [S1].

| Item | $/year |
|---|---|
| Capacity: 35 kW × $119 | 4,200 |
| Distribution, if a constraint exists: 45 × 50% × $50 to $220 | 1,100 to 5,000 |
| Program cost, including $6,300 of incentives | −13,000 |
| Start-up cost if borne by this neighborhood alone: $75,000 [S4] over 10 years at 7% | −10,700 |

Energy value is left out, so benefits are somewhat understated. Even so, the stand-alone case fails the utility cost test, with or without start-up cost. Summer-only A/C causes part of this: it costs $4,100 and earns nothing when winter binds.

**7. Reading.** At 45–81 kW the neighborhood is below PJM's 100 kW aggregation minimum (Q7) in both seasons at mid enrolment. It makes sense as a *slice of a larger program*, or as a targeted fix for a local constraint.

### What published programs and studies show

**Observed** (measured or reported by programs):

| Program | Participation (denominator) | Impact per participant | Source |
|---|---|---|---|
| Sacramento thermostat pilot, 2013 | 3.8% of homes mailed applied; 5.3% opt-out per event | 0.83 kW averaged over actual events; 1.32 kW at 106°F | [S8] |
| New York utilities, A/C control | About 5% of eligible | 1 kW single-family; 0.6 kW multifamily | [S3, S4] |
| Pepco Energy Wise Rewards, DC, 2025 | 23,887 participants, about 7.5% of residential customers (my calculation) | Not reported | [S14, S13] |
| Rocky Mountain Power; Duke | 20%; 16% of residential customers | Not extracted | [S11] |
| US thermostat programs | <0.1–5.7% of customers in class | Not reported | [S10] |
| Con Edison SmartCharge | 25.9% of residential EV owners (passive program) | Not extracted | [S6] |
| Active EV managed charging | Typically 7–10% of EV owners | Not extracted | [S6] |
| Vendor thermostat trial, 2025 | Not comparable | 0.58 kW over 2 h | [S6], vendor data, uncorroborated |
| Heat-pump water heaters, Pacific Northwest | About 150 units; 4 opt-outs in 4,200 | 0.62 kWh per 3 h morning shed, about 0.2 kW | [S21] |
| California home batteries, 29 July 2025 | Over 100,000 participants in program | 535 MW over 2 h, *no baseline adjustment* | [S15, S16] |

**Assumed** (inputs to studies, not evidence of outcomes):

| Device | Real Reliability [S1] | New York 2030 / 2040 [S4] | Pepco DC [S13] |
|---|---|---|---|
| Cooling | 30%; 1 kW | 18 / 34%; 1 kW | — |
| Heating | 30%; 0.5 kW | 23 / 32%; 40% of load | 5 / 12.5 / 25%; 20–40% of load |
| Water heating | 30%; 0.27–0.51 kW | 18 / 39% (resistance) | — |
| EV | 40%; 0.21–0.75 kW | 32 / 32%; 90% of load | 50% of peak charging shifted |
| Battery | 20%; 7.5 kW | 0.5 / 2% *of class*; 8.7 kW | Screened by overload size and hours |
| Large commercial, automated | — | 25 / 25%; 45% of load | — |
| Large commercial, manual | — | 33 / 37%; 30% of load | — |

The gap matters: New York has about 5% of eligible A/C customers enrolled today and assumes 18% by 2030.

### How five studies differ

| Study | What is distinctive | Best lesson |
|---|---|---|
| Real Reliability (Brattle for Google, 2023) [S1] | Sizes a VPP to *replace* 400 MW | Test all need hours, not one peak |
| New York (Brattle for the state, 2025) [S4, S5] | Participation follows from cost-effectiveness; full sensitivity test | Copy this structure |
| California DR Futures (LBNL) [S9] | 411,000 customers' meter data grouped into 5,422 clusters; builds a supply curve | Best practice, but needs data we lack |
| Power Shift (RMI, 2024) [S12] | VPPs compete in a capacity expansion model | Clear cost arithmetic |
| Pepco DC (Brattle, 2025) [S13] | Events aimed at each feeder's own peak; "not a potential study" | Closest to our local-need case |

### What is specific to a community VPP

1. **The local peak may not be the system peak.** One Pepco DC substation moves from a 7 pm July peak to a 9 am January peak by 2040 [S13]. Run Step 1 twice.
2. **Small numbers.** Diversity makes large groups predictable. New York notes that a transformer serving three homes cannot be sized on fleet averages [S4]. In the example, chance variation in *who enrols* alone gives a standard deviation of about 6.6 kW on 45, or 15% (my binomial calculation). At 50,000 homes it would be 1.5%.
3. **Shifting can create the local peak.** In a small EV pilot, unmanaged charging raised the median weekday peak 15%. The authors' simulation of time-of-use rates synchronised charging at midnight [S22].
4. **Fixed costs do not shrink** with the neighborhood.
5. **A few batteries dominate.** Four batteries supply 30% of the example's winter kW. One failure matters.
6. **Enrolment can be targeted.** Local outreach might beat utility averages, but I found no measured evidence for a neighborhood.

### Where error enters

| Step | Error | Published size | Check |
|---|---|---|---|
| 1 Need | Wrong peak hour or season | About 50% of distribution peaks matched high-price hours [S6] | Run system and local peaks |
| 2 Eligibility | Adoption forecast | −27% / +8% on NY potential [S5] | Local permits, registrations |
| 3 Impact | Temperature, duration, building type | −34% / +20% [S5]; 0.6–1.5 kW by temperature [S8] | Compare physics with field data |
| 6 Enrolment | Benchmarks from unlike programs | **−44% / +59%** [S5] | Check the denominator; compare with DC's 7.5% |
| 7 Dispatch | Snapback left out | +0.55 kW per home in first hour [S8] | Energy balance; new-peak test |
| 8 Accreditation | Single weather year | 53–100% [S6] | Several weather years |
| 9 Value | Capacity price; unproven deferral | Capacity cost low or high: average bill change $62 or $9, base $42; low or high enrolment: $50 or $36 [S7] | Show with and without distribution value |
| 10 Measurement | Baseline error larger than the shed | 26–48% for volatile groups [S17] | Control group |

### What it cannot do, and common misuse

- It does not predict who will enrol. It converts an enrolment assumption into kW.
- It does not show that a feeder is safe. That needs power flow.
- Common misuse: quoting technical potential as if achievable; adding non-coincident kW; mixing denominators; ignoring winter; claiming distribution value without a planned upgrade; treating raw battery output as incremental.

### What it takes (judgment)

| Need | Minimum |
|---|---|
| Data | Stock and saturation, end-use shapes, local or proxy peak hours, prices, enrolment benchmarks |
| Tools | Python; ResStock/ComStock shapes; OCHRE for snapback; a small linear program for dispatch |
| Skill | Load-shape analysis, basic optimisation, benefit-cost practice |
| Time | Spreadsheet screen: days. Hourly model with dispatch and ranges: several weeks, mostly spent on inputs and checking |

### What our model must supply to each step

| Step | Output needed |
|---|---|
| 1 | Hourly neighborhood load, several weather years, with and without electrification |
| 2 | Device counts by building type, tenure and year |
| 3 | Hourly end-use load per device; event response by temperature and hour of event |
| 4 | Aggregation that keeps hours aligned across devices |
| 5 | Cost per participant, one-time and annual |
| 6 | Low, mid and high enrolment, each with its stated denominator |
| 7 | Dispatch with event limits and energy payback; 15-minute or finer check of the release |
| 8 | Results by season and weather year |
| 9 | One hourly value series per stream, kept separate |
| 10 | Saved baseline and event runs; ranges on every input |

## What contradicts or complicates the answer

- **Participation is not the top driver of everything.** In the 2026 Brattle study, bills were most sensitive to capacity cost, ahead of enrolment [S7]. In New York, cost inputs barely moved *potential* because most measures passed the screen easily [S5]. A small community program may not pass so easily, as the example shows.
- **Enrolment design may change the benchmarks.** The 2026 study assumes 83% of smart thermostats enrol through manufacturer-led sign-up, against 15% traditionally [S6]. A VPP vendor paid for that study. Treat it as an upper case.
- **Sponsorship.** Google funded Real Reliability; Sunrun and Tesla funded both California battery reports; Everyday Electric funded the 2026 study. Brattle wrote these and the New York and Pepco DC studies, so agreement among them is not independent confirmation.
- **Sacramento's participants volunteered** and multifamily homes were excluded [S8]. DC has many multifamily homes, and New York uses 0.6 kW for them, not 1 kW [S4].

## Gaps

- **DOE's Liftoff report was not opened** (host blocked), although the brief names it. Several state studies and program evaluations, including the National Grid battery evaluation, were also blocked.
- LBNL's full Phase 4 report was not opened; its method is described from the authors' overview paper [S9].
- No measured winter heat-pump event results by building type were found for the mid-Atlantic. Q7 cites modelled values.
- Pepco's DC report gives no kW per device.
- No measured enrolment for a neighborhood-targeted VPP was found.

## New questions raised

1. Would Pepco or the DC Public Service Commission release measured kW per device for Energy Wise Rewards?
2. Which DC feeders have a planned upgrade that would support a distribution value?
3. Can a neighborhood join a wider aggregation and still be credited for local relief?

## What this means for our model

| # | Choice | Status |
|---|---|---|
| 1 | Use the ten steps, with enrolment as an explicit input separate from device physics | Supported |
| 2 | Always report low, mid and high enrolment with the denominator stated | Supported |
| 3 | Report technical and achievable kW side by side, for summer and winter | Supported |
| 4 | Model payback energy and test for a new peak | Supported |
| 5 | Run system peak and local peak as separate needs | Supported |
| 6 | Credit distribution value only with a named constraint, capped at the overload | Supported |
| 7 | Use benchmark enrolment, not an incentive curve, in version 1 | Judgment |
| 8 | Approximate accreditation by multi-year dispatch, and show PJM's class rating beside it | Judgment |
| 9 | Add small-number uncertainty by random enrolment draws below about 1,000 homes | Judgment |
| 10 | Treat start-up cost as shared with a wider program, and show the stand-alone case | Judgment |
| 11 | Mid-case enrolment for DC | Open |
| 12 | Winter kW per heat pump in DC rowhouses and apartments | Open |

## Sources

| # | Title | Author/org | Date | Type | URL | Accessed |
|---|---|---|---|---|---|---|
| S1 | Real Reliability: The Value of Virtual Power, Technical Appendix | Brattle (for Google) | May 2023 | Industry | https://www.brattle.com/wp-content/uploads/2023/04/Real-Reliability-The-Value-of-Virtual-Power-Technical-Appendix_5.3.2023.pdf | 2026-12-23 |
| S2 | Real Reliability: The Value of Virtual Power, summary | Brattle (for Google) | May 2023 | Industry | https://www.brattle.com/wp-content/uploads/2023/04/Real-Reliability-The-Value-of-Virtual-Power_5.3.2023.pdf | 2026-12-23 |
| S3 | New York's Grid Flexibility Potential, Vol. I | Brattle (for NYSERDA and NY DPS) | Jan 2025 | Industry, for government | https://www.brattle.com/wp-content/uploads/2025/02/New-Yorks-Grid-Flexibility-Potential-Volume-I-Summary-Report.pdf | 2026-12-23 |
| S4 | New York's Grid Flexibility Potential, Vol. II, Technical Appendix | Brattle (for NYSERDA and NY DPS) | 2025 | Industry, for government | https://www.brattle.com/wp-content/uploads/2025/02/New-Yorks-Grid-Flexibility-Potential-Volume-II-Technical-Appendix.pdf | 2026-12-23 |
| S5 | New York's Grid Flexibility Potential, Vol. III, Supplemental Analysis | Brattle (for NYSERDA and NY DPS) | 2025 | Industry, for government | https://www.brattle.com/wp-content/uploads/2025/02/New-Yorks-Grid-Flexibility-Potential-Volume-III-Supplemental-Analysis.pdf | 2026-12-23 |
| S6 | The Affordability Advantage, Vol. II, Technical Appendix | Brattle (for Everyday Electric, formerly Renew Home) | Oct 2026 | Industry, vendor-funded | https://www.brattle.com/wp-content/uploads/2026/10/The-Affordability-Advantage-Volume-II-Technical-Appendix.pdf | 2026-12-23 |
| S7 | The Affordability Advantage, Vol. I, Summary Report | Brattle (for Everyday Electric) | Oct 2026 | Industry, vendor-funded | https://www.brattle.com/wp-content/uploads/2026/10/The-Affordability-Advantage-Volume-I-Summary-Report.pdf | 2026-12-23 |
| S8 | SMUD's 2013 PowerStat Study | Herter Energy Research Solutions (for SMUD) | Mar 2014 | Utility evaluation | https://www.energy.gov/sites/default/files/2017/08/f36/SMUD_14_DLCEvaluation_Final.pdf | 2026-12-23 |
| S9 | Overview of Phase 4 of the California Demand Response Potential Study | Gerke et al., LBNL | Aug 2022 | Laboratory | https://eta-publications.lbl.gov/sites/default/files/8-0613_0868_000357-gerke_0.pdf | 2026-12-23 |
| S10 | The State of Demand Flexibility Programs and Rates | LBNL, ACEEE Summer Study | 2024 | Conference | https://eta-publications.lbl.gov/sites/default/files/the_state_of_demand_flexibility_programs_and_rates_-_aceee_summer_study.pdf | 2026-12-23 |
| S11 | 30 Proven Strategies to Increase VPP Enrollment | Brattle and LBNL | Dec 2024 | Laboratory / industry | https://eta-publications.lbl.gov/sites/default/files/2024-12/30_strategies_to_increase_vpp_enrollment_12-11-2024.pdf | 2026-12-23 |
| S12 | Power Shift, Technical Appendix | RMI | 2024 | Non-profit | https://rmi.org/wp-content/uploads/dlm_uploads/2024/10/power_shift_virtual_power_plants_appendix.pdf | 2026-12-23 |
| S13 | Assessment of Electrification Impacts on the Pepco DC Distribution System, Technical Appendix | Brattle (for Pepco) | Nov 2025 | Industry | https://www.brattle.com/wp-content/uploads/2025/11/An-Assessment-of-Electrification-Impacts-on-the-Pepco-DC-Distribution-System-Techncial-Appendix.pdf | 2026-12-23 |
| S14 | Energy Wise Rewards 2025 annual report | Pepco, filed with DC PSC | 20 Mar 2026 | Regulatory filing | https://edocket.dcpsc.org/apis/api/Filing/download?attachId=240137&guidFileName=4ee53128-e4a7-492f-9fe6-4384e8f2072f.pdf | 2026-12-23 |
| S15 | Assessing VPP Performance: Impacts of a Test Event in California | Brattle (for Sunrun and Tesla) | Aug 2025 | Industry, vendor-funded | https://www.brattle.com/wp-content/uploads/2025/08/Assessing-VPP-Performance-Impacts-of-a-Test-Event-in-California-1.pdf | 2026-12-23 |
| S16 | The Demand Side Grid Support Program, December 2025 Update | Brattle (for Sunrun and Tesla Energy) | Dec 2025 | Industry, vendor-funded | https://www.brattle.com/wp-content/uploads/2025/12/The-Demand-Side-Grid-Support-Program-An-Assessment-of-Scale-and-Value-December-2025-Update.pdf | 2026-12-23 |
| S17 | An Evaluation of Demand Response Baseline Performance | Verdant and PG&E, ACEEE Summer Study | 2022 | Conference | https://www.aceee.org/wp-content/uploads/2026/10/an-evaluation-of-demand-response-baseline-performance.pdf | 2026-12-23 |
| S18 | Manual 11, rev. 138 | PJM | Dec 2026 | Market rules | https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf | 2026-12-23 |
| S19 | Preliminary ELCC Class Ratings for Period 2028/2029 through 2042/2043 | PJM | No date seen | Market operator | https://www.pjm.com/-/media/DotCom/planning/res-adeq/elcc/discussion-of-preliminary-elcc-class-ratings-for-period-dy28-dy42-elcc.pdf | 2026-12-23 |
| S20 | National Standard Practice Manual for Benefit-Cost Analysis of DERs | National Energy Screening Project | Aug 2020 | Non-profit, DOE-hosted | https://www.energy.gov/sites/default/files/2020/10/f79/national-standard-practice-manual.pdf | 2026-12-23 |
| S21 | Nontargeted vs. Targeted vs. Smart Load Shifting Using Heat Pump Water Heaters, Energies 14:7574 | Obi et al., Portland General Electric and PNNL | 2021 | Peer-reviewed | https://www.osti.gov/servlets/purl/1833556 | 2026-12-23 |
| S22 | Achieving Reliable Coordination of Residential Plug-in Electric Vehicle Charging: A Pilot Study, arXiv 2112.04559v4 | Alexeenko and Bitar | Feb 2023 | Preprint | https://arxiv.org/pdf/2112.04559 | 2026-12-23 |

Findings cited: Q7 (including its Check section).

## Check
**Checked:** 2026-12-23, by an independent source-checker.

**Verdict:** passed with corrections. The ten-step sequence is a fair account of how these studies work, and participation as the largest driver of kW is supported by the New York study. The Answer's contrast between kW and dollars is not: the same New York study tested dollars too, and participation came first there as well.

**Claims checked:** about 85 of 100 factual claims (approximate count), including every figure in the Answer, Steps 1–9, the evidence tables and the error table. 19 of the 22 sources were downloaded again and read. S9, S10 and S11 now return a browser challenge page, so they were checked against the researcher's saved copies.
Not checked: the full text of S20 beyond its treatment of cost tests; the PJM rules taken from Q7; the "what it takes" times (labelled judgment).

### Problems

| # | Claim | Source | What is wrong | Severity |
|---|---|---|---|---|
| 1 | "That holds for **kW**. For **dollars**, the avoided capacity price can matter more than enrolment [S7]"; "In New York, cost inputs barely moved *potential*" | S5, Figure 7 (p. 12) and p. 13 | Material omission. S5 also tests net benefits in dollars: participation −46% / +54%, capacity cost −44% / +45%, per-device impact −39% / +34%. It says net benefits "are most sensitive to participation assumptions". The vendor-funded S7 finds the reverse for bills, and its enrolment and capacity ranges are its own. The evidence is split: **for dollars, participation and capacity price are about equally important** | Changes the answer |
| 2 | Step 5: "Report at least the first two tests [S20]" (utility and societal) | Order No. 21938, in Q11; PSC model page [C1] | Not the DC rule. The PSC uses the societal test as primary and the **total resource cost** test as secondary (Q11 gives a 2% societal discount rate). S20's own main advice, to build a jurisdiction-specific test, is also missing. For DC, report societal and total resource cost; add the utility test for comparison | Changes a method choice |
| 3 | "roughly $43, $69 and $99/kW-year (my division)" | S1, Table 4 | $41.40 million ÷ 400 MW is **$103.5**, not $99. The other two are right | Changes a figure |
| 4 | "Control group … Used in Sacramento [S8]" | S8, pp. 64–66 | A control group of 413 was assembled but **left out of the impact model**, because its load did not change between years. The impacts are a before-and-after regression on volunteers. The source also warns that a matched group does not remove volunteer bias | Changes a method example |
| 5 | Distribution value: "Spread over the *local* peak hours", beside New York's $50–220 | S4, p. 10 | New York spread it over the top 50 hours of **utility system** load, not local peaks. Using local hours is sound advice, but it is the study's own and should be labelled so | Misattributed method |
| 6 | Baseline error "26–48% for volatile ones with solar, storage and EVs [S17]" | S17, Tables 4 and 5 | 26–48% is the volatile group *without* the EV-charging programme. The EV group was worse: **53–61%** adjusted and 59–68% unadjusted, which is what that programme used | Changes a figure |
| 7 | Observed-programs table; "The gap matters" | S11, p. 16; S3; S1 | The table leaves out the best results in its own sources: Xcel Energy has **over half of eligible** customers in A/C control, and Midwest cooperatives exceed 25% of eligible for water heating. Without them, 18–34% assumptions look less attainable than the evidence says | Changes the reading |
| 8 | "Unmanaged charging raised the median weekday peak 15%" | S22, pp. 10, 14, 16 | True of the first phase. In the second phase the median rise was 6%. In the time-of-use simulation the *median* load stayed below the baseline peak; the midnight spike exceeded it only on some days. It covers 34 EV owners | Overstated |
| 9 | "−44% to +59%" with no year or season | S5, Figure 5 | This is statewide **winter 2040**, under full decarbonization policy. It is not evidence for a community VPP today | Missing qualifier |
| 10 | DC "about 7.5% of residential customers", offered as a benchmark | S14 | The arithmetic is right (23,887 ÷ 317,842). But Pepco has **stopped recruiting**, 37,923 had enrolled, and the denominator includes homes that cannot take part. It is a floor of active customers, not an achievable rate | Missing qualifier |
| 11 | "In a typical-weather year it fell from 1.58 kW … to 1.23" | S8, Appendix F | This is the *hottest day* of a typical summer (106°F), not an average event. The 0.55 kW rebound is from the same modelled day. The average over actual events was 0.83 kW | Minor |
| 12 | Opt-out rate "5.3%" beside the thermostat-only impacts | S8, Table 16 | 5.3% covers all direct-control groups, including those on critical-peak pricing. Thermostat-only is 4.9% (this check's calculation) | Minor |
| 13 | Thermostats credited 25% "because local and system peaks often differ" | S6, p. 23 | That explains the 50%. Thermostats were halved again because they delivered half as many hours of relief as batteries | Minor |
| 14 | Pepco DC: "Events aimed at each feeder's own peak" | S13, pp. 25–26 | True of heating control only. EV shifting uses a fixed profile set to system peak hours | Minor |
| 15 | $75,000 start-up cost used once | S4, p. 20 | The source says **per program**, and adds a software contract of $50,000–400,000 a year per utility. The example has four or five programs | Understates the cost |

### Worked example, recalculated
Everything was recomputed. These reproduce: summer technical potential (394 kW), all six achievable totals, the ±25% test (34–56 kW), the payback figures (97 and 128 kW), 35 kW accredited, $4,200, $1,100–5,000, $13,000, $6,300, $10,700, 6.6 kW (15%) and 1.5%.

- **Small slips:** winter technical potential is 240 kW, not 241. The A/C line is 50 kW, not 49.
- **It skips steps it teaches.** There is no measure-by-measure screen (Step 5), no overlap adjustment (Step 6), and no hourly load or peak recomputed after dispatch (Step 7). It credits the full 45 kW shed, although Step 7 says the credit is old peak minus new peak.
- **The cost failure depends on the portfolio.** Dropping summer-only A/C, which Step 5 would do, cuts cost to about $8,900. Benefits are $5,300–9,100. At the top distribution value the case then narrowly passes before start-up cost. "Fails … with or without start-up cost" holds only for the unscreened portfolio.
- **Mixed years.** 75% matches PJM's demand response rating for 2036, but $119 is the 2028/29 price. PJM's 2028/29 rating is 91%, which gives about $5,100, not $4,200. The example does not say where its 75% comes from.
- **Batteries dominate the risk as well as the kW.** They account for about 65% of the enrolment variance (this check's calculation).

### Illustrative numbers used as evidence
- "A small community program may not pass so easily, **as the example shows**." Every neighborhood input is invented, so the example shows only that it *can* fail.
- The Answer's statement that fixed program cost matters at neighborhood scale rests on the same example and one state-level cost assumption. It is reasonable, but it is judgment. The Confidence section says so; the Answer does not.

### Reasoning weaknesses
- **The ranking of drivers reflects the ranges chosen.** The study says this for kW. The same is true of its own example: enrolment is varied by about −53% / +68%, and device kW by only ±25%.
- **The participation and impact ranges overlap.** S5's low impact case includes higher opt-outs, which this study counts as delivery.
- **The thermostat check does not prove its point.** 352 MW against 204 MW is unexplained, as the study admits. In the same table, EVs (79 MW) and batteries (26 MW) equal enrolled devices × maximum kW with no reduction. RMI's 48–49% factors [S12] are the better evidence.
- **The simple accreditation rule needs a reference peak.** S6 measured against the larger of the actual and planning peak. Without that, mild years give a falsely low share.
- **New York's incentive curve is old.** It rests on 2013 Colorado research and a 2018 Bonneville study [S4]. This supports choice 7.

### Against the six-part standard
All six parts are present. The weak one is the worked example, for the skipped steps above.

### New evidence from newly reachable sources
- **DOE Liftoff report:** still blocked (`liftoff.energy.gov` refused; the energy.gov copies tried returned "not found"). The gap stands.
- **PSC benefit-cost model page [C1]:** confirms the societal test as primary and total resource cost as secondary, for Pepco and Washington Gas programs. The page gives no discount rate.
- **From S6, not used by the study:** a survey of ten traditional thermostat programs averages 0.90 kW over two hours. The vendor's lighter-touch events give 0.58 kW. Both are vendor-reported.

### What the synthesis may rely on
- The ten steps, and enrolment kept separate from device physics with its denominator stated.
- Participation as the largest driver of **kW** in one full state study (New York, winter 2040), and roughly level with capacity price for **dollars**.
- Payback energy and a new-peak test; separate system and local peaks; distribution value only for a named constraint, capped at the overload.
- The New York, Real Reliability, RMI and Pepco DC input values as *assumptions*, with the corrections above.

### What it must not rely on
- That capacity price outranks enrolment for dollars as a general finding.
- The utility and societal pair as sufficient for DC.
- $99/kW-year for gas; 26–48% as the baseline error for EV groups; Sacramento as a control-group result.
- The 500-home example as evidence that a neighborhood VPP is uneconomic, or any of its kW and dollar figures.
- 7.5% as DC's achievable enrolment.

### Sources added by this check

| # | Title | URL | Accessed |
|---|---|---|---|
| C1 | Benefit-Cost Analysis Model (DC PSC; read through a summarizing fetch tool) | https://dcpsc.org/Clean-Energy/Initiatives/BCA-Model.aspx | 2026-12-23 |
