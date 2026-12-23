# Q10 — Bill impact analysis for regulatory proceedings

**Status:** done (checked: passed with corrections)
**Priority:** first round
**Agent:** researcher
**Output:** `findings/Q10.md`
**Read first:** `prompts/_common.md`

## Question
How is bill impact analysis done for regulatory proceedings, and what must
the community energy model produce to support it?

## Why it matters
Bill impact is a named purpose and has its own evidentiary standard: the
analysis may be filed with a commission and challenged.

## Working hypothesis
Credible bill impact analysis needs hourly (or billing-determinant) load
by customer segment within each rate class, a tariff engine that applies
every rate component, and a distribution of customers rather than an
average; a stock model can supply segment load shapes, but class totals
must reconcile to the utility's filed billing determinants.

## Scope
In: how utilities and intervenors present bill impacts in rate cases
(typical-bill tables, bill frequency and distributional analysis, cost
shift and cross-subsidy tests); what billing determinants are and where
they are filed; open tariff data and engines (OpenEI Utility Rate Database,
NREL SAM/PySAM utility rate modules, REopt, LBNL tools, other open bill
calculators); how stock models have been used for bill and energy-burden
analysis (ResStock, DOE LEAD); treatment of time-varying rates, demand
charges, riders, supply vs distribution charges, and gas bills under
electrification. DC test case: structure of Pepco DC rate schedules
(for example R, MMA, GS, GT classes), riders and surcharges, Standard Offer
Service supply rates, and what Pepco's recent DC rate case filings publish
on billing determinants, class load, and bill impacts.
Out: rate design advocacy; cost-of-service study method beyond what is
needed to define inputs.

## Sources to prioritize
DC PSC (dcpsc.org, edocket.dcpsc.org) and Pepco (pepco.com) tariff pages
and rate case filings; NARUC and RAP manuals; LBNL and NREL bill-impact
studies; OpenEI.

## Done means
- A description of accepted bill-impact methods, with sources.
- The list of outputs the model must produce (segments, time step,
  determinants) to support them.
- A table of open tariff engines and data, with licence and limits.
- A Pepco DC inventory: rate classes, components, and where each number is
  published, with links and docket numbers.
- What the model cannot support without customer interval data.
