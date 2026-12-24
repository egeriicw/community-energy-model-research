import csv,re,random,sys
random.seed(7)
D='/home/user/community-energy-model-research/data/pepco-public/B/'
rd=lambda f:open('txt/'+f+'.txt',errors='ignore').read().split('\f')
att={'B01':'78162','B02':'49494','B03':'191428','B04':'192317','B05':'207459','B06':'192218','B10':'243539','B11':'209145','B12':'209145','B13':'242133','B14':'194087','B16':'19024','B17':'18774','B18':'26223','B19':'191964'}
P={k:rd(v) for k,v in att.items()}
files={'annual_class_sales_customers_2014_2023':['kwh','average_customers'],'billing_determinants_blocks_rad_2021_2022':['value'],'class_peak_demands_2018_2021':['kw_at_meter','kw_at_power_supply'],'monthly_average_use_by_class_2017_2026':['value'],'monthly_sales_actual_weather_corrected_2018_2023':['kwh'],'rad_customers_2016_2026_and_delivery_sales_2021_2026':['value'],'sampled_bills_e13':['kwh'],'substation_peak_load_by_ward_2017_2032':['peak_mva'],'weather_response_coefficients_fc1176':['coefficient','t_stat'],'meters_by_rate_category_2021':['meters'],'loss_factors_2017_study':['value'],'class_hourly_load_profiles_2017_2021':['value'],'residential_usage_distribution_2018':['accounts','average_kwh_per_month']}
def norm(p): return {re.sub(r'[,()\$%-]','',w) for w in p.split()}
for f,cs in files.items():
    R=list(csv.DictReader(open(D+f+'.csv')));miss=0;n=0;ex=[]
    cache={}
    for r in R:
        k=(r['source_id'],int(r['source_page']))
        s=cache.setdefault(k,norm(P[k[0]][k[1]-1]))
        for c in cs:
            if r[c]=='':continue
            n+=1;v=float(r[c]);v=abs(v)
            cand={re.sub('-','',r[c]),str(int(v)) if v==int(v) else r[c].strip('-'),'%.1f'%v,'%.2f'%v,'%.3f'%v,'%.5f'%v,'%.4f'%v}
            if not cand&s: miss+=1; ex.append((c,r[c],k))
    print(f,len(R),'values',n,'absent on cited page',miss,ex[:4])
