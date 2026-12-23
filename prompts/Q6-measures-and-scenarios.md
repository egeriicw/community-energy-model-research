# Q6 — Measures, scenarios, and adoption

**Status:** done (checked: passed with corrections)
**Priority:** second round
**Agent:** researcher
**Output:** `findings/Q6.md`
**Read first:** `prompts/_common.md`

## Question
How are measures and scenarios (efficiency, electrification, solar,
storage, electric vehicles, demand flexibility) represented in community
energy models, including adoption over time?

## Why it matters
Scenarios are what the planning, VPP, and bill-impact uses actually run.

## Working hypothesis
Measure physics is well handled by existing open tools (upgrade packages
in ResStock/ComStock, OpenStudio measures); adoption over time is the weak
part and is usually an exogenous assumption or a separate model (for
example NREL dGen for distributed generation).

## Scope
In: how measures are applied to a stock (upgrade packages, measure
libraries); stock turnover; adoption models and their data needs (dGen,
diffusion and economic models); EV charging load models (for example
EVI-Pro); how adoption is allocated spatially; measure cost data sources
(for example NREL's efficiency measures database, ATB).
Out: VPP dispatch (Q7); bill calculation (Q10).

## Sources to prioritize
ResStock and ComStock upgrade documentation; NREL dGen, EVI-Pro, and
Electrification Futures Study documentation; LBNL work on adoption.

## Done means
- A table: measure type × how represented × open tool × data needed.
- Options for adoption modelling, from simple to full, with what each
  costs to build.
- A recommended scenario framework for the specification.
