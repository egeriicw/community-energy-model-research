# M4 — Method deep dive: physics-based archetype models

**Status:** done (checked: passed with corrections)
**Agent:** researcher
**Output:** `methods/M4-method-physics-based-archetypes.md`
**Read first:** `prompts/_common.md`, `prompts/_methods-common.md`

## Question
How does a bottom-up, physics-based archetype model of a building stock
work, mechanically?

## Why it matters
It is the dominant method and the basis of the published libraries our
model would borrow from; the principal needs to know what is inside them.

## Working hypothesis
The method is: describe the stock as probability distributions of
characteristics; sample many representative buildings; simulate each with
a heat-balance engine and stochastic occupant schedules; weight and sum.
Its accuracy is set by the characteristic distributions and schedules far
more than by the physics engine.

## Scope
In: what a building energy simulation computes (heat balance, HVAC, the
inputs that matter most); how characteristic distributions and their
conditional dependencies are built (ResStock "housing characteristics",
ComStock sampling); sampling methods and how many samples are needed;
occupant and schedule modelling; weights and what one sample "represents";
weather years (AMY vs TMY) and why they matter for peaks; deterministic
archetypes vs probabilistic sampling; reduced-order (resistance–
capacitance) alternatives; sensitivity evidence on which inputs drive
results.
Out: calibration (M5–M7 and Q5); tool installation.

## Sources to prioritize
ResStock and ComStock methodology and documentation; EnergyPlus
engineering reference (for the concept only); UBEM methodology papers;
sensitivity and uncertainty studies; IBPSA and ACEEE conference papers.

## Done means
- The method as a numbered procedure with the actual operations.
- A worked example: how one sampled dwelling is defined, simulated,
  weighted, and added to a total.
- A table of the inputs that drive annual energy and peak, with evidence.
- Its failure modes and how to detect them.
