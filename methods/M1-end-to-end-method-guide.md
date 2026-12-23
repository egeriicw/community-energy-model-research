# M1 — End-to-end method guide

**Prompt:** `prompts/M1-end-to-end-method-guide.md`
**Date:** 2026-12-23
**Check status:** unchecked

## Answer

A community energy model is built in nine steps: (1) scope and questions, (2) building inventory, (3) characterization and gap-filling, (4) segmentation, (5) load generation, (6) weighting and aggregation, (7) calibration and validation, (8) scenarios, (9) outputs and uncertainty. The core calculation is short: *simulated load profile × number of real buildings it stands for, summed hour by hour*. The rest of the work is deciding which profile stands for which building, and checking the sum against something measured.

The hypothesis is **partly supported**. The nine steps match published workflows once those are laid end to end. Published evidence does put most *annual* error in characterization (building type, age, conditioned area) and most *hourly* error in load generation (schedules, thermostat settings). But the later steps are not harmless arithmetic: small samples can distort neighborhood peaks, calibration to large-area totals can worsen a small area, and a good fit can hide a wrong stock. Scenario error was not sized in anything I read.

## Confidence

- **High** on the steps and their order: laboratory, city, and review sources agree.
- **Medium** on where error enters. The evidence comes from different models, places, and metrics. No source read splits one model's error across all nine steps.
- **Low** on effort per step. Only whole-project durations were found.

## The method, step by step

### Terms used

| Term | Meaning here |
|---|---|
| Archetype | One typical building model that stands for a group |
| Segment | A group of buildings treated as alike, such as pre-1950 gas-heated rowhouses |
| Sample | One simulated building drawn from the range within a segment |
| Weight | How many real buildings (or square feet) one sample stands for |
| End use | A part of load: heating, cooling, water heating, lighting, plug loads |
| Coincident peak | Highest *summed* load, always at or below the sum of individual peaks |
| Bias | Average error, with sign: too high or too low overall |
| CV(RMSE) | Typical error at each time step, as a share of average load |

### How published workflows map to the nine steps

| Source | Its steps | Covers ours |
|---|---|---|
| NREL guide for New York City [S1] | Target questions; partners; data; scenarios; metrics; results presentation; gaps | 1–3, and the *design* of 8 and 9 |
| ResStock [S2] | Stock characterization; sampling; model articulation (turning a sample into a simulation file); batch simulation; results | 3–6 |
| ComStock [S3] | Stock estimation; characteristic estimation; sampling | 2–4 |
| Review of urban modelling tools [S4] | Inputs; model; simulation; outputs; post-processing; calibration inside the middle three | 2–7 |
| Review of building stock modelling [S5] | Data collection; model creation; simulation; scenarios; decision support | 2–9 |
| DC electrification roadmap [S6] | Typologies; calibrated model per typology; hourly sum by substation | 4–8 |

NREL's guide sets scenarios, metrics, and presentation *before* modelling [S1]. Do the same: they decide what data and time step you need.

### One-page flow

```
 1 SCOPE ── questions, scenarios, metrics, reporting areas, pass marks
     │
 2 INVENTORY ── assessor + footprints + unit counts ─► one row per building
     │                                                (type, area, year, floors)
 3 CHARACTERIZE ── permits, surveys, benchmarking ───► fuel, systems, envelope
     │                                                (known, or probabilities)
 4 SEGMENT ── type × fuel × area × vintage ──────────► segment key + counts
     │
 5 LOADS ── borrow library │ simulate │ measure ─────► kWh by hour and end use
     │
 6 WEIGHT + SUM ── weight = real ÷ sampled ──────────► neighborhood, city load
     │         + common areas + gap load + street lights
 7 CALIBRATE ◄── monthly class totals
     │  └── misfit? return to 3 or 2 first, 5 next, scale factors last
     │  VALIDATE ◄── data never used above ──────────► accepted BASELINE set
     │
 8 SCENARIOS ── adoption share × (changed − baseline profile)
     │
 9 OUTPUTS ── repeat 3–8 across draws ───────────────► ranges, by area
        └──► M8 VPP · M9 microgrid · M10 bills · M11 electrification
```

---

### Step 1. Scope and questions

- **In:** decisions to be made; audiences; partners.
- **Operation:** write each question as *output, area, time step, year*. "Which substations become winter-peaking?" becomes hourly kW, by substation, winter, 2040. Then list the measures and pass marks each question needs. NREL calls this step critical because it sets the data, analysis, scenarios, and partners [S1].
- **Out:** a one-page output table; a list of what the model will *not* answer.
- **Decision:** the finest time step and smallest area to be reported. Alternatives: annual by city (simple energy-intensity model) or hourly by feeder (full chain).
- **Check:** can each output be tested against data you can get? If not, label it indicative from the start.
- **Effort:** low (judgment), but it controls everything after.

### Step 2. Building inventory

- **In:** assessor records, parcel map, footprints, unit counts, benchmarking list.
- **Operation:**
  1. Map local use codes to model building types. Keep tax-exempt property: schools are often filed there [S7].
  2. Remove duplicates. ComStock's guide says this typically removes **up to 50% of floor area** in local commercial data, and that skipping it may cause significant error [S7].
  3. Join parcel, footprint, and energy records on a shared ID.
  4. Fill missing area: footprint × floors × a net-to-gross factor.
  5. List types the simulation library lacks, for step 6.
- **Out:** one row per building, with a source and confidence flag per field.
- **Decision:** the unit of count. Commercial energy scales mainly with floor area, not building count [S3]; homes are counted as dwellings.
- **Checks:** floor area by type against an independent total. ComStock does this nationally, forcing its area by type to match the federal commercial survey (CBECS) [S3]. Look up the 20 largest buildings by hand (judgment).
- **Effort:** high. NREL calls data collection one of the most critical and potentially time-consuming parts [S1].
- **DC:** assessor year and area are nearly complete, but only 57% of commercial assessor records match the building-ID layer on exact text (Q3 Check).

### Step 3. Characterization and gap-filling

Records show type, size, and age. They rarely show insulation, equipment, thermostat settings, or occupants.

- **In:** the inventory, plus surveys, permits, audits, and benchmarking.
- **Operation:** replace each unknown with a *conditional probability*: the chance of each option given what is known. From ResStock's documentation [S8]:
  - Electrically heated detached homes in California are 1.07% of US homes.
  - Within that group, 32.0% heat water with electricity.
  - Joint share = 0.0107 × 0.320 = **0.34%** of US homes.

  Characteristics are drawn in order, each depending on earlier ones: location, then vintage, then heating fuel, and so on [S8].
- **Out:** for each building, known values plus probabilities for the rest.
- **Decision:** a single "most likely" value, or a probability. A single value removes real variety and gives false certainty. Prefer probabilities for heating fuel and system.
- **Check:** do drawn shares match census shares? Do linked traits stay linked? One study found an eight-fold smaller discrepancy when correlations were kept than when traits were drawn independently [S9].
- **Effort:** high.
- **Iterate:** this is the first place to return when step 7 misfits.

Massachusetts is a working neighborhood example. It applies probability distributions to each building, conditioned on known features from assessor data and surveys [S10].

### Step 4. Segmentation

- **In:** the characterized table.
- **Operation:** test which traits explain differences in energy use, then group on those. The DC roadmap used linear regression and clustering to reach 30 typologies by program, size, vintage, and energy intensity [S6]. Massachusetts used k-means clustering (grouping records by similarity) on ResStock data [S10]. New York used 21 typologies by building group, vintage, and height [S11].
- **Out:** a segment key per building; count and floor area per segment.
- **Decision:** how many. More segments raise relevance but thin the samples in each. Q4's DC test favors type × fuel × floor area × vintage for homes; without vintage, one post-1980 multifamily group's peak was 22% too high (Q4 Check).
- **Check:** count *unique* library samples per segment. ComStock guides suggest minimums of about five [S12], six (Q4), or seven [S7]. These support annual comparisons, not peaks.
- **Effort:** low to medium.

### Step 5. Load generation

| Route | Operation | Best for | Detail |
|---|---|---|---|
| Borrow | Take published hourly end-use profiles for matching samples | City and neighborhood baseline | M4 |
| Simulate | Build and run a physics model: heat balance each time step from weather, envelope, equipment, schedules | Missing types or measures; microgrid sites | M4 |
| Measure | Use metered feeder or building load | Baseline where data exist | M6 |
| Statistical | Regress metered load on weather and building traits | Baselines and cross-checks | M5 |

- **In:** segment key; weather file; schedules.
- **Out:** for each sample, kWh per hour by end use, plus fuel.
- **Decisions:** the route, which can differ by sector; the weather year. Use *actual* weather for the calibration year. A typical-year file cannot be compared hour by hour with a meter.
- **Checks:** energy per square foot by type against benchmarking; end uses sum to total; time stamps on local clock time; peak day falls on an extreme-weather day.
- **Effort:** low if borrowed; high if simulated.

**Why this step decides hourly results.** A Portland, Oregon model of a district served by one substation was tuned to smart-meter data one change at a time [S13]:

| Change | Hourly CV(RMSE) | Heatwave daily-peak error |
|---|---|---|
| Baseline | 31.4% | 14.4% |
| Raise lighting and equipment 10% | 31.1% | **18.8%** (worse) |
| Diversify occupant schedules | 21.7% | 5.4% |
| Add natural ventilation | Lower; value not stated in text | Better; not stated |
| Raise cooling setpoint in 30% of buildings | 19.7% | 2.6% |

Raising the energy level cut bias from −13.3% to −9.8% but worsened the peak. Schedules gave the largest hourly gain. This was a residential, pandemic-year case with smart-meter data, which we will not have.

### Step 6. Weighting and aggregation

- **In:** profiles by sample; counts or area by segment.
- **Operation:**

  `weight = real buildings (or area) in segment ÷ sampled buildings (or area) in segment`

  `load(hour) = Σ weight × profile(hour) + common areas + gap load + street lighting`

  ComStock's local-data guide does exactly this. Local floor area in each type-and-size cell is divided by the summed floor area of the models in that cell [S7]. *Illustrative:* 120,000 sq ft of local small offices ÷ 60,000 sq ft across eight models gives every model a weight of 2.0.
- **Out:** hourly load by end use, segment, and area.
- **Decisions:** scale one archetype (never for peaks) or draw many samples; borrow from nearby counties when samples run short, judging density, climate, development history, and economy [S7].
- **Checks:** sum of weights equals the inventory; sum across areas equals the city; coincident peak is at or below summed individual peaks. One open project undercounted loads tenfold by dividing by stock repeatedly (Q1, one uncorroborated report).
- **Sampling error:** NREL recommends at least 1,000 samples: about 15% uncertainty or less, against about 10% at 10,000 [S14]. In Q4's DC library test, 95% of draws of 100 homes fell within ±28% on peak and ±14% on annual energy.
- **Effort:** low.
- **Scale:** at city scale, samples are plentiful and mix is the concern. At neighborhood scale, both sampling noise and local traits matter.

### Step 7. Calibration and validation

*Calibration* adjusts the model to data. *Validation* tests it on data never used for adjusting. Keep them apart.

- **In:** monthly energy by customer class; benchmarking; any feeder or substation load; held-out data.
- **Operation, in this order:**
  1. Reconcile the control totals. DC's two public sources differ by about 10% (Q5 Check).
  2. Compare by season. Shoulder months reveal base load; the winter and summer excess reveal heating and cooling.
  3. Fix causes: stock, fuel shares, then schedules.
  4. Apply small, disclosed scale factors by end use: `factor = metered ÷ modelled`. NREL limited its heating and cooling factors to 0.5–2.0, by month or day, never by hour (Q5; [S14]).
  5. Keep *every* parameter set that fits, not just the best one.
  6. Test on held-out data.
- **Out:** an accepted *set* of baselines, with measured error.
- **Decision:** tune inputs, scale outputs, or replace the baseline with measured load. Brattle did the last for Pepco: it cleaned 2024 hourly feeder load, split out existing electric heating, hot water, and vehicles, grew the rest, and added new electrification shapes [S15].
- **Why not tune until it fits?** Calibration is "almost always an underdetermined problem": several inputs move the same end use, so tuning can give "the right answer for the wrong reason" [S14].
- **Checks:** annual bias; monthly CV(RMSE); peak size *and* hour, summer and winter; neighborhood fit after the city fit. NREL's state correction helped Florida but worsened Tallahassee (Q5).
- **Effort:** high, and repeated.

### Step 8. Scenarios

- **In:** accepted baselines; packages of measures; adoption assumptions.
- **Operation:**

  `new load(hour) = baseline(hour) + Σ (buildings adopting × (changed − baseline profile))`

  Heat-pump electricity = heat demand ÷ COP (heat delivered per unit of electricity). COP falls in cold weather, so use the design-hour value for peaks and the seasonal value for energy. Adoption usually comes from *stock turnover*: `equipment ÷ service life × share choosing the new option`. New York also capped yearly turnover at 6%, from boiler permit data [S11].
- **Out:** hourly load by scenario and year.
- **Decisions:** adoption set by assumption or predicted; same share everywhere or targeted. Do not add savings from separate measures; simulate the package (Q6).
- **Checks:** equipment counts never exceed stock; removed gas use matches added heat output; new construction is included.
- **Effort:** medium.

### Step 9. Outputs and uncertainty

- **In:** scenario loads from every accepted baseline.
- **Operation (Monte Carlo):** repeat steps 3–8 many times, each time drawing unknown traits, samples, and scenario inputs from their ranges. Sort the results and report the 5th, 50th, and 95th percentiles. To find which input matters most, vary one at a time; better, vary all together, since one-at-a-time tests miss interactions [S9].
- **Out:** ranges by area; a list of the inputs that move the decision.
- **Decision:** keep three kinds of uncertainty apart. *Known spread* (sampling, unknown traits) goes in the range. *Model error* (shape error against meters) must be stated separately. *Choices about the future* (adoption) are scenarios, not error bars.
- **Check:** does the decision survive both ends of the range?
- **Effort:** medium; low if scripted from the start.
- **Common gap:** of 214 urban modelling studies in one review, only 30% included uncertainty analysis [S9].

### Where practitioners iterate

1. **7 → 3.** A seasonal misfit usually points to fuel or system shares.
2. **7 → 2.** A misfit in one class points to floor area or duplicates.
3. **4 ↔ 6.** Too few samples: merge segments or borrow samples.
4. **9 → 3.** Uncertainty ranking shows which field to improve next.

### Typical effort

NREL estimated about 6 months for a first ResStock/ComStock city model, up to 6 more for refinement with stakeholders, and 2–4 weeks for a full re-run [S1]. That describes a laboratory team, not one consultant with AI agents. The step ratings above are judgment.

## Where error enters, and what sizes it

| Step | Error | Published size | How to check |
|---|---|---|---|
| 2 Inventory | Duplicates | Up to 50% of commercial floor area removed in cleaning [S7] | Total area by type |
| 2 Inventory | Types missing from library | About 37% of US commercial energy is outside ComStock (Q1, Q4) | List unmatched area |
| 3 Characterize | Wrong type or year | Named the major sources of bias across 50,843 Chattanooga buildings [S16] | Spot checks; permits |
| 3 Characterize | All area assumed conditioned | Correcting it moved the measured-to-simulated slope from 0.71 to 1.0 [S16] | Local conditioned share |
| 4 Segment | Vintage left out | 22% too high on one group's peak (Q4 Check; library only) | Test against the library |
| 5 Loads | Commercial hourly shape | DC, by building type: −24% to +56% on top-10-day peak (Q5; 2021 model) | Class profiles; feeder load |
| 5 Loads | Schedules | Hourly CV(RMSE) 31.1% → 21.7% when corrected [S13] | Interval data only |
| 5 Loads | Uncertain inputs together | Peak 3–9% residential, 4–11% commercial [S14] | Monte Carlo |
| 6 Weight | Too few samples | About ±28% on peak at 100 homes (Q4; library only) | Repeat draws |
| 7 Calibrate | Fit in the wrong place | Direction shown (Tallahassee); not sized here | Test sub-areas |
| 8 Scenario | Adoption, COP, behavior | **Not found** | Bracket with cases |

**Reading the table.** Moving from annual to hourly results raised error from five-fold to more than twenty-fold in studies that reported both [S17]. Individual buildings are far worse than groups. In Chicago, citywide annual bias was 10.9% while CV(RMSE) across buildings was 51% [S18]. The 51% appears to be calculated after low-use buildings were removed; the paper is not explicit.

## Worked miniature: "Elm Square", 20 buildings

**Everything in this section is illustrative and invented.** I ran it as a small script: 4,000 random draws, four test hours. It shows how the method behaves; it is not evidence about real buildings. The script, with the hour factors and commercial inputs not printed here, is in temporary storage (`/tmp/claude-0/s/105343616819/scratchpad/M1/run/mini2.py`); copy it into the repository to keep it.

**Step 1. Scope.** Question: what does heat-pump adoption do to the neighborhood's 8 a.m. winter peak? Outputs: annual kWh, and kW at four hours: summer 5 p.m. and 8 p.m., winter 8 a.m. and 6 p.m.

**Step 2. Inventory.** The assessor file has 22 rows. Two are duplicates of the office, leaving 20 buildings. One rowhouse has no area: 750 sq ft footprint × 2 floors = 1,500 sq ft.

| Buildings | Type | Size | Heating fuel known? |
|---|---|---|---|
| 10 | Pre-1950 rowhouse | 10 dwellings | Yes: 9 gas, 1 electric |
| 2 | Newer rowhouse | 2 dwellings | Yes: gas |
| 3 | Walk-up apartments | 30 dwellings | **No** |
| 1 | Mid-rise, post-1980 | 60 dwellings | Yes: electric |
| 2 | Small retail | 8,000 sq ft | — |
| 1 | Office | 40,000 sq ft | — |
| 1 | College hall, not in library | 30,000 sq ft | Gas |

**Step 3. Characterize.** Local shares suggest each walk-up is 60% likely to have gas heat and 40% electric. Keep that as a probability.

**Steps 4 and 5. Segments and loads.** Average library values per dwelling, kWh a year:

| Segment | Base | Cooling | Electric heating and fans | Heat demand |
|---|---|---|---|---|
| Old rowhouse, gas | 5,000 | 1,600 | 400 | 14,000 |
| Old rowhouse, electric | 5,000 | 1,600 | 7,000 | 14,000 |
| New rowhouse, gas | 5,500 | 1,800 | 300 | 7,500 |
| Walk-up, gas | 2,800 | 1,000 | 150 | 5,000 |
| Walk-up, electric | 2,800 | 1,000 | 3,300 | 5,000 |
| Mid-rise, electric | 3,000 | 1,200 | 1,800 | 3,000 |

Each segment has four samples at 0.75, 0.9, 1.1, and 1.25 times these values, each with its own daily pattern.

*One home by hand.* Old gas rowhouse, smallest sample: base 3,750 kWh, cooling 1,200 kWh. At 5 p.m. in summer:
- Base: 3,750 ÷ 8,760 h × 1.2 (hour factor) × 0.6 (this home is usually empty then) = 0.31 kW.
- Cooling: 1,200 ÷ 800 equivalent full-load hours = 1.50 kW.
- Total: **1.81 kW**.

**Step 6. Weight and sum.** Draw a sample for each of the 102 dwellings. Add 600 kWh per apartment for common areas. Commercial buildings use kWh and kW per 1,000 sq ft; the hall is modelled on its own.

| | Annual MWh | Summer 5 p.m. kW | Winter 8 a.m. kW |
|---|---|---|---|
| Residential | 662 (616–713) | 203 | 154 |
| Commercial and hall | 908 | 231 | 177 |
| Total before calibration | 1,570 | 434 | 331 |

The range is the middle 90% of draws. It comes mostly from the unknown walk-up fuel.

**Step 7. Calibrate.** Residential meters show 99.5 MWh in the three shoulder months, 236 in the four summer months, and 294 in the five winter months.

- Base factor: metered shoulder 99.5 ÷ modelled 94.8 = **1.05**.
- Cooling: (236 − base of 132.7) ÷ modelled 121.6 = **0.85**.
- Heating: (294 − base of 165.9) ÷ modelled 161.7 = **0.79**.
- Commercial: (1,012 metered − 20 street lighting) ÷ 907.6 = **1.09**.

The low heating factor is a warning. Refit for each possible number of electric walk-ups:

| Electric walk-ups | Heating factor | Calibrated winter 8 a.m. kW | Gas homes left to convert | Added kW if all convert |
|---|---|---|---|---|
| 0 | 1.04 | 329 | 41 | 91 |
| 1 | 0.83 | 329 | 31 | 75 |
| 2 | 0.69 | 329 | 21 | 60 |
| 3 | 0.59 | 329 | 11 | 44 |

**This is the main lesson.** All four versions match the meters perfectly and give the same baseline peak. Their answers to the scenario question differ by a factor of two. The meters cannot choose between them; a look at three boiler rooms could. I accept versions with all factors between 0.8 and 1.25, which keeps 0 or 1 electric walk-ups (61% of draws).

*Validation.* A feeder reading held back until now shows 405 kW at the summer 5 p.m. peak. The model gives 436, so it is **8% high**. Report that; do not tune it away. Winter remains untested.

**Step 8. Scenario.** Stock turnover: 20-year equipment life gives 5% a year, or 50% over ten years. If 60% of replacements are heat pumps, 30% of gas homes convert. The average old rowhouse at 8 a.m.: 14,000 ÷ 1,600 full-load hours ÷ COP 2.0 = 4.4 kW each.

**Step 9. Outputs.**

| Case | Gas homes converting | Design-hour COP | Added winter kW (90% range) | Winter 8 a.m. total |
|---|---|---|---|---|
| Low | 15% | 2.5 | 10 (3–18) | 339 |
| Middle | 30% | 2.0 | 24 (12–37) | 354 |
| High | 60% | 1.6 | 60 (42–80) | 390 |
| All convert | 100% | 2.0 | 81 (71–94) | 410 |

*What to say:* "In the ten-year middle case, heat pumps add about 24 kW, or 7%, to the winter morning load. Summer stays the higher peak in all four cases. Summer tested 8% high; winter is untested." The ranges exclude model error. They are also too narrow, because each segment has only four unique samples.

**What common mistakes do in this example**

| Mistake | Effect |
|---|---|
| Count the office twice | Commercial energy +59%. Scaling to the meter hides it (factor 0.69), and commercial kW then looks right within 4% |
| Leave out the hall | Commercial energy −30%. The factor jumps to 1.56, which should stop you |
| Use one sample per segment | After fitting to the meters, residential kW is still off by up to 15%, up or down, depending on the sample |

## What the method cannot do, and common misuse

- **Predict one building.** The DC roadmap's authors call the error at that level "quite significant" and summed to substations [S6].
- **Prove an hourly shape from annual data.** The same authors calibrated to annual use and said their hourly loads "should not be used for predictive purposes" [S6].
- **Forecast adoption.** It converts an adoption assumption into load.
- **Common misuse:** calling a scaled total "validated"; scaling one archetype to get a peak; reporting input uncertainty as total error; calibrating to one weather year and comparing with another; treating a good city fit as a neighborhood fit.

## What it takes

| Need | Minimum | Better |
|---|---|---|
| Data | Assessor file, stock libraries, monthly class energy | Hourly feeder load; heating fuel by building |
| Tools | Python with tabular files (Q13) | Plus EnergyPlus-based tools for missing types |
| Skill | Data joining, energy-use sense checks, basic statistics | Building simulation; tariff knowledge |

## What contradicts or complicates the answer

- **More data does not guarantee accuracy.** The main accuracy review found that more detailed inputs did not necessarily improve results, and that no single attribute governs accuracy [S17].
- **The full chain is not always needed.** Clean Energy DC multiplied local energy intensity by assessor floor area, then trued up to utility data [S19]. Brattle skipped steps 2–6 by starting from measured feeder load [S15]. Both suit narrower questions.
- **Characterization and load generation overlap.** Thermostat settings and schedules are inputs (step 3) that show up as shape error (step 5). The boundary is a convention.
- **Type and vintage as the main error** rests largely on one tool family, Oak Ridge's AutoBEM.

## Gaps

- **Error split by step.** Not found for any single model. Closing it needs a planned test: change one step at a time against a measured feeder.
- **Scenario error.** Not found here; see Q6 and M11.
- **Effort by step.** Not found. Log hours during the build.
- **Architecture 2030's building stock guide.** USDN's page says a guide for other cities exists on the Achieving Zero site. That site was unreachable, so its steps are unknown. Highest-value document to open by browser.
- **Zero Cities method.** The report confirms every building in each of eleven cities was analyzed and results were modelled by subsector [S20]; it does not describe how.
- **Not reached (hosts blocked):** URBANopt documentation, CityBES site and papers, IEA Annex 70, and the reviews by Ang, Johari, and Reinhart and Cerezo Davila. URBANopt and CityBES are described here only through [S4].
- **C40, Building Electrification Institute, New Buildings Institute:** one search found no stock-analysis method from them. Not exhaustive. No video was reviewed.

## New questions raised

1. Can a cheap survey or permit data settle heating fuel for DC's walk-up apartments? The miniature suggests it may be worth more than better simulation.
2. Which reporting areas will have at least one held-out measured value?

## What this means for our model

| # | Choice | Status |
|---|---|---|
| 1 | Fix outputs, scenarios, reporting areas, and pass marks before collecting data | Supported [S1] |
| 2 | One building table with source and confidence flags; de-duplicate before anything else | Supported [S7]; flags are judgment |
| 3 | Store unknown fuel and systems as probabilities, keeping correlations | Supported [S8, S9, S10] |
| 4 | Borrow library profiles first; simulate only missing types and measures | Judgment (Q1) |
| 5 | Weight = local ÷ sampled floor area or dwellings, by segment | Supported [S7] |
| 6 | Calibrate by season and end use; return to stock and fuel before scaling | Order is judgment; caution against tuning supported [S14] |
| 7 | Treat a scale factor outside about 0.8–1.25 as a sign of a stock error | Judgment; limits open |
| 8 | Keep every baseline that fits, and run scenarios on all of them | Judgment |
| 9 | Hold back at least one measured value per season | Judgment; DC winter value open |
| 10 | Use measured feeder load as the baseline where obtained | Supported by practice [S15] |
| 11 | Report known spread, model error, and scenario choice separately | Judgment, informed by [S9, S14] |
| 12 | Spend effort first on type, area, vintage, and heating fuel; next on schedules | Type, area, vintage, and schedules supported [S13, S16]; fuel is judgment |

## Sources

Read in the sections relied on, not cover to cover. Accessed 2026-12-23. Most were read from copies saved the same day by this programme's earlier research. "Q#" means `findings/Q#.md`, with its Check section.

| # | Title | Author / organization | Type | Date | URL |
|---|---|---|---|---|---|
| S1 | Preparing for a City-Scale Building Energy Upgrade Analysis: A Case Study for New York City | NREL | Laboratory | 2019 (from report number) | https://docs.nlr.gov/docs/fy19osti/71727.pdf |
| S2 | ResStock Technical Reference Guide, ch. 2 | NREL / NLR | Tool documentation; GitHub repository | Current branch | https://raw.githubusercontent.com/NatLabRockies/resstock/develop/docs/technical_reference_guide/2_ResStockStructureAndSampling.tex |
| S3 | ComStock Reference Documentation, ch. 3 | NLR | Tool documentation; GitHub repository | Current branch | https://raw.githubusercontent.com/NatLabRockies/ComStock/main/documentation/reference_doc/3_sampling.tex |
| S4 | Urban Building Energy Modeling (UBEM) Tools: A State-of-the-Art Review of bottom-up physics-based approaches (author manuscript, §3.3 and §4.6; OSTI record confirmed, its PDF returned empty) | Ferrando, Causone, Hong, Chen | Peer-reviewed | 2020 | https://www.osti.gov/biblio/1784290 |
| S5 | Ten questions on building stock modeling to inform energy efficiency and sustainability | Hong, Malik, Langevin et al. | Peer-reviewed | 2025 | https://eta-publications.lbl.gov/sites/default/files/2026-01/ten_questions_0.pdf |
| S6 | Strategic Electrification Roadmap for Buildings and Transportation, pp. 11–18 | DOEE; Integral, Synapse and others | Government | Apr 2023 | https://doee.dc.gov/sites/default/files/dc/sites/ddoe/page_content/attachments/Strategic%20Electrification%20Roadmap-reducedsize.pdf |
| S7 | Tutorial: Perform an analysis by blending ComStock and local data | ComStock team, NLR | Tool documentation | n/d | https://raw.githubusercontent.com/NatLabRockies/ComStock.github.io/main/docs/resources/tutorials/local_segmentation_study.md |
| S8 | Quota-Based Sampling and Implications | ResStock team, NLR | Tool documentation | n/d | https://raw.githubusercontent.com/NatLabRockies/ResStock.github.io/main/docs/resources/explanations/Quota_Based_Sampling.md |
| S9 | Urban building energy models: how can we improve the treatment of uncertainty for energy policy decision-making? | Fennell et al. | Peer-reviewed | 2025 | https://iopscience.iop.org/article/10.1088/2515-7620/ad9438 |
| S10 | Neighborhood-Based Analysis of Building Electrification Policies in Massachusetts | Powelka, Engelberg, Guettler, Wolk, Reinhart et al.; ACEEE Summer Study | Conference | 2026 (from URL) | https://www.aceee.org/wp-content/uploads/2026/08/neighborhood-based-analysis-of-building-electrification-policies.pdf |
| S11 | "What's in Stock": Integrated Modeling of Building Electrification, Energy Efficiency, and Stock Turnover for New York City | Prindle, Brown (ICF); ACEEE Summer Study | Conference; consultancy | 2022 | https://www.aceee.org/wp-content/uploads/2026/10/what-s-in-stock-integrated-modeling.pdf |
| S12 | How-to: Understand the annual energy use by building type for a city | ComStock team, NLR | Tool documentation | n/d | https://raw.githubusercontent.com/NatLabRockies/ComStock.github.io/main/docs/resources/how_to_guides/puma_level_analysis.md |
| S13 | Calibration of urban building energy model using smart meter data for district peak load prediction, §3 | Zhang et al., LBNL | Peer-reviewed | 2026 | https://www.osti.gov/pages/servlets/purl/3018884 |
| S14 | End-Use Load Profiles for the U.S. Building Stock: Methodology and Results (TP-5500-80889) | Wilson et al., NREL | Laboratory | 2022 | https://docs.nlr.gov/docs/fy22osti/80889.pdf |
| S15 | Electrification Impacts on the Pepco DC Distribution System, Technical Appendix, pp. 13–20 | Brattle, for Pepco | Industry | 2025 | https://www.brattle.com/wp-content/uploads/2025/11/An-Assessment-of-Electrification-Impacts-on-the-Pepco-DC-Distribution-System-Techncial-Appendix.pdf |
| S16 | How Close are Urban Scale Building Simulations to Measured Data? | Bass et al., ORNL | Peer-reviewed | 2022 | https://www.osti.gov/servlets/purl/1896993 |
| S17 | On the accuracy of Urban Building Energy Modelling | Oraiopoulos, Howard | Peer-reviewed | 2022 | https://discovery.ucl.ac.uk/10162701/1/On%20the%20accuracy%20of%20Urban%20Building%20Energy%20Modelling.pdf |
| S18 | Empirical Validation of UBEM: Chicago | Garg et al., BlocPower and ORNL | Laboratory and industry | n/d | https://www.osti.gov/servlets/purl/2301660 |
| S19 | Putting Data to Work: Clean Energy DC case study | Institute for Market Transformation | Non-profit | 2018 (from URL) | https://cityenergyproject.org/wp-content/uploads/2018/03/PuttingDatatoWork_CleanEnergyDC.pdf |
| S20 | Zero Cities Project: Reflections on a three-year project | USDN, Architecture 2030, New Buildings Institute and others | Non-profit | 2020 | https://www.usdn.org/uploads/cms/documents/rm_zero_cities_project_report_r3.pdf |

USDN's Zero Cities page (https://www.usdn.org/projects/zero-cities-project.html) is the source for the existence of the Architecture 2030 guide.
