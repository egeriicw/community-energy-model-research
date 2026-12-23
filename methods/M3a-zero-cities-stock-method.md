# M3a — The Zero Cities building stock method

**Supplements:** `methods/M3-case-methods-cities-and-universities.md`, section 4a
**Date:** 2026-12-23
**Check status:** passed with corrections

## Answer

The method is an annual spreadsheet inventory. Each building gets a use type and a floor area. Energy is metered data where it exists, otherwise floor area × a typical intensity. Energy is split by fuel and multiplied by emissions factors [S1]. Projections change floor area, intensity, fuel split, and emissions factors by use category [S1].

The guide contains **no calibration, no comparison with utility totals, and no error estimate**. It says nothing about hours, peaks, or bills.

For Washington, DC, the site publishes charts only: percentages, building counts, and a grid factor. There are no absolute energy totals and no data file. The most useful figure: 2,856 buildings over 20,000 sq ft, 2.4% of the total, use 71% of modelled building energy [S2]. DC's published emissions split does not follow from its other published figures (see below), so use none of these charts as calibration targets.

## Confidence

- **High** on the published steps: the guide is one web page, read in full.
- **Medium** on how the sample city was calculated: I rebuilt it from rounded chart labels, without the spreadsheet.
- **Low** on how DC was modelled: no DC-specific inputs or method notes are published.

## What was opened

| Item | Read |
|---|---|
| Method page, with 13 sample slides [S1] | All text; all 13 slides viewed |
| Data page, with 10 charts [S2] | All text; all 10 charts viewed |
| Findings page [S3]; Architecture 2030 announcement [S4]; USDN project page [S5] | All text |
| Site policy entry on the Clean Energy DC Omnibus Act [S6] | All text; its linked bill did not open |
| Project report, 11 pages [S7] | Searched for stock, model, dashboard, and DC; those passages read |
| Site map, "Washington" search, and media library | Checked for files. The library reports 130 items and lists 116; none of those is a spreadsheet, PDF, or data file |

The "how-to guide" is this web page. The page refers to "the Excel sheet" [S1], but nothing on it links to one.

## The method, step by step

Sections are those of the method page [S1].

*Terms.* EUI (energy use intensity) is annual energy at the site per square foot. Fuel split is each fuel's share of that energy. An emissions factor is emissions per unit of fuel.

### Phase I: baseline ("Baseline Methodology", steps 1–6)

| Step | In | Operation | Out |
|---|---|---|---|
| 1. Compile | City or county assessor data | One row per building, with a unique ID, use, and floor area | Building list |
| 2. Clean | Building list | Remove duplicates, incomplete rows, and out-of-scope buildings | Clean list |
| 3. Classify | Use descriptions | Assign a use type (for example, office) and a category: commercial, multifamily, or single-family. The type is the use with the largest share of floor area | Typed list |
| 4. Assign energy | Metered energy, or area and EUI | Use metered energy if available. If not: `energy = floor area × EUI` | Annual energy per building |
| 5. Split by fuel | Metered fuels, or typical splits | Use metered fuels; else local splits by type; else regional or national splits: `fuel energy = energy × share` | Annual energy by fuel |
| 6. Assign emissions | Metered emissions, or factors | `emissions = fuel energy × factor` | Emissions by fuel |

**Order of preference for energy** ("Data Needed"): metered by fuel, then metered total, then estimated EUI. Architecture 2030's Zero Tool is the example source of EUIs. That tool adjusts for climate, space type, and building size [S8].

**Scope.** Industrial buildings, and others whose energy mainly serves internal processes, are left out ("Glossary").

**Choices the guide leaves open.** Which source wins a floor-area conflict, how incomplete rows are replaced once removed, and how mixed-use buildings are split. Deleting incomplete rows lowers the city total unless something is added back (my judgment).

### Phase II: projection ("Projections Methodology", steps 1–5)

1. **Project total floor area** by category. Preferred inputs, in order: forecasts by category, a forecast for the whole stock, then population growth.
2. **Set demolition and new construction** as yearly shares of floor area.
3. **Project existing buildings:** remaining area × projected EUI × projected fuel split.
4. **Project new buildings** the same way, using code-required EUIs or those of recent construction.
5. **Apply projected emissions factors** by fuel: utility forecasts, then legislated targets, then today's factors.

For a category in one year, in my notation:

`emissions = Σ fuels [(existing area × EUI × share) + (new area × EUI × share)] × factor`

**Business as usual** reflects enacted policy only [S1].

**Policy scenarios.** The guide gives no scenario procedure. The project report says three cities got a scenario dashboard inside their stock assessment, for real-time comparison of policy combinations [S7, p. 1]. Portland split rental housing into three segments to test rental policies [S7, p. 4]. It names Portland, Minneapolis, and Grand Rapids as dashboard users [S7, pp. 4, 8], so **DC was not among the three**. In principle, a policy is a change to EUI, fuel split, or factor for a chosen segment and year (my inference).

### Calibration

None is described. The only quality statement is a disclaimer: accuracy "depends largely on accurate data and inputs into the Excel sheet" [S1]. DC's emissions charts carry the note "Modeled results based on publicly available data - may differ from actual emissions" [S2]. Individual cities may have checked against utility totals; nothing I read says so.

## Worked example: the guide's sample city

The guide shows results, not calculations. The city is unnamed, but its 61,750 buildings under 20,000 sq ft and 555 over match **Grand Rapids** on the data page [S1 slide 1; S2]. That identification is mine.

**Baseline.** Area, energy, and fuel shares are printed on slides 1 and 3. The electricity factor, 0.1701 t CO₂e per MMBtu, is on slide 5. The gas factor, 0.053, is from the data page [S2]. The EUI and "rebuilt" columns are my arithmetic.

| Category | Area (million sq ft) | Energy (TBtu) | EUI (kBtu/sq ft) | Electricity share | Rebuilt emissions (thousand t) | Published (slide 6) |
|---|---|---|---|---|---|---|
| Single-family | 105.9 | 5.2 | 49 | 32% | 470 | 474 |
| Multifamily | 34.4 | 1.9 | 55 | 37% | 183 | 181 |
| Commercial | 65.0 | 6.2 | 95 | 40% | 619 | 613 |
| **Total** | **205.3** | **13.3** | **65** | 36% | **1,272** | **1,268** |

*Single-family, in full:*
- Electricity: 5.2 million MMBtu × 0.32 × 0.1701 = 283 thousand t.
- Gas: 5.2 million MMBtu × 0.68 × 0.053 = 187 thousand t.
- Sum: 470 thousand t, against 474 published. Rounded inputs explain the gap.

So the arithmetic in the steps reproduces the published results within about 1%. This tests the sums, not whether the energy is right.

**Projection to 2050** (my approximate chart readings, slides 10–13):

| | 2017 | 2050 | Change |
|---|---|---|---|
| Population | about 199,000 | about 256,000 | +29% |
| Floor area (million sq ft) | 205 | about 265 (174 existing, 91 new) | +29% |
| Energy (TBtu) | 13.3 | about 14.2 (10.5 existing, 3.7 new) | +7% |
| Emissions (thousand t) | 1,268 | about 1,350 | +7% |

What the numbers imply (my inferences):
- Floor area grows in step with population.
- EUI of existing buildings stays about flat: single-family is 5.1 ÷ 103 = 49.5, against 49.1 today. Average EUI falls because commercial area is demolished.
- New buildings average about 41 kBtu/sq ft (3.7 ÷ 91).
- Both emissions factors are held flat (slide 13).
- Sales and renovations are plotted (slide 11) but do not visibly reduce energy. They appear to show where policy could act.

**Errors in the sample slides.** Slide 8 totals 1,268 thousand t (532 + 736). Slide 9 shows the same chart totalling 1,489 (627 + 862), 17% higher. Slide 7 labels repair services 2.6% of emissions, though its bar is among the smallest. Check any copied template.

## What exists for Washington, DC

DC is one of eleven project cities [S4, S5]. It appears in all ten data-page charts [S2]. The chart files were uploaded in August 2019; the page was last modified in February 2021. No base year is given.

| Measure [S2] | DC |
|---|---|
| Floor area by type | 52% commercial, 27% single-family, 21% multifamily |
| Buildings over / under 20,000 sq ft | 2,856 / 117,027 |
| Share of buildings over 20,000 sq ft | 2.4% (2,856 ÷ 119,883; chart agrees) |
| Energy used by those buildings | 71% |
| Emissions from those buildings | 75% |
| Energy by fuel | 54% electricity, 43% gas, 3% oil |
| Emissions by fuel | 68% electricity, 29% gas, 3% oil |
| Grid factor | about 0.134 t CO₂e/MMBtu, read off the chart (about 0.46 t/MWh) |
| Grid mix | 39% nuclear, 38% gas, 18% coal, about 5% other |

**Not published:** total floor area, total energy, total emissions, EUIs, results by neighborhood, the building list, the 2050 projection, any policy scenario, or whether DC's metered benchmarking data was used.

**The DC charts do not agree with each other.** With the published fuel shares, the charted grid factor, and the guide's gas factor:
- Electricity: 0.54 × 0.134 = 0.0724
- Gas: 0.43 × 0.053 = 0.0228
- Oil: 0.03 × 0.074 = 0.0022 (0.074 is a standard factor from memory, unverified)
- Shares: **74% / 23% / 2%**, against 68% / 29% / 3% published.

Matching the published ratio needs a grid factor near 0.099, not 0.134. Rounding cannot close that gap (range 0.095–0.104). The same test reproduces Grand Rapids exactly but misses San Francisco and Cambridge too. Different factor versions between charts are a likely cause, but unconfirmed.

**Who holds the rest.** Architecture 2030 carried out the assessments. DC's Department of Energy and Environment probably received DC's file (my inference; not stated). Contact on the site: info@achieving-zero.org.

**Other DC material.** A short policy entry on the Omnibus Act [S6], with no modelling. The project report's DC passage (p. 7) concerns community engagement with Empower DC, not analysis.

## What the method cannot do

- **Hourly load, peaks, or load shape.** Every quantity is annual.
- **Bills.** No customers, rates, or billing demand.
- **Location on the grid.** Rows may have addresses, but the guide has no feeder or substation step.
- **Equipment or end uses.** Electrification becomes a fuel-share change, with no heat pump efficiency or winter peak.
- **Variation between buildings.** Where typical EUIs are used, same-type buildings get much the same intensity. Per-building output looks more precise than it is.
- **Known accuracy.** No error is reported.

*Common misuse:* treating "every building analyzed" as "every building measured".

## What it takes

- **Data:** assessor records, any metered energy, fuel splits, emissions factors, and growth and demolition rates [S1].
- **Tools:** Excel. The guide "highly" recommends a strong understanding of formulas [S1].
- **Effort:** no hours, team size, or cost stated.

## How it compares

| | Zero Cities | Clean Energy DC (M3, 4b) | Our nine steps (M1) | Statistical (M5) |
|---|---|---|---|---|
| Unit | Building | Building type | Segments with weighted profiles | Building |
| Energy source | Metered, else typical EUI | Local measured EUI; national for homes and small buildings | Simulated profiles | Learned from metered buildings |
| Corrected to utility totals | Not described | Yes, "where needed" | Yes | Yes, step 8 |
| Error reported | No | No | Required | Yes, held-out |
| Time step | Annual | Annual | Hourly | Annual or monthly |

- **Against M1:** it covers steps 2 and 3, a simple step 4, and an annual step 8. It skips hourly load generation, calibration, and uncertainty.
- **Against M5:** its fallback, typical EUI × area, is close to M5's simplest model, "type average × area". On DC data that had a median error of 27% per building and 5% for random groups of 50 (M5, unchecked). M5 used *local* averages, so a national EUI could do worse. That is the nearest available guide to this method's error, not a measurement of it.

## What this means for our model

| Choice | Status |
|---|---|
| Use this inventory as the annual control layer, not as the load model | Supported: annual only [S1] |
| Adopt the order of preference: metered, then local typical, then national typical | Supported as practice [S1]; matches M5's proposal |
| Record which tier supplied each building's energy | Judgment; the guide does not ask for it |
| Add what the guide lacks: utility true-up by class, held-out error, and an estimate for deleted rows | Judgment, from M1 and M5 |
| Model DC's buildings over 20,000 sq ft with the most care | Supported in direction [S2]; the 71% is modelled |
| Reuse the projection structure for annual scenarios, with separate existing and new stock | Supported as practice [S1] |
| Replace fuel-share changes with equipment changes for electrification | Judgment; needed for peaks |
| Use DC's published shares as a rough comparison only | Judgment; the charts conflict |

**Transfer to other communities.** This is the least demanding method in the series. It suits a first annual picture of any city with assessor data.

## Openness and licence

- **Method text:** free to read. The page shows "© Architecture 2030". I found no open licence.
- **Spreadsheet:** mentioned, not published where I looked. USDN says a "do-it-yourself building stock methodology and tool" was shown in webinar Session 3 [S5]; the recording is on a blocked host.
- **City data:** chart images only.

We can rebuild the method from the published steps; we need no file from them. Ask before reusing their charts.

## Corrections this implies

| File | Statement | Correction |
|---|---|---|
| M1, Gaps and Check | Guide unreachable; its steps are unknown | Now read; steps above. It is a web page |
| M1, Check | Pages "may hold a prior DC stock analysis" | They hold DC summary charts, not the analysis |
| M3, 4a | "Not known. How energy was assigned to each building, whether anything was calibrated, and any error" | General rule now known: metered, else area × EUI. The guide describes no calibration and reports no error. Which rule was used for DC's buildings is still unknown |
| M3, Verdict | "Not testable" for Zero Cities | The method is simpler: supported. "Starts from measured local energy" is only its first preference |
| M3, Check | Must not rely on "any statement of how Zero Cities assigned energy to buildings" | Can be relaxed for the general method, not for DC |
| Q12, Check | DC assessment covers each building, projected to 2050 | Still supported by USDN [S5], but DC's building data and projection are not public. The request to DOEE stands |

## Gaps

| Gap | What would close it |
|---|---|
| The spreadsheet, and DC's building file, base year, EUI sources, and projection | Request to Architecture 2030 and DOEE |
| Whether any city was checked against utility totals | Same request; Session 3 recording |
| The Zero Tool's EUI source and vintage | Allow `zerotool.org` |
| Why DC's charts conflict | Ask Architecture 2030 |

## Log of attempts

All on 2026-12-23, using `curl` through the session proxy. WebFetch was not used.

| Host | URL | Result |
|---|---|---|
| achieving-zero.org | Method, data, findings, home, and seven other pages; site map; media list | Opened (redirects to `www.`) |
| architecture2030.org, usdn.org | Project pages; report PDF | Opened |
| newbuildings.org | https://newbuildings.org/code_policy/zero-cities/ | Opened; keyword search found no stock method |
| drive.google.com | https://drive.google.com/file/d/17W1wHewYpedj5YDqrbgYs2tpjU6z0yER/preview (Session 3: stock assessments) | **Blocked**, twice |
| drive.google.com | Three other session recordings, off topic | **Blocked**, once |
| zerotool.org | https://zerotool.org/ | **Blocked**, twice |
| zero-tool.org | http://zero-tool.org (the guide's link) | **Blocked**, twice |
| portfoliomanager.energystar.gov | https://portfoliomanager.energystar.gov/pdf/reference/FuelMixandCost.pdf (fuel splits) | **Blocked**, twice |
| live-achieving-zero.pantheonsite.io | https://live-achieving-zero.pantheonsite.io/ (site's staging copy) | **Blocked**, once |
| www.carbonpricedc.org | http://www.carbonpricedc.org/wp-content/uploads/2018/11/11_20_18-B22-904-Committee-Print-Final-1.pdf | Failed: host name does not resolve |

## Sources

| # | Title | Author / organization | Type | Date | URL | Accessed |
|---|---|---|---|---|---|---|
| S1 | Zero Cities Project Methodology, with 13 sample slides | Architecture 2030 | Non-profit method guide | Modified 2020-06-24 | https://www.achieving-zero.org/zero-cities-project/project-methodology/ | 2026-12-23 |
| S2 | Zero Cities Project Data & Analysis, with 10 charts | Architecture 2030 | Non-profit data page | Charts Aug 2019; modified 2021-02-02 | https://www.achieving-zero.org/zero-cities-project/data/ | 2026-12-23 |
| S3 | Zero Cities Project Findings & Lessons Learned | Architecture 2030 | Non-profit web page | n.d. | https://www.achieving-zero.org/zero-cities-project/ | 2026-12-23 |
| S4 | Achieving Zero: The "How-to" Framework and Toolkit for Cities | Architecture 2030 | Non-profit web page | Aug 2019 | https://www.architecture2030.org/achieving-zero/ | 2026-12-23 |
| S5 | Zero Cities Project | USDN | Non-profit web page | n.d. | https://www.usdn.org/projects/zero-cities-project.html | 2026-12-23 |
| S6 | Clean Energy D.C. Omnibus Act (policy entry) | Architecture 2030 | Non-profit web page | 2018-11-28 | https://www.achieving-zero.org/dc-omnibus-act/ | 2026-12-23 |
| S7 | Zero Cities Project report | USDN and partners | Non-profit report | c. 2020 | https://www.usdn.org/uploads/cms/documents/rm_zero_cities_project_report_r3.pdf | 2026-12-23 |
| S8 | Achieving Zero home page (Zero Tool description) | Architecture 2030 | Non-profit web page | n.d. | https://www.achieving-zero.org/ | 2026-12-23 |

## Check

Independent check, 2026-12-23. Nothing above was edited except the `Check status` line. **[C]** marks my own calculation.

**Verdict: passed with corrections.** The method is described accurately, and every DC figure matches the site. The conflict between DC's charts is real, but the study draws too broad a conclusion from it: the evidence points to one outlying number, the grid factor bar. The corrections table is right as far as it goes, but incomplete.

**Claims checked:** all load-bearing claims.

- **Opened:** S1 (all text, all 13 slides), S2 (all text, all 10 charts), S3–S6, S8, and the relevant passages of S7 (pp. 1, 4, 7, 8). Page dates and the media count (130 reported, 116 listed, all images) were confirmed from the site's own data feed.
- **DC figures:** 2,856 and 117,027 buildings, 2.4%, 71%, 75%, both fuel splits, floor area shares, grid mix, and the 0.134 bar all match.
- **Arithmetic:** the sample-city table, the 2050 ratios, the DC shares (74 / 23 / 2), the implied factor (0.099), and its range (0.095–0.104) all reproduce [C]. Grand Rapids reproduces; San Francisco (37 / 63 against 28 / 72 published) and Cambridge (70 / 29 / 1 against 66 / 33 / 1) miss, as stated.
- **Not checked:** the seven other site pages, the newbuildings.org search, and the 2050 chart readings beyond a visual comparison, which they pass. The comparison rows on Clean Energy DC were not reopened. There is no script; I rebuilt the sums from the text.

### Problems

| # | Claim | Source | What is wrong | Severity |
|---|---|---|---|---|
| 1 | Answer: "use none of these charts as calibration targets", because the emissions split conflicts with the other figures; and "the charts conflict" | S2 | The conflict involves four numbers only: fuel shares, emissions shares, gas factor, and grid factor. It says nothing against the building counts, floor area shares, or the 71%. The advice still stands, but for other reasons: the figures are undated, have no method note, and may be modelled. Those should be the stated reasons | Changes the reasoning, not the advice |
| 2 | "Different factor versions between charts are a likely cause, but unconfirmed" | S2; EIA | The study did not test which figure is off. DC's own grid mix chart helps (see New evidence): it implies about 0.104, which reproduces the published split. The 0.134 bar is the likely outlier. **Do not reuse 0.134 (0.46 t/MWh) as DC's factor** | Changes a figure's use |
| 3 | "71% of *modelled* building energy"; "the 71% is modelled" | S2 | The energy charts carry no such label. The "Modeled results" note is on the two emissions donut charts. The study itself says it is unknown whether DC's metered benchmarking data was used. Say "71% of building energy, basis not stated" | Changes a label |
| 4 | M5 error of "27% per building and 5% for random groups of 50 (M5, unchecked)" | M5 | Out of date and incomplete. M5 is now checked, passed with corrections. The 5% is a median; one group in ten is worse than 15%. Random groups flatter the method: leaving out whole wards gave −8% to +20%, and the median ward missed by 8%. All use reported floor area, so assessor area would do worse | Changes a figure |
| 5 | The guide leaves open "how mixed-use buildings are split" | S1, Glossary | It does not. A building takes the use with the largest floor area share, as the study's own step 3 says. The real point is a limit: secondary uses are ignored | Minor |
| 6 | Grid factor of the sample city | S1, slide 5 | Omits the slide's note: "Emission factor provided by utility (not calculated through aggregation using EPA emissions factors)". Factors can therefore come from a different source than the grid mix shown beside them. This is a possible cause of the DC conflict | Minor, but useful |
| 7 | "the guide's gas factor", 0.053 | S2 | It is printed on the data page, not in the guide. The worked example cites it correctly | Minor |
| 8 | Sample projection, "2017" | S1, slides 11–13 | The trend charts start in 2017, but the bars by type are labelled 2016. The base year is ambiguous. Belongs in the list of template errors | Minor |

### The corrections table, line by line

| Row | Finding |
|---|---|
| M1, Gaps and Check: guide unreachable | **Right.** Also applies to the next M1 gap ("it does not describe how"), which the table does not list |
| M1, Check: "may hold a prior DC stock analysis" | **Right.** Charts only |
| M3, 4a: "Not known" | **Right**, and properly limited: the general rule is known, DC's is not |
| M3, Verdict: "Not testable" | **Right on "simpler"**, which now rests on the published steps |
| M3, Check: must not rely on | **Right**, with the DC limit kept |
| Q12, Check: DC assessment | **Right.** USDN says each building, projected to 2050. The per-building DC file is not public |

**Missing from the table:**
- **M3:** the confidence note and "Substitutions" (guide on a refused host); the Gaps row asking to allow `achieving-zero.org`; and the Check's "still refused" lines.
- **Q12, Check:** "refused, so the DC data itself was not seen", and the follow-up to open the site. Done; keep only the DOEE request.
- **`reading-list.md`, item 73:** "Guide not opened (site blocked)" is out of date.
- **Q4, Check:** says the Architecture 2030 page "describes no archetype method". Still true of that page; it can now point here.

### Reasoning weaknesses

- **Reproducing the sample city proves little.** Emissions were rebuilt from the published energy and fuel shares. This confirms step 6 only. Steps 1–5, where the error enters, are untested. The study half says so ("tests the sums").
- **"DC was not among the three" dashboard cities** holds as of the report, about 2020. Later work would not show.
- **"The least demanding method in the series"** is an unlabelled judgment.

### Six-part standard

Purpose, steps, worked example, limits, and what it takes are present. **Thin:** where error enters. There is no step-by-step account, only the M5 comparison and a remark on deleted rows. Fuel splits and demolition rates get no error discussion. **Time** is not stated by the source, and the study says so.

### New evidence

**DC's grid mix supports the emissions split, not the grid factor bar [C].** EIA gives US average rates of 2.31 lb CO₂ per kWh for coal and 0.96 for gas in 2023 (https://www.eia.gov/tools/faqs/faq.php?id=74).

- DC mix: 0.18 × 2.31 + 0.38 × 0.96 = 0.78 lb/kWh, or about **0.104 t/MMBtu** (0.35 t/MWh).
- Resulting emissions shares: **69% / 28% / 3%**, against 68% / 29% / 3% published. The 0.134 bar gives 74% / 23% / 2%.

*Limits:* national 2023 rates applied to an undated mix; small sources ignored; CO₂ only. This shows which figure is likely the outlier, not why. A bar taken from a different source or region would explain it.

**Oil factor confirmed.** EIA lists 74.14 kg CO₂ per MMBtu for distillate (https://www.eia.gov/environment/emissions/co2_vol_mass.php). The study's 0.074, marked as from memory, is right.

**Still closed:** `zerotool.org`, `portfoliomanager.energystar.gov`, and `drive.google.com` were refused. `zero-tool.org` did not resolve.

### What the synthesis may rely on

- The method's steps and orders of preference.
- That the guide describes no calibration and reports no error.
- DC: 2,856 buildings over 20,000 sq ft, 2.4% of buildings, 71% of building energy, as an undated published figure of unstated basis.
- That DC's building file, totals, and projection are not on the site. The DOEE request stands.

### What it must not rely on

- 0.134 t/MMBtu (0.46 t/MWh) as DC's grid factor.
- That all DC charts are unsound because two of them conflict.
- That DC's 71% is known to be modelled, or known to be metered.
- 5% as this method's expected error for a neighborhood.
- The sample-city match as evidence that the method is accurate.
