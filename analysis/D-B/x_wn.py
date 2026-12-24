"""OPC DR 3-9: weather-corrected monthly sales by class 2018-2023 (and any other section on the pages)"""
import re,csv,sys
t=open('/tmp/claude-0/s/105343616819/scratchpad/data-B/raw/txt/DR1176-19__191964.txt',errors='ignore').read().split('\f')
rows=[];M='January February March April May June July August September October November December'.split()
for pn in range(41,47):
    H=None;sec=None;S=None;n=0
    for l in t[pn-1].split('\n'):
        s=l.strip()
        if re.match(r'(Weather|Amount|Actual|Billed|Impact|Effect|Normal|Sales|WN|Uncorrected|Variance|Difference|.*Sales\s*$)',s) and len(s)<70 and not re.search(r'\d{3},',s): sec=s;print(pn,'section',sec)
        if s.startswith('MONTH'): H=[x.strip('*') for x in s.replace('DC TOTAL','DC_TOTAL').split()[1:]];S=[0]*len(H);n=0;continue
        m=re.match(r"("+'|'.join(M)+r")\s+'(\d\d)\s+(.*)$",s)
        if m and H:
            v=[0 if x=='-' else int(re.sub(r'[(),]','',x))*(-1 if '(' in x else 1) for x in m[3].split()]
            if len(v)!=len(H): print('len',pn,s[:60],len(v),len(H));continue
            n+=1;S=[a+b for a,b in zip(S,v)]
            for h,x in zip(H,v): rows.append((2000+int(m[2]),M.index(m[1])+1,sec,h,x,pn,'B19'))
        elif H and n and re.match(r'(TOTAL|Total|YTD|Annual|12)',s):
            v=[int(re.sub(r'[(),]','',x))*(-1 if '(' in x else 1) for x in re.findall(r'\(?\d{1,3}(?:,\d{3})+\)?',s)]
            if len(v)==len(H): print(pn,sec,n,'months; max gap to printed annual total',max(abs(a-b) for a,b in zip(S,v)))
            else: print(pn,sec,n,'total row',s[:90])
w=csv.writer(open(sys.argv[1]+'/monthly_sales_actual_weather_corrected_2018_2023.csv','w'));w.writerow('year month series class_code kwh source_page source_id'.split());w.writerows(rows);print(len(rows),{r[2] for r in rows},{r[0] for r in rows})
