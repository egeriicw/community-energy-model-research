# DD2. Pepco's other DC dockets: second pass

**Check status: passed with corrections.** Follow-up to lane D. Access date 2026-12-24 for every source.

## Answer in five lines

1. **Demand response: nothing measured is public.** Every kW Pepco reports for its air-conditioner programme is devices times an assumed value. What is new is device counts by feeder for 2018 and 2021, and every event from 2013 to 2022.
2. **EV charging: public chargers only.** Metered kWh by the hour the session began, 2023 to 2026. No home-charging or managed-charging result was found.
3. **The sales conflict is largely explained.** Pepco told the People's Counsel in 2011 that the monthly market report leaves out customers billed separately by their supplier. Calibrate to the billed figure, about 10.1 TWh.
4. **Feeder load exists but is not public.** Pepco gave its consultant 2024 hourly load for 812 of 827 feeders and 41 of 45 substations. This is the most valuable data to request.
5. **Aggregation rule: at least 5 accounts, none above 80% of the energy.** Confirmed through Pepco's own recital of the law. We could not open the official Code page.

## What was opened

"Opened" means downloaded, turned into text and searched by keyword. About 30 filings were read at the relevant pages; the rest were not read through.

| Set | Filings |
|---|---|
| Public Pepco filings lane D left unopened, outside FC1176, FC1156 and FC1139 | 152 of 152 |
| The three filings lane D could not download (248502, 249982, 251533) | 3 of 3 |
| Filings by other parties in related dockets, 2024–26 | 927 |
| Older Pepco filings on load control, EVs and efficiency, 2012–2023 | about 95 |

We count 253 unopened filings where lane D says 258. We inferred ours from its download folder, so five may be missing from our list. The other 101 belong to the researcher on FC1176, FC1156 and FC1139 (one of them, 221306, is filed under DR1176).

The 152 by docket (each counted once): FC1119 merger 41; PEPISCR 11; PEPACR 9; FC1150 and FC1151 9; FC1182 9; RM40 8; FC1167 7; FC1170 7; ET 2019 to 2026 7; PEPIA 6; GD dockets 6; FERC 4; ASMT, ET00-2, FC712, FC1184, PEPCAM and RM9 3 each; MOU 2; FC939, FC1134, FC1144, FC1163, PEPADTR, RM29, RM48 and RM49 1 each.

## Catalogue

All are public PDFs. Download form: `https://edocket.dcpsc.org/apis/api/Filing/download?attachId=<id>&guidFileName=<guid>.pdf`. Both parts are in the source table at the end.

| ID | What | Filing, docket, date | Measures, detail | Need served; join key | Quality |
|---|---|---|---|---|---|
| D2-1 | Load control by feeder | 141824, DR1086-70, 11 Nov 2021 | participants, assumed kW; 350 rows by substation and feeder | VPP; feeder `14001`, `64` | kW assumed. Some feeders pair few participants with large kW (Wesley 75: 11 and 74.48) |
| D2-2 | Load control by substation and feeder | 77700, DR1086-56, 12 Jan 2018 | premises, 345 feeders; 2016 kW by substation | VPP; feeder, substation name | scan, checked to totals. Text says "20,611.5 MW"; it is kW |
| D2-3 | Control events 2013–2022 | DR1176-35, AOBA request 9-19 (attachment 193197) | date, hours, units, assumed MW; 20 events | VPP; date | Pepco states it multiplied units by "the deemed value" |
| D2-4 | Programme costs, MW cleared, participants 2018–2020 | 139335, DR1086-66, 26 Aug 2021 | annual, DC | VPP | |
| D2-5 | Public charging by start hour | 198702, 207213, 216562, 225812, 246244; FC1130 and FC1155, twice a year | kWh and sessions, 24 hours by network | EV; hour, network | read from charts; two periods not stated |
| D2-6 | Electrification study | 230552, FC1167, 31 Oct 2025, 207 pages | 2024 peaks by substation (chart), charging shapes (assumed), upgrade costs | grid, EV, planning; substation number `7`, `212` | study shapes come from California and national models |
| D2-7 | Residential on-peak share, 2019 | 105193, FC1130, staff request 4 | kWh a customer, % on-peak, monthly | tariffs; month | whole class, not EV owners |
| D2-8 | Loss factors and 2022 loss study | 245448, ET2026-02, 10 Jul 2026, 59 pages | factors by class; monthly MWh | power flow, sales; rate class | study covers DC and Maryland together |
| D2-9 | Efficiency potential study | 188674, FC1160-110, May 2023 | 2021 GWh by 14 building types and 6 home types | load; building type | billed sales split by consultant. Total kWh per sq ft misprinted as 73.6; it is 16.6 |
| D2-10 | Multifamily retrofit results | 207081, FC1148 | measures installed, estimated savings, 2021–24 | retrofits; measure | estimates, not metered |
| D2-11 | Three-year efficiency plan | 138177, FC1160, Aug 2021 | forecast MWh and MW | retrofits | proposal, not results |
| D2-12 | Why two sales totals differ | DR1087-81, OPC request 10-52, 15 Nov 2011, PDF page 60 | one-paragraph answer | calibration | fifteen years old |
| D2-13 | Solar and storage approvals | 248502 and 251533, FC1050, 15 Sep and 16 Nov 2026 | kW by system; kept by quadrant only | solar; quadrant | public list carries addresses, which we dropped |

## What the tables show

### Demand response

- **The programme's kW is an assumption.** Pepco says of its 437 MW total that it "is determined by multiplying the number of air conditioning units controlled during each event by the deemed value" [D2-3]. Our 20 events add to 436.94 MW, the printed total. Each equals units times 0.873 kW.
- **Pepco has used several values.** 0.873 kW a unit in the event table, 0.8125 kW a premise in 2016 [D2-2], and about 0.99 kW a participant in the 2021 table (our division) [D2-1].
- **System events reached 26,995 to 29,098 units from 2014 on, almost always for four hours.** Two were local: Harvard substation on 22 June 2017 (357 units, 0.31 MW) and Florida Avenue on 27 July 2019 (575 units, 0.5 MW) [D2-3]. The Harvard event followed two damaged cables, Pepco's first targeted use [D-82296]. They show a real local dispatch, but not its measured effect.
- **By feeder, 2021:** 25,142 participants, matching the print. Our kW rows add to 24,912.19 against 24,911.47 printed, a 0.72 kW difference we could not trace.
- **By feeder, 2018:** 25,374 premises, matching the print. Two counts read "so" in the scan and were taken as 50; the total then agrees.
- **By substation, 2016:** 25,369 premises and 20,611.5 kW, both matching.
- **PJM MW cleared fell** from 18.4 (2017/18) to 8.0 (2020/21) [D2-4]. The latest merger report gives 23.395 MW for 2025 [D-251043, Table 7.3], close to lane D's assumed total for 2025 Q4 (23.40 MW). It is not a measurement.
- **Where measured results may be.** Pepco says it did a load impact evaluation of its older Maryland programme in 2010 and a dynamic pricing evaluation in 2012. Both were filed only as electronic attachments that are not in the PDF [D-48598].

**Judgment:** use the feeder counts for where devices are. Do not use the kW as performance; test the VPP module with a range.

### EV charging

| Period | Chart total, kWh | Printed ward total | Difference | Highest start hour |
|---|---|---|---|---|
| 2023 H2 | 37,945 | 38,101 | −0.4% | 8 AM |
| 2024 H1 | 244,821 | 244,845 | 0.0% | 8 AM |
| Period not stated, 2025-02 report | 1,813,858 | 1,879,371 (full 2024) | −3.5% if it is 2024 | 9 PM |
| Period not stated, 2025 H1 report | 1,859,807 | incomplete | no check | 8 PM |
| 2026 H1 | 2,188,636 | 2,206,070 | −0.8% | 7 PM |

- **The pattern moved from workplace mornings to evening fast charging** as Tesla and EVgo sites opened. In 2026 H1, 35% of energy came from sessions starting between 4 and 10 PM.
- **2026 H1: 62,321 sessions, about 35 kWh each** (our division). The report prints an average of 55 minutes and 27 sessions a day; that rate does not fit 62,321 sessions in total, so its basis is unclear.
- **This is not hourly load.** Energy is booked to the hour a session starts. Coincident peak cannot be read from it.
- **Network splits are estimates** from chart colours. Small bars can be out by a third.
- **Bus charging** carries the same unit fault lane D found: about 331 million "kWh" in 2026 H1 is almost certainly watt-hours.
- **Home charging:** 261 customers were on the whole-house EV rate in the 2026 H1 report, up from 11 in February 2021. Pepco set the DC rate from Maryland customers' behaviour because DC data were too thin [D-113940]. We found no DC load for them.
- **The study's managed-charging shape is assumed:** half of charging in 6–9 AM and 2–7 PM moves to other hours, "based on a review of utility managed charging pilots across the US" [D2-6, technical appendix pp. 25–26].

### Load, ratings and solar by feeder or substation

- **What Pepco holds.** Hourly 2024 load for 812 of 827 feeders and 41 of 45 substations, customer counts by class for each, 2024 peak, 2034 planned peak and rated capacity [D2-6, technical appendix pp. 14–16]. Of these, only charts without feeder names are printed.
- **What is printed.** One chart gives 2024 peak MW by substation number (p. 17). We did not digitise it, because lane A covers the annual reports that print substation loads.
- **Headline.** Peak grows 557 MW by 2040 (26%) without new electrification and 1,097 MW (52%) with it. That implies a 2024 peak near 2,100 MW. Most of the system peaks below 75% of rating (summary report pp. 16–18).
- **Planning costs:** $11 million a mile for a new 13 kV feeder of 8.5 MVA, $6.2 million to convert a 4 kV feeder, $8 million for a transformer bank, $294 million for a 210 MVA substation (technical appendix p. 22).
- **No filing we opened gives solar kW by feeder.** Lane D's quarterly additions by substation remain the best public source.
- **Solar and storage approvals to 31 October 2026** [D2-13]: 24,262 entries, 313.0 MW AC. The list prints no total. As a check, the same method on lane D's October list gives 24,092 entries and 311.08 MW, against lane D's 24,093 and 311.12. The two lists fill lane D's gaps for August and October.
- **About 19.3 MW of that is not solar.** Eleven entries are co-generation or another source, so solar alone is about 291 MW and storage with another source 2.4 MW. Lane D's file `interconnected_solar_by_quadrant_monthly.csv` includes these entries under a solar name; **subtract them before use.** About 15 lines in each list did not parse.
- **Join tested.** All 350 feeder codes of 2021 and all 345 named feeders of 2018 are in lane D's `feeder_master.csv`. For the 317 feeders in both the 2021 table and lane D's 2023 Q4 table, assumed kW correlates at 0.97.
- **Small counts.** 72 of the 2021 rows and 68 of the 2018 rows are below five. They are public, but do not show them in the product.

### Energy efficiency

- **2021 sales by building type** [D2-9]: offices use 65% of non-residential energy (large 4,201 GWh, small 450). Segments add to 7,140 GWh against 7,138 printed, and 431.2 million sq ft, matching. The six home types add to 350,578 homes and 2,554,342 MWh, both matching. Pepco's billing data identified 92% of non-residential energy.
- **It is billed sales with some classes moved.** Its residential figure (2,554 GWh) equals the billed residential classes (2,287) plus master-metered apartments (268). Its 9,693 GWh total is 466 below billed 2021 sales. Rapid transit and street lights (395) would account for most of that; this is our inference.
- **Multifamily retrofits, 2021–24** [D2-10]: 3,186 households, 9.89 million kWh a year of estimated savings. Installed measures add to 38,087, matching. The programme could not track savings per building.
- **Pepco reports no efficiency results of its own.** The 2021 plan (248,817 MWh over three years) and the potential study (887 GWh by 2032) are forecasts. The potential study says Pepco had no existing efficiency programme in DC.

### Losses

To turn metered load into load at the PJM level, multiply energy by 1.06143 for homes and small business, and by 1.03435 for large time-metered classes [D2-8]. In 2022 the whole Pepco system, Maryland included, metered 23.64 TWh. Months add to the printed totals within 1 MWh.

## The sales conflict: 9.1 against 10.1 TWh

| Period | Market report, GWh | Billed, GWh | Gap | Share of billed | Gap in residential | Gap in non-residential |
|---|---|---|---|---|---|---|
| 2009 | 9,149.9 | 11,845.6 | 2,695.7 | 22.8% | – | – |
| 2020 | 8,833.9 | 9,859.6 | 1,025.7 | 10.4% | −1.0 | 1,026.7 |
| 2021 | 8,936.5 | 10,158.7 | 1,222.2 | 12.0% | 22.0 | 1,200.2 |
| 2022 | 9,114.5 | 10,185.8 | 1,071.3 | 10.5% | 17.6 | 1,053.7 |
| 2023, Jan–May | 3,524.0 | 3,941.6 | 417.6 | 10.6% | 51.1 | 366.5 |
| 12 months to Aug 2026 | 9,128.2 | 10,137.2 | 1,009.0 | 10.0% | – | – |

**Cause.** The People's Counsel asked this same question in 2011. Pepco answered: "The primary difference between the sales reported in the Cost of Service Model and the Monthly Market Monitoring Report is that the Monthly Market Monitoring Report does not include sales for duel [sic] billed customers" [D2-12]. A dual-billed customer gets one bill from Pepco for delivery and another from its supplier for energy.

| Possible cause | Finding |
|---|---|
| Dual-billed customers left out | **Pepco's stated cause (2011).** Fits today's pattern: nearly all the gap is non-residential |
| Supplier-served load left out | No, not as a whole. The report has a supplier column; only the dual-billed part is missing |
| Losses | No. Losses would touch homes too, and homes agree within about 1% in 2020–22 |
| Unbilled or billing-month timing | No. Timing would even out over a year; the gap is 10% every year |
| PJM against billed | No sign of it. The market report would be higher, not lower |
| DC against whole system | No. The whole system is 23.6 TWh |
| Weather correction | No. Both are actual sales |

**Confidence:** high that the billed figure is the complete one; medium that dual billing explains all of today's gap, because the statement is from 2011 and the current reports carry no note. The narrower share since 2009 would mean fewer customers are dual-billed; we have no count to prove it.

**What to do.** Calibrate to billed sales. Use the market report for residential trends. Treat its non-residential MWh, and probably its MW and supplier shares, as incomplete.

## The aggregation rule

**D.C. Code § 34-1507(a)(3)**, as recited in Pepco's filing of 3 September 2020 (FC1130-603, filing 108974, pp. 12–14):

> "(1) Aggregated consumption data may be provided under the following circumstances: (A) at least 5 customer accounts must be aggregated; (B) no single customer may represent more than 80% of the total aggregated energy consumption; and (C) no individual customer-identifying information may be included."

- **Second source:** the FC1160 working group report of 27 April 2021 (filing 126387, p. 9) uses "no fewer than five customers where no single customer represents over 80% of load".
- **Not confirmed:** the official Code text. A search extract matches the three tests but ends in "unless:", so **there is an exception we have not seen**. Have counsel read the section.
- **PSC rule, read in full:** 15 DCMR § 308 (final rule 14 December 2018) **sets no aggregation threshold**. It bars disclosing a customer's information or use without consent, except to the Commission and under the utility's privacy policy (308.3). It exempts billing, credit, service, "legitimate business activities" and uses "otherwise authorized by law" (308.4).
- **How Pepco applies it:** ZIP-level totals must still pass the 5 and 80% tests. A building with four or fewer tenants needs a release from each [108974].
- **Meaning for us (judgment):** a ZIP, feeder or building-type total can pass. A single large building with one account cannot, without consent.

## Surprises

- The answer to the sales question was already in a 2011 data response.
- Pepco has complete hourly feeder data for a year close to its design weather, assembled and cleaned, in a consultant's hands.
- The People's Counsel asked for the study's workbooks. Pepco's answer (filing 233824, 22 December 2025) cites three spreadsheets as "Electronic Only"; they are not in the public file.

## Still missing

- Any measured kW from a load control event in DC.
- Hourly EV load, home or managed.
- Feeder load, rating and solar with feeder names.
- The full text of § 34-1507 and its exception.
- A current statement that dual billing is still the cause, with the customer count.

**Requests to consider, in order:** (1) the "Electronic Only" files of OPC request 6-1 and the study's hourly feeder data, through the People's Counsel or a Commission data request; (2) one question to Pepco on dual-billed MWh; (3) the 2010 and 2012 Maryland evaluations.

**Unopened or unread:** the 101 filings left to the other researcher. Within our set, the 2024–26 annual consolidated reports were searched but left to lane A. The FC1182 working group papers and the comments on the value of solar and storage were sampled, not read. Four filings are scans with no text (201680, 220219, 225277, 237592). Charging charts from 2021 to mid-2023 were not digitised.

## Log

- All downloads succeeded, including the three that failed for lane D.
- `dcregs.dc.gov`: chapter list and § 308 text opened.
- The official D.C. Code site was not reachable. A command that tried several hosts, including copies of the Code, was refused by the session's permission check; we did not retry it.
- Searching for the class mix that would explain the sales gap gave no unique answer, so we name no class.
- Checks: `analysis/D-D2/` holds the scripts; each prints its total beside the printed one.

## Sources

Accessed 2026-12-24. Use the download form above.

| Source | attachId | guidFileName |
|---|---|---|
| 141824 | 143013 | 6d818a00-d934-4c5e-9b01-4e1a5afd0661.pdf |
| 77700 | 77171 | 48341ab7-c12a-422a-b254-7f2855814320.pdf |
| 139335 | 140522 | 0a754040-94a4-4fc2-b93d-2ae5781db689.pdf |
| 60544 | 18784 | f62ed674-b544-44ae-9330-34593400d4b7.pdf |
| 82296 | 80744 | 4919880c-762b-4b7f-9cb0-f476b2a1bc60.pdf |
| 48598 | 25327 | b882554f-5339-47f8-bcf5-ec129d81df64.pdf |
| 251043 | 252676 | 77fad672-1680-4dbc-9567-690b66ee851a.pdf |
| 198702 | 200064 | 437b714a-3c71-431f-b13a-5967e96e2e37.pdf |
| 207213 | 208626 | f965be1c-e8fa-4672-8efa-99b487053328.pdf |
| 225812 | 227331 | 035e6b63-2117-40ac-aa47-e69ef20a539e.pdf |
| 246244 | 247848 | 378bd311-5cbf-48af-a545-7bc4584c7840.pdf |
| 230552 | 232082 | 2371dff2-209a-4f1e-ba8d-cc87aa6eada3.pdf |
| 233824 | 235361 | 555ddd10-2e5d-4bf4-b04f-b108d335a328.pdf |
| 105193 | 103514 | 844a2e86-fec4-49b8-a36b-718f14a90281.pdf |
| 113940 | 112308 | 73b23ccb-87dc-48ba-b134-e179310dbc23.pdf |
| 245448 | 247047 | 3b334fe4-9681-416f-aedc-d611310250d7.pdf |
| 188674 | 189987 | f8f16040-843a-44fe-a5a4-b62f490720df.pdf |
| 207081 | 208494 | 22f74fdd-e5b8-407a-9ea4-0c0b707bcfd7.pdf |
| DR1087-81 | 32522 | f21e22fc-69c5-4920-b437-8b4885f971c9.pdf |
| 248502 | 250120 | 1813d4c2-c94f-4234-a53d-45f646068cde.pdf |
| 251533 | 253168 | 4a4e0e92-ffc2-4f8c-9678-2e3499600320.pdf |
| 126387 | 124759 | 2a3e175f-50b4-4f2c-83a9-26d64fe62ee4.pdf |
| 216562 | 218012 | 18404bf4-c8e8-4ca6-aaaa-66ddc182779f.pdf |
| 108974 | 107307 | e46285bd-d53c-48f0-8efe-fbf81beddd31.pdf |
| 138177 | 139363 | cd2d3333-2c51-463b-aea0-23f987ddca27.pdf |
| 144303 | 145500 | 21d09960-a315-4033-9506-86cd865263ee.pdf |
| 167026 | 168273 | c991aa52-9c41-4da9-af88-1bb0ad66afac.pdf |
| 169820 | 171086 | 6d1d548c-cf20-43db-8f4e-0e8c838d46d0.pdf |
| 184221 | 185505 | 8bb286d7-1de0-42dc-bc07-b1c519432f8d.pdf |
| 191098 | 192431 | 30f0bf65-105c-4cfa-b15e-ce7ef76beaa0.pdf |
| DR1176-35 | 193197 | 7fe992b1-5e3b-4dda-bc21-159fee4b2389.pdf |

Also used: the annual market totals and billed sales in lanes B and D (`customers_sales_demand_monthly_2020_2026.csv`, `monthly_sales_actual_weather_corrected_2018_2023.csv`), and D-248787 as catalogued by lane D. 15 DCMR § 308: https://www.dcregs.dc.gov/Common/DCMR/RuleList.aspx?ChapterNum=15-3

## Check

**Verdict: passed with corrections.** Fresh reviewer, 2026-12-24. Scripts: `analysis/D-D2-check/`. The missing statute text was found, including its exception.

### The aggregation rule: official text

**Source:** D.C. Act 20-385, Sustainable DC Omnibus Amendment Act of 2014, section 102(b), enrolled original p. 4. D.C. Register Vol. 61, No. 33, 8 August 2014, notice N0049157: https://dcregs.dc.gov/Common/NoticeDetail.aspx?NoticeId=N0049157. It adds paragraph (3) to D.C. Official Code § 34-1507(a). Read from the scanned page:

> "(3) Aggregated consumption data may be provided under the following circumstances:
> "(A) When at least 5 customer accounts are being aggregated;
> "(B) When no single customer account represents more than 80% of the total aggregated energy consumption; and
> "(C) When no individual customer-identifying information is included, unless:
> "(i) The customer-identifying information is supplied by the person requesting the consumption data; and
> "(ii) The person requesting the consumption data owns the building for which the consumption data is requested."

- **The exception is narrow.** It relaxes only (C), and only for a building owner who supplies the identifying information. It does not relax the 5-account or 80% tests.
- **The tests count customer accounts.** Pepco's recital says "customer" in (B) and leaves out the exception. Quote the Act, not the recital.
- **Paragraph (2), same Act (p. 3):** the restriction does not apply to "(A) Lawful disclosures for bill collection or credit rating reporting purposes; or (B) Lawful disclosures to a building owner about the energy consumption of a non-residential tenant of the building."
- **A building owner has a separate route.** Section 101(b), adding § 8-1774.07(f), requires monthly whole-building totals on the owner's authorisation, with at least 5 accounts and none above 80% "other than an account registered to the building owner making the request".
- **Limit:** this is the text as enacted in 2014. Later amendments were not checked, because the Code site is blocked. Commission Order 22734 (November 2025) still cites § 34-1507(a)(3) as the aggregation provision. Counsel should confirm the current text.
- 15 DCMR § 308 sets no threshold: confirmed from the rule text.

### Tables re-read against the source

| Table | Values compared | Errors |
|---|---|---|
| `dlc_events_2013_2022` | 20 of 20 events, all columns; total 436.94 MW | 0 |
| `dlc_by_feeder_2021` | 350 of 350; 25,142 participants, 24,912.19 kW | 0 |
| `dlc_premises_by_feeder_2018` | 344 of 346 in the scan's text; total 25,374 | 0 (the 2 are the "so" readings or similar) |
| `energy_by_building_type_2021` | all non-residential values, homes and kWh per home | 0. The six residential GWh are not in the text in that form; not resolved |
| Loss factors, 2022 monthly MWh, on-peak share, efficiency forecast, retrofit tables | all values searched | 0 |
| `ev_charging_by_start_hour` | 2026 H1 energy labels read against the chart | 0 on labels |

Not re-read: `dlc_by_substation_2016_2018` beyond its totals, `dlc_participants_and_capacity_annual`, `ev_whole_house_rate_enrolment`, `interconnected_solar_by_quadrant` (its sums match the findings). The electrification study, the feeder join and the 0.97 correlation were not re-tested.

### Inferences

| Claim | Holds? |
|---|---|
| Dual billing explains 9.1 against 10.1 TWh | **Partly.** The 2011 answer is quoted correctly (DR1087-81 p. 60). It says "primary difference" and gives no quantity. No current source found confirms it. Medium confidence is right |
| The billed figure is the complete one | **Yes.** EIA-861, bundled plus delivery, gives 9,771, 10,069, 10,227 and 10,238 GWh for 2020, 2021, 2022 and 2025, against billed 9,860, 10,159, 10,186 and about 10,213 |
| Load control kW is assumed, not measured | **Yes.** Pepco's words, p. 367 of the PDF; table on p. 368. Test events are excluded |
| Charging data are not hourly load | **Yes.** The charts are headed "by start hour" |

### Problems

| Item | What is wrong | Severity |
|---|---|---|
| "There is an exception we have not seen" | Now found, above | Closes a gap |
| Volta in 2026 H1 (29,245 kWh in the table) | The chart shows Volta, but the report says no Volta data could be collected for either quarter (p. 9). The source contradicts itself; label the split unreliable | Minor |
| Charging as evidence for DC in general | The report lists only about 13 fast chargers, and Tesla is about 70% of 2026 H1 energy. This is a small programme sample, not DC charging | Limits use |
| `dlc_by_feeder_2021` kW per participant | Ranges from 0.008 to 142 kW. Tenth Street 15207W shows 142.26 kW for one participant. The source prints it so | Do not use kW by feeder |
| 72 and 68 feeder rows below five participants | Counts, not energy, so the statute's test is not directly met or failed. Suppress in the product | Care |

### What the synthesis may rely on

- **May:** the statute text above, device counts by feeder, the event list, loss factors, building-type energy (as a consultant's split), and total public charging by start hour.
- **Must not:** load control kW as performance or by feeder; the charging network split; bus charging kWh; the two charging periods the source does not date, as dated series.
