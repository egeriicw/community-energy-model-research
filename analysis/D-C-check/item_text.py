"""Print every human-readable string in ArcGIS item data JSON files. Usage: item_text.py file.json ..."""
import json,sys,re
def walk(o,k=''):
    if isinstance(o,dict):
        for a,b in o.items(): yield from walk(b,a)
    elif isinstance(o,list):
        for b in o: yield from walk(b,k)
    elif isinstance(o,str): yield k,o
for p in sys.argv[1:]:
    print('#####',p);seen=set()
    for k,s in walk(json.load(open(p))):
        t=re.sub(r'\s+',' ',re.sub('<[^>]+>|&nbsp;',' ',s)).strip()
        if len(t)>45 and t not in seen and not t.startswith(('data:','http','{"')): seen.add(t);print(f'[{k}]',t[:3000])
