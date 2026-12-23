# M3 — How named studies did it: city and university models

**Prompt:** `prompts/M3-case-methods-cities-and-universities.md`
**Date:** 2026-12-23
**Check status:** passed with corrections

## Answer

All five cases take the same four facts about each building (footprint, height, type, age) and let a template supply the rest. They differ in where the template comes from and, above all, in what the result is corrected to. Three results matter most.

- **Building-by-building modelling buys geometry and location, not accuracy.** Oak Ridge's uncalibrated models of 50,843 metered Chattanooga buildings explained about 7% of the building-to-building variation in energy intensity [S1].
- **The published fixes came from meters.** Portland's CityBES model was tuned to hourly meter data [S5]; Chattanooga's was given one correction factor per building [S3]. We have neither.
- **The most transferable case is DC's own.** Clean Energy DC multiplied floor area by local benchmarked intensity, then "trued up" to utility totals [S8]. It is the simplest method, and it gives annual energy only.

## Confidence

**Medium.** High for Chattanooga, CityBES, and the UK cases, where I read the method sections. Medium for Clean Energy DC: a five-page case study, not the technical appendix. Low for Boston and Zero Cities: the primary documents could not be opened, so I use a second-hand method description and a project report.

**Substitutions.** The Zero Cities method guide and all TABULA method reports sit on refused hosts. I report what is known of each. Clean Energy DC (documented by the Institute for Market Transformation, IMT) stands in for the first. Two UK stock models stand in for the second.

## Terms

| Term | Meaning |
|---|---|
| UBEM | Urban building energy model: a simulated model of many buildings |
| Archetype / prototype | A template building that supplies the inputs nobody recorded |
| Vintage | Construction period, used as a stand-in for the energy code in force |
| EUI | Energy use intensity: annual energy per unit of floor area |
| AMI | Interval ("smart") meter data |
| NMBE | Normalized mean bias error: average error as a share of average use. Shows bias; hides offsetting errors |
| CV(RMSE) | Typical size of the error as a share of average use. Does not let errors offset |
| True-up | Scaling a bottom-up total to a known top-down total |

## The method, step by step — Case 1: MIT's Boston model

**Purpose.** Show that a city can estimate hourly demand for every building from records it already holds.

**Evidence limit.** I could not open the 2016 paper or the 2017 thesis. The steps come from Berkeley Lab's description of the Boston workflow [S4] and the thesis abstract [S6]. Treat them as an outline.

| Step | In | Operation | Out | Modeller's choice |
|---|---|---|---|---|
| 1. Assemble | City GIS and land-use records | Map and process sources into one building dataset [S4] | One row per building | Which source wins a conflict |
| 2. Write archetypes | Use and age groups | Define envelope, HVAC, internal loads, and schedules for each | 52 use/age archetypes [S4] | How many; see note |
| 3. Build shapes | Footprints, heights | Extrude, divide into floors, add windows by window-to-wall ratio [S4] | 3-D models | Zoning detail |
| 4. Assign | Building type and construction year | Look up the matching archetype | Complete input | One archetype per building |
| 5. Simulate | Models, weather | Hourly simulation in UMI, a Rhino-based tool that runs EnergyPlus [S4] | Demand for 83,541 buildings [S4] | — |
| 6. Compare | Survey averages | Compare with national survey intensities (search extract only) | — | A plausibility check, not a calibration |

*Count note:* 52 archetypes and 83,541 buildings are Berkeley Lab's account of the paper. The thesis abstract says 80,000 buildings [S6]. A search extract of MIT's project page gives 76 archetypes. Versions probably differ; that is my judgment.

**The later calibration method.** The thesis abstract describes a second stage [S6]:

1. Give each uncertain input (infiltration, setpoints, occupancy) a *range of probabilities*, not one value.
2. Simulate many combinations.
3. Compare results with a sample of metered buildings. Give more weight to combinations that reproduce their energy use. This is Bayesian calibration.
4. Draw from the updated ranges when simulating the rest of the stock.

Steps 1–4 are my plain-words reading of an abstract, not a transcription.

*Illustrative example.* Infiltration could equally be 0.3, 0.6, or 0.9 air changes per hour, giving 40, 50, and 60 kBtu/sq ft. Metered homes cluster near 50 with some near 60. The weights might move from 33/33/33 to 10/60/30. The simulated stock now has both the right average and a realistic spread.

**Reported accuracy.**
- Kuwait, 323 annually metered buildings: errors below 5% in the mean and 15% in the variance; 30–40% better than fixed archetypes [S6].
- Cambridge, Massachusetts (abstract level, from Q4): mean fit error 46% with one archetype, 37% with eight, 18% with eight plus customization to each home's bills.
- A review reports the Cambridge percentage error falling from 69% to 44% on monthly data after calibration [S7]. The two sets use different measures; do not combine them.

**Authors' limits.** Boston's thesis names limitations of municipal datasets and practices [S6]. Berkeley Lab says the workflow needs significant manual effort and knowledge [S4]. No team size or cost was found.

**Lesson for a solo build.** Municipal records suffice to *build* a city model. The accuracy gains came later, and from metered buildings.

## The method, step by step — Case 2: Berkeley Lab's CityBES

**Purpose.** Screen retrofit measures for a city's buildings without the city building models itself.

### 2a. San Francisco, 2017: no calibration [S4]

940 office and retail buildings in six northeast districts; 7.0 million m².

1. **Join the records.** San Francisco had no building identifier, so land use, assessor, and energy-disclosure data were joined by parcel number and mapped to footprints. The master file had 182 fields per building, reduced to 106.
2. **Clean.** Year built for 19 buildings was found by hand in permits. Heights and stories were reconciled against online 3-D maps. Floor-to-floor height was held to 2.8–5.6 m. About 100 buildings with footprints under 10 m² were dropped.
3. **Find neighbours that shade.** A neighbour counts if its distance is less than 2.5 times its height. *Example (illustrative):* a 15 m neighbour 30 m away counts, because 2.5 × 15 = 37.5 m.
4. **Find shared walls.** Walls within 0.5 m of each other are adjacent. If more than half of a wall is covered, it is modelled as passing no heat and having no windows.
5. **Divide into zones.** An algorithm separates a perimeter band (within 5 m of the outside wall) from the core.
6. **Fill in systems.** Efficiency follows the state energy code for one of six vintages. HVAC follows size and type: small buildings get packaged rooftop units; large offices get chillers and boilers.
7. **Simulate.** One EnergyPlus run for the baseline and seven for measures: about 7,520 runs in all (my arithmetic).
8. **Cost.** Measure cost ÷ annual bill saving = simple payback.

**Published sensitivity.** Leaving out neighbours' shade raised baseline energy intensity by a median 3.0%, and overstated retrofit savings by a median 12.5% [S4]. A small error in the baseline became a larger one in the *change*.

**Validation.** None reported. The authors say monthly bills by building are hard to obtain, that code-standard efficiencies were used, and that individual results will not match real consumption [S4].

### 2b. East Portland, 2025: calibrated to meters [S5]

43,173 residential buildings in a study that also used hourly data from 41,703 customers on five substations.

1. **Build the baseline** from the city's open data, state code, and a regional home survey. That survey-type information set equipment shares: 31% electric space heating, 62% electric water heating, 23% without central cooling.
2. **Find vacancy in the meter data.** Flag a day as vacant when both total use and its variability fall below thresholds set from a seven-day moving window. Require three such days in a row.
3. **Group and sample.** Cluster customers into five vacancy patterns, fit a statistical distribution to each, and draw vacancy periods for simulated homes from it.
4. **Tune by hand** against 2021 load summed to *substation* level: equipment shares, schedules (60% of occupants at home, a pandemic assumption), natural ventilation, and plug and lighting loads.
5. **Test on a different year,** 2023.

| Measure (mean difference) | 2021, tuned | 2023, tested |
|---|---|---|
| Hourly electricity | 15.5% | 14.3% |
| Daily electricity | 7.6% | 7.1% |
| Daily peak | 7.1% | 7.5% |

Source: [S5], Table 1.

**Where error remains.** Meters were not matched to individual homes, so improvement is only at neighborhood level; the few non-residential buildings were left out [S5]. Manual tuning can also reach the right total for the wrong reason: several input sets give the same load. That is my judgment, and it matters because the electrification result depends on the *mix*.

**Unit warning.** The paper prints baseline emissions as 298 "million tons". Its own electricity figures (862 GWh at 183 g/kWh) give about 158 *thousand* metric tons for electricity. The unit appears wrong by 1,000; the percentages are unaffected.

**Lesson.** Calibrating to a *substation sum* is close to what we could do if Pepco released hourly substation load. The vacancy step is not open to us; it needs customer data.

## The method, step by step — Case 3: Oak Ridge's AutoBEM in Chattanooga

**Purpose.** Tell a utility (EPB) where efficiency and demand measures would pay, building by building.

Two versions exist and are often confused. In the first, meters *choose* each building's type. In the second, they only *test* the result.

### 3a. The utility model, about 178,000 buildings [S2, S3]

1. **Shape.** Footprints from Microsoft; heights from state LiDAR [S3].
2. **Attach meters.** Each meter goes to the nearest building by coordinates. In an early round, 178,377 premises faced only 135,481 detected buildings, and 24% of meters had location problems [S2].
3. **Clean the interval data.** 3,658 premises read zero all year and 124 had implausible spikes. Only 48,268 (27%) had a floor area on file [S2].
4. **Build a library.** Simulate 97 type-and-vintage prototypes for the measured year [S2].
5. **Assign by load shape.** Convert the building's year into 35,040 quarter-hour values per square foot. Compute its distance from each prototype:

   distance = √ Σ (measured_t − prototype_t)²

   The nearest prototype sets both type and vintage [S2, S3].
6. **Simulate** each building with its own shape and the assigned prototype. All buildings are treated as all-electric [S3].
7. **Correct the bias.** Full calibration was "computationally infeasible" for 178,000 buildings. Each building instead got one adjustment from its NMBE [S3].
8. **Apply measures,** over 2 million simulations on a supercomputer, and report distributions, not single-building results [S3].

*Worked example (illustrative; the paper does not print its formula).* A home meters 12,000 kWh and simulates at 15,000. The factor is 0.8. A measure that saves 2,000 kWh in simulation is reported as 1,600. The annual total is now exact by construction. The hourly shape and the cause of the gap are untouched.

**What went wrong in step 5.** Matching on load alone assigned one medium office, one secondary school, and no primary schools in the whole sample, and 305 fast-food restaurants. Of those, 242 were matched to the most energy-intensive prototype available, partly because nothing else was high enough [S2]. In a later 100-building hand check, this method was right 80% of the time in a sample about 80% houses, and it almost never recognized a commercial building (printed sensitivity 0.05%) [S9]. **High accuracy in a lopsided sample can mean the method learned only the majority class.**

### 3b. The 2022 test, 50,843 buildings, no calibration [S1]

Type came from Google use labels, year built from satellite-detected urbanization, and height from imagery and elevation models. The rest came from DOE prototypes, with one thermal zone per floor.

| Test | Result |
|---|---|
| Overall variation explained (R²) | 0.069 |
| Slope, measured against simulated, before correction | 0.71 |
| Slope after scaling for unconditioned floor area | 1.0 |
| Slope: office / retail | 0.91 / 1.22 |
| Slope: residential | 2.63 |
| Slope: medical / warehouse | 0.38 / 11.6 |
| Slope: apartment | 0.002 (98 buildings) |

Source: [S1]. A slope of 1.0 is ideal, but each fit also has an intercept, so slope alone does not measure bias.

**The key correction** multiplied heating and cooling by national shares of floor area actually conditioned: 87% heated and 68% cooled for homes; 80% and 70% for commercial buildings [S1]. It fixed the overall slope and left R² unchanged. A uniform factor moves the average; it cannot sort buildings.

**Named error sources** [S1]: wrong type, mixed use forced into one type, wrong year built, unrecorded renovation, and floor area inflated by height or footprint errors. Older buildings were over-predicted, newer ones under-predicted.

**A conflict between sources.** A 2026 Oak Ridge paper describes the same test as slope 0.75 rising to 0.90, and median building error moving from −32% to −6%, with half of buildings between −54% and +30% after correction [S10]. The 2022 paper prints 0.71 and 1.0. I could not reconcile them; use the 2022 values and mention the difference.

**Effort.** Generating the 50,843 models took about 35 core-seconds each, and simulating them 5 [S1]: about 565 core-hours in total (my arithmetic). That is a modest cloud job, and it is made cheap by simple zoning. The 2026 paper says its version with one zone *per building* suits annual energy, not peak-load evaluation [S10].

**Lesson.** This team had interval data for every building and still advises reading results in aggregate [S1, S10].

## The method, step by step — Case 4: city-led stock analysis

### 4a. Zero Cities Project: what is known

USDN, Architecture 2030, New Buildings Institute, and partners worked with eleven cities, DC among them, from 2017 [S11, S12].

- **Output.** Use type, floor area, energy, and emissions by fuel for each building, with a projection to 2050 [S12].
- **Projection.** Floor-area growth, energy, and emissions were modelled by subsector. Three cities got a live policy dashboard [S11].
- **Segments chosen for policy.** Portland split rental housing into single-family, regulated affordable multifamily, and market-rate multifamily, so rental standards could be tested [S11].
- **Not known.** How energy was assigned to each building, whether anything was calibrated, and any error. A how-to guide exists on achieving-zero.org [S12], which was refused.

### 4b. Clean Energy DC: the documented equivalent [S8]

Team: the DC government, IMT, Integral Group, and the International Living Future Institute.

1. **Measure intensity locally.** From benchmarking disclosures (buildings of 50,000 sq ft and over), derive a DC energy intensity for each building type.
2. **Fill gaps nationally.** For homes and smaller commercial buildings, use DOE's Residential Energy Consumption Survey and Building Performance Database.
3. **Scale.** Energy by type = intensity × total floor area of that type, from tax assessor data.
4. **True up.** Compare the sum with utility totals and adjust "where needed". The rule used is not stated.
5. **Convert to emissions** with EPA grid factors.
6. **Apply actions** against a 2032 business-as-usual case.

*Worked example (illustrative numbers).*

| Type | Floor area (million sq ft) | EUI (kBtu/sq ft) | Energy (TBtu) | EUI source |
|---|---|---|---|---|
| Large office | 120 | 70 | 8.40 | Local, measured |
| Large multifamily | 100 | 65 | 6.50 | Local, measured |
| Houses | 150 | 45 | 6.75 | National survey |
| **Sum** | | | **21.65** | |
| **Utility total** | | | **19.50** | |

- *Uniform true-up:* multiply everything by 19.50 ÷ 21.65 = 0.90. This also cuts the two rows that were measured.
- *Better:* hold the measured rows and let the uncertain row absorb the gap. Houses become 19.50 − 14.90 = 4.60 TBtu, or 31 kBtu/sq ft.
- *Then ask* whether 31 is believable. If not, suspect the floor area or the scope of the utility total. The residual collects every error in the table.

**What it found.** DC's buildings were on average more efficient than national norms, so national data would have overstated the savings available [S8].

**Limits.** Whole-building data only; the authors wanted audit data for systems [S8]. No hourly output, no location below the city, and no error reported.

**Lesson.** Simple by design: every number can be traced and explained in a public meeting, and it uses measured local data where it exists. It cannot serve VPP, microgrid, or bill uses. It should be our model's annual control layer.

## The method, step by step — Case 5: UK stock models, for contrast

### 5a. Weighted survey homes: the Cambridge Housing Model

This is Europe's *sample-and-weight* tradition. It models no real address.

1. **Sample.** About 15,000 surveyed homes from the English Housing Survey act as "cases" [S13].
2. **Calculate, don't simulate.** Each case goes through a standard monthly heat balance, SAP 2009 [S13]. In general form: heating fuel = (heat loss − useful gains) ÷ boiler efficiency, where heat loss = loss coefficient × temperature difference × time.
3. **Weight.** Multiply by the number of real homes each case represents, and sum [S13, S15].
4. **Check** against national energy statistics [S14].

**What the total hid.** Researchers compared it with 255 metered three-bedroom homes [S13]:

| Age band (metered / modelled) | Metered gas, kWh | Modelled, kWh | Modelled vs metered |
|---|---|---|---|
| Pre-1919 / pre-1900 | 17,620 | 21,230 | +20% |
| Post-1980 / post-1982 | 13,190 | 11,490 | −13% |

Percentages are mine; the age bands do not align exactly, and only 22 homes were pre-1919. The authors conclude that retrofitting older homes will save less than models predict [S13]. **My inference: a stock total can be right while the segment a program targets is wrong.** DC's older rowhouses may invite the same mistake.

### 5b. Validating against small-area totals

Lorimer's model of non-heating electricity shows how to test a stock model with *public aggregates* [S14].

1. Fit a regression on metered survey homes: kWh = (1.06 × rooms × occupants + 42.7)².
2. *Example:* 5 rooms and 3 people give (15.9 + 42.7)² ≈ 3,430 kWh.
3. Apply it to census counts of homes by rooms and occupants in each small area.
4. Keep only areas where under 5% of homes lack central heating, to exclude electric heating: 10,350 of 34,378 areas.
5. Compare with published electricity use by area.

The paper reports a national difference of 1.5%. **Its own printed totals give 2.6%, and its area types run from −3.8% to +5.3%** (my recalculation; several printed rows do not match their inputs). It predicted groups of similar areas well but "not … many individual" areas [S14].

### 5c. Every address: UCL's 3DStock

3DStock joins maps, tax records, LiDAR, and meters for whole cities. London's version covers about 3.4 million homes and 250,000 non-domestic premises [S15]. Two methods deserve copying:

- **The right unit.** A tenant can occupy part of a building or several. UCL's "self-contained unit" is the smallest group of adjoining buildings that splits no occupier. Meters are matched to that unit. Match rates in Camden were 97% for gas and 99% for electricity [S15].
- **Flagged imputation.** Only about 46% of London properties had energy certificates. The rest got "virtual" ones from similar neighbours, with closer ones weighted more, and shown separately from real ones [S15].

Its privacy rule is also instructive: meter-level data could not go into the London city tool, so it carries small-area totals [S15].

### 5d. TABULA/EPISCOPE: a lead, not an explanation

The method reports were refused. From secondary sources only: TABULA defines example homes by country, age, type, and renovation state [S16]. It computes heat loss as area × U-value, plus an allowance for thermal bridges, and applies a reduction factor for partly heated homes [S17]. One 2025 study then scaled the results by country to match 2015 energy statistics [S16]. TABULA's own report has a chapter on adapting results to measured consumption (contents seen in a search extract only).

## Side by side: step × case

| Step | Boston | CityBES SF / Portland | Chattanooga | Clean Energy DC | UK Cambridge / 3DStock |
|---|---|---|---|---|---|
| Unit | Building | Building | Building | Building *type* | Weighted survey home / occupier-based unit |
| Scale | 83,541 | 940 / 43,173 | ~178,000; test 50,843 | City | ~15,000 cases / Greater London |
| Main records | City GIS | Assessor, land use, footprints | Footprints, LiDAR, meters | Benchmarking, assessor | Housing survey / tax, maps, LiDAR |
| Template | 52 use/age | Code vintage × type | 97 prototypes | None: measured EUI | Surveyed features |
| Assignment | Type and year lookup | Type, size, year lookup | Nearest load shape; later, use label and estimated year | By property type | Survey weight / address match |
| Engine | EnergyPlus (UMI) | EnergyPlus | EnergyPlus | Multiplication | Monthly heat balance / EnergyPlus (SimStock) |
| Corrected to | Nothing found | Nothing / substation-summed AMI | Each building's AMI (one factor) | Utility totals | National statistics / meters |
| Best published test | Survey comparison (lead) | None / 14.3% hourly in a new year | R² 0.069, uncalibrated | None | −13% to +20% by age band / not found |
| Hourly output | Yes | Yes | Yes | No | No / possible |
| Team and cost | Not found | Lab; cost not found | Lab, utility, supercomputer | City, two non-profits, consultant; cost not found | University / city contract |

## Where error enters, across cases

| Step | Evidence of size | How to check it |
|---|---|---|
| Joining records | 24% of meters mislocated [S2]; ~97–99% match with address keys and the right unit [S15] | Report match rate by sector; inspect failures |
| Floor area | Correction for unconditioned area moved the slope from 0.71 to 1.0 [S1] | Compare assessor, footprint × stories, and benchmarking areas |
| Building type | Load-only matching missed almost all commercial buildings [S9] | Hand-check a sample *per type*, not overall |
| Vintage | +20% oldest, −13% newest [S13] | Compare error by age band |
| Omitted context | Shade: 3% on baseline, 12.5% on savings [S4] | Test the *change*, not only the baseline |
| True-up | Totals match by construction | Hold back a year, area, or fuel |

## Verdict on the hypothesis

**Mostly supported, with one correction.**

- *"Better spatial detail"*: **supported** for shape and location. Not shown for energy at a given building (R² 0.069 [S1]).
- *"Depends on meters or heavy assumptions"*: **supported.** Every case with a good published fit used meters.
- *"Without either, no more accurate than a weighted library"*: **plausible, not proven.** No case ran both on the same city. The nearest evidence is a review that found no evidence that the amount or type of input data leads to more accurate models, partly because so few studies validate [S7].
- *"City-led analyses are simpler in instructive ways"*: **supported** by Clean Energy DC, which starts from measured local energy. **Not testable** for Zero Cities.
- *Correction (my judgment).* The real divide is not building-by-building versus library. It is **what the model is corrected to, and at what level.** Portland at substation level and Clean Energy DC at city level made the same move.

## What contradicts or complicates the answer

- **The weighted library has the same weakness.** The Cambridge model was checked against national totals [S14], yet diverged by age band [S13]. Choosing a library does not remove the need to test segments.
- **Location is sometimes the point.** Feeder, microgrid, and shading questions need real buildings. A library sample must still be placed on them (Q4, Q9).
- **Chattanooga is not DC.** It is mostly houses, treated as all-electric. DC has row houses, gas heat, and large offices.
- **Good news may not transfer.** Portland's 14% hourly error is for homes summed to substation level, tuned with interval data. It is not an expected error for us.

## Gaps

| Gap | What would close it |
|---|---|
| Boston primary method and validation errors | Client's library access to *Energy* 117:237–250, or allow `bostonplans.org`, which hosts a copy |
| Zero Cities method and DC results | Ask Architecture 2030 or DC's Department of Energy and Environment; or allow `achieving-zero.org` |
| Clean Energy DC's true-up rule | The plan's technical appendix |
| TABULA adaptation method | Allow `iwu.de`: Loga and Diefenbach, 2013 |
| MIT's eight-city study (2023) | Open access, but nature.com and its mirrors were refused |
| Team hours and cost | Not published in anything read; ask the authors |

No talks or videos were opened.

## New questions raised

1. Can DC's benchmarking data set a local intensity *distribution* by type, not just an average?
2. Does the "measured savings are smaller in old homes" pattern hold for DC rowhouses?
3. Would Pepco release hourly load for even five substations, as Portland's utility effectively did?

## Sources

All accessed 2026-12-23.

| # | Title | Author / organization | Type | Date | URL |
|---|---|---|---|---|---|
| S1 | How close are urban scale building simulations to measured data? (*Applied Energy*) | Bass, New, et al., Oak Ridge | Peer-reviewed; manuscript read | 2022 | https://www.osti.gov/servlets/purl/1896993 |
| S2 | Accuracy of a Crude Approach to Urban Multi-Scale Building Energy Models Compared to 15-min Electricity Use | Garrison, New, Adams | Conference (ASHRAE) | 2019 | https://www.osti.gov/servlets/purl/1510590 |
| S3 | Distribution of potential savings from urban-scale energy modeling of a utility | New, Bass, Berres | Conference (Building Simulation) | 2021 | https://www.osti.gov/servlets/purl/1884035 |
| S4 | Automatic generation and simulation of urban building energy models based on city datasets | Chen, Hong, Piette, Berkeley Lab | Peer-reviewed; manuscript read | 2017 | https://eta-publications.lbl.gov/sites/default/files/t_hong_-_automatic_generation_and_simulation_of_urban_building_energy_models_based_on_city_datasets_for_city-scale_building_retrofit_analysis.pdf |
| S5 | Informing electrification strategies of residential neighborhoods with urban building energy modeling | Hong, Lee, Zhang, Li, Sun, Kace | Peer-reviewed; manuscript read | 2025 | https://eta-publications.lbl.gov/sites/default/files/2026-01/informing_residential_electrification_with_ubem.pdf |
| S6 | Building archetype calibration for effective urban building energy modeling | Cerezo Davila, MIT | PhD thesis; **abstract only** | 2017 | https://dspace.mit.edu/handle/1721.1/111487 |
| S7 | On the accuracy of Urban Building Energy Modelling | Oraiopoulos, Howard | Peer-reviewed review; relevant passages read | 2022 | https://discovery.ucl.ac.uk/10162701/1/On%20the%20accuracy%20of%20Urban%20Building%20Energy%20Modelling.pdf |
| S8 | Putting Data to Work: Clean Energy DC case study | Institute for Market Transformation | Non-profit report | c. 2018 | https://cityenergyproject.org/wp-content/uploads/2018/03/PuttingDatatoWork_CleanEnergyDC.pdf |
| S9 | Utility-scale Building Type Assignment Using Smart Meter Data | Bass, New, et al. | Conference (Building Simulation); part read | 2021 | https://www.osti.gov/servlets/purl/1820853 |
| S10 | AutoBEM: A scalable framework for nationwide building energy simulation | Oak Ridge authors | Laboratory; preprint, passages read | 2026 | https://www.osti.gov/servlets/purl/3740812 |
| S11 | Zero Cities Project: reflections report | USDN and partners | Non-profit report | c. 2020 | https://www.usdn.org/uploads/cms/documents/rm_zero_cities_project_report_r3.pdf |
| S12 | Zero Cities Project page | USDN | Non-profit web page | n.d. | https://www.usdn.org/projects/zero-cities-project.html |
| S13 | Comparison of empirical and modelled energy performance across age-bands of three-bedroom dwellings in the UK | Summerfield et al. | Peer-reviewed | 2015 | https://discovery.ucl.ac.uk/id/eprint/1473400/1/1-s2.0-S0378778815302905-main.pdf |
| S14 | A housing stock model of non-heating end-use energy in England verified by aggregate energy use data | Lorimer, UCL | Peer-reviewed | 2012 | https://discovery.ucl.ac.uk/1365652/1/1365652.pdf |
| S15 | Building stock energy modelling in the UK: the 3DStock method and the London Building Stock Model | Steadman et al., UCL | Peer-reviewed | 2020 | https://discovery.ucl.ac.uk/10098329/1/52-1452-1-PB.pdf |
| S16 | Towards Hydrogen Autarky? (building-stock appendix) | arXiv 2510.04669 | Preprint; passages read | 2025 | https://arxiv.org/pdf/2510.04669 |
| S17 | Construction and Control of Validated Highly Configurable Multi-Physics Building Models (TABULA section) | arXiv 2503.08215 | Preprint; passages read | 2025 | https://arxiv.org/pdf/2503.08215 |

Findings cited: Q4 (including its Check), Q9.

## What this means for our model

| Choice | Basis | Status |
|---|---|---|
| Keep the hybrid: real buildings for floor area, location, and type; several library samples for the rest. Do not write our own archetypes | Q4; Cases 1–3 show single templates fail at building level | Supported in direction; our combination is untested |
| Build an annual control table first: benchmarked intensity × assessor floor area, by type | Case 4b | Supported as a method; annual only |
| At true-up, hold measured segments fixed and let uncertain ones absorb the gap; report the implied intensity | Worked example | Judgment |
| Correct at the finest level where real totals exist, and hold back a year or area as a test | Portland; Lorimer | Supported |
| Report error by type *and* age band, never the total alone | Cases 3 and 5a | Supported |
| Discount modelled savings in the oldest homes, or show a range | Case 5a | Direction supported in UK data; size for DC open |
| Correct floor area for unconditioned space | Case 3b | Supported; DC shares open |
| Record match rate, source, and an "imputed" flag for every attribute | Case 5c | Supported |
| Define a unit that splits no occupier, for mixed-use and campus sites | Case 5c | Supported in the UK; fit to DC records open |
| Do not publish single-building results | Oak Ridge's own advice | Supported |
| Skip custom geometry and shading for the city run; reconsider for microgrid sites and rooftop solar | Shade moved savings by a median 12.5% in dense San Francisco | Judgment |
| Request hourly load for a few substations from Pepco | Portland calibrated at that level | Supported as valuable; availability open |

## Check

Independent check, 2026-12-23. This section overrides the body where they differ.

**Verdict: passed with corrections.** The case steps and printed figures are largely accurate. Two statements in the Answer are too broad, one verdict line is contradicted by a source the study cites, and one Boston test result was missed.

**Claims checked.** All 17 sources, and every figure in the case sections except three. S1–S3 and S6–S17 were downloaded afresh. Berkeley Lab's site returned "too many requests" (429) for S4 and S5, so those were read from the researcher's saved copies. Not checkable: MIT's 76 archetypes, Boston's comparison with survey averages, and the TABULA chapter on measured consumption; the study labels all three as search extracts.

**Arithmetic.** Everything reproduces: 565 core-hours; 7,520 runs; +20% and −13%; 3,434 kWh; Lorimer's 2.6% and −3.8% to +5.3%; 158 thousand tons; the Clean Energy DC example. The study kept no scripts, but none of its sums needed one.

### Problems

| # | Claim | Source | What is wrong | Severity |
|---|---|---|---|---|
| 1 | "Every case with a good published fit used meters" (Verdict) | S10, Table 1 | S10 reports aggregate tests of AutoBEM: average total energy error of 2.3% across five cities, and a mean bias of 10.9% for Chicago (1.1% after outliers were removed). It describes no calibration for either. The study cites S10 but omits this. Aggregate fit without calibration looks possible; building-level fit does not. The Chicago figure has its own caveats (see Q12's Check) | Changes a verdict line |
| 2 | "All five cases take the same four facts about each building … and let a template supply the rest" (Answer) | S3, S8, S13; study's own table | True of Boston, San Francisco, and the 2022 Chattanooga test. The utility model took type and age from meter load shape. Clean Energy DC used only type and floor area, with no template. The Cambridge Housing Model used surveyed homes | Changes the Answer's opening |
| 3 | "The published fixes came from meters" (Answer) | S1 | Chattanooga's 2022 slope fix (0.71 to 1.0) used *national survey shares* of conditioned area. Meters only tested it. This is a public-data correction, which is good news for us | Changes the Answer |
| 4 | Boston: "Corrected to: nothing found"; test is "survey comparison (lead)"; "not a calibration" | S7, Table 2 | The review the study cites lists the 2016 Boston paper: calibration "bespoke", external validation, annual error 5–94% in aggregate and 5–20% for single buildings. The review does not explain the ranges | Changes a table row |
| 5 | Portland: "Meters were not matched to individual homes" | S5 | The paper contradicts itself. Its method says meters "were mapped to each building by the location proximity, and aggregated at substation level"; its limitations say they were not mapped to specific homes. Calibration at substation level is not in doubt | Minor |
| 6 | "Each meter goes to the nearest building by coordinates" | S2, S3 | Neither paper states a nearest-building rule; they say GPS coordinates can be used to map meters. The 24% is meters needing coordinate correction *or* proper registration, not "mislocated" | Minor |
| 7 | Conditioned-area correction "fixed the overall slope" | S1 | Only the pooled slope. Residential is still 2.63 and warehouse 11.6. The paper does not say whether its by-type slopes are before or after correction; the study's table should say so | Minor, but misleading |
| 8 | "Printed sensitivity 0.05%" | S9 | Impossible as printed: with about 20 commercial buildings in 100, one hit is about 5%. Probably 0.05 as a fraction (my inference). Also omitted: a random forest on the same data found 78.9% of commercial buildings but had lower overall accuracy (62%) | Minor |
| 9 | Lorimer step 1: "Fit a regression on metered survey homes" | S14 | Omits a step a learner needs: 1996-survey meter readings were first rescaled to 2008 using household electricity *bills*. The regression used 2,002 homes, unweighted. The 5% filter reduces electric heating; it does not exclude it | Minor |
| 10 | Shading: savings overstated by a median 12.5% | S4 | Applies only to the package of all five measures, which includes new windows. The 5th–95th percentile range is 0.8% to 41.8% | Minor |
| 11 | "Individual results will not match real consumption" | S4 | The paper says "would not *exactly* match" | Minor |
| 12 | Cambridge: 18% with "eight plus customization" | MIT record 1721.1/100355 | The 18% is the fourth version, which also adds probability distributions for unknown inputs | Minor |

### Reasoning weaknesses

- **Shading advice runs against its evidence.** The last table cites the 12.5% effect as the basis for *skipping* shade. The authors conclude shade is "very important", especially for retrofits. Skipping may be a fair cost choice, but the evidence argues against it.
- **"Hold measured segments fixed" is overstated.** Benchmarked intensity × assessor area is not measured energy. It carries floor-area error and extends intensity from reporting buildings to the whole type. Give each segment an uncertainty and spread the gap accordingly; treat none as error-free.
- **Floor-area correction may double count.** S1's correction applies to *simulated* energy that assumed fully conditioned space. It should not be applied to benchmarked intensities, or to a library that already models unconditioned space. The last table does not say this.
- **The older-homes finding needs its caveats.** It rests on 22 volunteer homes, and gas use was regression-adjusted to 2011 weather, not simply metered. The standard error is ±1,650 kWh, so the gap is about two standard errors. In support, the authors report the same pattern in national data (NEED).
- **The R² of 0.069 has non-model causes too.** The sample kept near-zero meters and compared all-electric models with buildings that may burn gas. It shows poor building-level prediction *with these inputs*, not a ceiling for the method.
- **S10's −32% can mislead.** S1 says the models *over*-predicted before correction. S10's sign is therefore probably measured relative to simulated (my inference). Do not read it as under-prediction.
- **Illustrative numbers** are labelled and none is used as evidence. The true-up advice rests only on the invented example, and is marked "judgment".

### Six-part standard

Purpose, steps, worked examples, and error sources are present for most cases. **Missing:** what each case takes in skill and time (cost is noted as unpublished), and a "cannot do / common misuse" entry for Boston, San Francisco, and the UK cases. Boston, Zero Cities, and TABULA remain outlines, as the study says.

### New evidence from newly reachable sources

- **Boston test ranges:** problem 4. https://discovery.ucl.ac.uk/10162701/
- **Uncalibrated aggregate tests of AutoBEM:** problem 1. https://www.osti.gov/servlets/purl/3740812
- **Still closed.** The MIT thesis record opens, but its PDF redirects to a refused host (`cf003.cdn.4science.cloud`). `achieving-zero.org` is still refused.
- **Zero Cities:** USDN's page links a "project-methodology" page and a "data" page on `achieving-zero.org`. It also says a webinar (Session 3) showed a do-it-yourself stock method and tool with Minneapolis. Allowing that one host is the best next step. New Buildings Institute's project page covers codes only. https://www.usdn.org/projects/zero-cities-project.html

### What the synthesis may rely on

- Chattanooga: R² 0.069 for uncalibrated building-level annual electricity, and the authors' advice to read results in aggregate.
- Portland: 14.3% hourly and 7.1% daily mean difference in a held-out year, at substation level, after tuning to meters.
- Clean Energy DC's method as described: local intensity × floor area, then trued up. Annual only; the true-up rule is unknown.
- UK evidence that oldest homes are over-predicted: direction only.
- Lorimer as a precedent for testing against public small-area totals.
- Error should be reported by segment, not only in total.

### What it must not rely on

- That a good aggregate fit requires meter calibration, or that every fix came from meters.
- That all cases share one input recipe.
- "Boston was never calibrated or tested."
- The 12.5% shading figure as support for leaving shade out.
- Benchmarked segments as error-free in a true-up.
- Any size of savings discount for DC rowhouses.
- Any statement of how Zero Cities assigned energy to buildings.
