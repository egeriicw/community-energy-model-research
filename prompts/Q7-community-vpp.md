# Q7 — Community virtual power plant requirements

**Status:** done (checked: passed with corrections)
**Priority:** first round
**Agent:** researcher
**Output:** `findings/Q7.md`
**Read first:** `prompts/_common.md`

## Question
What does community VPP analysis require of the model, and which open tools
provide it?

## Why it matters
The VPP use sets the model's hardest requirements on time step, device
detail, and control logic.

## Working hypothesis
VPP analysis needs device-level models of flexible loads and storage
(batteries, water heaters, thermostats, EV charging) at sub-hourly steps
with control signals, which stock models do not give directly; an add-on
layer (for example OCHRE on ResStock-derived buildings) is needed, plus
program and market rules that are jurisdiction-specific.

## Scope
In: what a VPP feasibility or potential study must produce (flexible
capacity by hour and season, availability, duration, snapback, enrolment
and participation assumptions, value streams); the model features that
requires; open tools for device flexibility and aggregation (OCHRE, foresee,
GridLAB-D, HELICS, REopt, CityLearn, LBNL DER and flexibility tools);
published VPP potential methods (DOE Pathways to Commercial Liftoff: VPPs;
Brattle; RMI; LBNL). DC and PJM test case: current demand response, DER
aggregation (FERC Order 2222 in PJM), and any DC PSC VPP or DER proceeding.
Out: microgrid islanding (Q8); feeder power flow (Q9).

## Sources to prioritize
DOE, NREL, LBNL reports; tool documentation; PJM and DC PSC public
documents.

## Done means
- A list of VPP analysis outputs and the model requirements each implies
  (time step, device detail, controls, data).
- A table of open tools against those requirements.
- The DC/PJM rules that shape a community VPP, with sources and dates.
- What a model without customer interval data can and cannot support.
