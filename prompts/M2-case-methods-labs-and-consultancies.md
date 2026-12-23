# M2 — How named studies did it: laboratories, consultancies, and DC

**Status:** done (checked: passed with corrections)
**Agent:** researcher
**Output:** `methods/M2-case-methods-labs-and-consultancies.md`
**Read first:** `prompts/_common.md`, `prompts/_methods-common.md`

## Question
What exactly was the method in each of these studies, and how do they
differ step by step?

Cases:
1. NREL ResStock and ComStock, including the End-Use Load Profiles
   calibration.
2. Brattle's 2025 study for Pepco DC (measured feeder load plus end-use
   shapes).
3. DOEE's 2023 Strategic Electrification Roadmap for DC (30 building
   typologies).
4. Clean Energy DC's building model and the IMT analysis behind it, if
   documented.
5. NREL's LA100 building and load modelling.

## Why it matters
These are the nearest things to templates, two of them for DC itself, and
they use different base methods. Seeing them side by side shows what each
choice bought and cost.

## Working hypothesis
The studies split into two camps: those that build load up from simulated
buildings and calibrate to totals, and those that start from measured load
and add modelled change. The second is cheaper and more accurate for the
base year; the first is needed where there is no measured load or where
the building-level detail is the point.

## Scope
In: for each case, the method reconstructed step by step from its own
method documentation — data used, segmentation, how load was produced, how
it was calibrated, how scenarios and adoption were applied, how results
were allocated in space, what validation was reported, team and cost where
published, and the authors' stated limits.
Out: tool feature comparison (Q2); precedents list (Q12) — cite, do not
repeat.

## Sources to prioritize
The studies' own reports, technical appendices, and regulatory filings
(www.brattle.com, DC PSC e-docket, doee.dc.gov, NREL and OSTI); talks and
webinars by the authors.

## Done means
- One step-by-step reconstruction per case.
- A side-by-side table: step × case.
- For each case, what could be reused directly in our model and what
  could not, and why.
- A verdict on the hypothesis.
