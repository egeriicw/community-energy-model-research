"""EIA-861 long table for Pepco DC (utility 15270) and all DC sellers. usage: eia861.py rawdir out.csv"""
import openpyxl,glob,os,sys,csv
raw,out=sys.argv[1:3];R=[]
S={'Sales_Ult_Cust_':'EIA861-sales','Net_Metering_':'EIA861-netmeter','Advanced_Meters_':'EIA861-meters','Demand_Response_':'EIA861-dr','Dynamic_Pricing_':'EIA861-dynpricing','Energy_Efficiency_':'EIA861-ee','Non_Net_Metering_Distributed_':'EIA861-nonnm','Operational_Data_':'EIA861-operational','Reliability_':'EIA861-reliability','Distribution_Systems_':'EIA861-distribution'}
IDH={'Data Year','Year','Utility Number','Utility Name','State','BA Code','BA-Code','Ownership','Ownership Type','Short Form','NERC Region','Type','Part','Service Type'}
for y in range(2020,2026):
    for p,sid in S.items():
        for f in glob.glob(f'{raw}/x{y}/**/{p}{y}.xlsx',recursive=True):
            for ws in openpyxl.load_workbook(f,read_only=True):
                if ws.title=='Decoupled' or 'Territor' in ws.title:continue
                rows=ws.iter_rows(values_only=True);H=[]
                for r in rows:
                    r=list(r)
                    if any(str(c).strip() in('Data Year','Year') for c in r[:2]):H.append(r);break
                    H.append(r)
                if not H or 'Year' not in str(H[-1][:2]):continue
                n=len(H[-1])
                def fill(h):
                    o=[];l=''
                    for c in h+[None]*(n-len(h)):
                        if c not in(None,'','.'):l=str(c).split('\n')[0].strip()
                        o.append(l)
                    return o
                T=[fill(h) for h in H[:-1]];L=[str(c or '').split('\n')[0].strip() for c in H[-1]]
                for r in rows:
                    m=dict(zip(L,r))
                    if str(m.get('State')).strip()!='DC':continue
                    un=str(m.get('Utility Number')).strip();sales=p.startswith('Sales')
                    if un!='15270' and not(sales and un=='99999'):continue
                    for i,c in enumerate(r[:n]):
                        if L[i] in IDH or L[i].startswith('Data Type') or c in(None,'','.'):continue
                        top=' / '.join(dict.fromkeys(t[i] for t in T if t[i] and t[i]!='Utility Characteristic'))
                        R.append([y,str(m.get('Utility Name')).strip(),m.get('Part') or '',m.get('Service Type') or m.get('Type') or '',ws.title,top,L[i],c,sid])
w=csv.writer(open(out,'w'));w.writerow(['year','utility','part','service_type','sheet','measure','column','value','source_id']);w.writerows(R);print(len(R))
