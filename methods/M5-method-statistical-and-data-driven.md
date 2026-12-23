# M5 — Method deep dive: statistical and data-driven models

**Prompt:** `prompts/M5-method-statistical-and-data-driven.md`
**Date:** 2026-12-23
**Check status:** passed with corrections

## Answer

Statistical models learn a relationship from measured energy and apply it
elsewhere. The equations are simple; what they can tell you is fixed by the
data they were trained on.

I ran the two methods that matter most on DC's own benchmarking file. With
monthly bills, a change-point model describes a typical building well (median
fit error 5%), but its split of electricity into base, heating and cooling is
unstable from year to year. With building attributes alone, the best model
explained about 40% of the variation between buildings. The median
single-building error was 24% (32% with assessor data only), falling to about 5–8%
for a random group of 50. That gain shrinks for real neighborhoods and for
buildings smaller than those in the training data.

The hypothesis is **supported, with one correction**: "well in aggregate" holds
for groups that resemble the training set. None of these methods yields an
hourly shape from monthly data without a borrowed shape, or a response to
equipment the data has never seen.

## Confidence

- **High** on the mechanics, and that hourly shape and scenario response are
  missing.
- **Medium** on the DC accuracy figures [A]: real data, one analyst, one main
  year, light screening, not independently checked.
- **Low** on errors for buildings under 25,000 sq ft, homes and federal
  buildings. No measured DC data was available to test them.

**[A]** marks my own calculation, described under "How the DC tests were run".

## The method, step by step

Terms used throughout:

- **EUI** (energy use intensity): annual energy divided by floor area. Here it is
  *electricity only*, in kBtu per square foot, unless stated.
- **CV(RMSE)**: typical error as a share of average use.
- **R²**: share of variation explained; 1 is perfect, 0 is no better than the
  average.
- **Degree-days**: how far, and for how long, outdoor temperature sits below
  (HDD) or above (CDD) a chosen base temperature.

### 1. Top-down econometric models

**Question answered:** how does total use for a state or customer class move with
price, income, population and weather?

1. **Assemble a panel:** yearly or monthly sales by class, with price, income,
   population and degree-days. One place's history is rarely enough, because the
   drivers trend together; the classic US study pooled states and years [S1].
2. **Choose the form.** The constant-elasticity model with a lag [S1]:
   `log Q(t) = a + λ·log Q(t−1) + β₁·log(price) + β₂·log(income) + …`
   An *elasticity* is the percentage change in use for a 1% change in a driver.
3. **Estimate** by least squares. Because last year's use is a regressor,
   ordinary least squares can mislead if errors persist; the study checks it with
   a second estimator [S1].
4. **Read off responses:** short-run is `β`; long-run is `β/(1−λ)` [S1].
5. **Forecast** by feeding in projected drivers.

**Worked example (Maine, residential) [S1, Table B-2].** Short-run price
elasticity is −0.36 and long-run −1.29, so `1−λ` = 0.28: about 28% of the
response arrives in year one. The other estimator gives −0.14 and −1.22. The
data covers 1947–1970; use the arithmetic, not the values.

**A more recent example.** In EIA's short-term model (2006 version), 10% more
cooling degree-days from May to September raised residential electricity use about 2.6% and commercial
about 1.1% [S2].

**Where error enters.** Estimator choice (above, a short-run value differs by more
than twofold), and drivers that move together. The study itself warns that a
close fit does not make projections reliable [S1].

**Cannot do.** Buildings, end uses or hours; or a technology change absent from
the history. **Takes:** a spreadsheet or Python, public EIA data, a few days
(judgment).

### 2. Change-point (degree-day) models of monthly bills

**Question answered:** how much of one building's use follows the weather, and
what would it be in a normal year? This is the core method for DC's data.

The open specification is CalTRACK [S3], implemented in OpenDSM, formerly
OpenEEmeter (Apache 2.0) [S4].

1. **Convert bills to use per day** for each month: energy ÷ days.
2. **Compute average HDD and CDD per day** from daily mean temperature:
   `HDD = average of max(T_base − T, 0)`; CDD is the reverse. Repeat for many base
   temperatures. CalTRACK recommends searching 30–90 °F, in steps of at most 3 °F.
3. **Fit candidates** by least squares, weighting each month by its days:
   `use/day = μ + β_H·HDD + β_C·CDD`
   Fit heating-only, cooling-only, both, and flat. For gas, omit cooling.
4. **Reject impossible models:** every coefficient must be positive, and the
   cooling base must be at or above the heating base.
5. **Keep the highest adjusted R²** (R² penalized for extra terms).
6. **Split the year:** base = `μ × 365`; heating = `β_H × annual HDD`; cooling =
   `β_C × annual CDD`.
7. **Normalize:** put typical-year degree-days into the same equation.

Modeller's choices: free or fixed base temperatures; months of data; which
weather station.

#### Worked example: one real DC building [A, S5, S6]

A 120,488 sq ft multifamily building (built 1987, Portfolio Manager ID
33521335), 2023, weather from Reagan National Airport.

| Month | Mean °F | HDD/day (55°) | CDD/day (55°) | Actual kWh/day | Fitted kWh/day |
|---|---|---|---|---|---|
| Jan | 45.2 | 10.1 | 0.3 | 2,775 | 2,783 |
| Apr | 62.1 | 0.6 | 7.7 | 2,062 | 2,031 |
| Jul | 81.6 | 0.0 | 26.6 | 3,016 | 3,066 |
| Oct | 63.1 | 0.2 | 8.3 | 2,025 | 2,017 |
| Dec | 45.5 | 9.5 | 0.0 | 2,816 | 2,681 |

(Five of the twelve months used are shown.)

- **Fitted model:** `kWh/day = 1,497 + 125.0·HDD + 59.0·CDD`, R² 0.96,
  CV(RMSE) 2.7%.
- **January by hand:** 1,497 + 125.0×10.1 + 59.0×0.3 ≈ 2,777. The table differs
  slightly because degree-days are rounded.
- **Annual split of 917 MWh:** base 546 (60%), heating 160 (17%), cooling 210
  (23%).
- **Next-year test:** with 2024 weather it predicts 966 MWh; actual was 952
  (+1.5%).
- **Normalized:** 977 MWh a year averaged over 2018–2024 weather. 2023 was mild.

**The catch.** The mildest month used 2,025 kWh/day. Treat that as the base and
the base is 81% of the year, not 60%. The fit is excellent either way. Twelve
points pin down the *total* curve, not the *split*.

#### What happens across all of DC [A]

| Test | Electricity | Gas |
|---|---|---|
| Buildings fitted, 2023 | 2,677 | 2,113 |
| Median R² / CV(RMSE) | 0.92 / 4.7% | 0.94 / 15.2% |
| Energy-weighted split | Base 81%, heating 6%, cooling 13% | Base 46%, heating 54% |
| Next-year error, median building, 2022→2023 | 10.0% (reusing last year: 13.1%) | 23.1% (32.0%) |
| Same, 2023→2024 | 11.6% (reusing last year: 11.6%) | 24.3% (26.7%) |
| All buildings summed, by month, 2023→2024 | 5.6% (reusing last year: 4.2%) | 9.0% (10.0%) |

1. **Fit is not forecast.** A 5% fit becomes 10–12% a year ahead, as occupancy and
   operations change.
2. **Extrapolation bites.** Fitted on a mild January 2023 (45 °F), the summed
   electricity model over-predicted January 2024 (40 °F) by 14%. For winter peaks
   and electrification, fit on several years that include a cold one.
3. **The split is fragile.** Refitted for 2022 and 2023, the median building's
   base share moved 8 percentage points, and one building in ten moved 23 or more.
   The citywide split was steadier (base 81–82% in 2022–2024).
4. **Base temperatures matter.** Fixing them at 60 °F and 70 °F raised the 2023
   citywide base from 81% to 88% and cut cooling from 13% to 8%.

**Published evidence agrees.** CalTRACK tested 1,077 Oregon homes on billing data:
free base temperatures left 357 with no weather signal, against 479 with fixed
ones, though mean R² barely moved (0.495 against 0.480) [S3]. In 163 submetered
Austin homes, fixed 65 °F gave a 10% median error in base load, against about 1.6%
with fitted temperatures, but using *daily* data [S7]. A related monthly method,
tested on homes, reported average HVAC error below 18% [S8].

**Cannot do.** Identify equipment: "heating" electricity may be fans, pumps or heat
pumps. Separate water heating from other base load. Separate weather from calendar
effects, such as school holidays. **Misuse:** quoting R² as proof that the split is
right. **Takes:** 12 months of bills, daily temperature, a laptop. All DC buildings
fit in minutes.

### 3. Conditional demand analysis (CDA)

**Question answered:** how much does each appliance use, without submeters?

1. **Collect** bills *and* a survey of who owns what, for the same homes.
2. **Create ownership flags:** `D = 1` if the home has the appliance, else 0.
3. **Regress** total use on the flags, each scaled by drivers [S9]:
   `Load(i,t) = Σ over appliances j of f_j(size, people, weather)·D(i,j) + error`
4. **Read each term** as that appliance's use.
5. **Add outside knowledge** where data cannot separate appliances. A New York
   study gave earlier end-use estimates equal weight with the data for all but one
   end use [S9].

**Worked example (illustrative).** Homes with electric water heaters average
9,800 kWh; otherwise identical homes without average 6,900. The estimate is 2,900
kWh. If 96% of homes own the appliance, the "without" group is tiny and the
estimate becomes noise.

**Where error enters.** Near-universal appliances. In the New York study (181
usable homes), plain least squares failed for clothes washers (95.7% ownership) and
microwaves (93.1%) but worked for electric heating and cooling [S9].

**What replaced it.** EIA's household survey used statistical end-use regression
until 2009. It now builds engineering estimates and reconciles them to bills,
moving the *least certain* end uses most [S10]. **Worked example (illustrative):**
heating 4,000 ± 1,200 kWh, everything else 6,000 ± 600, bill 11,000. The 1,000 gap
is shared by squared uncertainty, 1.44 to 0.36, so heating gains 800 and the rest
200. Plain scaling would give 400 and 600. **This reconciliation step is the part
worth copying.**

**For us:** CDA is not usable directly. DC publishes no home-level bills matched to
appliances. Its results reach us through RECS and ResStock.

### 4. Predicting energy from building attributes

**Question answered:** what do unmetered buildings use, given buildings that report?

1. **Clean.** Drop missing or impossible EUIs; decide which floor area to trust.
   (Q3: the two DC areas differ by over 10% in 57% of records.)
2. **Join** to assessor data by parcel. In my test, 77% of records matched a
   commercial assessor record on exact text [A].
3. **Choose the target.** Usually `log(EUI)`, because EUIs are skewed.
4. **Choose the learner:**
   - *Type average:* total energy ÷ total area by building type.
   - *Linear regression:* `log(EUI) = a + b₁·type + b₂·log(area) + b₃·year + …`
   - *Tree ensembles* (random forest, gradient boosting): many small decision
     trees, averaged or added in sequence.
5. **Cross-validate:** split into ten parts, train on nine, predict the tenth,
   rotate. Report only these held-out errors.
6. **Correct log bias.** `exp(predicted log)` gives something near a median, so
   sums run low. Multiply by the average of `exp(residual)`.
7. **Predict** `EUI × floor area` for each unmetered building, and sum.
8. **Reconcile** to the utility total.

#### Worked example: DC, 2,677 buildings, 2023 electricity [A, S5]

*By hand.* DC multifamily buildings average 27.6 kBtu per sq ft (total ÷ area). An
unmetered 100,000 sq ft building is estimated at 2.76 million kBtu, or 809 MWh. The
middle half of real buildings spans 17.5–31.5, or 513–923 MWh. That spread is the
single-building uncertainty.

*Held-out results.* The last columns show typical (median) and bad-case (90th
percentile) error in the total for randomly drawn groups.

| Model | R² (log) | Median building error | Groups of 10 | Groups of 50 | Groups of 200 |
|---|---|---|---|---|---|
| Type average × area | 0.20 | 27% | 10% / 29% | 5% / 15% | 3% / 11% |
| Linear regression | 0.37 | 26% | 12% / 33% | 8% / 18% | 6% / 12% |
| Random forest | 0.41 | 24% | 9% / 26% | 5% / 14% | 3% / 11% |
| Gradient boosting | 0.37 | 24% | 10% / 27% | 5% / 15% | 4% / 11% |
| Gradient boosting, **assessor data only** (1,981 buildings) | 0.37 | 32% | 14% / 37% | 8% / 21% | 5% / 23% |

- **For group totals, the type average nearly matches machine learning.** The
  fancier models help mainly in ranking buildings.
- **The assessor-only row is the honest one.** Unbenchmarked buildings have only
  assessor type and area.

*Two harder tests:*

| Test | Result |
|---|---|
| Wards, not random groups (gradient boosting) | Errors from −16% to +8%, plus −25% in Ward 8, which falls to −4% without the Blue Plains wastewater plant |
| Train on 50,000+ sq ft; predict 832 smaller buildings (732 of them 25,000–50,000, the rest 10,000–25,000) | Type average **21% too high** in total; linear regression −2%; tree models −11% |

Smaller DC buildings use less per square foot: the multifamily median is 20.9
against 26.1. **A type average drawn from large buildings will overstate small
ones.** Even in the best case, single small buildings missed by about a third.

**Concentration.** The top 1% of buildings use 20% of this electricity, and the top
10% use 50%. Model the largest individually; do not predict them.

**Published evidence.**

| Study | Data | Result |
|---|---|---|
| Kontokosta 2012 [S11] | New York, 8,648 buildings after cleaning | About 20% of variation explained, source EUI |
| Curcio 2026, preprint [S12] | New York, 46,641 buildings | R² 0.46 from attributes; up to 0.76 when last year's EUI is an input (14,332 building-years) |
| EnergyStar++ [S13] | National survey, New York, Seattle | Trees generally beat linear models, but not for schools or worship buildings. Average percentage error reached 129% for offices, 70% with interaction terms (the text does not clearly say for which city or survey) |
| Accuracy review [S14] | City models | No evidence that physics, statistical or hybrid methods are more accurate |

The second row holds the main lesson: **last year's bill is worth more than any
attribute.** Where a building reports, use its data.

Beware high R² on *total* energy. Big buildings use more, so size alone inflates it.
Ask for R² on EUI.

**Where error enters.** Unseen drivers (hours, tenants, data rooms); wrong floor
area; type codes that differ between files; owners who report being unlike those who
do not. **Takes:** building-level annual energy, an assessor file, Python; one to
two weeks, mostly joins and cleaning (judgment).

### 5. Splitting load into end uses

| Data held | Operation | What it can separate |
|---|---|---|
| Monthly bills | Change-point split (section 2) | Base, heating, cooling |
| Monthly bills + end-use estimates | Reconcile by uncertainty (section 3) | Named end uses, but the detail comes from the estimates |
| Monthly gas + *hourly* electricity | Use hourly electricity as an occupancy signal to spread gas base load, and hourly weather to spread heating; force totals to match the bill | Hourly gas |
| Hourly load | Regress each hour on temperature | Hourly heating and cooling |

The third row was tested on 11 apartment buildings (preprint; mean squared
percentage error 6.4%) [S15]. It needs hourly electricity, which we lack.

**Going from monthly to hourly:**
`hourly use = monthly use × (borrowed hourly shape ÷ that shape's monthly total)`,
applied by end use. The monthly total is then exact by construction and says nothing
about whether the shape is right (Q5 gives the error table).

### 6. Load-shape clustering

**Question answered:** what typical daily shapes exist, and how common is each?

1. **Cut** interval data into 24-hour profiles.
2. **Normalize** by the daily peak or total, so shape and not size drives grouping.
3. **Group** with k-means: choose *k* centres; assign each day to the nearest; move
   each centre to its group's average; repeat until stable.
4. **Choose k** with a score such as *silhouette* (closeness to one's own group
   against the next).
5. **Describe** each cluster: base-to-peak ratio, start time, duration.

**Example.** Berkeley Lab clustered over 68,000 daily profiles from 188 California
offices into three groups. One was night-dominated and set aside. The other two were
office shapes, covering 70% and 30% of working days [S16].

**Where error enters.** The centre is an average, smoother than any member, so it
understates individual peaks. The choice of *k* is partly taste. I found no measured
error for assigning clusters to unmetered buildings.

**For us:** not possible on DC meters. It can thin a large ComStock or ResStock
sample into a few representative shapes.

### 7. Surrogate models (emulators)

**Question answered:** can a fast model stand in for thousands of simulations?

1. **Sample inputs** (envelope, equipment, weather, schedule).
2. **Run the physics model** for each. This is the training data.
3. **Fit** a neural network or tree ensemble from inputs to outputs.
4. **Test on held-out runs**, on annual energy, peak size *and* peak time.
5. **Use** it for calibration, uncertainty or optimization.

**Example [S17].** NREL built hourly emulators for ResStock (2,300 Illinois homes)
and ComStock (Fort Collins). Both ran about 95% faster than the physics.

| Emulator | Hourly CV(RMSE) | Peak evidence |
|---|---|---|
| Commercial | About 15% | Monthly peak size off by up to about 20%; schools and hospitals weaker |
| Residential | 50% | Monthly average of daily peak time off by up to 3.2 hours; size by up to 22% |

**Where error enters.** The emulator adds its error to the simulator's; it is
"accurate" only against the simulation. It fails outside its training range.
**For us:** worthwhile only if calibration or dispatch needs thousands of runs.

### 8. Spatial downscaling

**Question answered:** given a city or class total, how much belongs to each
neighborhood?

1. **Choose a proxy** known everywhere: floor area by type, homes, or accounts.
2. **Compute each area's share.**
3. **Multiply:** `E(area) = E(total) × proxy(area) ÷ Σ proxy`.
4. **Improve** by weighting floor area by type EUI, so the proxy is expected energy.
5. **Test** where real sub-area data exists.

**Example.** A national study spread state electricity to census block groups by
paved and built surface. Summed to California counties, it explained 95% of variation
in reported use [S18]. That test flatters the method: counties differ enormously in
size, and it says nothing about block groups.

**Worked example (illustrative).** A class uses 1,000 GWh. Neighborhood A has 2% of
the floor area, but its types average 1.3 times the city EUI. Area alone gives
20 GWh; weighted, 26.

**Cannot do.** Create local information. It spreads the average and hides what is
unusual.

## Summary table

| Method | Data needed | Yields | Published or tested accuracy | Usable for DC now? |
|---|---|---|---|---|
| Econometric | Years of class sales, price, income, weather | Class totals; elasticities | No projection error found in the sources read | Growth check only |
| Change-point | 12+ months of bills; daily temperature | Normalized use; base/heating/cooling | 5% median fit; 10–12% next year, electricity [A] | **Yes** |
| CDA | Bills + appliance survey, same homes | Use per appliance | Fails near universal ownership [S9] | No; use RECS |
| Attribute regression / ML | Annual energy + attributes | Annual energy, unmetered buildings | R² 0.2–0.46 [S11, S12]; 24–32% median building [A] | **Yes** |
| End-use split | Monthly, plus estimates or hourly proxy | End-use energy | HVAC under 18%, homes [S8] | Yes, broad split |
| Clustering | Interval data | Typical shapes | No assignment error found | Library data only |
| Emulator | Hundreds to thousands of simulations | Fast hourly output | 15% commercial, 50% residential, hourly [S17] | Later, if needed |
| Downscaling | A total and a proxy | Sub-area annual energy | 95% of county variation [S18] | Yes, as a check |

**By scale.** Single building, annual: 24–32% median [A]. Random groups of 50: 5–8%
[A]. City total: small by construction once reconciled. Hourly is another matter: even
a model trained on interval data had 28.8% electricity error for 2,500 homes in the
same hour (Q1).

## How the DC tests were run [A]

- **Data:** official benchmarking layer, all 33,659 records [S5]; commercial assessor
  table, 21,077 records [S19]; daily maximum and minimum temperature [S6].
- **Screen, electricity:** all twelve months above zero, area above zero, 1–400 kBtu
  per sq ft. No filter on compliance status; campus parents not removed.
- **Screen, gas:** all twelve months present, 0.5–300 kBtu per sq ft.
- **Change-point:** CalTRACK equations and selection, recoded; base temperatures
  40–79 °F in 3 °F steps. I did not run OpenDSM itself.
- **Next-year tests:** drop buildings whose annual use changed by more than a factor
  of two, so real errors are larger.
- **Prediction:** ten-fold cross-validation; type, ward, area and year built. The
  assessor-only version uses assessor use code, area, years, units and wall height.
- Scripts were not saved in the repository. The build should recreate them.

## Proposal: how to use DC's monthly benchmarking data (judgment)

1. **Clean and link.** Join to parcels; flag area mismatches and campuses; keep every
   record with a quality flag.
2. **Fit change-point models** to electricity and gas, pooling 2022–2024. Store base,
   slopes, base temperatures and fit quality.
3. **Use measured data directly** for reporting buildings. Their monthly use replaces
   the archetype's level. Model the largest 1% individually.
4. **Match to simulated buildings.** For each building, pick ComStock or ResStock
   samples of the same type whose *monthly signature* (base, heating and cooling
   slopes, gas share) is closest. Borrow their hourly end-use shapes, scaled by month.
   This passes on a hypothesis about shape, not a measurement.
5. **Predict unbenchmarked buildings** with type averages and one regression that
   includes size. Use the gap as uncertainty. Do not apply large-building averages
   below 25,000 sq ft; use RECS and CBECS-based libraries there.
6. **Reconcile** to class totals by uncertainty (section 3), so measured buildings
   hardly move and predicted ones absorb the gap. Resolve the conflict between DC's
   two utility totals first (Q5).
7. **Flag likely electric heating.** In 2023, 28% of benchmarked multifamily buildings
   had over 15% of electricity following heating weather. Of those, 34% had no gas
   record in my screened gas set, against 9% of the rest [A]. A useful clue; not
   proof.
8. **Hold out** 2024 and one ward, and publish the errors.

**Elsewhere:** cities whose benchmarking is annual only can do steps 1, 3, 5, 6 and 8.
Steps 2, 4 and 7 need monthly data.

## What contradicts or complicates the answer

- **Statistical models can match physics on accuracy** [S14]. The case for physics
  here is scenarios and end uses, not better totals.
- **Data-driven does not mean unable to do scenarios.** Brattle built Pepco DC
  electrification loads from measured feeder load and degree-day shapes, without
  simulating buildings (Q1 check; M6). It needed hourly feeder data.
- **Weather modelling did not always beat last year's bill** in my tests. Its value is
  normalization and the seasonal split.
- **Random-group errors flatter every method.** Real neighborhoods share type, age and
  owner, so their errors do not cancel as freely.
- One New York preprint calls energy prediction "effectively solved" [S12]. That rests
  on having last year's EUI; its own attribute-only result is 0.46.

## Gaps

- **Key city studies could not be opened** (hosts blocked). Leads only: Kontokosta and
  Tull 2017 (New York, 1.1 million buildings, checked by zip code); Robinson et al. 2017
  (CBECS-trained, tested on New York); Roth et al. 2020, "SynCity" (annual machine
  learning plus simulation, fitted to citywide hourly load; the closest precedent to the
  proposal); Howard et al. 2012 (end-use intensities from zip-code totals); the
  California appliance study; Swan and Ugursal 2009. *Closes with:* library access.
- **No DC study** testing prediction for unbenchmarked buildings was found.
- **Buildings of 10,000–25,000 sq ft:** usable data is not yet published (Q3). It would
  directly test step 5.
- **Shape matching by monthly signature** (step 4) has no accuracy evidence that I
  found. *Closes with:* a test on ComStock itself, hiding hourly data and recovering it
  from monthly totals.
- **ASHRAE's Inverse Modeling Toolkit paper** was not read; CalTRACK stands in.
- Independent blogs, videos and non-profit sources were not searched separately; the
  DC case study below is the only non-profit source used.

## New questions raised

1. How much does fitting 2022–2024 together cut the cold-January error?
2. Does monthly-signature matching beat matching on type and size alone?
3. Would DOEE or Pepco supply building totals for the 10,000–25,000 sq ft tier early?

## What this means for our model

| # | Choice | Status |
|---|---|---|
| 1 | Use measured monthly energy directly for reporting buildings | Supported: prior-year data beats attributes [S12] |
| 2 | Fit CalTRACK-style change-point models with free base temperatures | Supported [S3, S7]; tested on DC [A] |
| 3 | Fit on several years, including a cold winter | Judgment, from one DC test [A] |
| 4 | Treat the base/heating/cooling split as a range, not a fact | Supported by DC refits [A] |
| 5 | Type-average EUI as default for unbenchmarked buildings, with regression as cross-check | Judgment; near-equal group accuracy [A]. DC precedent: Clean Energy DC multiplied type EUIs by floor area, then trued up to utility data [S20] |
| 6 | Include size; do not carry large-building averages to small ones | Supported for 25,000–50,000 sq ft [A]; open below |
| 7 | Model the largest 1% individually | Judgment; they are 20% of benchmarked electricity [A] |
| 8 | Reconcile by uncertainty, not flat scaling | Method supported for homes [S10]; use at city scale is judgment |
| 9 | Take hourly shapes from ComStock, ResStock or a measured curve, never from monthly data | Supported |
| 10 | Match simulated shapes by monthly signature | Open; test first |
| 11 | Do not use these methods alone for electrification or retrofit scenarios | Supported for monthly data; hourly measured load is the exception (M6) |
| 12 | Report neighborhood error from geographic hold-outs, not random groups | Judgment [A] |

## Sources

All accessed 2026-12-23. Method and results sections were read, not every page.

| # | Title | Author / organization | Type | Date | URL |
|---|---|---|---|---|---|
| S1 | Electricity Demand in the United States: An Econometric Analysis (ORNL-NSF-EP-49) | Mount, Chapman, Tyrrell; Oak Ridge | Laboratory | 1973 | https://www.osti.gov/servlets/purl/4478309 |
| S2 | Reduced Form Energy Model Elasticities from EIA's Regional Short-Term Energy Model | Costello, EIA | Government | 9 May 2006 | https://www.eia.gov/outlooks/steo/special/pdf/elasticities.pdf |
| S3 | CalTRACK methods and technical appendix (docs/methods.rst, technical-appendix.rst) | CalTRACK working group | GitHub repository | Current branch | https://github.com/energy-market-methods/caltrack |
| S4 | OpenDSM (formerly OpenEEmeter), v1.2.7 | OpenDSM project | GitHub repository | Current branch | https://github.com/openeemeter/eemeter |
| S5 | Building Energy Benchmarks layer | District of Columbia | Government data | Queried 2026-12-23 | https://maps2.dcgis.dc.gov/dcgis/rest/services/DCGIS_DATA/Environment_Energy_WebMercator/MapServer/45 |
| S6 | Global Historical Climatology Network daily, station USW00013743 (Reagan National) | NOAA | Government data | Queried 2026-12-23 | https://noaa-ghcn-pds.s3.amazonaws.com/csv/by_station/USW00013743.csv |
| S7 | WattScale: A Data-driven Approach for Energy Efficiency Analytics of Buildings at Scale | Iyengar et al.; ACM Trans. Data Sci. 1(1) | Peer-reviewed (arXiv copy) | 2020 | https://arxiv.org/pdf/2007.01382 |
| S8 | Disaggregation and Future Prediction of Monthly Residential Building Energy Use Data; ACEEE Summer Study | Cetin (Iowa State), Siemann, Sloop (Earth Networks) | Conference | 2016 | https://www.aceee.org/files/proceedings/2016/data/papers/12_410.pdf |
| S9 | Hourly Conditional Demand Analysis of Residential Electricity Use; ACEEE Summer Study | Blaney, Inglis, Janney | Conference | 1994 | https://www.aceee.org/files/proceedings/1994/data/papers/SS94_Panel7_Paper05.pdf |
| S10 | 2020 RECS: Consumption and Expenditures Technical Documentation Summary | EIA | Government | Jun 2023 | https://www.eia.gov/consumption/residential/data/2020/pdf/2020%20RECS%20CE%20Methodology_Final.pdf |
| S11 | Predicting Building Energy Efficiency Using New York City Benchmarking Data; ACEEE Summer Study | Kontokosta, NYU | Conference | 2012 | https://www.aceee.org/files/proceedings/2012/data/papers/0193-000114.pdf |
| S12 | Retrieval over Reasoning: A Cost-Controlled Benchmark of Language Models for Energy-Retrofit Recommendation (section 4) | Curcio | Preprint, uncorroborated | 2026 | https://arxiv.org/pdf/2607.05440 |
| S13 | EnergyStar++: Towards more accurate and explanatory building energy benchmarking | Arjunan, Poolla, Miller | Preprint (arXiv v2) | Jun 2020 | https://arxiv.org/pdf/1910.14563 |
| S14 | On the accuracy of Urban Building Energy Modelling; Renew. Sustain. Energy Rev. 158 | Oraiopoulos, Howard | Peer-reviewed | 2022 | https://discovery.ucl.ac.uk/10162701/1/On%20the%20accuracy%20of%20Urban%20Building%20Energy%20Modelling.pdf |
| S15 | Data Scarcity in Gas Load Profiling: Generalized Proxy-Guided Load and Temporal Disaggregation | Krome et al., Toronto Metropolitan University | Preprint | 14 Jun 2026 | https://arxiv.org/pdf/2606.16069 |
| S16 | Characterizing Patterns and Variability of Building Electric Load Profiles in Time and Frequency Domains | Li, Wang, Hong (Berkeley Lab), Parker, Neukomm | Laboratory | c. 2021 | https://www.osti.gov/servlets/purl/1778716 |
| S17 | High-Resolution Hourly Surrogate Modeling Framework for Physics-Based Large-Scale Building Stock Modeling; Sustainable Cities and Society | Zhang et al., NREL and Argonne | Peer-reviewed (accepted manuscript) | 2021 | https://www.osti.gov/servlets/purl/1820582 |
| S18 | City energysheds and renewable energy in the United States | DeRolph, McManamay, Morton, Nair; Oak Ridge | Peer-reviewed (accepted manuscript) | c. 2019 | https://www.osti.gov/pages/servlets/purl/1509579 |
| S19 | Computer Assisted Mass Appraisal, commercial | District of Columbia | Government data | Queried 2026-12-23 | https://maps2.dcgis.dc.gov/dcgis/rest/services/DCGIS_DATA/Property_and_Land_WebMercator/MapServer/23 |
| S20 | Putting Data to Work: Clean Energy DC case study | Institute for Market Transformation | Non-profit | 2018 (from URL) | https://cityenergyproject.org/wp-content/uploads/2018/03/PuttingDatatoWork_CleanEnergyDC.pdf |

Background by ID: Q1, Q3, Q5 (including their Check sections); M6 for the
measured-load method.

## Check

Independent check, 2026-12-23. Nothing above was edited except the
`Check status` line. **[C]** marks my own calculation.

**Verdict: passed with corrections.** The equations, the hand arithmetic, the
source figures and almost every DC figure hold. Four things need correcting: the
ward test is not a geographic hold-out; the headline group error is a typical case
only; the assessor-only error is misattributed; and the type average is a weaker
default than row 5 implies.

**Claims checked:** about 95 of 105 (approximate).

- **Sources:** S1–S3 and S7–S18, S20 were opened and the figures cited were found
  in the text. S4's version and licence match its repository. S5, S6 and S19 were
  downloaded again (33,659 and 21,077 records, as stated).
- **DC tests:** all scripts in `analysis/M5-tests/` were rerun on fresh data. Every
  figure in the change-point tables, the worked building, the size test, the ward
  test, the concentration figures and proposal step 7 reproduced to rounding. The
  one exception is the assessor-only group columns (problem 5).
- **Arithmetic:** the Maine ratio, January by hand, the 2.76 million kBtu building,
  the RECS reconciliation and the downscaling example all reproduce.
- **Not checked:** figures cited from Q1 and Q3 were matched to those files, not to
  their sources; "a few days" and "one to two weeks" are judgments; M6 and the
  Brattle point were not reopened.

### Problems

| # | Claim | Source | What is wrong | Severity |
|---|---|---|---|---|
| 1 | "Two harder tests: Wards, not random groups … −16% to +8%"; row 12, "geographic hold-outs" | [A], `c2.py` | Not a hold-out. Buildings were split at random, so the model trained on others in the same ward, and ward was itself an input. A true test (leave each ward out, no ward input, wastewater plant removed) gives −10% to +13% for gradient boosting and **−8% to +20% for the type average** [C] | Changes a figure |
| 2 | Answer: "falling to about 5–8% for a random group of 50" | [A] | This is the *median* error. The study's own table gives 14–21% as the bad case (one group in ten is worse). The Answer and "By scale" omit it | Changes a figure |
| 3 | "24% (32% with assessor data only)" and "the assessor-only row is the honest one" | [A], `c2.py` | Reads as if the loss came from weaker attributes. On the same buildings, assessor attributes with *reported* floor area give 25%, the same as reported attributes (25%). The rise to 32% appears only when assessor *floor area* replaces reported area [C]. The study's rows also cover different buildings (2,677 against 1,981), which the text does not caution about | Changes the lesson: floor area is the problem, not attributes |
| 4 | Row 5: "Type-average EUI as default … near-equal group accuracy" | [A], S20 | Near-equal only for random groups. Leaving out whole areas, the type average is worse (table below), and the study's own size test has it 21% too high for small buildings against −2% for regression. S20 is partial precedent: DC used type EUIs from buildings of 50,000+ sq ft, but took small commercial buildings and homes from national data | Changes a model choice |
| 5 | Assessor-only groups of 50 and 200: "8% / 21%", "5% / 23%" | [A] | My rerun gave 7% / 20% and 5% / 16%. The bad case at 200 is unstable because a few very large buildings dominate it | Minor |
| 6 | "One real DC building" | [A], `e.py` | Not a random pick. The script chose it for R² 0.955–0.975, 12–25% heating and cooling shares, and a next-year error under 12%. The "+1.5%" is the annual total; month by month the error was 8.3%, no better than reusing last year (8.0%). Say it is a well-behaved example | Minor, but it teaches |
| 7 | "Scripts were not saved in the repository" | — | They are, in `analysis/M5-tests/`. `c.py` and `c2.py` overlap | Minor |
| 8 | "Linear regression" in the DC table | [A] | The script uses ridge regression (a penalized form) | Minor |
| 9 | Proposal step 2 pools 2022–2024; step 8 holds out 2024 | — | Contradictory as written. Test on 2022–2023 first, then refit on all three years | Minor |
| 10 | Emulators: "ResStock (2,300 Illinois homes)"; "about 95% faster" | S17 | The residential model covers single-family detached homes only. Reported savings are 93% and 96%. They exclude the cost of the training simulations, which the study should say | Minor |
| 11 | RECS gap "shared by squared uncertainty" | S10 | Right for independent end uses. EIA also uses correlations between end uses and keeps each result above zero. Anyone copying the step needs both | Minor |
| 12 | Maine elasticities | S1 | From the paper's *variable*-elasticity model, evaluated at Maine's price level; the equation shown is the constant-elasticity one. The study does not say that −0.36 is the instrumental-variables estimate and −0.14 is least squares | Minor |

### Reasoning weaknesses

- **"Median fit error 5%" is in-sample and generous.** Up to five quantities (base,
  two slopes, two base temperatures) are tuned on 12 points. Adjusted R² counts
  only the three coefficients, not the temperature search. The study warns that
  fit is not forecast, but the Answer leads with the fit. Lead with 10–12%.
- **Row 1 cites a single uncorroborated preprint** [S12]. The study's own data is
  better support: reusing last year's bills missed the median building by 12–13%
  month by month, against 24% for its annual total from attributes.
- **R² of 0.46 against 0.76 [S12] is not like for like:** the two models used
  different sets of buildings. The preprint also makes this comparison.
- **"No evidence" [S14] is not evidence of equality.** The authors blame few
  validation studies and inconsistent reporting. "Statistical models can match
  physics on accuracy" is stronger than the source.
- **Reporting bias is named but not sized.** All tests are on benchmarked buildings.
- **Illustrative numbers** are labelled, and none is used as evidence.

### Six-part standard

Sections 2 and 4 meet it. The others are thinner:

- **Worked example with numbers missing:** sections 5, 6 and 7 (6 and 7 quote
  results, not a calculation).
- **"What it takes" missing:** sections 3, 5, 6, 7 and 8.
- **"Cannot do" missing or only implied:** sections 3, 4, 5, 6 and 7.

### New evidence

**1. "New question 1" is answered: fitting several years removes the cold-January
error [C].** 2,238 buildings, electricity, each predicting 2024:

| Fitted on | January 2024, summed | Annual total | Median building, monthly |
|---|---|---|---|
| 2023 only | +15.7% | +2.5% | 11.5% |
| 2022 only | +0.1% | +1.6% | 11.4% |
| **2022 and 2023** | **+1.4%** | **+1.3%** | **9.3%** |

Row 3 moves from judgment to supported by one DC test. The 2022-only result shows
that a cold January in the training data is what fixes January; pooling is what
improves single buildings.

**2. True geographic hold-out [C].** Whole areas left out, no location input,
wastewater plant removed, areas with 20 or more buildings:

| Area | Type average: median / 90th percentile | Gradient boosting: median / 90th percentile | Random groups of the same size, median |
|---|---|---|---|
| Ward (9 groups, one of them "no ward") | 8% / 17% | 4% / 10% | 3% |
| Zip code (22 groups, median 111 buildings) | 8% / 21% | 6% / 22% | 4% |

This confirms the study's warning that random groups flatter the methods. Real
areas miss by roughly 1.5 to 3 times as much. Both use reported floor area, so
errors with assessor area would be larger.

My two scripts are not in the repository; the settings above are enough to rebuild
them.

**3. Sources the study could not open.** Robinson et al. 2017, Kontokosta and Tull
2017, and the SynCity paper: no full text was reachable here (hosts blocked). A
search extract of Robinson et al. reports R² 0.82 on *total* energy and predictions
"on average within a factor of 2". That is a lead only, but it fits the study's
warning about R² on totals. `methods/M5a-syncity-paper.md` appeared during this
check; I did not review it. Swan and Ugursal, Howard et al. and the California
appliance study were not pursued.

### What the synthesis may rely on

- The change-point procedure, and the DC results: 10–12% monthly error a year ahead,
  a citywide split of about 81 / 6 / 13, and single-building splits that move by 8
  points at the median.
- Fit on several years that include a cold winter.
- Attributes explain about 40% of variation between DC buildings; a single building
  misses by about a quarter with a good floor area and a third with assessor area.
- Large-building averages overstate small buildings (21% in total for 10,000–50,000
  sq ft, mostly 25,000–50,000).
- Use measured data for reporting buildings; model the largest individually.

### What it must not rely on

- "5–8%" as a neighborhood error. Use about 6–8% typical and 20% or more in a bad
  case for a zip-code-sized area, before floor-area error.
- The ward figures as evidence of performance on unseen areas.
- Type average as the default. The evidence favors a model that includes size, with
  the type average as the cross-check.
- Any accuracy claim for homes, federal buildings, or buildings under 25,000 sq ft.
- Matching simulated shapes by monthly signature: still untested.
