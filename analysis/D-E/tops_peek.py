import json,glob,re,collections,csv
D='/tmp/claude-0/s/105343616819/scratchpad/data-E/raw/tops/'; R='/home/user/community-energy-model-research/data/pepco-public/'
rows=[r for f in sorted(glob.glob(D+'*.json')) for r in json.load(open(f))]
known={r['feeder'].strip() for r in csv.DictReader(open(R+'D/feeder_master.csv'))}
print(len(rows),len(known)); 
N=lambda t:re.findall(r'(?<![\d\-#.])(\d{5})(?![\d.])',t)
c=collections.Counter(); ctx=collections.Counter()
for r in rows:
    t=(r['WorkDetail'] or '')
    for m in re.finditer(r'(?<![\d.])(\d{5})(?!\d)',t):
        if m[1] in known: c[m[1]]+=1; ctx[re.sub(r'\d','#',t[max(0,m.start()-14):m.start()].upper().strip())]+=1
print(len(c),sum(c.values())); print(ctx.most_common(60))
# feeder keyword with nonknown
u=collections.Counter()
for r in rows:
    for m in re.finditer(r'(?:FEEDERS?|FDRS?|FD)\W{0,4}#?\s*(\d{3,5})',(r['WorkDetail'] or '').upper()):
        if m[1].zfill(5) not in known: u[m[1]]+=1
print(len(u),u.most_common(40))
