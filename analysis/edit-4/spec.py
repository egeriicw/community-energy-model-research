S='/tmp/claude-0/s/105343616819/scratchpad/edit-4/bak/model-specification.md';O='/home/user/community-energy-model-research/synthesis/model-specification.md'
t=open(S).read()
def r(a,b):
  global t
  assert t.count(a)==1,(t.count(a),a[:80]); t=t.replace(a,b)
def cut(a,b):
  "remove and return text from a up to b"
  global t
  assert t.count(a)==1 and b in t,(t.count(a),a[:60]); i=t.index(a);j=t.index(b,i);x=t[i:j];t=t[:i]+t[j:];return x
r("**Date:** 2026-12-23 · **Status:** third draft, corrected after the third challenge, for the principal's approval","**Date:** 2026-12-24 · **Status:** third draft, corrected after the fourth review; **corrected text not re-reviewed**. For the principal's approval")
r("**N** = calculated for this revision, unchecked (`analysis/synthesis-3/`).","**N** = calculated for the third draft (`analysis/synthesis-3/`), rerun by the third reviewer.")
r("one independent check, not itself rechecked. **J**","one independent check, rerun in review 4. **RV4** = the fourth reviewer's calculation; *reproduced* means rerun here on freshly downloaded public data (scripts in `analysis/review-4/` and `analysis/edit-4/`). **J**")
r("Smaller areas are merged |","Start from tracts. Merge the smallest failing area with the neighbor sharing the longest border until all pass |")
# 2.2-2.4
r('The trials in section 6 used','The trials in Appendix A used')
r("use the midpoint of the regression, type average and library, print all three","use the middle value of the three: regression, type average and library. Print all three")
r("- Subtract measured energy from the control total *first*. Weight and calibrate the library to the remainder.","- Non-residential: subtract measured energy from the control total *first*, then weight and calibrate the library to the remainder. Homes: fit on the whole class (5.3, step 1).")
r("times use per dwelling. Until Pepco","times library use per dwelling *for their housing type*, times the home factors in 5.3. In 1A, an unbenchmarked apartment building of 25,000 sq ft or more uses the regression and its dwellings leave (b). All other dwellings stay in (b). Until Pepco")
r(" **Building:** a random 10%, left out of the fit and scored one by one |"," |")
r("| Three of every four feeder groups | **Place:** one group in four. **Time:**","| All feeder groups except the one being scored | **Place:** each group in turn. **Time:**")
r("G1–G4 and targeting use 2025 records.","G1–G3 and targeting use 2025 records, opened once, in 1A.")
r(" Set all J thresholds before opening. The random 10% of buildings is scored in G3."," Set all J thresholds before opening.")
G4="Keep the 1A fit made on 2022–2024 only; it is G4's rival. Matching, its allowance and its thresholds are fixed before scoring and use no 2025 record. Label G4 \"place test only\". If this cannot be shown, use 2026 records"
r("After results are recorded, refit","**G4 runs later, in 1B, after those records are opened.** "+G4+".\n\nAfter results are recorded, refit")
# 3.2
r("| Energy benchmarking | Monthly","| Residential Units layer | Dwelling counts (5.1, step 3) | [DC Open Data](https://opendata.dc.gov/maps/c3c0ae91dca54c5d9ce56962fa0dd645_68) [Q3] |\n| Energy benchmarking | Monthly")
r("| Pepco class curves and profiles |","| EIA small-scale solar estimates and net metering files | Monthly on-site solar by sector | Links in [Gap], S6 and S7. For homes in 2025 count 74% as on site (RV4, reproduced); the rest is virtual |\n| Pepco class curves and profiles |")
r("| Older supply and rider rates |","| FC1176 compliance filing, Attachment D | Determinants and proof of revenue (7.4) | FC1176-2024-E-397 [M10, S2] |\n| Older supply and rider rates |")
r("| Cambium, eGRID, AVERT |","| DOE LEAD | Modelled energy burden by tract (7.5) | [Q10, S19]. Averages, not bills |\n| Cambium, eGRID, AVERT |")
r("Other years: hourly temperature from the daily minimum and maximum, using 2018's average daily shape.","Other years to 27 August 2025: NOAA hourly records, `noaa-isd-pds.s3.amazonaws.com/data/{year}/724050-13743-{year}.gz` (opened in review 4; the 2025 file stops on that date). After that: the daily minimum and maximum with 2018's average daily shape.")
# 5.1
r("5. Date the stock end-2025.","5. Date the stock end-2025.\n6. Map assessor use codes to benchmarking property types in a table reviewed by hand; list unmapped codes and their floor area.")
cut("**Residential reconciliation, 2018 [Gap].**","*Inside the +417")
r("*Inside the +417 (these overlap; do not add):*","""**Residential reconciliation, 2018 [Gap].** The library shows 2,943 GWh and EIA 2,592: the library is 350 GWh (13.5%) high. It has 2.6% *fewer* homes than Pepco billed (319,665 against 328,049; −66 GWh) but uses **16% more per home** (9,205 kWh against 7,902; +417 GWh). Weather explains none of it. With Pepco's filed sales (Exhibit K-1) in place of EIA's, the excess is 22%. **The gap is energy per home, not a count.** The full table and its basis are in [Gap].

*Inside the +417 (these overlap; do not add):*""")
r("sampling error, about ±65. The rest","sampling error, about ±65 (one standard error; about ±127 at 95%). The rest")
r("puts the total about 15% too low.","puts the total about 15% too low. **With on-site solar added back, the per-home factor is about 0.80 (2023–2025 pooled) to 0.83 (2025 alone); 2018 gives 0.87** (RV4, reproduced; rests on EIA's solar estimate).")
r("Recompute the factor: 0.90 and 0.76 still contain solar.","Recompute the factor: 0.90 and 0.76 still contain solar. Never apply 0.76 after adding solar back.")
r("and the per-home excess is 25%); the true","and the per-home excess is 25%). Early evidence says vacant homes mostly do hold accounts: 2020–2024 billed homes average about 10% above Census households (RV4; arithmetic reproduced, but the Census figure is from a search summary and unchecked). Also unknown: the true")
# 5.2
r("*Open:* this needs hourly sunlight for the curve years, which has no registered source (3.2).","*Open:* this needs hourly sunlight for the curve years, which has no registered source (3.2). Until a sunlight source is registered, fit the *net* curve, as the trial did, and say so.")
r("weekend and season, per customer.","weekend and season, per customer, on the net curve for now.")
r("the raw library is about 16% high in winter and 2% low in summer (N). Advisory only:","the raw library was first reported 16% high in winter and 2% low in summer: **not reproduced**. Rerun, it is 12% high and 5% low on the single highest day, 2% high and 9% low on the top ten days (RT3 script; RV4, reproduced). Advisory only:")
# 5.3
r("Subtract measured buildings (2.3).\n","Subtract measured buildings (2.3) *for non-residential only*. For homes, fit the factor on the whole residential class, because the share of benchmarked apartments billed there is unknown.\n")
r("Test against benchmarked apartments' gas patterns and the two Pepco home profiles. Carry low and high mixes unless these agree within 5 points (J).","**No test method is written yet. Always run both mixes (41% and 44% electric, plus the count-weighted assessor mix) and print the range.**")
r("**0.35 for commercial** (rerun, N). Commercial would","**0.35 for commercial** (rerun, N). The 0.71 compares 2018 homes with 2018 sales. **Do not use 1 ÷ 0.71 = 1.41 as the homes' gas factor.** First set the 2025 count of gas-heated homes, then fit against 2022–2025 gas sales at 2018 weather. If gas homes grew like all homes, the factor is about 1.15 (RV4, reproduced). It sets the size of every home heat pump result. Commercial would")
r("So do not scale it. Set it from","So do not scale commercial gas. Set it from")
# 5.4
r("is G4's rival and fallback; dwellings it covers leave group (b). It includes","is G4's rival and fallback. In 1A, an unbenchmarked apartment building of 25,000 sq ft or more uses the regression and its dwellings leave (b). All other dwellings stay in (b). The regression includes")
# 5.7 -> Appendix C
s57=cut("1. Mark each apartment building master-metered","## 6. Acceptance gates")
r("### 5.7 From buildings to billed customers (v2)\n\n","### 5.7 From buildings to billed customers (v2)\n\nNot needed for v0 or 1A. The steps and pass marks are in Appendix C.\n\n")
x="Load factors within 0.10 (J) of filed-sample medians:";assert x in s57
s57=s57.replace(x,"Load factors within 0.10 (0.15 for GT 3A) (J) of filed-sample medians:")
# 6
i=t.index("| Gate | Test and rival | Trial (N unless noted)");j=t.index("**Withdraw matching**");rows=t[i:j].strip().split('\n')
R=[[c.strip() for c in x.strip().strip('|').split(' | ')] for x in rows]
R=[R[0]]+R[2:];assert all(len(x)==4 for x in R),[len(x) for x in R]
D={x[0]:x for x in R[1:]}
def g(k,n,a,b):
  k=[q for q in D if q.startswith('**'+k+' ')][0]
  if a is None:D[k][n]=b
  else:
    assert D[k][n].count(a)==1,(k,a);D[k][n]=D[k][n].replace(a,b)
g('G2',1,"Score 25,000–50,000 and 10,000–25,000 sq ft **separately**, on 2025 records. Bias within 10% in each (J)","Score 25,000–50,000 sq ft on 2025 records (about 707 usable). Bias within 10% (J). **The 10,000–25,000 band has only 17 usable 2025 records, against 92 in 2024 (RV4, reproduced, counts only): too few to test. It stays flagged U.** If a later year has at least 50, score the method actually used there, the middle value of the three")
g('G2',3,"Each size band on its own. Under 25,000: untried as specified; the unchecked trial failed. Fail: flag U","25,000–50,000 sq ft only. Fail: flag U")
g('G3',1,"Score the random 10% of buildings here","Score every building with usable 2022–2024 and 2025 records, each predicted from its own 2022–2024 fit. The 90% bootstrap interval of the gain excludes zero")
D[[q for q in D if q.startswith('**G3 ')][0]][2]+=". The two trial figures use different sets of buildings; pooled gas is untried"
D[[q for q in D if q.startswith('**G4 ')][0]][1]+=". "+G4
g('G5',2,"−3% against −6% (early 2026): passes.","−3% against −6% (early 2026). Both beat copying, but **−8% fails the new limit of 5% low**; only early 2026 passes.")
g('G5',2," Print this bias beside every city peak.","")
g('G5',3,"Weather-shifted city curves, by class and season.","Weather-shifted city curves, by class and season. Print the trial bias (Appendix A) beside every city peak.")
g('G6',2,None,"Untried. The comparison with E-12 is advisory (5.2)")
g('G7',3,"Calculated home states","Calculated home states. Fail: annual change only")
g('G7c',1,"Fit the COP curve","Split by *building*: the same 403 boiler models appear in both upgrades (RV4, reproduced). Fit the COP curve")
g('G8',1,"Held-back groups and months: peak","Rotate, leaving out each group in turn, plus held-back months: peak")
tab="| Gate | Test and rival | Unlocks; if it fails |\n|---|---|---|\n"+''.join(f"| {x[0]} | {x[1]} | {x[3]} |\n" for x in D.values())
tri="| Gate | Trial |\n|---|---|\n"+''.join(f"| {x[0]} | {x[2]} |\n" for x in D.values())
t=t[:i]+tab+'\n'+t[j:]
r("*Trial* shows that real data can both pass and fail the gate.","Trials on data already seen, which show that a gate can be both passed and failed, are in Appendix A. They are not passes.")
sal=cut("**City annual sales is not a gate.**","**Measures.**")
x="missed the median month by 7.5% (homes) and 4.9% (other); degree-day regression by 6.8% and 5.2%";assert x in sal
sal=sal.replace(x,"had an average monthly error, in the median year, of 7.5% (homes) and 4.9% (other); degree-day regression, 6.8% and 5.2%")
r("**Measures.** Report by season","**Two reports that are not gates** (reasons in Appendix A): city annual sales, because repeating last year already comes within 2%; and the 2018 back-cast, because use per building has changed since. As the control total, use the better by class of weather-adjusted repetition and degree-day regression.\n\n**Measures.** Report by season")
# 7
r("Winter cases at 16, 13, 10 and 6°F.","Winter cases at 16, 13, 10 and 6°F. These need a shifted base, so they are \"trial only\" until G5 passes.")
rt=cut("| Route | Rules to encode |","6. **Dollars.**")
r("5. **Rules file, in DC's order of use [Q7]:**","5. **Rules file, in DC's order of use [Q7]:** local peak shaving, PJM demand response, then PJM aggregation. The rules to encode are in Appendix C.")
r('are in Appendix C.\n\n6. **Dollars.**','are in Appendix C.\n6. **Dollars.**')
r("**Check:** upgrade-26 averages of −0.94 kW","**Check:** within 5% (J) of the upgrade-26 averages of −0.94 kW")
r("**Gate:** The list from 2022–2024","**Gate:** The list is 100 buildings (J), fixed before opening. The list from 2022–2024")
# 8
pk=cut("**Commercial peak shape, 2021 ComStock","## 9. Build order")
r("## 9. Build order","**Commercial peak shape** was off by 5% to 56% by building type [Q5]; see Appendix B.\n\n## 9. Build order")
# 9,10,12
r("city hourly *heating* change on the class curve","city hourly *heating* change on the class curve (\"trial only\" until G5 passes)")
r("G7c, 5.1. **Principal","G7c, 5.1; 7.5 targeting gate; G9. **Principal")
r("100-model pilot matches the baseline","100-model pilot matches the baseline within 5% (J)")
r("| A deliberately wrong model (type averages; all homes electric) | **Fails** G1 and G2; shows a gas mismatch |","| Two deliberately wrong models: citywide average; all homes electric | The citywide average **fails** G1. All homes electric **fails** the homes' gas total by more than 10% (J) |")
r("16% more per home than was billed in 2018?","16% more per home than EIA's 2018 sales imply?")
t=t.rstrip()+f'''

## Appendix A. Trial results and reports that are not gates

Trials used data already seen (2.4), so none is a pass. N unless noted.

{tri}
{sal.strip()}

## Appendix B. Commercial peak shape

{pk.strip()}

## Appendix C. For version 2

### Rules for each VPP route (7.2, step 5)

{rt.strip()}

### From buildings to billed customers (5.7)

{s57.strip()}
'''
open(O,'w').write(t)
b=t.index('## Appendix A');print('body',len(t[:b].split()),'appendix',len(t[b:].split()))
