#!/bin/sh
# Build S1 and S2, exchange their class totals, and leave the recalculated copies in WORK.
# Usage: sh rebuild.sh EIA_DIR WORK    (EIA_DIR holds c4, c14, c24.xlsx, N3020DC2a.xls, N3010DC2a.xls; needs LibreOffice)
# S1 is built twice: S2 needs S1's flats, then S1 shows S2's totals. S1's own figures do not depend on S2, except the
# indicative evidence on gas per flat (Calibration, part F).
set -e
EIA=$1; W=$2; R=$(cd "$(dirname "$0")/../.." && pwd); C=$R/analysis/S-combine; mkdir -p "$W/raw" "$W/out"
calc(){ soffice --headless --convert-to xlsx --outdir "$W/out" "$W/raw/$1.xlsx" >/dev/null 2>&1; }
s1(){ python3 -I "$R/analysis/S-S1/build_workbook.py" "$R/analysis/S-S1/inputs.json" "$C/from_S2.json" "$W/raw/S1-residential-stock.xlsx"; calc S1-residential-stock; python3 -I "$C/exchange.py" S1 "$W/out/S1-residential-stock.xlsx" "$W/raw/S1-residential-stock.xlsx.names.json" "$C/from_S1.json"; }
s1
cp "$R/analysis/S-S2/aggregates.json" "$W/raw/agg.json"
python3 -I "$R/analysis/S-S2/3_build_workbook.py" "$W/raw/agg.json" "$C/from_S1.json" "$EIA" "$R" "$W/raw/S2-commercial-institutional-stock.xlsx"; calc S2-commercial-institutional-stock
python3 -I "$C/exchange.py" S2 "$W/out/S2-commercial-institutional-stock.xlsx" "$W/raw/agg_addr.json" "$C/from_S2.json" "$W/raw/agg.json"
s1
