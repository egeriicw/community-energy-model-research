"""Pull rider values with their printed effective dates from every tariff filing and book."""
import re,glob,csv,json,collections
rid={}
for l in open('tl3.txt'):
    a=l.split('|')[0].split(); rid[a[-1]]=a[0]
MON='January|February|March|April|May|June|July|August|September|October|November|December'
D=rf'(?:{MON})\s+\d{{1,2}},?\s+\d{{4}}'
pats={
 'PSOS':[rf'(?:effective|beginning)[^.$]{{0,70}}?({D})[^.$]{{0,40}}?is\s*\$?\s*(0?\.\d{{4,7}})'],
 'SETF':[rf'surcharge is equal to\s*\$\s*(0?\.\d{{4,7}})[^.]{{0,60}}?effective\s+(?:on\s+)?({D})'],
 'MESF':[rf'surcharge is equal to\s*\$\s*(0?\.\d{{4,7}})[^.]{{0,60}}?effective\s+(?:on\s+)?({D})'],
 'EATF':[rf'\$\s*(0?\.\d{{4,8}})\s*per'],
 'RADS':[rf'effective[^.$]{{0,60}}?({D})[^$]{{0,30}}?is\s*\$\s*(0?\.\d{{4,7}})'],
}
head={'PSOS':'PUBLIC SPACE OCCUPANCY','SETF':'SUSTAINABLE ENERGY TRUST','MESF':'MAYOR.S ENERGY','EATF':'ENERGY ASSISTANCE TRUST','RADS':'RESIDENTIAL AID DISCOUNT SURCHARGE'}
out=[]
fs=[(f,f[:-4]) for f in glob.glob('*.txt') if f[:-4].isdigit()]+[(f,f.split('/')[-1][:-4]) for f in glob.glob('../arc/t*.txt')]+[('../t2015.txt','t2015')]
for f,i in fs:
    t=open(f,errors='replace').read()
    for pn,p in enumerate(t.split('\f'),1):
        q=re.sub(r'\s+',' ',p)
        if not re.search(r'Page\s*No',q): continue
        m=re.search(r'Date Effective:?\s*(.{0,90})',q); eff=re.search(D,m.group(1)) if m else None
        for r,h in head.items():
            if not re.search(h,q[:900],re.I): continue
            for pt in pats[r]:
                for g in re.finditer(pt,q,re.I):
                    a=[x for x in g.groups()]
                    dt=next((x for x in a if re.match('[A-Z]',x)),eff.group(0) if eff else '')
                    v=next(x for x in a if re.match(r'0?\.',x))
                    out.append([r,dt,float(v),i,pn,rid.get(i,'')])
c=collections.defaultdict(set)
import datetime
def pd(d):
    d=re.sub(r'\s+',' ',d.replace(',',' ')).strip()
    try:return datetime.datetime.strptime(d,'%B %d %Y').date().isoformat()
    except: return d
for r,d,v,i,pn,rd in out: c[(r,pd(d),v)].add((i,pn))
for k in sorted(c): print(*k,len(c[k]),sorted(c[k])[:4])
json.dump([[*k,sorted(v)] for k,v in c.items()],open('../riders.json','w'))
