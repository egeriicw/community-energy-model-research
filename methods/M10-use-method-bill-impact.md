# M10 — Use-specific method: bill impact analysis

**Prompt:** `prompts/M10-use-method-bill-impact.md`
**Date:** 2026-12-23
**Check status:** passed with corrections

## Answer
Bill impact analysis is the last link in a rate case. The commission sets the revenue requirement, divides it among customer classes, and turns each class's share into rates using billing determinants (the forecast customers, kWh and kW that rates are multiplied by). Bills are then computed twice, at present and proposed rates, and compared.

The hypothesis holds, with three amendments:

- **The stock model enters mainly at the last link.** It can also supply period shares for time-varying rates and customer-level costs for cross-subsidy tests, but both need hourly load.
- **Tying to class totals is necessary, not sufficient.** A model can match class kWh exactly and still misplace kWh between rate blocks.
- **"Present rates" is a contested choice.** In the Pepco case, the baseline decided what counted as the increase.

## Confidence
- **High** on the chain and its arithmetic: read from the national manual and traced through one filed DC class.
- **Medium** on the reconciliation procedure: it combines two published practices with my own block-level step.
- **Low** on how well modelled bill distributions match actual ones. I did not find a published test of that.

## The method, step by step

### Part 1. The chain, with real numbers

The national regulators' manual sets out four stages: total revenue requirement; the part to be recovered through rates; cost allocation; rate design [S1, p. 13]. Bill comparison follows. The numbers below are Pepco DC, Schedule R (individually metered homes), rate year 1 (2025) [S2, Att. B and D].

**Step 1. Set the revenue requirement.**
- *Operation:* revenue requirement = (operating expenses + return + income taxes − other operating revenue), grossed up for revenue taxes. Return = rate base (net plant and related items) × allowed rate of return [S1, p. 26].
- *Output:* an incremental requirement of $99,683,000.
- *Choice:* the test year, meaning the 12 months of costs and sales used. It may be historical, projected, or a mix [S1, p. 25].

**Step 2. Allocate cost to classes.** The class cost-of-service study does this in three moves [S1, pp. 18–22]:
1. *Functionalize:* sort costs by purpose, such as distribution or customer service.
2. *Classify:* label each cost as driven by demand (kW), energy (kWh) or customer count.
3. *Allocate:* divide each pile by the class's share of that driver.

Pepco classifies its distribution costs as demand- or customer-related only [S3, Gardiner, p. 4]. *Output:* a rate of return by class. Residential was −3.86%, against 5.71% for the system.

**Step 3. Allocate the revenue increase.** This is policy informed by Step 2, not a formula.
- *Operation:* classes earning under 0.9 of the system average received 2.3 times the average percentage increase: 2.3 × 9.38% = 21.58%.
- *Output:* that rule gave Schedule R 42.69% of the general increase over two years, phased as $33.4 million then $16.7 million. Its rate year 1 target became $135,280,756.
- *Choice:* the multiplier. The People's Counsel proposed 1.25 and the building owners' association 1.4; the Commission adopted 2.3 [S4, ¶434, ¶438, ¶447].

**Step 4. Design the rates.**

| Move | Arithmetic (Schedule R, 2025) | Result |
|---|---|---|
| Set the customer charge | $17.09 × 3,924,265 bills | $67,065,689 |
| Find the revenue left | $135,280,756 − $67,065,689 | $68,215,067 |
| Compare with kWh revenue at effective rates | $68,215,067 ÷ $38,695,661 | 1.763 |
| Scale every net kWh rate by that ratio | ($0.00993 − $0.00047) × 1.763 + $0.00047 | $0.01715 per kWh, first block |

The $0.00047 is a tax credit (EDIT) netted from each kWh. For classes with demand charges, the leftover is split between kW and kWh in proportion to current revenue [S2, Att. B, p. 4].

**Step 5. Prove the revenue.** Multiply the final rates by the determinants and compare with the target. This is the "proof of revenue". Schedule R gave $135,290,025, which is $9,269 over target because rates are rounded.

**Step 6. Compute typical bills.** Run a ladder of usage levels through both sets of rates. Pepco's 2025 distribution bills [S2, Att. F]:

| Monthly kWh | Effective rates | New rates | Change | % |
|---|---|---|---|---|
| 0 | $16.09 | $17.09 | $1.00 | 6% |
| 400 | $19.87 | $23.76 | $3.89 | 20% |
| 614 (average) | $24.64 | $32.16 | $7.52 | 31% |
| 1,000 | $33.23 | $47.31 | $14.08 | 42% |
| 5,000 | $122.26 | $204.28 | $82.02 | 67% |

A class increase of 32.85% therefore spans 6% to 67% by usage. The ladder does not say how many customers sit on each rung.

**Step 7. Attach customers to the rungs.**
- *Bill-frequency analysis:* the utility counts bills and kWh by usage band. It is the direct answer, and the thing to request first. Extracts of Pennsylvania and Illinois filing rules suggest some states require it [L1, L2]. Q10 found none in the DC filings it checked.
- *Distributional analysis:* compute bills for many individual customers, real or modelled, and report by income, housing type and heating fuel. **This is where the stock model enters.**

**Step 8. Repeat for each rate year.** In a multi-year plan, year 2's present rates are year 1's new rates, applied to year 2's determinants. Report each year and the cumulative change.

### Part 2. Where the numbers are filed (DC)

| Link | Where | Status for us |
|---|---|---|
| Revenue requirement | Order schedules [S4]; compliance filing [S2] | From filings |
| Class returns and unit costs | Cost study exhibits [S3, D-1 to D-3] | From filings |
| Class allocation; determinants; proof of revenue | [S2, Att. D] | From filings |
| Rate-by-rate narrative | [S2, Att. B] | From filings |
| Usage ladder; list of riders included | [S2, Att. F] | From filings; used as a test |
| Discount-customer bills and revenue | Supply rate filing [S5, Att. C] | From filings; see Part 4 |
| Customers by usage, income, housing, fuel | Not found | **From our model** |

The 2024 order was vacated and its rates remain in force provisionally (Q10). Treat these as one dated version.

### Part 3. Worked example (illustrative)

**The invented change:** raise the customer charge by $6.00 a month and cut all kWh charges so that class revenue does not change. Determinants and present rates are the real 2026 Schedule R figures [S2, Att. D, p. 10]. **The rate change, segments, usage and customer counts are mine**, except the discount segment, whose count and usage come from [S5].

1. Class revenue at present: 4,007,591 bills × $18.09 + net kWh revenue of $79,504,771 = $152,002,093.
2. New fixed revenue: 4,007,591 × $6.00 = $24,045,546.
3. Scale for net kWh rates: 1 − 24,045,546 ÷ 79,504,771 = **0.6976**.
4. New net rates: first 400 kWh, $0.01350; above 400, $0.03855 summer and $0.02692 winter. Present net rates are $0.01935, $0.05526 and $0.03859.
5. Bill each segment over 5 summer and 7 winter months.

| Segment | Customers | kWh/month summer / winter | Distribution bill, present | Proposed | Change per month | % of total bill |
|---|---|---|---|---|---|---|
| A. Small apartment, gas heat | 114,090 | 200 / 240 | $22.41 | $27.10 | **+$4.69** | +7.4% |
| B. Discount (RAD) household | 16,997 | 620 / 670 | $0 | $0 | $0 | 0% |
| C. Row house, gas heat | 104,016 | 760 / 240 | $32.31 | $34.01 | +$1.70 | +1.5% |
| D. All-electric apartment | 49,966 | 360 / 1,200 | $43.52 | $41.83 | −$1.69 | −0.8% |
| E. Large detached house | 48,913 | 1,960 / 1,240 | $80.66 | $67.73 | **−$12.92** | −3.5% |

*Total bills add $0.186 per kWh for everything except base distribution. I derived that average from [S5, Att. C] at July 2026 rates, assuming all customers take default supply.*

**What it teaches**
- **The class average hides the result.** Class revenue is unchanged, yet 65% of customers pay more. A home using the class average of 604 kWh every month pays about $0.85 more.
- **There is a break-even point.** At constant use, customers below about 666 kWh a month lose.
- **Program status can override usage.** RAD credits the full customer charge and distribution energy charge [S6, Rider RAD]. Segment B is untouched, but its credit grows by about $59,000 a year, which other customers fund through the RAD surcharge.
- **The denominator matters.** Segment A's distribution bill rises 21%; its total bill rises 7.4%. Report both.

**Energy burden** is annual energy cost divided by household income. At an assumed income of $24,000, segment B's electricity burden is 5.8% before and after. At $45,000, segment A's rises from 1.70% to 1.83%. A true burden adds gas and other fuels.

**Adding electrification.** Suppose a segment C home replaces 600 therms of gas heating (80% efficient) with a heat pump at a seasonal efficiency of 2.8. The filed average for gas-heating customers is about 625 therms a year [S7, Att. A, my arithmetic].
- Added electricity: 600 × 0.8 × 29.3 ÷ 2.8 = 5,023 kWh, all in winter.
- Gas saved: 600 × ($0.732 filed delivery + $0.60 assumed commodity) = $799. Leaving gas entirely also saves $19.05 × 12 = $229 [S7].

| | Present rates | Proposed rates |
|---|---|---|
| Added electric bill | $1,104 | $1,052 |
| Net change, home leaves gas | **+$76 a year** | +$24 a year |
| Net change, gas kept for cooking | +$305 a year | +$253 a year |

The rate change that hurts segment A helps the home that electrifies. Whether the gas customer charge disappears matters more than the electric rate design. This omits gas surcharges, cooling changes and equipment cost.

### Part 4. Reconciling model segments to filed totals

**What practitioners do.** Switchbox, a non-profit whose code and method notes are public, applies two uniform factors to ResStock, the national laboratory's sample of modelled homes [S8, `utils/pre/rev_requirement/README.md`]:
- weight factor = filed customers ÷ sum of sample weights;
- kWh factor = filed kWh ÷ (sample kWh × weight factor).

**Why that is not enough for block rates.** I applied both to an illustrative raw sample of the five segments:

| Target | Raw sample | After customer factor | After kWh factor | After block calibration |
|---|---|---|---|---|
| Customers | +6.3% | 0 | 0 | 0.0% |
| Total kWh | +5.2% | −1.0% | 0 | −0.04% |
| First 400 kWh, summer | +4.4% | −1.8% | −1.3% | 0.0% |
| First 400 kWh, winter | +6.4% | +0.1% | +0.7% | −0.1% |
| Over 400 kWh, summer | −0.2% | −6.1% | **−4.6%** | 0.0% |
| Over 400 kWh, winter | +9.8% | +3.3% | **+4.9%** | 0.0% |

*Raw weights, A to E: 130,000; 15,000; 100,000; 60,000; 50,000. The last column uses the Part 3 counts. I chose the segments so that a close fit exists; real data will leave larger residuals.*

**Procedure**
1. **Fix the target.** To replicate a rate case, use the filed forecast. To describe today's customers, use actual sales. Never mix them: residential actuals ran about 12% below forecast in 2026 (Q10 Check), and two DC sales sources differ by about 10% (Q5 Check).
2. **Assign customers to schedules**, using metering type and demand history.
3. **Correct known bias before weighting.** Switchbox found ResStock electricity up to about 30% above reported sales for some utilities with many multifamily homes. Scaling down multifamily non-heating, non-cooling loads cut the gap to about ±8% [S8, `context/methods/adjust_mf_electricity_loads.md`]. This is a developer's note, uncorroborated, but it matters for an apartment-heavy city like DC.
4. **Scale customers, then kWh,** with the two factors above.
5. **Calibrate weights.** Find the smallest change to the weights that meets customers and kWh by month and block. Iterative proportional fitting (adjusting to each total in turn, repeatedly) and constrained least squares are the usual tools.
6. **Pin subgroups with their own filed totals.** The supply filing gives bills and revenue for discount customers, separately for those with electric heat [S5, Att. C]. For 2026 it shows 203,963 bills, or about 17,000 customers. A party in the rate case put enrollment near 26,000 [S4, ¶436]. Resolve that gap before using either.
7. **Price the calibrated customers at present rates.** Compare with filed class revenue. The example gave $151,991,913 against $152,002,093.
8. **Publish every residual**, plus the range of weight changes. A segment whose weight had to triple is a warning.
9. **Hold something back.** Test against data not used in fitting, such as the small public sample of customer bills (Q10 Check).

**A possible new control total.** Switchbox documents a Pepco supplier page with hourly load since March 2020 for DC, split into residential, small and large. Its 2024 DC total was 98% of federal reported sales [S8, `context/code/data/phi_sales_without_ufe.md`]. I could not open the page because my network settings blocked it. If confirmed, it gives time-of-use shares and class load shapes that Q10 found only as charts.

### Part 5. Other rate changes and tests

| Case | Operation | What the model must supply | Main trap |
|---|---|---|---|
| **Time-varying rate** | Rate = cost assigned to a period ÷ class kWh in that period. Pepco took period shares from 2021 hourly class load and applied them to forecast sales [S3, Bonikowski, p. 46] | Hourly load per customer, tied to period totals | Assuming customers shift use. Report no-shift first, then a sourced elasticity |
| **Demand charge** | $/kW × each month's highest 30-minute kW | Sub-hourly load per customer, never averaged first | Averaging loads across customers understates billed kW. At $21.13 per kW, a 10 kW error is $2,536 a year |
| **Fixed charge** | As in Part 3 | Usage spread, income, discount status | Stopping at the average customer |
| **Riders** | Add each one: rate × its own base, with its own exemptions | kWh, kW, discount and supply status | Percentage riders. RMI had to correct several by hand [S9] |
| **Decoupling** (revenue trued up to a target) | Surcharge = (target − actual revenue) ÷ forecast kWh | Change in class sales | Treating lost sales as savings for everyone |

**Cost-shift tests.** Three questions are often confused:

1. *Does the class cover its cost?* Use the class rate of return (Step 2).
2. *Who pays more after the change?* Use bill differences. In Part 3, segments A and C pay about $8.5 million more a year, and D and E about $8.6 million less.
3. *Does each customer pay its own cost?* Use the Bill Alignment Test: bill − (hourly load × marginal cost + a share of the residual). The residual is the revenue requirement left after marginal costs are recovered [S10, eqs. 1–6].

The third depends on a value judgment. In the authors' example, a customer pays $889 against a marginal cost of $531. Splitting the residual equally per customer adds $398, so the customer underpays by $40. Splitting it by kWh adds $351, so the same customer **overpays** by $7 [S10, §3.1]. Switchbox's Rhode Island notes show the same sensitivity: heat pump customers' delivery cost is $11.5 million, $14.5 million or $24.2 million, depending on the split [S8, `passthrough_cost_allocation_and_rate_design.md`]. Always show at least two splits.

### Part 6. How analyses are presented and attacked

| Challenge | What happened in Formal Case 1176 | Lesson |
|---|---|---|
| **Program enrolment ignored** | The People's Counsel argued rates would be unaffordable for the bottom 20% of households. Pepco replied that discount customers' distribution charges are fully offset. The Commission cited the discount in adopting Pepco's allocation [S4, ¶428, ¶446] | Model eligible, enrolled, and eligible-but-not-enrolled households separately. The last group is the argument |
| **Baseline** | Pepco's headline view starts from "effective rates", after an adjustment for changed sales. For a 614 kWh home it shows +$7.52; from the rates actually paid, $25.20 to $32.16, it is +$6.96. The building owners argued the adjustment amplifies actual impacts for large customers [S11, p. 110] | Show both baselines |
| **Total bills dilute the increase** | The same party said supply and rider assumptions were too simplified to rely on, and that comparisons should be limited to base rates [S11, p. 20] | Lead with the charge at issue; show the total bill second, with dated assumptions |
| **Determinants wrong** | Earlier double-counted demand led to a $15.3 million write-off [S4, ¶458, ¶470] | Publish a proof of revenue |
| **Forecast omits electrification** | The People's Counsel argued costs were counted but added sales were not [S4, ¶313] | Keep baseline and electrified cases separate |
| **Workpapers opaque** | The building owners objected to a cost file of "hardcoded values" with no formulas or sources [S11, p. 87] | File live formulas and sources |

Advocates often rely on the utility's own figures. The DC Attorney General's witness quoted Pepco's average residential percentages rather than a separate distribution [S12, p. 7]. A sound distribution would add something new to that record.

**Workpaper standard.** The Commission required the compliance filing to include all workpapers in electronic format, a narrative deriving each rate element, and an officer's certification of accuracy [S4, ¶590]. For our work, I recommend: raw inputs with document and page; the tariff file with effective dates; live calculations; the proof of revenue; the reconciliation table; the assumptions list; and a reproduction of filed bills. *(Judgment.)* A sponsoring witness must be able to explain every step under questioning. The case is on remand for a trial-type evidentiary hearing [S13].

## Where error enters

| Step | Error | Size found | Check |
|---|---|---|---|
| Determinants | Forecast differs from actual | About 12% for 2026 residential (Q10 Check) | Run both targets |
| Usage spread | Totals tie but blocks do not | About 5% per block in my illustration | Block-level calibration |
| Averaging | Pricing the average instead of the spread | Distribution revenue understated by 6.1% (Q10) | Bill individuals, then average |
| Multifamily loads | Sample overstates use | Up to about 30%; ±8% after correction [S8] | Compare by housing type |
| Income and burden | Survey-based and averaged | Federal tool matches utility revenue within 1% for most utilities *after* being rescaled to it, so that is not independent validation [S14, §3.2] | Report ranges |
| Simulated loads | Not actual customers | Berkeley Lab says its results "are not intended to represent actual bill impacts for the utilities in our study" [S15, p. 2, fn. 2] | Label as modelled |

**Largest error for our use:** the spread of usage within a class, and its link to income. Filed totals constrain the first weakly and the second hardly at all.

## What contradicts or complicates the answer
- **Cost studies are not neutral inputs.** The Regulatory Assistance Project advises presenting a range of studies rather than one answer [S16, §27.1]. Class allocation can move bills more than rate design does.
- **Distributional analysis is supported, but not standard in this case.** The same manual says rate design looks at smaller groups "or even individual customers". It cites Fort Collins, where apartment residents and small users would have been harmed without that check [S16, §28.1].
- **Modelled distributions vary widely.** One laboratory study of four utilities found that 25% of customers at two of them would see bills rise by at least 27% and 38% after electrifying [S17]. No comparison with billed outcomes was reported.

## What it cannot do, and what it takes
**Cannot do:** identify actual winners and losers; predict a named customer's bill; prove a cross-subsidy without a stated residual rule; or validate income effects without billing data linked to income.

**Common misuses:** quoting only the average customer; comparing unlike baselines; mixing forecast weights with actual sales; giving a discount to every eligible household; and calling a modelled result a measured one.

**Takes (judgment):** a spreadsheet for Steps 1–6; Python, a tariff engine and a housing sample for Steps 7–8; and a rates specialist's review before anything is filed. Riders are likely the largest manual task. I found no published effort figures.

## Gaps
- **OPC's own testimony was not opened.** Its positions come from the Commission's order. Obtaining it would show how the "bottom 20%" figure was built.
- **Blocked hosts:** Switchbox's Massachusetts, New York and Rhode Island reports; the Pepco supplier page; the Pennsylvania and Illinois rules; California fixed-charge testimony; the MIT Chicago study. I read Switchbox's method notes, not its published reports.
- **I found no published test** of stock-model bill distributions against real ones. A utility bill-frequency table would close most of this gap.
- **Only one jurisdiction** was traced end to end.
- I did not search for video; none is used.

## New questions raised
1. Will Pepco supply a bill-frequency table by schedule, housing type and discount status?
2. Does the Pepco supplier page match the filed class totals?
3. Why do the two discount enrollment figures differ (about 17,000 against 26,000)?

## What this means for our model

**The model must supply:** customers by schedule, housing type, heating fuel, income band, discount status (eligible and enrolled) and supply status; monthly kWh; hourly or 30-minute load where rates need it; gas therms; and weights.

**Filings must supply:** the revenue requirement, class allocation, determinants, tariffs, riders, discount rules, filed bills for testing, and any marginal costs.

| Choice | Status |
|---|---|
| Treat Steps 1–5 as filed inputs, with a small calculator to re-derive rates when a scenario changes the revenue or the design | Supported |
| Require a proof of revenue and reproduction of filed bills before any result | Supported |
| Calibrate weights to customers and kWh **by block and season**, not only to totals | Supported for block-rate classes (arithmetic); tolerance open |
| Store two named targets, filed forecast and actual, and never mix them | Supported |
| Model eligible and enrolled discount customers separately | Supported |
| Correct multifamily loads before weighting | Judgment; test on DC first |
| Report distribution and total bills, from both tariff and effective baselines | Judgment |
| Report share better or worse off, median, quartiles, and results by segment | Judgment |
| Include gas bills and the gas customer-charge exit in every electrification case | Supported |
| Offer the Bill Alignment Test with at least two residual splits | Supported |
| Use the Pepco supplier page for class load shapes | Open; confirm access and terms |
| Label demand-charge distributions illustrative | Judgment (agrees with Q10) |

## Sources
All accessed 2026-12-23. Earlier findings cited by ID: Q5, Q10 (their Check sections override their bodies).

| # | Title | Author / organization | Date | Type | URL |
|---|---|---|---|---|---|
| S1 | Electric Utility Cost Allocation Manual (chapters 2–3 read, pp. 12–27) | NARUC | 1992 | Industry body | https://pubs.naruc.org/pub/53A3986F-2354-D714-51BD-23412BCFEDFD |
| S2 | Compliance filing, FC1176-2024-E-397 (Att. B, D, F) | Pepco | 2024-12-11 | Regulatory filing | https://edocket.dcpsc.org/apis/api/Filing/download?attachId=215541&guidFileName=23eeb37e-4005-4eda-822e-e66ea2c70429.pdf |
| S3 | Conformed Direct Testimony, FC1176-2024-E-368 (Gardiner; Bonikowski) | Pepco | 2024-08-12 | Regulatory filing | https://edocket.dcpsc.org/apis/api/Filing/download?attachId=209145&guidFileName=5d3b6ca4-24f2-40c2-8eb6-41198d444ccf.pdf |
| S4 | Order No. 22328, FC1176-2024-E-394 (later vacated) | DC PSC | 2024-11-26 | Regulatory filing | https://edocket.dcpsc.org/apis/api/Filing/download?attachId=214935&guidFileName=ebccb9f7-667d-4758-af81-1489de100f91.pdf |
| S5 | Standard Offer Service rates, FC1017-2026-E-1116 (Att. C) | Pepco | 2026-05-27 | Regulatory filing | https://edocket.dcpsc.org/apis/api/Filing/download?attachId=243515&guidFileName=d0b8b55c-6de8-4346-a7f8-8bfcf7b1daef.pdf |
| S6 | Rate Schedules for Electric Service in DC (Rider RAD) | Pepco | 2025-10-31 | Regulatory filing | https://www.pepco.com/cdn/assets/v3/assets/bltbb7c204688a1a6a8/blt1592c0ff5185f738/690a342cfe9682294aae2e78/Current_DC_PIV_Green_Rider_Eff_11.1.2025_-Fi_.pdf |
| S7 | Compliance filing, FC1180-2025-G-258 (present and proposed revenue by class; Rate Schedule 1) | Washington Gas | 2025-11-25 | Regulatory filing | https://edocket.dcpsc.org/apis/api/Filing/download?attachId=233562&guidFileName=bca3a533-1c9d-4ffc-8611-747c9e078799.pdf |
| S8 | rate-design-platform: method notes and READMEs (main branch; code not run) | Switchbox (non-profit) | 2026 | GitHub repository | https://github.com/switchbox-data/rate-design-platform |
| S9 | Electrification Rate Design Analysis Assumptions | RMI | 2026-06 | Industry; non-profit | https://rmi.org/app/uploads/2026/06/RMI-Electrification-Rate-Design-Analysis-Assumptions.pdf |
| S10 | The Bill Alignment Test (accepted manuscript) | Simeone, Gagnon, Cappers, Satchwell | 2023 | Peer-reviewed | https://www.osti.gov/servlets/purl/1971884 |
| S11 | Direct Testimony of Bruce R. Oliver, FC1176-2024-E-75 | Apartment and Office Building Association (AOBA) | 2024-01-12 | Regulatory filing | https://edocket.dcpsc.org/apis/api/Filing/download?attachId=198487&guidFileName=d3efb124-dc2e-41c2-9d76-4574cc00d9a4.pdf |
| S12 | Direct Testimony of Courtney Lane, FC1176-2024-E-77 | DC Office of the Attorney General | 2024-01-12 | Regulatory filing | https://edocket.dcpsc.org/apis/api/Filing/download?attachId=198490&guidFileName=0bbfd5d5-0f62-4a81-b3ff-5d8a38d5c15f.pdf |
| S13 | Order on remand, FC1176-2026-E-620 | DC PSC | 2026-05-08 | Regulatory filing | https://edocket.dcpsc.org/apis/api/Filing/download?attachId=242547&guidFileName=611ffcf2-7a3a-4b4c-97e7-31ad7ab2350d.pdf |
| S14 | LEAD Tool Methodology | US DOE | 2024-12 | Government | https://www.energy.gov/sites/default/files/2024-12/lead-methodology_122024.pdf |
| S15 | Building efficiency, electrification, and distributed solar PV bill savings under time-based retail rate designs | Kahn-Lang, Miller, Satchwell, Present (Berkeley Lab) | 2024-02 | Laboratory or agency | https://eta-publications.lbl.gov/sites/default/files/ee_pv_electrification_customer_bills_final_report_vfinal.pdf |
| S16 | Electric Cost Allocation for a New Era | Regulatory Assistance Project | 2020-01 | Industry; non-profit | https://www.raponline.org/wp-content/uploads/2023/09/rap-lazar-chernick-marcus-lebel-electric-cost-allocation-new-era-2020-january.pdf |
| S17 | The Customer Bill Impacts of Efficient Building Electrification | Miller, Satchwell, Kahn-Lang (ACEEE Summer Study) | 2024 | Conference | https://www.aceee.org/sites/default/files/proceedings/ssb24/pdfs/The%20Customer%20Bill%20Impacts%20of%20Efficient%20Building%20Electrification.pdf |

**Leads (search extracts only, not opened; not evidence)**

| # | Title | URL |
|---|---|---|
| L1 | Pennsylvania PUC document on billing analysis and bill-frequency distributions | https://www.puc.pa.gov/pcdocs/1073852.pdf |
| L2 | Illinois Administrative Code, Title 83, Part 285 (bill-frequency data) | https://ilga.gov/ftp/JCAR/AdminCode/083/083002850H51350R.html |

## Check
Independent source check, 2026-12-23.

**Verdict:** passed with corrections. The chain is right, its figures match the filings, and every number in the worked example reproduces. Two corrections matter for our model: matching block totals does not pin down who wins and loses, and the revenue-allocation step explains the wrong percentage.

**Claims checked:** about 75 of 85, including every figure in Parts 1, 3 and 4. All 17 cited sources were opened. S1 is scanned, so I read printed pages 13, 16–18, 25–26 and 28–30 as images. S15 refused my download; I read the researcher's saved copy.

**Not checked:** L1 and L2 (hosts blocked, still leads); parts of S3's exhibits D-1 and D-3; the DOE map of errors behind S14; Switchbox's code (read, not run); some Q5 and Q10 figures, taken from their Check sections.

**Calculations rerun.** The study does not say it kept a script. I found the researcher's working script in the session scratch folder and ran it. It reproduces the segment bills, percentages, burdens, 666 kWh break-even, RAD credit change ($58,919), reconciliation table, $151,991,913 and heat pump costs. I checked its inputs against S2, S5 and S7. The script should be kept in `analysis/M10-tests/`.

### Problems

| Claim | Source | What is wrong | Severity |
|---|---|---|---|
| "Calibrate weights to customers and kWh **by block and season**… Supported for block-rate classes (arithmetic)" | Part 4; my test | Overstated. Within this example, scaling only customers and kWh misses class revenue by 0.26% and moves no segment's result by more than $0.23 a month. And matching all five totals does not fix the answer: see the test below | Changes a model choice: "useful, not sufficient" |
| "Totals tie but blocks do not: about 5% per block in my illustration", listed under "Where error enters" | Part 4 | The 5% comes from invented starting weights. It is not evidence of error size | Changes how the figure may be used |
| "2.3 × 9.38% = 21.58%", then Schedule R's target | S2, Att. D, pp. 2, 5, 10 | 21.58% is not Schedule R's increase. It is a step based on a **$51.3 million** shortfall in the 2021 test year, used only to derive each class's **share** (42.69%). That share is then applied to the approved increase, after direct assignments. The actual 2025 increase is **32.85%**. The text gives both percentages without connecting them | Misleads a reader learning Step 3 |
| "Hold something back… such as the small public sample of customer bills" | S3, Ex. E-13 | Too small. Schedule R has 50 bills: 10 in each of five months. The ten for July 2021 (mean 12,185 kWh) are implausible, which leaves 40. No housing type or income is given | Changes a procedure step |
| "Residential was −3.86%" | S2, Att. D, p. 2 | This is Schedule R only. Master-metered apartments (Schedule MMA) earned **+9.09%**. Figures are for the 2021 test year | Changes a reading; matters in an apartment-heavy city |
| Net change if the home "leaves gas": +$76 and +$24 a year | S7, Att. A | The 625-therm average covers all gas uses. The example treats 600 therms as heating only and adds no electricity for water heating or cooking, yet credits the full gas customer charge. A home that leaves gas must electrify those uses too | Understates cost; the omission is not listed |
| Revenue requirement formula, then "*Output:* … $99,683,000" | S1, p. 26; S2, Att. D, p. 5 | The formula gives the **total** requirement ($648,955,873 for 2025). The $99.7 million is the increase over present revenue | Clarity |
| Time-varying rate = period cost ÷ period kWh | S3, Bonikowski, pp. 45–46 | Omits a step. Pepco first scales the period costs by allocated class revenue ÷ test-period revenue in the cost study. Without it the rates do not recover the class target | Method step missing |
| ResStock "up to about 30% above reported sales for some utilities with many multifamily homes" | S8 | The table shows one such utility, Con Edison (+29%, 81% multifamily). Rhode Island (41% multifamily) was +7.5%. New York and Rhode Island only | Narrows the evidence |
| "about 12%" forecast error | Q10 Check | Drops Q10's caveat that class definitions and billing timing may differ | Minor |
| "RMI had to correct several by hand" | S9 | The detailed example is one utility, Xcel Minnesota | Minor |
| The adjustment amplifies impacts "for large customers" | S11, p. 110 | The witness says "customers in the District" | Minor |

### Reasoning weaknesses
**Block totals leave the answer open.** I kept the filed customers and four block totals exact and let the mix of customers vary. Under the study's own rate change:

| Customers allowed | Share who could pay more |
|---|---|
| Any monthly use from 0 to 3,000 kWh in each season | 0.5% to 99.6% |
| 100 to 2,000 kWh, with summer and winter use within a factor of two | 35% to 90% |

These are mathematical extremes, not likely values. They ignore the discount credit. But they show that the shape of the usage distribution comes from the housing sample, not the filing. The study says totals constrain the spread "weakly"; this shows how weakly. A bill-frequency table is therefore the most valuable single request.

- **Some agreement is built in.** The segments were searched for a mix that fits, as the study partly discloses. Step 7's near-exact revenue match is therefore no test of the method.
- **"65% of customers pay more" is illustrative.** It must not be quoted as a DC finding.
- **One jurisdiction and one vacated order** support the "accepted method". The manuals support the general chain; the 2.3 multiplier and effective-rate baseline are Pepco practice.

**Six-part standard:** met. The weak part is effort: no time estimate, which the study admits.

### The Pepco supplier page
**Not opened.** The page is not on www.pepco.com. It is on a separate host, `supplierrt.pepcoholdings.com`, which this session's network blocks. The www.pepco.com supplier addresses I tried return only an empty page shell without their content.

A web search independently lists the page under the title "Supplier Relations – Pepco Holdings", with menu items for Pepco profile data and "Sales Without UFE" (unaccounted-for energy). So the page exists. What it publishes is still known only from [Switchbox's note](https://github.com/switchbox-data/rate-design-platform/blob/main/context/code/data/phi_sales_without_ufe.md) and its download code:

- **Address:** https://supplierrt.pepcoholdings.com/login/suppliersupport/SalesWithoutUFE.aspx, no login.
- **Content:** kWh for each hour, one row per day and service type, for Pepco DC, Pepco Maryland and two Delmarva areas.
- **Classes:** three only: RESIDENTIAL, SMALL, LARGE. **Not rate schedules**, and no published definitions. It cannot separate Schedule R from MMA, or MGT LV from GT LV.
- **Period:** 1 March 2020 to a few days before download.
- **Quality:** net of customer solar; the repeated autumn hour is missing; recent days may be revised.
- **Coverage, 2024:** the DC total is 98% of federal reported sales. The DC residential series was not compared separately. Maryland non-residential shows only 56%, unexplained.
- **Terms:** offered "AS IS", for information, in response to COVID-19. It could be withdrawn.
- **Also there:** average load profiles per customer by class, back to at least 2019.

**To close this:** allow `supplierrt.pepcoholdings.com` in the network settings, or have someone open the page and save the DC table.

### What the synthesis may rely on
- The chain, the Schedule R arithmetic, the proof of revenue and the usage ladder.
- The worked example as teaching arithmetic.
- The case-record positions in Part 6, and the Bill Alignment Test example.
- Both reconciliation factors as Switchbox practice.
- Separate treatment of enrolled and eligible discount households.

### What it must not rely on
- Block calibration as enough to identify winners and losers.
- The 5% block error, the 65% share, or the +$76 and +$24 as evidence about DC.
- 21.58% as Schedule R's increase.
- The public bill sample as a residential validation set.
- The supplier page as confirmed, or as a source of load by rate schedule.
