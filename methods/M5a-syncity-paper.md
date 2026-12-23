# M5a — The "SynCity" paper: access and method

**Prompt:** direct task from the coordinator (no prompt file)
**Date:** 2026-12-23
**Check status:** unchecked
**Reading status: the paper was NOT read.** No full text could be opened. The
method below is a lead, not evidence.

## Answer

The citation is confirmed: Roth, J., Martin, A., Miller, C., Jain, R. K. (2020),
"SynCity: Using open data to create a synthetic city of hourly building energy
estimates by integrating data-driven and physics-based methods", *Applied Energy*
280, 115981, doi 10.1016/j.apenergy.2020.115981 [S1, S2].

Search listings point to three likely open routes, all on hosts this session
refuses. The best is an earlier conference paper by the same lead author, in the
National Science Foundation's public repository. It appears to describe nearly
the same method.

## Where the text is, and what to allow

| Priority | Document | URL | Host to allow | What is known |
|---|---|---|---|---|
| 1 | Roth, Bailey, Choudhary, Jain (2019), "Spatial and Temporal Modeling of Urban Building Energy Consumption Using Machine Learning and Open Data", *Computing in Civil Engineering 2019*, from p. 459 | https://par.nsf.gov/servlets/purl/10110688 | par.nsf.gov | Conference precursor, **not SynCity itself**. The search tool returned text from it, so it is probably open |
| 2 | SynCity, author upload | https://www.researchgate.net/publication/344586624 | www.researchgate.net | Listed as a PDF; one search summary calls it a preprint. Version unconfirmed; the site may block automated access |
| 3 | Roth's Stanford PhD thesis (2020), "Data-driven strategies towards grid-interactive and energy-efficient buildings" | https://purl.stanford.edu/db120nr1241 | purl.stanford.edu and stacks.stanford.edu | Supervised by Jain. That it contains SynCity as a chapter is my guess |
| 4 | SynCity, journal version | https://www.sciencedirect.com/science/article/abs/pii/S0306261920314306 | www.sciencedirect.com | Appears to need a subscription or purchase |

**Fastest fix:** the principal opens link 2 or 4 in a browser and adds the PDF
to the project. Link 1 can be downloaded the same way.

## How much was read

- **SynCity:** nothing opened, not even the abstract page.
- **Precursor and thesis:** nothing opened.
- **Opened:** open papers that cite SynCity. Three say something about its
  method, in one sentence or one table row each [S1, S3, S4].
- **Search summaries [L]:** text the search tool returned about the blocked
  pages. It may be wrong, and may mix the two papers. No page references can be
  given.

## The method, as far as it can be pieced together

Labels: **[S#]** = in a source I opened. **[L]** = search summary only.

**Inputs**
- Public annual energy for a subset of New York buildings [L].
- Building traits "including area, number of floors, etc." [S3].
- US Department of Energy (DOE) reference building models, run in EnergyPlus
  [S3, L].
- Citywide hourly electricity demand from the New York grid operator, NYISO [L].

**Step 1. Predict annual energy for every building.**
Train machine-learning models on buildings with published annual energy, then
apply the best to the rest [L]. Four were compared: lasso regression, random
forest, gradient boosting and support vector machines [S3]. Random forest did
best [L].

**Step 2. Give each building an hourly shape.**
1. Match each building to three DOE reference types [S1, L].
2. Set its hourly load to a weighted average of the three types' load curves,
   adjusted for weather and weekday effects [L]. In words: *building load in an
   hour = annual energy × the weighted mix of three hourly shapes, with
   adjustments.* This wording is my reconstruction, not the authors' equation.
3. Choose the parameters so the summed buildings match the citywide hourly
   curve [S1, L]. This is posed as a convex optimization: a problem with no false
   "best" answers for the solver to stop at [L].
4. Repeat on many random subsets of buildings (Monte Carlo) to get a set of
   parameters rather than one [L].

**Outputs:** synthetic hourly profiles for over one million New York buildings
[S4]. One summary says electricity, heating and cooling [L].

**Not known:** how the three types are chosen; whether weights are set per
building or per class; the weather adjustment; the subset size; how
non-building load is treated; and the study year.

## Reported accuracy (all [L], unverified)

| Measure | Value | Caution |
|---|---|---|
| Citywide hourly error, buildings used in fitting | 6.11% average (MAPE) | Attributed to SynCity |
| Citywide hourly error, other random subsets | 6.41% average (MAPE) | Attributed to SynCity |
| Annual model, random forest | 0.293 mean squared error on the log scale | Attributed to both papers |
| Citywide annual total | 56.8 against 53.6 million MWh, about 6% high | Unclear which paper |
| 2019 precursor, citywide hourly error | About 10% (MAPE) | Precursor only |

**What this appears to test (judgment).** The "out-of-sample" test seems to
change the *buildings* but keep the *same city curve*. If so, it shows the
parameters are stable. It does not show that any building's or neighborhood's
hourly load is right. The precursor's authors reportedly hoped to obtain hourly
profiles for a handful of buildings as future validation [L], which suggests
none had been used by then.

## Limits the authors reportedly state (all [L])

- A small subset of buildings is assumed to add up to the citywide shape.
- Profiles are scaled by *total* energy, not electricity, because of data
  limits. For us this matters: gas-heated buildings would get distorted
  electric load.
- Each building is assumed to be a linear mix of DOE reference models.

The full limitations section was not seen.

## Data: is there a Washington, DC equivalent?

DC facts are from this repository's findings and were not rechecked.

| SynCity input | DC equivalent | Verdict |
|---|---|---|
| Annual energy for some buildings | Benchmarking layer, with **monthly** electricity for about 2,600 buildings and gas for about 2,100 [Q3 Check] | Yes, and finer in time |
| Building traits | Assessor records: near-complete vintage and floor area; heating type for homes only [Q3 Check] | Yes |
| Reference load shapes | ResStock and ComStock, more varied than single reference models | Yes, better |
| **Citywide hourly load** | None found as public data | **No: the critical gap** |

Nearest substitutes for that last row:
- **PEPCO zone hourly load:** spans DC and Maryland, so a weak DC test [Q5].
- **Pepco class profiles:** published for 2017–2021 only as charts [Q10]. A
  "Rate Class/Load Profile" file is listed on Pepco's supplier page but could
  not be opened [Q5].
- **Feeder load:** Brattle received 2024 hourly data for 812 of 827 feeders and
  41 of 45 substations. It is not published [Q5 Check].
- **EIA-861M:** monthly totals by class. These fix energy, not hourly shape.

## What this means for our model

| # | Implication | Status |
|---|---|---|
| 1 | SynCity is a real precedent for our structure: estimate building energy, borrow simulated shapes, reconcile to a known total | Supported in outline [S1, S3, S4]; details unread |
| 2 | It is **not** a precedent for our reconciliation. It fits to *hourly* city load; we have only monthly totals. Its error figures must not be quoted as expected accuracy for DC | Largely supported [S1, S3, Q5]; hourly fitting is stated outright only in [L]. The rule is judgment |
| 3 | It strengthens the case for asking Pepco for hourly load. Even one citywide or class curve would allow a SynCity-style fit | Judgment |
| 4 | Matching a city curve does not validate neighborhoods. Many building mixes can give one total. M7 found the same with monthly totals: weight sets agreeing on all twelve months differed in winter peak by −16% to at least +43% | Judgment, supported by [M7] |
| 5 | Several donor shapes per building, not one, fits M7's advice to keep several donors | Consistent; the benefit is unproven |
| 6 | Fit on random subsets and report the spread. Cheap to copy, and useful for showing instability | Judgment |
| 7 | Scale electricity and gas separately. DC's data allows it | Supported by data [Q3 Check]; choice is judgment |

**No change to `synthesis/recommendation.md` is justified yet.** Two points in
the paper could alter design detail: how its weights are limited, and whether
it tested any single building.

`M5-method-statistical-and-data-driven.md` calls SynCity "the closest precedent
to the proposal". That should carry the qualifier in row 2.

## Code and licence

No SynCity code or data repository was found, so no licence can be stated. A
GitHub project named `prachit082/SynCity` is an unrelated grid-management app.
"SynCity" is also an unrelated urban energy toolkit by Keirstead and others
(2009); do not confuse the two. The Urban Informatics Lab's GitHub page could
not be opened, so absence is not proven.

## Log of attempts (2026-12-23)

"Refused" means this session's network settings block the host.

| Where | Result |
|---|---|
| arXiv search | Three title and topic queries and one author query showed no matching paper. The API host, export.arxiv.org, returned nothing |
| arXiv papers citing SynCity | Five opened (2106.13475, 2107.04023, 2111.00426, 2210.08103, 2311.08535). Citation only; no method detail |
| OSTI | Reachable. Title and DOI queries returned no records; a "SynCity" query returned papers that cite it, four of which opened |
| dspace.mit.edu | Search address returned 404 |
| escholarship.org | Returned an empty page (code 202) |
| discovery.ucl.ac.uk; eta-publications.lbl.gov | Browser check blocked the search (403) |
| Crossref, OpenAlex, Semantic Scholar, CORE, Unpaywall | Refused |
| par.nsf.gov | Refused, for both the search and the precursor PDF |
| purl.stanford.edu | Refused |
| researchgate.net; sciencedirect.com; doi.org; ideas.repec.org; risheejain.wixsite.com; nsf.gov | Refused |
| GitHub | Repository search found nothing relevant. Code search found one reference file (citation only). The lab's page was refused |
| Web search | About a dozen queries; source of the four routes above and of every [L] item |

## Gaps

- **The full text.** *Closes with:* any one of the four routes above; routes 2
  or 4 for SynCity itself.
- **Building-level hourly validation.** Unknown whether the paper did any.
- **Code.** *Closes with:* the paper's data statement, or an email to the
  authors from the principal.

## Sources

All accessed 2026-12-23. S1–S4 were opened and searched for passages about
SynCity, not read in full.

| # | Title | Author / organization | Type | Date | URL |
|---|---|---|---|---|---|
| S1 | Calibration of urban building energy model using smart meter data for district peak load prediction (p. 2, ref. 24) | Zhang, Sun, Li and others, Berkeley Lab | Peer-reviewed (accepted manuscript) | Jan 2026 | https://www.osti.gov/servlets/purl/3018884 |
| S2 | High-resolution synthetic residential energy use profiles for the United States (ref. 55; confirms citation and DOI) | arXiv 2210.08103 | arXiv copy | 2022 | https://arxiv.org/pdf/2210.08103 |
| S3 | High-resolution hourly surrogate modeling framework (review table, PDF p. 40, row 27) | Zhang, Plathottam, Reyna and others, NREL and Argonne | Peer-reviewed (accepted manuscript) | 2021 | https://www.osti.gov/servlets/purl/1820582 |
| S4 | A new database of building-space-specific internal loads and load schedules (PDF p. 3) | Ye, Faulkner, Jung and others, PNNL | Peer-reviewed (accepted manuscript) | c. 2024 | https://www.osti.gov/servlets/purl/2446579 |
| L | Search-tool summaries of the ScienceDirect, ResearchGate, par.nsf.gov, purl.stanford.edu, NSF award and RePEc pages | — | Lead only; **pages not opened** | — | URLs in the access table |

Repository files used: `synthesis/recommendation.md`; `findings/Q3.md`, `Q5.md`
and `Q10.md`, including Checks for Q3 and Q5; `methods/M5` and `M7`.
