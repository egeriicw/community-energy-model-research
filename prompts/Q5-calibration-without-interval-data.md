# Q5 — Calibration and validation without customer interval data

**Status:** done (checked: passed with corrections)
**Priority:** first round
**Agent:** researcher
**Output:** `findings/Q5.md`
**Read first:** `prompts/_common.md`

## Question
How can a community energy model be calibrated and validated using only
aggregated utility data, benchmarking data, and feeder or substation load,
and what accuracy is achievable at neighborhood and city scale?

## Why it matters
Without customer interval data, calibration is the model's weakest point
and decides whether hourly outputs (VPP, microgrid, bill impact) can be
trusted.

## Working hypothesis
Annual and monthly totals can be calibrated well at city scale from
aggregate data; hourly load shape can only be validated against feeder,
substation, or utility class load-research profiles, and neighborhood-scale
hourly accuracy will be materially worse and must be stated as a limit.

## Scope
In: calibration methods (Bayesian, optimization, scaling to control totals);
what each aggregate data type can constrain; how ResStock and ComStock were
calibrated and validated (End-Use Load Profiles project); published error
figures by spatial and temporal scale; accuracy standards (ASHRAE Guideline
14 metrics and whether they apply to stock models); uncertainty reporting.
DC test case: what aggregated consumption, class load profile, or feeder
load data Pepco, the DC Public Service Commission, or DC agencies publish.
Out: stock characterization data (Q3).

## Sources to prioritize
NREL End-Use Load Profiles for the U.S. Building Stock methodology and
validation reports; UBEM calibration literature; utility load research
publications; DC PSC and Pepco public filings.

## Done means
- A table: data type × what it can calibrate or validate × at what scale.
- Published accuracy figures, with source, by scale and time step.
- A recommended calibration and validation procedure for this programme.
- A plain statement of what cannot be validated without interval data.
