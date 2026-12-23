# Q11: independent check of the DC PSC workbook's CO2 column

**Verdict: confirmed.** The electricity CO2 rates that the workbook prices are wrong for 2025–2029. The 2025–2028 values are exact copies of 2030, 2035, 2040 and 2045, and 2029 is the implied 2050 value. Avoided electricity CO2 value is understated by 41–68% in those years. That these are pasting errors is an inference, but no innocent explanation fits the file.

Checked 2026-12-23 on a fresh download, reading values and formulas only. No macros were run.

## 1. The workbook

- **File:** `DCPSC-BCA-Model-for-Stakeholder-Review-20250218.xlsm`. `Start!D20` reads `DRAFT_20250218.03`. Server date is 18 Feb 2025; size is 6,500,863 bytes.
- **SHA-256:** `82722dccc9e49fa2f8949ba08a20a79b9dc63f539e98bca7ae5616dc877a2255`
- **URL:** https://dcpsc.org/getmedia/580f4a9f-a1f5-4d22-8312-4f212fdfbef1/DCPSC-BCA-Model-for-Stakeholder-Review-20250218.aspx
- **Docket:** GD-2019-04-M; framework set by Order No. 21938.
- **Status:** the [PSC model page](https://dcpsc.org/Clean-Energy/Initiatives/BCA-Model.aspx) still offered version 20250218.03 on the check date.
- **Guide:** [Guidance and Methodology, DRAFT_01.31.2025.01](https://edocket.dcpsc.org/apis/api/Filing/download?attachId=217857&guidFileName=fd88cc28-340f-4391-bb29-9d6acdc708ba.pdf).

## 2. Which column is priced

Sheet `GHG & Pollutant Test Elements`, rows 14–7789: 288 month-hour rows per year, 2024–2050. Column E is CO2, F is CH4, G is N2O and H is CO2e, all typed-in constants in kg/MWh.

1. `W14` = `E14*SUMIFS('Emissions Rate & Cost Inputs'!$E$10:$E$36, …year…)`. All 7,776 rows follow this pattern, so CO2 dollars come from **column E**.
2. **Annual inputs (the file's default):** `AO` averages W by year, and `Benefits & Costs Viewer` row 39 multiplies AO by savings.
3. **Hourly inputs:** `Month-Hour Electricity Results` column M uses W, and row 39 sums M.
4. Column H (CO2e) is never priced. It feeds the tons-saved display (`Benefits & Costs Viewer` row 86). The workbook's CO2e tons and CO2 dollars therefore rest on inconsistent rates for 2025–2029.

## 3. The values

| Year | Rows in column E | First cell | Mean CO2, col E (kg/MWh) | Matches | Exact matches |
|---|---|---|---|---|---|
| 2025 | 302–589 | E302 = 216.9 | 180.59 | 2030 (E1742 = 216.9) | 288 of 288 |
| 2026 | 590–877 | E590 = 138.1 | 121.74 | 2035 (E3182 = 138.1) | 288 of 288 |
| 2027 | 878–1165 | E878 = 181.2 | 192.94 | 2040 (E4622 = 181.2) | 288 of 288 |
| 2028 | 1166–1453 | E1166 = 55 | 109.41 | 2045 (E6062 = 55) | 288 of 288 |
| 2029 | 1454–1741 | E1454 = 37.6 | 78.66 | 2050, extrapolated from 2045–2046 | 288 of 288, within rounding |
| 2050 | 7502–7789 | E7502 = 55 | 109.41 | 2045 (E6062 = 55) | 288 of 288 |

CH4, N2O and CO2e do not show this 2025–2029 pattern. All three run in an exact straight line from 2025 to 2030, cell by cell.

## 4. Size of the effect

The implied CO2 rate is H − 29.8 × F − 273 × G, using the workbook's own warming factors (F10, G10). This identity reproduces column E within 0.13 kg/MWh in every cell for 2030–2050. It also matches the 2024 mean (424.5 against 423.3).

| Year | Priced rate (kg/MWh) | Implied rate (kg/MWh) | CO2 price (2025$/kg) | Priced value ($/MWh) | Implied value ($/MWh) | Understated |
|---|---|---|---|---|---|---|
| 2025 | 180.59 | 424.54 | 0.2341 | 42.27 | 99.37 | 57% |
| 2026 | 121.74 | 375.75 | 0.2374 | 28.90 | 89.19 | 68% |
| 2027 | 192.94 | 326.96 | 0.2418 | 46.65 | 79.06 | 41% |
| 2028 | 109.41 | 278.17 | 0.2462 | 26.94 | 68.49 | 61% |
| 2029 | 78.66 | 229.38 | 0.2495 | 19.63 | 57.24 | 66% |

Example, 2026: 427.51 − 29.8 × 1.70096 − 273 × 0.003912 = 375.75; × 0.2374 = $89.19; 1 − 28.90 / 89.19 = 68%.

**Lifetime effect is smaller.** For equal savings each year, at the workbook's 2% discount rate:

| Savings period | CO2 value understated |
|---|---|
| 2026–2030 | 51% |
| 2026–2035 | 34% |
| 2026–2040 | 25% |
| 2026–2045 | 20% |

**2050 errs the other way.** It is priced at $37.21/MWh, against $26.75 if the 2046–2049 trend continued.

## 5. Innocent explanations considered

| Explanation | Finding |
|---|---|
| Deliberate interpolation | No. `B11` says "Interpolated for gap years", and the guide (PDF text, Electricity GHG section) says interim years are linearly interpolated between five-year points. Column E does this for 2031–2034, 2036–2039 and 2041–2044, but not 2026–2029. |
| Documented placeholder | None found in cell text, cell comments or the guide's emissions section. |
| A different column is priced | No. Both input modes trace to column E. |
| Units or warming factors | No. Column E agrees with H, F and G from 2030 on. |
| Column E right, column H wrong | Very unlikely. Column E falls from 423 (2024) to 181 (2025), then moves 122, 193, 109, 79 and back to 181 in 2030. |
| Macros correct it | No. The macro code, read but not run, handles the portfolio view and does not mention emissions. |

**Likely cause (inference):** the five-year points for 2030–2050 were pasted into consecutive rows for 2025–2029 and never spread out.

## 6. Limits

- **Not compared with NREL's source data.** The Cambium download sites were blocked here. The implied rates come from the workbook's other columns, not from Cambium directly.
- **PSC awareness unknown.** I did not search the docket for comments, corrections or a later unpublished version.
- **Effect on a real program not tested.** The file ships with no savings entered. Results will vary with the hours and years of savings. Gas CO2 was not checked.
- **Two other oddities, not pursued:** `E96` (April, hour 11, 2024) is 0, where about 371 is implied. In hourly mode, row 86 appears to sum emission rates without multiplying by savings.
