# Q9 — Mapping buildings to the grid

**Status:** done (checked: passed with corrections)
**Priority:** second round
**Agent:** researcher
**Output:** `findings/Q9.md`
**Read first:** `prompts/_common.md`

## Question
How are building loads mapped to feeders and substations, and what can be
done with public hosting-capacity and feeder data alone?

## Why it matters
Grid-impact, VPP, and microgrid uses all need loads located on the network;
utility network models are not public.

## Working hypothesis
Public hosting-capacity maps give feeder routes and headroom but not
customer-to-feeder connectivity; buildings can be assigned to feeders only
approximately (by proximity), enough for feeder-level load screening but
not for power-flow study, unless a synthetic network is built.

## Scope
In: what US utility hosting-capacity maps publish; methods for assigning
buildings to feeders without utility connectivity data; synthetic
distribution network generation (NREL SMART-DS, URBANopt RNM, DiTTo);
open power-flow tools (OpenDSS, GridLAB-D, pandapower) and what data they
need; accuracy evidence for these approximations. DC test case: what
Pepco's DC hosting-capacity map and related filings publish (feeder
geometry, voltage, load, capacity), and download or licence terms.
Out: VPP dispatch (Q7); microgrid sizing (Q8).

## Sources to prioritize
Pepco hosting-capacity map and documentation; NREL SMART-DS and URBANopt
documentation; IREC and NREL reviews of hosting-capacity maps.

## Done means
- An inventory of what Pepco DC publishes, with links.
- A comparison of building-to-feeder mapping methods and their error.
- A recommendation on how far the model should go (feeder-level
  aggregation vs synthetic network vs none), and what it would take.
