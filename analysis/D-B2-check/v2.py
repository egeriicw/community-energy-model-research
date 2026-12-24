import csv,re,subprocess,random,glob,collections
R='/home/user/community-energy-model-research/data/pepco-public/B2/'; D='/tmp/claude-0/s/105343616819/scratchpad/data-B2/raw/pdf/'
rd=lambda n:list(csv.DictReader(open(R+n)))
SRC={'B2-07':'215363','B2-11':'206527','B2-14':'250405','B2-15':'102109','B2-23':'20551','B2-08':'18225','B2-02':'22342','B2-12':'24613'}
c={}
def pg(a,p):
    if (a,p) not in c:
        g=glob.glob(D+'*__%s.pdf'%a) or glob.glob('raw/%s.pdf'%a)
        c[a,p]=subprocess.run(['pdftotext','-layout','-f',str(p),'-l',str(p),g[0],'-'],capture_output=True,text=True).stdout.replace('‐','-').replace(',','') if g else None
    return c[a,p]
rng=random.Random(7)
for n,vc in(('monthly_forecast_determinants_2025_2026.csv','value'),('low_income_customers_and_credits_2009_2024.csv','value'),('annual_totals_2007_2020_2026.csv','kwh'),('average_load_factor_by_rate_category_2014_2019.csv','load_factor_percent'),('annual_kwh_per_customer_by_class_2015_16.csv','kwh_per_customer_all_smart_meters'),('residential_survey_2000_dc.csv','homes_weighted'),('residential_contracts_by_schedule_apr2015_mar2016.csv','contracts')):
    T=rd(n); ok=0;miss=[];nof=0;empty=0
    for r in T:
        a=SRC.get(r['source_id'][:5]); t=pg(a,int(r['pdf_page'])) if a else None
        if t is None: nof+=1;continue
        if len(t.strip())<60: empty+=1;continue
        v=r[vc]; w=v[:-2] if v.endswith('.0') else v
        if re.search(r'(?<![\d.])'+re.escape(w)+r'(?!\d)',t): ok+=1
        else: miss.append((r.get('year'),r.get('month'),r.get('rate_schedule') or r.get('item') or r.get('answer'),r.get('line'),v,r['pdf_page']))
    print(n,'ok',ok,'of',len(T),'nofile',nof,'image page',empty,'miss',len(miss),miss[:6])
