# M7 — Method deep dive: hybrid models, reweighting, and calibration

**Status:** done (checked: passed with corrections)
**Agent:** researcher
**Output:** `methods/M7-method-hybrid-and-calibration.md`
**Read first:** `prompts/_common.md`, `prompts/_methods-common.md`

## Question
How do hybrid methods work mechanically — borrowing a published profile
library, reweighting it to local buildings, and calibrating to local
totals?

## Why it matters
This is the method the architecture finding (Q13) proposes. The principal
needs to understand the mathematics of the weight table and of
calibration, and what can go wrong.

## Working hypothesis
The method is a survey-weighting problem: choose weights on library
samples so that weighted totals match known local margins (building
counts by type, vintage, fuel, floor area; energy totals), using
iterative proportional fitting (raking) or constrained optimization.
It works when the library spans the local stock and fails quietly when a
few samples receive most of the weight.

## Scope
In: iterative proportional fitting, generalized regression weighting, and
optimization-based reweighting, each with its mechanics; statistical
matching of real buildings to library samples; effective sample size and
weight concentration diagnostics; calibration to energy totals by
adjusting weights versus adjusting inputs versus scaling outputs, and
what each does to load shape; Bayesian calibration in UBEM and whether it
is feasible without simulation; residual or "unmodelled load" terms;
keeping neighborhood and city results consistent; published examples of
reweighting ResStock or ComStock to a locality and their reported error.
Out: repeating Q4 and Q5 — build on them and on their Check sections.

## Sources to prioritize
Survey statistics and spatial microsimulation literature (raking, IPF,
population synthesis); NREL guidance and papers on using ResStock and
ComStock locally; UBEM calibration papers; utility and consultancy
studies that reweighted the libraries; GitHub repositories implementing
any of this.

## Done means
- Each technique as a numbered procedure with its core equation.
- A worked reweighting example small enough to follow by hand, labelled
  illustrative.
- Diagnostics to run, with thresholds where sources give them.
- A recommendation on calibration approach for the Q13 architecture,
  addressing the Q13 note that input tuning cannot work on precomputed
  profiles.
