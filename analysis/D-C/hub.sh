#!/bin/bash
# Usage: hub.sh OUTDIR ITEMID LAYER NAME : official Hub download API, CSV
for i in $(seq 1 20); do
 r=$(curl -sG --max-time 60 "https://hub.arcgis.com/api/download/v1/items/$2/csv" -d layers=$3 -d redirect=false)
 u=$(echo "$r" | python3 -c "import json,sys;d=json.load(sys.stdin);print(d.get('resultUrl') or '')" 2>/dev/null)
 [ -n "$u" ] && { echo "$4 $u" | cut -c1-160; curl -sL --max-time 300 "$u" -o "$1/$4.csv"; wc -lc "$1/$4.csv"; exit; }
 sleep 8
done; echo "$4 no result: $r"
