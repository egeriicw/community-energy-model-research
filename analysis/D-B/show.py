import json,sys
d=json.load(open("/tmp/claude-0/s/105343616819/scratchpad/data-B/raw/qa.json"))
for s in sys.argv[1:]:
    f,q=s.split(':')
    p='DR1176-'+f if f[0].isdigit() else f
    for x in d:
        if x['file'].startswith(p+'__') and x['q']==q:
            print(f"\n=== {x['file']} p{x['page']} Q{q}\nQ: {x['Q'][:1500]}\nA: {x['A'][:2200]}")
