# M7 — Hybrid models, reweighting, and calibration

**Prompt:** `prompts/M7-method-hybrid-and-calibration.md`
**Date:** 2026-12-23
**Check status:** passed with corrections

Citations: **[S#]** = source opened for this question. **[Q#]** = findings
file, as corrected by its Check. **[T#]** = my own test on public DC data
(last method section). *Illustrative* = numbers I made up to show arithmetic.

## Answer

A hybrid model borrows simulated load profiles and gives each one a **weight**:
how many real homes or buildings it stands for. Reweighting chooses weights
that match known local counts while staying as close as possible to the
starting weights. Calibration then compares the weighted energy with metered
totals and closes the gap by changing weights, changing inputs, or scaling
outputs.

The hypothesis is **partly supported**. Matching building *counts* is a
survey-weighting problem and works well. Matching *monthly energy* this way did
not work in our DC test: no set of weights within reasonable limits reproduced
EIA's twelve 2018 monthly residential totals. Even with no limits, the best fit
still missed one month by 3.7%, with an effective sample of only nine homes [T3].

**Recommendation:** use weights for what the building is, bounded and
disclosed output factors for how much energy it uses, and a visible residual
for what is not modelled. Matching every month does not validate the
peak. Weight sets that agreed on all twelve months still differed in winter
peak by −16% to at least +43% at the extremes [T4].

## Confidence

- **High** on the reweighting mechanics: several independent sources give the
  same equations.
- **Medium** on the recommendation. It rests on EIA and NREL practice plus my
  tests, which compare the library mostly with itself.
- **Low** on accuracy for a real neighborhood. No published local reweighting
  of ResStock or ComStock that I read reports error against local meters
  without using interval data.

## Terms

| Term | Meaning |
|---|---|
| Sample | One simulated library home or building, with its traits and load profile |
| Weight | Number of real units the sample stands for |
| Margin (control total) | A known local total, such as 3,000 rowhouses or 20 GWh in July |
| Starting (design) weight | The weight before adjustment. In the DC ResStock file each of 1,259 homes carries 253.9 dwellings [S1] |
| Effective sample size | The number of equally weighted samples that would be as precise as the weighted set |

## The method, step by step: overview

| Step | In | Operation | Out | Modeller's choice |
|---|---|---|---|---|
| 1 | Building records | Count units and floor area by type, vintage, fuel, size | Margins | Which margins are trustworthy |
| 2 | Library | Select a donor pool | Candidate samples | How far to widen the geography |
| 3 | 1 + 2 | Match or reweight | Weight table | Technique; limits on weights |
| 4 | Weights | Run diagnostics | Accept, relax, or widen | Thresholds |
| 5 | Weights × profiles; metered totals | Calibrate | Factors and residual | What is allowed to move |
| 6 | Held-out data | Test without tuning | Error statement | What to hold back |

## Technique A. Cell weighting (post-stratification)

This is NREL's documented way to localize ComStock [S2, S3].

1. Clean the local file. Map its building types to ComStock groups and remove
   duplicates. NREL warns that duplicates can be up to half of listed floor
   area.
2. Sort local buildings and library models into the same cells, for example six
   building groups × four size bands.
3. Require at least **seven** models per cell. If there are fewer, borrow from
   counties with similar density, climate, history, and economy.
4. Compute one weight per cell:

   `weight = local floor area in cell ÷ sampled floor area in cell`

5. Multiply every model output by that weight and sum.

**Worked example (NREL's own).** Education buildings under 25,000 ft²:
645,981 ft² local ÷ 73,000 ft² sampled = 8.849, against an original weight of
8.203 [S2].

**Limit.** Cells multiply. Four residential traits (4 types × 3 vintages × 2
fuels × 4 sizes) make 96 cells. DC's 1,259 homes fill 81, and 42 of those hold
fewer than seven [T1]. Technique B avoids needing every cell.

## Technique B. Raking (iterative proportional fitting)

Use when you know each total separately but not the full cross-table.

1. Start with weights `d`.
2. Take the first margin. For each category, multiply its samples' weights by
   `known total ÷ current weighted total`.
3. Do the same for the next margin. This partly disturbs the first one.
4. Repeat until all margins hold within a tolerance.

Each pass leaves a smaller disturbance, so the weights converge [S4]. What
counts as "adequate" convergence is not well defined; that study used 20
passes [S4].

**Worked example (illustrative).** A block has 1,000 homes: 700 rowhouses and
300 apartments; 600 gas-heated and 400 electric. The library offers six homes,
each starting at a weight of 100.

| Library home | Annual kWh | kW at peak hour | After type, pass 1 | After fuel, pass 1 | Final |
|---|---|---|---|---|---|
| Row, gas (1) | 6,000 | 1.2 | 233.3 | 247.1 | 244.8 |
| Row, gas (2) | 8,000 | 1.6 | 233.3 | 247.1 | 244.8 |
| Row, electric | 14,000 | 5.0 | 233.3 | 215.4 | 210.4 |
| Apartment, gas | 4,000 | 0.8 | 100.0 | 105.9 | 110.4 |
| Apartment, electric (1) | 7,000 | 2.6 | 100.0 | 92.3 | 94.8 |
| Apartment, electric (2) | 9,000 | 3.4 | 100.0 | 92.3 | 94.8 |

- **Type step.** Rowhouses total 300 and should be 700, so multiply by 2.333.
  Apartments total 300 already.
- **Fuel step.** Gas homes now total 566.7 and should be 600: multiply by
  1.059. Electric homes total 433.3 and should be 400: multiply by 0.923.
- Rowhouses now sum to 709.5, so repeat. By the third pass they sum to 700.1.
- **Result:** 8,331 MWh a year and 2,394 kW at the peak hour. The unadjusted
  mix scaled to 1,000 homes gives 8,000 MWh and 2,433 kW. Energy rose and peak
  fell: reweighting changes shape as well as size.
- **The hidden risk.** One home now carries all 210 electric rowhouses, and
  supplies 44% of the peak. If it is unusual, so is the answer.

**What raking keeps.** It preserves the association between traits already in
the starting sample [S5]. If local electric rowhouses are commoner than the
library implies, raking on separate totals will not discover it.

**When it fails.** Empty cells, conflicting totals, strongly correlated margins,
and sparse tables cause non-convergence or highly variable weights [S5].

## Technique C. Generalized regression weighting

This solves the same problem in one step of algebra.

1. Write each sample's traits as a row `x` (1 if rowhouse, 0 if not, and so
   on). Continuous values such as floor area or kWh are allowed.
2. Find the shortfall: known totals `T` minus current totals `Σ d·x`.
3. Choose weights that minimize the squared relative change from `d` while
   closing the shortfall. The answer has a closed form [S6]:

   `w = d + d · (T − Σ d·x)ᵀ · (Σ d·x·xᵀ)⁻¹ · x`

**Same example.** The weights become 241.7, 241.7, 216.7, 116.7, 91.7, 91.7.
They meet the same totals and give 8,350 MWh, close to raking.

**Where it goes wrong.** Weights can be **negative** unless limits are imposed
[S6, S7]. In test T1, 234 of 1,259 DC homes got a negative weight, which has no
physical meaning.

## Technique D. Optimization with limits

This is the general form. Raking and regression weighting are special cases that
differ only in how they measure distance from the starting weights [S6].

1. **Objective.** Minimize `Σ w · ln(w/d)`. This is relative entropy: it
   penalizes moving away from `d` and never gives negative weights. With
   categorical margins it reproduces raking [S6].
2. **Constraints.** `Σ w·x = T` for each control total.
3. **Limits.** Keep `L ≤ w/d ≤ U`. Impose them inside the solution. Clipping
   afterwards breaks the totals and gives a worse answer [S7].
4. **Relaxation.** Allow a control to miss by a penalized amount.
   PopulationSim, an open-source population tool, does this with an "importance"
   setting: about 1,000 is its suggested start, adjusted in factors of ten, with
   the household count set very high [S8].
5. **Solve.** The solution has the form `w = d · exp(x·λ)`, with one `λ` per
   control total [S7]. A thousand weights therefore need only a dozen or two
   unknowns, which a laptop solves at once.

A variant picks whole buildings instead of fractional weights (combinatorial
optimization). It gives whole units but is computationally heavy [S4]. Fractional
weights can also be converted: keep the whole-number part and draw the remainder
at random, a method that beat four alternatives in one test [S4]. Whole units
matter for bill distributions and enrolled VPP homes, not for summed load
(judgment).

| Technique | Exact totals | Negative weights | Handles kWh totals | Use here |
|---|---|---|---|---|
| A. Cell | Yes | No | No | Commercial, by type and size |
| B. Raking | Yes, if it converges | No | No | Teaching and cross-check |
| C. Regression | Yes | **Possible** | Yes | Avoid without limits |
| D. Bounded entropy | Yes, or relaxed | No | Yes | **Default for homes** |

## Matching real buildings to samples

Statistical matching runs the other way: start from each real building and find
donors.

1. Filter to donors that agree on must-match traits.
2. Rank the rest by distance on continuous traits.
3. Keep several donors, not one, and share the building's weight among them.

| Published case | Filter | Distance | Donors | Tested against |
|---|---|---|---|---|
| Mid-Atlantic study, 2026 [S9] | Census area, stories | Closest floor area | 1 | Hourly meters: a machine-learning model beat it by 27.6% on electricity error |
| NREL, Fort Collins [S10] | Predicted air conditioning, electric heating, electric water heating | Hourly average-day error + 0.5 × each seasonal peak error | 10 | Meters: median monthly error 16.6% CV(RMSE). **Used interval data** |
| NREL Communities LEAP [S11] | Up to 13 traits in priority order, from a wider area | Best match | ≥1,000 in the pool | Not reported in the sections read |

Matching with several donors, then summing, produces a weight table. The two
routes meet there. **For DC:** match first, so location is preserved, then use
technique D to correct the city totals (judgment).

## Diagnostics

Compute these on **unique library samples**. If one sample serves many
buildings, add its weights together first.

| Diagnostic | Formula or check | Threshold | Basis |
|---|---|---|---|
| Effective sample size | `(Σw)² ÷ Σw²` [S7] | ≥1,000 preferred; no peaks below 100; range in between | NREL's count guidance [Q4, S12], applied to the effective size: judgment |
| Design effect | `n ÷ effective size`; 1 is best [S13] | Investigate above 2 | Judgment |
| Weight ratio `w/d` | Plot it; most should be near 1 [S8] | Default cap 30; example for survey weighting 0.5 to 4 | PopulationSim [S8] |
| Share held by top 10% of samples | Sorted sum | Investigate above 40% | Judgment |
| Models per commercial cell | Count | ≥7 | NREL [S3] |
| Margin fit | Largest % miss | 1% for counts | Judgment |
| Traits **not** controlled | Compare before and after | Explain any large shift | Judgment |
| Resampling | Redraw the library, reweight, repeat | Report the 95% range | Judgment |

**Warning.** Effective size measures concentration, not truth. In T4 the sets
giving extreme peaks had an effective size near 300, which looks healthy.

## Calibrating to energy: three levers

Suppose a month is modelled at 1,000 MWh: heating 400, cooling 20, other 580.
The meters say 850. At the peak hour, heating is 1.2 MW and other load 0.9 MW,
2.1 MW in all. *Illustrative:*

| Lever | Rule | Heating / cooling / other, MWh | Peak | Effect on shape |
|---|---|---|---|---|
| Uniform scaling | All × 0.85 | 340 / 17 / 493 | 1.79 MW | None within the month |
| Heating and cooling only | (850 − 580) ÷ 420 = 0.643 | 257 / 13 / 580 | 1.67 MW | Flattens |
| By uncertainty (below) | Larger, less certain uses move most | 279 / 20 / 552 | 1.69 MW | Mostly flattens |
| Weights | Fewer electric-heated or high-use homes | Depends on homes | Depends | Changes mix **and** shape |
| Inputs | Lower setpoints, tighter walls; rerun | Physically consistent | Depends | Changes hours too |

### Scaling outputs

NREL's published version for ResStock used these rules [S14, pp. 123–127]:

1. Correct only heating and cooling, since the remaining error followed weather.
2. Use monthly or daily multipliers, never hourly ones.
3. Limit factors to 0.5–2.0. Some state error then remains, by design.
4. Publish the factors separately and make them optional.

It improved state totals, but no version improved the fit to meters
consistently across all regions, and Tallahassee got worse as Florida got
better.

### Scaling by uncertainty

EIA abandoned simple scaling for its residential survey in 2015 [S15]. It now
uses:

1. Estimate each end use's uncertainty as a percentage.
2. Minimize `½ · Δxᵀ P⁻¹ Δx`, where `Δx` is the vector of corrections and `P`
   holds the uncertainties and correlations.
3. Require corrections to sum to the bill gap, and every end use to stay above
   zero.
4. If the gap is too large, send part of it to an "unknown" use rather than
   distort the others.

With no correlations this reduces to simple arithmetic (my derivation): each use
absorbs a share of the gap equal to its squared uncertainty over the sum of all.
In the example I assumed 30% for heating and cooling and 10% for other. Squared
uncertainties are 120², 6², and 58². Heating takes 81% of the 150 MWh cut.

### Tuning inputs, including Bayesian calibration

1. State a plausible range (prior) for each uncertain input.
2. Simulate many combinations. Often a fast stand-in model (surrogate) is fitted
   to those runs.
3. Score each combination by how well it reproduces the meters (likelihood).
4. Combine the two into an updated range (posterior), usually by sampling.
5. Carry the whole range forward.

A full version also has a separate term for model error [S16]. A simpler version
draws inputs and keeps those whose output falls near the data (approximate
Bayesian computation) [S17].

**What published cases show.** A UK stock model of indoor temperature, 193
homes, cut error from 2.5°C to 0.6°C. Yet one of its inputs barely moved from
its prior, a sign the data could not identify it [S16]. Another paper reports a
study in which seven buildings calibrated monthly to under 10% error still
missed hourly use by about 50–70% [S18, citing earlier work]. This is the
central warning for DC.

**Can it be done without simulation?** Not for inputs: a stored profile cannot
answer "what if the setpoint were lower?" A limited form is possible
(judgment):

- **On outputs.** Treat end-use factors as the unknowns, with priors. Load is
  then a simple sum, so thousands of draws are cheap.
- **On weights.** Draw many starting weight sets, calibrate each, keep those
  passing the tests, and report the spread.
- The result says how uncertain the *factors* are. It does not say which
  building feature caused the gap.

A few hundred reruns with varied inputs would restore a real, if small, input
calibration.

## Unmodelled load

`residual = metered total − modelled buildings − known other loads`

Two NREL precedents:

- **Los Angeles.** Buildings outside the models were "gap agents": 2.78 TWh of
  2015 use, taken from billing data and given the average shape of similar
  modelled loads [S19].
- **dsgrid.** Gap models cover missing sectors. Residuals are published rather
  than forced to zero. National annual energy was within 4%, but hourly state
  error was about 20% [S20].

Rules for DC (judgment): model known loads separately; show the residual by
class and month; never let weights or factors absorb it; assign it no efficiency
savings. A **negative** residual means the model is too high and must be fixed.

## Keeping neighborhood and city consistent

The weight table has one row per building group and one column per sample.
PopulationSim's hierarchy (region, sample area, small zones) is the closest
open-source precedent. It requires a household total in every smallest zone, so
that larger areas also add up [S8].

1. Match each building group to donors, giving starting weights `d(g,i)`.
2. Fix each group's total at its known units `N(g)`. **This never moves.**
3. For city-only controls, compute one tilt per sample, `t(i) = exp(x(i)·λ)`.
4. Apply it inside every group and rescale to keep the group total:

   `w(g,i) = N(g) · d(g,i)·t(i) ÷ Σᵢ d(g,i)·t(i)`

5. Adjust `λ` until city totals hold. Neighborhoods then sum to the city.
6. Compare each neighborhood before and after. If one moves sharply on city
   evidence alone, report both.

The formula in step 4 is my derivation from technique D with fixed row totals. It
has not been run. Consistency is not accuracy: a city correction can worsen a
neighborhood, as in Tallahassee.

## Published local uses of the libraries

| Case | What was done | Reported error |
|---|---|---|
| ComStock tutorial [S3] | Technique A with assessor floor area | None |
| LEAP communities [S11] | ≥1,000 matched samples from a wider area, reweighted, then normalized to dwelling count | None against meters in the sections read |
| E3, New York affordable housing [S21] | Filtered ResStock shapes, scaled to annual benchmarking data | None found in the case text |
| Los Angeles 100% [S19] | 75,000 custom samples, weights, schedule changes, gap agents | Average summer-day peak overstated by about 5%. **Used load-research and station data** |
| ResStock state correction [S14] | Bounded heating and cooling factors | Mixed across regions |

None is a public-data-only reweighting with a measured hourly test.

## Tests on DC data

ResStock 2025 Release 1, 1,259 DC homes, hourly, 2018 weather [S1]; EIA-861M DC
residential sales, 2018, final [S22]. These show how the *method* behaves. They
do not validate the library.

**T1. Raking to an illustrative rowhouse neighborhood.** 5,000 homes: 60%
rowhouses, 75% built before 1950, 20% electric-heated, and sizes set. In the
library those shares are 24%, 47%, and 44%.

| | Library mix | Raking | Regression | Bounded, max ratio 3 |
|---|---|---|---|---|
| Effective sample size | 1,259 | 584 | 622 | 596 |
| Largest ratio | 1.0 | 3.8 | 3.0 | 3.0 |
| Negative weights | 0 | 0 | **234** | 0 |
| Share held by top 10% | 10% | 36% | 29% | 30% |
| Annual kWh per home | 9,205 | 9,721 | 9,848 | 9,737 |
| Winter / summer peak, kW per home | 2.59 / 2.23 | 2.37 / 2.69 | 2.51 / 2.67 | not run |

- The peak moved from winter to summer. Local mix changes the *season* of the
  peak.
- Raking and regression met identical margins, yet winter peak differed by 6%.
- With ratios held at or above 0.1, no solution exists with a maximum below 2.6.
- Resampling the library gave 95% ranges of ±7% (winter), ±4% (summer), and ±4%
  (annual). This is sampling error only.
- An effective size of 584 hides thin segments: only 210 samples are pre-1950
  rowhouses.

**T2. Energy gap.** The library gives 2,943 GWh; EIA reports 2,592, 12% less.
Monthly ratios of EIA to library run from 0.77 (January, May) to 1.02
(September). The library represents 319,665 dwellings; EIA counts 271,000–279,000
residential customers. Master-metered apartments billed as commercial are a
likely contributor, not a confirmed one.

**T3. Can weights alone close it?** Dwellings, type, vintage, and fuel held
fixed:

| Allowed ratio `w/d` | Best achievable worst-month error | Effective size |
|---|---|---|
| 0.5 to 2 | 11.7% | 841 |
| 0.2 to 5 | 9.0% | 302 |
| Unlimited | 3.7% | **9** |

The effective sizes describe the single best-fit solution, and this solver
favors concentrated answers. The misfits are true minimums. With only the
dwelling count fixed, "unlimited" reached 2.9% at an effective size
of 5. Part of the misfit may be timing. Some utilities report energy by billing
month, which blends two calendar months [S14]. Assuming half of sales are
reported that way cut the 0.2–5 result from 9.0% to 5.1%. The true share for DC
is unknown to me.

**What each output lever does to the DC peak:**

| Route | Worst-month error | Winter peak, MW | Summer peak, MW |
|---|---|---|---|
| None | 30.0% | 829 | 713 |
| One annual factor | 14.5% | 730 | 628 |
| Monthly factor, all uses | 0% | 638 | 682 |
| Heating and cooling, 0.5–2 | 4.7% (May at limit) | 625 | 686 |
| By uncertainty | 0% | 623 | 685 |

The *choice* between annual and monthly factors moves winter peak by about 90
MW. It also flips the season. Monthly data cannot say whether the odd months are
real or a billing-timing effect.

**T4. How much do monthly totals pin down?** I took the library's own totals as
truth and searched all weight sets (ratio 0.2–5) matching every margin and all
twelve months.

| | Base, MW | Lowest possible | Highest found | Typical (random starts, 95%) |
|---|---|---|---|---|
| Winter peak | 829 | 693 | 1,186 | 813–858 |
| Summer peak | 713 | 580 | 980 | 704–739 |

The highest values come from testing the 12 highest-load hours only, so the true
maximum may be higher.

Random differences barely matter; **systematic** ones matter greatly, and
monthly data cannot reveal them.

**T5. Which lever recovers a known truth?** I made 300 artificial cities, 100
per row, then calibrated the library to each one's months. The weight route found
no solution in 6 of them. Median winter-peak error:

| What was wrong | No calibration | Annual factor | Monthly factor | By uncertainty | Weights |
|---|---|---|---|---|---|
| Unseen building traits | 2.5% | 1.8% | 1.1% | 1.2% | **0.6%** |
| Energy use per end use | 10.9% | 8.5% | 1.0% | **0.8%** | 1.1% |
| Both | 10.1% | 9.8% | 1.5% | 1.2% | 1.2% |

The best lever is the one that matches the cause. All values are **best cases**:
the artificial cities share the library's hourly shapes, which real cities do
not. Do not quote them as expected accuracy.

Scripts are in temporary storage,
`/tmp/claude-0/s/105343616819/scratchpad/M7/run/` (`dl.py`, `neigh.py`, `n2.py`,
`lp.py`, `city.py`, `feas.py`). Copy them to `analysis/` to keep them.

## Where error enters

| Step | Error | Size, where known | Check |
|---|---|---|---|
| Margins | Wrong type or year built; duplicates | Duplicates up to 50% of floor area [S3] | Second source |
| Donor pool | Borrowed homes differ | Precision rises, relevance falls [S12] | Compare in-area and pooled results |
| Weights | Concentration | ±7% winter peak in T1 | Effective size; resampling |
| Uncontrolled traits | Library association assumed local | Not published | Before-and-after table |
| Energy totals | Conflicting sources; billing-month lag | EIA and Pepco differ by about 10% [Q5] | Settle the source; test the lag |
| Calibration lever | Right total, wrong cause | About 90 MW in T3 | Run two or more levers |
| Hourly shape | Not tested by monthly data | −16% to +43% at extremes, T4 | Only a measured curve |

## What it cannot do, and common misuse

- Represent buildings the library lacks. No weight creates a university.
- Predict one building, or validate hourly shape from monthly totals.
- Correct twice. Fixing the same gap with weights and factors hides the cause.
- Treat a 0% fit as success. It is guaranteed by the arithmetic.
- Apply an electric-heating factor to a gas-heated home's future heat pump. That
  load should follow evidence on **gas** use (judgment).

## What it takes

| Item | Need |
|---|---|
| Data | Unit counts and floor area by trait; monthly energy by class; one held-out year |
| Tools | Python with NumPy and SciPy. Open options: `empirical_calibration` [S7], `balance` [S13], PopulationSim [S8] |
| Computing | Laptop. Download of 1,259 hourly files took 3.6 minutes; the city tests about one minute |
| Skill | Basic linear algebra; judgment about the stock matters more |
| Time | *Estimate:* 3–5 days to build and test, once the stock table exists |

## What contradicts or complicates the answer

- **NREL prefers fixing inputs** to correcting outputs [S14]. Precomputed
  profiles rule that out unless some homes are rerun.
- **Weights did best in T5 when the stock was wrong.** The case against energy
  reweighting is specific to twelve noisy monthly totals and thin DC samples.
  Seasonal or annual energy controls with a tolerance may work.
- **ComStock's newer sampling** (from 2024 Release 2) aims to reduce manual
  reweighting for small areas [S23]. Check whether DC still needs it.
- **A simpler rival exists.** With a measured curve, use it as the base and
  model only the change (`methods/M6-method-measured-load-plus-change.md`).

## Gaps

- **No local meter test.** Closes with Pepco hourly class or feeder data.
- **Commercial buildings were not tested**, though they are most DC load [Q5].
- **Pooling Maryland and Virginia homes** was not tested.
- **DC's billing-month share** and the treatment of master-metered apartments:
  ask EIA or Pepco.
- **Sources refused by the network:** the standard raking guide (Battaglia and
  others, 2009), Tanton and others (2014) comparing regression weighting with
  combinatorial optimization, and Chalmers and Aarhus work on Bayesian archetype
  calibration. The search extract for the first lists trimming thresholds, but I
  did not read it and do not rely on it.
- **GitHub.** One search found no public repository that rakes ResStock to a
  neighborhood. That is not proof that none exists.
- Non-profit sites and video were not searched for this question.

## New questions raised

1. Do seasonal energy controls with a tolerance beat pure output factors?
2. Which 2018 dwellings are inside EIA's residential class?
3. Would 200–300 DC reruns with varied setpoints and air leakage explain the
   January and May gaps?

## What this means for our model

**Recommended calibration for the Q13 architecture (module 4):**

1. Rake or optimize weights to **counts only**: units, type, vintage, fuel, size.
   Ratio limits 0.2–5.
2. Run the diagnostics. Widen the pool before loosening the limits.
3. Settle the control total, class definitions, and billing-month lag.
4. Subtract known non-building loads.
5. Apply monthly end-use factors by uncertainty, limited to 0.5–2.0. Send the
   rest to a published residual.
6. Repeat with annual-only factors and with an ensemble of weight sets. The
   spread is the reported uncertainty.
7. Test on a held-out year. Label hourly results "not locally validated".

| # | Choice | Status |
|---|---|---|
| 1 | Bounded entropy weighting for homes; cell weighting for commercial | Supported by [S2, S3, S6–S8]; choice is judgment |
| 2 | Weights fitted to counts, not to twelve monthly energy totals | Supported for DC homes by T3; untested elsewhere |
| 3 | Bounded monthly heating and cooling factors, published separately | Supported by NREL practice [S14] |
| 4 | Split corrections by end-use uncertainty, with an "unknown" term | Supported by EIA practice [S15]; percentages open |
| 5 | Keep a visible residual | Supported [S19, S20] |
| 6 | No Bayesian input calibration in version 1; pilot reruns later | Judgment |
| 7 | Store raw weight, final weight, factors, and residual separately | Judgment; adds the tables Q13's Check found missing |
| 8 | Report effective size on unique samples with every result | Judgment, extending [Q4] |
| 9 | City tilt with fixed neighborhood totals | Judgment; formula not yet run |
| 10 | Never state that matching monthly energy validates the peak | Supported by T4 and [S18] |
| 11 | End-use uncertainty percentages, ratio limits, tolerances | Open, for the principal |

## Sources

All accessed 2026-12-23. Long documents were read in the relevant sections, not
in full.

| # | Title | Author / organization | Type | Date | URL |
|---|---|---|---|---|---|
| S1 | ResStock 2025 Release 1: DC metadata and hourly files (upgrade 0) | NLR (formerly NREL) | Laboratory dataset | 2025 | https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/2025/resstock_amy2018_release_1/README.md |
| S2 | Sampling and Weighting in ComStock | NLR | Tool documentation | n.d. | https://raw.githubusercontent.com/NatLabRockies/ComStock.github.io/main/docs/resources/explanations/sampling_and_weighting.md |
| S3 | Tutorial: blending ComStock and local data | NLR | Tool documentation | n.d. | https://raw.githubusercontent.com/NatLabRockies/ComStock.github.io/main/docs/resources/tutorials/local_segmentation_study.md |
| S4 | 'Truncate, replicate, sample': a method for creating integer weights for spatial microsimulation | Lovelace, Ballas (Sheffield) | Academic preprint | 2013 | https://arxiv.org/pdf/1303.5228 |
| S5 | Bayes-raking: Bayesian Finite Population Inference with Known Margins | Si, Zhou | Academic preprint | 2019 | https://arxiv.org/pdf/1901.02117 |
| S6 | Survey calibration for causal inference (section 2, calibration estimators; summarizes Deville and Särndal 1992) | arXiv 2310.11969 | Academic preprint | 2023 | https://arxiv.org/pdf/2310.11969 |
| S7 | A Python Library For Empirical Calibration | Google (arXiv 1906.11920) | Academic preprint; GitHub tool | 2019 | https://arxiv.org/pdf/1906.11920 |
| S8 | PopulationSim: application configuration and validation pages | ActivitySim | GitHub repository | n.d. | https://raw.githubusercontent.com/ActivitySim/populationsim/master/docs/application_configuration.rst ; https://raw.githubusercontent.com/ActivitySim/populationsim/master/docs/validation.rst |
| S9 | Forecasting residential heating and electricity demand with scalable, high-resolution, open-source models, *Energy and AI* 24, 100726 | Lee, Drouin (MIT, UMass Amherst) | Peer-reviewed | 2026 | https://arxiv.org/pdf/2505.22873 |
| S10 | A Framework for Identifying Building Energy Models of Localized Utility Service Areas Using Smart Meter Data (TP-5500-90443) | Speake, Parker, NREL | Laboratory | Dec 2024 | https://docs.nlr.gov/docs/fy25osti/90443.pdf |
| S11 | ResStock Communities LEAP Pilot Residential Housing Analysis: Detailed Methodology | Liu, Brossman, Lou, NREL | Laboratory | Nov 2023 | https://docs.nlr.gov/docs/fy24osti/88058.pdf |
| S12 | How Many Samples are Required for this Analysis? | NLR ResStock | Tool documentation | n.d. | https://raw.githubusercontent.com/NatLabRockies/ResStock.github.io/main/docs/resources/explanations/Number_of_samples.md |
| S13 | `balance` package, weight statistics source file | Meta (facebookresearch) | GitHub repository | n.d. | https://raw.githubusercontent.com/facebookresearch/balance/main/balance/stats_and_plots/weights_stats.py |
| S14 | End-Use Load Profiles: Methodology and Results of Model Calibration, Validation, and Uncertainty Quantification (TP-5500-80889), section 3.2.10 | Wilson et al., NREL, LBNL, ANL | Laboratory | Mar 2022 | https://docs.nlr.gov/docs/fy22osti/80889.pdf |
| S15 | 2020 RECS: Consumption and Expenditures Technical Documentation Summary, pp. 15–20 | US Energy Information Administration | Government | Jun 2023 | https://www.eia.gov/consumption/residential/data/2020/pdf/2020%20RECS%20CE%20Methodology_Final.pdf |
| S16 | Development of a Bayesian calibration framework for archetype-based housing stock models of summer indoor temperature, *J. Building Performance Simulation* | Petrou et al. (UCL) | Peer-reviewed | Nov 2024 | https://discovery.ucl.ac.uk/10199852/1/Development%20of%20a%20Bayesian%20calibration%20framework%20for%20archetype-based%20housing%20stock%20models%20of%20summer%20indoor%20temperature.pdf |
| S17 | Approximate Bayesian Computational methods | Marin et al. | Academic preprint | 2011 | https://arxiv.org/pdf/1101.0955 |
| S18 | A Deep Learning-based Bayesian Framework for High-resolution Calibration of Building Energy Models (accepted manuscript; literature review section relied on) | Jiang et al. (Utah) | Academic manuscript | n.d. | https://www.osti.gov/pages/servlets/purl/2440970 |
| S19 | LA100, Chapter 3: Electricity Demand Projections, section C.5 and Appendix F | NREL | Laboratory | Mar 2021 | https://docs.nlr.gov/docs/fy21osti/79444-3.pdf |
| S20 | The Demand-side Grid (dsgrid) Model Documentation, executive summary | Hale et al., NREL, EPRI | Laboratory | 2018 | https://docs.nlr.gov/docs/fy18osti/71492.pdf |
| S21 | Leveraging NREL's ResStock & ComStock Dataset to Evaluate Building Stock Electrification (ACEEE Summer Study), case 1 | Landsman et al., E3 and NREL | Conference | Aug 2024 | https://docs.nlr.gov/docs/fy24osti/90957.pdf |
| S22 | Form EIA-861M sales and revenue, monthly by state | US Energy Information Administration | Government | 2018 data | https://www.eia.gov/electricity/data/eia861m/xls/sales_revenue.xlsx |
| S23 | New ComStock Sampling Method | NLR | Tool documentation | n.d. | https://raw.githubusercontent.com/NatLabRockies/ComStock.github.io/main/docs/resources/explanations/new_sampling_method.md |

## Check

**Checker:** independent source check, 2026-12-23. The study's text above is unedited.

**Verdict: passed with corrections.** The weighting mathematics, the worked
examples, and the study's own calculations are sound: every test figure
reproduced. The recommendation (weights for counts, bounded output factors for
energy, a visible residual) stands as a judgment. Two readings of the DC tests do
not stand as written: that the library uses too much energy, and that monthly
data leave the peak open by −16% to +43% in any practical sense.

**Claims checked:** 22 of 23 listed sources were opened and the claims resting on
them compared. For long reports only the cited sections were read. All six scripts
were rerun. Not checked: S1's README, though its data were rerun. The word-for-word use of [Q4] and [Q5] was
sampled only.

### Reruns

- **Data.** I downloaded the 1,259 DC hourly files again: identical to the
  study's. EIA's 2018 DC file is also identical, marked "Final".
- **Tests T1–T5.** All printed figures reproduce to rounding.
- **Worked examples.** Raking (weights, 8,331 MWh, 2,394 kW, 44%), regression
  weights (8,350 MWh), the three computed lever rows, the 81% share, and NREL's
  8.849 all reproduce.
- **City tilt formula** (choice 9, "not yet run"). I ran it once on artificial
  groups with one city control. It met group and city totals exactly. The
  algebra is right; it has not been tried with several controls or limits.
- **Scripts** are now in `analysis/M7-tests/`, so the "temporary storage" note is
  out of date.

### Problems

| # | Claim | Source or test | What is wrong | Severity |
|---|---|---|---|---|
| 1 | T2: "The library gives 2,943 GWh; EIA reports 2,592, 12% less" | S22; rerun | True in total, but the cause is the unit count. EIA has 9,426 kWh per customer; the library has 9,205 per dwelling. Per unit, EIA is **2% higher**. The library has about 45,000 more dwellings than EIA has customers. The study reports both counts but still applies energy factors to the whole gap. At 275,000 dwellings the monthly ratios run 0.89–1.18 and the uncalibrated winter peak is 713 MW, not 829 | **Changes the reading of T2 and the lever table** |
| 2 | "Weight sets that agreed on all twelve months still differed in winter peak by −16% to at least +43%" (Answer, T4, error table) | Rerun and extension | Arithmetic is right. These are worst cases built by an optimizer that picks homes for one hour. The +43% case is a spike: 1,186 MW, with 1,019 and 990 MW in the hours either side. The average of its 20 highest hours is 12% above base. The Answer says "at the extremes" but not how they were built | **Changes how a headline figure may be used** |
| 3 | T4: "systematic ones matter greatly, and monthly data cannot reveal them" | My test | Not shown. I tilted weights by four randomly chosen building traits at a time, then refitted margins and months (394 usable sets). Winter peak moved −1.4% to +3.0% (95% range), summer −1.7% to +2.2%. T5's first row (0.6–1.2% after monthly calibration) agrees. The risk that monthly fit hides a wrong hourly shape is real, but its evidence is S18 and S14, not T4 | **Changes a conclusion** |
| 4 | T5: "The best lever is the one that matches the cause" | Rerun | Only winter medians are shown. For **summer** peak, weights won all three rows (0.6%, 0.3%, 0.8%, against 0.8%, 0.9%, 1.1% by uncertainty). The spread is also omitted: 90th-percentile winter errors after monthly calibration are 1.9–3.8%. The energy errors were drawn with the same 30/30/10% the "by uncertainty" method assumes, which favors it | **Changes a conclusion** |
| 5 | Step 5: "Send the rest to a published residual" | Study's own rule; S15 | Conflicts with "A **negative** residual means the model is too high and must be fixed". In DC the leftover is negative: May hits the 0.5 limit with 7.9 GWh unexplained. EIA's "unknown" use opens only when the bill is **larger** than the model, which the study does not say. It gives no precedent for DC's gap | **Changes a recommendation step** |
| 6 | Choice 4: split corrections across all uses, "supported by EIA practice" | S14, p. 122; S15 | EIA does this per household, with bills. NREL, at state scale, deliberately left other uses alone because correcting them is "too much of an underdetermined problem". The two precedents conflict and the study does not say so | Weakens a "supported" label |
| 7 | NREL's ResStock correction, listed as four rules | S14, pp. 122–128 | The model NREL chose (Type 9) scales to a **ten-year degree-day model** fitted to EIA data, not to one year's twelve totals. That avoids fitting one odd year and suits DC's noisy months | Omission that matters |
| 8 | NREL practice applied to DC with EIA-861M | S14, p. 126 | NREL states EIA-861M has no DC data and excluded DC. EIA's current file does have it (see Q5's Check). NREL's method was therefore never run or tested for DC | Omission |
| 9 | Technique D step 5: "`w = d · exp(x·λ)`" after limits are set | S7, appendix; `neigh.py` | True only without limits. With limits, the ratio is held at the bound: `w = d · min(U, max(L, exp(x·λ)))`, and `λ` is re-solved. Coding the printed formula would ignore the limits. The city tilt has the same gap | Method error, minor to fix |
| 10 | Technique D: minimize `Σ w·ln(w/d)` | S6, p. 4 | Correct only when the total count is a control. Otherwise add `− w + d` | Minor |
| 11 | "EIA and Pepco differ by about 10% [Q5]" | Q5 Check | 10% is all classes, 2023. For **residential**, the class calibrated here, Pepco is 14% lower | Changes a figure |
| 12 | T4: "all weight sets (ratio 0.2–5)" heads a table that includes random starts | `feas.py` | The random-start column used limits of 0.1–10 around an already randomized start | Minor |
| 13 | LEAP listed under "Published local uses" as reweighted | S11, p. 10 | The target was ResStock's own distribution for the area. Changing it to local knowledge was optional | Minor |
| 14 | S9: machine learning "beat it by 27.6%" | S9 | Figure is right, but it is error for individual buildings, not a neighborhood sum | Minor |

### Reasoning weaknesses

- **T3 is robust, but narrower than the Answer implies.** I repeated it with the
  dwelling count at 290,000 and 275,000, and free. Within ratios of 0.2–5, the
  best worst-month error stays at 8.8–9.5%. So the misfit is one of monthly
  *pattern*. It is not proof that energy weighting fails: assuming half of sales
  are billing-month cuts it to 5.1%, and an energy target with a tolerance was not tried.
- **Order of work.** Settling which dwellings the EIA total covers comes before
  any factor. The study lists this third of seven, after weighting. It should
  come first, because it sets the unit total that the weights must meet.
- **"About 90 MW" is the gap between two levers**, not a measured error. It is
  unaffected by the unit count (730 against 638 MW either way).
- **No thresholds from sources** support effective size, design effect, top-10%
  share, margin fit, or the 0.2–5 limits. The study labels these as judgment;
  keep that label.
- **Illustrative figures** are labelled and are not used as evidence.

### Six-part standard

Met for raking, the output levers, and the overall error table. Missing: a worked
example with limits (the recommended default, technique D), for matching, for
Bayesian calibration, and for the city tilt. The regression example gives only the answer,
so it cannot be followed by hand.

### New evidence from newly reachable sources

None. The raking guide (Battaglia and others) and Tanton and others (2014) are
still blocked. A search confirms that both exist and that the second compares the
two methods on identical data, but not what it found.

### What the synthesis may rely on

- The procedures and equations for techniques A to C, and D with correction 9.
- Thin samples: a healthy effective size can hide segments with few homes.
- For DC homes, weights within 0.2–5 do not reproduce EIA's 2018 monthly pattern.
- Bounded, separately published heating and cooling factors have NREL precedent.
- Local mix can move the peak from winter to summer (T1, illustrative mix).

### What it must not rely on

- That the library overstates DC household electricity use by 12%.
- −16% to +43% as an uncertainty range for the DC peak.
- 829 MW as an uncalibrated DC peak, or any lever result in MW as an estimate,
  until the dwelling count is settled.
- T5 as proof of which lever is best, or as expected accuracy.
- An "unknown" or residual term to absorb a model that is too high.
