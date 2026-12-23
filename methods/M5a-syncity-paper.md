# M5a — The "SynCity" paper: access and method

**Prompt:** direct task from the coordinator (no prompt file)
**Date:** 2026-12-23 (rewritten the same day from the full text)
**Check status:** passed with corrections
**Reading status: read in full.** The version read is the published journal
article [S1], in its final typeset form with journal page numbers. The
National Science Foundation (NSF) repository hosts it free and labels it
"accepted manuscript". Also read: Chapter 7 and Appendix E of Roth's thesis
[S2], a near-identical earlier text that includes the journal's supplementary
tables, and the 2019 conference precursor [S3]. The journal's own supplementary
file was not opened.

## Answer

Roth, Martin, Miller and Jain (2020) estimate annual energy for every New York
building from a benchmarked subset. They then give each building class a mix of
simulated hourly shapes, chosen so the sum matches the city's hourly electricity
curve.

It is a real precedent for our structure, and its authors name Washington, DC
as a candidate next city (§7, p. 15). It is weak evidence of accuracy. The fit used
**only the first 1,000 hours of the year**, and **no building's hourly load was
ever checked** (§4.2.2, p. 9; §7, p. 14).

**Terms.** The article is Elsevier copyright: cite it, do not repost it. The thesis
is CC BY-NC 3.0, so non-commercial use only. Links are under Sources.

Page numbers below refer to [S1] unless marked.

## The method, step by step

**Step 1. Annual energy for every building** (§3.1, §4.1, §5.1)

1. Take 2016 energy data for about 15,000 benchmarked buildings. The law then
   covered buildings over 50,000 sq ft (p. 4).
2. Use total site energy, not electricity, because the electricity field had more
   gaps and errors (p. 4). Remove outliers beyond four times the
   interquartile range, and intensities below one (pp. 4–5).
3. Join city tax-lot records to give 38 building features (p. 5).
4. Train four model types on the log of annual energy: lasso regression, random
   forest, gradient boosting and support vector machine (p. 6).
5. Random forest was best. Apply it to all one million buildings (pp. 9–10).
   Year built, area, assessed price per square foot and number of floors mattered
   most (p. 10).

**Step 2. Hourly shape for every building** (§4.2, pp. 8–9)

1. Take 19 hourly shapes: 16 commercial and 2 residential US Department of
   Energy (DOE) reference buildings, plus a flat "datacenter" shape the authors
   added (p. 6).
2. Assign three shapes **by hand** to each of 25 building classes. One- and
   two-family homes and both apartment classes all get the same three: midrise
   apartment, average home and high-use home ([S2] Table E.1, p. 204).
3. Set each class's hourly shape (Eq. 5c). In words: *hourly shape = weight 1 ×
   shape 1 + weight 2 × shape 2 + weight 3 × shape 3 + a temperature term + a
   cooling-degree term (degrees above 65°F) + a business-day term.* The three
   weights lie between 0 and 1 and sum to 1 (Eqs. 5f, 5g). Each shape sums to 1
   over the year (Eq. 5d).
4. Shift each building's shape by a random few hours (standard deviation 1.5, if
   the paper's notation gives standard deviation) to mimic different schedules
   (p. 8).
5. Add up the buildings (Eq. 5b): *city shape = sum of each building's shape ×
   its share of annual energy.*
6. Choose the 150 parameters (6 × 25 classes) that minimize the squared gap to
   the normalized citywide curve (Eq. 5a). The problem is convex, so the
   solver cannot stop at a false best answer (p. 9).
7. Use 1,000 buildings, sampled in proportion to class, because a million
   was too many to compute. Repeat 500 times with new samples (p. 9).
8. As a test, let each building take its parameters from any one of the 500 runs,
   using a search method called particle swarm. It barely helped, and the
   authors say it is not needed (p. 12).

**Output:** hourly electricity, gas, heating and cooling for any building. The
Chrysler Building example (Fig. 11) is not compared with a meter.

## Data used, and the DC equivalents

DC facts come from this repository's findings and were not rechecked.

| SynCity input (all 2016, New York) | DC equivalent | Verdict |
|---|---|---|
| Annual energy, about 15,000 buildings | Benchmarking: **monthly** electricity for about 2,600 buildings, gas for about 2,100 [Q3 Check] | Yes. Fewer buildings, finer in time, fuels separate |
| Tax-lot records, 1 million buildings | Assessor records, near-complete vintage and floor area [Q3 Check] | Yes |
| 19 simulated shapes, typical-year weather | ResStock and ComStock | Yes, far more varied |
| Hourly weather | Public weather records | Yes (not checked) |
| **Hourly electricity for the city**, grid-operator Zone J | Pepco's supplier site: hourly DC load as residential, small and large, from 1 March 2020 [Q5a, unchecked] | **Yes, and better: three curves, not one** |

The last row reverses the earlier version of this file. Q5a's cautions carry
over. Pepco does not define its classes, "residential" may include
master-metered apartments, the data is probably net of rooftop solar, and reuse
terms are unread.

## Accuracy, and how it was tested

| Test | Result | What it shows |
|---|---|---|
| Annual energy, individual buildings left out of training | Mean squared error 0.293 on the log scale (Table 2, p. 10) | Typical miss is a factor of about 1.7 (note 1) |
| City hourly shape, the 1,000 hours fitted | 6.11% average error (MAPE); range 4.57–9.30% over 500 runs (p. 12) | Fit, not prediction |
| City hourly shape, **a different 1,000 hours held out** | 6.41%; 6.32% with particle swarm (Fig. 10, p. 14) | A real held-out test in time, on the same city curve |
| Annual city electricity, **precursor only** | 56.8 against 53.6 million MWh, 5.9% high ([S3] p. 466) | Not repeated in the journal paper |
| City hourly shape, **precursor only** | About 10% ([S3] p. 459) | Different fitting method |
| Any building's hourly load | **Not tested**: data "could not be obtained" (p. 14) | Unknown |
| Any neighborhood, class or peak | None reported | Unknown |

*Note 1.* The authors read the error as e^0.293, or about 1.34 times (pp. 9–10).
Mean squared error must be square-rooted first: e^√0.293 ≈ 1.72. This is my
calculation.

**Cautions the headline figures hide (my judgment, from the text)**

- **Winter only.** The first 1,000 hours run from 1 January to about 11
  February. The cooling term is then almost always zero, so its size can hardly
  be learned. The paper does not say which hours were held out or whether they
  include summer. Nothing shows the summer peak is right.
- **Shape only.** Both curves are normalized, so the 6% says nothing about the
  level of load.
- **No simple benchmark.** The paper does not say how a basic
  weather-and-weekday model would score. City load is smooth, so 6% may not be
  hard to reach.
- **Stable is not correct.** The authors say classes holding over 95% of
  buildings get the same weights in every run (p. 11). Their own chart is less
  firm. For one-family homes one shape takes full weight in roughly 60% of
  runs, and for elevator apartments in roughly 30% ([S2] Table E.3, p. 206; my
  reading of the chart).
- **Odd matches.** Condominiums came out as "small hotel", not apartment (p. 11).
- **Large-building training data.** Step 1 learned from buildings over
  50,000 sq ft and was applied to every small home. The paper does not test that
  leap.

## Limits the authors state (§7, pp. 14–15)

1. A small sample of buildings is assumed to add up to the city's shape.
2. Shapes are scaled by total energy, not electricity, for lack of data.
3. Each building is a linear mix of three reference buildings.
4. Every building in a class has the same shape.
5. Neighborhood effects are ignored; the model finds a city average.
   (Not in the thesis version.)
6. Building-level hourly results are not validated. Interval data for a few
   buildings would help.

The paper also does not discuss load that is not in buildings, such as
subways and street lighting, although the city curve would include it.

## What this means for our model

| # | Implication | Status |
|---|---|---|
| 1 | SynCity supports our outline: estimate energy, borrow simulated shapes, reconcile to a known total | Supported [S1] |
| 2 | **A SynCity-style hourly fit is now possible for DC.** Fit residential and commercial separately to Pepco's class curves, which holds the model tighter than New York's single curve | Possible if Q5a holds; design is judgment |
| 3 | Fit on full years, covering both seasons. Hold out a whole different year, and report summer and winter peak error, not only average error | Judgment, from SynCity's gaps |
| 4 | Adjust weights on ResStock and ComStock homes and buildings, not three hand-picked prototypes, and limit how far weights may move. SynCity's often ran to 0 or 1 | Judgment |
| 5 | Do not copy the additive temperature terms. Rerun or select shapes for the actual weather year. Added terms belong to no end use, which would confuse upgrade and bill results | Judgment |
| 6 | Scale electricity and gas separately. DC's data allows it | Supported by data [Q3 Check]; choice is judgment |
| 7 | Copy the repeated random-sample test, but do not call it validation or quote 6% as our expected accuracy | Judgment |
| 8 | Keep "not locally validated" on neighborhood results. A good city fit proves nothing below city level. M7 found monthly totals leave the same freedom | Supported: the authors tested nothing below city level |

**For `synthesis/recommendation.md`:** no change to the base design. This
strengthens Q5a's suggested edit to section 3: public data *can* check hourly
shape by class citywide. **For `M5`:** "closest precedent" is fair if it says
that nothing below city level was validated.

## Code and licence

The paper says code and data are "shared on our GitHub page" (p. 16; also
p. 4) but prints no address. None was found, so **no licence can be stated**.
GitHub's search lists `KH-Cerbere/A-UBEM-Re`, created July 2026, with no
description or licence. Its name suggests a third-party reproduction; it was not
opened. The lab's GitHub page is blocked here.

## Where the earlier version of this file was wrong

| Earlier statement | Correction |
|---|---|
| The 6.41% test seems to change the buildings but keep the same city curve | **Wrong.** It uses 1,000 hours not used in fitting |
| DC has no citywide hourly load: "the critical gap" | **Superseded** by Q5a (unchecked) |
| "We have only monthly totals", so SynCity is not a precedent for our reconciliation | **Superseded.** An hourly fit by class now looks possible |
| 56.8 against 53.6 million MWh: "unclear which paper" | Precursor only |
| The best open route is the precursor; SynCity needs a purchase or author upload | **Wrong.** NSF hosts the article itself |
| No code found, with no mention that the authors claim to share it | **Incomplete.** They do, without an address |
| Listed as not known: choice of shapes, level of weights, weather terms, sample size, year | By hand; per class; two additive terms; 1,000 buildings; 2016 |

The rest of the earlier outline, including the 6.11%, 6.41% and 0.293 figures, was
confirmed.

## Log of attempts (2026-12-23)

| Where | Result |
|---|---|
| par.nsf.gov search, "SynCity" | Record 10210879 found; PDF opened, all pages read |
| par.nsf.gov 10110688 | Opened, read in full |
| purl.stanford.edu, then stacks.stanford.edu | Thesis PDF opened (249 pages). Read Chapter 7, Appendix E and most of Chapter 8 |
| github.com and API, lab organization page | Refused (403). Public repository search worked |
| www.uil.stanford.edu (lab site) | Did not resolve; probably not on the allowed list |
| Earlier session: arXiv, OSTI and university repositories; publisher and index sites | No copy found, or refused; no longer needed |

## Gaps

- **Which hours were held out.** *Closes with:* the authors' code, or an email
  from the principal to the authors.
- **Code address and licence.** *Closes with:* the same.

## Sources

All accessed 2026-12-23. Nothing about SynCity above is taken from secondary
sources.

| # | Title | Author / organization | Type | Date | URL |
|---|---|---|---|---|---|
| S1 | SynCity: Using open data to create a synthetic city of hourly building energy estimates by integrating data-driven and physics-based methods. *Applied Energy* 280, 115981. doi 10.1016/j.apenergy.2020.115981 | Roth, Martin, Miller, Jain | Peer-reviewed | Online 10 Oct 2020 | https://par.nsf.gov/servlets/purl/10210879 |
| S2 | Data-driven strategies towards grid-interactive and energy-efficient buildings, Ch. 7 and App. E | Roth, Stanford University | PhD thesis | 2020 | https://purl.stanford.edu/db120nr1241 |
| S3 | Spatial and Temporal Modeling of Urban Building Energy Consumption Using Machine Learning and Open Data. *Computing in Civil Engineering 2019*, pp. 459–467 | Roth, Bailey, Choudhary, Jain | Conference | 2019 | https://par.nsf.gov/servlets/purl/10110688 |
| S4 | GitHub repository search, "A-UBEM" | GitHub | Search listing only | — | https://api.github.com/search/repositories?q=A-UBEM |

Repository files used: `findings/Q3.md` (Check, as cited in the earlier version),
`findings/Q5a-pepco-hourly-class-load.md` (unchecked), `methods/M5`, `methods/M7`
and `synthesis/recommendation.md`.

## Check

**Date:** 2026-12-23. **Checker:** independent. I read the article in full
[S1], including its figures, and checked the cited parts of the thesis [S2] and
the precursor [S3].

**Verdict: passed with corrections.** The Answer stands. The fit did use only
the first 1,000 hours, and no building's hourly load was tested. One accuracy
figure is mislabelled, one closing claim is too broad, and an important
constraint is missing.

**Claims checked:** about 45 of about 50, covering every method step, equation,
SynCity input, accuracy figure and stated limit. Not checked: the DC facts from
Q3 and Q5a, the journal's own supplementary file, and the blocked lab websites.
The GitHub listing for `KH-Cerbere/A-UBEM-Re` was confirmed; the repository was
not opened.

### The points most in doubt

| Question | What the article says |
|---|---|
| What does step 1 predict, from what? | The log of annual **total site energy** (kBtu), from 38 tax-lot features. Confirmed |
| What are the three shapes, and how are weights set? | Three of 19 reference shapes, assigned by hand to each of 25 classes. Weights lie in 0–1 and sum to 1, fitted by least squares to the city curve. Confirmed (Eqs. 5a–5g; [S2] Table E.1) |
| What is 6.11%? | Mean MAPE over 500 runs on the hours used for fitting, 2016, city curve (Fig. 9). Confirmed |
| What is 6.41%? | The same measure on 1,000 other hours, which are not identified (§5.2.2, Fig. 10). Confirmed |
| Were only the first 1,000 hours used? | Yes: "on the first 1000 h of the year" (§4.2.2, p. 9). The thesis says the same. Eq. 5a is written for all 8,784 hours, and the paper does not reconcile the two |
| Any building-level test? | Annual energy: yes (Table 2, Fig. 5). Hourly: none (p. 14) |
| Any seasonal test? | None reported. The June week in Fig. 11 is model output only |

### Problems

| # | Claim | What is wrong | Severity |
|---|---|---|---|
| 1 | "6.32% with particle swarm", listed as a held-out result | **Not held out.** The article ran the swarm search on "this same set of 1000 h", the test hours, with MAPE as its objective (§5.2.2, Eq. 8). It was tuned on the hours it was scored on. The paper itself labels it out-of-sample. Only 6.41% is a held-out figure | Changes the meaning of a figure |
| 2 | "The authors tested nothing below city level" (implication 8); "nothing below city level was validated" (suggested wording for M5) | **Too broad.** Annual energy was tested on individual buildings, as the study's own table says. Correct wording: "no hourly result below city level was validated" | Changes wording to be copied elsewhere |
| 3 | Step 2.3, the temperature, cooling and business-day terms | **Constraint missing.** Each class's *final* shape must sum to 1 (Eq. 5d). If the three reference shapes each sum to 1, as the precursor states ([S3] p. 463–464), the added terms must cancel over the year. They move energy between hours and add none. Nothing in Eqs. 5a–5g stops an hourly value going negative | Omission; matters to anyone copying the method |
| 4 | "The solver cannot stop at a false best answer" | True of the fit, but it can mislead. Convexity does not make the *weights* unique: different weights may fit the city curve equally well. The paper does not discuss this | Misleading by omission |
| 5 | "Typical miss is a factor of about 1.7" | The arithmetic reproduces (e^√0.293 = 1.72), and the correction of the authors' 1.34 is right. But 1.72 is a root-mean-square miss, which large errors pull up. If errors are normal on the log scale, the median miss is about 1.44 | Minor |
| 6 | Step 2, items 6–7 | The steps never say the fit used 1,000 hours. A reader who follows only the steps would fit the full year | Minor |
| 7 | "About 10%", "different fitting method" | Also a different period: the precursor's equation and figure cover all 8,784 hours. It is a fitted error too, not a held-out one | Minor |
| 8 | Step 1, items 4–5 | Random forest was scored on its out-of-bag error, the other three by five-fold cross-validation (p. 10). The ranking is not quite like for like. Filling of missing tax-lot values is also omitted | Minor |

### Reasoning weaknesses

- **Stability is weaker than the study says.** Four classes (theatres,
  transportation, utility, vacant land) got equal one-third weights in all 500
  runs ([S2] Table E.3). The authors count these as stable. A more likely reading
  is that the data did not inform them and the solver returned an even split.
  This is my inference. The study's readings for one-family homes (about 60%)
  and elevator apartments (about 30%) are confirmed.
- **"Winter only" is sound for the fit.** 1,000 hours is 41.7 days, to 11
  February. The season of the held-out hours is unknown, so the 6.41% must not be
  called a winter figure or a year-round one.
- **Six-part standard:** there is no worked example. "What it takes" is also
  missing; the article names its tools (R packages for step 1, CVXPY for the fit,
  PySwarms for the search).

### Does "What this means for our model" follow?

| # | Finding |
|---|---|
| 1 | Follows, as precedent for the structure only. It is not evidence that the structure is accurate |
| 2 | **Conditional on Q5a**, which is being checked separately. "Holds the model tighter" is reasoned, not shown by the article |
| 3, 4, 5, 7 | Follow as judgments, and are labelled so. For 4, only some classes ran to 0 or 1; four stayed at one-third |
| 6 | Follows from the authors' own stated limit. The DC data point rests on Q3 |
| 8 | Conclusion follows; correct the reason (problem 2) |

**Also conditional on Q5a:** the last row of the data table, both "Superseded"
rows in the corrections table, and the suggested edit to section 3 of
`synthesis/recommendation.md`.

### New evidence from newly reachable sources

None beyond the study's own sources. The precursor's authors planned to fit ten
months and test on the other two ([S3] p. 466). The journal paper reports no such
test, which supports implication 3.

### What the synthesis may rely on

- The two-step method as described, with problems 1–4 corrected.
- 6.11% fitted and 6.41% held out, as average error in the *shape* of the 2016
  New York city curve over 1,000 hours each.
- No hourly validation below city level, and no reported seasonal or peak test.

**It must not rely on**

- 6.32% as a held-out result.
- 6% as expected accuracy for DC, for summer, for peaks, or for any class,
  neighborhood or building.
- Any DC hourly-fit statement until the Q5a check is done.
