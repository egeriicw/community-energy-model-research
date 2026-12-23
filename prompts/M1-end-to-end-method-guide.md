# M1 — End-to-end method guide

**Status:** done (checked: passed with corrections)
**Agent:** researcher
**Output:** `methods/M1-end-to-end-method-guide.md`
**Read first:** `prompts/_common.md`, `prompts/_methods-common.md`

## Question
How is a building stock analysis and community energy model built from
start to finish, step by step?

## Why it matters
Gives the principal the whole chain in one place, so each later choice can
be seen in context.

## Working hypothesis
The chain has about nine steps — scope and questions; building inventory;
characterization and gap-filling; segmentation into types; load generation
(simulated, borrowed, or measured); aggregation and weighting; calibration
and validation; scenarios; outputs and uncertainty — and most error enters
at characterization and at load generation, not in the arithmetic after.

## Scope
In: every step from a blank page to a validated baseline and a scenario
run, at neighborhood and city scale, for all four sectors; the decisions
at each step and their alternatives; the order steps are done in practice
and where practitioners iterate; quality checks at each step; how
uncertainty is carried through and reported.
Out: detailed mechanics of each approach family (M4–M7) and each use
(M8–M11); point to them.

## Sources to prioritize
Method guidance and handbooks: NREL ResStock and ComStock methodology
reports; URBANopt and CityBES documentation; IEA EBC Annex 70 and UBEM
review papers with workflow sections (Reinhart & Cerezo Davila; Hong et
al.; Ang et al.; Johari et al.); city guidance from USDN, C40, Architecture
2030, IMT, and New Buildings Institute on building stock analysis;
consultancy method appendices.

## Done means
- A numbered procedure with, for each step: inputs, operation, outputs,
  decision and alternatives, checks, typical effort.
- A one-page flow from raw data to results.
- A table of where error enters and what evidence sizes it.
- A worked miniature: one small invented neighborhood (about 20 buildings)
  taken through every step with numbers, labelled illustrative.
