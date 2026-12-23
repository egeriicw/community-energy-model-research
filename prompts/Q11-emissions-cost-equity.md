# Q11 — Emissions, cost, and equity outputs

**Status:** done (checked: passed with corrections)
**Priority:** second round
**Agent:** researcher
**Output:** `findings/Q11.md`
**Read first:** `prompts/_common.md`

## Question
How do building-level results roll up to emissions, cost, and equity
outputs, and what open data supports each?

## Why it matters
These are the outputs decision-makers read; they set what the model must
carry alongside energy.

## Working hypothesis
Hourly emissions factors (NREL Cambium, EPA eGRID/AVERT), cost data, and
census-tract demographic and energy-burden data (DOE LEAD, Census ACS) are
openly available; the weak link is joining household income or tenure to
simulated buildings below tract level.

## Scope
In: average vs marginal, hourly vs annual emissions accounting and which
is accepted for which use; open emissions datasets for PJM; cost outputs
(measure cost, operating cost, societal cost tests, with the DC framework
if one exists); equity metrics (energy burden, distribution of benefits)
and methods for attaching demographics to buildings; how ResStock handles
income and tenure.
Out: bill calculation mechanics (Q10); measure adoption (Q6).

## Sources to prioritize
NREL Cambium and ResStock documentation; EPA eGRID and AVERT; DOE LEAD
methodology; National Standard Practice Manual; DC DOEE and DC PSC
documents on benefit-cost and climate accounting.

## Done means
- A table: output × method options × open data × granularity × limits.
- Recommended default methods and datasets for the specification.
- DC-specific requirements or conventions, with sources.
