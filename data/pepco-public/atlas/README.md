# Atlas tables: data dictionary

Built 2026-12-24 by the scripts in `analysis/atlas/`. The account of what they mean is `synthesis/pepco-data-atlas.md`. Source IDs are those of the lane files (`findings/DA` to `DE`, `DB2`, `DD2`, `Q5a`). Lanes B2 and D2 were unchecked at that date.

**Grades.** A: measured or printed, and checked. B: derived or read from one filing, and checked. C: inferred or forecast. "B, unchecked": printed in a filing that no second reader has checked.

**Terms unread.** Some columns are computed from Pepco's public map service, whose reuse terms nobody has read. They are marked in `source_terms_unread`. No rows were copied from the two held-back sources. To publish without them, use `feeder_table_filings_only.csv`, drop columns starting `map_` and the `feeders_` columns from `substation_table.csv`, and drop marked rows and columns from the place tables.

**Account-level files.** Nothing here is copied from the two account-level files in `B2/`.

| File | One row per | Main columns |
|---|---|---|
| `feeder_table.csv` | feeder number seen in any source (907; 772 active in DC) | `feeder` (text); `status`; `substation_no`, with source, grade and conflict; `voltage_class` (13 or 4 kV; five digits means 13 kV, three or fewer 4 kV); `network_or_radial`; `customers` with low, high, year, method, grade; `map_forecast_2027_peak_mw` (forecast, not measured) with `map_peak_error_pct` and `map_peak_use`; loading, solar hosting and solar share in bands; load-control devices; `saifi`, `saidi_min`; `main_ward` and `map_share_ward_1` to `_8`; neighborhood; approximate location (about 22 m) |
| `feeder_table_filings_only.csv` | feeder seen in filings (764) | the same columns; `map_` columns are empty, and `status` says the map was not consulted |
| `feeder_table_coverage.csv` | field | rows filled; percent of 772 and of 827 |
| `substation_table.csv` | substation and voltage (52) | customers 2015, 2020, 2025; `peak_mva_2009` to `_2025`; `forecast_mva_2026` to `_2035`; map checks; solar; load-control devices. 4 kV rows fed at 13.8 kV sit inside a 13 kV parent: do not add them |
| `substation_long.csv` | substation, year, measure | the same series, long |
| `class_table_monthly.csv` | month, level, code, measure, source | `status` separates actual from FORECAST; `time_basis`; revenue is distribution revenue only for schedules |
| `class_table_annual.csv` | year, schedule, measure | kWh, customers, billed kW, `kw_at_transmission_peak`, distribution revenue |
| `place_table_long.csv` | ward or zip, period, measure | `how_placed` says whether a figure follows the customer, the substation site or feeder length |
| `ward_summary.csv` | ward | latest value of each series, with rates per 1,000 households |
| `ward_housing_acs_2020_2024.json` | ward | Census ACS housing profile as served by DC GIS |
| `tariff_table.csv` | rate, schedule, effective date | `effective_to` is blank for the rate in force; `check` flags 108 supply rates whose filed copies disagree |
| `reconciliation_2025.csv` | quantity and source | the figures compared in the atlas |

## Rules built in

- The one-customer schedule GT 3B is folded into GT 3A everywhere, so its use cannot be read or subtracted. GT 3A therefore has no monthly actuals after June 2023; use the annual table.
- Feeder counts under 10 customers or devices, Maryland customers included, are withheld, with a note.
- `street_block_example` holds whole hundred-blocks or street corners only, never a house number. It shows where Pepco worked, not whom the feeder serves.
- `map_forecast_2027_peak_mw` is rating minus spare capacity, our subtraction, not a figure Pepco prints. The error is at least 30% for one feeder, unverified.
- Do not add feeder customers to get a city or substation total. `reconciliation_2025.csv` shows why.
- Usage bands in `B2/` are merged until each holds at least five customers (`f_merge_small_bands`).
- `MMA` customers are dwelling units, not accounts.
- Energy per class for 2025 to April 2026 is use per customer times customers (B10 times B08).
- `R` and `MMA` energy for 2023 to 2025 in the annual table adds back 30 kWh per customer-month, because the filing lists only the excess.
- December 2022 is printed twice in B13, once under January 2023; the second January row is used.
- Benchmarked load by substation is left out: buildings cannot be tied to one substation well enough.

## Rebuilding

Run `python3 -I` on `a_feeders`, `b_substations`, `c_classes`, `c2_annual_reconcile`, `d_places`, `e_tariff`, `r_reconcile`, in that order; `p2_analyses` prints Part 2 and the rival rules; `f_merge_small_bands` follows `analysis/D-B2/build_fc1150.py`. `a_feeders` and `p2_analyses` need the local map files. `c_classes` needs EIA's `hs2010.xlsx` and `hs1990.xlsx`; edit the path at the top.
