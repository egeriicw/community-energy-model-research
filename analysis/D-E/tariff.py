"""Parse Pepco DC distribution charges from tariff books into one row per schedule, charge, season, effective date."""
import re,csv,sys
R='/tmp/claude-0/s/105343616819/scratchpad/data-E/raw/'
PG={'3':'R','4':'AE','5':'R-TM','5.4':'MMA','6':'GS ND','6.2':'GS LV','6.4':'GS 3A','6.6':'MGT LV','7':'T','8':'GT LV','8.2':'GT 3A','8.4':'GT 3B','9':'RT','10':'SL','11':'TS','11.0':'TS','14':'TN','18':'OL-LED','19':'R-PIV','20':'MDU-PIV'}
SEAS=[('ed/13902.txt','2008-02-20','E-T01'),('arc/t20100323.txt','2010-03-23','E-T02'),('ed/17144.txt','2012-10-20','E-T03'),('arc/t20130601.txt','2013-06-01','E-T04'),('ed/23994.txt','2014-04-16','E-T05'),('ed/19237.txt','2014-04-16','E-T06'),('t2015.txt','2015-06-01','E-T07'),('ed/41699.txt','2017-08-15','E-T08'),('arc/t20180501.txt','2018-05-01','E-T09'),('ed/80388.txt','2018-08-13','E-T10')]
RY=[('ed/125824.txt',['2021-07-01','2022-01-01'],'E-T11'),('ed/184833.txt',['2021-07-01','2022-01-01','2023-01-01'],'E-T12'),('ed/215541.txt',['2025-01-01','2026-01-01'],'E-T13'),('arc/t20261001.txt',['2025-01-01','2026-01-01'],'E-T14')]
NUM=re.compile(r'\$?\s*\(?(\d[\d,]*[.,]\d+|\.\d+)\)?')
def clean(s):
    s=s.strip()
    if re.fullmatch(r'\d,\d{3}',s): s=s.replace(',','.')   # OCR comma for decimal point
    return float(s.replace(',',''))
def label(l):
    l=l.lower()
    if 'unmetered account' in l: return 'customer charge, unmetered','$/month'
    if 'metered account' in l: return 'customer charge, metered','$/month'
    if 'master metered' in l and 'customer' in l: return 'customer charge, master metered','$/month'
    if 'customer' in l and 'charge' in l and 'kilowatt' not in l: return 'customer charge','$/month'
    if 'per lamp' in l: return 'per lamp charge','$/lamp-month'
    if 'on-peak' in l and 'off' not in l: return 'energy, on-peak','$/kWh'
    if 'off-peak' in l: return 'energy, off-peak','$/kWh'
    if 'intermediate' in l: return 'energy, intermediate','$/kWh'
    if re.search(r'first +(400|6,?000)',l): return 'energy, first '+('400' if '400' in l else '6000')+' kWh','$/kWh'
    if re.search(r'excess of 400|additional kilowatt',l): return 'energy, above first block','$/kWh'
    if 'demand charge' in l or 'maximum' in l: return 'demand, maximum','$/kW'
    if re.search(r'all kilowatt|kilowatt-? ?hour charge',l): return 'energy, all kWh','$/kWh'
    if 'secondary voltage' in l: return 'service at secondary voltage','as printed'
    return None
rows=[]
def run(f,cols,sid,seasonal):
    try: t=open(R+f,errors='replace').read()
    except FileNotFoundError: print('missing',f);return
    if len(t)<5000: print('no text',f,len(t));return
    seen=set();cnt=0
    for pn,p in enumerate(t.split('\f'),1):
        m=re.search(r'(?:Page|Pape)\s*No\.?\s*R\s*-\s*([\d.]+)',p)
        if not m: continue
        pg=m.group(1).rstrip('.')
        if pg not in PG or (pg in seen): continue
        i=p.upper().find('MONTHLY RATE')
        if i<0: continue
        body=p[i:]
        sch=PG[pg]; season=None;n0=cnt
        for l in body.split('\n'):
            if re.search('BILLING MONTHS|METER READING|RATE ADJ',l): break
            ms=re.search(r'\((Summer|Winter)|^\s*(Summer|Winter)\b',l)
            if ms: season=(ms.group(1) or ms.group(2)).lower()
            lab=label(l); 
            v=[clean(x) for x in NUM.findall(re.sub(r'\b(400|6,?000|6000)\b(?= *[Kk]ilo)','',l))]
            if not v: continue
            if not lab:
                if sch in('R-PIV',) and len(v)==2 and 'per kwhr' in l: lab=('energy, unlabelled line','$/kWh')
                else: continue
            if lab[1]=='$/month' and 'Billing Credit' in l: continue
            if seasonal:
                if len(v)==2: pairs=[('summer',v[0]),('winter',v[1])]
                elif len(v)==1: pairs=[('all year',v[0])]
                else: continue
                for s,x in pairs: rows.append([sch,lab[0],s,x,lab[1],cols,'R-'+pg,pn,sid]);cnt+=1
            else:
                if len(v)!=len(cols): continue
                s='all year' if lab[0].startswith('customer') or 'Summer/Winter' in l or sch in('SL','TS','TN','MMA') and season is None else (season or 'all year')
                for c,x in zip(cols,v): rows.append([sch,lab[0],s,x,lab[1],c,'R-'+pg,pn,sid]);cnt+=1
        if cnt>n0: seen.add(pg)
    print(f,sid,'rows',cnt,'pages',sorted(seen,key=lambda x:float(x)))
for f,d,s in SEAS: run(f,d,s,True)
for f,c,s in RY: run(f,c,s,False)
w=csv.writer(open(R+'tariff_raw.csv','w'));w.writerow('schedule,charge,season,value,unit,effective_from,tariff_page,pdf_page,source_id'.split(','))
u=[];k=set()
for r in rows:
    if tuple(r) not in k: k.add(tuple(r));u.append(r)
w.writerows(u);print(len(u))
