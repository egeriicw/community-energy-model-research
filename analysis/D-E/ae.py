import re,csv
D='/tmp/claude-0/s/105343616819/scratchpad/'
p=open(D+'data-B/raw/txt/DR1156-38__86380.txt').read().split('\f')
M='January February March April May June July August September October November December'.split()
rows=[];chk=[]
for i in (45,46):   # 2016, 2017; lane B holds 2018 onward
    sec=None;H=None;seen=set()
    for l in p[i].split('\n'):
        if re.match(r'\s*Weather Corrected Sales',l): sec='weather_corrected'
        elif re.match(r'\s*Actual.*Sales|\s*.*Actual Sales',l): sec='actual'
        elif re.match(r'\s*MONTH\s',l): H=[h.strip('*') for h in l.split()[1:]]; H=[h for h in H if h not in('DC','TOTAL')]+['DC_TOTAL'] if 'TOTAL' in l else H
        m=re.match(r"\s*([A-Z][a-z]+) '(\d\d)\s+(.*)$",l)
        if m and m[1] in M and H:
            v=[int(x.replace(',','').replace('(','-').replace(')','')) for x in re.findall(r'\(?-?[\d,]+\)?',m[3])]
            n=len(v); 
            chk.append((i+1,sec,m[1],n,len(H)))
            if (sec,m[1]) in seen: continue   # third table on the page is the difference
            seen.add((sec,m[1]))
            if n==len(H)-3: h=[x for x in H if x not in('DCRTMX','DCMMAR','DCMMAAE')]
            elif n==len(H)-1: h=[x for x in H if x!='DCRTMX']
            elif n==len(H): h=H
            else: continue
            d=dict(zip(h,v)); s=sum(x for k,x in d.items() if k not in('DC_TOTAL','DCRES','DCRAD' if 'DCRADR' in d else '','DCMMA' if 'DCMMAR' in d else '')); 
            rows+= [[2000+int(m[2]),M.index(m[1])+1,sec,k,x,i+1,'E-DR615'] for k,x in d.items()]
            chk[-1]+=(s-d['DC_TOTAL'],)
for c in chk: print(c)
w=csv.writer(open(D+'data-E/out/monthly_kwh_by_detailed_class_2016_2017.csv','w',newline=''));w.writerow('year,month,basis,class_code,kwh,pdf_page,source_id'.split(','));w.writerows(rows);print(len(rows))
