# M2 — How named studies did it: laboratories, consultancies, and DC

**Prompt:** `prompts/M2-case-methods-labs-and-consultancies.md`
**Date:** 2026-12-23
**Check status:** passed with corrections

## Answer

The two-camp hypothesis holds only in part. ResStock/ComStock and LA100 simulate buildings and check them against measured load. Brattle starts from measured feeder load and adds modelled change. Clean Energy DC is a third camp: floor area times energy intensity, annual only, with no simulation. DOEE's Roadmap crosses over: it simulates 30 building types, but its grid analysis adds only the modelled *change* to measured substation load.

Starting from measured load is more accurate for the base year, because the base year is the measurement. That says nothing about the accuracy of the added change, and Brattle's report shows no test of it. "Cheaper" is plausible, but too few costs are published to show it. For our model, the evidence points to the Roadmap's hybrid, with Brattle's temperature-dependent heating step in place of the Roadmap's constant efficiency.

## Confidence

- **High** on what each study did. Each reconstruction comes from the study's own method text.
- **Medium** on the hypothesis verdict. No source tests both approaches on the same place, so the comparison is mine.
- **Low** on relative cost. I found one planned budget and one offered grant amount, and no audited cost for any case.

## Terms used throughout

| Term | Meaning |
|---|---|
| Archetype, or typology | One model building that stands for many similar ones |
| Sample weight | How many real buildings one modelled building represents |
| EUI | Energy use intensity: annual energy per unit of floor area |
| Service demand | Heat delivered, as opposed to fuel burned |
| COP | Coefficient of performance: heat delivered per unit of electricity |
| HDD | Heating degree days: how far, and for how long, outdoor temperature sits below a base |
| Calibration | Changing a model so it better matches measurements |
| Validation | Comparing a model with measurements and reporting the gap |
| AMI | Customer interval-meter data. Our programme does not have it |
| True-up | Scaling a bottom-up total to equal a known total |

## The method, step by step

### Case 1: ResStock, ComStock, and the End-Use Load Profiles (EULP)

**What it is for.** Hourly or finer load by end use for the US building stock, and the effect of upgrades on it. It answers "what does this kind of building stock use, when, and for what?" It does not describe actual individual buildings.

| Step | What goes in | What is done | What comes out | Modeller's choice |
|---|---|---|---|---|
| 1. Describe the stock | Census, housing, energy-survey, and commercial property data | Build conditional probability tables: the chance of each characteristic given location, type, and vintage | A tree of linked tables | Which characteristics depend on which |
| 2. Sample | The tables | Draw model buildings. ResStock uses quota sampling (each option gets its proportional share); ComStock used Sobol sampling (an evenly spread sequence) | 550,000 homes and 350,000 commercial models | Sample count |
| 3. Simulate | Samples plus weather | Run each in EnergyPlus, a physics engine, through OpenStudio | Annual and sub-hourly load by end use | Schedules, equipment detail |
| 4. Weight and add | Simulated loads | Stock load = Σ (model load × sample weight) | Load by area and segment | How to group results |
| 5. Calibrate inputs | Meter data, load research, sales, surveys | Compare, find the likely cause, change an input that data supports, rerun | A revised model | Which error to fix first |
| 6. Correct outputs (homes only) | Monthly state electricity sales | Scale heating and cooling by daily factors tied to degree days | Correction factors, published separately | Whether to apply them |
| 7. Report the gap | Held results and measurements | Compare on 12 measures | Published errors | Which measures matter |

Sources: [S1], [S2].

**How calibration worked.** This was not automatic tuning. The team put input fixes first and treated output correction as a last resort [S1, S4]. It worked region by region, using data on about 2.3 million meters from 11 utilities, and applied each change nationally. A fix for one region could therefore worsen another [S1].

The 12 measures are annual energy, minimum base load by season, daily peak size and timing in summer and winter, and the same for the ten highest-load days [S1].

**Two facts specific to DC.**

- ComStock *was* calibrated partly on Pepco DC meters: 3,898 commercial buildings, delivered as 518 anonymised groups [S1]. The report found that ComStock appeared to underestimate large-office weekend load in DC.
- The residential output correction **cannot be applied to DC**, because the monthly sales dataset it relied on had no DC data [S1]. The nearest residential evidence is Baltimore Gas and Electric.

**Worked example (real inputs, my arithmetic).** The ResStock manual reports that mobile homes with electric heat in California are 0.09022% of US homes, and that 72.37% of them have electric water heating [S2].

1. Joint share: 0.0009022 × 0.7237 = 0.0653% of homes.
2. In a 550,000-home sample: about 359 models.
3. Each model represents 133,172,057 ÷ 550,000 = about 242 homes.
4. Homes represented: 359 × 242 = about 87,000.

A characteristic held by 0.1% of homes in a 500-model sample expects half a model, so quota sampling can drop it entirely [S2]. This is why small-area results are weak.

**Where error enters.**

| Source of error | Published size [S1] |
|---|---|
| Baltimore residential peak | Overestimate cut from 68% to 10% (summer) and 61% to 22% (winter) |
| PG&E residential summer peak | Still 45% after calibration |
| State residential sales | Slope of model against sales improved from 1.32 to 1.05, *including* output correction |
| Input uncertainty | 3–9% on ResStock peak, 4–11% on ComStock peak |
| Sampling | Up to about 15% at 1,000 samples; about 10% at 10,000 |

Some fixes made results worse. The authors note that a model can be accurate for the wrong reason [S1]. "Validated" here means compared and reported, not matched.

**What it cannot do.** Its upgrades are what-if cases applied to whole segments, not adoption forecasts [S2]. Commercial gas was not calibrated [S1]. A common misuse is treating one sampled model as a real local building.

**What it takes.** Three national laboratories, a three-year programme, and a planned $3 million a year [S13]. Using the published results takes far less.

### Case 2: Brattle for Pepco DC (2025)

**What it is for.** The distribution capacity needed in 2040 under full electrification, feeder by feeder. The scenarios are policy-driven, not adoption forecasts [S5].

1. **Take measured load.** Input: 2024 hourly readings for 812 of 827 feeders and 41 of 45 substations [S6].
2. **Clean it.** Feeders with very low average load, long gaps, or missing data on system peak days are dropped or grouped. Result: 418 individual feeders, 299 more in 44 groups, and 54 dropped [S6]. *Choice: the cut-offs* (for example, 0.05 MW average load).
3. **Apply planned load transfers.** Load moves between feeders and keeps its shape.
4. **Split each feeder's load** into residential and commercial, and into baseline and already-electrified. The split uses **the same system-average equipment shares on every feeder** [S6]. *This is the weakest step (my judgment).*
5. **Grow the baseline.** Follow Pepco's ten-year forecast to 2034, then customer growth to 2040. Residential customers rise from 317,842 to 469,960; commercial from 28,029 to 28,936 [S6].
6. **Estimate heat needed.** Service demand = Σ (fuel used × equipment efficiency), using federal survey data per customer, benchmarked to utility sales.
7. **Convert to electricity.** Assume 90% heat pumps by 2040. Air-source COP varies with outdoor temperature and is blended with resistance heat below 32°F [S6].
8. **Spread over hours.** Each day gets its share of annual HDD, and each hour a share of the day:

   `kW(hour) = annual heat × (HDD of day ÷ annual HDD) × hour's share ÷ COP(temperature)`

9. **Add vehicles.** Published charging shapes, with cars allocated by residential customers and trucks by commercial customers.
10. **Test and cost.** A feeder is overloaded when its peak passes 100% of its seasonal rating. Overloads are fixed with standard unit costs, such as $11 million per 13-kV feeder [S6].
11. **Repeat with flexibility.** Weatherization, better heat pumps, managed charging, heating control, and batteries are applied at low, mid, and high levels.

**Result.** Peak grows 26% (+557 MW) without added electrification and 52% (+1,097 MW) with it. Capital cost rises from $665 million to $1,594 million. Flexibility avoids $58–868 million [S5].

**Worked example (illustrative numbers).** One home needs 40 MMBtu of heat a year. A cold day has 45 of the year's 4,000 HDD, and the peak hour takes 5% of that day.

1. Day's heat: 40 × 45 ÷ 4,000 = 0.45 MMBtu.
2. Peak hour: 0.45 × 5% = 22,500 Btu = 6.6 kWh of heat.
3. At a cold-weather COP of 2.0: **3.3 kW**.
4. At a constant seasonal COP of 3.0: **2.2 kW**, one-third lower.

The annual energy could look right in both cases, but the peak would not.

**Where error enters.**

- *Base year:* small at the feeder total, since it is measured. Dropped and grouped feeders lose detail.
- *Feeder split:* unknown. I found no back-test in either volume. Because equipment shares are uniform, feeders differ only by measured load and customer mix. A feeder of gas-heated rowhouses and one of electrically heated flats are treated alike.
- *Weather:* 2024 reached 16°F, against a planning extreme of 10°F [S6]. A colder year would raise the winter peak.

**What it cannot do.** The authors say it does not replace distribution planning. It omits power flow, backup (N-1) analysis, and the secondary system [S5]. It gives no building-level results.

**What it takes.** Utility feeder data, a spreadsheet or script, and planning judgment. Seven named authors; the report was ordered in October 2024 and delivered in October 2025 [S5]. Cost is not published.

**An earlier version for contrast.** Brattle's 2021 Pepco study used the same heating logic (annual heat, daily HDD share, temperature-dependent COP), but scaled one system-wide 2018 load profile [S14]. The 2025 study's main advance is the feeder-level base.

### Case 3: DOEE Strategic Electrification Roadmap (2023)

**What it is for.** The effect of building and vehicle electrification on DC's load, substations, and feeders in 2032. All details below are from [S7].

1. **Group buildings.** Regression and clustering on use, size, vintage, and EUI, using tax records, benchmarking, and survey data. Output: 30 typologies, with every building assigned to one.
2. **Add growth.** Floor area rises 10% by 2032, placed on vacant lots.
3. **Build one simple EnergyPlus model per typology.** Unknown inputs are inferred with a surrogate model, a fast statistical stand-in for the simulation. The target is each typology's **annual** electricity and gas intensity. Hourly schedules are federal defaults.
4. **Scale up.** Zone load = Σ (typology load per m² × floor area), summed by Pepco substation zone.
5. **Apply scenarios.** Electrify 13% or 32% of buildings by setting heating COP to 3.0, a seasonal average. The 32% case adds low-cost efficiency.
6. **Switch to measured load for the grid work.** Take measured 2019 peak-day substation load, grow it at Pepco's forecast rate, and add the modelled *increment* plus vehicles.
7. **Allocate to feeders** in proportion to each feeder's existing load, across 371 feeders at 19 substations. This flagged 31 feeders for possible overload.
8. **Check three feeders** with power-flow software.

**Worked example (illustrative).** A typology uses 60 W/m² at the winter peak hour before electrification and 72 W/m² after. The zone has 500,000 m² of it.

1. Increment: 12 W/m² × 500,000 = 6 MW.
2. Measured substation peak, grown to 2032: 60 MW. New peak: 66 MW.
3. Feeders now carrying 10, 20, and 30 MW receive 1, 2, and 3 MW.

An error in the 60 W/m² baseline largely cancels, because only the difference is used. An error in the 12 W/m² does not cancel.

**Where error enters.**

- *Annual-only calibration.* The authors had no hourly building data. They say hourly outputs "should not be used for predictive purposes" but help show patterns and orders of magnitude.
- *Absolute load.* The summed building models give a 3,650 MW baseline peak in 2032. That is about 1.7 times Brattle's implied 2024 peak (Q6 Check). This is the clearest DC evidence for using the increment and not the total.
- *Several answers fit.* Many input sets can match two annual numbers. Some inferred inputs look physically odd, such as heat recovery in most single-family types (my reading of its Appendix B).
- *Constant COP.* This understates cold-morning load, as the Case 2 example shows (judgment).
- *Pro-rata feeders.* New load goes where load already is, not where gas heating is.

**What it cannot do.** It says single-building error is "quite significant". It lacked data for DC's downtown low-voltage networks.

**What it takes.** Five firms: Integral Group, Nelson\Nygaard, Synapse, WattTime, and Siemens. DOEE offered $300,000; the actual cost is unconfirmed (Q12 Check).

### Case 4: Clean Energy DC (2018) and the IMT analysis

**What it is for.** Whether a package of policies meets DC's 2032 greenhouse gas target. It is an annual accounting model in Excel, by Integral Group with IMT and others [S8, S9].

1. **Floor area by building type** from 2015 tax records: 759 million ft² in total.
2. **EUI by type** from cleaned 2014 benchmarking data, with national and nearby-state survey data where local data was missing.
3. **Multiply:** energy = floor area × EUI, split by fuel.
4. **True up** to 2013 citywide utility totals by fuel.
5. **Project growth and replacement** from Office of Planning forecasts.
6. **Apply policies as percentages.** Example: retrofits saving 40% on 2% of stock a year, 2022–2032. New codes carry compliance rates and a lag.
7. **Convert to emissions** with a factor per fuel.

**Worked example (real) [S8].** Single-family and small multifamily: 186,532,207 ft² × 51.4 kBtu/ft² = **9,588 million kBtu** a year. Adding all types gives 66,521 against a citywide 66,849 million kBtu, a gap of 0.5%.

That 0.5% is **not** a validation result. The model was adjusted to reach the total, so the match shows only that the arithmetic closes.

**Where error enters.** Benchmarking covers larger buildings, so small-building EUIs rest on surveys. Errors between types can offset inside a matched total. Policy savings and compliance rates are assumptions. IMT says audit data would have greatly improved the detail [S9].

**What it cannot do.** The report says it is "not intended to be a predictive tool" and does not account for costs [S8]. It has no hours, peaks, or locations. Using it for grid impact would be a misuse.

**What it takes.** Public data, Excel, and policy knowledge. This is the cheapest of the five to repeat (judgment). Cost is not published.

### Case 5: LA100 (2021)

**What it is for.** Load for a whole-city study of 100% renewable power, down to distribution equipment. Load details are from [S10]; grid details from [S11].

1. **Describe the local stock.** Add assessor, building-outline, and local survey data to the ResStock and ComStock tables.
2. **Simulate.** 75,000 models per projection-year; about 1.28 million runs.
3. **Turn over the stock.** Buildings are built and demolished. Equipment is replaced at end of life, with **sales shares set by scenario** and not predicted from customer behaviour.
4. **Fill the rest from meters.** Industrial and other loads come from bills and interval data. Sites with no match get their billed energy times an average sector shape.
5. **Validate and adjust** against the utility's load research data and 19 receiving stations.
6. **Place load on the map.** An optimisation assigns sample weights to real sites, minimising mismatch in annual energy, units, type, vintage, and size.
7. **Connect to the grid.** About 95% of sites are matched to transformers with utility records; the rest go to the nearest one.
8. **Run power flow** on 1,670 low-voltage and 638 higher-voltage circuits. Upgrade where equipment passes 125% of rating or voltage leaves its limits.

**Worked example (real figures, my arithmetic) [S10].** To compare models with station readings, distribution losses of 4.67% must be removed.

1. Station load net of losses, as printed: 1,267 MW.
2. Implied station reading: 1,267 ÷ (1 − 0.0467) = about 1,329 MW.
3. Model: 1,335 MW, which is 5% **above** the station figure.
4. Load research figure: 1,364 MW, so the same model is 2% **below** it.

The two "truths" differ by about 7%. No model can be shown to be better than its reference data. Each figure is that source's own peak, on a different day in August or September 2012. The authors read the result as strong agreement. (The chapter does not explain why these figures are far below the system peak, so I use them only for the comparison.)

**Where error enters.** The model overestimated load at the summer peak time by about 5%, and its peak fell on a different day [S10]. Causes included identical schedules and misaligned weekdays. The authors name spatial disaggregation as a remaining challenge.

**What it cannot do.** Adoption is assumed. Medium and heavy trucks are left out [S10]. The distribution work omits the secondary system and demand response [S11].

**What it takes.** A national laboratory team, high-performance computing, and the utility's customer and network records. The study began in 2017 and reported in 2021 [S12]. I found no published cost.

## Side by side: step by case

| Step | 1. ResStock / ComStock | 2. Brattle 2025 | 3. DOEE Roadmap | 4. Clean Energy DC | 5. LA100 |
|---|---|---|---|---|---|
| **Starting point** | Stock statistics | Measured feeder load | Tax and benchmarking records | Floor area | Stock statistics plus local records |
| **Segments** | Over 100 characteristics | Residential, commercial | 30 typologies | Building types | About 100 characteristics |
| **How load is produced** | 900,000 simulations | Measured base, plus shapes | 30 simulations; measured base for grid work | Area × EUI | 1.28 million simulations, plus meters |
| **Time step** | Sub-hourly | Hourly | Hourly | Annual | 15-minute |
| **Calibrated to** | Meters, sales, surveys | Sales (service demand) | Annual EUI | Citywide annual totals | Load research, stations |
| **Heating COP** | Simulated | Varies with temperature | Constant 3.0 | None | Simulated |
| **Adoption** | None: what-if | 90% by 2040, set | 13% or 32% by 2032, set | Policy percentages | Set sales shares, with turnover |
| **Placed in space by** | Sample location | Measured feeder, customer counts | Zone, then pro-rata to feeders | Not placed | Optimisation, transformer records |
| **Validation reported** | Extensive | None found for split or added load | Annual only | Closure only | Two references |
| **Published cost** | $3M a year planned [S13] | Not published | $300k offered (Q12) | Not published | Not found |
| **Repeatable without AMI?** | Use results, not calibration | Yes, with feeder data | Yes | Yes | No |

None of the five forecasts adoption. Every one sets it by scenario.

## What could be reused in our model

| Case | Reuse directly | Cannot reuse, and why |
|---|---|---|
| 1 | Published end-use shapes; the measures not needing meters; the 1,000-sample minimum; the degree-day correction *idea* | The calibration (needs AMI); the published residential correction (no DC data) |
| 2 | The base-plus-change recipe; heating formula; cleaning rules; upgrade test; unit costs as DC benchmarks | The feeder data (supplied by Pepco; no feeder results table published) |
| 3 | Typology approach; substation-zone roll-up; adding the increment to measured load | The 3,650 MW peak (Q6 Check); constant COP; commercial power-flow tool (not open source) |
| 4 | The floor area × EUI table as a method for annual control totals | The 2013–2015 values (dated); any hourly use (none exists) |
| 5 | Stock turnover logic; removing losses before comparing; a simplified version of matching weights to sites | Transformer records, licensed property data, computing scale |

## Verdict on the hypothesis

| Claim | Verdict | Why |
|---|---|---|
| Studies split into two camps | **Partly wrong** | There is a third, accounting camp (Case 4). Case 3 uses both approaches, and Case 5 uses meters for industrial load |
| Measured-plus-change is more accurate for the base year | **Supported, with a limit** | It holds by construction, and simulated peaks can miss by 10–45% after calibration (Case 1). It does not cover the split by end use or the added change |
| Measured-plus-change is cheaper | **Plausible, unproven** | Its data and computing needs are smaller, but costs are not published |
| Simulation is needed where there is no measured load, or where building detail is the point | **Supported as judgment** | Bills, microgrids, and device control need load by building or end use, which Case 2 does not produce |

## What contradicts or complicates the answer

- **Simulation is not strictly needed for electrification.** Brattle modelled full heating electrification with no building simulation, as the Q1 Check also notes.
- **Measured load is not free of modelling.** Brattle still had to split it with uniform shares, and that step is untested.
- **The two DC grid studies are not directly comparable.** They differ in year (2032 against 2040), electrification level, base-load year, and COP method. Agreement or disagreement between them proves little.
- **Reference data is uncertain too.** LA100's two references differed, and the EULP authors say uncertainty in measured data can equal the model's [S1].

## Gaps

- **Back-test of Brattle's feeder split.** None found in either volume. One search found no DOEE or People's Counsel critique of the 2025 forecast method. I did not search the PSC e-docket itself.
- **Costs** for Brattle, Clean Energy DC, and LA100: not found.
- **Current ComStock manual.** The 2025 versions could not be downloaded. I relied on the EULP report, a January 2025 deck [S3], and the calibration page [S4]. ComStock's newer sampling reuses 150,000 models across census tracts [S3], so Case 1 step 2 describes the EULP version.
- **The surrogate-calibration paper** behind the Roadmap (Nagpal and others) was not opened. Step 3 of Case 3 rests on the Roadmap's own description.
- **Author talks.** I read one author slide deck but watched no recordings.

## New questions raised

1. Can Pepco's hourly feeder or substation load be obtained for this project, and at what level? The best method depends on it.
2. How much does Brattle's result change if gas-heating shares vary by feeder, using tax-record heating types?
3. Could Pepco repeat the 518-group anonymised data release it made for ComStock? It is aggregated, so it may fit our data rule.
4. Is monthly DC electricity sales data now available, so a DC degree-day correction can be built?

## What this means for our model

| # | Method choice | Status |
|---|---|---|
| 1 | Use measured load as the base wherever it exists, and add only the modelled change | **Supported** (Cases 2 and 3; the 3,650 MW result shows the risk of the alternative) |
| 2 | Use published ResStock and ComStock shapes for end uses, not our own national-style calibration | **Supported** (Case 1; we lack AMI) |
| 3 | Make heat pump COP vary with outdoor temperature | **Supported** for peak work (Case 2 method; arithmetic above) |
| 4 | Vary heating fuel and equipment by area instead of using system averages | **Judgment** (fixes Brattle's weakest step; benefit untested) |
| 5 | Use floor area × EUI as an annual control total, and never call the match validation | **Supported** (Case 4) |
| 6 | Keep at least 1,000 samples in any reported area or segment | **Supported** for ResStock-type samples; DC neighbourhoods will often fall short |
| 7 | Treat adoption as a stated scenario, with equipment turnover setting the pace | **Judgment** (all five set adoption; only LA100 modelled equipment turnover in detail) |
| 8 | Report peak size and timing errors separately from annual error | **Supported** (Case 1) |
| 9 | Hold back one measured year or substation to test the added-change step | **Judgment** (none of the DC studies reports doing this) |
| 10 | Where no measured load is available, how far simulated peaks can be trusted | **Open** (depends on new question 1) |

## Sources

| # | Title | Author/Org | Date | Type | URL | Accessed |
|---|---|---|---|---|---|---|
| S1 | End-Use Load Profiles for the U.S. Building Stock: Methodology and Results of Model Calibration, Validation, and Uncertainty Quantification | Wilson et al., NREL | Mar 2022 | Laboratory report | https://docs.nlr.gov/docs/fy22osti/80889.pdf | 2026-12-23 |
| S2 | ResStock Technical Reference Documentation, v3.3.0 | NREL | Jul 2025 | Laboratory tool documentation | https://www.osti.gov/servlets/purl/2583488 | 2026-12-23 |
| S3 | ComStock 2024 Release 2 webinar deck | CaraDonna et al., NREL | Jan 2025 | Author slides | https://docs.nlr.gov/docs/fy25osti/92766.pdf | 2026-12-23 |
| S4 | ComStock calibration page (`docs/resources/explanations/comstock_calibration.md`), read from the ComStock.github.io repository; page URL not recorded | NREL | n.d. | Tool documentation, GitHub | — | 2026-12-23 |
| S5 | An Assessment of Electrification Impacts on the Pepco DC Distribution System: Summary Report | Brattle, for Pepco | Oct 2025 | Consultancy, regulatory filing | https://www.brattle.com/wp-content/uploads/2025/11/An-Assessment-of-Electrification-Impacts-on-the-Pepco-DC-Distribution-System-Summary-Report.pdf | 2026-12-23 |
| S6 | Same study: Technical Appendix | Brattle, for Pepco | Oct 2025 | Consultancy, regulatory filing | https://www.brattle.com/wp-content/uploads/2025/11/An-Assessment-of-Electrification-Impacts-on-the-Pepco-DC-Distribution-System-Techncial-Appendix.pdf | 2026-12-23 |
| S7 | Strategic Electrification Roadmap (public version) | DOEE | Apr 2023 | Government | https://doee.dc.gov/sites/default/files/dc/sites/ddoe/page_content/attachments/Strategic%20Electrification%20Roadmap-reducedsize.pdf | 2026-12-23 |
| S8 | Clean Energy DC: full report, Appendix A1 | DOEE | Aug 2018 | Government | https://doee.dc.gov/sites/default/files/dc/sites/ddoe/page_content/attachments/Clean%20Energy%20DC%20-%20Full%20Report_0.pdf | 2026-12-23 |
| S9 | Putting Data to Work: Clean Energy DC | IMT | c. 2018 | Non-profit case study | https://cityenergyproject.org/wp-content/uploads/2018/03/PuttingDatatoWork_CleanEnergyDC.pdf | 2026-12-23 |
| S10 | LA100, Chapter 3: Electricity Demand Projections | NREL | Mar 2021 | Laboratory report | https://docs.nlr.gov/docs/fy21osti/79444-3.pdf | 2026-12-23 |
| S11 | LA100, Chapter 7: Distribution System Analysis | NREL | Mar 2021 | Laboratory report | https://docs.nlr.gov/docs/fy21osti/79444-7.pdf | 2026-12-23 |
| S12 | LA100, Chapter 1: Introduction | NREL | Mar 2021 | Laboratory report | https://docs.nlr.gov/docs/fy21osti/79444-1.pdf | 2026-12-23 |
| S13 | End-Use Load Profiles, 2019 peer review slides (planned budget) | NREL, for US DOE | 2019 | Government, slides | https://www.energy.gov/sites/prod/files/2019/05/f62/bto-peer-2019-nrel-end-use-load-profiles.pdf | 2026-12-23 |
| S14 | An Assessment of Electrification Impacts on the Pepco DC System | Brattle, for Pepco | Aug 2021 | Consultancy | https://www.brattle.com/wp-content/uploads/2021/09/An-Assessment-of-Electrification-Impacts-on-the-Pepco-DC-System.pdf | 2026-12-23 |

Earlier findings cited: Q1 (Check), Q6 (Check), Q12 (Check).

## Check

Independent check, 2026-12-23. Nothing above was edited except the
`Check status` line.

**Verdict: passed with corrections.** The five reconstructions are largely
faithful, every quoted figure but one label is right, and all worked arithmetic
reproduces. But the Answer's closing recommendation is judgment presented as
evidence, one summary claim about adoption is wrong, and Brattle's stated reason
for its "weakest step" is left out.

**Claims checked:** about 80 of about 90, including every figure in the worked
examples, the Case 1 error table, and the Brattle results. All 14 sources were
opened (S4 from its GitHub repository). **Not checked:** the "not found" cost
statements, beyond the sources cited; the $300,000 grant offer, which rests on
Q12; and the statement that no feeder results table was published.

### Problems

| # | Claim | Source | What is wrong | Severity |
|---|---|---|---|---|
| 1 | "the evidence points to the Roadmap's hybrid, with Brattle's temperature-dependent heating step" (Answer) | S6, S7 | No evidence here shows that simulating typologies improves the added change. The Roadmap had no hourly data, says its hourly output "should not be used for predictive purposes", and is not tested. The study itself notes Brattle did this work with no simulation. The evidence supports *measured load plus change*; the choice of simulation for the change is judgment. | **Changes the answer** (last sentence only) |
| 2 | "None of the five forecasts adoption. Every one sets it by scenario"; repeated in table row 7 | S11, p. 12–13; S10, Table 11 | Wrong for LA100 rooftop solar. It was projected with a customer-adoption model (dGen) giving a probability of adoption by premise, then placed in five random patterns for the grid runs. True for building equipment only. | **Changes a finding** |
| 3 | The uniform equipment split is Brattle's "weakest step"; Brattle treats unlike feeders alike | S6, p. 18 | Brattle's reason is omitted: near 100% adoption, "all locations begin to converge". So the 2040 *stock* is little affected at 90%. The weakness falls on the 2024 split, hence the size of the *increment* on each feeder, and on any partial-adoption case. Q6 (Check) and M6 both record this reason. | **Changes the reading** of row 4 and new question 2 |
| 4 | `kW(hour) = … × hour's share ÷ COP` given as Brattle's 2025 method [S6] | S6, p. 18–19; S14, p. 32 | The 2025 appendix describes only the daily HDD share and the hourly COP. It gives no within-day heating shape or source. The hour's share is documented in the **2021** study (Delmarva Power gas data and EPRI shapes). The formula is a reasonable reconstruction, not a quotation. | Label as inferred |
| 5 | LA100: "Causes included identical schedules and misaligned weekdays" | S10, p. 132–133 | Misread. Those were faults found and **fixed** during validation. The 5% excess that remains has no stated cause, and the authors call the different peak day "still unclear". | **Changes a finding** |
| 6 | "State residential sales: slope … 1.32 to 1.05" | S1, p. 343 | The slope is for sales **by utility**. For states the report gives R² (0.92 to 0.99), not this slope. | Changes a label |
| 7 | New question 4, "Is monthly DC electricity sales data now available"; "no DC data" as the reason the correction cannot be reused | Q5 (Check) | Already answered: EIA's current monthly file (861M) has DC sales. The quotation from S1 is accurate, but a DC degree-day correction can now be built. The published factors still exclude DC. | **Closes a question** |
| 8 | Roadmap step 7 reads as measured load carried down to feeders | S7, p. 44, 60–64 | Only the substation work starts from measured 2019 load. The feeder step uses Pepco's **forecast** summer feeder peaks, extended to 2032, with winter peaks inferred from past winter-to-summer ratios. The 371 are a screened subset; Metro, single-customer, and sub-transmission feeders were excluded. | Omission; matters if the recipe is copied |
| 9 | Clean Energy DC: "Apply policies as percentages … retrofits saving 40% on 2% of stock" | S8, p. 217, 223 | For existing buildings the size of the effort was set to show the "scale of action required" to reach the target, and is described as "equivalent to" 40% on 2% of *private* stock. It works backward from the goal; it is not a policy-impact estimate. | Misleading if learned as written |
| 10 | EUIs filled from "national and nearby-state survey data" | S8, p. 219 | Not for single-family homes, the type used in the worked example. Their EUI came from "a previous iteration of the Plan". IMT [S9] says a federal survey, so the origin is unclear. | Minor |
| 11 | "Adding all types gives 66,521" | S8, Table A2 | The types sum to 65,259. The rest is 1,262 for DC Water and the federal heating plant, added directly. | Minor |
| 12 | "418 individual feeders" from 2024 readings | S6, p. 15–16 | 377 had 2024 data. The other 41 were added through transfers and planned builds to 2034. | Minor |
| 13 | Brattle's steps cover heat and vehicles only; flexibility list | S6, p. 19, 24 | Water heating is missing (90% heat pumps, a fixed daily shape, constant COP of 3.33 for homes and 3.90 for commercial). So is rooftop solar as a flexibility measure. | Omission |
| 14 | "Commercial gas was not calibrated [S1]" | S4 | True, but the statement is in S4, which adds that ComStock is known to underestimate gas. That matters for DC, where gas use sets the heat to be electrified. | Wrong citation; understated |
| 15 | LA100's two references "differ by about 7%" | S10 | 7.1% of the larger figure, 7.7% of the smaller. State the base. | Minor |

### Worked examples and calculations

Rerun in Python. All reproduce: Case 1 (0.0653%, 359 models, 242 homes, about
87,000); Case 2 (0.45 MMBtu, 6.6 kWh, 3.3 and 2.2 kW); Case 3 (6 MW); Case 4
(9,588; 0.5%); Case 5 (1,329 MW; +5%; −2%). The 1.7 ratio also holds (Brattle's
figures imply a 2024 peak of 2,110–2,142 MW).

The Case 2 example can be better grounded. Brattle gives a COP of 2.34 at 16°F
for cold-climate units, about 20% better than standard units with backup [S6,
p. 25]. That implies about 1.95 for the standard unit, close to the
illustrative 2.0. The illustrative 3.0 matches the Roadmap's seasonal figure.

### Reasoning weaknesses

- **The 3,650 MW figure does not test the increment.** It is a *summer* peak
  from the same models that produce the *winter* heating increment. It shows the
  totals should not be used; it does not show the increment is sound. "An error
  in the baseline largely cancels" holds for non-heating load only. An error in
  heat demand passes straight into the increment.
- **"Constant COP" is inferred.** The Roadmap says the "average seasonal heating
  COP becomes 3.0". It does not say whether the simulation varied COP by hour.
  The Answer and the table state it as fact.
- **"Simulated peaks can miss by 10–45%"** rests on three figures from two of
  four residential utility comparisons, for a national model. It is not a range
  for a locally calibrated model or for commercial buildings.
- **"Holds by construction"** covers a feeder's 2024 total. The base actually
  used is 2024 load grown 26% by forecast before any electrification is added,
  and that growth is itself unverified.
- **The two DC studies are more comparable than stated.** Brattle compares them
  directly [S5, p. 28]: both find winter headroom, and the substations the
  Roadmap flagged for 2032 are among those Brattle finds overloaded by 2040.
  This is weak corroboration, not independent proof. The study omits it.
- **Illustrative numbers** are labelled. Row 3, "arithmetic above", leans on
  one as support; the Brattle COP figures above are the better basis.

### Six-part standard

Met in form for all five cases. Two parts are thin. *How practitioners check for
error* is covered well only for Cases 1 and 5. *What it takes* gives little on
skill and almost nothing on time for Cases 3 and 4.

### New evidence from newly reachable sources

- **Roadmap's calibration method (listed gap).** The journal paper was not
  opened. The lead author's MIT thesis record is reachable:
  https://dspace.mit.edu/handle/1721.1/123574. Only the abstract could be read;
  the file host is blocked. It describes surrogate calibration for campus
  buildings, tested at one university. Treat as a lead.
- **DC critique of Brattle 2025.** One further search found none. The PSC docket
  itself remains unsearched.

### What the synthesis may rely on

- The step-by-step reconstructions, read with problems 3 to 5, 8, 9, and 13.
- All Brattle result figures and the Case 1 error figures, with the label in
  problem 6 corrected.
- Measured load plus modelled change as the base method where load exists.
- Weather-dependent COP for peak work.
- That closure to a city total is not validation.

### What it must not rely on

- That evidence favours simulated typologies over a simpler service-demand
  calculation for the added change.
- That no study forecast adoption of any technology.
- That Brattle's uniform shares are a flaw at 90% adoption, without its reason.
- That DC lacks monthly sales data.
- The stated causes of LA100's remaining peak error.
