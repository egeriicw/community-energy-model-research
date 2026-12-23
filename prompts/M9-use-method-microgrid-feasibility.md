# M9 — Use-specific method: community microgrid feasibility

**Status:** done (checked: passed with corrections)
**Agent:** researcher
**Output:** `methods/M9-use-method-microgrid-feasibility.md`
**Read first:** `prompts/_common.md`, `prompts/_methods-common.md`

## Question
What is the accepted method for a community microgrid feasibility study,
step by step?

## Working hypothesis
The accepted method is: define the site and critical loads; build hourly
load profiles; set the outage scenarios to survive; size generation and
storage by techno-economic optimization; test survivability across outage
start times; check the electrical design and interconnection; then
ownership, tariff, and regulatory structure; then cost-benefit including
a value for resilience. Critical-load definition and resilience valuation
drive the answer more than the optimizer.

## Scope
In: each stage and its deliverable; how critical loads are identified and
tiered; how load profiles are obtained when buildings are not metered;
the optimization formulation in plain terms (what is minimized, subject
to what); outage survivability analysis; resilience metrics and valuation
methods (value of lost load, customer damage functions, avoided-outage
methods such as FEMA and LBNL ICE); the staged study process used by
state programs (for example NY Prize, Massachusetts, California,
Maryland); typical cost and duration of each stage.
Out: tool licences and DC rules already in Q8 — cite.

## Done means
- The method as a numbered procedure, with the optimization explained.
- A worked example for an invented three-building resilience hub,
  labelled illustrative.
- A table of resilience valuation methods and when each is accepted.
- What our model must supply to each step.
