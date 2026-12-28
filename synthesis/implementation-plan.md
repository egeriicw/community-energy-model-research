# Implementation plan: a new repository, core model first, microgrid second

**Status:** proposed 2026-12-28; awaiting the principal's approval. No code
written. Builds from `synthesis/model-specification.md`, which has 18 review
corrections outstanding (`synthesis/review-5.md`).

## 1. The repository

- **New, separate from this research repository.** Working name
  `community-energy-model`. Recommended private: the model reads restricted
  data, and this research repository is public.
- This research repository stays the evidence base. The new one cites it by
  file and commit; it copies in only the checked public tables it reads.

```
community-energy-model/
  pyproject.toml, uv.lock        pinned environment
  Snakefile                      the pipeline: what builds what
  CLAUDE.md                      rules for agents (protected paths, data zones)
  spec/                          the specification, frozen per version
  reference/                     reference values and lock table (agents may not edit)
  src/cem/
    registry/                    sources: snapshot, checksum, licence, class
    schema/                      the shared tables, with unit and flag checks
    tariff/                      rate schedules and the bill engine
    curves/                      class-curve cleaning, weather, solar add-back
    stock/                       parcels, buildings, unit counts
    measured/                    benchmarking fits, size regression
    scenario/                    heat pump calculation, equipment shares
    emissions/, targeting/
    microgrid/                   phase 2
    report/                      results with ranges and labels
  tests/                         unit tests and the acceptance gates
  data/public/                   checked public tables (in git)
  data/restricted/               never in git; local or private store
  data/results/                  run outputs, by run_id
  reports/                       Quarto
```

## 2. Stack

Python 3.12; Parquet files queried with DuckDB (spatial extension), GeoPandas
as backup; SciPy and scikit-learn; Snakemake; pytest and pandera; PySAM
(`nlr-pysam` 8.0.0); Quarto; uv; GitHub Actions. Phase 2 adds Julia with
REopt.jl 1.1.0 and the HiGHS solver, called from Python through a thin
wrapper. PostGIS is added only when finished tables must be served to other
people or to a map.

## 3. Phase 1: the core

| Step | Contents | Exit |
|---|---|---|
| 0. Foundation | Apply the 18 corrections to the specification; freeze it in `spec/`; repository, environment, automation, table definitions, protected paths | An empty pipeline runs end to end in a clean environment |
| v0. Filed-bill tool | Registry; tariff engine (two independent transcriptions); locked test sets drawn; class-curve cleaning | Filed bills reproduced to the cent; arithmetic gate G9. **Principal reviews** |
| v1A. Lite model | Stock and unit counts; measured layer; size regression; gas and district heat; calculated heat pump; emissions; large-building targeting; substation layer (once the specification places it) | Gates G1–G3, G7, G7c, G9. **Principal reviews: is the full model (1B) needed?** |

## 4. Phase 2: microgrid

The microgrid tool's base load is the site's own meter or bills, not the
building model. So it depends on the core in two separate ways:

| Part | Needs from the core | Contents |
|---|---|---|
| **2a. One-site tool** | v0 only: registry, tariff engine, weather | Legal and grid gate checklist (one customer and one meter; network or radial feeder); load from metered hourly data, or monthly bills with a library shape (screening only); critical load by tier; sizing in REopt.jl with forced survival; survival test from all 8,760 starting hours; bills recomputed in PySAM; report at 24, 72 and 96 hours with a generator-only case |
| **2b. City list** | v1A: stock, measured layer | Screen every building: one customer, one meter, monthly energy known; tier A, B, C by critical need and roof solar |

**Exit tests (specification 7.3):** no battery, no solar and no generator
gives zero survival; energy balances each hour within 0.1%; default pass
mark of critical load served for 72 hours from at least 95% of starting
hours in each season. Results stay labelled "one weather year" until a
multi-year sunlight source is registered. The tool stops at early
feasibility: a licensed engineer takes over.

**Known risks:** REopt.jl is untried in this programme (a first task is a
one-day trial on a published example); it treats a site as one point, which
is optimistic; no DC site's metered hourly data is in hand.

## 5. Agent team

All agents on Opus, one or two at a time. The director assigns, reviews and
reports to the principal.

| Role | Does | Control |
|---|---|---|
| Test author | Writes each module's tests and reference values from the specification, before the code | Sees the specification only |
| Builder | Writes one module to pass those tests | Cannot edit `tests/`, `reference/` or `spec/` |
| Tariff transcribers (two) | Enter the tariff independently | Differences resolved against the tariff sheet |
| Reviewer | Fresh agent reads each finished module | Sees the code, not the builder's reasoning |
| Gate runner | Runs acceptance gates on locked data, reports pass or fail | One run per gate; no tuning after |
| Microgrid builder (phase 2) | REopt.jl wrapper, survival test, site report | Same controls; trial on a published example first |

## 6. Order and effort

Foundation → v0 → **review** → v1A → **review** → 2a → 2b. The one-site
microgrid tool (2a) could start straight after v0 if a site is waiting.

The specification's estimates, asserted and able to double: v0 8–15 of the
principal's days; v1A 10–15. It gives no separate figure for the microgrid
tool, which sits inside its 27–45 days for all of version 2.

## 7. Decisions for the principal

1. Repository name, and private or public.
2. Scope approved now: foundation, v0, v1A, then microgrid 2a and 2b.
3. Whether a real site is in view for 2a, and whether its metered data can
   be had.
