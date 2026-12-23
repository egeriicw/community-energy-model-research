# M5 — Method deep dive: statistical and data-driven models

**Status:** done (checked: passed with corrections)
**Agent:** researcher
**Output:** `methods/M5-method-statistical-and-data-driven.md`
**Read first:** `prompts/_common.md`, `prompts/_methods-common.md`

## Question
How do statistical and data-driven methods estimate building and
community energy use, mechanically, and what can they do without
customer interval data?

## Why it matters
They are the main alternative to simulation and the natural way to use
DC's benchmarking data, which reports monthly energy by building.

## Working hypothesis
With building-level annual or monthly energy (benchmarking) and building
attributes, regression and machine-learning models predict energy for
unbenchmarked buildings well in aggregate; they cannot produce hourly
shapes or scenario responses on their own, so they complement rather than
replace a physics-based or measured-load method.

## Scope
In: top-down econometric models; conditional demand analysis; weather
normalization and change-point (degree-day) models of monthly data;
regression and machine-learning prediction of energy use intensity from
building attributes; statistical disaggregation of monthly or hourly load
into end uses; load-shape clustering; surrogate models (emulators) of
simulations; spatial downscaling of aggregate consumption; published
accuracy by spatial and temporal scale; what each needs for training.
Out: physics simulation (M4); measured-feeder method (M6).

## Sources to prioritize
Peer-reviewed reviews and benchmarks; studies using city benchmarking
data (New York, DC, Seattle, Chicago); LBNL and NREL statistical work;
ACEEE and IBPSA papers; independent analysts' work on benchmarking data.

## Done means
- Each method as a short numbered procedure with its core equation.
- A worked example of a change-point model on monthly data, and of
  predicting unbenchmarked buildings from benchmarked ones.
- A table: method × data needed × what it yields × published accuracy.
- A specific proposal for how DC's monthly benchmarking data could be
  used in our model, marked as judgment.
