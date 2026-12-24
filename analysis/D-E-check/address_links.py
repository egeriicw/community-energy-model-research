"""Count exact street addresses printed beside a feeder number in public DC filings. Prints counts and a few multi-unit/commercial-looking examples only; stores no addresses."""
import glob,re,collections
S='/tmp/claude-0/s/105343616819/scratchpad/'
W={l.split(',')[0] for l in open('/home/user/community-energy-model-research/data/pepco-public/C/map-derived/dc_feeder_ward_shares.csv')}
A=re.compile(r'(?<![\d-])(\d{2,5})\s+(?!Blk|Block|blk|block|BLK)((?:[A-Z0-9][A-Za-z0-9]*\.?\s+){1,4}(?:St|Street|Ave|Avenue|Rd|Road|Blvd|Pl|Place|Dr|Drive|Ter|Terrace|Ct|Court|Ln|Lane)\b\.?),?\s*((?:N|S)\.?(?:W|E))\b')
F=re.compile(r'\((\d{5})\)|(?<!\d)(1[4-6]\d{3})(?!\d)')
pairs=collections.defaultdict(set);blk=set()
for f in glob.glob(S+'data-[A-D]*/raw/**/*.txt',recursive=True):
    try:t=open(f,errors='replace').read()
    except Exception: continue
    for l in t.split('\n'):
        fs={a or b for a,b in F.findall(l)}&W
        if not fs or len(fs)>1: continue
        for n,s,q in A.findall(l):
            if n in fs: continue
            if re.search(r'(?i)\bbl(oc)?k\b|vicinity|near|between|/',l[max(0,l.find(n)-15):l.find(n)+len(n)+8]) or n.endswith('00'): blk.add((n,s,q)); continue
            pairs[(n,re.sub(r'\W+',' ',s).strip().lower().replace('street','st').replace('avenue','ave'),q.replace('.',''))]|={(x,f.split('/')[-1]) for x in fs}
fe=collections.Counter(x for v in pairs.values() for x in {y[0] for y in v})
print('distinct exact addresses beside one mapped feeder:',len(pairs),'feeders',len(fe),'files',len({y[1] for v in pairs.values() for y in v}),'block/vicinity strings',len(blk)); print('addresses with >1 feeder',sum(len({y[0] for y in v})>1 for v in pairs.values()))
print(collections.Counter(y[1] for v in pairs.values() for y in v).most_common(6))
