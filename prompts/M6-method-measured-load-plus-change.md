# M6 — Method deep dive: measured load plus modelled change

**Status:** done (checked: passed with corrections)
**Agent:** researcher
**Output:** `methods/M6-method-measured-load-plus-change.md`
**Read first:** `prompts/_common.md`, `prompts/_methods-common.md`

## Question
How does the "measured base plus modelled change" method work — taking
measured feeder, substation, or system load as the baseline and adding
modelled end-use changes — mechanically?

## Why it matters
The checks found that Brattle's 2025 Pepco DC study used this method with
no building simulation, which weakens the case that simulation is
necessary. It may be the cheapest credible method if feeder data can be
obtained.

## Working hypothesis
The method is: take measured hourly load by feeder; estimate the customer
and end-use mix behind each feeder; apply adoption forecasts; add or
subtract hourly end-use shapes per adopted unit; check against feeder
ratings. It is accurate for the base year by construction, weak on what
is behind the meter today, and dependent on end-use load shapes borrowed
from elsewhere.

## Scope
In: how utilities and consultancies do distribution load forecasting and
electrification impact studies this way; how existing end uses are
separated from measured load (so that replaced loads are subtracted, not
double counted); sources and transferability of end-use load shapes;
diversity and coincidence factors and how they change with group size;
weather normalization of the measured base; allocation of adoption to
feeders; how the method handles efficiency, solar, storage, EVs, and
flexibility; reported validation; what it cannot answer (building-level
questions, bills by customer segment); how it can be combined with a
weighted profile library.
Out: synthetic network modelling (Q9); adoption theory (Q6).

## Sources to prioritize
Brattle's 2025 Pepco DC study and its method appendix; utility
distribution system plans and electrification impact studies (for example
California, New York, Massachusetts ESMPs); EPRI and LBNL load forecasting
guidance; NREL's dsgrid and Electrification Futures Study methods; IEEE
PES and CIRED papers.

## Done means
- The method as a numbered procedure with its core arithmetic.
- A worked example on one invented feeder, labelled illustrative.
- A table of where error enters and published evidence on its size.
- What must be requested from a utility to use it, item by item.
- How it combines with a profile-library model in one architecture.
