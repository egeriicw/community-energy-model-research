# S2 method note: DC commercial, institutional and multifamily stock

**Status:** built 28 December 2026; no second reader yet. **Workbook:** `models/S2-commercial-institutional-stock.xlsx`. **Scripts:** `analysis/S-S2/`.

## Answer (2024, site energy)

| | Floor area, million sq ft | Electricity, GWh | Gas, million therms |
|---|---|---|---|
| M: benchmarked | 438 (62%) | 5,092 (61%) | 91 (70%) |
| C: regression, tested band | 101 | 1,216 (15%) | 17 (13%) |
| U: untested | 166 | 2,036 (24%) | 22 (17%) |
| **Stock** | **706** | **8,344** | **130** |

- **Does it add up? Electricity, nearly.** Before calibration the model is 489 GWh (6.7%) below Pepco's 7,302 GWh on commercial schedules. Water and wastewater plants take about 200; the rest needs a factor of 1.10 on modelled buildings. The match after that is bookkeeping, not proof.
- **Gas does not.** 74 million therms (50%) of EIA commercial sales are unexplained and left so. This assumes apartment gas is counted as residential, as workbook S1 infers; if half were commercial, 45 million (31%). Steam plants are a likely part; there is no source to size them.
- **Largest blind spot:** federal buildings, 94 million sq ft and about 1,140 GWh, with no measured energy.

## Method

1. **Measured.** DOEE benchmarking for 2024, screened as listed on `Inputs` block D. Where 2024 failed, the 2023 or 2022 record is used (362 records, 628 GWh, not weather-adjusted). A parent replaces its children.
2. **Whole stock.** Assessor commercial and condominium records by tax lot. Benchmarked lots are taken out by lot, condominium complex, same square and area, then campus owner.
3. **Unmeasured.** Ridge regression on use, size, vintage and heat at 25,000 sq ft and over; the middle of regression, type average and library below that. Food service takes the mean of library and national survey.
4. **Calibration.** Only C and U are scaled. In-flat use billed as homes is removed first.

## Read before using

- **2025 energy was not opened.** The specification (2.4) locks it for one scoring of gates G1–G3. The base year is therefore 2024, and the size test here is a trial: electricity −2% at 25,000–50,000 sq ft, −16% at 10,000–25,000.
- **The factor rests on a judgment** about electricity inside flats (4,662 kWh each). It runs from 0.99 to 1.22 across that range.
- **Heating fuel is inferred** from winter gas. "No gas or oil heat seen" does not mean electric.
- **District heat** is measured in only 12 buildings. The federal figure is a placeholder.
- **Floor area.** 87 benchmarked records (2.2% of area) matched no assessor property and may be counted twice. About 8% of unmeasured area is imputed from assessed value. Some federal areas are round numbers in the source.
- **Small cells.** Cells under five are moved: 15 benchmarked records to the unmeasured layer, 15 unmeasured properties to "Other and mixed use".

## Overlap with S1

S2 owns whole-building energy of benchmarked and master-metered apartments; S1 owns in-unit energy of individually metered ones. At stake: about 804 GWh in benchmarked buildings and 438 GWh in unmeasured ones (estimates), of which 242 GWh is master-metered and stays in S2. Apartment gas (57 million therms here) is also in S1's total: count it once.

## Rebuild

`python3 -I` on `1_download.py`, `2_aggregate.py`, `3_build_workbook.py`, `4_verify.py`; usage is at the top of each. `aggregates.json` holds the saved step 2 output, so steps 3 and 4 run without the raw data (step 3 needs the EIA files listed on `Sources`). The delivered file is the LibreOffice-recalculated copy.
