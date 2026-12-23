# M6 — Method deep dive: measured load plus modelled change

**Prompt:** `prompts/M6-method-measured-load-plus-change.md`
**Date:** 2026-12-23
**Check status:** passed with corrections

## Answer

The method takes a measured hourly load curve for a feeder, substation, or
system and treats it as the truth for the base year. It then removes the
electric end uses that will be replaced, grows what remains, and adds an hourly
shape for each new device. The result is compared with equipment ratings. No
building is simulated. Brattle's 2025 study of Pepco DC did this for nearly
every DC feeder [S1, S2], and Berkeley Lab did a close variant for Sacramento
and Fort Collins [S3].

The hypothesis holds, with three corrections:

1. "Accurate by construction" applies only to the metered total, in the metered
   year's weather and switching arrangement. It does not cover the split into
   end uses, or a design-weather peak.
2. The weakest step is often not the borrowed shape but **how much electric
   heating is already in the measured load**. In our example, two reasonable
   ways of removing it differ by about 1 MW on a 7.4 MW peak.
3. It is a strong method for grid questions and no method at all for buildings
   or bills. Use it as the grid layer on top of a profile library, not instead
   of one.

## Confidence

**High** on the mechanics: two complete method documents were read directly.
**Medium** on the size of errors: evidence exists for individual steps, but no
source was found that tested a finished feeder forecast of this kind against
later metered load. **Low** on DC feeder detail, because the feeder data is
not published (Q9 Check).

## Terms

| Term | Meaning here |
|---|---|
| Net / gross load | Net is what the feeder meter reads. Gross adds back rooftop solar output (and battery or demand-response effects) |
| SCADA | The utility's control system, which records load at the feeder head |
| Diversity | Devices do not all peak together, so group peak per device falls as the group grows |
| ADMD | After-diversity maximum demand: the group's peak divided by the number of devices |
| Coincidence | How much of a load is present at the moment that matters, such as the feeder peak |
| Weather normalization | Restating load to what it would be in a defined weather year |
| 90/10 | A peak with a 10% chance of being exceeded in any year |
| COP | Heat delivered divided by electricity used; it falls as it gets colder |

## The method, step by step

### Core arithmetic

For feeder *f* and hour *t*:

> **Future(f,t) = [Gross(f,t) − Replaced(f,t)] × Growth(f) + Σ New(k,f,t) − Solar(f,t) ± Flex(f,t)**
>
> - Gross = metered net load + estimated solar output
> - Replaced = existing electric heat, hot water, and vehicle load that the
>   scenario re-creates in the "New" term
> - New(k,f,t) = number of device *k* on the feeder × diversified kW per device
>   in hour *t*

Then compare the seasonal maximum of Future with the seasonal rating.

### The procedure

| # | Step | In → out | The operation | Choice the modeller makes |
|---|---|---|---|---|
| 1 | Get and clean the measured load | Hourly SCADA → usable 8,760-hour curve | Remove gaps and switching events. Combine feeders that trade load | Drop, repair, or group |
| 2 | Restore gross load | Net load + solar capacity → gross load | Solar output = installed kW × hourly output per kW, added back | Metered or modelled solar |
| 3 | Set the weather | Gross load + temperature → load in planning weather | Refit load to temperature and read it at the design temperature, or pick a year already close to design | One real year, or a normalized one |
| 4 | Describe the feeder | Customer counts → devices today | Customers by class × share with each device | System-average or feeder-specific shares |
| 5 | Remove existing electric end uses | Gross load → non-electrification base | Subtract modelled or fitted heat, hot water, EV load | Equipment count or temperature fit |
| 6 | Grow the base | Base → future base | Multiply each class by its own growth rate; move planned transfers first | Utility forecast or customer growth |
| 7 | Allocate adoption | City target → devices per feeder | Customers × future share | Even spread or targeted |
| 8 | Add new end-use shapes | Devices → hourly kW | Annual heat spread by degree-days ÷ hourly COP; daily shapes for hot water and EVs | Source of the shape |
| 9 | Apply solar, storage, efficiency, flexibility | Gross future → net future | Subtract, scale, or shift hours | Fixed profile or optimized dispatch |
| 10 | Test and report | Net future → overloads | Peak ÷ seasonal rating, by season | Threshold, and grouping level |

### Step 1: cleaning is a real modelling step

Brattle received hourly 2024 load for 812 of 827 feeders; the other 15 had no
SCADA. It dropped or regrouped a feeder if average load was under 0.05 MW, if
nulls ran for more than three weeks, or if any null fell on a system peak day.
It modelled 299 feeders as 44 groups because load moves between neighbors
[S2, pp. 15–16]. It also left 72 Metro traction feeders unchanged apart from
Pepco's own growth forecast.

Planned transfers go in before any growth. If half a feeder's load moves, its
shape is split and the piece is added to the receiving feeder [S2, p. 16].

### Step 2: solar must be added back

Metered load hides the solar behind it. If it is not added back, solar is
counted twice when future solar is subtracted. Berkeley Lab added modelled
solar for each feeder from installed capacity [S3, slides 14, 27]. PJM does the
same for its zones, along with battery storage and load-management effects
[S4, §3.2]. Pepco adds solar back for emergency-rating checks, because inverters
disconnect after an outage [S5, §1.8]. Brattle's appendix describes no
add-back; since it subtracts new solar later, ask how existing solar was treated.

### Step 3: weather normalization

Four approaches, simplest first:

| Approach | How | Used by |
|---|---|---|
| Pick a near-design year | Use a real year whose extremes resemble the planning year | Brattle: 2024 reached 103°F and 16°F, against planning values of 101°F and 10°F [S2, p. 14] |
| Look back to the last extreme year | Take the hottest year's actual peak in the last ten, then add known load changes since | Pepco's description of its short-range forecast [S5, §1.3] |
| Fit and restate | Fit load to temperature, read it at the design value | Pepco's newer tool adjusts to extremes expected once in ten years, using a 30-year weather record [S5, §1.1] |
| Simulate many years | Re-run the fitted model through each historical weather year; take the median (50/50) or the 90th percentile (90/10) | PJM [S4, §§3.2, 4.2] |

The simplest fit is a **balance-point model**, a piecewise straight line:

> Load = Base + m_heat × max(0, T_heat − T) + m_cool × max(0, T − T_cool)

*m_heat* is MW per degree of cold below the balance temperature. Fit it
separately by hour of day and for weekdays and weekends (our recommendation).

**The DC gap to notice.** Brattle's coldest hour was 16°F, but Pepco plans to
10°F. If heat need rises in proportion to degrees below 65°F, 10°F needs about
12% more heat (55 ÷ 49), before the lower COP is counted. This is our
calculation. It suggests the study's winter peaks are somewhat low against
Pepco's own standard.

### Steps 4 and 5: finding what is already electric

This is the step that prevents double counting. Two methods exist.

**A. Equipment count (Brattle).** Multiply customers by the share holding each
device, then by a per-device shape, and subtract. For DC in 2024 the shares are
26% resistance and 15% heat pump for homes, and 29% and 22% for commercial
[S2, Table 2]. Feeder-level shares were not available, so **every feeder
received the system average** [S2, p. 17]. An all-electric apartment feeder and
a gas-heated rowhouse feeder are treated alike.

**B. Temperature fit.** Use the winter slope of the feeder's own load. The part
that rises with cold is, to a first approximation, electric heat. A Pacific
Northwest National Laboratory team used this model on substation-level meter data
from a Vermont utility and found the heating slope rose from 0.25 to 0.39 between 2022
and 2024 as electric heating spread [S6, §2.3]. The authors warn that the slope
is weakly identified in mild climates and where gas dominates. That describes
much of DC.

A more elaborate form learns the non-HVAC load from mild days and assigns the
remainder to HVAC [S7]. It works from smart-meter or SCADA data.

**Recommendation (judgment):** run both. A gives the starting estimate and B
corrects it for each feeder. A large gap between them is itself a finding.

Berkeley Lab avoids explicit subtraction. It works with a **percent change**:

> Added(t) = Metered(t) × [Library_electrified(t) − Library_today(t)] ÷ Library_today(t) × adoption share

The library is ResStock, run with and without the measure [S3, slides 31–32].
Because today's electric heat is in both runs, it nets out. The method chose
percentages for a reason: ResStock's winter morning peaks were much higher than
Sacramento's meters showed, so its absolute values were not trusted
[S3, slide 30]. The weakness is that a percent change is only right if the
library's mix resembles the feeder's.

### Step 6: growing the base

Brattle split the base into residential and commercial and scaled each so the
2034 peak matched Pepco's feeder forecast. It then extended to 2040 with
customer growth [S2, p. 17]. This matters more than it looks. In that study the
no-electrification case adds 557 MW by 2040, and electrification adds a further
540 MW [S1, pp. 16, 18]. **Half the growth comes from the ordinary forecast, not
the modelled end uses.**

### Step 7: allocating adoption to feeders

| Rule | Operation | Use when |
|---|---|---|
| Even spread | Same share of customers on every feeder | Near-complete adoption. Brattle's argument is that feeders converge as shares approach 100% [S2, p. 18]. Berkeley Lab calls it standard practice [S3, slide 23] |
| By customer count | City EV load × feeder share of customers | Little else is known; used for Fort Collins [S3, slide 37] |
| By current gas use | ZIP-level gas × population grid → nearest circuit | Gas data exists. Used for Northern California [S8, §2.1] |
| By propensity | Likelihood of adoption by premise or small area | "Advanced practice" [S3, slide 23] |

Even spread is reasonable at 90% adoption and poor at 20%, when clusters decide
which feeder overloads. A national training deck calls it "peanut butter
spread" and warns that it misses local peaks [S9, slide 18].

### Step 8: building the new shapes

**Space heating, as Brattle does it** [S2, pp. 7, 18–19]:

1. Useful heat per customer = fuel used × equipment efficiency. This is held
   constant to 2040.
2. Spread the annual heat over days by each day's share of annual heating
   degree-days.
3. Divide by COP at each hour's temperature. Below 32°F, blend in backup
   resistance heat at a COP of 1.

*Plausibility check (our calculation).* The study's residential 2040 figures
imply about 5,800 kWh of useful heat per heat-pump home. Assume 4,000 annual
degree-days, a 22°F peak-day mean, and a blended COP of 1.95 at 16°F. The COP
follows from the stated 2.34 for cold-climate units being about 20% better
[S2, p. 25]. The result is about 1.3 kW per home averaged over the peak day.

The appendix does not say how heat is spread **within** a day. In British field
data, heat-pump load peaked at 1.37 times its daily mean at 0°C [S10, p. 339].
If Brattle's shape is flat within the day, its morning peak would be understated
by a similar margin. If it is not flat, the point falls. Brattle's 2021 study
did use hourly profiles built from gas data from a sister utility
[S11, slide 32].

**Water heating:** one fixed daily shape, from EPRI's library.
**EV charging:** daily shapes from EVI-Pro Lite for cars and from California
studies for trucks and buses [S2, pp. 19–20].

**Do borrowed shapes transfer?**

| End use | Transfers between regions? | Basis |
|---|---|---|
| Lighting, appliances, plug loads | Shape: mostly yes. Size: no, it depends on how many homes have the device | Tested on five metered datasets [S12, §2.3.9] |
| Water heating | Medium rating | Earlier KEMA rating cited in [S12] |
| Heating and cooling | No. Rebuild from local weather | Same |
| Commercial end uses | Not tested; too little data | Same |

This is the best argument for simulation inside the method. Weather-driven
shapes must be generated for the place, by a degree-day formula or by a
building model.

**Diversity.** The shape must be the average of many devices, not one device.

| Devices or homes in group | British heat pumps, ADMD per unit [S10, p. 338] | Flemish homes, added to feeder peak per heat pump [S13] | Same, per EV [S13] |
|---|---|---|---|
| 1 | 4.0 kW | – | – |
| 10 | – | 1.4 kW | 2.3 kW |
| 40 | 2.0 kW | 1.2 kW | 1.4 kW |
| 100 | 1.8 kW | – | – |
| 250–275 | 1.7 kW | 0.9 kW | 0.9 kW |

Three lessons:

- **A feeder with thousands of customers can use the average shape. A
  transformer serving ten homes cannot.**
- **The device's own peak is not its contribution to the feeder peak.** British
  heat pumps peaked in the morning and the grid in the evening [S10, p. 338].
  Add hourly shapes; never add peaks.
- **Severe cold raises every unit at once.** Berkeley Lab's stress case set every heat
  pump to a COP of 1 on the coldest day. Heat-pump load at the 6 a.m. winter
  peak rose 85%, or 725 MW [S3, slide 47].

### Step 9: solar, storage, efficiency, and flexibility

| Resource | Usual treatment | Weakness |
|---|---|---|
| Solar | Hourly output per kW × capacity, subtracted | One sunny year overstates capacity value; Brattle says so [S2, p. 25] |
| Efficiency | Flat percentage off heating. Brattle: 10% per building [S2, p. 25] | Ignores that envelope savings vary by hour, building, and cold |
| Cold-climate heat pumps | Swap the COP curve | Depends on field performance |
| Managed EV charging | Move half of peak-window load to other hours [S2, pp. 25–26] | Static; can create a new peak |
| Heating control | Cut 20–40% for three hours, with pre-heat and rebound [S2, p. 26] | No indoor temperature, so comfort is assumed |
| Batteries | Applied last to small, short overloads. Brattle's mid case: under 5%, under 4 hours a day, under 35 hours [S2, p. 27] | Screening rule, not dispatch economics |

Order matters. Each resource must act on the load left by the previous one.

### Step 10: testing

Brattle flags an asset if any hour in 2040 exceeds 100% of the normal seasonal
rating, noting that winter ratings are higher [S2, p. 22]. It states that the
result is no substitute for distribution planning. Contingency, voltage, and
minimum-load studies remain to be done [S1, p. 11].

## Worked example: one invented feeder

**All inputs are illustrative** unless cited. The feeder has 2,400 homes and 120
commercial customers, 1.0 MW of solar, and ratings of 8.5 MVA (summer) and
9.5 MVA (winter). We treat MW as MVA, and assume no customer growth.

**Winter, 8 a.m.**

1. *Fit:* 8 a.m. load = 2.6 MW + 0.05 MW per °F below 60°F. At 20°F that
   reproduces the metered 4.6 MW.
2. *Normalize* to 10°F: 2.6 + 0.05 × 50 = **5.1 MW**.
3. *Existing electric heat, method B (fit):* 0.05 × 50 = **2.50 MW**.
4. *Existing electric heat, method A (count)*, using Brattle's DC shares. Assume
   useful heat of 3.0 kW per home and 20 kW per commercial customer, and a COP
   of 1.765 at 10°F:

| | Customers × share × heat ÷ COP | MW |
|---|---|---|
| Homes, resistance | 2,400 × 26% × 3.0 ÷ 1 | 1.87 |
| Homes, heat pump | 2,400 × 15% × 3.0 ÷ 1.765 | 0.61 |
| Commercial, resistance | 120 × 29% × 20 ÷ 1 | 0.70 |
| Commercial, heat pump | 120 × 22% × 20 ÷ 1.765 | 0.30 |
| **Total** | | **3.48** |

The count exceeds the fit by 0.98 MW. This feeder has less electric heat than
the city average.

5. *Future heat* at 90% heat pumps: homes 2,400 × 90% × 1.70 kW = 3.67 MW.
   Commercial adds 1.22 MW. Total **4.90 MW**.
6. *Hot water:* resistance tanks at 52% of homes × 0.60 kW = 0.75 MW are removed.
   Heat-pump units at 90% × 0.166 kW = 0.36 MW are added. **Load falls.**
7. *EVs:* 1,440 × 0.2 kW at 8 a.m. = 0.29 MW.

| Treatment of existing electric heat | Calculation | Future 8 a.m. peak |
|---|---|---|
| Fit to this feeder (B) | 5.10 − 2.50 − 0.75 + 4.90 + 0.36 + 0.29 | **7.39 MW** |
| System average (A) | 5.10 − 3.48 − 0.75 + 4.90 + 0.36 + 0.29 | 6.41 MW |
| Nothing removed (double count) | 5.10 + 4.90 + 0.36 + 0.29 | 10.64 MW |

The same feeder passes its 9.5 MVA rating by a wide margin, a smaller one, or
fails it, depending only on step 5. Skipping weather normalization would also
have cost 0.98 MW in case B (heat scaled to 20°F, COP held constant).

**Summer, 6 p.m.** Metered net load is 6.0 MW at 95°F. With a fitted slope of
0.08 MW per °F, it is 6.48 MW at 101°F. Solar at 25% output is added back:
+0.25, giving 6.73 gross. Hot water changes by −0.62 + 0.30. EVs add 1,440 ×
0.7 kW = 1.01. Doubled solar subtracts 0.50. Result: **6.91 MW**, or 6.41 MW if
half the EV load is moved.

The feeder changes from summer- to winter-peaking (6.91 against 7.39 MW), which
is also Brattle's system-level result for DC [S1, p. 18].

## Where error enters

| Step | Error | Published size | Check |
|---|---|---|---|
| 1 Metered load | Switching mistaken for growth | 299 Pepco feeders had to be grouped [S2] | Compare feeder sums with substation load; plot steps |
| 2 Solar | Wrong capacity or output | Not found | Compare clear and cloudy days |
| 3 Weather | Base year milder than design | About 12% more heat at 10°F than 16°F (our calculation) | Refit on 3+ winters |
| 5 End-use split | Wrong existing electric heat | Best case 3.6–3.9% normalized error for 300 users. That is a **simulation using summer cooling data** [S7, p. 10]. No equivalent for winter heat on real feeders was found | Run methods A and B; compare |
| 6 Base growth | Forecast too high or low | Eleven western utilities' peak growth forecasts missed by −1.7 to +2.7 points a year (forecast minus actual, mid-2000s to 2014); eight of the eleven were too high [S14, Table 5] | Show low and high growth |
| 7 Allocation | Clusters missed | Called an error source, not sized [S9, slide 17] | Test a clustered case |
| 8 Shape | Biased peaks | ResStock winter morning peaks "much higher" than Sacramento meters [S3, slide 30]; no percentage given. DC commercial errors are in Q5 | Compare with local meters where any exist |
| 8 Diversity | Single-device or overly smooth shape | 4.0 kW against 1.7 kW per heat pump [S10] | Match shape to group size |
| Small groups | More noise | Relative error follows a power law with feeder size [S15, §1] | Set a minimum group size |

One percentage point a year of growth error compounds to 17% over 16 years (our
arithmetic). That can exceed every shape error in the table.

The alternative has its own error. The national dsgrid model, built bottom-up
and compared with metered load, missed by 4% annually nationwide, and by about
20% on average at state and hourly level [S16, pp. xvi–xvii]. Starting from
measured load removes that error in the base year only.

**Validation.** Brattle checked its fuel and electricity totals against utility
sales [S2, p. 7], and Berkeley Lab checked shapes against metered load. Neither
reports a **backcast**: starting from an older year, applying known adoption, and
testing against today. None was found elsewhere. It is the test we should ask for.

## What it cannot do, and common misuse

- **Building questions.** It cannot say which buildings to retrofit, or what a
  retrofit does to one.
- **Bills by customer segment.** A feeder curve contains no customer. Bills need
  individual or segment profiles (Q10).
- **Partial adoption with confidence**, when shares are spread evenly.
- **Interactions.** Envelope work, setpoints, and cooling added with heat pumps
  need a building model. The Northern California study lists added cooling as a
  reason its estimates may be low [S8, §4]. Brattle's appendix describes no
  added-cooling step.
- **Transformer and secondary-line loading**, where diversity is weak.
- **Downtown networks**, where customers are not tied to one feeder (Q9).

Common misuses: adding device peaks instead of hourly shapes; adding heat pumps
without removing resistance heat; pairing one year's weather with another
year's load; reading an end-state scenario as a forecast; and quoting
single-feeder results where load is regularly switched.

## What it takes, and what to request

**Effort (judgment):** a spreadsheet can do one feeder. All DC feeders need a
short Python program, no simulation engine, and a laptop. The scarce input is
the data, and time will go to requesting and cleaning it.

| # | Request to Pepco | Why | Fallback if refused |
|---|---|---|---|
| 1 | Hourly load by feeder and substation, 2024 plus at least two earlier years; include 2018 if held | Base curve; weather fit; matching the 2018-weather library | Substation hourly only, then PJM zone load |
| 2 | Units, time standard, and flags for estimated values | Avoid silent errors | None |
| 3 | Switching and transfer log; feeder groups | Separate transfers from growth | Report by substation |
| 4 | Customer counts by class and feeder | Allocation | Published substation counts (Q9) |
| 5 | Annual kWh by class and feeder | Splits base load better than counts | Class totals for the city |
| 6 | Count of electric-heat accounts by feeder, if recorded | Fixes step 5 | Temperature fit; census heating fuel |
| 7 | Solar and battery kW by feeder | Gross load | Public solar records, mapped |
| 8 | Seasonal normal and emergency ratings | The test | None public (Q9) |
| 9 | Ten-year forecast and planned transfers | Growth | Published substation forecast |
| 10 | Feeder-to-substation table and network flag | Roll-up; exclude networks | None confirmed (Q9 Check) |
| 11 | Design temperatures and planning criteria | Same standard as Pepco | 10°F, 101°F, 100% of rating [S2] |
| 12 | Permission to publish results by substation or group | Use in a proceeding | Report bands only |

Items 1, 4, 8, and 9 were given to Brattle [S2, pp. 14–15], so they exist. Item
1 is aggregated, not customer-level, so it fits our data rule. Small feeders
serving one or two customers may still be withheld. If feeder data is refused,
request the 41 substations' hourly load; it supports most of the method.

## Combining it with a profile library

A **profile library** is a set of pre-simulated hourly building profiles
(ResStock and ComStock) weighted to represent local buildings. The two methods
fit together in one equation:

> **Future(g,t) = Σ w(i,g) × Library_scenario(i,t) + Residual(g,t)**
>
> **Residual(g,t) = Measured gross(g,t) − Σ w(i,g) × Library_today(i,t)**

*g* is the substation or feeder group and *w* the number of real buildings that
profile *i* stands for. Substituting one into the other gives **measured load
plus library change**, which is this method. The model is therefore one design,
not two. Where measured load exists the residual is kept; where it does not, the
library stands alone and is labelled as such.

| Layer | Supplies | Serves |
|---|---|---|
| 1. Weighted library | Profiles by building and end use, today and with measures | Planning, targeting, bills |
| 2. Measured load | Base curve by substation or feeder group | Grid base year |
| 3. Residual | Layer 2 minus layer 1 | Error report; unmodelled load such as Metro and data centers |
| 4. Change | Library scenario minus library today | Added to layer 2 for grid results |
| 5. Flexibility | Shifts by device | VPP and microgrid |

Rules for making it work (judgment unless cited):

1. **Same weather year on both sides.** Berkeley Lab used 2018 metered load
   because its library profiles used 2018 weather [S3, slide 14]. Combining
   2024 load with 2018-weather profiles would put cold hours on the wrong days.
   Request 2018 load, or simulate the library with 2024 weather.
2. **Publish the residual before using it.** A small annual residual can hide
   large opposite hourly errors. dsgrid follows the same practice of leaving
   its model unconstrained and exposing the gap [S16, p. xv].
3. **Do not push the residual into customer bills.** It belongs to the grid
   group, not to any customer.
4. **Correct electric-heat weights with the winter slope.** This is where
   feeder data improves the library itself.
5. **Choose the change form by test.** Use added kW if the library matches the
   measured winter curve. Use percent change if the library is biased but its
   mix resembles the feeder's.

## What contradicts or complicates the answer

- **"Cheapest credible method" is conditional.** Berkeley Lab says its building
  load step cannot be reproduced without utility interval data [S3, slide 4].
  Feeder-head data is less than the class-level data it used for Sacramento.
- **It is not simulation-free in general.** Brattle's shapes avoid simulation,
  but its baseline shares draw on ResStock and ComStock [S1, p. 17]. Berkeley
  Lab's shapes come from ResStock.
- **The utility's base may disagree with our approach.** Pepco's published
  forecast text says its loads leave out prospective electrification driven by
  legislation not yet final, but include anticipated EV load and heating
  conversions [S5, §1.1]. Adding our electrification to Pepco's feeder forecast
  could count some of it twice.
- **Peak size and peak cost differ.** Most DC cost falls on two new substations
  ($588 million of $929 million) [S1, p. 19], so small errors at a few
  substations matter more than average accuracy.

## Gaps

| Not found or not opened | What would close it |
|---|---|
| Massachusetts, California, and National Grid New York utility forecast methods. The hosts refused access, so **no utility plan beyond Pepco's and PJM's was read** | Allow `www.mass.gov`, `docs.cpuc.ca.gov`, `systemdataportal.nationalgrid.com` |
| PG&E's 38-feeder forecast test (EPIC 2.07), possibly the best error evidence; seen only in a search extract | Allow `www.pge.com` |
| A backcast of a finished electrification forecast | Ask Brattle and Pepco; run one if several years arrive |
| Error in winter heat separation on real US feeders | Test on any feeder with known electric-heat counts |
| Berkeley Lab's Fort Collins feeder report; the site returned an access challenge | Client download |
| Measured DC heat-pump and EV shapes | Pepco program evaluation data |
| EPRI forecasting guidance; the Electrification Futures Study method was downloaded but not used | EPRI access; further reading |

## New questions raised

1. How did Brattle spread heat within the day, and was existing solar added back?
2. Does Pepco hold electric-heat account flags by feeder?
3. Would Pepco release hourly substation load in a Commission proceeding, even
   if feeder load stays confidential?
4. How much electrification is already inside Pepco's ten-year feeder forecast?

## What this means for our model

| Choice | Status |
|---|---|
| Build the grid layer as measured load plus library change, with a published residual | Supported in parts [S2, S3, S16]; the combination is judgment |
| Keep the profile library as the core; this method cannot serve bills or targeting | Supported by the method's structure |
| Add solar back before any other step | Supported [S3, S4] |
| Remove existing electric heat explicitly; run count and temperature fit and report the gap | Removal supported [S2]; dual test is judgment |
| Use hourly shapes, never peak factors, above about 250 homes; do not report transformer loading from averages | Supported by [S10, S13]; the threshold is judgment |
| Generate heating and cooling shapes from local weather; borrow appliance shapes | Supported [S12] |
| Match weather years between load and library | Supported [S3] |
| Test winter at 10°F as well as in the base year | Judgment, based on Pepco's criterion [S2] |
| Even adoption near 90%; clustered cases for partial adoption | Even spread supported [S2]; clustering is judgment |
| Show base-growth uncertainty separately from electrification | Supported [S1, S14] |
| Report by substation or feeder group first | Supported [S2]; agrees with Q9 |
| Send the 12-item data request now; design the model to run without it | Judgment |
| Whether Pepco will release hourly load, and on what terms | **Open** |
| Accuracy of the finished forecast at feeder level | **Open** |

## Sources

All accessed 2026-12-23. Page numbers are as printed for S1, S2, and S16, and
slide numbers for S3, S9, and S11. Other page numbers are as printed or, for
S7, counted from the start of the file.

| # | Title | Author / organization | Date | Type | URL |
|---|---|---|---|---|---|
| S1 | An Assessment of Electrification Impacts on the Pepco DC Distribution System: Summary Report | Brattle, for Pepco | 2025 | Industry | https://www.brattle.com/wp-content/uploads/2025/11/An-Assessment-of-Electrification-Impacts-on-the-Pepco-DC-Distribution-System-Summary-Report.pdf |
| S2 | Same study: Technical Appendix | Brattle, for Pepco | 2025-10-31 | Industry | https://www.brattle.com/wp-content/uploads/2025/11/An-Assessment-of-Electrification-Impacts-on-the-Pepco-DC-Distribution-System-Techncial-Appendix.pdf |
| S3 | Guidance on incorporating building and transportation electrification into long-term load forecasts | Murphy, Pigman, Mims Frick, Berkeley Lab | 2024-12 | Laboratory | https://eta-publications.lbl.gov/sites/default/files/2024-12/muni_load_forecasting_guidance_doc_final.pdf |
| S4 | Manual 19: Load Forecasting and Analysis, Rev. 39 | PJM | 2026-06-30 | Industry (grid operator) | https://www.pjm.com/-/media/DotCom/documents/manuals/m19.pdf |
| S5 | 2023 Annual Consolidated Report, §§1.1–1.8 | Pepco | 2023-04 | Regulatory filing | https://edocket.dcpsc.org/apis/api/Filing/download?attachId=188799&guidFileName=682ed2e8-d4ff-4df2-a071-ec01e26b73b5.pdf |
| S6 | Generative Modeling for Long-term Load Forecasting with Customer Energy Asset Adoption Trends (§2.3 read) | Kim et al., Pacific Northwest National Laboratory | Not noted | Laboratory; accepted manuscript | https://www.osti.gov/pages/servlets/purl/17292315 |
| S7 | A Contextually Supervised Optimization-based HVAC Load Disaggregation Methodology (method and results sections searched) | Kim, Ye, Lee, Lu | Not noted | Accepted manuscript | https://www.osti.gov/servlets/purl/2329401 |
| S8 | Can distribution grid infrastructure accommodate residential electrification and electric vehicle adoption in Northern California? | Elmallah, Brockway, Callaway | 2022 | Peer-reviewed | https://iopscience.iop.org/article/10.1088/2634-4505/ac949c |
| S9 | Load forecasting for distribution planning, training for states | Giraldez, Kevala, for Berkeley Lab | 2023-11-29 | Conference (training deck) | https://eta-publications.lbl.gov/sites/default/files/giraldez_20231129.pdf |
| S10 | The addition of heat pump electricity load profiles to GB electricity demand | Love et al., Applied Energy 204, 332–342 | 2017 | Peer-reviewed | https://discovery.ucl.ac.uk/id/eprint/1566603/1/heat%20pump%20load%20profiles%20paper.pdf |
| S11 | An Assessment of Electrification Impacts on the Pepco DC System | Brattle, for Pepco | 2021-08 | Industry | https://www.brattle.com/wp-content/uploads/2021/09/An-Assessment-of-Electrification-Impacts-on-the-Pepco-DC-System.pdf |
| S12 | End-Use Load Profiles for the U.S. Building Stock: methodology and validation (§2.3.9 read) | NREL, Berkeley Lab, Argonne | 2022 | Laboratory | https://docs.nlr.gov/docs/fy22osti/80889.pdf |
| S13 | Effect of electric vehicles, heat pumps, and solar panels on low-voltage feeders (abstract and §4.3–4.4 read). Sample skews to energy-interested customers | Becker et al., VITO | 2025-04 | Preprint | https://arxiv.org/pdf/2409.18105 |
| S14 | Load Forecasting in Electric Utility Integrated Resource Planning, LBNL-1006395 (Table 5 read) | Carvallo et al., Berkeley Lab | 2016 | Laboratory | https://www.osti.gov/servlets/purl/1371722 |
| S15 | Review of Low Voltage Load Forecasting: Methods, Applications, and Recommendations (§1 read) | Haben et al. | 2021 | Preprint | https://arxiv.org/pdf/2106.00006 |
| S16 | The Demand-Side Grid (dsgrid) Model Documentation (executive summary read) | NREL | 2018 | Laboratory | https://docs.nlr.gov/docs/fy18osti/71492.pdf |

Findings cited by ID: Q5, Q9, Q10 (including their Check sections).

## Check
**Checker:** independent source-checker, 2026-12-23.

**Verdict:** passed with corrections. The method, its steps, its limits, and
the combination with a profile library are sound and match the two main method
documents. Correction 2 in the Answer is not supported as written. It rests on
an invented example whose inputs conflict with Brattle's own tables, and with
those tables the 1 MW gap shrinks and changes sign.

**Claims checked:** about 60 of about 75 (approximate count). They include
nearly every figure cited to S1–S4, S6, S7, S10, S13, S14, and S16, and all
arithmetic. S1, S2, S4–S8, S10, S11, S13, S14, and S15 were downloaded again
and searched at the cited points. S1 and S2 were read through the method and
results sections. S3, S9, S12, and S16 were refused today, so they were checked
in the copies the researcher had saved. Not checked: the Q5, Q9, and Q10
cross-references beyond Q9's Check, and whether a backcast exists beyond one
catalogue search.

**Arithmetic:** the winter and summer examples reproduce to within 0.01 MW
(double-count case 10.64 MW; summer 6.91 MW). The 12%, 17%, 5,800 kWh, and
1.3 kW figures also reproduce. All inputs are illustrative, as labelled. The
study does not mention a script.

### Problems

| Claim | Source | What is wrong | Severity |
|---|---|---|---|
| "The weakest step is often… how much electric heating is already in the measured load. In our example, two reasonable ways… differ by about 1 MW" | Worked example; S2, Tables 2 and 4 | An invented example is used as evidence, and "often" has no source. Method A gives every home 3.0 kW of useful heat. Brattle's tables do not: useful heat is about 1,550 kWh a year per resistance home, 5,000 per heat-pump home, and 8,800 per gas home. Rerun with Brattle's per-customer heat (4,000 degree-days, flat within the day), method A gives about 2.1 MW, not 3.48. That is **below** the 2.50 MW fit (1.9–2.3 MW for 4,400–3,600 degree-days). Applying Brattle's ratios to the study's own 3.0 and 20 kW gives 1.5 MW | Changes the answer (point 2) |
| "This feeder has less electric heat than the city average" | Worked example | Follows only from the uniform 3.0 kW and 20 kW inputs. With Brattle's intensities the reading reverses. A teaching example should use share **and** heat per customer by equipment type | Changes the example's lesson |
| "If it is not added back, solar is counted twice when future solar is subtracted" | Step 2 | True only if **total** future solar is subtracted. Subtracting only **new** solar from net load double counts nothing. The other reasons to add it back still hold: the temperature fit, growth scaling, and outage checks | Misleading as teaching |
| "Half the growth comes from the ordinary forecast, not the modelled end uses" | S1, pp. 16–18; S2, Table 2 | Two qualifications are missing. (a) The no-electrification case holds the 2024 fuel mix while homes grow 48%, so it includes more electric heating (resistance homes rise from 82,600 to 118,000). (b) The 540 MW compares annual peaks as the system moves from summer- to winter-peaking, so it is not a like-for-like end-use share | Overstated |
| One point a year of growth error "can exceed every shape error in the table" | Error table | The table gives no percentage for profile bias, and its diversity row (4.0 against 1.7 kW) is far larger than 17% | Unsupported |
| Growth forecasts missed by −1.7 to +2.7 points a year | S14, Table 5 | Figures are correct. Not stated: the period spans the 2008–09 recession, and actual peaks were not weather-normalized | Weakens its use as a typical error |
| "Nearly every DC feeder" | S2, pp. 15–16 | Brattle modelled 676 of the 827 feeders operating in 2024 (82%). The 72 Metro feeders got only Pepco's growth; the rest were dropped or had no data | Changes a figure |
| "Items 1, 4, 8, and 9 were given to Brattle… so they exist" | S2, pp. 14–15 | For item 1, only **2024** hourly load is documented. Earlier years, including the 2018 data the library match needs, are not shown to exist | Changes the data request's certainty |
| "If Brattle's shape is flat… its morning peak would be understated by a similar margin" | S10 | The 1.37 ratio applies to the heat-pump component, not the feeder peak. British homes often heat overnight; transfer to DC is untested | Overstated |
| "The part that rises with cold is… electric heat" | Method B | Gas-furnace fans, pumps, and longer lighting hours also rise in winter. Heat-pump load is not a straight line in temperature because COP falls, so reading a line fitted at 16–20°F at 10°F will tend to run low where heat pumps are common | Omitted caveat |
| Added cooling cited to S8 "§4" | S8 | It is in §3.4 | Minor |
| Slope "rose from 0.25 to 0.39" | S6 | Correct, but the paper gives no units, and the link to heat pumps is the authors' inference | Minor |

### Reasoning weaknesses
- **The core equation has no efficiency term**, though step 9 applies one.
- **The example skips growth**, which the text calls half the story, and also
  transfers and commercial hot water.
- **Order of steps.** The summer example normalizes net load and then adds
  solar back, the reverse of the procedure's steps 2 and 3.
- **The residual is carried forward unchanged.** The combined equation does not
  say whether it grows or responds to weather. If it holds missed electric heat,
  replacing that heat would not remove it. This needs a stated rule.

### Six-part standard
Met. The weakest part is error evidence: no published size for the finished
forecast, solar add-back, allocation, or winter heat split. The study says so,
except that solar and allocation are marked only in the table.

### New evidence
- **Brattle's Figure 7 (S2, p. 20) bears on New Question 1.** It was not used.
  Read by eye and pixel count for Substation 7 on the 2040 winter peak day,
  residential electrification runs at about 72 MW overnight and about 90 MW at
  8 a.m. That band includes water heating (which has a morning peak) and EVs. It
  is consistent with heat spread nearly flat within the day, as the study
  suspected, but does not prove it.
- **Existing solar.** The same figure shows a small separate solar band at
  midday in the scenario with no added solar, which suggests solar was tracked
  separately. The appendix also says the 2024 base "captures" distributed
  resources (p. 14). The question to Brattle stands.
- **A second DC case was missed.** DOEE's Strategic Electrification Roadmap
  (2023), named in S1 (p. 28), starts from 2019 hourly substation load, grows it
  at Pepco's rate, and adds modelled building and EV load. Its building modelling
  used EnergyPlus. It then allocates the addition to 371 feeders **in proportion
  to existing feeder load**, a rule missing from the step 7 table. So the method
  has been used in DC both with and without simulation. Checked in a saved copy;
  URL from M11:
  https://doee.dc.gov/sites/default/files/dc/sites/ddoe/page_content/attachments/Strategic%20Electrification%20Roadmap-reducedsize.pdf
- **Gaps still closed:** `www.mass.gov` and `docs.cpuc.ca.gov` still refuse
  access. A possible lead on the Fort Collins feeder work, Berkeley Lab slides at
  https://www.osti.gov/servlets/purl/2349454, returned an empty file. Not read.

### What the synthesis may rely on
- The ten-step procedure, and Brattle's and Berkeley Lab's versions of it.
- Removing existing electric heat explicitly, and reporting two estimates.
- Hourly shapes, not added peaks; matching weather years; feeder-group or
  substation reporting.
- Diversity figures from S10 and S13, as British and Flemish evidence.
- Measured load as the grid layer over a profile library, as a judgment.

### What it must not rely on
- The 1 MW gap, or any worked-example number, as evidence of error size.
- "Weakest step is often existing electric heat" as a finding. It is a
  plausible judgment.
- "Half the growth is not modelled end uses" without the two qualifications.
- Pepco holding 2018 or other earlier hourly feeder data.
- Any stated accuracy for a finished feeder forecast: none was found.
