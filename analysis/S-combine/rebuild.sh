#!/bin/sh
# Build S1 and S2, exchange their class totals in both path-switch states, and leave the recalculated copies in WORK/out.
# Usage: sh rebuild.sh EIA_DIR WORK    (EIA_DIR holds c4, c14, c24.xlsx, N3020DC2a.xls, N3010DC2a.xls; needs LibreOffice)
# Each workbook is recalculated twice, switch on A and on B, because each holds the other's totals for both states.
# Order S1, S2, S1, S2: S2 needs S1's flats, S1 shows S2's totals, and the agreement rows on Checks need both.
# WORK/out/S1-...xlsx and S2-...xlsx are delivered, switch on A. WORK/out/*_B.xlsx are for testing only.
set -e
EIA=$1; W=$2; R=$(cd "$(dirname "$0")/../.." && pwd); C=$R/analysis/S-combine; mkdir -p "$W/raw" "$W/out"
calc(){ python3 -I "$C/exchange.py" flip "$W/raw/$1.xlsx" "$W/raw/$1_B.xlsx"; for f in "$1" "$1_B"; do soffice --headless --convert-to xlsx --outdir "$W/out" "$W/raw/$f.xlsx" >/dev/null 2>&1; done; }
s1(){ F=S1-residential-stock; python3 -I "$R/analysis/S-S1/build_workbook.py" "$R/analysis/S-S1/inputs.json" "$C/from_S2.json" "$W/raw/$F.xlsx"; calc $F; python3 -I "$C/exchange.py" S1 "$W/out/$F.xlsx" "$W/out/${F}_B.xlsx" "$W/raw/$F.xlsx.names.json" "$C/from_S1.json"; }
s2(){ F=S2-commercial-institutional-stock; cp "$R/analysis/S-S2/aggregates.json" "$W/raw/agg.json"; python3 -I "$R/analysis/S-S2/3_build_workbook.py" "$W/raw/agg.json" "$C/from_S1.json" "$EIA" "$R" "$W/raw/$F.xlsx"; calc $F; python3 -I "$C/exchange.py" S2 "$W/out/$F.xlsx" "$W/out/${F}_B.xlsx" "$W/raw/agg_addr.json" "$C/from_S2.json" "$W/raw/agg.json"; }
s1; s2; s1; s2
