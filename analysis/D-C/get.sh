#!/bin/bash
# get.sh ID... : fetch e-docket attachments (looks the file name up in the docket listings) and extract text
D=$(cd "$(dirname "$0")/.." && pwd); mkdir -p $D/raw/pdf
get(){ l=$(python3 -I - "$D/raw/dk" $1 <<'P'
import glob,json,sys
for f in glob.glob(sys.argv[1]+'/*.json'):
  for r in json.load(open(f)):
    if str(r['attachmentId'])==sys.argv[2]: print(r['attachment']);sys.exit()
P
); u="https://edocket.dcpsc.org/apis/api/Filing/download?attachId=$1&guidFileName=$l"; f=$D/raw/pdf/$1.${l##*.}
[ -s $f ] || curl -sL --max-time 240 "$u" -o $f; [ "${l##*.}" = pdf ] && pdftotext -layout $f $D/raw/pdf/$1.txt; echo "$1 $(stat -c%s $f) $(pdfinfo $f 2>/dev/null | awk '/Pages/{print $2}')pp $(wc -w < $D/raw/pdf/$1.txt 2>/dev/null)w $u"; }
export -f get; export D; printf '%s\n' "$@" | xargs -P 4 -I{} bash -c 'get {}'
