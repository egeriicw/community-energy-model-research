import csv,re,subprocess,collections
R='/home/user/community-energy-model-research/data/pepco-public/D2/'
def tx(f,a=None,b=None):
    c=['pdftotext','-layout']+(['-f',str(a),'-l',str(b)] if a else [])+[f,'-']; return subprocess.run(c,capture_output=True,text=True).stdout.replace(',','')
def test(csvn,f,cols):
    t=tx(f); T=list(csv.DictReader(open(R+csvn))); 
    for c in cols:
        ok=0;miss=[]
        for r in T:
            v=r[c]
            if v=='' : continue
            w=v[:-2] if v.endswith('.0') else v
            if re.search(r'(?<![\d.])'+re.escape(w)+r'0?(?!\d)',t): ok+=1
            else: miss.append(v)
        print(csvn,c,'ok',ok,'miss',len(miss),miss[:12])
test('energy_by_building_type_2021.csv','raw/189987.pdf',['gwh','kwh_per_sqft','million_sqft','households','kwh_per_household'])
test('loss_factors_by_class_2026.csv','raw/247047.pdf',['demand_loss_factor','energy_loss_factor'])
test('pepco_whole_system_monthly_mwh_2022.csv','raw/247047.pdf',['pjm_hourly_load_mwh','company_metered_hourly_load_mwh'])
test('schedule_r_on_peak_share_2019.csv','raw/103514.pdf',['avg_kwh_per_customer','on_peak_pct_weekday_noon_to_8pm'])
test('ee_three_year_plan_forecast_2021.csv','raw/139363.pdf',['forecast_mwh_gross_wholesale','forecast_mw_gross_wholesale'])
test('multifamily_retrofit_measures_2021_2024.csv','raw/208494.pdf',['quantity'])
test('multifamily_retrofit_savings_2021_2024.csv','raw/208494.pdf',['annual_kwh_saved_estimated','households','lifetime_kwh_equiv'])
# dlc 2021
t=tx('raw/143013.pdf'); T=list(csv.DictReader(open(R+'dlc_by_feeder_2021.csv'))); ok=0;miss=[]
for r in T:
    if re.search(r'(?<!\d)'+re.escape(r['feeder'])+r'\s+'+r['participants']+r'\s+'+re.escape(r['deemed_kw_reduction']).rstrip('0')+r'0*',t): ok+=1
    else: miss.append(tuple(r.values()))
print('dlc2021',ok,len(T),miss[:8])
print([l for l in t.split('\n') if re.search('Total|TOTAL|24911|25142',l)][:6])
w=[r for r in T if r['feeder']=='75'];print(w)
q=sorted(((float(r['deemed_kw_reduction'])/float(r['participants']),r['substation'],r['feeder'],r['participants']) for r in T if float(r['participants'])>0));print(q[:3],q[-6:])
t=tx('raw/77171.pdf');print('2018 text layer',len(t));T=list(csv.DictReader(open(R+'dlc_premises_by_feeder_2018.csv')));print(sum(bool(re.search(r'(?<!\d)'+r['feeder']+r'\s+'+r['premises']+r'(?!\d)',t)) for r in T),len(T))
