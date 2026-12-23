# M4 — How a physics-based archetype model works

**Prompt:** `prompts/M4-method-physics-based-archetypes.md`
**Date:** 2026-12-23
**Check status:** passed with corrections

Citations: **[S#]** = source opened for this question. **[Q#]** = that findings
file, as corrected by its Check section. **[T#]** = my own calculation on
published data, described under *Own calculations*. Unsourced numbers are
labelled illustrative.

## Answer

The model describes a building stock as linked probability tables, draws many
synthetic buildings from them, simulates each one hour by hour with a heat
balance, multiplies each result by the number of real buildings it stands for,
and adds them up.

The working hypothesis mostly holds. At stock scale, what goes into the tables
and schedules matters more than the simulation engine. But the direct
statement of this by the national laboratory is its team's judgment, not a
test [S1]. Two additions matter for us:

- **Which weather year is used changes the peak far more than the annual
  total.** For DC homes, switching weather moved annual electricity by 0.6%
  and the winter peak by 6.7% [T3].
- **At neighborhood scale, the number of samples matters as much as their
  content.** With 100 sampled DC homes, chance alone put the winter peak anywhere from
  18% too low to 35% too high in 95% of redraws [T2].

## Confidence

**High** on the mechanics: read from the method documents, and I reproduced
one step against DC data. **Medium** on which inputs drive results: rankings
differ by place and method. **Low** on the accuracy of simplified thermal
models: I found no opened source with a like-for-like load error.

## The method, step by step

Terms used throughout:

- **Archetype:** one modelled building that stands for many real ones.
- **Characteristic:** one property of a building, such as heating fuel.
- **Weight:** how many real buildings or homes one model stands for.
- **Setpoint:** the temperature the thermostat is set to hold.
- **Coincident peak:** the highest total load of the group at one moment, as
  opposed to the sum of each building's own highest load.

**What it is for.** It answers "what does this stock use, hour by hour, and
what would change if these buildings changed?" The second half is the reason
to use physics: a changed wall, heat pump, or thermostat has a direct input.

The two US libraries are ResStock (homes) and ComStock (commercial). Both
follow the same four stages: characterize, sample, simulate, and post-process
[S1].

### Step 1. Describe the stock as linked probability tables

| | |
|---|---|
| **In** | Census microdata, housing and energy surveys, blower-door tests, real-estate records |
| **Operation** | For each characteristic, cross-tabulate the survey by the things it depends on, using survey weights, then normalize each row to sum to 1 |
| **Out** | One table per characteristic: rows are conditions, columns are options, cells are probabilities |
| **Modeller's choice** | Which dependencies to keep |

A dependency is a "given that". Wall insulation depends on construction
decade, because energy codes spread in the late 1970s [S2]. All ResStock
tables are discrete: even floor area is put in bins [S2].

The choice of dependencies is a trade. More of them keep more real
correlation, but leave fewer survey responses in each row. When a row is too
thin, ResStock borrows from a coarser group, such as the state in place of the
county [S2]. For heating fuel, the published file uses 10 responses as the
threshold [S3].

**Where error enters**

- **Weak or borrowed data.** About a quarter of ResStock's characteristics
  are built from numbers in studies, and ten rest on engineering judgment
  [S2]. All air-leakage values come from tests on detached houses, applied to
  every housing type [S2]. That is a direct weakness for DC, where only 12% of
  sampled homes are detached [T1].
- **Missing links.** If a dependency is left out, the model treats the two
  characteristics as unrelated. The worked example shows a consequence.
- **Commercial coverage.** ComStock's original data covered 62% of commercial
  floor area; colleges were the largest omission [S4]. ([Q4] gives 63% for the
  current release.)

**Check.** Rebuild each table's overall shares and compare them with the
source survey, as ResStock does [S2]. For a city, compare with local records.

### Step 2. Draw the sample

| | |
|---|---|
| **In** | The linked tables and a sample size, *n* |
| **Operation** | Draw characteristics in dependency order until every building is fully described |
| **Out** | A table with one row per synthetic building |
| **Modeller's choice** | Sampling rule and *n* |

Three rules are in use:

| Rule | How it works | Used by |
|---|---|---|
| Random (Monte Carlo) | Draw each option by chance | The simple baseline |
| **Quota** | Multiply *n* by each probability; fill the likeliest combinations first. If half of homes use gas, half of samples do | ResStock [S2] |
| **Low-discrepancy (Sobol)** | A number sequence that spreads points evenly, leaving no gaps or clumps | ComStock, original method [S4] |

Since 2024 Release 2, ComStock works differently. It forms about 12,000
combinations of building type, heating fuel, HVAC type, size, and region, and
gives each 12 samples. It then places those models in real locations using
building-stock data [S5].

**How many samples?** The basic formula, recommended by the ResStock team, is:

> standard error = standard deviation ÷ √*n* [S6]

Quadrupling the sample therefore halves the error. Published convergence tests
found under 15% error for every measure at 1,000 homes, and about 10% at
10,000. Annual energy needs fewer samples than peaks [S1].

I tested this on DC. Each cell is the range that held 95% of 500 random
redraws, against the full DC sample [T2]:

| Homes sampled | Annual electricity | Summer peak | Winter peak |
|---|---|---|---|
| 10 | −35% to +53% | −12% to +116% | −31% to +135% |
| 50 | −20% to +20% | −15% to +28% | −30% to +50% |
| **100** | −13% to +15% | −12% to +18% | **−18% to +35%** |
| 300 | −8% to +8% | −7% to +10% | −14% to +20% |
| 1,000 | −4% to +4% | −4% to +6% | −7% to +9% |

The errors in peak are lopsided. Small samples overstate it, because a few
homes' spikes have not been averaged out.

**Where error enters**

- **Rare features vanish.** An option with 0.1% probability does not appear in
  a sample of 500 [S2].
- **Count-based draws miss large buildings.** ComStock's own example: with 100
  small shops and one very large store in a county, about 100 samples are
  needed to catch the store that uses most of the energy [S4].
- **More samples do not fix bad tables.** They reduce chance error only [S6].

### Step 3. Turn each row into a building model

| | |
|---|---|
| **In** | One row of characteristics |
| **Operation** | A lookup file converts each option into engineering inputs; defaults fill the rest |
| **Out** | A complete simulation input file |
| **Modeller's choice** | Geometry, zoning, and defaults |

ResStock uses more than 100 characteristics per home. ComStock uses about 30
per building, although the simulation needs thousands of inputs [S4]. The gap
is filled by fixed rules and standards. That hidden layer has no spread:
window shading, for example, takes a default value [S2].

Equipment is sized here too. ComStock sizes systems on design-day weather,
then adds 15% for cooling and 25% for heating [S4].

**Check.** Open several finished models and read their inputs. A lookup error
repeats in every building that uses the option (judgment).

### Step 4. Give the building occupants and schedules

A schedule says how much of a load is on at each time step. If every home
shares one average schedule, all homes peak together, and the group load is
too spiky or too flat [S7].

**Homes.** ResStock generates a year of behavior for each occupant [S2, S7]:

1. Sample the number of occupants from census data.
2. Assign each occupant one of four daily patterns, found by grouping
   time-use survey diaries (for example, "day away, evening home").
3. Step through the year in 15-minute steps with a **Markov chain**: the
   chance of the next activity depends on the current activity and the time of
   day.
4. When cooking or laundry starts, sample its duration and power from metered
   appliance data.
5. Merge the occupants. Two people cooking together is one cooking event.
6. Scale the shape so that it adds up to the appliance's annual energy.

Two limits matter for flexibility work. Thermostat schedules are *not* linked
to occupancy: a home can "leave" without its setback changing [S7]. And timing
and annual energy are set separately, so single homes can show unrealistic
power spikes that only average out in a group [S2].

**Commercial.** ComStock samples each building's opening time and duration
from distributions derived from meter data on 6,070 buildings. It then
stretches or shifts all of that building's schedules to match [S4].

### Step 5. Choose the weather

- **TMY (typical meteorological year):** twelve real months from different
  years, each chosen as most typical, joined into one year.
- **AMY (actual meteorological year):** one real year, as it happened.

TMY suits long-run annual energy. It is wrong for grid peaks, for two reasons.
It excludes extremes by design. And neighboring weather stations may use
different source years, so their peaks do not line up when added [S2]. AMY is
also required for any comparison with metered hours [S1].

The evidence:

- **Offices, 30 years, 17 climates:** weather affects peak demand more than
  energy use. Compared with individual actual years, TMY put the medium
  office's peak up to 32% too low and up to 21% too high [S8].
- **DC homes, same 1,265 models, both weather files [T3]:**

| | AMY 2018 | TMY3 | Difference |
|---|---|---|---|
| Annual electricity | 3,164 GWh | 3,145 GWh | −0.6% |
| Summer peak | 750 MW | 772 MW | +2.9% |
| Winter peak | 955 MW | 1,019 MW | +6.7% |
| Winter peak hour | 8 p.m., Jan 4 | 6 a.m., Feb 6 | 10 hours of the day apart |

Note the direction. TMY gave the *higher* DC peaks here, so "TMY understates
peaks" is not a safe rule for one city. A single AMY year is not a safe design
case either. Peaks need several real years.

### Step 6. Simulate: what the engine computes

EnergyPlus solves a heat balance on the air in each zone at every time step
[S9]:

> **C · dT/dt = internal gains + Σ h·A·(T_surface − T) + mixing between zones
> + ṁ·c·(T_outdoor − T) + HVAC output**

In words: the air temperature changes according to heat from people and
equipment, heat from walls and windows, air from other zones, air leaking in
from outside, and whatever the HVAC system adds or removes. *C* is the heat
the air can store. Walls, sun, and radiant exchange set the surface
temperatures in separate balances.

The engine then works in two moves [S9]. It *predicts* the load needed to hold
the setpoint, asks the HVAC model what it can deliver, and *corrects* the
temperature if the system falls short. Fuel use follows from equipment
efficiency.

**Where error enters.** The ResStock team judges heat-transfer equations to be
far less uncertain than stock inputs [S1]. Engines are not identical, though:
the standard cross-program tests showed "a fairly wide range of disagreement
among programs" [S10].

**Check.** Look for hours when setpoints were not met, implausible sizes, and
failed runs.

### Step 7. Weight and add

| Sampling rule | Weight |
|---|---|
| ResStock: every sample equal | Real homes ÷ samples. The 2024 release uses **252.3** [T1] |
| ComStock since 2024: samples unequal | Floor area of the real buildings each model stands for [S5] |
| Our local fit | Chosen so that totals match local counts (see Q13) |

> stock load in hour *t* = Σ (weight × that building's load in hour *t*)

Always add hour by hour, then find the peak. Adding each building's own peak
is a common error: in DC the winter coincident peak is only 41% of the sum of
individual hourly peaks [T2].

## Worked example: one DC rowhouse

This is building 306963 in ResStock 2024 Release 2, a real row in the public
data [T1]. It stands for no actual address.

**A. Draw it.** The published tables give, for the census area "DC, 00102" [S3]:

| Characteristic | Given | Option drawn | Probability |
|---|---|---|---|
| Type | Census area | Attached house | 0.324 |
| Decade | Attached, area | Before 1940 | 0.644 |
| Heating fuel | Attached, area, before 1940 | Natural gas | 0.836 |
| Air leakage | Climate zone, 2,000–2,499 ft², before 1940 | 30 air changes/hour at test pressure | 0.114 |
| Heating setpoint | Climate zone, attached, ducted heating, owner | 72°F | 0.153 |

*Checking the draw.* The area has a national sampling probability of 0.000378,
so a national sample of 550,000 should place 208 homes there. The first three
probabilities multiply to 0.174. We should therefore see 208 × 0.174 = **36**
old, gas-heated rowhouses. The published sample has 208 homes in the area and
**37** of this kind [T1]. The quota method does what it says.

*A seam shows.* This home drew a 72°F heating setpoint and a 68°F cooling
setpoint. They come from separate tables, so the pair is contradictory.
ResStock's rule is to average them and hold the result, here 70°F, all year
[S2]. Such repairs are normal, and they are why one synthetic home should
never be read as a real one.

**B. Simulate it.** Published results [T1]:

| | |
|---|---|
| Gas | 32,952 kWh, of which heating 26,912 |
| Electricity | 10,034 kWh, of which cooling 4,334 and plug loads 2,195 |
| Highest 15-minute electric load | 8.2 kW |
| Peak heating load | 57.9 kBtu/hour |

*A hand check on the heating load (illustrative).* Assume 8-foot ceilings, and
that natural leakage is one-twentieth of the test value, a common rule of
thumb (unverified recollection). The 2,152 ft² home then leaks about 430 cubic
feet per minute. At 17°F outside and 70°F inside, warming that air takes
1.08 × 430 × 53 ≈ 25 kBtu/hour, over 40% of the simulated peak. Air leakage,
taken from detached-house tests, is thus carrying much of this result.

**C. Weight it.** 10,034 kWh × 252.3 = **2.53 GWh**. In the hour of the DC
residential summer peak the home draws 2.73 kW, so it contributes 0.69 MW, not
the 2.1 MW that its own peak would suggest.

**D. Add it to the rest.**

| Level | Models | Homes represented | Annual electricity | Summer peak |
|---|---|---|---|---|
| This home | 1 | 252 | 2.53 GWh | 0.69 MW |
| Attached houses | 311 | 78,466 | 963 GWh | not computed |
| All DC homes | 1,265 | 319,162 | 3,164 GWh | 750 MW |

## Which inputs drive the results

These rankings measure *influence across the sample*: how much a
characteristic's variation explains differences between buildings. They cannot
reveal an error shared by every building.

| Input | Annual energy | Peak | Evidence |
|---|---|---|---|
| **Heating system and fuel** | **First** for DC electricity and gas | **First by far** for DC winter peak | [T4] |
| **Floor area** | Second in DC | First for DC summer peak; third in Chicago area | [T4], [S1] |
| **Cooling type and efficiency** | Lower | Top two for Chicago-area summer peak; second in DC | [S1], [T4] |
| **Setpoints** | Small in DC | Cooling setpoint fourth in Chicago area; small in DC | [S1], [T4] |
| **Occupants and usage** | Third in DC electricity | Small in group peak; large for single homes | [T4], [T2] |
| **Air leakage** | Small for electricity; third for DC gas | Fourth for DC winter peak | [T4] |
| **Commercial: equipment and lighting levels and hours, outdoor air** | Top group in both published cases, scored across energy-shape measures together | Not reported separately | [S1] |

Two points for interpretation:

- **Fuel changes the ranking.** ResStock's documentation calls air leakage the
  leading driver of home heating and cooling *loads* [S2]. Yet it ranks low
  for *electricity* near Chicago, where most heat is gas [S1]. As DC
  electrifies, air leakage should climb the electric ranking (judgment).
- **Schedules act through timing.** They rank low here because the group has
  already averaged them. Remove the diversity and the peak is wrong.

The best evidence that inputs matter more than the engine is a before-and-after
record. Before calibration, ResStock overstated Baltimore's peaks by 68% in
summer and 61% in winter. After three years of input, schedule, and model
corrections, the errors were 10% and 22% [S1]. The engine was EnergyPlus
throughout.

## Two alternatives

### Deterministic archetypes

One typical building per segment is simulated and multiplied by the count.
This is quick, transparent, and enough for annual energy by segment if the
typical building is well chosen (judgment). It fails on peaks and on spread:

- **Peaks.** Among 155 occupied pre-1940 DC rowhouses, homes average a 10.7 kW
  peak of their own, but the group peaks at 4.0 kW per home [T2]. Scaling up
  one home with a realistic schedule would overstate the peak about 2.7 times.
- **Spread.** A Kuwait City study of 140 houses found that drawing occupancy,
  lighting, and cooling setpoints from distributions fitted measured energy
  use significantly better than two fixed-archetype methods (abstract only:
  a lead) [S11].

Diversity does not always change much. Adding varied operating hours to about
25,000 Los Angeles commercial buildings improved calibration by 1% [S12].

### Simplified thermal models (resistance–capacitance)

These replace the detailed heat balance with an electrical analogy. Insulation
is a resistor (R), thermal mass is a capacitor (C), and temperature is
voltage. The simplest version has one of each:

> C · dT/dt = (T_outdoor − T) / R + heat supplied

*Illustrative example.* The rowhouse above loses 57.9 kBtu/hour at a 53°F
difference, or 1.09 kBtu/hour per °F. Assume it stores 10 kBtu per °F. Its
time constant, R × C, is 10 ÷ 1.09 ≈ 9 hours. Switch the heat off for two
hours at 17°F outside, and the indoor temperature falls from 70°F to about
60°F. That is the calculation behind any "how long can we curtail heating?"
question, and it shows why a leaky home offers little flexibility.

OCHRE, an open home model, uses a multi-node version. Its R and C values
derive from EnergyPlus files, some adjusted to match EnergyPlus results. It
also multiplies the air's heat capacity by 7, where published values range
from 3 to 15 [S13]. That multiplier directly affects short-term temperature
swings, so it should be tested in any flexibility study (judgment).

**Use them for** control, dispatch, and repeated runs. **Do not use them as**
a more accurate source of annual loads. [Q2] treats OCHRE as conditional for
DC homes.

A third shortcut is a statistical emulator trained on simulation results. One
trained on ComStock reached 14.8% hourly error in total load, with errors of
11.2% in peak time and 7.5% in peak size [S14]. Emulators cannot be trusted
for upgrades outside their training data [S1].

## Failure modes and how to detect them

| Failure | Sign | Test |
|---|---|---|
| Too few samples | Spiky load; one home dominates | Compute standard error; redraw the sample and compare peaks |
| Shared schedules | Sharp group peak | Compare group peak with the sum of own peaks; ratios near 1 are wrong for homes (DC winter: 0.41 [T2]) |
| Wrong stock mix | Annual total off in one segment | Compare type, decade, fuel, and floor area with local records |
| Two errors cancelling | Good annual fit, poor monthly or hourly fit | Check fuels, seasons, and end uses separately. NREL found some fixes made errors *worse*, because the model had been right for the wrong reason [S1] |
| Non-coincident weather | Peak too low across several stations | Use one AMY year for the whole area |
| One weather year | Peak changes with the year | Run several years; report a range |
| Reading one model as one building | Odd input pairs | Report groups only |
| Coarse source data shown on a fine map | Neighborhoods differ only by chance | Trace each characteristic to the geography of its source |

**A warning about published uncertainty.** NREL reports peak uncertainty of
3–9% for ResStock [S1]. That figure moves inputs within an assumed range (0.4
standard deviations) and excludes sampling error and model form. It is not an
accuracy claim. The Baltimore errors of 10% and 22% are the better guide.

## What it cannot do

- Predict a named building's load.
- Say how many people will adopt a measure. Upgrades are assigned by rule [S2].
- Resolve differences finer than its source data.
- Give one trustworthy peak for a feeder from a few dozen samples.
- Validate itself. That needs outside load data (M5–M7, Q5).

## What it takes

| | Borrow published results | Run your own sample |
|---|---|---|
| **Data** | Library plus local building records | The same, plus edited tables and weather files |
| **Tools** | Python; no simulation | ResStock or ComStock workflow, EnergyPlus |
| **Computing** | Laptop. I read total load for all 1,265 DC homes in under a minute | About 42 core-hours per scenario for 10,000 homes [Q2] |
| **Skill** | Survey weighting, data checks | Building simulation and debugging |

At full scale, 550,000 homes take a few hours on a supercomputer and produce
about 500 GB [S2].

## What contradicts or complicates the answer

- The claim that inputs outweigh physics is a team judgment supported by the
  calibration record. I found no study that isolates the two for a US stock.
- My DC rankings place setpoints low; the Chicago-area ranking places the
  cooling setpoint high. Climate, fuel, and method all differ.
- ResStock's documentation says quota sampling converges faster than random
  sampling, but the rates it prints do not support this as written [S2]. I
  relied on the standard-error formula instead.
- With good meter data, simulation can be accurate at district scale. A
  Portland, Oregon model tuned on over 9,000 customers' meters reached 2.6%
  error in daily peak during a heatwave [S15]. We will not have those data.

## Gaps

- **ComStock's current reference document (2025)** and the ResStock and
  ComStock documentation sites were blocked. I used the 2023 ComStock document
  [S4] and the sites' source files on GitHub. To close: open network access.
- **Simplified versus detailed models:** no opened source gave a like-for-like
  load error. To close: run both on 20 DC homes.
- **Journal sensitivity studies** (City Energy Analyst; University College
  London) were found in search but blocked. They are not used here.
- **DC rowhouse and apartment air leakage:** no local data found. To close:
  blower-door results from DC's efficiency programs.
- **Peak across many weather years for DC:** not published in a form I found.

## New questions raised

1. Can DC's efficiency programs share anonymized blower-door results? (Q3)
2. How do DC peaks change across 10 or more actual weather years? (M5–M7)
3. How much do neighboring areas' samples distort a DC neighborhood when used
   to raise the sample count? (Q4)

## Own calculations

All use ResStock 2024 Release 2 for DC [S16]: 1,265 homes, each with a weight
of 252.3. They test the *model*, not real DC loads. The 2025 release
supersedes this one [Q4]; I used 2024 because it has matching AMY and TMY3 runs.

- **T1. Sample facts.** Read from the DC results file and the ResStock tables
  tagged for that release [S3].
- **T2. Sampling error.** Hourly total electricity for all 1,265 homes, 2018
  weather. For each size, 500 random redraws with replacement; annual total,
  June–September peak, and December–February peak compared with the full
  sample. Simple random redraws probably overstate the error of quota sampling.
- **T3. Weather comparison.** Same homes and characteristics under both
  weather files; state aggregates summed to hours. One AMY year only.
- **T4. Input ranking.** Random-forest models predicting each home's annual
  use and its load in the ten highest group hours of each season. Influence is
  the loss of accuracy when an input group is shuffled. Models explained
  73–83% of variance on held-out homes. Correlated inputs share credit, so
  treat the order, not the values, as the result.

## Sources

All accessed 2026-12-23.

| # | Title | Author / organization | Date | Type | URL |
|---|---|---|---|---|---|
| S1 | End-Use Load Profiles for the U.S. Building Stock: Methodology and Results of Model Calibration, Validation, and Uncertainty Quantification (sections 2.2–2.5, 3.1, 3.2.10, 4.4, 5.1) | Wilson et al., NREL | 2022 | Laboratory | https://www.osti.gov/servlets/purl/1854582 |
| S2 | ResStock Technical Reference Documentation v3.3.0 (sections 2, 3, 4.1.5, 4.3.5, 4.4.5) | Reyna et al., NREL | Jul 2025 | Tool documentation | https://www.osti.gov/servlets/purl/2583488 |
| S3 | ResStock housing characteristics tables, tag v3.2.0-2024.2 (building type, vintage, heating fuel, infiltration, heating setpoint). The 10-response rule is from the current `develop` version of the heating fuel file | NREL | 2024 | GitHub repository | https://raw.githubusercontent.com/NREL/resstock/v3.2.0-2024.2/project_national/housing_characteristics/Heating%20Fuel.tsv |
| S4 | ComStock Reference Documentation, Version 1 (sections 3, 4.1.7, 4.2, 4.8.3) | NREL | Mar 2023 | Tool documentation | https://www.osti.gov/servlets/purl/1967948 |
| S5 | New ComStock Sampling Method; Sample Size Considerations | ComStock team | n/d | Tool documentation | https://raw.githubusercontent.com/NatLabRockies/ComStock.github.io/main/docs/resources/explanations/new_sampling_method.md ; https://raw.githubusercontent.com/NatLabRockies/ComStock.github.io/main/docs/resources/explanations/sample_size_considerations.md |
| S6 | Number of Samples | ResStock team | n/d | Tool documentation | https://raw.githubusercontent.com/NatLabRockies/ResStock.github.io/main/docs/resources/explanations/Number_of_samples.md |
| S7 | Stochastic simulation of residential building occupant-driven energy use in a bottom-up model of the U.S. housing stock | Chen et al. | 2021 preprint | Preprint of peer-reviewed paper | https://arxiv.org/pdf/2111.01881 |
| S8 | A Fresh Look at Weather Impact on Peak Electricity Demand and Energy Use of Buildings Using 30-Year Actual Weather Data | Hong, Chang, Lin; LBNL | 2013 | Peer-reviewed | https://www.osti.gov/servlets/purl/1171482 |
| S9 | EnergyPlus Engineering Reference: Basis for the Zone and Air System Integration | EnergyPlus team | n/d (develop branch) | Tool documentation | https://raw.githubusercontent.com/NREL/EnergyPlus/develop/doc/engineering-reference/src/integrated-solution-manager/basis-for-the-zone-and-air-system-integration.tex |
| S10 | Twenty Years On!: Updating the IEA BESTEST Building Thermal Fabric Test Cases for ASHRAE Standard 140 (preprint) | Judkoff, Neymark (NREL and J. Neymark & Associates) | Jul 2013 | Conference | https://www.osti.gov/servlets/purl/1087793 |
| S11 | Three Methods for Characterizing Building Archetypes in Urban Energy Simulation: A Case Study in Kuwait City (**abstract only**) | Cerezo et al., MIT | Dec 2015 | Conference | https://dspace.mit.edu/handle/1721.1/106272 |
| S12 | Modeling Occupancy-Driven Building Loads for Large and Diversified Building Stocks through the Use of Parametric Schedules (abstract and parts of text) | Bianchi et al., NREL | Jun 2020 | Peer-reviewed | https://www.osti.gov/pages/servlets/purl/1660214 |
| S13 | OCHRE documentation: Modeling Approach | NREL | n/d | Tool documentation | https://raw.githubusercontent.com/NREL/OCHRE/main/docs/source/ModelingApproach.rst |
| S14 | High-Resolution Hourly Surrogate Modeling Framework for Physics-Based Large-Scale Building Stock Modeling (abstract and results passages) | Zhang et al., NREL | n/d on copy read | Peer-reviewed | https://www.osti.gov/servlets/purl/1820582 |
| S15 | Calibration of urban building energy model using smart meter data for district peak load prediction (abstract, limitations, conclusions) | Zhang et al., LBNL | Jan 2026 | Peer-reviewed | https://www.osti.gov/servlets/purl/3018884 |
| S16 | ResStock 2024 Release 2, AMY2018 and TMY3: DC metadata, state aggregates, individual homes | NREL / OEDI | 2024 | Dataset | https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/2024/resstock_tmy3_release_2/README.md ; same path with `resstock_amy2018_release_2` |

## What this means for our model

| # | Choice | Status |
|---|---|---|
| 1 | Borrow published ResStock and ComStock profiles as the core; run our own simulations only for cases they lack | Supported for the mechanics; judgment on sufficiency |
| 2 | Put local effort into heating system and fuel, floor area, building type, and cooling type first, because these drive DC energy and peak | Supported by T4, for homes only |
| 3 | Never scale one archetype to a peak. Add many diverse profiles hour by hour, then find the peak | Supported |
| 4 | For a residential peak, use at least 1,000 profiles where possible and never fewer than 300 without a stated range. Below that, borrow similar homes from nearby areas | 1,000 supported; 300 is judgment from T2 |
| 5 | Publish a redraw range with every neighborhood peak | Supported |
| 6 | Use actual weather years for all grid, VPP, microgrid, and bill work. Keep TMY for long-run annual energy only | Supported |
| 7 | Test peaks on several actual years, including a severe winter | Supported in principle; data source open |
| 8 | Treat DC air leakage as a known weak input, and show results at a tight and a leaky value | Judgment |
| 9 | Use simplified thermal models only for dispatch and flexibility, after a comparison with EnergyPlus on DC homes | Judgment; accuracy open |
| 10 | Quote measured peak errors (10% summer and 22% winter for Baltimore), not the 3–9% input-uncertainty range | Supported |

## Check

Independent check, 2026-12-23.

**Verdict: passed with corrections.** The seven steps, the equations, and the
worked example are right, and the DC calculations reproduce. Three things must
be corrected before anyone learns or builds from this text: the ComStock weight
definition, the assumption that ComStock's 2018 profiles share one local
weather year, and the account of simulation emulators.

**Claims checked:** about 75 of 85 (approximate). All 16 sources were opened;
S11 is still abstract only. Not checked: [Q#] citations beyond Q2 and Q4, the
"under a minute" download time, and items labelled judgment, except for
reasoning.

### What was rerun

The study says nothing about scripts, and none is in `analysis/`. We rebuilt the calculations from the
public files with our own code, except that our input ranking follows the
researcher's grouping of inputs, found in working files.

| Item | Result |
|---|---|
| T1 sample facts and the draw | **Reproduced**: 1,265 homes; weight 252.3; all five probabilities; 208 homes in the area; 36 expected, 37 found |
| T2 sampling error | **Reproduced** within about 3 points for 50 or more homes, and 14 points at 10. For 100 homes, winter peak: −20% to +33% (study: −18% to +35%) |
| T2 coincidence and rowhouses | **Reproduced**: 0.41; 155 homes; 10.7 kW against 4.0 kW |
| T3 weather | **Reproduced** exactly, but fragile (problem 5) |
| T4 input ranking | **Reproduced** in order; variance explained 73–83% |
| Worked example and hand checks | **Reproduced**: 2.53 GWh, 0.69 MW, 25 kBtu/hour, 9 hours, 60°F |
| "Not computed" cell | Attached houses contribute **254 MW** in the hour of the DC summer peak |

### Problems

| # | Claim | Source | What is wrong | Severity |
|---|---|---|---|---|
| 1 | ComStock weight: "Floor area of the real buildings each model stands for" | S5 | **Wrong as a definition.** The weight is a *count* of real buildings: real floor area ÷ model floor area, then scaled to national totals. In the DC file, weight 5.09 × 5,500 ft² = 27,979 ft². Putting a floor area into the study's own formula (weight × load) would overstate load thousands of times | **Changes the method taught** |
| 2 | "Use one AMY year for the whole area"; choice 6, "Use actual weather years for all grid, VPP, microgrid… work", Supported; choice 1, borrow ComStock profiles, "Supported for the mechanics" | ComStock 2025 R3 reference, section 3.4.3 | Since 2024 Release 2, ComStock reuses models across a region **without regard to weather**. NREL calls this a "key regression": local peaks "will have unaligned weather files", with subfeeder work the main use harmed. We tested the DC file: **only 50% of floor area was simulated on the Washington National weather file**; the rest spans 56 others, as far as Georgia. "AMY 2018" does not give aligned weather for DC commercial buildings | **Changes the answer** for neighborhood, feeder, and microgrid commercial peaks |
| 3 | Emulator "reached 14.8% hourly error", 11.2% in peak time, 7.5% in peak size | S14 | These are the **commercial** results. The same paper's **residential** case had 50% hourly error, average daily peak time wrong by up to 3.2 hours, and peak size by up to 22%. The authors call it "relatively poor". The study omits it | **Changes the answer** for residential emulators |
| 4 | Air-leakage weakness: "tests on detached houses" | S3, Infiltration file | True, but half the story. The same file says the values for homes built **before 1940 and in the 1940s are copied from 1950s homes**. These are 47% of DC's sample, and the worked example is one. The DC rowhouse leakage input rests on neither the right type nor the right age | Changes a finding (strengthens choice 8) |
| 5 | "Which weather year is used changes the peak far more than the annual total": 0.6% against 6.7% | T3 | Rests on one hour in each of two years. Averaged over the ten highest winter days, the gap is **1.5%** (summer 4.2%). The 0.6% also hides offsetting shifts: cooling −13%, electric heating +11%, gas heating +10%. "10 hours of the day apart" is not robust: in AMY, 6 a.m. on Jan 5 is within 1% of the peak. S8 supports the principle; T3 is weak support | Changes a headline figure |
| 6 | "The best evidence that inputs matter more than the engine" is the Baltimore record | S1, 5.1.2 | It does not test this. The changes included model physics (for example, masonry walls), as the study's own "model corrections" says. No engine was varied | Overstated |
| 7 | "Quote measured peak errors (10%… 22%… for Baltimore)", Supported; "the better guide" | S1, 5.1.2 | One utility territory, an older ResStock version, average daily profiles, and different weather years before and after. S1 assumes about ±10% uncertainty in the utility data. In the same comparison, PG&E's summer error stayed at 45%. Not an accuracy figure for DC or for the 2024 release | Overstated: judgment |
| 8 | "Such repairs are normal" (heating setpoint above cooling setpoint) | S2; our count | It affects **34% of DC sample homes, 37% of occupied ones**. All of them are held at one averaged temperature all year. This matters for any thermostat-based flexibility estimate | Understated |
| 9 | Input table and choice 2, effort on "floor area, building type… Supported by T4" | T4, S1 | Building type is recommended but missing from the table (third or fourth in our rerun). So is insulation: attic insulation is a top-ten input for 12 of 14 measures near Chicago. The Chicago summer ranking covers only detached homes without electric heat. Influence within the sample does not show where local data are most wrong, as the study itself says | Change to judgment |
| 10 | "At least 1,000 profiles… Supported" | S1, S6, Q4 Check | Must say **unique** profiles. DC has 1,265 in total and 208–352 per census area, so no DC neighborhood can meet it. At 300, the 95% range is still about −14% to +20% | Changes a specification item |
| 11 | "It shows why a leaky home offers little flexibility" | Illustrative example | The storage value, 10 kBtu per °F, is assumed. A brick rowhouse may store more: at 25, the home falls to 66°F, not 60°F. An illustrative number is used as a finding | Relabel |
| 12 | "Large for single homes [T2]" (occupants) | T2 | T2 measures sampling spread, not the effect of occupants | Unsupported |
| 13 | "About 42 core-hours" | Q2 | Q2's Check marks the underlying timing unreproduced; not said here | Minor |
| 14 | Colleges "the largest omission" | S4 | Correct for the 2023 version, by energy use. The 2025 document names mixed-use offices | Minor, dated |
| 15 | "A fairly wide range of disagreement among programs" | S10 | Describes example results for cases first published in 1995, in a paper about replacing them. A 2020 update exists (OSTI 1643690) but its host is refused | Minor, dated |

### Reasoning weaknesses

- **Quota sampling is described too kindly.** S2 also warns that an option at
  1% *nationally* may get few or no samples when it is split across many
  conditions, even at 550,000. The study mentions only the 0.1% case. This
  matters for heat pumps and other uncommon DC equipment.
- **T2 tests simple random redraws of a finite library.** It measures chance
  error against that library, not against DC. The study says so in part.
- **Choice 6 cites no evidence for bills.** Its own annual result moved 0.6%.

### Against the six-part standard

Purpose, steps with operations, worked example, and limits: **met**. Two are
partial. *Error size* is missing for steps 3 and 4 and is not stated as
missing. *What it takes* gives no working time for either route.

### New evidence from newly reachable sources

- **ComStock 2025 Release 3 and 2026 Release 1 reference documents now open**
  through GitHub, which closes a listed gap. The 2025 document confirms 63%
  coverage, 15% and 25% oversizing, and the 6,070 metered buildings. It adds
  the exact design (12,835 segments × 12 = 154,020 models, each real building
  drawn three times) and the weather regression above.
  https://raw.githubusercontent.com/NatLabRockies/ComStock.github.io/main/assets/files/comstock_reference_documentation_2025_3.pdf
- **ComStock 2025 Releases 1–3 overstate weights in 27 states**, by 66% of
  floor area in Virginia. **DC is not affected.** It matters for the
  requirement that the method transfer to other communities.
  https://raw.githubusercontent.com/NatLabRockies/ComStock.github.io/main/docs/resources/explanations/2025_releases_1_2_3_building_weights_known_issue.md
- **A like-for-like simplified-versus-detailed comparison exists**, which
  partly closes the gap the study rates "Low" confidence. OCHRE against
  EnergyPlus for **one new, very efficient Colorado home with a heat pump**,
  nothing like a DC rowhouse: total −0.4%, heating −8.7%,
  cooling +0.8%, water heating +4.1% over a year. No peak error is tabulated,
  and the authors plan tests on more buildings. (Blonsky and others, 2021.)
  https://www.osti.gov/servlets/purl/1772999
- **S1 used metered data from DC**: 3,898 Pepco commercial buildings in 518
  groups, for commercial calibration. The study does not mention it.

Still closed: the ResStock and ComStock websites and the journal sensitivity
studies.

### What the synthesis may rely on

- The seven-step procedure, the heat-balance and one-resistor equations, and
  the ResStock weight.
- The worked example, including the draw, and the T2 sampling table as ranges
  for the ResStock library.
- "Add hour by hour, then find the peak", and never scale one home to a peak.
- Heating system and floor area as the leading drivers *within the DC sample*.

### What it must not rely on

- The ComStock weight definition as written.
- ComStock's "2018 weather" as aligned within DC for local peaks, without
  first filtering or re-simulating.
- 6.7% as the effect of weather year on DC's winter peak.
- The 14.8% emulator error for homes.
- Baltimore's 10% and 22% as the model's expected error in DC.
