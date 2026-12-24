"""FERC Form 1 pages 426-427: substation number, place, voltage, capacity, transformers."""
import re,csv
D='/tmp/claude-0/s/105343616819/scratchpad/data-E/';R='/home/user/community-energy-model-research/data/pepco-public/'
out=[]
for att,yr in (('102772',2019),('124207',2020)):
    p=open(D+f'raw/ed/{att}.txt').read().split('\f'); L=[];Rr=[];gd=[]
    for i,x in enumerate(p):
        if 'SUBSTATIONS' not in x: continue
        left='Name and Location of Substation' in x
        for l in x.split('\n'):
            m=re.match(r'\s*(\d{1,2})\s(.*)$',l)
            if left:
                m=re.match(r'\s*(\d{1,2})\s+(.+?)\s{2,}(Distribution|Transmission)\S*\s+([\d.]+)(?:\s+([\d.]+))?(?:\s+([\d.]+))?\s*$',l)
                if m: L.append((i,int(m[1]),m[2],m[3],m[4],m[5]))
                elif re.search(r'TOTAL|Total',l): print(yr,'L?',l.strip()[:150])
        if not left:
            for l in x.split('\n'):
                if re.search('Page|Instr|Accession|Q4|/20',l): continue
                m=re.match(r'^(.*?)\s(\d{1,2})\s*$',l)
                if m and m[1].strip():
                    cap=re.match(r'\s{0,30}([\d,]+)\s',l[:27]+' '); tr=re.search(r'(\d+)',l[27:50])
                    Rr.append((i,int(m[2]),cap[1] if cap else None,tr[1] if tr else None))
    print(yr,len(L),len(Rr))
    lp=sorted({q[0] for q in L}); rp=sorted({q[0] for q in Rr}); print(lp,rp); rr={(i,n):(c,t) for i,n,c,t in Rr}
    for i,n,name,f,pv,sv in L:
        c=rr.get((rp[lp.index(i)],n)) or (None,None)
        m=re.match(r'Substation No\.?\s*([\d]+(?: ?[A-Z]\b)?)\s*,\s*(.*)$',name)
        out.append([yr,m[1] if m else '',re.sub(r' ,',',',m[2]).strip(' .') if m else name,f,pv,sv,c[0],c[1],att,i+1,'E-FERC1'])
dc=[o for o in out if re.search('Washington',o[2])]
print(len(out),len(dc),{o[0]:round(sum(float(x[6].replace(',','')) for x in dc if x[0]==o[0] and x[6])) for o in dc})
for o in dc[:6]+dc[-3:]: print(o)
w=csv.writer(open(D+'out/ferc_form1_substations_2019_2020.csv','w',newline=''));w.writerow('report_year,substation_no,place,function,primary_kv,secondary_kv,capacity_mva,transformers_in_service,edocket_attachment_id,pdf_page,source_id'.split(','));w.writerows(out)
print('all',{y:(sum(float(x[6].replace(',','')) for x in out if x[0]==y and x[6]),sum(int(x[7]) for x in out if x[0]==y and x[7])) for y in(2019,2020)},'printed total 33367 MVA, 438 transformers')
a={r['substation_no'] for r in csv.DictReader(open(R+'A/substation_customers.csv'))}; s={re.sub(r'\D','',o[1]) for o in dc}
print('lane A subs',len(a),'matched',len(a&s),'A only',sorted(a-s),'F only',sorted(s-a))
