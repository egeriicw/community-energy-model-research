# Q13 — Architecture and upkeep

**Status:** approved 2026-12-23 (runs after Q1–Q12 are checked)
**Priority:** last — runs after Q1–Q12 findings are checked
**Agent:** researcher
**Output:** `findings/Q13.md`
**Read first:** `prompts/_common.md`, then every `findings/Q*.md` whose
check status is `passed`

## Question
What architecture, data model, and upkeep does a working model need so that
one person with AI agents can build, run, and update it?

## Why it matters
Turns the findings into the skeleton of the specification.

## Working hypothesis
A modular pipeline (stock database → archetype assignment → load
simulation or lookup → calibration → scenario layer → use-case modules for
grid, VPP, microgrid, bills, and emissions), built on open file formats
and reproducible workflows, is buildable solo if simulation is replaced or
supplemented by pre-computed load-profile datasets wherever accuracy allows.

## Scope
In: reference architectures from existing open platforms (URBANopt,
ResStock/BuildStockBatch, CEA, SEED); data standards and schemas (GeoJSON,
CityGML/CityJSON, BuildingSync, HPXML, OpenStudio workflow, Parquet);
compute patterns (laptop sample runs vs cloud batch) and indicative cost;
version control, testing, and documentation practices for model
transparency in regulatory settings; update cycle and what triggers it;
where AI agents reduce effort and where they add risk.
Out: restating Q1–Q12; cite them by ID.

## Sources to prioritize
The checked findings in this repo; platform architecture documentation.

## Done means
- A proposed module diagram (as a list or table) with inputs, outputs,
  and candidate tool for each module.
- A data model outline: core tables and identifiers.
- Compute and effort estimates, labelled as estimates with their basis.
- A build sequence: the smallest useful version first, then extensions.
- The risks of a solo build, and what to drop first if effort runs out.
