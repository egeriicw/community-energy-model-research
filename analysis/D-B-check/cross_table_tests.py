import csv,collections
D='/home/user/community-energy-model-research/data/pepco-public/B/'
L=lambda f:list(csv.DictReader(open(D+f+'.csv')))
K={(int(r['year']),int(r['month']),r['metric'],r['section'],r['rate_schedule']):float(r['value']) for r in L('monthly_billing_determinants_2009_2023')}
S='Residential Aid Discount Subpopulation'
b13={(int(r['year']),int(r['month'])):float(r['value']) for r in L('rad_customers_2016_2026_and_delivery_sales_2021_2026') if r['measure']=='rad_customers'}
b06={(int(r['year']),int(r['month'])):float(r['value']) for r in L('billing_determinants_blocks_rad_2021_2022') if r['determinant']=='RAD Customers'}
d=[]
for k,v in sorted(b13.items()):
    a=K.get(k+('customers',S,'Total RAD'))
    if a is not None:
        d.append((k,v,a,b06.get(k),round(100*(v/a-1),1)))
print('RAD B13 vs B07 n',len(d),'exact±2',sum(abs(x[1]-x[2])<=2 for x in d)); print([x for x in d if abs(x[1]-x[2])>2])
print('B06 vs B07 rad diffs',[(k,v,K[k+('customers',S,'Total RAD')]) for k,v in b06.items() if abs(v-K[k+('customers',S,'Total RAD')])>2])
# zeros
z=collections.Counter()
for (y,m,me,s,l),v in K.items():
    if s=='Detailed Residential Class' and l=='Pepco DC Residential Service' and me=='kwh' and v==0: z[y]+=1
print('R detail zero kwh',dict(z))
# negative values
neg=[(k,v) for k,v in K.items() if v<0];print('negatives',len(neg),collections.Counter(k[4] for k,v in neg), [n for n in neg if n[1]<-1e6][:20])
# R-only averages from residual, 2012 vs quartile averages
DS='Detailed Residential Class'
Q=L('residential_usage_quartiles_by_month_2012')
for c in ('R','AE','RAD','RAD-AE'):
    o=[]
    for r in Q:
        if r['class_code']!=c: continue
        m=int(r['month']);g=lambda me,s,l:K[2012,m,me,s,l]
        rr=(g('kwh',S,'Pepco DC Residential Svc - RAD'),g('customers',S,'Pepco DC Residential Svc - RAD')); ra=(g('kwh',S,'Pepco DC Residential All Electric Svc - RAD'),g('customers',S,'Pepco DC Residential All Electric Svc - RAD'))
        ae=(g('kwh',DS,'Pepco DC Residential All Electric Svc'),g('customers',DS,'Pepco DC Residential All Electric Svc'))
        t=(g('kwh','Rate Schedule','Pepco DC Residential Svc'),g('customers','Rate Schedule','Pepco DC Residential Svc'));tm=(g('kwh',DS,'Pepco DC Time Meter Residential Svc'),g('customers',DS,'Pepco DC Time Meter Residential Svc'))
        R=(t[0]-ae[0]-tm[0],t[1]-ae[1]-tm[1])
        x={'R':(R[0]-rr[0],R[1]-rr[1]),'AE':(ae[0]-ra[0],ae[1]-ra[1]),'RAD':rr,'RAD-AE':ra}[c]; al={'R':R,'AE':ae}.get(c,x)
        o.append((m,int(r['median_kwh']),int(r['class_average_kwh']),round(x[0]/x[1]),round(al[0]/al[1])))
    print(c,'(month,median,exhibit avg,B07 avg nonRAD,B07 avg incl RAD)',o, 'annual ratio exh %.2f b07 %.2f'%(sum(a[2] for a in o)/sum(a[1] for a in o),sum(a[3] for a in o)/sum(a[1] for a in o)))
# B12 vs B03 residential class peaks
P=L('class_hourly_load_profiles_2017_2021')
for y in range(2018,2022): print(y,'B12 max',{c:max([float(r["value"]) for r in P if r["rate_class"]==c and int(r["year"])==y and r["measure"]=="max_kw_in_hour"] or [0]) for c in sorted({r["rate_class"] for r in P})})
print([list(r.values())[:8] for r in L('class_peak_demands_2018_2021') if r['jurisdiction']=='DC' and r['demand_measure']!='coincident_peak' and r['class_code'] in('RESIDNTL','MGT-LV','RAD') and 'maxima' not in r['demand_measure']])
print('MMA diversity',[(r['year'],r['demand_measure'],r['class_code'],r['kw_at_meter'],r['customer_count']) for r in L('class_peak_demands_2018_2021') if r['jurisdiction']=='DC' and r['class_code'] in('RESIDNTL','MMA') and r['demand_measure']!='area_noncoincident_peak'])
# losses
print('service drop..primary line energy',1.00187*1.00046*1.01267*1.00709,'demand',1.00278*1.00118*1.00943*1.01738,'+substation',1.00187*1.00046*1.01267*1.00709*1.00416, 'demand',1.00278*1.00118*1.00943*1.01738*1.00402)
