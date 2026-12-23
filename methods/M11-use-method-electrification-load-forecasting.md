# M11 — Forecasting electrification load and its grid impact

**Prompt:** `prompts/M11-use-method-electrification-load-forecasting.md`
**Date:** 2026-12-23
**Check status:** passed with corrections

## Answer

The common method has nine steps. Fix the weather the grid must survive; set a
weather-normalized base load; strip out existing electric heating and
charging; count equipment by place and year; turn each count into hourly load
with temperature-dependent physics; add the pieces hour by hour; repeat over
many weather years; allocate to substations and feeders; and compare each hour
with the seasonal equipment rating.

The working hypothesis is **supported**. Backup heat has the largest
documented effect. In one New England study, giving the same undersized heat
pumps electric resistance backup instead of the existing fuel system raised
the range of peaks across 20 weather years from 16–20 GW to 33–57 GW [S10].
Two additions matter. The base load and its growth can count for as much as
electrification. And the pass or fail result depends on using winter equipment
ratings.

For DC, one finding needs action: the coldest hour in Brattle's 2025 Pepco
study was 16°F [S1]. PJM (the regional grid operator) lists an average winter
minimum of 13.0°F at the same airport [S6]. The study's winter peak may
therefore reflect a milder than average winter, not the 1-in-10 winter Pepco
plans for.

## Confidence

- **High** on the sequence of steps and on what drives winter peak. The two
  Brattle studies, PJM, ACEEE and MIT show the same structure, read in their
  own method sections.
- **Medium** on why studies differ. No one has rerun them on common inputs;
  the explanations are inferred from their stated methods.
- **Low** on any DC kW-per-home value. No metered DC heat pump data was found.

## Terms

| Term | Meaning here |
|---|---|
| Coefficient of performance (COP) | Heat delivered ÷ electricity used. Resistance heat is 1.0 |
| Balance point | Outdoor temperature below which the heat pump alone cannot meet the load |
| Backup heat | Electric resistance coil, or a retained furnace ("hybrid"), used below the balance point |
| Design temperature | The cold temperature equipment is sized for. The "99%" value is exceeded in all but about 88 hours a year [S8] |
| 1-in-2 and 1-in-10 peak | Peaks from the median and 90th-percentile weather. Also written 50/50 and 90/10 |
| Coincident peak | Highest load of a group at one moment. It is lower than the sum of individual peaks; the ratio is the coincidence factor |

## The method, step by step

### Step 1. Choose the weather the answer must hold for

- **In:** 20–30 years of hourly weather from the local station.
- **Do:** either pick one real year as a proxy, or run every year and take
  percentiles.
- **Out:** a 1-in-2 case and a 1-in-10 case.

**The proxy-year method.** Brattle reports that Pepco plans to a 90/10 year,
which over 30 years means a 10°F minimum and a 101°F maximum. It used 2024 as
its weather year, with a 16°F minimum, and called that "reasonably" close [S1].

**The rotation method.** PJM runs 31 years of weather, each shifted by up to
six days either way so that cold snaps land on different weekdays. That gives
403 simulated peaks per forecast year. The median is the 50/50 peak and the
90th percentile is the 90/10 peak [S6].

**Where error enters.** Electrification makes load steeper against
temperature, so the choice of year matters more each year. In New England,
the gap between the mildest and harshest of 20 weather years grew from 3.0 GW
today to 10.9 GW under high electrification [S10].

**Common misuse.** Using a typical-year weather file for a peak. ResStock's
2024.1 dataset uses such a file (TMY3) [S9]. It suits annual energy, not a
1-in-10 peak (judgment).

### Step 2. Build a weather-normalized base load

Weather normalization asks what the load would have been under standard
weather. The arithmetic for a winter peak:

1. Take each winter weekday's peak load, *P*, and that day's temperature, *T*.
2. Fit *P = a + b × max(0, T₀ − T) + day-type terms*. *T₀* is the temperature
   where heating starts; *b* is MW per degree.
3. Put the 1-in-2 or 1-in-10 temperature from step 1 into the fitted equation.

This is the simple textbook form (unverified recollection of general
practice). PJM's version is hourly and adds wind, cloud, lagged temperature
and 10- and 28-day averages of heating degree days, because a long cold spell
raises load beyond what one hour's temperature explains. It then reruns the
whole weather history and takes the median as the normalized peak [S5, S6].

**Then grow it.** Brattle scaled each feeder's 2024 hourly shape to Pepco's
ten-year forecast, then extended it to 2040 with customer growth [S1].

**Where error enters.** Growth can dominate. Brattle's base case grows 557 MW
by 2040 before any new electrification; electrification adds 540 MW [S2].

### Step 3. Remove the electric heating and charging already there

Skip this and existing electric heat is counted twice. Subtract modelled
existing heating, water heating and vehicle load from the measured load; what
remains is the base. Brattle did this with **system-average** equipment shares
on every feeder, because feeder-level shares were not available [S1].

**Where error enters.** A feeder with many electrically heated apartments gets
too little heating removed, and one with gas rowhouses gets too much
(judgment). In DC the stakes are real: about 26% of homes and 29% of
commercial customers heat with resistance [S1]. Converting them to heat pumps
**lowers** winter peak.

### Step 4. Set equipment counts by year and place

Count = customers × share with each technology. Q6 covers adoption methods.
Two placement rules matter here:

- **Uniform share.** Brattle gave every feeder the same share, arguing that
  places converge as adoption nears 100% [S1]. That is reasonable at 90% and
  weak at 20% (judgment).
- **Local share.** Needed for partial adoption, because clusters create the
  first overloads (Q6).

### Step 5. Turn heat pumps into hourly load

This is the crux. For each building type and hour:

1. **Heat needed:** *Q = UA × (65 − T)*. *UA* is heat loss per degree. ACEEE
   uses this form, with one heat-loss value per surveyed building [S7].
2. **Heat pump capacity at this temperature:** *K(T) = rated capacity ×
   retention(T)*.
3. **Split the load:** heat pump supplies *H = min(Q, K)*; backup supplies
   *A = Q − H*.
4. **Electricity:** *kW = H ÷ (3.412 × COP(T)) + A ÷ 3.412*, with heat in
   kBtu per hour. For a hybrid, drop the last term and add its fuel use. Below
   a hybrid's switch-over temperature, *H* is also zero. ACEEE adds 6% for
   defrost [S7].

ResStock's 2026 cold-climate heat pump measure gives usable curves [S9b]:

| Outdoor temperature | 47°F | 17°F | 5°F | −15°F |
|---|---|---|---|---|
| Capacity, as a share of rated (maximum speed) | 1.03 | 0.77 | 0.69 | 0.51 |
| COP (maximum speed) | 3.37 | 2.33 | 1.98 | 1.49 |

**Choices the modeller makes, and how much they matter**

| Choice | Options used | Published effect |
|---|---|---|
| Sizing | To the cooling load, or to "max load" (heating and cooling) [S9, S9b] | Cooling-based sizing raised national grid reinforcement cost 21%; 33% in cold zones [S11] |
| Backup type | Resistance, or retained fuel system | Peak range 33–57 GW against 16–20 GW, same scenario [S10] |
| Backup logic | Supplement the heat pump (steps 1–4), or switch fully to resistance below a set temperature [S7] | Full switch gives a sharper cliff (judgment) |
| Efficiency | Cold-climate target, or today's typical unit | 25% higher reinforcement cost with today's [S11] |
| Overnight setback | None, or lowered then recovered at dawn | 31% higher reinforcement cost [S11] |
| Envelope | None, or retrofit | Average 8.5 GW lower peak in the high case [S10] |

Sizing, efficiency and setback **compound**: together they raise reinforcement
cost 87% [S11].

**How wrong the curves can be**

- In 43 metered northeastern homes, seasonal COP averaged 2.34, 30% below
  the rated value [S12].
- In 12 homes metered by NREL, compressor-only seasonal COP averaged 2.5.
  Resistance use exceeded 40% of compressor energy at 5 of 11 all-electric
  sites, through undersizing, defrost, setback recovery and control faults
  [S8].
- ResStock does not model resistance heat used during defrost, and assumes the
  backup coil adjusts perfectly [S9b]. Both are likely to understate peak
  (the first is stated by the source for backup use; the second is judgment).
- In the other direction, steady-state design calculations overstate load.
  Simulated heating load was well below the design-method figure in Albany
  across most temperatures, though the two met at very low temperatures [S13].

**Check to run.** Compare modelled kW per home with metered homes. The same 43
homes averaged 2.77 kW at 17°F in New York and 3.11 kW at 14°F in
Massachusetts, for whole-home systems over a three-day cold spell [S12].

### Step 6. Turn vehicles into hourly load

*Daily kWh = miles per day ÷ miles per kWh × cold-weather factor*, spread over
the day with a charging shape.

- Brattle's 2040 inputs imply about 7 kWh per vehicle per day (my arithmetic:
  627 GWh ÷ 245,530 vehicles ÷ 365) [S1].
- Cold can change energy per mile by up to 50%. NREL notes that its model
  underestimates use at low temperatures [S14].
- **Unmanaged case:** charge on arrival. ResStock's version assumes drivers
  plug in as soon as they get home, which lands on the evening peak [S15].
- **Managed case:** Brattle cut charging by 50% in 6–9 a.m. and 2–7 p.m. and
  moved it to other hours [S1].

Vehicles add little to a morning winter peak [S2], but this depends on the
shape. DOEE's "maximum delay" strategy finishes charging by morning [S3].
Shifting charging overnight could push it into the heating peak in an
electrified neighborhood (judgment). Test it.

### Step 7. Add diversity once, and only once

Homes do not peak together. In a UK trial of 700 heat pumps, one unit peaked
at 4 kW, while 100 or more averaged 1.7 kW each at the group peak (reported
in [S16]; original not opened).

There are two valid ways to include this:

- **Average-home physics** (step 5). The result is already a group average.
  Apply no further factor.
- **Many simulated homes** with varied schedules, summed hour by hour.
  Diversity appears by itself. Use this below neighborhood scale.

**Common misuses.** Multiplying average-home load by a coincidence factor,
which discounts twice. Adding nameplate ratings, which ignores diversity: in
submetered homes, a central heat pump raised the home's own peak by a median
of 59% of the unit's maximum [S16]. And borrowing a mild-weather factor for a
design day, when most units run at once (judgment).

### Step 8. Allocate to substations and feeders

Q9 covers mapping. Three rules are in use:

| Rule | Used by | Weakness |
|---|---|---|
| New load in proportion to each feeder's existing load | DOEE [S3] | An office feeder attracts home heating load (judgment) |
| Customer counts × system-average shares, added to measured feeder shape | Brattle [S1] | Misses local heating fuel and home size |
| Load built from the buildings on each feeder | Our proposed route (Q9) | Needs a building-to-feeder table |

Add profiles **hour by hour**. Adding separate peaks overstates the total when
they fall at different times, as evening base load and morning heating do.

### Step 9. Compare with ratings

*Loading = hourly load ÷ seasonal normal rating.* Brattle flags any asset
above 100% in any hour [S1]. Equipment carries more in cold weather, so winter
ratings are higher. DOEE's screen first showed Feeder 14009 overloaded; the
overload disappeared once Pepco's winter rating was used [S3]. Also test the
emergency case, where one feeder must pick up a neighbor's load. DOEE tested
three feeders this way and found neighbors could not always carry it [S3].

## Worked example (illustrative)

**Neighborhood:** 1,000 homes; 750 heat with gas, 250 with resistance. Design
morning at 7 a.m., 10°F. Every home converts to a heat pump.

**Assumed inputs.** Heat loss 0.5 kBtu per hour per °F. Other load 1.0 kW per
home, including 0.3 kW of furnace fan in gas homes. New water heating 0.2 kW.
500 vehicles at 7 kWh a day, 30% cold penalty, 3% of charging in this hour.
Heat pump curves are from [S9b], interpolated; the rest is invented.

| Step, per home | A: cold-climate, 3 tons | B: standard, 1.5 tons, sized for cooling |
|---|---|---|
| Heat needed: 0.5 × (65 − 10) | 27.5 kBtu/h | 27.5 kBtu/h |
| Capacity at 10°F: rated × 0.72 | 36 × 0.72 = 25.9 | 18 × 0.72 = 13.0 |
| COP at 10°F | 2.13 | 1.81 (15% lower, assumed) |
| Heat pump electricity | 25.9 ÷ 3.412 ÷ 2.13 = 3.58 kW | 2.10 kW |
| Backup electricity | 1.6 ÷ 3.412 = 0.46 kW | 14.5 ÷ 3.412 = 4.26 kW |
| **Heating total** | **4.0 kW** | **6.4 kW** |

| Neighborhood, kW | Today | A | B |
|---|---|---|---|
| Other load | 1,000 | 1,000 | 1,000 |
| Less furnace fans (750 × 0.3) | – | −225 | −225 |
| Existing resistance heat (250 × 8.06) | 2,015 | 0 | 0 |
| Heat pumps | – | 4,033 | 6,362 |
| Water heating | – | 200 | 200 |
| Vehicles (500 × 0.27) | – | 137 | 137 |
| **Peak at 10°F** | **3,015** | **5,145** | **7,474** |
| Peak at 13°F | 2,905 | 4,554 | 6,903 |
| Peak at 16°F | 2,795 | 4,232 | 6,334 |

What the example shows:

- **Equipment choice moves the peak by 45%** for the same homes and weather.
- **Weather choice matters more after electrification.** Going from 16°F to
  10°F adds 8% today, 22% in A and 18% in B.
- **A flat seasonal COP hides the problem.** At COP 3.0 with no backup, the
  peak would be about 3,800 kW, half of case B.
- **Rated curves flatter the result.** If case A performs 30% below its curve,
  its peak becomes about 6,680 kW.
- **Envelope work helps B more.** A 10% cut in heat loss saves about 620 kW in
  A and 810 kW in B.
- **Hybrids remove the peak.** With all homes on fuel at 10°F, load is roughly
  1,300 kW, below today's.
- **Sanity check:** case A at 17°F gives 3.0 kW per home, close to the 2.77 kW
  metered at that temperature [S12]. The homes differ, so this shows
  plausibility only.

For scale, one new 13 kV feeder in Brattle's study has a summer normal rating
of 8.5 MVA [S1].

## From the same forecast: energy, emissions and gas

Run the same hourly results over a normal year, not the design year.

1. **Electricity change** = new heat pump, water heater and vehicle kWh, less
   removed resistance and fan kWh.
2. **Gas saved** = heat delivered ÷ old furnace efficiency.
3. **Emissions change** = gas saved × 53.06 kg CO₂ per MMBtu, less electricity
   change × a long-run marginal factor (Q11 sets which one; read its Check).
4. **Gas system effect.** Report annual throughput and design-day demand
   separately. Hybrids cut the first and leave much of the second, so the gas
   network and its fixed costs remain. E3 presents this as a benefit, since
   more customers share the cost [S17]; it also means the network cannot be
   retired (judgment).

*Illustrative, same neighborhood, 40 MMBtu of heat per home a year, seasonal
COP 2.8, furnaces 80% efficient:* gas falls 37,500 MMBtu (1,990 t CO₂).
Electricity rises 3,140 MWh in former gas homes and falls 1,884 MWh in former
resistance homes, a net 1,256 MWh. At an illustrative 257 kg per MWh, that is
323 t, for a net saving near 1,670 t a year.

## Why published peak forecasts differ

| Study | Electrification and year | Weather | Heat pump assumption | Peak result | Main reason it differs |
|---|---|---|---|---|---|
| DOEE Roadmap, 2023 [S3] | 13% or 32% of existing buildings, plus new; 2032 | "Worst-case" day; temperature not found | Average seasonal COP 3.0 where nothing else is upgraded; hourly variation and backup not described in the parts read | Winter does not pass summer citywide; 14 substations do shift. No substation over capacity | Low adoption, efficiency included, short horizon |
| Brattle for Pepco, 2021 [S4] | 95% of building fuel; 2050 | 2018 as 90/10 proxy | Hourly COP by temperature; gas-based hourly heating shape | About 3,200 MW, winter morning | Longer horizon, flat or falling base load |
| Brattle for Pepco, 2025 [S1, S2] | 90% heat pumps, 73% of light vehicles; 2040 | 2024; 16°F minimum | Hourly COP blended with resistance below 32°F; daily heat follows degree days | +1,097 MW (+52%); winter +61%, summer +41% | Strong base growth; mild winter minimum |
| New York (NYISO data, used by Brattle), 2025 [S18] | Over 60% of homes; 2040 | Not stated in the parts read (NYISO "Policy" scenario) | Not stated in the parts read | Winter +91%, summer +12%, from 2023 | Colder upstate; efficiency and solar hold summer down |
| New England, ACEEE, 2021 [S7] | 1.46 million homes, or all; 2040 | January 2019 polar vortex | COP falls with cold, then full switch to resistance | 20 GW → 33.5 GW, or 67 GW | Extreme event plus full resistance switch, no envelope work |
| New England, MIT, 2024 [S10] | About 80% of homes; scenarios based on the Massachusetts climate plan; 2050 | 20 weather years | Winter-sized, or summer-sized with existing fuel backup | Residential peak 56–158% above reference | Range is weather; hybrids keep it lower |
| NREL Electrification Futures, 2018 [S19] | National high case; 2050 | 2012, by county degree days | Regressions on building simulations; backup in very cold hours | 1,111 GW, 33% above reference | National coincident peak; some vehicle flexibility built in; one weather year |

These figures use different bases (system, sector, region) and cannot be
ranked against one another.

### Two cautions on the DC studies

- **DOEE's 3,650 MW is not a forecast of Pepco's peak.** It comes from
  building models that DOEE says "should not be used for predictive purposes"
  because no hourly meter data was available. The substation results use
  Pepco's measured loads plus only the modelled **increase** [S3]. That
  helps explain the anomaly raised in Q6, though not why the model runs high. The change is usable; the level is not.
- **Brattle's 2025 growth rate and total do not reconcile.** Growth of 52% over
  16 years is 2.65% a year, but the report states 2.3% [S2]. Its implied 2040
  peak is about 3,210 MW from the first figure and 3,040 MW from the second
  (my arithmetic). Ask before using either as a control total.

**Effect of the 16°F minimum (my estimate).** Scaling a cold-climate unit from
16°F to 10°F raises heat needed by 12% and lowers COP by about 8%, so heating
electricity rises about 21%. At 13°F it is about 10%. Units with resistance
backup would rise more. This applies to the heating part only, not the total.

## What contradicts or complicates the answer

- **Weather mattered less in one study.** A national study found that switching
  to projected 2050 weather cut grid cost by 8% [S11]. That compares climates,
  not mild and harsh winters, so it does not contradict step 1.
- **Household peaks can fall.** In 9,093 Vermont homes, median household peak
  rose only 0.20 kW after a cold-climate heat pump was added [S16]. Whether
  those units served the whole home, and what backup was present, is unknown.
  It is weak evidence for full conversion.
- **The 13.0°F figure is an average, not a median,** and PJM does not define it
  in the parts read. It is strong enough to question the 16°F year, not to
  restate Brattle's peak.
- **A better base load beats a better model.** Measured feeder load carries
  local detail no model will match, but it is not public for DC (Q9).

## What this method cannot do

- Predict who adopts or when (Q6).
- Give a trustworthy peak for one transformer from average profiles.
- Show voltage problems; that needs a power-flow model (Q9).
- Validate itself. No study read here tested an electrified winter peak
  forecast against what later happened.

## What it takes

| Need | Source | Effort (judgment) |
|---|---|---|
| 30 years of hourly weather | Public airport station records | Small |
| Base load | Substation peaks (Q9); PJM zone load as shape | Medium |
| Heat pump profiles | ResStock and ComStock runs, or the step 5 equations | Small for equations; medium for custom runs |
| Ratings by season | Pepco; not confirmed public | Data request |
| Skill | Regression, building physics, Python | One analyst |

## Gaps

- **Not reachable:** the Maryland PSC electrification study (nearest neighbor
  to DC), ISO New England's heating forecast method, NYISO's building
  electrification method, National Grid's Massachusetts peak forecast, and
  DC OPC's electrification study. Hosts www.psc.state.md.us, www.iso-ne.com,
  www.nyiso.com, www.mass.gov and opc-dc.gov are blocked by this session's
  network settings. The New York and Massachusetts rows therefore rest on
  Brattle and MIT, not on the utilities' own methods.
- **Vehicle coincidence per home.** No opened source gave a measured US value.
- **Heat pump COP source.** Brattle's curve comes from Gibb et al. (*Joule*,
  2023), which was not opened.
- **DC metered heat pump load.** None found. Pepco class load data for electric
  heating customers, or a small metering sample, would close it.
- **Brattle questions for Pepco:** the winter percentile of 2024, and the
  growth-rate mismatch.

## New questions raised

1. What was the winter 2024 percentile at Reagan National, by daily average as
   well as by hour? Weather records would settle it.
2. Will Pepco share winter normal and emergency ratings by substation?
3. At what adoption level does overnight managed charging start to collide with
   morning heating on residential feeders?

## What this means for our model

| # | Method choice | Status |
|---|---|---|
| 1 | Run many weather years and report 1-in-2 and 1-in-10; never a single typical year | Supported [S5, S6, S10] |
| 2 | Test 10°F, 13°F and 16°F mornings for DC | Judgment, from [S1, S6] |
| 3 | Use measured or published load as the base; let the model supply only the change | Supported [S1, S3]; agrees with Q5 |
| 4 | Remove existing electric heating before adding new, using local fuel shares | Supported [S1]; local shares are judgment |
| 5 | Model heating as heat needed, capacity, COP and backup, each by temperature | Supported [S7, S9b, S12] |
| 6 | Carry four heat pump states: cold-climate sized to load; standard sized to cooling with resistance; hybrid; heat pump plus envelope | Supported by effect sizes [S10, S11]; the set is judgment |
| 7 | Add a field-performance case with COP 30% lower | Judgment, from [S12] |
| 8 | Do not take peak from ResStock profiles without a check on defrost, setback and weather file | Supported [S9, S9b] |
| 9 | Run charge-on-arrival, managed, and finish-by-morning vehicle cases | Judgment, from [S1, S3, S15] |
| 10 | Get diversity from summed profiles; apply no extra factor | Judgment, from [S16] |
| 11 | Sum hour by hour and compare with seasonal ratings, normal and emergency | Supported [S1, S3]; DC ratings open |
| 12 | Use Brattle's and DOEE's DC results as comparison tests, not calibration targets | Judgment |

**What our model must supply to each step**

| Step | Model output required |
|---|---|
| 1–2 | Weather library by year; temperature response of the base load |
| 3–4 | Heating fuel, equipment and vehicles by building, segment, area and year |
| 5 | Heat loss per building type; capacity and COP curves; backup type; switch-over temperature |
| 6 | Daily vehicle energy by area; three charging shapes |
| 7–8 | 8,760-hour load per segment and state, tagged to substation and, where possible, feeder |
| 9 | Hourly loading against seasonal ratings, with hours over limit and size of overload |
| Planning outputs | Annual electricity and gas change, gas design-day change, emissions |

## Sources

All were opened as downloaded text and read in the relevant parts, not cover
to cover. S16 is also the source for the UK trial it reports.

| # | Title | Author / organization | Date | Type | URL | Accessed |
|---|---|---|---|---|---|---|
| S1 | An Assessment of Electrification Impacts on the Pepco DC Distribution System, Vol. II: Technical Appendix | Brattle, for Pepco | Oct 2025 | Industry; regulatory filing | https://www.brattle.com/wp-content/uploads/2025/11/An-Assessment-of-Electrification-Impacts-on-the-Pepco-DC-Distribution-System-Techncial-Appendix.pdf | 2026-12-23 |
| S2 | Same study, Summary Report | Brattle, for Pepco | 2025 | Industry; regulatory filing | https://www.brattle.com/wp-content/uploads/2025/11/An-Assessment-of-Electrification-Impacts-on-the-Pepco-DC-Distribution-System-Summary-Report.pdf | 2026-12-23 |
| S3 | Strategic Electrification Roadmap for Buildings and Transportation in the District of Columbia (public version) | DC Department of Energy and Environment | Apr 2023 | Government; regulatory filing | https://doee.dc.gov/sites/default/files/dc/sites/ddoe/page_content/attachments/Strategic%20Electrification%20Roadmap-reducedsize.pdf | 2026-12-23 |
| S4 | An Assessment of Electrification Impacts on the Pepco DC System | Brattle, for Pepco | Aug 2021 | Industry; regulatory filing | https://www.brattle.com/wp-content/uploads/2021/09/An-Assessment-of-Electrification-Impacts-on-the-Pepco-DC-System.pdf | 2026-12-23 |
| S5 | PJM Manual 19: Load Forecasting and Analysis (sections 3, 4) | PJM | Revision 39, Jun 2026 | Industry; grid operator manual | https://www.pjm.com/-/media/DotCom/documents/manuals/m19.pdf | 2026-12-23 |
| S6 | 2026 Long-Term Load Forecast Supplement (simulation section); 2026 Load Forecast Report (Pepco zone page) | PJM | 2026 | Industry; grid operator | https://www.pjm.com/-/media/DotCom/planning/res-adeq/load-forecast/load-forecast-supplement-2026.pdf ; https://www.pjm.com/-/media/DotCom/library/reports-notices/load-forecast/2026-load-report.pdf | 2026-12-23 |
| S7 | Demand-Side Solutions to Winter Peaks and Constraints (U2101) | Specian, Cohn, York, ACEEE | 2021 | Industry research, non-profit | https://www.aceee.org/wp-content/uploads/2026/05/o-z/u2101.pdf | 2026-12-23 |
| S8 | Field Validation of Air-Source Heat Pumps for Cold Climates | Winkler, Ramaraj, NREL | May 2023 | Laboratory | https://docs.nlr.gov/docs/fy23osti/84745.pdf | 2026-12-23 |
| S9 | ResStock Dataset 2024.1 Documentation | NREL | 2024 | Tool documentation | https://docs.nlr.gov/docs/fy24osti/88109.pdf | 2026-12-23 |
| S9b | ResStock Measure Documentation: Cold Climate Air-Source Heat Pump | White, Parker, NLR | May 2026 | Tool documentation | https://docs.nlr.gov/docs/fy26osti/96413.pdf | 2026-12-23 |
| S10 | Cost-effective Planning of Decarbonized Power-Gas Infrastructure to Meet the Challenges of Heating Electrification (v3) | Khorramfar, Santoni-Colvin et al., MIT | Sep 2024 | Preprint | https://arxiv.org/pdf/2308.16814 | 2026-12-23 |
| S11 | Distribution Grids May Be a Barrier to Residential Electrification | Priyadarshan, Crozier, Baker, Kircher | n.d. | Preprint | https://arxiv.org/pdf/2410.04540 | 2026-12-23 |
| S12 | Winter Is Coming: Is the Northeast Ready for Residential Electrification? (ACEEE Summer Study) | Amero et al., Cadmus | 2022 | Conference | https://www.aceee.org/wp-content/uploads/2026/10/winter-is-coming-is-the-northeast-ready.pdf | 2026-12-23 |
| S13 | Design Heating and Cooling Load Calculation Versus Building Load Simulation for Cold Climate Heat Pumps: Understanding the "Gap" | NREL, for US Department of Energy | n.d. | Laboratory | https://docs.nlr.gov/docs/fy25osti/90544.pdf | 2026-12-23 |
| S14 | Highly Resolved Projections of Passenger Electric Vehicle Charging Loads for the Contiguous United States | Yip et al., NREL | Jun 2023 | Laboratory | https://docs.nlr.gov/docs/fy23osti/83916.pdf | 2026-12-23 |
| S15 | ResStock Measure Documentation: Electric Vehicle Adoption With Level 2 Charging | White et al., NLR | 2026 | Tool documentation | https://docs.nlr.gov/docs/fy26osti/94460.pdf | 2026-12-23 |
| S16 | HVAC Heat Pump Upgrades and Their Impact on Household Maximum Power Demand | Less, Walker, Berkeley Lab | Aug 2024 | Laboratory; conference | https://eta-publications.lbl.gov/sites/default/files/2024-12/aceee_2024_heat_pumps_and_peak_power.pdf | 2026-12-23 |
| S17 | Debunking the Myths of Hybrid Heat Pumps (ACEEE Summer Study) | Landman et al., E3 | 2024 | Conference | https://www.aceee.org/wp-content/uploads/ssb2024/20240722163133624_dbffa54e-2033-4535-bbcc-ffa2bbbaa7cb.pdf | 2026-12-23 |
| S18 | New York's Grid Flexibility Potential, Vol. I: Summary Report | Brattle | 2025 | Industry | https://www.brattle.com/wp-content/uploads/2025/02/New-Yorks-Grid-Flexibility-Potential-Volume-I-Summary-Report.pdf | 2026-12-23 |
| S19 | Electrification Futures Study: Scenarios of Electric Technology Adoption and Power Consumption for the United States | Mai et al., NREL | 2018 | Laboratory | https://docs.nlr.gov/docs/fy18osti/71500.pdf | 2026-12-23 |

## Check

**Checker:** independent source-checker, 2026-12-23. **Verdict: passed with
corrections.** The nine steps, the hypothesis, and both flags on Brattle's 2025
study hold. Three things need correcting before use: 10°F is not a 1-in-10
morning for DC in the weather records; the 30% field shortfall is overstated
as used; and the average-home shortcut understates backup heat.

**Claims checked:** the figures in the Answer, steps 1 to 9, the study table
and both cautions, by targeted search of 19 of the 20 sources (S1 to
S15 and S17 to S19, counting S9 and S9b separately). Sources were not read
cover to cover. The worked example and the emissions example were
recomputed in full. **Not checked:** S16 (Berkeley Lab refused every download),
so the UK trial (4 kW against 1.7 kW), the 59% median and the 0.20 kW Vermont
figure are unverified here. The New York and national study cells on heat pump
method were only partly checked.

### The two flags on Brattle's 2025 Pepco study

**(a) Mild weather year: holds, and is stronger than the study says.**

- Brattle's appendix (p. 14) says Pepco's 90/10 year means 10°F and 101°F, that
  2024 reached 16°F and 103°F at Reagan National, and that 2024 "corresponded
  reasonably closely to various 90/10 year metrics". Page 25 confirms 16°F was
  "the coldest modeled hour". The summer side does meet Pepco's 90/10 value.
- PJM's Pepco page (report p. 21) lists "Avg Winter Min Temp 13.0", under
  "Weather - Annual Average 1994-2024". The weather station is Reagan National.
  PJM does not define the term.
- NOAA daily records for that station settle the open question. The mean annual
  minimum for 1994–2024 is 12.8°F and the median 14.0°F. **22 of the 31 years
  were colder than 2024.** 2024 also had fewer heating degree days than 29 of
  the 31 years.
- **The 10°F figure is doubtful too.** 11 of the 31 years reached 10°F or lower,
  so it is nearer 1-in-3. The 90th-percentile cold year is about 6°F. Brattle
  dates its 10°F to 6 February 1996; NOAA shows 5°F the day before. Hourly and
  daily-minimum readings can differ by a degree or two, which does not close
  this gap.
- **The effect on Brattle's peak is less certain than the flag implies.**
  Brattle spreads annual heat need over days in proportion to degree days. In
  mild 2024 the coldest day held 1.33% of the year's degree days, against a
  median of 1.20%. If the annual heat need reflects a normal year, this offsets
  part or all of the mild day for heat need, though not for heat pump
  efficiency or the measured base load. The report does not make clear which it
  reflects. "May reflect a milder than average winter" is fair; no
  size should be attached to it.

**(b) Growth figures: holds, and the report's own chart sides with 2.3%.**

- Summary report p. 18 gives +1,097 MW, "52% growth relative to 2024", and "2.3%
  per year through 2040". Over 16 years 52% is 2.65% a year; 2.3% gives 44%.
- The baseline does reconcile: 557 MW is 26%, or 1.45% a year, shown as 1.5%.
- Measured from the chart on that page, the 2040 full-electrification line ends
  near **3,070 MW**, not the 3,207 MW that 52% implies. The baseline line ends
  near 2,665 MW, matching its text. The electrification increment is therefore
  about 405 MW on the chart and 540 MW in the text.
- No reading of the dates fixes it: 52% at 2.3% needs about 18 years. The cause
  is not stated. Ask Brattle or Pepco. Until then use 3,040–3,210 MW as a range.

### Problems

| # | Claim | Source | What is wrong | Severity |
|---|---|---|---|---|
| 1 | "a 90/10 year, which over 30 years means a 10°F minimum"; model choice 2, "Test 10°F, 13°F and 16°F" | S1; NOAA | Brattle is reported correctly, but station records put the 1-in-10 minimum near 6°F. The proposed test range omits the 1-in-10 case. | Changes a model choice: add about 6°F, or run the actual years |
| 2 | "30% below the rated value"; choice 7, "COP 30% lower" | S12 | The source calls the rating comparison rough. Against a climate-adjusted expectation, New York sites were **17%** lower. The 30% is measured against a rated seasonal value, not a COP-by-temperature curve, so applying it to such a curve is not supported. | Changes a figure: use 17% to 30%, labelled judgment |
| 3 | "Average-home physics … Apply no further factor" | Reasoning | *min(Q, K)* is not linear. Averaging homes first hides backup use in homes whose heat pump is too small. My test on case A, with heat loss varying by 30% (standard deviation) around the same mean and all units 3 tons, raises mean backup from 0.47 to about 1.2 kW and heating from 4.0 to about 4.4 kW. | Changes the method: run steps 1–4 by home type, then average |
| 4 | "raised the range of peaks … from 16–20 GW to 33–57 GW" (Answer) | S10 | Figures are right, but they are **residential-sector** peaks in a 2050 medium scenario of mixed sizing, not whole-grid peaks. The same applies to 3.0 and 10.9 GW. | Minor; misleading as worded |
| 5 | New England, ACEEE row: 33.5 GW explained by event, resistance switch and no envelope work | S7 | Omits that 28.1% of commercial heat is met by electric boilers, which the authors say may overstate load. | Minor |
| 6 | "Cold can change energy per mile by up to 50%" | S14 | The body says 50% at temperature extremes; the summary says "50%–100% in very cold temperatures". | Changes a figure |
| 7 | "Sanity check: case A at 17°F gives 3.0 kW … close to the 2.77 kW" | S12 | Compares a single hour with a three-day average, from 12 whole-home sites (9 in Massachusetts), not all 43. | Minor |
| 8 | DOEE row: "temperature not found" | S3 | The base load is the 2019 winter and summer peak day, scaled by Pepco's forecast. The source also contradicts itself: one section says no substation zone turns winter-peaking, another says fourteen do. | Minor; adds detail |
| 9 | National study row: weather "2012, by county degree days" | S19 | Hourly shapes use 2012 weather. Degree days only share out annual energy by place. | Minor |
| 10 | S11 and S13 dated "n.d." | S11, S13 | S11 is version 4, 8 August 2025; S13 is November 2024. | Minor |

### Arithmetic

Every number in the worked example reproduces, at all three temperatures,
as do the sensitivities, the emissions example, 7 kWh per vehicle, 2.65%,
3,210 and 3,040 MW, and the 21% and 10% scaling. One label needs care: 6,680 kW assumes COP alone falls 30%. If capacity falls 30%
as well, case A reaches about 7,430 kW, close to case B.

### Reasoning weaknesses

- **Backup size in DC.** The largest effect comes from New England. Brattle puts
  the cold-climate advantage at only "roughly a 20% improvement in efficiency"
  at 16°F. The example's 45% gap is illustrative and rests on assumed 1.5-ton
  sizing; it is not evidence for DC. The text labels it correctly.
- **"Supported" on choice 5** covers the form of the calculation, not its
  accuracy. As the study says, no one has tested such a forecast.
- **ResStock's curve is used at maximum speed.** At 13°F and above, case A runs
  at part load, where the same source gives a higher COP. Case A is slightly
  overstated there.
- **Six-part standard:** met, except that the purpose is implied rather than
  stated, and "What it takes" gives effort bands, not time.

### New evidence

- NOAA daily station records, Reagan National (USW00013743):
  https://noaa-ghcn-pds.s3.amazonaws.com/csv.gz/by_station/USW00013743.csv.gz .
  Free, reachable, and enough for step 1's daily temperature percentiles.
  Annual minimum and percentile figures above are my calculation from this file.
- 2018, the proxy year in Brattle's 2021 study, reached 8°F. That is a further
  reason the 2021 and 2025 results are not on the same weather basis.
- The blocked hosts named in Gaps were not retried.

### What the synthesis may rely on

- **May:** the nine steps; both flags as stated here; running many weather
  years; adding only the modelled change to measured load; modelling heat need,
  capacity, COP and backup separately; seasonal ratings.
- **Must not:** treat 10°F as DC's 1-in-10 minimum; quote a corrected Brattle
  peak; use 3,210 MW or 3,040 MW alone as a control total; apply a flat 30% COP
  cut as measured fact; cite example kW as DC evidence; rely on S16 figures
  without opening the source.
