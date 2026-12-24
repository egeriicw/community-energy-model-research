"""corrects a section label in the monthly file, then tests (4E)-3 average use x customers against published kWh"""
import csv,sys
D=sys.argv[1]+'/';p=D+'monthly_billing_determinants_2009_2023.csv'
M=list(csv.DictReader(open(p)));h=list(M[0])
for r in M:
    if r['rate_schedule'] in('Pepco DC Metered GS Non-Demand','Pepco DC Unmetered GS Non Demand','Total Detailed Commercial'): r['section']='Detailed Commercial Class'
w=csv.DictWriter(open(p,'w'),h);w.writeheader();w.writerows(M)
v={(r['metric'],int(r['year']),int(r['month']),r['rate_schedule']):float(r['value']) for r in M if r['section']=='Rate Schedule'}
N={'R':'Pepco DC Residential Svc','MMA':'Pepco DC Master Metered Account','GS ND':'Pepco DC GS Non-Demand','GS LV':'Pepco DC GS-Low Voltage','MGT LV':'Pepco DC Time Meter Med GS-Low Voltage','GT LV':'Pepco DC Time Meter GS-Low Voltage','GT 3A':'Pepco DC Time Meter GS-Primary Svc'}
U=[r for r in csv.DictReader(open(D+'monthly_average_use_by_class_2017_2026.csv'))]
for c,n in N.items():
    for y in range(2017,2024):
        a=b=0;w=[]
        for r in U:
            if r['rate_schedule']==c and r['metric']=='kwh_per_customer' and int(r['year'])==y:
                k=(y,int(r['month']),n)
                if ('kwh',)+k in v: x=float(r['value'])*v[('customers',)+k];a+=x;b+=v[('kwh',)+k];w.append(abs(x/v[('kwh',)+k]-1))
        if b: print(c,y,round((a/b-1)*100,2),'% year; worst month',round(max(w)*100,1),'% n',len(w))
for r in U:
    if float(r['value'])<0: print('negative',r)
