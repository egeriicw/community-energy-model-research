# S2 method note: DC commercial, institutional and multifamily stock

**Status:** version 1.2, 30 December 2026. Adds Path B, a version built from national sources only, and scores it. Path A (local measured data) is unchanged from version 1.1, which was revised after an independent check (13 corrections, see `S2-commercial-institutional-stock-check.md`). Neither that revision nor Path B has been checked. **Workbook:** `models/S2-commercial-institutional-stock.xlsx`. **Scripts:** `analysis/S-S2/` and `analysis/S-combine/`.

## Answer, Path A (2024, site energy, grid electricity)

| | Floor area, million sq ft | Electricity, GWh | Gas, million therms |
|---|---|---|---|
| M: benchmarked | 438 (62%) | 5,092 (62%) | 91 (70%) |
| C: regression, tested band | 101 | 1,074 (13%) | 17 (13%) |
| U: untested | 166 | 2,054 (25%) | 22 (17%) |
| **Stock, whole buildings** | **706** | **8,220** | **130** |
| Of which billed to residential accounts, counted in S1 | | 875 (690 to 1,356) | 57 (36 to 57) |

- **The electricity total closes by construction.** Modelled buildings are multiplied by 0.97 so that the sum equals billed sales. The match proves nothing. The factor runs from 0.80 to 1.19 as federal intensity moves across its range, and from 0.91 to 1.12 as use in flats does.
- **Gas does not close.** Of 147 million therms of commercial sales, 37 is burned at two federal heating plants and a naval laboratory (EPA data, 2023). Another 36 (25%) is unresolved. Apartments and mixed-use buildings on commercial accounts, military sites and restaurants are candidates. It is not spread over building types.
- **Largest blind spot:** federal buildings, 94 million sq ft. No energy is measured. The national survey's federal row gives about 1,310 GWh, with a range of 700 to 2,000.

## How 8,344 GWh and "6.7% below 7,302" fit together

| GWh, 2024 | Version 1.0, before factor | Version 1.0, after | Version 1.1, before | Version 1.1, after |
|---|---|---|---|---|
| Stock, whole buildings | 8,055 | **8,344** | 8,320 | **8,220** |
| Less: billed to residential accounts | -1,242 | -1,242 | -875 | -875 |
| Water and utility plants | not included | 200 | not included | 200 |
| Compared with billed sales of | **7,302** | 7,302 | 7,545 | 7,545 |
| Gap | **-489 (-6.7%)** | 0 | -100 (-1.3%) | 0 |

Two things changed. Federal intensity rose from 11.1 to 13.9 kWh/sq ft. Master-metered apartments (242 GWh) moved into this workbook's class total, and the residential-billed line now comes from S1.

## Method

1. **Measured.** DOEE benchmarking for 2024, screened as listed on `Inputs` block D. Where 2024 failed, the 2023 or 2022 record is used (362 records, 628 GWh, shown on `Results`). A parent replaces its children.
2. **Whole stock.** Assessor commercial and condominium records by tax lot. Benchmarked lots are taken out by lot, condominium complex, same square and area, then campus owner.
3. **Unmeasured.** Ridge regression on use, size, vintage and heat at 25,000 sq ft and over; the middle of regression, type average and library below that. Food service takes the mean of library and national survey. Federal electricity takes the national survey.
4. **Calibration.** Only C and U are scaled, to commercial schedules plus master-metered apartments.

## Read before using

- **2025 energy was not opened.** The specification (2.4) locks it for one scoring of gates G1-G3.
- **Small buildings.** The rule used ran 15% low on 89 test buildings of 10,000 to 25,000 sq ft (range -29% to +2%). None was smaller, and 61 are District-owned. Quote 787 GWh as 770 to 1,120.
- **Flats.** Floor area gives 266,000 flats; the Census has 219,000 in buildings of 5+ units. The overlap line uses the Census count. 94 large apartment lots are on no benchmarking list; up to 9.7 million sq ft of them may be counted twice (automated look, not hand reviewed).
- **District heat.** The federal figure is a placeholder, 35 kBtu/sq ft, set to what the two plants could make. The gas that makes it is in the plants line: do not add both.
- **Heating fuel is inferred** from winter gas. "No gas or oil heat seen" does not mean electric.
- **Floor area.** 87 benchmarked records (2.2% of area) matched no assessor property and may be counted twice. About 8% of unmeasured area is imputed.
- **Size bands are fixed.** New bands need step 2 rerun.

## Path B: national library, for places without benchmarking

The first cell on `Assumptions` switches `Results` between Path A and Path B. Path B multiplies local floor area by ComStock and ResStock intensity, then scales electricity to utility sales.

**Inputs.** ComStock 2025 release 3: 1,662 DC models, stock as of 2018, 2018 weather. Half the floor area ran on DC's own weather file; for annual totals the others average out. Apartments: ResStock 2025 release 1, 675 homes in buildings of 5+ units. ComStock has no colleges, worship, city buildings or assembly, so these take the national survey (CBECS 2018). Federal buildings are treated as offices. Direct matches cover 76% of floor area; `Assumptions` lists the rest.

**Calibration.** Electricity factor 1.11 with local floor area, 1.14 with ComStock's own. Gas would need 2.08 after large plants are removed (2.78 before), above the specification limit of 2. It is not applied.

**Score against 2024 benchmarked buildings, electricity.** The score uses the measured floor area, so it tests intensity only.

| | Total error | Average segment error |
|---|---|---|
| *Types ComStock models (12 segments)* | | |
| ComStock, before and after calibration | -2.8%, +7.6% | 6.4%, 8.4% |
| National survey, before and after | +3.2%, +13.1% | 7.6%, 14.1% |
| One citywide average | -8.3% | 13.2% |
| *All 25 segments, with apartments and survey-filled types* | | |
| Path B, before and after | -11.8%, -2.4% | 14.5%, 12.0% |
| National survey, before and after | -8.8%, 0.0% | 15.1%, 15.2% |
| One citywide average | +4.3% | 25.4% |

- **Does it beat the simple rivals?** Calibrated, yes: it beats the calibrated survey in every resample and the citywide average in 94%. Uncalibrated, it is close to a tie with the survey (62%), and the uncalibrated survey does slightly better than calibrated ComStock on the types ComStock models.
- **Calibration** fixes the city total and makes the types ComStock gets right worse. One factor spreads the shortfall in apartments, colleges and city buildings over everything.
- **By type, before and after:** hotels -1% and +9%, offices -5% and +5%; retail +37% and +52%, warehouses +36% and +51%.
- **Gas.** The total for ComStock's types is right (0%), but the average segment error is 34%. Calibrating takes the total to +108%.
- **Weather.** 2024 had 19% fewer heating degree days than 2018. Adjusting for that moves segment error from 6.4% to 7.2% for electricity and from 34% to 29% for gas.
- **Hospitals and colleges.** Hospitals failed the survey check because the row used covers all health care. Against inpatient buildings their electricity matches (28.9 and 28.8 kWh/sq ft). ComStock hospitals run low. The middle college record matches the survey; a few very large campus records pull the average up. The benchmarking screens look sound (judgment).

**Error to attach elsewhere** (DC's largest miss, widened by a judgment; one city). Divide and multiply the Path B electricity figure by: 1.25 for an uncalibrated city total, 1.15 for offices and hotels, 1.25 to 1.30 for hospitals, schools and apartments, 1.45 to 2.05 for the rest. By size: 1.25 at 50,000 sq ft and over, 1.35 at 25,000 to 50,000, 1.50 at 10,000 to 25,000, 1.85 below that (never scored). Gas bands are mostly 1.5 to 9: order of magnitude only.

**Why DC may not carry over.** Federal buildings are 22% of floor area outside apartments and none is measured. Large private offices are another 33%. A fifth of ComStock's DC area is on district steam. Climate is mild (zone 4A). Commercial sales fell 13% from 2018 to 2024; against 2018 sales the factor would be 1.24.

**Another community.** `README` lists the national source for each input block. EIA reports sales by utility and state, not by city, so most places must ask their utilities for a community total.

## Tests that flag

Path B: the gas factor is above 2, and calibration raises the error on the types ComStock models. Path A: the size trial under 25,000 sq ft, for the rule used and for the regression alone; the flat count against the Census; college and hospital intensity above the survey quartiles. Unexplained gas is at 24.8% of sales, just inside a 25% limit that is a judgment.

## Overlap with S1

Rule: `analysis/S-combine/rule.txt`, printed in both workbooks. **The billing class decides.** `Combine` follows the path switch. On Path A it adds both for 2024: electricity 10,110 GWh against 10,110 billed (by construction), gas 216 million therms against 253 (36 short). Less circular electricity tests give +1.0% (before any S2 factor) and +1.2% (with S2's own estimate of use in flats; +1.3% in the check).

## Rebuild

`sh analysis/S-combine/rebuild.sh EIA_DIR WORK`, then `analysis/S-S2/4_verify.py`. `4_verify.py` also recomputes Path B's factors and scores with separate code (no differences). `aggregates.json` and `pathB.json` hold saved outputs, so the raw data is not needed; `5_pathB.py` remakes the second from the downloads named on `Sources`; the EIA files are listed on `Sources`. The delivered file is the LibreOffice-recalculated copy; it has not been opened in Excel.
