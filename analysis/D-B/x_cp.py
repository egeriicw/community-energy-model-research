"""AOBA DR 3-10 Attachments A-D (pdf pp12-27): class demand at meter and at power supply, 2018-2021, DC and MD.
A = kW at the system coincident peak; B = class non-coincident peak; C = class peak at the area peak; D = sum of each customer's own maximum."""
import re,csv,sys,datetime
T="/tmp/claude-0/s/105343616819/scratchpad/data-B/raw/txt/DR1176-11__191428.txt"
t=open(T,errors='ignore').read().split('\f')
M=[('coincident_peak',12),('class_noncoincident_peak',16),('area_noncoincident_peak',20),('sum_of_customer_maxima',24)]
CPT={2018:('2018-09-06',17),2019:('2019-07-19',18),2020:('2020-07-20',17),2021:('2021-08-12',18)}
C=r'(DSGT|GS-HV|GS-LV|GT-LV|GTHV69KV|GTHV<69KV|MGT-HV|MGT-LV|MMA|RAD|RESIDNTL|RTM|RT|ST LIGHTS|TN|TRAFFIC SIGNALS|PC-PIV|VA POWER)'
out=[]
for name,p0 in M:
    for k in range(4):
        yr=2018+k;S={'DC':[0,0,0],'MD':[0,0,0]};ln=t[p0+k-1].split('\n');tot=[]
        for l in ln:
            m=re.match(r'\s*(DC|MD)\s+'+C+r'\s+(?:(\d{4}-\d\d-\d\d|\d+/\d+/\d{4})\s+KW(\d+)\s+)?(.*)$',l)
            if not m:
                if re.match(r'\s*[\d,]{7,}\s+[\d,]{7,}',l): tot.append(int(l.split()[0].replace(',','')))
                continue
            v=[round(float(x.replace(',',''))) for x in m[5].split()]
            cnt=''
            if name[0]=='s' and yr>=2020 and len(v)==8: cnt=v.pop(1)
            d,h=(m[3],m[4]) if m[3] else (CPT[yr] if name[0]=='c' and name[1]=='o' else ('',''))
            if d and '/' in d: d=datetime.datetime.strptime(d,'%m/%d/%Y').strftime('%Y-%m-%d')
            out.append((yr,name,m[1],m[2],v[0],v[-1],d,h,cnt,p0+k,'B03'));S[m[1]][0]+=v[0];S[m[1]][1]+=v[-1];S[m[1]][2]+=1
        print(name,yr,S,'printed totals',tot)
w=csv.writer(open(sys.argv[1],'w'));w.writerow("year demand_measure jurisdiction class_code kw_at_meter kw_at_power_supply peak_date peak_hour_ending customer_count source_page source_id".split());w.writerows(out);print(len(out))
# diversity + load factor DC 2021 vs energy in Attachment H p8 (pdf p59)
g={(o[0],o[1],o[3]):o[4] for o in out if o[2]=='DC'}
for y in range(2018,2022):
    for c in ('RESIDNTL','RAD','MMA'): print(y,c,'CP',g[y,'coincident_peak',c],'NCP',g[y,'class_noncoincident_peak',c],'sum max',g[y,'sum_of_customer_maxima',c],'coincidence NCP/summax',round(g[y,'class_noncoincident_peak',c]/g[y,'sum_of_customer_maxima',c],3))
