import re,glob,collections,json
rid={}
for l in open('tl3.txt'):
    a=l.split('|')[0].split(); rid[a[-1]]=a[0]
fs=[(f,f[:-4]) for f in glob.glob('*.txt') if f[:-4].isdigit()]+[(f,f.split('/')[-1][:-4]) for f in glob.glob('../arc/t*.txt')+glob.glob('../pep/*.txt')]+[('../t2015.txt','t2015')]
SC=r'(R-PIV|MDU-PIV|R-TM|MMA|GS[ -]?ND|GS[ -]?LV|GS[ -]?3A|MGT[ -]?LV|GT[ -]?LV|GT[ -]?3A|GT[ -]?3B|SL/TS/OL ?LED|SL|TS|TN|RT|AE|T|R)'
MON='January|February|March|April|May|June|July|August|September|October|November|December'
D=rf'(?:{MON})\s+\d{{1,2}},?\s+\d{{4}}'
tab=collections.defaultdict(set)
for f,i in fs:
    for pn,p in enumerate(open(f,errors='replace').read().split('\f'),1):
        if not re.search(r'Page\s*No',p): continue
        r='UPC' if re.search('UNDERGROUND PROJECT',p[:1200]) else 'UR' if re.search('UNDERGROUND RIDER|UNDERGROUND SURCH',p[:1200],re.I) else 'EDIT' if re.search(r'RIDER .{0,4}(EDIT|TAX)|TAX (ADJUST|CREDIT|BENEFIT)',p[:1500],re.I) else None
        if re.search('SUSTAINABLE ENERGY TRUST',p[:1200]) :
            q=re.sub(r'\s+',' ',p); m=re.findall(r'[^.]{0,90}\$ ?0?\.\d+[^.]{0,80}',q); e=re.search(r'Date Effective.{0,80}',q)
            print('SETF',rid.get(i),i,pn,[x[-150:] for x in m][:2],e and e.group(0)[:70])
        if not r: continue
        q=re.sub(r'\s+',' ',p); e=re.search(rf'Date Effective.{{0,60}}?({D})',q); h=re.findall(D,p[:6000])
        v=[]
        for l in p.split('\n'):
            m=re.match(rf'\s*[“"”]?{SC}[“"”]?\s+[\$(]*\s*([(\$ ]*-?0?\.\d+\)?)(?:\s*(?:per)?.*)?$',l)
            if m: v.append((m.group(1),l.count('$'),re.findall(r'\(?-?\$?\s*\(?0?\.\d{4,}\)?',l)))
        if v: tab[(r,e.group(1) if e else '?', tuple((a,tuple(re.sub(r'[\s$]','',x) for x in c)) for a,b,c in v))].add((rid.get(i),i,pn))
import datetime
for k in sorted(tab,key=lambda k:(k[0],min(str(x) for x in tab[k]))):
    print(k[0],k[1],sorted(tab[k],key=str)[:3]); print('   ',' '.join(f"{a}={'/'.join(c)}" for a,c in k[2]))
