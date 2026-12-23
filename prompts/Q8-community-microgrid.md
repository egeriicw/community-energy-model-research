# Q8 — Community microgrid requirements

**Status:** done (checked: passed with corrections)
**Priority:** second round
**Agent:** researcher
**Output:** `findings/Q8.md`
**Read first:** `prompts/_common.md`

## Question
What does community microgrid analysis require of the model, and which open
tools provide it?

## Why it matters
Sets the model's requirements for critical loads, outage simulation, and
sizing of generation and storage.

## Working hypothesis
Feasibility-stage microgrid analysis needs hourly (or 15-minute) load
profiles for specific buildings, critical-load fractions, and a sizing and
dispatch optimizer; REopt covers this in open source, and the stock model's
job is only to supply credible building load profiles.

## Scope
In: stages of microgrid analysis (screening, feasibility, design) and the
data each needs; critical load definition; outage survivability and
resilience metrics and valuation; open tools (REopt, URBANopt–REopt and
URBANopt DISCO/RNM links, SAM, OpenDSS, Sandia Microgrid Design Toolkit,
LBNL DER-CAM — confirm each licence); multi-building and multi-customer
microgrid issues (public right-of-way, utility franchise). DC test case:
DC microgrid rules or proceedings and any DC community microgrid or
resilience hub studies.
Out: VPP flexibility (Q7); feeder mapping (Q9).

## Sources to prioritize
NREL REopt and URBANopt documentation; Sandia and LBNL reports; DOE
Microgrid Program material; DC PSC and DC DOEE documents.

## Done means
- A table: analysis stage × data and model requirements × open tool.
- Licence status of each tool, confirmed.
- What the community energy model must output to feed microgrid analysis.
- DC rules and precedents, with sources and dates.
