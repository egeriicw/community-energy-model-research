# M8 — Use-specific method: VPP potential studies

**Status:** done (checked: passed with corrections)
**Agent:** researcher
**Output:** `methods/M8-use-method-vpp-potential.md`
**Read first:** `prompts/_common.md`, `prompts/_methods-common.md`

## Question
What is the accepted method for estimating the potential and value of a
community virtual power plant, step by step?

## Working hypothesis
The accepted method is a demand-response potential study adapted to
distributed resources: technical potential per device from load shapes and
device physics; then eligibility, enrolment, and event participation
rates; then dispatch against a need (system peak, local constraint,
market signal) with snapback; then value by avoided cost stream. The
participation assumptions drive the result more than the device modelling.

## Scope
In: technical, economic, and achievable potential and how each is
computed; per-device impact estimation (thermostats, water heaters,
batteries, EV charging, commercial load shed); coincidence with the peak
being served; snapback and energy neutrality; enrolment and participation
evidence from programs; avoided-cost value streams and benefit-cost tests;
capacity accreditation and performance measurement (baselines); how
published studies did it (Brattle "Real Reliability" and state VPP
studies, DOE Liftoff, LBNL and RMI work, state potential studies);
what is specific to a community or neighborhood VPP.
Out: PJM and DC rules already in Q7 — cite.

## Done means
- The method as a numbered procedure with its core arithmetic.
- A worked example for an invented 500-home neighborhood, labelled
  illustrative.
- A table of participation and per-device impact figures from programs,
  with sources.
- What our model must supply to each step.
