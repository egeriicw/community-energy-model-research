# Q1 — Modelling approaches

**Status:** done (checked: passed with corrections)
**Priority:** first round
**Agent:** researcher
**Output:** `findings/Q1.md`
**Read first:** `prompts/_common.md`

## Question
What modelling approaches exist for community-scale building energy, and
which fits a single model that must serve planning, VPP, microgrid, and
bill-impact uses at neighborhood and city scale?

## Why it matters
Sets the core method of the specification. Every other question assumes it.

## Working hypothesis
A bottom-up, physics-based archetype model (urban building energy model,
UBEM) with hourly or finer output, calibrated to aggregate data, is the only
approach that serves all four uses; top-down and purely data-driven
approaches fail on scenarios or on the lack of interval data.

## Already known
The standard taxonomy (top-down vs bottom-up; physics-based, statistical,
hybrid/reduced-order) from Swan & Ugursal (2009) and the UBEM reviews by
Reinhart & Cerezo Davila (2016) and Hong et al. Do not re-derive; cite and
build on them, and look for reviews from 2021 onward.

## Scope
In: approach families, what each needs (data, compute, skill), temporal and
spatial resolution, known accuracy, fitness for each of the four uses.
Out: detailed tool comparison (Q2), calibration methods (Q5).

## Sources to prioritize
Peer-reviewed reviews of UBEM and building stock modelling; NREL, LBNL, PNNL
reports; IEA EBC Annex 70 and Annex 84.

## Done means
- A table: approach × (data needed, resolution, compute, skill, fit for
  planning / VPP / microgrid / bill impact, main weakness).
- A verdict on the hypothesis, with the evidence against it stated.
- A recommended approach, or combination, for this programme.
