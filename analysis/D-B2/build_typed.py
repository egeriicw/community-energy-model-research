"""Tables typed from page images or short printed tables (2015 survey, 1989-92 dwelling counts, contracts, totals, facts). Each is checked to a printed total where one exists."""
import csv
OUT='/home/user/community-energy-model-research/data/pepco-public/B2/'
def W(n,h,r):
    with open(OUT+n,'w',newline='') as f: w=csv.writer(f);w.writerow(h);w.writerows(r)
    print('wrote',n,len(r))
o=[]
def add(topic,group,cats,txt,page,n):
    v=txt.split()
    assert len(v)==len(cats),(topic,group,len(v),len(cats))
    s=sum(float(x) for x in v if x not in('-','<1'))
    if abs(s-100)>3: print('CHECK sum',topic,group,s)
    for c,x in zip(cats,v): o.append([2015,topic,group,c,x,n,page,'B2-08'])
T=['apartment','townhouse','single-family','semi-detached','other']
for g,t in {'Total':'79 12 6 2 1','Age 18-34':'88 8 3 0 1','Age 35-54':'79 12 5 3 1','Age 55+':'70 15 10 2 2','Income under $50K':'86 5 5 2 2','Income $50-100K':'77 16 4 2 1','Income $100-150K':'83 11 3 2 1','Income $150K+':'64 20 13 3 0'}.items(): add('type of home',g,T,t,1743,2005)
O=['own','rent','other']
for g,t in {'Total':'44 55 1','Income under $50K':'17 81 1','Income $50-100K':'51 48 -','Income $100-150K':'59 41 -','Income $150K+':'76 24 -','Age 18-34':'26 73 -','Age 35-54':'53 46 1','Age 55+':'52 47 1'}.items(): add('own or rent',g,O,t,1744,1995)
F=['under 1,000 sq ft','1,000-1,499','1,500-1,999','2,000-2,499','2,500-2,999','3,000+','not sure']
for g,t in {'Total':'46 18 6 3 3 4 20','Ward 1':'53 18 5 2 3 3 16','Ward 2':'54 19 6 2 1 4 13','Ward 3':'41 21 8 4 5 6 14','Ward 4':'34 17 13 2 2 7 26','Ward 5':'49 15 3 3 2 3 25','Ward 6':'35 27 5 5 6 2 21','Ward 7':'38 16 3 5 1 4 33','Ward 8':'37 14 7 4 3 2 34'}.items(): add('floor area',g,F,t,1745,1946)
A=['before 1930','1930-59','1960-69','1970-79','1980-89','1990-99','2000-09','2010+','not sure']
for g,t in {'Total':'24 11 5 6 13 8 6 0 27','Own':'36 11 3 5 21 12 9 0 4','Rent':'14 12 6 7 6 5 4 0 46','Income under $50K':'8 13 6 9 6 5 5 0 49','Income $50-100K':'30 13 7 3 13 10 6 - 18','Income $100-150K':'39 8 3 4 21 6 4 1 13','Income $150K+':'38 9 1 4 20 11 10 0 8'}.items(): add('year built',g,A,t,1746,2005)
C=['central air conditioning','heat pump','room unit','none','no response']
for g,t in {'Total':'29 47 19 3 2','Residential Service':'30 51 20 3 2','Residential Aid Discount':'39 40 23 4 3'}.items(): add('air conditioning (more than one answer possible)',g,C,t,1749,2034)
H=['heat pump','natural gas furnace','electric wall or baseboard','electric furnace','portable heater','oil','geothermal','kerosene or gas space heater','not sure']
for g,t in {'Total':'28 20 14 14 1 1 1 <1 21','Income under $50K':'14 16 24 16 1 1 1 0 28','Income $50-100K':'31 21 11 14 1 1 1 0 21','Income $100-150K':'44 15 6 14 1 1 0 - 19','Income $150K+':'37 33 5 12 0 1 - - 11'}.items(): add('main heating',g,H,t,1753,1965)
inc=['under $20K','$20-35K','$35-50K','$50-75K','$75-100K','$100-150K','$150-200K','$200K+','no response']
M=[r.split() for r in '''19 15 13 14 22 25 7 35 30
8 4 9 4 12 7 6 10 14
9 6 9 11 11 11 5 13 11
13 16 15 9 15 12 19 9 12
10 12 9 9 3 10 10 10 10
13 18 17 13 9 12 16 3 7
7 8 8 11 8 7 10 1 2
11 11 10 15 9 9 19 7 6
10 8 11 14 11 7 8 12 8'''.split('\n')]
for j,g in enumerate(['Total']+[f'Ward {i}' for i in range(1,9)]): add('household income',g,inc,' '.join(r[j] for r in M),1787,2034)
W('residential_survey_2015_dc.csv',['year','topic','group','answer','percent','respondents_to_question','pdf_page','source_id'],o)
MN=range(1,13)
E={'space heating':('563.7,602.1,389.3,108.8,10.8,4.2,0,0,0,125.8,218.8,275.5',2298.8),'air conditioning':('0,0,0,14.6,228.8,349.3,454.9,390.6,257.0,7.3,4.6,0.9',1708.0),'electric water heating':('115.9,116.0,94.6,60.9,50.7,48.0,49.4,49.6,48.0,64.6,74.1,80.9',852.7),'refrigerator':('55.2,49.9,54.8,53.4,55.2,53.1,55.3,55.4,53.6,55.3,53.3,55.1',649.6),'separate freezer':('11.1,9.9,10.9,10.7,11.1,10.8,11.1,11.1,10.8,11.0,10.7,11.0',130.1),'toaster':('39.4,35.6,39.1,38.1,39.5,38.1,39.5,39.5,38.2,39.4,37.9,39.3',463.6),'microwave':('3.8,3.5,3.8,3.7,3.8,3.7,3.8,3.9,3.7,3.8,3.7,3.8',45.1),'vacuum cleaner':('36.1,32.7,35.9,35.0,36.1,34.6,35.9,36.2,35.0,36.1,34.7,36.0',424.2),'washer and dryer':('22.0,19.9,21.8,21.3,,21.2,21.9,22.0,21.3,22.0,21.2,21.9',258.4),'cooking':('3.8,3.4,3.7,3.7,3.8,3.6,3.8,3.8,3.7,3.8,3.7,3.8',44.5),'television':('25.4,23.0,25.2,24.5,25.3,24.4,25.4,25.4,24.6,25.4,24.5,25.3',298.2),'incandescent lamps':('43.5,39.3,43.2,42.1,43.5,42.0,43.7,43.7,42.4,43.6,42.1,43.4',512.3),'other lamps':('4.0,3.7,4.0,3.9,4.0,3.9,4.1,4.1,3.9,4.0,3.9,4.0',47.5),'household total':('923.9,938.8,726.3,420.7,534.6,636.7,748.7,685.2,542.4,442.1,533.0,600.7',7732.9)}
r=[];cs=[0]*12
for k,(s,t) in E.items():
    v=[None if x=='' else float(x) for x in s.split(',')]
    if None in v: v[v.index(None)]=round(t-sum(x for x in v if x is not None),1);print(k,'missing month filled by subtraction',v[4])
    if abs(sum(v)-t)>.35: print('row off',k,round(sum(v),1),t)
    if k!='household total': cs=[a+b for a,b in zip(cs,v)]
    else: print('column gap to printed total',[round(a-b,1) for a,b in zip(cs,v)])
    for m,x in zip(MN,v): r.append([2015,m,k,x,1797,'B2-08'])
W('appliance_monthly_kwh_2015_model.csv',['year','month','end_use','kwh_per_household','pdf_page','source_id'],r)
d=[]
for y,v,t,n in((1989,(43998,73226,68753,2025),188002,2132),(1990,(45391,71696,73329,528),190944,2149),(1992,(45663,68646,76584,1736),192629,1863)):
    print(y,'dwelling gap',sum(v)-t)
    for k,x in zip(('detached house','townhouse or duplex','apartment or condominium','other'),v): d.append([y,k,x,t,n,'B2-09'])
W('dwelling_type_surveys_1989_1992.csv',['year','type_of_home','weighted_homes','total_homes','respondents','source_id'],d)
g=[]
ym=[(2016,1),(2016,2),(2016,3)]+[(2015,m) for m in range(4,13)]
for k,s,t in(('Residential R incl RAD','188625 189252 189200 186157 186595 186946 187169 187368 187704 188137 188356 188176',2253685),('Residential all-electric AE incl RAD-AE','67320 67422 67349 65346 65706 66114 66400 66800 66894 66988 67007 67098',800444),('Master-metered apartments MMA-R','1006 1005 1006 1005 1007 1005 1006 1008 1005 1007 1006 1006',12072),('Master-metered apartments all-electric MMA-AE','12 '*12,144),('Residential time-metered RTM','408 409 408 405 407 406 407 408 409 409 408 408',4892)):
    v=list(map(int,s.split()));print(k,'gap',sum(v)-t)
    for (y,m),x in sorted(zip(ym,v)): g.append([y,m,k,x,39,'B2-12'])
W('residential_contracts_by_schedule_apr2015_mar2016.csv',['year','month','rate_schedule','contracts','pdf_page','source_id'],g)
W('annual_totals_2007_2020_2026.csv',['period','customer_count_sum_of_12_months','kwh','billed_kw_sum_of_12_months','pdf_page','source_id'],[['2007',2892505,12005314872,19398056,18,'B2-14'],['2020',3813155,9830671737,16058507,18,'B2-14'],['12 months to Aug 2026',4255439,10137171312,16759103,18,'B2-14']])
c=[('Residential',19.84),('Master-metered apartments',4.29),('Heat service',.75),('GS non-demand',2.68),('General Service',9.70),('Medium GS time-of-use',16.19),('GS time-of-use',44.76),('Metro',1.70),('Street lights',.09)]
print('1988 shares sum',sum(x for _,x in c))
W('class_share_of_dc_peak_1988.csv',['peak_day','hour','class','percent_of_dc_peak','pdf_page','source_id'],[['1988-08-15','16:00',k,x,8,'B2-17'] for k,x in c])
b=[('over 1000','',4101,1382),(901,1000,1156,948),(801,900,1463,849),(701,800,1594,750),(601,700,1898,649),(501,600,2035,550),(401,500,2230,450),('0',400,4111,282)]
print('RAD sum',sum(x[2] for x in b),'avg',sum(x[2]*x[3] for x in b)/18588)
s=[r.split('|') for r in '''GS Non Demand|16127|17880|15797
GT under 500 kW, not space heating|595530|607732|571
GT under 500 kW, space heating|591957|593764|508
Residential time-metered|40429|41841|346
GS Demand|117523|119067|4673
MMA (buildings)|266190|231091|858
MMA all-electric (buildings)|455975|231091|11
RAD|7881|7909|13758
RAD all-electric|10438|7955|5942
Residential|7858|7909|165562
Residential all-electric|7663|7955|59065'''.split('\n')]
print('p212 sums',sum(int(r[1]) for r in s)-2117571,sum(int(r[2]) for r in s)-1874195,sum(int(r[3]) for r in s)-267093)
W('annual_kwh_per_customer_by_class_2015_16.csv',['period','class','kwh_per_customer_sample_meters','kwh_per_customer_all_smart_meters','average_customers','pdf_page','source_id'],[['Jul 2015-Jun 2016',*r,212,'B2-23'] for r in s])
