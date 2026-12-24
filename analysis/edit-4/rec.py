import re
S='/tmp/claude-0/s/105343616819/scratchpad/edit-4/bak/recommendation.md';O='/home/user/community-energy-model-research/synthesis/'
t=open(S).read()
def r(a,b):
  global t
  assert t.count(a)==1,(t.count(a),a[:70]); t=t.replace(a,b)
i=t.index('## What changed after the third challenge');tail=t[i:];t=t[:i].rstrip()+'\n'
r('**Date:** 2026-12-23 · **Status:** third draft, corrected after the third challenge, for the principal\'s approval','**Date:** 2026-12-24 · **Status:** third draft, corrected after the fourth review; **corrected text not re-reviewed**. For the principal\'s approval')
r('Spec" is `synthesis/model-specification.md`.','Spec" is `synthesis/model-specification.md`. What changed, and the answer to each review point, is in `synthesis/response-to-challenges.md`.')
r('*New* = calculated for this draft, **not yet checked** (`analysis/synthesis-3/`).','*New* = calculated for the third draft (`analysis/synthesis-3/`), rerun by the third reviewer.')
r('one independent check, not itself rechecked. *Judgment*','one independent check, rerun in review 4. *Review 4, reproduced* = the fourth reviewer\'s calculation, rerun here on freshly downloaded public data (scripts in `analysis/review-4/` and `analysis/edit-4/`). *Judgment*')
r('''is worth its cost.

Treat''','''is worth its cost.

**Bills plus 1A takes about 18–30 days (judgment). No hourly city result can pass its test before spring 2027 (winter) or autumn 2027 (summer); until then it is "trial only".**

Treat''')
r('buildings of 25,000–50,000 sq ft; smaller ones remain unproven.','buildings of 25,000–50,000 sq ft; smaller ones remain unproven and cannot be tested on 2025 records.')
r('Measured energy is subtracted from the city total first; the synthetic part is fitted to the remainder.','For non-residential buildings, measured energy is subtracted from the city total first and the synthetic part is fitted to the remainder. Homes are fitted on the whole residential class, because the share of benchmarked apartments billed there is unknown.')
r('**In 2018 the library used about 16% more per home than was billed.** It sits about 350 GWh above EIA\'s 2,592 (gap check: one independent check, not itself rechecked).','**In 2018 the library used about 16% more per home than EIA\'s sales imply, and 22% more than Pepco\'s own filed sales.** It sits about 350 GWh above EIA\'s 2,592 (gap check).')
r('''For 2025, raise the home count by about 18%, then cut use per home by about a quarter; the net change in the library total is about −10%. Part of that cut is rooftop solar, not library error. On the library's own count the factor is about 0.90, not 0.76.''','''For 2025, raise the home count by about 18%. Against sales *as recorded*, use per home would then need a cut of about a quarter (factor 0.76; 0.90 on the library's own count). **Add solar back first and the cut is about a fifth (factor 0.80–0.83), leaving the library total about 2–6% lower** (review 4, reproduced; it rests on EIA's solar estimate). Never apply the quarter after adding solar back.''')
r('**Still unknown:** whether vacant homes hold accounts (if none do, the library has 12% too few occupied homes and the excess is 25%);','**Still unknown:** whether vacant homes hold accounts (if none do, the library has 12% too few occupied homes and the excess is 25%). Early evidence says they mostly do: 2020–2024 billed homes average about 10% above Census households (review 4; arithmetic reproduced, but the Census figure comes from a search summary and is unchecked). Also unknown:')
r('not for homes in summer or for commercial (new) |','not for homes in summer or for commercial (new). Under the new limit, the 2025 winter trial would fail |')
r('adding solar back by hour still needs sunlight data for 2022–2026.','adding solar back by hour still needs sunlight data for 2022–2026. Until then the net curve is fitted.')
r('city heating load by hour |','city heating load by hour ("trial only" until its weather test passes) |')
r('Through v2 (all four uses) without 1B:','Through v2 (all four uses: planning, VPP, microgrid and bills) without 1B:')
r('| Energy by sector | Medium: fitted |','| Energy by sector | City total: medium, fitted. **Split between homes and other buildings: low to medium, because only their sum is reconciled** |')
r('Cheaper; its tests look passable.','Cheaper; its annual electricity test looks passable; its gas and heat pump tests are untried.')
r('and Spec 6 prints errors derived','and Spec 6 and Appendix A print errors derived')
r('Hourly city results use 2025 weather for any class whose weather test has not passed |','Annual results use 2018 weather. **All hourly city results in 1A use 2025 weather**, because no class can pass its weather test before 2027 |')
r('Through all four uses, 57–97','Through all four uses (planning, VPP, microgrid, bills), 57–97')
r('as each use nears a client | Limits above | Budget |','''as each use nears a client | Limits above | Budget |
| 13 | What if a locked test fails? | **Report the failure, withdraw that claim, and wait for next year's records** | Otherwise the test is repeated until it passes | – |
| 14 | Who may see "trial only" results? | **You only; not clients** | No test has been passed | Client need |''')
r('(2024, earlier if held;','(2024 *and 2025*, earlier if held;')
open(O+'recommendation.md','w').write(t)
# audit trail
a,b=tail.split('## Response to the first challenge',1);b='## Response to the first challenge'+b
def q(s,x,y):
  assert s.count(x)==1,x; return s.replace(x,y)
a=q(a,'## What changed after the third challenge','## What changed after the third challenge and the fourth review')
a=q(a,'Settle the count (+18%), add solar back, then cut use per home by about a quarter; net about −10%','Settle the count (+18%), add solar back, then cut use per home by about a fifth (review 4, reproduced)')
rows=open('/tmp/claude-0/s/105343616819/scratchpad/edit-4/scripts/fourth.md').read()
head='''# Responses to the challenges

**Date:** 2026-12-24 · Moved out of `synthesis/recommendation.md` ("Rec") after the fourth review. "Spec" is `synthesis/model-specification.md`.

**Reading the locations.** They name the section that dealt with the point. Since these tables were written, three parts of Spec moved to appendices: section 6 trial results and the notes on city sales and the 2018 back-cast (Appendix A), the section 8 commercial peak table (Appendix B), and sections 5.7 and 7.2's route table (Appendix C). The first three tables are kept as written, so some rows describe text the fourth review later changed.

'''
open(O+'response-to-challenges.md','w').write(head+rows.strip()+'\n\n'+a.strip()+'\n\n'+b.strip()+'\n')
