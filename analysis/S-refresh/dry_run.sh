#!/bin/sh
# Dry run of three updates on COPIES. Never writes to the repository's workbooks or scripts.
# Usage: sh dry_run.sh REPO WORK EIA_DIR RESSTOCK.csv.gz SALES.xlsx SOLAR_DIR GASMONTHLY.xls NOAA.csv.gz BENCH_2018_2024.json ACS_DIR HU.xlsx HEAT.xls
# SOLAR_DIR holds s2018, s2023, s2024, s2025, s2026.xlsx. EIA_DIR is the folder rebuild.sh needs. BENCH must stop at 2024 (specification 2.4).
#  base: scripts unchanged on re-pulled files. A: S1 monthly regression extended to August 2026.
#  B: both workbooks' control year moved to 2025. C: S2 library values moved from 2018 to 2024 degree days.
set -e
R=$1;W=$2;E=$3;shift 3;H=$(cd "$(dirname "$0")" && pwd);mkdir -p "$W"
for k in base A B C;do rm -rf "$W/$k";mkdir -p "$W/$k/analysis" "$W/$k/data";cp -r "$R/analysis/S-S1" "$R/analysis/S-S2" "$R/analysis/S-combine" "$W/$k/analysis/";cp -r "$R/data/pepco-public" "$W/$k/data/";done
python3 -I "$H/patch_copies.py" "$W"
for k in base A;do python3 -I "$W/$k/analysis/S-S1/prep_inputs.py" "$1" "$2" "$3" "$4" "$5" "$W/$k" "$6" "$7" "$8" "$9" "$W/$k.json";done
cmp "$W/base.json" "$R/analysis/S-S1/inputs.json" && echo "re-pulled files give the repository's own inputs.json"
cp "$W/A.json" "$W/A/analysis/S-S1/inputs.json"
for k in base A B C;do sh "$W/$k/analysis/S-combine/rebuild.sh" "$E" "$W/$k/built" >"$W/$k.log" 2>&1;done
for k in A B C;do for f in S1-residential-stock S2-commercial-institutional-stock;do echo "== $k $f";python3 -I "$H/compare_workbooks.py" "$W/base/built/out/$f.xlsx" "$W/$k/built/out/$f.xlsx";done;done
