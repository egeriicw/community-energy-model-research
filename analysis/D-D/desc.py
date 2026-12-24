import sys;sys.path.insert(0,'/tmp/claude-0/s/105343616819/scratchpad/data-D/code')
from edk import *
import collections
p=json.load(open(R+"pepco.json"))
want=sys.argv[1].split(','); n=int(sys.argv[2]); 
for w in want:
    print('#####',w); seen=collections.Counter()
    for f in p:
        if not re.search(r'(^|, ?)'+re.escape(w)+r'(-[EGM])? -',f['docketNumber']): continue
        k=re.sub(r'[^a-z ]','',re.sub(r'\d+|january|february|march|april|may|june|july|august|september|october|november|december|first|second|third|fourth','',f['desc'].lower()))[:90]
        seen[k]+=1
        if seen[k]>1: continue
        print('-',f['rDate'][:10],f['filingId'],'CONF' if f['isConfidential'] else '',f['desc'][:n],'##',[(a['filename'][-60:],a['pageCount']) for a in f['atts']][:4])
    print({k[:40]:v for k,v in seen.items() if v>2})
