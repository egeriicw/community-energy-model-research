# Q2 — Open-source tools

**Status:** done (checked: passed with corrections)
**Priority:** first round
**Agent:** researcher
**Output:** `findings/Q2.md`
**Read first:** `prompts/_common.md`

## Question
Which open-source tools and platforms can a community energy model be built
on, how do they compare, and can one person with AI agents run them?

## Why it matters
The tool recommendation is half the end product.

## Working hypothesis
The NREL stack (ResStock and ComStock data and workflows, URBANopt,
OpenStudio/EnergyPlus, with OCHRE, REopt, and OpenDSS for flexibility,
sizing, and grid) covers the need; the binding limits are compute and
set-up effort, not capability.

## Already known
Candidates to cover at minimum: ResStock, ComStock (including their
published End-Use Load Profiles datasets), BuildStockBatch, URBANopt,
OpenStudio, EnergyPlus, OCHRE, REopt, OpenDSS, DiTTo, CityBES, City Energy
Analyst (CEA), UMI, TEASER, CityLearn, SEED. Add any others found.

## Scope
In, for each tool: purpose, licence (confirm it is open-source; flag any
that are free but not open, or need commercial dependencies), maintainer and
last release, inputs, outputs, time step, sectors covered, compute need,
skill need, interoperability, known limits. Also: whether using the
pre-computed ResStock/ComStock load-profile datasets can replace running
simulations.
Out: data sources (Q3), deep treatment of VPP (Q7), microgrid (Q8), and
grid tools (Q9) — cover them at comparison-table depth only.

## Sources to prioritize
Each tool's GitHub repository, documentation, and licence file; NREL and
LBNL technical reports.

## Done means
- A comparison table of all tools on the attributes above.
- Two or three candidate tool stacks for this programme, with trade-offs.
- A plain verdict on solo operability and on what must run in the cloud.
- Any tool on the list that fails the open-source test, named.
