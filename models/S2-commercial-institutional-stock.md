# S2 method note: DC commercial, institutional and multifamily stock

**Status:** version 1.3, 30 December 2026. Path B is corrected after an independent check (13 corrections, see `pathB-check.md`; the response is at its end). These corrections have not themselves been checked. Path A (local measured data) is unchanged from versions 1.1 and 1.2. **Workbook:** `models/S2-commercial-institutional-stock.xlsx`. **Scripts:** `analysis/S-S2/` and `analysis/S-combine/`.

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

The first cell on `Assumptions` switches `Results` and `Combine` between Path A and Path B. Path B multiplies local floor area by ComStock and ResStock intensity. Building types are not scaled. The gap to utility sales is one line, "not placed" (1,270 GWh in 2024).

**Answer.** Unscaled ComStock came within 3% of the 2024 electricity of DC's benchmarked offices, schools, hospitals, hotels, shops and warehouses together, but it is a 2018 library and read 24% low against the same kinds of building in 2018. It is close on 2024 totals only because measured use fell. It beats one citywide average, does not clearly beat the free national survey, and should not be relied on for shops, warehouses, small buildings or gas.

- **Good for:** a starting stock where nothing is measured; the structure of segments; a first split into end uses, which no DC data tests (U).
- **Not good for:** picking or sizing projects; saying which type is above or below normal; shops, warehouses, small and federal buildings, gas; any claim of accuracy in another city.

**Inputs.** ComStock 2025 release 3: 1,662 DC models, stock as of 2018, 2018 weather. Apartments: ResStock 2025 release 1, 675 homes in buildings of 5+ units, moved from in-home to gross floor area (0.75) with common areas as a visible line (600 kWh a flat, a placeholder). Shops under 10,000 sq ft: stand-alone shops, 18.1 kWh/sq ft; a share on `Assumptions` blends in strip malls (36.2). Colleges, worship, city buildings and assembly take the national survey (CBECS 2018). Federal buildings are treated as offices.

**The same comparison, 2018 and 2024** (buildings of 50,000 sq ft and over, same screens)

| Library error, electricity | 2018 | 2024 |
|---|---|---|
| Types ComStock models, together | **-24%** | **-3%** |
| Offices | -29% | -5% |
| Schools | -2% | +1% |
| Hospitals | -12% | -10% |
| Hotels | -17% | -2% |
| Retail | -14% | +35% |
| Warehouses | -12% | +30% |
| National survey, same types together | -19% | +4% |

The library did not change; measured use fell. 321 offices with stable floor area used 25% less in 2024 than in 2018. How far use has fallen differs by city, so the 2024 match does not carry over.

**Average segment error, types ComStock models, three weightings**

| | 2018: energy | area | equal | 2024: energy | area | equal | 2024, no large offices: energy |
|---|---|---|---|---|---|---|---|
| ComStock, unscaled | 24% | 24% | 14% | 6.4% | 6.4% | 21% | 9.1% |
| ComStock, scaled | 8.6% | 9.1% | 16% | 15% | 16% | 39% | 19% |
| Survey, unscaled | 19% | 19% | 19% | 7.6% | 8.2% | 17% | 7.7% |
| Survey, scaled | 5.6% | 5.1% | 11% | 18% | 20% | 26% | 10% |
| One citywide average | 22% | 22% | 42% | 13% | 14% | 43% | 29% |

2018 covers six types at 50,000 sq ft and over; 2024 covers 12 segments. The energy-weighted average is 63% large offices, and ComStock beats the survey on large offices only.

- **Apartments** read 29% low once floor area matches (version 1.2 showed about even).
- **Scaling.** The factor to 2024 sales is 1.18, and 1.33 to 2018 sales. Applied to types it takes ComStock's own from -3% to +15%. So it is off, and the scaled total is quoted for the city only. A factor on ComStock's types alone would be 1.36 or 0.97, depending on what is assumed for the rest; a community without benchmarking cannot tell which.
- **Never scored:** 26% of Path B's electricity.
- **Gas.** The total for ComStock's types is right, but the average segment error is 34%. The factor to sales is 2.2, above the limit of 2, and is not applied. 60 million therms are left unexplained.
- **Weather.** Adjusting for 2024 degree days moves segment error from 6.4% to 7.2% for electricity and from 34% to 29% for gas.
- **Not purely national.** The overlap line uses Pepco class data. The national route (`README`, step 6) moves the citywide factor from 1.18 to 1.17 and leaves unscaled scores alone.

**Error bands for other communities** (`PathB_Bands`). From one city (Washington, DC); not validated elsewhere. One rule for both workbooks: the largest like-for-like DC miss in any year from 2018 to 2024, scaled or not, as a ratio, to the power 1.5, rounded up to 0.05, never below 1.15.

| Electricity | Divide and multiply by |
|---|---|
| City total, unscaled | 1.55 |
| City total, scaled | no band: it is fitted |
| Offices; schools; hospitals; hotels | 1.70; 1.50; 1.35; 1.45 |
| Retail; warehouses | 2.30; 2.05 |
| Apartments | 1.95 |
| Colleges; worship; city buildings; other (survey) | 2.60; 3.95; 1.60; 2.05 |
| Under 10,000 sq ft; food service; federal | 2.30, untested |

Gas: order of magnitude only. Apartment gas: do not use. Several bands are wider than the check's table. Its city figure of 1.40 used version 1.2 factors; its own corrections 2 and 10 lower the unscaled stock and raise the 2018 factor to 1.33. The others are wider because every year from 2018 to 2024 counts here, scaled and unscaled, as the rule says.

In the one city where we could check, this method missed by up to the amount shown, and we have widened that by half again. The true figure is probably between the estimate divided by the band and multiplied by it. One city cannot prove the band holds in yours.

**Why DC may not carry over.** Federal buildings are 22% of floor area outside apartments and none is measured. Large private offices are another 33%. A fifth of ComStock's DC area is on district steam. Climate is mild (zone 4A). Commercial sales fell 13% from 2018 to 2024.

**Another community.** `README` lists the national source for each input block. EIA reports sales by utility and state, not by city, so most places must ask their utilities for a community total. Without an assessor file, the fallback floor area holds no colleges, worship, city, federal or assembly buildings; `README` step 3 names where to look.

**To validate elsewhere.** Unverified leads from the check, which could not open the data sites; confirm the fields first. Links are in `pathB-check.md`.

- Seattle: records for 2015 to 2024 over 20,000 sq ft, covering 2018, one city-owned utility. Its territory is larger than the city.
- New York City: Local Law 84 records over 25,000 sq ft; monthly utility use by ZIP code, 2016 to 2021.
- Los Angeles: records over 20,000 sq ft, one city-owned utility. Utility figures not confirmed.

## Tests that flag

Path B: unscaled ComStock misses 2018 by more than 10%; the survey does better when every segment counts once; the gas factor is above 2; scaling raises the error on the types ComStock models; hospital intensity is outside the survey quartiles. Path A: the size trial under 25,000 sq ft, for the rule used and for the regression alone; the flat count against the Census; college and hospital intensity above the survey quartiles. Unexplained gas is at 24.8% of sales, just inside a 25% limit that is a judgment.

## Overlap with S1

Rule: `analysis/S-combine/rule.txt`, printed in both workbooks. **The billing class decides.** `Combine` follows the path switch, and `Checks` tests that S1's sheet shows the same totals; set the switch to the same path in both workbooks. On Path B it shows 10,143 GWh against 10,143 billed, with 1,270 not placed, and 192 million therms against 253. On Path A it adds both for 2024: electricity 10,110 GWh against 10,110 billed (by construction), gas 216 million therms against 253 (36 short). Less circular electricity tests give +1.0% (before any S2 factor) and +1.2% (with S2's own estimate of use in flats; +1.3% in the check).

## Rebuild

`sh analysis/S-combine/rebuild.sh EIA_DIR WORK`, then `analysis/S-S2/4_verify.py`. `4_verify.py` also recomputes Path B's factors, scores, 2018 comparison, weightings, city and building-type electricity bands and not placed line with separate code (no differences). `aggregates.json` and `pathB.json` hold saved outputs, so the raw data is not needed; `5_pathB.py` remakes the second from the downloads named on `Sources`; the EIA files are listed on `Sources`. The delivered file is the LibreOffice-recalculated copy; it has not been opened in Excel.
