**Verdict: ready with named corrections.** The recommendation stands: shared library, separate tools, filed bills first, then 1A. Version 0 can start now, once correction 7 is in. The new substation gate (G10) should not be run as written, because a far simpler rule than its two rivals does better than either. Apply corrections 1–9 before building 1A.

# Review 5: edits made from the Pepco data atlas

**Date:** 2026-12-24 · **Reviewer:** independent; first reader of the [Atlas] edits
**Reviewed:** `synthesis/recommendation.md` ("Rec") and `synthesis/model-specification.md` ("Spec")
**‡ = my own unchecked calculation.** Scripts: `analysis/review-5/` (r1 to r5).
**Hold back from publication**, like the atlas: this review quotes figures worked out from Pepco's map.

## Corrections, most serious first

### 1. G10's rivals are too weak, and its data has already been seen
- **Passage (Spec 6, G10; Rec 4 table):** "Typical miss below *both* 36% (average peak) and 28% (customer counts with a constant)."
- **Wrong:** both figures reproduce, but better rules exist that also see no past peak ‡ (same substations, each left out in turn):

| Rule | Median miss | Mean miss | Note |
|---|---|---|---|
| Average peak | 36% | 72% | 23 substations |
| Customers by class, with a constant | 28% | 57% | 23 |
| Transformer capacity (FERC 2020) × one factor | **18%** | – | 22 have a figure; filings only |
| Number of 13 kV feeders × one factor | **8%** | 22% | 23; needs Pepco's map. From filings alone, 42% |

- A model could pass at 27% and still be three times worse than counting feeders.
- The two bars cannot be told apart: the 90% interval of the 36% to 28% gain runs from −10 to +15 points ‡. G1 to G4 use an interval or a bias limit; G10 has neither.
- The 2025 peaks were scored in the atlas. Under Spec 2.4 that makes any 2025 result a trial, not a pass.
- The 23 include Harvard (load moved in: 21.6 to 39.4 MVA in a year), so its miss measures switching, not the model.
- **Fix, G10:** "**Trial on 2025; the gate is the 2026 summer peaks, due April 2027.** Predict each active 13 kV substation's peak, each left out, seeing no past peak. The median miss must be below *each* of: average peak (36% in 2025), customers with a constant (28%), transformer capacity × one factor (18%), and, for internal use, feeder count × one factor (8%). The 90% bootstrap interval of the gain excludes zero. Print the mean miss too. Leave out substations with a load transfer that year; freeze list and method first."
- **Fix, Spec 2.4:** add the row "Substation summer peaks | to 2025 | **Time:** 2026". **Rec 4 table:** "Guessing the average misses by 36%; customer counts 28%; counting feeders 8%. Model not yet run."

### 2. G10 cannot be run from the specification
- **Passage (Spec 6, G10; 9):** the gate exists, but no step produces a substation peak, and no version contains it.
- **Wrong:**
  - There is no building-to-substation method. Rec row 4 still asks Pepco for that table. The atlas found more than one candidate substation for 16% of radial buildings and 29% of network ones, and the DC Check bars benchmarked load as substation load.
  - Spec 5.4(5) gives most commercial types no peak at all.
  - The library has 2018 weather and the target is a 2025 or 2026 summer.
  - The target is MVA and the model gives MW. No power factor is stated.
- **Fix, Spec 7.1, new step:** "**Modelled substation peak (G10 only).** Start from the class curves: homes by residential customers, other classes by commercial customers, each scaled to the class total. Then add building detail where a building has one candidate substation. State the power factor (0.95, J). Network buildings stay out of the building detail." Until this is written, mark G10 "**method not yet written**".

### 3. The substation layer is in no version
- **Passage (Spec 9):** v0 to v2 never mention it. "Pepco add-on: feeder and substation base" implies that it waits for Pepco. Spec 3.2, 7.1(4) and Rec's supports table say it is available now.
- **Fix, Spec 9:** add to v1A contents "published substation peaks and forecasts (7.1(4)), internal where they use the map". Add G10 to the v1A row as "reported, not an exit". Change the add-on to "**hourly** feeder and substation base", exit "G8 and G11". Add the substation layer to 1A in Rec's "Two ways" table.

### 4. Loss factors: two rules for one boundary, and the commercial one points the wrong way
- **Passage (Spec 5.2(4)):** "Multiply by 1.057 (homes) or 1.062 (other) before comparing with a system peak… to the transmission boundary, 1.0336 and 1.0467."
- **Wrong:**
  - The [Atlas] text was added beside the old rule, not in place of it. A builder has two answers.
  - 1.057 is an *energy* factor. The matching DC peak factor is 1.0963 on 2011 losses (DA Check).
  - 1.062 for "other" is higher than homes. Every DC class source has large customers *lower*: 1.0472 (2011, energy), and 1.0344 energy and 1.0393 peak (July 2026 filing) (DE Check).
  - "Under half of the gap" rests on the 1.057.
- **The new figures are right:** 1.022/1.031 and 1.0336/1.0467 match the DB Check and the 2017 table. They cover DC and Maryland, technical losses only.
- **Fix:** "The page probably excludes losses [Q5a]. Use the 2017 study: secondary customers, 1.0336 energy and 1.0467 peak to the transmission boundary; primary customers, 1.0183 and 1.0327; to the feeder head, about 1.022 and 1.031 (secondary). It covers DC and Maryland, technical losses only. **Do not use 1.057 or 1.062 for MW.** As a sensitivity, run the July 2026 filing: homes and small commercial 1.061 and 1.069, large 1.034 and 1.039; approval not found." Rerun the "under half of the gap" sentence or delete it.

### 5. The 2021–22 table does not contain a spread
- **Passages:** Spec 7.4, "Take the spread from the 2021–2022 whole-class use blocks." Rec 6, "The best public source is the whole-class usage table."
- **Wrong:** the table gives two totals a month: use in the first 400 kWh and use above it. A spread needs an assumed curve. The DB Check says so: "an estimate from two numbers a month, with no test against real bills". Three curves that all match January 2022 exactly put 61%, 66% and 70% of homes above 400 kWh ‡. Also, discount customers have total kWh only; the blocks are not split for them.
- **Fix, Spec 7.4:** "The 2021–2022 blocks **constrain** the spread; they do not show it. Fit at least three curves (lognormal, gamma, and lognormal with 10% near-zero use) to customers and both blocks, by month. Print the range beside the bound." **Rec 6:** "The best public *constraint* is…; it holds two totals a month, not a distribution." Same words in Spec 3.2, with "blocks are not split by discount status".

### 6. The control total mixes three quantities
- **Passage (Spec 5.3(1)):** "For 2025 use billed sales, 10.2 TWh (homes 2,488 GWh…)… Add estimated on-site solar… evaluate at 2018 weather."
- **Wrong:** 2,488 is as billed, in 2025 weather, net of solar. The factor in 5.1 (0.76 × 9,205 × 376,497) gives about **2,634 GWh**, and with solar 2,770 to 2,880 ‡. A builder who enters 2,488 as the target is 6% to 14% low for homes.
- "Never use 9.1" states the 2011 reason without its limit. Rec is worse: "shows 9.1 **because**, Pepco said in 2011, …". The DD2 Check rates this medium confidence and found nothing current. "Fitted to billed sales… not confirmed" is also unclear: what lacks confirmation is any source outside Pepco.
- **Fix, Spec:** "**Check figure, not the fitting target:** 2025 as billed, 10.2 TWh, homes 2,488 GWh including master-metered. **The fitting target** is monthly EIA-861M sales plus on-site solar, evaluated at 2018 weather; for homes expect about 2.6 TWh before solar and 2.8 to 2.9 after. Do not use the market report's 9.1. Pepco said in 2011 that it mainly omits customers billed separately by their supplier; that this still explains the gap is likely, not confirmed."
- **Fix, Rec:** "City energy is *fitted* to billed sales, about 10.2 TWh in 2025; every source starts from Pepco's billing, so nothing outside confirms it. Pepco's market report shows 9.1, probably because it omits customers billed separately by their supplier (Pepco's 2011 explanation; not confirmed today) **[Atlas]**."

### 7. Publication statements do not match what is held back
- **Rec Decision 9** says only Q5a and Spec 6 and Appendix A print Pepco-derived values. That is no longer true.

| Item | Problem |
|---|---|
| `synthesis/pepco-data-atlas.md` | Its own header says "Hold back from publication". `.gitignore` does not list it |
| Rec 4 and requests row 4; Spec 3.2 and 6 | Print map-derived values: +23%, −1.5%, 11%, ±15%, 670 and 388 of 609 |
| Rec 5; Spec 5.2(7) | 37% and 33% come from the hourly supplier page (DE Check, "Publication care"), as does `E/dc_share_of_pepco_zone_by_year.csv`, which `.gitignore` does not list |
| `findings/DC-*.md` | Prints map values (DC Check, weakness 3) |
| Spec 3.2, substation table | `atlas/substation_table.csv` is held back, so anyone working from the public copy will not find it. `substation_long.csv` has the peaks, customers and forecasts, with no map values |

- Neither document says that the repository history was left as it is (your decision of 2026-12-24, in the agenda). "Take down" therefore covers current files only.
- **Fix, Decision 9:** list every item above, and add "Removing a file does not remove earlier versions; you decided on 2026-12-24 to leave the history as it is." Add to `.gitignore`, or accept in writing: the atlas, this review and the DC share file. Spec 3.2: "Public copy: `substation_long.csv`. `substation_table.csv` adds map columns and is local only." Spec 7.1(4) and Rec's supports row: add "headroom is internal until the map terms are read".

### 8. G8 and G11 overlap, contradict each other, and share a circular rival
- **Passages (Spec 6):** G8, "Second rival: the same curve scaled to the measured substation peak" and "Unlocks feeder-group kW". G11, "Nothing until passed; then a yearly peak… if the principal approves".
- **Wrong:**
  - At Fort Slocum and Alabama Avenue the group *is* the whole substation. A rival scaled to that year's measured peak already holds the answer and cannot be beaten.
  - At the other six, no rule says how to share the peak.
  - G8 releases more than G11 with no approval step, against Rec Decision 6.
  - G11 does not say how many groups must pass. Its "rough check" compares Pepco's own forecast with a measurement; it does not test the model.
  - The customer-scaled rival lacks inputs: counts exist for 12 of 33 Alabama Avenue feeders and 4 of 9 at Little Falls.
- **Fix:** merge G11 into G8: "**Feeder groups. Future gate; needs request 1.** Eight frozen groups, each left out in turn. Every group's yearly peak within 15% (J); median miss below (a) the class curve scaled by customers and (b) the substation's peak **from the year before**, shared by customers. Hours are reported, not released. **Release needs the principal's approval.** Pepco's own map sums miss by −1.5% and +23% at the two groups that can be compared." Then change "G8 and G11" to "G8" in 6 and Rec Decision 6.

### 9. The heating mix ignores the best new evidence
- **Passage (Spec 5.3(5)):** run "41% and 44% electric, plus the count-weighted assessor mix".
- **Missing:** when Schedule AE was still open, 27.8% of individually billed homes were on it (2017), or 23% counting master-metered flats ‡. By 2022 it was 24.5% (DB Check). It is a floor, not an estimate, since a home with electric heat could stay on Schedule R. But 41% and 44% come from one source, so the range is too narrow for the input the text calls decisive. Spec 5.1 says only "never count".
- The 2014 load research (B02) also has measured winter peaks by group: 3.25 kW per all-electric customer against 1.54 kW for others, at the 7 January system peak. Neither document uses it.
- **Fix, 5.3(5):** "Add a low case of 28%, the 2017 all-electric share, before the schedule closed (a floor). Do not use later counts. Compare the modelled electric-minus-other winter peak with Pepco's 2014 load research (`B/load_research_2014_residential_apartments.csv`) and with `RDSH` less `RDNS`. The groups also differ in size and type, so this is a check, not a gate."

### 10. The legal rule on aggregated data is missing, and Rec points to an out-of-date version
- **Passage (Rec, Data requests):** "Atlas 3.5 has the full wording." Atlas 3.5 still says nobody has read the Code. The DD2 Check has since read the 2014 Act. Neither Rec nor Spec mentions § 34-1507(a)(3).
- **Fix, Rec, after the first paragraph:** "D.C. Code § 34-1507(a)(3), as enacted in 2014 (D.C. Act 20-385), says aggregated consumption data *may* be provided when at least 5 customer accounts are combined, no single account is over 80% of the energy, and no identifying information is included. The one exception covers only the third condition, for a building owner who supplies the information. It permits release; it does not require it. **Later amendments are unchecked; counsel should confirm the current text.** Atlas 3.5 predates this reading." Add to rows 1 and 2: "each group or band to hold at least five accounts, none above 80%".

### 11. Two requests are routed wrongly or left vague
- **Row 4** asks for "written permission to reuse the maps and hourly page". That is a licence from Pepco or Exelon, not a data request, so the Commission route does not fit. **Fix:** move it to its own row: "Pepco/Exelon, by letter, through counsel".
- **Row 1** says "the eight radial feeder groups" without naming them. **Fix:** "Benning, Alabama Avenue, Fort Slocum, Van Ness, 12th & Irving, Florida Avenue, Little Falls, Southwest".
- Row 1, "No hourly load": add "except one day at Waterfront".
- `agenda/research-agenda.md`, requests 1 to 5, still asks for items now public. Point it to Rec's table.

### 12. Substation customer counts are used as if they were class totals
- **Missing from Spec 3.2, 7.1, G8 and G10.** Residential counts run 4–7% below Schedule R in every year from 2019 to 2025. Commercial runs 7% above in 2025 (DB2 Check; 0.959 and 1.067 reproduced). Whole stations move between years.
- **Fix, Spec 3.2:** "Use substation customers as **shares**, scaled to the class total. Do not read ward growth from them."

### 13. Map coverage and exclusions are missing from Spec
- **Passage (Spec 3.2):** "map-derived peaks (C): ±15%, running 7–10% high".
- **Wrong:** the ±15% is the Check's judgment for 13 kV substations. The 7–10% was measured with stations that the same Check says not to use. Without them, on 21 substations, the map totals 3% above measured 2024 and 4% above 2025; 18 of 21 fall within 15%; the range is −16% to +22% ‡.
- **Fix:** "±15% for 13 kV (judgment; 18 of 21 within it), total 3–4% high on usable substations. **Do not use** Naval Research Lab, Champlain, Mt. Vernon, Harvard, or the Northwest and Benning East 4 kV networks. The map holds 670 of 772 active feeders; the other 102 are mostly 4 kV. At least 26 'active' entries sit at substations with no 2025 load."

### 14. Master-metered flats: a class total exists, and the model fits one factor anyway
- **Passage (Spec 2.3, 5.3):** one set of home factors for all dwellings. 5.1 now fixes 51,736 flats but uses nothing else.
- **Missing:** Pepco bills them separately. In 2025 they used about 4,670 kWh a flat, against 6,910 for a Schedule R customer (241 and 2,243 GWh) ‡ (B2-01; the MMA figure includes an atlas assumption of 30 kWh a month). Flats also have their own daily shape (DB2 Check: shape usable, level not).
- **Fix, 5.3(3):** "Fit two home factors: Schedule R and master-metered. If they differ by more than the sampling error, keep both. Compare apartment shape with `B2/residential_and_mma_kwh_by_hour_2014_2016.csv`, shape only."

### 15. The class curve misses some load
- The supplier page holds 97% of EIA's 2025 sales (9,961 of 10,238 GWh), and only 93% in 2021 (DE Check). Spec 5.2 and 7.1 use it as the base with no adjustment, so city MW starts about 3% low before losses.
- **Fix, new step after 5.2(3):** "Scale each class to EIA annual sales. This assumes that the missing load has the same shape (untested). Print the ratio."

### 16. The solar yield is applied where the Check says not to
- **Passage (Spec 5.6, Overlays):** rooftop solar, "check against about 960 kWh per kW DC for a fleet".
- **Wrong:** the figure is 2022 *community* solar. The DD Check says not to apply community yields to small home systems without a check, and the DC Check says 960 may be low because zeros may be missing readings.
- **Fix:** "about 960 (2022, community solar only; possibly low) to 1,066 for working systems. No rooftop figure is public."

### 17. Enrollment and storage: two facts to add
- Load control reaches 23,354 homes, about **7%** of Schedule R customers ‡, and devices have fallen from 28,337 (end of 2023) to 26,362 (third quarter of 2026). Spec 7.2(3) uses only Brattle's 5, 12.5 and 25%. **Fix:** "The current program sits at about 7% and is shrinking; print it beside the three levels."
- Pepco cancelled the Congress Heights battery and wrote off $2.6 million because the load did not appear (DC Check). **Fix, Rec, VPP:** add that sentence. It is the closest DC precedent for storage in place of wires, and it bears on peak-shaving value.

### 18. Small fixes
- Spec "Basis": add series D, the atlas and their Checks. Rec "Basis": add series D.
- Spec 3.2, E-11 row: add "FC1176-368 pp. 977–978; 2019–2020; all feeders together, no names, no kW; **not yet extracted**". Spec 6, "Measures", should say the same.
- Spec 5.2(7) and Rec 5: say that the 33% assumes the load missing from the class series has the same shape as the rest (DE Check).
- Spec 7.4: `atlas/tariff_table.csv` gives $31.27 (winter) and $34.43 (summer) at 614 kWh in 2025, or $32.58 averaged over five summer months, against the filed $32.16 ‡. Say that the ladder test needs the filed tax credit netted off [Q10]. Total bills cannot be tested for June 2017 to May 2018 or June 2019 to May 2020, where supply rates are missing.
- Rec Decisions 6 and 9 and Spec 6, "What would validate it", were edited without the [Atlas] mark.

## Every [Atlas] edit

| Where | Edit | Verdict |
|---|---|---|
| Rec, Recommendation | 10.2 TWh; why the report shows 9.1 | Figure right; cause overstated (6) |
| Rec 4 | Substation peaks, 36% and 28% | Figures right; rivals too weak (1) |
| Rec 4 | Feeder groups; one misses by 23% | Supported. Label it "Pepco's forecast against measured" (8) |
| Rec 5 | 37% ±1, 33% ±2, 10–18% too high | Supported. Publication point (7) |
| Rec 6 | 2021–22 table | Overstated: a constraint, not a spread (5) |
| Rec, supports | Substation: peak high, headroom low | Supported; add "internal" (7) |
| Rec, VPP | No measured reduction or citywide home EV charging | **Supported.** Only two apartment chargers are reported |
| Rec, Microgrid | Ask about network feeders | Supported |
| Rec, Data requests | Table replaced | Mostly right (10, 11 and the next table) |
| Spec 3.2 | `RDSH`, `RDNS` | **Supported.** Pepco prints both codes; the caution on old assignments is right |
| Spec 3.2 | Substation table | Customers and peaks right; map error misdescribed (12, 13) |
| Spec 3.2 | Feeder and ward tables | Supported: the filings-only file has no map values. Coverage missing (13) |
| Spec 3.2 | Schedule R blocks | Right source; blocks not split by discount (5) |
| Spec 5.1(5) | 51,736 flats; no `AE` count | Supported. 324,762 + 51,736 = 376,498 matches |
| Spec 5.2(4) | Loss factors | New figures right; old rule left beside them (4) |
| Spec 5.2(7) | Zone share | Supported |
| Spec 5.3(1) | Control total | Right figure, wrong use (6) |
| Spec 5.6 | 960 and 1,066 kWh per kW | Right figures, wrong population (16) |
| Spec 6, G8 | Second rival | Circular at two of eight groups (8) |
| Spec 6, G10 | Substation gate | Reset (1, 2) |
| Spec 6, G11 | Feeder-group gate | Cannot run today, and says so. Merge (8) |
| Spec 7.1(4) | Substation layer | Supported and well labelled; no version (3) |
| Spec 7.2(2) | 26,362 devices; 22.9 MW assumed | Supported; reproduced. Add the date |
| Spec 7.3(1) | Network question | Supported |
| Spec 7.4 | Tariff table; provisional rates | Supported (18) |
| Spec 7.4 | Spread from blocks; 2012 and 2018 out | Second half supported; first is not (5) |

### Data requests, row by row

| Row | Is "already public" true? | Remaining request |
|---|---|---|
| 1 | Yes, by substation, yearly | Answerable: the consultant had 2024 data. Name the groups |
| 2 | Yes, whole class, monthly | Answerable as counts. Add the five-account rule |
| 3 | Yes. "Mostly" is fair: some class codes are still inference | Answerable. Shared heating is not something Pepco is likely to know; ask DOEE too |
| 4 | Yes, with reuse uncleared. 670, 609 and 388 reproduced | Permission wrongly routed. The data items are answerable |
| 5, 6, 8 | Blank, correctly | Correctly routed |
| 7 | Yes, for mapped feeders | Correctly routed |

## Consistency
- **No conflict found:** version names; day totals (18–30, 57–97, 45–75, 80–142); "no hourly city result before 2027"; residential factors 0.90, 0.76, 0.80 and 0.83; decision numbers; Rec and Spec on 36%, 28%, 23%, 37% and 33%.
- **Conflicts:** substation layer against the build order (3); two loss rules (4); G8's release against "no neighborhood kW" (8); 2,488 GWh against the factors (6); Decision 9 against what is printed (7).
- "No public data can test" neighborhood kW is still true. Substations are not neighborhoods, and Spec 7.1(4) says so.

## Readiness
**A builder could start v0 tomorrow, but not without questions.** The first three:
1. **Which files, and which rates?** The hourly page's download steps, class codes and local folder are only in Q5a and a script. The tariff table alone does not reproduce the filed ladder (18). **Fix:** a one-page v0 input list with path, download step, and "local only" or "public".
2. **What number do I fit to, and with which losses?** Corrections 4 and 6.
3. **What are the heat pump curves and heating mix?** Spec 5.6 says "register before coding", but gives neither the table in M11 nor the values. Review 4 raised this and it is still open. Building-to-substation assignment (2) comes next.

## What to cut
Spec is 9,147 words. Reaching about 6,500 is possible by moving text, not losing it.

| Move or cut | Saves about |
|---|---|
| Move 5.5, 5.7, 7.2, 7.3 and Appendix C to a "1B and v2" file. None is needed for v0 or 1A | 1,000 |
| Move Appendices A and B to the responses file | 490 |
| 5.1: keep the count, factor table, order and tests; the rest is in the gap check, and "Unknown" repeats Rec 3 | 250 |
| 6: merge G11 into G8; delete from G4 the text already in 2.4; shorten "Two reports that are not gates" | 200 |
| 5.4(7), repeated from 2.3; "Why this neighborhood size", repeated from Rec Decision 5 | 100 |
| 9: sector table, which restates Rec's supports table | 150 |
| 3.3, 10, 11 and 12: one line each where Rec already says it | 200 |
| 4: list tables for v0 and 1A only | 150 |

That is about 2,540, before roughly 400 words of corrections: near 7,000. I would accept that.

## Verified and reproduced
- 2025 energy: 10,213, 10,234, 10,238 and 9,097 GWh. All-DC EIA homes, 2,490 GWh against 2,488 for Pepco's part.
- Loss factors, read from both tables. Feeder-head figures: matched to the DB Check, not rebuilt exactly.
- DC share: means of the DE Check's yearly rows are 37.1% (energy) and 32.5% to 33.6% (peak). The hourly match was not rerun.
- G10's 36%, 28% and 4%, and the map's 11%. The feeder-count and transformer rivals are mine.
- Load control by quarter (26,362 devices; 22.9 MW). Map counts (670; 388 of 609 at zero; 226 MW).
- 2021–22 blocks: whole class, all 24 months, averaging 297,000 (2021) and 306,000 (2022) customers.
- Gitignored files compared with both documents.

## Not reached
- **Git.** I did not run it, so I cannot say which files are already tracked or public. Correction 7 rests on `.gitignore` alone.
- Original filings behind the Checks, the current D.C. Code, and Pepco's reuse terms.
- The bodies of findings DA to DE were searched, not read through. I relied on their Checks.
- The FERC capacity rival uses 2020 figures, which the DE Check says are not firm ratings. The feeder counts include entries that may be stale. Both need a second reader before the bars are reset.
- Whether a real model would beat any of G10's rivals.
- Text that the atlas did not touch was read for consistency only; review 4 covered it.
