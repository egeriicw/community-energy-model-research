# Check of Path B (national library) in S1 and S2, version 1.2

**Checker:** independent, 30 December 2026. Neither workbook, note nor builder script was changed. Scripts: `analysis/S-pathB-check/`. ResStock 2025.1, ComStock 2025.3 and CBECS 2018 were downloaded afresh. No 2025 benchmarking energy was opened by me; the builders' files hold energy for 2018 to 2024 only, and a 2025 list with no energy fields.

## Verdict

| Workbook | Path B | Why |
|---|---|---|
| S1, ResStock | **Sound with named corrections** | The arithmetic reproduces. The switch does not reach the Combine sheet, the error bands follow no rule, and one test should be redone on better data. |
| S2, ComStock | **Sound with named corrections** | The arithmetic reproduces. The headline score does not mean what it appears to mean: against its own year the library is 24% low. |

The estimates can be used. The accuracy claims should not go to a client until corrections 1 to 6 are made.

## The fair headline

**ComStock.** Unscaled ComStock came within 3% of the 2024 electricity of DC's benchmarked offices, schools, hospitals, hotels, shops and warehouses together, but it is a 2018 library and read 24% low against the same kinds of building in 2018. It beats one citywide average, does not clearly beat the free national survey, and should not be relied on for shops, warehouses, small buildings or gas.

**ResStock.** Scaled to utility sales, ResStock missed six DC tests by 21% on average, against 18% unscaled and 20% for a scaled regional survey average, so the tests show no clear winner. It looks better on electricity alone (9% against 18%), but that split was chosen after the results were seen; it is untested for houses' electricity and should not be used for apartment gas.

## Corrections, most serious first

**1. S2: the good 2024 score is two errors cancelling.** `PathB_Score` rows 44 and 132 to 153; `README` B6 and B8; method note.
ComStock describes 2018. Scored on buildings of 50,000 sq ft and over with the same screens, it reads:

| Year | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 |
|---|---|---|---|---|---|---|---|
| ComStock against measured | −24% | −19% | −2% | −4% | −5% | −2% | −3% |

In 2018, offices were −29%, hotels −17%, retail −14%, hospitals −12%, warehouses −12% and schools −2%. The survey was also low that year, at −19%. The cause is a fall in use, not a change in which buildings report: 321 offices with stable floor area used 25% less in 2024 than in 2018. The workbook's own factor for 2018 (1.24, against 1.11) says the same.
*Fix:* show the 2018 score beside the 2024 score, and use both in the bands. Say that the 2024 match depends on how far use has fallen, which differs by city.

**2. S2: apartment floor area does not match.** `PathB_Stock` Multifamily rows 11 to 16; `PathB_Score` rows 27 to 29, 107 and 143.
ResStock's use per square foot is per square foot *inside the home*. The workbook multiplies it by *gross building* area. On a gross basis, with S1's own 0.75 ratio and 600 kWh a flat for common areas, apartments are **−29%**, not −15%. This agrees with S1 test (c). The citywide factor becomes 1.155, not 1.106, and the scaled error on ComStock's types becomes +12%, not +8%.
*Fix:* multiply by 0.75, add a visible common-area line, and rescore.

**3. S1: the Combine sheet ignores the switch.** S1 `Combine`, all lines; S2 `Combine` electricity note; S2 `Checks` row 69.
S1's Combine is identical on A and B. S2's does change. With both on A, they agree (10,110 GWh; gas gap −36.5 million therms). With both on B, they do not:

| Both workbooks on Path B | S1 Combine | S2 Combine |
|---|---|---|
| S2 building stock, electricity (GWh) | 8,220 | 8,311 |
| S2 building stock, gas (million therms) | 130 | 75 |
| Billed electricity (GWh) | 10,110 | 10,143 |
| Gas gap (million therms) | −36.5 | −57.0 |

S2 also shows a 4.7 GWh electricity gap under a note saying it closes by construction, and a gas overlap of 22.3 with a stated range of 35.7 to 35.7. S1 `Checks` row 50 passes on B because it is still testing Path A.
*Fix:* carry both paths' exchange lines in each workbook and select by the switch. Until then, print "Path A only" across S1's Combine when the switch is B, and show no Path B combined total.

**4. S2: "average segment error" is mostly large offices.** `PathB_Score` averages; `README` B6.
The average is weighted by energy, and large offices are 63% of it.

| ComStock's 12 segments, electricity | ComStock raw | ComStock scaled | Survey raw | Survey scaled |
|---|---|---|---|---|
| As reported (energy-weighted) | 6.4% | 8.4% | 7.6% | 14.1% |
| Every segment counted equally | 21% | 31% | 17% | 22% |
| Energy-weighted, large offices left out | 9.1% | 13.7% | 7.7% | 7.6% |

ComStock's win over the survey rests on one segment.
*Fix:* report the first two rows together. Change "ComStock beats the survey" to "ComStock beats the survey on large offices only".

**5. Both: the error bands need one rule.** S2 `PathB_Score` rows 132 to 153; S1 `PathB_Score` rows 146 to 162. See "Bands" below. S2 has a rule but feeds it 2024 only, and its citywide band uses the error on benchmarked buildings, not the citywide gap. S1's are labelled judgment with no rule. S2 `README` B8 ("at least 15% either way") understates.

**6. S1: test (d) should use the 2021–22 block table, and its sign changes.** `PathB_Score` rows 72 and 73, column Q; method note.
The note says no 2021–22 distribution was found. That is true of a distribution, but `data/pepco-public/B/billing_determinants_blocks_rad_2021_2022.csv` gives customers and kWh in the first 400 kWh for the *whole class* each month. The test now used rests on a 2017–18 sample averaging 757 kWh a month, against about 695 for the class. I redid it for 2022:

| ResStock against Pepco Schedule R, 2022 | Unscaled | Scaled |
|---|---|---|
| kWh per customer in the first 400 kWh block | +12% | +8% |
| Median customer-month, lognormal fit | +38% | +17% |
| Same, with solar added back in proportion | +32% | +12% |
| Test (d) as reported, 2017–18 | −2% | −12% |

*Fix:* score on the first-400 block, which needs no assumed curve, and keep the median as a memo. I did not redo the rivals on this test, so the six-test averages cannot yet be restated.

**7. S1: say plainly what scaling does to gas.** `PathB_Score` row 75; `Results` gas lines.
Test (e) goes from −3% to +37% because DC's group-metered apartments sit inside EIA's residential gas. One factor (1.42 for 2024) spreads their gas over houses. With that gas removed, using Washington Gas's class split, the house factor is about 1.16 and the scaled error about +10%.
*Fix:* default to unscaled gas for houses. Suggested wording: "Do not apply the residential gas factor to houses where gas customers are well below the number of gas-heated homes. Show the shortfall as apartment gas not placed."

**8. S1: the strongest national rival is only a memo.** `PathB_Score` column O, rows 93 and 94.
The survey's own DC sample (RECS 2020, 221 homes) averages **16.8%** on tests (a) to (e); it has no months, so it skips (f). On the same five tests ResStock averages 18.5% unscaled and 24.1% scaled. On (a), (b) and (d) alone the sample averages 8.8%, against 13.3% and 10.8%. The workbook prints the 16.8% and 8.8% in rows labelled six and four tests.
*Fix:* make it a scored rival, compared on the tests it can take. Also show that the ranking is fragile: without the weather adjustment, scaled ResStock falls to 17.1% and beats the scaled regional survey (19.8%).

**9. S1: test (a) compares different mixes of homes.** `PathB_Score` rows 62 and 63.
The "no electric heat" library homes are set against customers *not on the electric-heat rate*. By the library's own shares, 28% of those customers heat with electricity. Matching the mix gives +13% unscaled and about 0% scaled, not +3% and −8%. Column Q admits the problem but does not size it.

**10. S2: small shops are not like for like.** `PathB_Stock`, Retail under 10,000 sq ft.
The 33.4 kWh/sq ft used is 84% strip malls, which contain restaurants. ComStock's stand-alone shops of that size use 18.1. This gives small shops about 337 GWh, twice the survey's 168, and lifts all retail to 756 GWh against 350 on Path A.
*Fix:* use stand-alone retail for street shops, or blend with a visible share.

**11. S2: do not scale building types without benchmarking.** `PathB_Stock` factor; `README` B5 and B6.
One factor spreads the shortfall of apartments, colleges and federal buildings over offices and hotels, which did not have it. See "Calibration" below.

**12. Both: labels and notes on B.** S1 `Results` column G keeps Path A notes on B, including "Range from the independent check". S2 `Results` G11 and G12 stay "C" when the scored switch is off. S1 has no scored switch, so `PathB_Stock` G10 and G11 and 13 `Results` lines stay "C", although `README` says everything is then "U".

**13. README gaps for a county with no assessor data.** S2's fallback takes floor area from ComStock and ResStock, which hold no colleges, worship, city, federal or assembly buildings. Say so, and name where that floor area comes from. In DC, S2's overlap line (875 GWh) uses Pepco class data, so the DC score is not purely national; step 6 gives the national way, and its effect on the score should be shown.

## What reproduced

**Mechanics.** LibreOffice recalculation matched every saved value (19,829 and 12,189 formulas), with no errors in either state. Path A is unchanged from version 1.1. `Results` and `Checks` follow the switch in both workbooks.

**Library.** All of these matched: 1,259 ResStock models for 319,665 homes; 1,662 ComStock models for 449.1 million sq ft; ten S1 segments on electricity and gas; all 26 S2 segments; 49.7% of floor area on DC's own weather file. Stock years agree with the published documents. ResStock electric-heat equipment shares were not rebuilt.

**S2 scores.** Every reported figure reproduced, to the rounding shown:

| | Unscaled total / average | Scaled total / average |
|---|---|---|
| ComStock types | −2.8% / 6.4% | +7.6% / 8.4% |
| All 25 segments | −11.8% / 14.5% | −2.4% / 12.0% |
| Survey, ComStock types | +3.2% / 7.6% | +13.1% / 14.1% |
| Citywide average | | −8.3% / 13.2% |

Factors 1.106 (electricity) and 2.08 (gas, not applied) reproduced. By use, unscaled then scaled: hotels −1% and +9%; retail +37% and +52%.

**S1 scores.** The builder's verification script agrees with the workbook to 0.00001. My own code, from the raw ResStock file, lands within 1.2 percentage points on every test I rebuilt. The small gaps come from the workbook's grouping of homes into segments.

| Test | Workbook: unscaled / scaled | Mine |
|---|---|---|
| (a) no electric heat, 2018 | +3.5% / −7.9% | +3.9% / −7.8% |
| (a) electric heat, 2018 | +33.7% / +19.0% | +33.9% / +18.8% |
| (b) master-metered flats, 2018 | +19.7% / +6.6% | +20.2% / +6.7% |
| (c) apartment buildings, all energy | −48.9% / −51.2% | −49.2% / −51.4% |
| (d) median home, 2017–18 | −1.6% / −12.4% | Unscaled median matches; see correction 6 |
| (e) gas-heated houses | −3.5% / +36.6% | −4.7% / +36.1% |
| (f) months, 2018 | 13.4% / 5.5% | 13.8% / 5.5% |

The averages follow from the workbook's test results: 17.6% and 21.0%, with rivals at 23.8% (regional survey), 19.8% (scaled) and 24.6% (citywide). I did not rebuild the survey rivals test by test. Factors: electricity 0.858 (mine 0.853), gas 1.352 (mine 1.364).

## Is the scoring fair?

**S1 test (c), −50%.** This is a definition mismatch, not the placeholders. ResStock counts use inside homes; the measurement covers whole buildings, including central boilers. Moving the two placeholders across their ranges (300 to 1,500 kWh; 0.70 to 0.85) gives −36% to −54%. Raising the gas-heated share to the 78% seen in the benchmarked buildings still leaves −42%. Gas is −72% and electricity −15% per flat. Report the two fuels separately.

**S1 test (b).** The measured flats' bills include common areas and the library's do not. Adding 600 kWh a flat moves +7% scaled to about +17%.

**The electricity-only comparison (9% against 18%).** The workbook says it was made afterwards, which is right. It is a finding to test in the next city, not the result. Over every subset of three to six tests, unscaled ResStock is best in 18, scaled ResStock in 11, the scaled survey in 7 and the citywide average in 6.

**S2's rivals.** The survey rival is fair: four other versions I built from the survey microdata did similarly or worse. The citywide average is not a straw man; leaving apartments out of it makes it worse.

**Calibration.** Scaling only the modelled types to their share of sales is the right idea, but that share is the unknown. It gives a factor of 1.215 if the other uses are held at library and survey levels, and 0.933 if held at Path A levels. A community without benchmarking cannot choose between them. It should report types unscaled, show the gap to sales as one "not placed" line, and quote the scaled total only for the city.

**Selection.** Benchmarking excludes federal and most small buildings. Of Path B's electricity, 26% sits in segments never scored. Of the electricity in ComStock's types, 18% is in buildings under 25,000 sq ft, where those types were not scored.

## Bands to carry to another community

**Proposed rule for both workbooks (my judgment):** take the largest like-for-like DC miss, in any year from 2018 to 2024, scaled or not, as a ratio; raise it to the power 1.5; round up to 0.05; never go below 1.15. S2 already uses this form. Where nothing was scored, use the widest band among related scored items and say "untested".

| Quantity | Now | How it was set | By the proposed rule |
|---|---|---|---|
| S2 city electricity, unscaled | ÷×1.25 | Rule, wrong input | ÷×1.40 |
| S2 offices | 1.15 | Rule, 2024 only | 1.70 |
| S2 hotels | 1.15 | Rule, 2024 only | 1.35 |
| S2 schools; hospitals | 1.30; 1.25 | Rule | No change |
| S2 retail; warehouses | 1.90; 1.85 | Rule | No change |
| S2 apartments | 1.30 | Rule, wrong area | 1.70 |
| S2 under 10,000 sq ft | 1.85 | Asserted | At least 1.90, untested |
| S2 gas by type | 1.15 to 9.25 | Rule | Order of magnitude only |
| S1 city electricity, unscaled | +5 to +25% | Judgment | ÷×1.35 |
| S1 city electricity, scaled | ±5% | Asserted | No band: it is fitted |
| S1 flats | −30/+15% | Judgment | ÷×1.70 |
| S1 houses, electricity | ±25% | Asserted, no DC evidence | ÷×1.70, untested |
| S1 house gas, unscaled | −20/+15% | Judgment | ÷×1.15 on one test; keep the wider −20/+15% |
| S1 apartment gas | Unusable | Test (c) | Unusable |

**Wording for a client:** "In the one city where we could check, this method missed by up to the amount shown, and we have widened that by half again. The true figure is probably between the estimate divided by the band and multiplied by it. One city cannot prove the band holds in yours."

**Cheapest places to repeat the scoring.** I worked from search summaries: the open-data sites were blocked here, so field lists need confirming.

1. **Seattle.** Building records for 2015 to 2024, over 20,000 sq ft ([city data](https://catalog.data.gov/dataset/building-energy-benchmarking-data-2015-present)). One city-owned electric utility, with class sales in [EIA-861](https://eia.gov/electricity/data/eia861). The records cover 2018, so correction 1 can be tested directly. Caution: the utility's service area population is 961,000 ([2023 report](https://www.seattle.gov/documents/Departments/CityLight/Communications/2023AnnualReport.pdf)), which takes in customers outside the city.
2. **New York City.** Building records over 25,000 sq ft ([Local Law 84](https://catalog.data.gov/dataset/nyc-building-energy-and-water-data-disclosure-for-local-law-84-2023-to-present-data-for-ca)), and monthly utility use by [ZIP code](https://catalog.data.gov/dataset/utility-energy-registry-monthly-zip-code-energy-use-2016-2021) from 2016, grouped as residential, small commercial and other ([report](https://utilitydive.com/news/new-york-to-launch-utility-energy-registry-this-summer-in-data-gathering-ef/522266)). ZIP codes made up mostly of houses could give the missing test of houses.
3. **Los Angeles.** Building records over 20,000 sq ft ([city data](https://catalog.data.gov/dataset/existing-buildings-energy-water-efficiency-ebewe-program)), one city-owned utility, class sales in EIA-861. I did not confirm the utility's figures.

## Flags and usability

- S2 stock rows go to "U" when the scored switch is off; the exceptions are in correction 12.
- Placeholders are visible and carry ranges.
- Only aggregates are shown. The smallest segments rest on five models (S1) and six (S2).
- National sources are named for the main blocks, with the gaps in correction 13.

## Not reached

- Rebuilding the regional and DC survey rivals in S1 from raw records, and scoring them on the 2021–22 block table.
- Scoring ResStock's apartments, or ComStock's gas, against 2018 benchmarking.
- Following the README from scratch for a real second county.
- Confirming the field lists for the three cities.

## Response

Version 1.3, 30 December 2026, by the editor of both workbooks. All 13 corrections are applied; none is refused. These changes have not been checked by a second person. Path A results are identical to version 1.2: every numeric row on the Path A sheets and on `Results` (switch on A) was compared.

| No. | Outcome | What was done, and why where it differs |
|---|---|---|
| 1 | As written | S2 `PathB_Score` section 6 scores 2018 to 2024 with the same screens: -24% in 2018, -3% in 2024. All years feed the bands. 2025 energy records were not opened. |
| 2 | As written | Apartments x 0.75, with common areas as a visible line. Apartments read -29%. The factor is 1.155 with this change alone, as you expected; with correction 10 it is 1.18. |
| 3 | As written | Each workbook holds the other's totals for both paths and picks by its switch. Both show 10,110 GWh on A and 10,143 on B. Four agreement rows on each `Checks`. On B, S1's class total is EIA residential less master-metered apartments, which removes the 4.7 GWh gap. The 875 GWh overlap line is the same on both paths. |
| 4 | As written | S2 `PathB_Score` section 7: three weightings, 2018 and 2024, each rival, with and without large offices. The 63% is stated. |
| 5 | With change | The rule is applied exactly as worded, by formula, on `PathB_Bands` in both workbooks. It gives wider bands than your table in several rows. City electricity in S2 is 1.55, not 1.40, because corrections 2 and 10 lower the unscaled stock and the 2018 factor becomes 1.33. Schools 1.50, hospitals 1.35, hotels 1.45, retail 2.30, warehouses 2.05 and apartments 1.95 follow from counting every year from 2018 to 2024, unscaled and scaled. Offices (1.70) and all S1 rows in your table agree. |
| 6 | As written | Test (d) is the first 400 kWh block for the whole class in 2022, with every rival rescored: +13% unscaled and +9% scaled (yours: +12% and +8%; the workbook uses the 2025 survey mix, not the library's own). The 2017-18 median is a memo; the lognormal median was not added. |
| 7 | As written | Houses stay at library gas use by default; the rest is "apartment gas not placed". With group-metered gas removed the scaled error is +10%. |
| 8 | As written | The DC sample is scored on tests (a) to (e): 14%, against 22% unscaled and 23% scaled on the same five. Fragility is live in part E: 16% without the weather adjustment. The four-electricity-test comparison is dropped. |
| 9 | As written | Both sides of test (a) hold the same share of electric heat (28%): +12% unscaled, 0% scaled. |
| 10 | As written | Stand-alone shops, 18.1 kWh/sq ft, with a visible strip-mall share (default 0). |
| 11 | With change | Types are left unscaled and one "not placed" line (1,270 GWh) closes to sales. The factors on ComStock's types alone are 1.36 and 0.97, not 1.215 and 0.933: the lower apartment figure leaves more to place. |
| 12 | As written | Flags, notes and ranges follow the path and the scored switch. S1 has a scored switch. |
| 13 | As written | S2 `README` step 3 names the missing types and suggested sources, which are untested. Section 10 shows the national route: the factor moves from 1.18 to 1.17. |

**The ResStock headline moved.** Your sentence gave 21% scaled, 18% unscaled and 20% for the scaled survey. Corrections 6 and 9 make these 20%, 20% and 19%. "No clear winner" still holds among those three. The DC survey sample is ahead of all of them on the tests it can take, and the workbook says so.
