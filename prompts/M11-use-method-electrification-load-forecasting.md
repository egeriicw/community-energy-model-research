# M11 — Use-specific method: electrification load forecasting and grid impact

**Status:** done (checked: passed with corrections)
**Agent:** researcher
**Output:** `methods/M11-use-method-electrification-load-forecasting.md`
**Read first:** `prompts/_common.md`, `prompts/_methods-common.md`

## Question
What is the accepted method for forecasting the load and grid impact of
building and vehicle electrification in a community, step by step?

## Working hypothesis
The accepted method is: establish a weather-normalized base load;
forecast adoption by technology and location; convert adoption to hourly
load using temperature-dependent end-use shapes (heat pump performance
falling with cold is the crux); net out replaced loads and efficiency;
apply diversity; test against a design-day peak; compare with equipment
ratings. Winter peak results are dominated by the assumed heat pump
performance, backup heat, and design temperature.

## Scope
In: each step and its alternatives; weather normalization and design-day
selection (for example 1-in-10 or 1-in-2 peaks); heat pump load modelling
(coefficient of performance curves, sizing, supplemental resistance heat,
envelope interaction); EV charging load modelling; diversity and
coincidence; managed versus unmanaged cases; allocation to feeders and
substations; decarbonization planning outputs built on the same forecast
(energy, emissions, gas system impacts); how published studies did it
and where their peak results diverge and why (compare DOEE's 2023 Roadmap,
Brattle's 2025 Pepco DC study, and others such as Massachusetts, New York,
and NREL's Electrification Futures Study).
Out: adoption modelling theory (Q6); feeder mapping data (Q9) — cite.

## Done means
- The method as a numbered procedure with its core arithmetic.
- A worked example: winter peak for an invented 1,000-home neighborhood
  under two heat pump assumptions, labelled illustrative.
- A table explaining why named studies' peak forecasts differ.
- What our model must supply to each step.
