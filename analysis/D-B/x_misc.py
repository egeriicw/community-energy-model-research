"""small tables: Pepco (4E)-3 monthly average use 2017-2026; annual class sales; loss factors; weather model; usage distribution; meters by rate category; (E)-13 sampled bills"""
import re,csv,sys
R="/tmp/claude-0/s/105343616819/scratchpad/data-B/raw/txt/";O=sys.argv[1]+'/'
rd=lambda f:open(R+f,errors='ignore').read().split('\f')
I=lambda x:int(x.strip('()').replace(',',''))*(-1 if x[0]=='(' else 1)
def out(name,hdr,rows):
    w=csv.writer(open(O+name,'w'));w.writerow(hdr.split());w.writerows(rows);print(name,len(rows))
# 1 (4E)-3 actuals pp2-4 of 7 = pdf 238-240
t=rd('FC1176-625__243539.txt');rows=[];K=['R','MMA','GS ND','GS LV','GS 3A','MGT LV','GT LV','GT 3A','GT 3B'];D=['GS LV','GS 3A','MGT LV','GT LV','GT 3A','GT 3B']
nm=0
for pn in (238,239,240):
    for l in t[pn-1].split('\n'):
        a=l.split()
        if len(a)==19 and re.fullmatch(r'20\d\d',a[0]) and a[0]==a[11]:
            nm+=1
            for c,x in zip(K,a[2:11]):
                if x not in('-','N/A'): rows.append((a[0],a[1],c,'kwh_per_customer',I(x),pn,'B10'))
            for c,x in zip(D,a[13:]):
                if x not in('-','N/A'): rows.append((a[0],a[1],c,'billed_kw_per_customer',I(x),pn,'B10'))
        elif re.match(r'\s*20\d\d\s+\d+\s',l): print('unparsed',l[:150])
print('months parsed',nm)
out('monthly_average_use_by_class_2017_2026.csv','year month rate_schedule metric value source_page source_id',rows)
# 2 staff annual
rows=[]
for l in rd('DR1176-124__207459.txt')[2].split('\n'):
    a=l.split()
    if a and re.fullmatch(r'20\d\d',a[0]):
        for i,c in enumerate(['R','MMA','GS ND','GS D','MGT LV','GT LV','GT 3A']):
            k,cu=a[1+2*i],a[2+2*i]
            if k!='-': rows.append((a[0],c,int(k.replace(',','')),int(cu.replace(',','')),3,'B05'))
out('annual_class_sales_customers_2014_2023.csv','year rate_schedule kwh average_customers source_page source_id',rows)
# 3 loss factors
rows=[]
lv=['Transmission','Subtransmission','69 kV','34 kV','Primary line','Secondary']
dm=[(1.01676,1.0),(1.03037,1.01339),(1.02968,1.01271),(1.03427,1.01722),(1.05004,1.03273),(1.06426,1.04672)]
en=[(1.01026,1.0),(1.01867,1.00833),(1.01798,1.00764),(1.02394,1.01354),(1.02870,1.01826),(1.04417,1.03357)]
p=rd('DR1176-25__192317.txt')[1405]
for nme,z in (('demand_kw',dm),('energy_kwh',en)):
    for l,(a,b) in zip(lv,z):
        assert f'{a:.5f}' in p and f'{b:.5f}' in p; rows+= [('cumulative_loss_factor',nme,l,'including_transmission',a,1406,'B04'),('cumulative_loss_factor',nme,l,'delivery_only',b,1406,'B04')]
p=rd('DR1176-25__192317.txt')[1446]
sect=p[p.index('Adjusted Losses by Segment'):p.index('Loss Factors by Segment')];s1=s2=0
for l in sect.split('\n'):
    m=re.match(r'\s*(.+?) Losses\s+([\d.]+)\s+[\d.]+%\s+([\d,]+)\s+',l)
    if m: a=float(m[2]);b=int(m[3].replace(',',''));s1+=a;s2+=b;rows+=[('annual_losses','demand_mw',m[1],'adjusted',a,1447,'B04'),('annual_losses','energy_mwh',m[1],'adjusted',b,1447,'B04')]
print('loss segments sum',round(s1,2),'printed 309.29;',s2,'printed 1,014,947')
out('loss_factors_2017_study.csv','table quantity voltage_or_segment basis value source_page source_id',rows)
# 4 weather model
t=rd('K368.txt');rows=[]
for l in t[2013].split('\n'):
    m=re.match(r'\s*(?:Residential|Commercial)?\s*Weather\.((?:HDD|TDD)\d\d)\s+([\d,.]+)\s+([\d,.]+)\s+([\d.]+)\s',l)
    if m: rows.append(('daily_class_spline','Residential' if len(rows)<7 else 'Commercial',m[1],float(m[2].replace(',','')),float(m[3].replace(',','')),float(m[4]),'kWh per degree day (daily class sales)',2014,'B11'))
cur=None
sh={}
for pn in (2015,2016):
    cl='Residential' if pn==2015 else 'Commercial'
    for l in t[pn-1].split('\n'):
        m=re.match(r'\s*Weather\.((?:HDD|TDD)\d\d)\s+([\d,.]+)\s+(0\.\d+)\s*$',l)
        if m: rows.append(('spline_weight',cl,m[1],float(m[3]),'','','share of HDD or TDD index',pn,'B11'));sh.setdefault((cl,m[1][:3]),[]).append(float(m[3]))
print('weights sum',{k:round(sum(v),3) for k,v in sh.items()})
for l in t[2016].split('\n'):
    m=re.match(r'\s*(\S*(?:Use|MWh))?\s*((?:Res|Com) (?:HDD|TDD))\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)\s',l.replace('Res_Avg Use','Res_AvgUse'))
    if m: cur=m[1] or cur; rows.append(('monthly_sales_model',cur,m[2],float(m[3]),float(m[4]),float(m[5]),'kWh per customer' if 'Avg' in cur else 'MWh per weighted degree day',2017,'B11'))
out('weather_response_coefficients_fc1176.csv','model class_or_equation variable coefficient std_error t_stat units source_page source_id',rows)
# 5 usage distribution
rows=[];g=None;n=0
for l in rd('FC1149-22__78162.txt')[8].split('\n'):
    if 'Non' in l and 'RAD' in l: g='Residential not RAD, sample'
    elif 'RAD' in l: g='RAD customers'
    elif 'Property' in l: g='Property owners with senior or disabled tax relief'
    m=re.match(r'\s*(\S.*?)\s+([\d]+)\s+([\d.]+)%\s+(\d+)\s*$',l)
    if m and g:
        b=m[1]
        if 'Total' in b:
            z=[r for r in rows if r[0]==g];print(g,'sum',sum(r[4] for r in z),'printed',m[2],'weighted mean',round(sum(r[4]*r[6] for r in z)/sum(r[4] for r in z)),'printed',m[4]);continue
        k=re.findall(r'\d+',b);lo,hi=(1001,'') if '>' in b else (0,400) if '<' in b or '≤' in b else (int(k[0]),int(k[1]))
        rows.append((g,b.split('(')[0] if '<' not in b else '<=400',lo,hi,int(m[2]),float(m[3]),int(m[4]),9,'B01'))
out('residential_usage_distribution_2018.csv','population usage_band kwh_low kwh_high accounts percent_of_accounts average_kwh_per_month source_page source_id',rows)
# 6 meters by rate category
rows=[];
for l in rd('DR1176-11__191428.txt')[81].split('\n'):
    a=l.split()
    if a and re.match(r'P[DM][A-Z0-9]*_',a[0]): v=[int(x.replace(',','')) for x in a[1:]]; rows.append((a[0],'DC' if a[0][1]=='D' else 'MD',v[-1],82,'B03'))
print('meters',sum(r[2] for r in rows),'printed 934,048')
out('meters_by_rate_category_2021.csv','rate_category jurisdiction meters source_page source_id',rows)
# 7 E-13
rows=[]
for pn in range(987,992):
    for m in re.finditer(r'([A-Z][a-z]{2})-(\d\d)\s+([A-Z0-9]+)-(\d+)\s+([\d,]+)(?:\s+([\d,]+))?\s+(TRUE|FALSE)',t[pn-1]):
        a,b=m[5],m[6]; rows.append((f'20{m[2]}',m[1],m[3],m[4],int((b or a).replace(',','')),int(a.replace(',','')) if b else '',m[7],pn,'B12'))
import collections;print(collections.Counter((r[0],r[1],r[2]) for r in rows if r[2] in('R','AE')))
out('sampled_bills_e13.csv','year month class_code sample_number kwh billed_kw matches_bill source_page source_id',rows)
