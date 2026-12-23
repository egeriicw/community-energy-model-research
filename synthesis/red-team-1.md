# Red team 1: recommendation and specification

**Date:** 2026-12-23 · **Reviewer role:** skeptical senior partner, independent
**Reviewed:** `synthesis/recommendation.md` ("Rec"), `synthesis/model-specification.md` ("Spec"),
against `agenda/research-agenda.md` and findings Q1–Q13 with their Checks.
**Labels:** *New* = I computed or opened it for this review; nobody has checked it. See "New evidence".

## Overall verdict: not ready

The core choice survives: published load profiles, weighted locally, with measured
load replacing them where it exists. The documents are candid and I found no
Check-prohibited claim reused. But the client would be approving on four points
that are wrong, untested, or unstated:

- "City totals with confidence" is not earned.
- Version 1 electrifies homes only, about a quarter of DC's electricity, without saying so.
- An hourly check on public data is said not to exist. One does.
- "Bill impact" as specified will not survive a rate case.

These are fixable by rewriting and a few small tests, not by a new research round.

## The objections that matter most

### 1. "Report city totals with confidence" is not supported

*Rec, Recommendation; Rec §3 ("Public data can fix energy totals", marked Supported).*

- **It is circular.** The model is adjusted to the total it is then said to match
  (Spec §4 steps 7–8, §7 step 4). The two candidate totals differ by about 10%, and the 5% pass
  mark has no source [Q5 Check]. The step that produces the total has no written
  trial [Q13 Check]. That is Spec's own "weakest link".
- **The baseline year is wrong for today, and the client is not told.** The model
  calibrates to 2018. DC non-residential sales were 12% lower in 2024 than in 2018 and
  residential 6% lower, while residential customers rose 16% (*New*, EIA-861M). Spec §4 step 1
  limits the stock to 2018 buildings but never says how to get from there to
  today. No step adds later buildings or removes lost load.
- **The open conflict was framed with mismatched years.** Rec sets the 2018 library's 2.94 TWh
  against 2023 sales. EIA's 2018 figure is **2.59 TWh**, so the like-for-like
  excess is about 14%, not 24% (*New*). It is concentrated in the cold: January is 30% over,
  September and October about level.
- **Gas is never calibrated.** Spec §7 has no gas test, control total, or pass mark,
  though gas in scope is what electrification converts. Library residential gas is
  about **29% below** EIA's 2018 figure (*New*). Low gas with high winter electricity
  suggests the library may hold too much electric heating for DC (my inference).
  That bears directly on every heat-pump result.

**Resolves it:** drop "with confidence"; say "city energy is fitted to published sales, not
independently confirmed". Add gas totals and a gas pass mark. Add a step from 2018 to a
current base year. Restate the open item with 2018 figures and test the heating-fuel mix.

### 2. Version 1 leaves out most of the load, and the documents do not say so

*Rec §5, Decision 4; Spec §9.*

- **Commercial.** Version 1's electrification is a home heat pump and a home water heater.
  Every option in Decision 4 is residential. Homes are about 23% of DC's 2018 sales, and
  Brattle puts commercial near 80% of demand [Q2 Check]. ComStock publishes heat-pump
  rooftop units, heat-pump boilers, and packages [Q6 §1–2; *New*: release 2025.3 list], so this is a
  choice, not a data limit. It is called "city planning".
- **Institutional.** Universities, laboratories, and worship are absent from the library
  [Q3, Q4]. Spec §4 step 6 models campuses from benchmarking, but §9 puts
  campuses in version 4. The error table in Spec §8 also drops hospital (+44%/+50%) and
  outpatient (+45%/+12%), which Q5 and its Check report. Those are the institutional rows.
- **Multifamily.** 54% of modelled DC homes are in buildings of five or more units [Q3 Check]. For them the
  heat pump covers 49%, OCHRE lacks central systems, common-area load is in neither
  library, and the flexibility method is open (Spec §12 items 10–11). Spread across the
  files, this never appears as one plain statement: *multifamily is the weakest sector*.
- **The residual has no hours.** `residual` holds kWh by class and period only. Modules
  6–10 read `adjusted_load`, which excludes it. So city hourly load, peaks, and emissions
  omit unexplained load: 19–27% of 2018 non-residential sales on raw library totals, depending on
  ComStock release (*New*).
- **The sample rule covers homes only.** Decision 3 sets no rule for commercial peaks, the
  larger part of the load.

**Resolves it:** a coverage table of four sectors by four uses by version, with "not covered" where
true. Add commercial heat-pump states to version 1, or rename it "residential electrification screen".
Give the residual an hourly shape rule and an area key. Restore the dropped rows.

### 3. The bill-impact use would fail cross-examination, and parts were dropped silently

*Rec §4–5; Spec R12–R15, §7–8.*

The tariff arithmetic is strong. The customers fed into it are not. Opposing counsel would ask:

1. *Whose bills are these?* Simulated homes, borrowed partly from other states.
2. *What shows the spread is right?* Nothing. Spec §7 says who wins and loses cannot be
   validated, yet Spec §1 offers "how are bill changes spread within a rate class?"
3. *Did you adjust the loads?* Yes, by monthly factors applied across a class. These move
   customers across the 400 kWh block for reasons unrelated to them.
4. *Why ignore the utility's own numbers?* Q10 says to fit weights to filed class kWh, kW, customers, and
   the 400 kWh split. **Spec omits all of this.** Its load-factor test has no pass mark.
5. *Who can explain the code?* One person, with AI-written modules.

Also missing without explanation, though Q10 raised each: cost-shift tests (including
the Bill Alignment Test), RAD discount status, supplier versus default supply (suppliers serve 83% of
non-residential energy [Q10 Check]), utility allowances for affordable housing, and
recomputing REopt bills in PySAM. The agenda's Q10 asks for cost-shift tests by name.
There is also no method for turning a ComStock *building* into billed *customers*.

**Resolves it:** split the use in two. (a) *Filing-grade:* recompute the filed usage ladder and class
revenue under alternative rates. This needs no building model and could come first.
(b) *Illustrative:* modelled distributions, never sole evidence. Add the Q10 constraints,
RAD and supplier fields, and a named expert reviewer. List what is excluded and why.

### 4. "The only route found to a local hourly check" is wrong

*Rec, data request 1; Spec §7.*

Q10 found that Pepco's Exhibit E-12 publishes hourly class load as charts, for six classes,
including 2018 for homes. Rec asks Pepco for the numbers (request 3) but neither
document uses the charts. I read one page of them (*New*):

| Residential, 2018 | Pepco chart (read by eye) | Raw library | Difference |
|---|---|---|---|
| Winter class peak | about 550 MW | 829 MW | about +50% |
| Summer class peak | about 560 MW | 713 MW | about +27% |
| Winter peak, equal energy | – | – | about +12% |
| Summer peak, equal energy | – | – | about +2% |

Pepco's class probably excludes master-metered apartments, so the first two rows overstate the
gap. The last two are fairer, and useful: **shape looks tolerable, level does not.**
Neighboring Exhibit E-11 tabulates the hours when feeders reach 95% of their annual peak, by month,
for 2019 and 2020. No finding mentions it. It is a public test of peak timing.

**Resolves it:** digitize E-12 (four classes for 2018, two from 2019) and use E-11 as Case A tests.
Correct the sentence to "the only route found to a *neighborhood* hourly check".

### 5. The central step has no stop rule, and alternatives were not fairly beaten

*Spec modules 3–4, §9; Rec §1, Decision 1.*

- Version 1 exits when the total is "settled", the residual "explained", and
  sample counts printed. **Nothing requires matching to work.** It can fail and still pass.
- The step is not codable as written: no vintage or area bands, no rule for "too few", no
  numeric limit on weights or scale factors, no solver, no pass rule for "every set
  that passes". It does not say whether factors fitted to the baseline also apply to
  heat-pump states. That choice changes the size of every electrification result.
- The one-model claim is thinner than it sounds. In Case B, grid uses measured load. The
  microgrid site uses its own meter. VPP starts from published flexibility runs. Bills use
  modelled homes. What is shared is a *library*, not one adjusted load.

**Resolves it:** test matching first, on E-12 and held-back benchmarked buildings, with a written fail
condition and a fallback. Then present the alternatives below openly.

## The strongest case for the alternatives

| Alternative | Best case for it | Does the synthesis beat it? |
|---|---|---|
| **A. Measured load plus change, as primary** | The only method used on nearly every Pepco DC feeder [Q1 Check]. Starts from truth. Skips the weakest link. Modules 1–3 become "much thinner" [Q13]. E-12 class curves give a city-level version without waiting for Pepco | **Not for grid and city hourly planning.** Rec treats it as an upgrade that arrives later; it should be primary there now, using E-12. **Yes for bills, targeting, and equity**, which it cannot show. Brattle reports no model-versus-meter error, so its accuracy is also unproven |
| **B. Statistical model on DC's monthly benchmarking** | Real monthly energy for about 2,600 large buildings; the 2024 records equal about 46% of DC sales [Q3 Check]. Far better evidence on commercial level than a library with 5–56% shape errors. DC precedents: Clean Energy DC and the BEPS analysis [Q12]. Cheap for one person | **Partly.** It gives no hourly shape and cannot see unbuilt measures, so it cannot be the whole model. But Rec never considers it, and Spec demotes it to an intensity check. For large commercial and institutional buildings it should set the *level*, with the library giving shape and change |
| **C. Four small tools, not one model** | No precedent for one model serving four uses [Q1, Q12 Checks]. Filed-ladder bills, a REopt study on a metered site, and a VPP screen need no city model. Each can be defended alone; one error does not spread to all [Q13]. Value arrives earlier | **Not beaten, and not discussed.** The case for sharing is consistency, which Q12's Check calls untested. A fair answer: share the library, stock, and tariff tables, but let each use stand and ship alone |

**My view:** recommend a *shared library with four separable tools*: measured load as the base wherever
any curve exists, benchmarking setting commercial energy, and profiles supplying
shape and change. That is a reframing of the design, not a replacement.

## Can one consultant with AI agents do it?

**Build a screening tool: plausible, unproven.** Defend it in a contested filing alone: no.

- **Fails first:** modules 1 and 3. Only 57% of commercial records join on exact text [Q3 Check], and
  matching has no algorithm. Trouble would look like a residual that will not
  explain itself, not like a crash.
- **Fails quietly:** large scale factors hiding a wrong fuel mix. AI-written tests will pass.
- **Untested tools:** REopt.jl, URBANopt, and BuildStockBatch have not been run [Q2, Q8 Checks].
- **Effort:** versions 0–4 sum to 62–108 asserted days, set before tables and gas were added. Rec
  gives the client neither the total nor a decision about it.

**Would neighborhood results mislead a community?** As written, yes, at the margin. Three risks:

- A range at 100 unique samples shows only *sampling* error (±28%). Readers will take it as the full error.
- That test drew from the whole DC mix at equal weight. Uneven weights leave fewer *effective* samples, and borrowed
  Maryland homes raise the count without raising relevance.
- "Not locally validated" is a label, not a warning. Say: "Do not use this to decide whether your
  street's equipment is adequate."

**Default I would use:** annual change only for neighborhoods, with no kW, until matching passes a test.

## All problems

Severity: **R** = changes the recommendation; **S** = changes the specification; **m** = minor.

| # | Location | Problem | Sev. |
|---|---|---|---|
| 1 | Rec, Recommendation; §3 | "City totals with confidence" rests on a fit to a disputed total [Q5 Check] | R |
| 2 | Rec §5, Dec. 4; Spec §9 v1 | Residential-only electrification presented as city planning | R |
| 3 | Rec request 1 | "Only route found to a local hourly check" ignores E-12 [Q10] | R |
| 4 | Rec §4–5; Spec §1 | Bill distribution offered as a use although its spread cannot be validated | R |
| 5 | Rec §1, Dec. 1 | Benchmarking-led and separate-tools options never weighed | R |
| 6 | Rec, whole | Silent on transferability. The agenda asks for a method for any US community. City-level sales come free in DC because DC reports as a state; elsewhere they do not | R |
| 7 | Rec, Decisions | No decision on base year, build effort, which use comes first, or paying outside reviewers | R |
| 8 | Spec §7 | No gas control total, test, or pass mark; EIA publishes monthly DC gas | S |
| 9 | Spec §4 step 1 | No path from 2018 stock and load to today; new construction, a main driver [Q6 Check], has no table or step | S |
| 10 | Spec §5 `residual` | No hourly shape or use in modules 6–10; R6 omits V and M | S |
| 11 | Spec §4 steps 2–8 | Not codable: no bands, limits, solver, or acceptance rule | S |
| 12 | Spec §4 step 7 | Does not say whether scale factors carry into upgrade states | S |
| 13 | Spec §9 v1 | No fail condition for matching | S |
| 14 | Spec §7–8 | Q10's filed class kWh, kW, customers, and 400 kWh split omitted as constraints | S |
| 15 | Spec §3, §5 | Cost-shift tests, RAD status, supplier status, utility allowances missing without explanation [Q10] | S |
| 16 | Spec module 9 | No method for turning buildings into billed customers; `account_group` has only "estimated accounts" | S |
| 17 | Spec §4 step 6 vs §9 v4 | Campuses modelled from the start, and also deferred to version 4 | S |
| 18 | Spec §4 rules vs Case B, R8 | "Modules 6–10 all read the same adjusted load", but Case B gives grid and VPP a different base from bills | S |
| 19 | Spec §7 test 1 vs §12 item 19 | Test fixes 1,680 models and 6.86 TWh (ComStock 2026.1) while the release is undecided. 2025.3 gives about 6.16 TWh (*New*) | S |
| 20 | Spec §1, module 8 | City microgrid ranking has no criteria, inputs, or method | S |
| 21 | Spec §5–6 | Solar and vehicle overlays have tables but no source or tool; Q6 and Q12 name candidates | S |
| 22 | Spec §8 sample rule | No rule for uneven weights or borrowed homes; Q4's test used equal-weight draws | S |
| 23 | Spec §8 error table | Hospital, outpatient, warehouse, and quick-service rows dropped without a note [Q5 and Check] | S |
| 24 | Spec §9 v3 | "A total bill matches a filed case" needs the 2022–2023 supply and rider rates [Q10 Check]; not listed as an input | S |
| 25 | Spec §1 | "Program design and targeting" is in the agenda's purpose; no output serves it | S |
| 26 | Spec R1, §6 | ResStock 2026 files are arriving in the data lake [Q2 Gaps]; neither file tells the client | m |
| 27 | Rec "no single-building predictions" vs microgrid | A one-meter site *is* a single building. State the exception: metered sites only | m |
| 28 | Spec §3 | "Supported" covers both evidence and good practice (R5, R18, R22). Of 23 requirements, few have a numeric test | m |
| 29 | Rec, conflict paragraph | 2018 library set against 2023 sales; EIA's 2018 value was in the file Q5's Check opened | m |
| 30 | Rec, PSC workbook section | Accurate and well limited, but a side matter. Move to an appendix | m |

**Requirements test.** R2, R13, R17, and R22 are testable as written. R4, R6, R7, R11, and R16 need a number
or a defined output. R23 is honestly open.

**Figures.** I compared shared figures across the two files and the Checks. They agree, apart from
items 19 and 29.

## Are the decisions the right ones?

| Decision | Assessment |
|---|---|
| 1. Base load | Right question, options too narrow. Add benchmarking-led and separate tools. Default (c) is sound for grid once E-12 is used |
| 2. Control total | Right default. The 2018 comparison strengthens it. Add gas and base year, which matter more |
| 3. Minimum sample | Fair and labelled, but it governs homes only. The 100-sample floor is generous to the model |
| 4. Version 1 case | Framed too narrowly. The real choice is whether commercial is in |
| 5. Test sites | Good. Separating neighborhood from microgrid site is right |
| *Missing* | Which use comes first; effort and budget; base year; external power engineer and rate expert; whether to build one model or four tools |

## What is strong and should not change

- Honest labels: "What we do not know", the overturned-findings table, and "No supported limit".
- Vintage in matching; unique samples rather than homes; no single-home scaling [Q4 Check].
- Filtering upgrades on metadata, and the unchanged-home trap [Q13 Check].
- One code path for Cases A and B, and the exact Pepco request, sent now.
- Dated tariffs, the filed-bill test to the cent, and R14's block on partial bills.
- `min_resil_time_steps`, the one-node warning, and the single-meter test [Q8 Check].
- Solar capacity never used as load headroom [Q9 Check].
- Reference values the coding agents cannot edit, and fresh reviewers.
- The drop order, and refusing the PSC workbook as a test.

## Questions the client will ask that the documents cannot answer

1. What can I show a client after version 1, and for which buildings?
2. How wrong could a neighborhood number be, all errors included?
3. How long until I can use it in a proceeding, and what will it cost?
4. Why build this instead of extending Brattle's method or DOEE's Roadmap model?
5. What if Pepco says no? Which uses still stand?
6. If matching fails, what do I have left?
7. Does this work in a city without monthly building data? What changes?
8. What does it say about a university, a hospital, or a large apartment building?
9. Does the model describe 2018 or today?
10. Who would testify to it?

## New evidence (mine, unchecked)

Accessed 2026-12-23. Treat as leads until a second reviewer reruns them.

| Item | Source and method | Result | Limits |
|---|---|---|---|
| DC sales | [EIA-861M file](https://www.eia.gov/electricity/data/eia861m/xls/sales_revenue.xlsx), sheet Monthly-States | 2018: residential 2.592 TWh, commercial plus industrial 8.429, transport 0.337. 2024: 2.446, 7.381, 0.316 | Not weather-adjusted |
| Library electricity by month | ResStock 2025.1 and ComStock 2025.3, baseline DC state aggregates, summed | Residential 2.943 TWh, 1.14 × EIA (January 1.30, September and October 0.99). Commercial 6.158 TWh, 0.73 × EIA | Library weights, not local matching. 2026.1 commercial is 6.86 TWh [Q2] |
| Library gas | Same files, against EIA DC gas series [N3010DC2](https://www.eia.gov/dnav/ng/hist_xls/N3010DC2m.xls) and [N3020DC2](https://www.eia.gov/dnav/ng/hist_xls/N3020DC2m.xls), at 1.036 MMBtu per thousand cubic feet | Residential 0.71 × EIA; commercial 0.35 × EIA | Commercial sales include uncovered types and perhaps central plants. Billing months lag use |
| Class hourly load | [Pepco Exhibits E-11 and E-12](https://edocket.dcpsc.org/apis/api/Filing/download?attachId=209145&guidFileName=5d3b6ca4-24f2-40c2-8eb6-41198d444ccf.pdf), PDF pp. 977–985 | Objection 4 | Read by eye from one chart page. I assumed June–October summer, as in the tariff. Class membership not confirmed |

The scripts are in temporary storage (`/tmp/claude-0/s/105343616819/scratchpad/chk.py` and `cls.py`) and
must be copied into `analysis/` to be kept.
