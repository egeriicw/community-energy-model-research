# Q4 — Archetypes and segmentation

**Status:** done (checked: passed with corrections)
**Priority:** second round
**Agent:** researcher
**Output:** `findings/Q4.md`
**Read first:** `prompts/_common.md`

## Question
How are building archetypes or segments defined and assigned to real
buildings, and how many are needed at neighborhood versus city scale?

## Why it matters
Sets how the specification turns a building list into simulated loads.

## Working hypothesis
Probabilistic sampling of characteristics (the ResStock/ComStock method)
is sound at city scale but unreliable at neighborhood scale, where
individual buildings must be matched to archetypes using local data.

## Scope
In: deterministic archetypes vs probabilistic sampling vs building-by-
building models; classification variables by sector; methods for assigning
archetypes to parcels; evidence on how archetype count and sample size
affect error at different spatial scales; treatment of multifamily and
institutional buildings, which fit archetypes worst.
Out: data sources themselves (Q3); calibration (Q5).

## Sources to prioritize
ResStock and ComStock methodology documentation; DOE prototype and
reference buildings; UBEM archetype literature (for example Cerezo Davila,
Sokol, Reinhart; TABULA/EPISCOPE for method only).

## Done means
- A comparison of the assignment methods, with evidence on error by scale.
- A recommended method for neighborhood and for city scale, and how the two
  stay consistent in one model.
- Guidance on archetype counts or sample sizes, with sources.
