# Q3 — Building stock data

**Status:** done (checked: passed with corrections)
**Priority:** first round
**Agent:** researcher
**Output:** `findings/Q3.md`
**Read first:** `prompts/_common.md`

## Question
What public data characterizes a building stock across residential,
multifamily, commercial, and institutional buildings, what are its gaps and
quality problems, and what does Washington, DC actually publish?

## Why it matters
Defines the model's input data layer and where assumptions must stand in
for data.

## Working hypothesis
Public data gives reliable location, footprint, height, use type, floor
area, and vintage for most buildings, but little on envelope, heating fuel,
equipment, or occupancy; those must be imputed from surveys and archetypes.
DC is data-rich by US standards because of its benchmarking law.

## Scope
In — general (any US community): assessor and parcel records; building
footprints (Microsoft, Overture, OpenStreetMap, FEMA USA Structures);
LiDAR and height data; Census ACS and American Housing Survey; EIA RECS and
CBECS; benchmarking disclosures; permits; DOE and national-laboratory
datasets (for example the ORNL Model America dataset, NREL ResStock and
ComStock characteristic distributions); DOE LEAD and other equity data.
In — DC test case: Open Data DC building, parcel, and tax-assessor
(CAMA) datasets; DC building energy benchmarking disclosure; Building
Energy Performance Standards data; any Pepco, Washington Gas, or DC agency
aggregated consumption data; licences and update frequency.
Out: utility and grid data used for calibration (Q5, Q9).

## Sources to prioritize
Dataset documentation and data portals themselves; agency reports.

## Done means
- A table: dataset × (attributes provided, coverage, granularity, licence,
  update frequency, known quality problems).
- A matrix of model input needs against data availability, by sector,
  showing what must be imputed.
- A DC inventory with direct links and a statement of what DC lacks.
