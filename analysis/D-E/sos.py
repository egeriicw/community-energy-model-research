import re,glob,collections,csv,datetime
M='January|February|March|April|May|June|July|August|September|October|November|December'
PER=re.compile(rf'({M})\s*(\d{{4}})?\s*[-–—]\s*({M})\s*(\d{{4}})')
SCH=re.compile(r'^\s*Schedules?\s+[“"]?(R-TM-EX|R-?TM|MMA|GS ?- ?LV ?- ?ND|GS ?-? ?ND|GS ?-? ?LV|MDU ?-? ?PIV|R ?-? ?PIV|GS ?-? ?3A|MGT ?-? ?LV|GT ?-? ?LV|GT ?-? ?3A|GT ?-? ?3B|SL and OL ?LED|SL|TS|TN|RT|AE|T|R)\b(?!.*[a-z]{6})',re.I)
mi={m:i+1 for i,m in enumerate(M.split('|'))}
rows=collections.defaultdict(set)
fs=[(f,f[:-4]) for f in glob.glob('*.txt') if f[:-4].isdigit()]+[(f,f.split('/')[-1][:-4]) for f in glob.glob('../arc/t*.txt')+glob.glob('../pep/tariff_*.txt')]+[('../t2015.txt','t2015')]
nd=0
for f,i in fs:
    T=open(f,errors='replace').read()
    for pn,p in enumerate(T.split('\f'),1):
        if not re.search(r'Page\s*No\.?\s*R\s*-\s*41',p) : continue
        L=p.split('\n');sch=None;hdr=[];mode=None;block=None
        e=re.search(r'Date Effective:?([^\n]*(?:\n[^\n]*)?)',p); eff=re.sub(r'\s+',' ',e.group(1)).strip()[:90] if e else ''
        for l in L:
            m=SCH.match(l)
            if m: sch=re.sub(r'\s*-\s*|\s+',' ',m.group(1).upper()).strip(); hdr=[];mode='hdr';block=None;continue
            if not sch: continue
            if mode=='hdr': hdr+=[(a,b or d,c,d) for a,b,c,d in PER.findall(l)]
            if re.search('Generation Service',l): mode='gen'; hdr+=[] 
            if re.search('Transmission Service Charge',l): mode='tr';block=None
            if re.search('Kilowatt-?hour Charge',l) and '$' not in l: block='energy'
            if re.search('Kilowatt Charge',l): block='demand'
            v=re.findall(r'\$?\s*(\(?\d*\.\d{2,6}\)?)\s*per\s*(kwh|kwhr|kw|month)\b',l,re.I)
            if not v: continue
            lab=re.sub(r'[$*\s]+',' ',l.split('$')[0]).strip() or '(unlabelled)'
            if block and lab.lower() in('on peak','off peak','intermediate','maximum'): lab=block+', '+lab.lower()
            u=v[0][1].lower().replace('kwhr','kwh')
            vals=[float(x[0].strip('()'))*(-1 if '(' in x[0] else 1) for x in v]
            if mode=='gen' and len(vals)==len(hdr):
                for h,x in zip(hdr,vals): 
                    s=f"{h[1]}-{mi[h[0]]:02d}"; en=f"{h[3]}-{mi[h[2]]:02d}"
                    rows[(sch,'generation',lab,s,en,x,u)].add((i,pn))
            elif mode=='tr' and len(vals)==2:
                for h,x in zip(('summer','winter'),vals): rows[(sch,'transmission',lab,h,eff,x,u)].add((i,pn))
            elif mode in('gen','tr'): nd+=1
print(len(rows),'unmatched lines',nd)
w=csv.writer(open('../sos_raw.csv','w'));w.writerow('schedule,component,charge,period_start_or_season,period_end_or_effective,value,unit,n_docs,docs'.split(','))
for k in sorted(rows,key=str): w.writerow([*k,len(rows[k]),' '.join(f'{a}:{b}' for a,b in sorted(rows[k])[:4])])
