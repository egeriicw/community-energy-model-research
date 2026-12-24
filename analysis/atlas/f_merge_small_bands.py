"""Privacy: merge adjacent usage bands in data/pepco-public/B2/ until each holds at least five customers. python3 -I f_merge_small_bands.py
Run after analysis/D-B2/build_fc1150.py, which writes the unmerged bands. Safe to run twice."""
import pandas as pd
B='/home/user/community-energy-model-research/data/pepco-public/B2/'; MIN=5
# 1. Large customers, 2016: a small band joins the band below it. Bands holding nobody are left as they are.
p=B+'large_customer_annual_kwh_bands_2016.csv'; t=pd.read_csv(p,dtype={'annual_kwh_from':str,'annual_kwh_below':str,'percent_of_customers':float,'percent_of_kwh':float},keep_default_na=False)
for s in t.rate_schedule.unique():
    while True:
        r=t[(t.rate_schedule==s)&(t.customers>0)]; small=r[r.customers<MIN]
        if small.empty: break
        i=small.index[-1]; j=r.index[r.index.get_loc(i)-1] if r.index.get_loc(i)>0 else r.index[1]; lo,hi=min(i,j),max(i,j)
        print('merged',s,t.annual_kwh_from[lo],'to',t.annual_kwh_below[hi] or 'open')
        t.loc[lo,'annual_kwh_below']=t.annual_kwh_below[hi]
        for c in('customers','kwh','percent_of_customers','percent_of_kwh'): t.loc[lo,c]=round(t.loc[lo,c]+t.loc[hi,c],2)
        t=t.drop(hi)
t.to_csv(p,index=False)
# 2. Master-metered accounts, 2014-2016: the source prints a rounded share of accounts by 10 kWh band. 0.1% is about one account.
# One set of bands for all three years. Each must hold five accounts even if every share was rounded up and only 883 accounts were counted.
p=B+'master_metered_units_by_usage_band_2014_2016.csv'; t=pd.read_csv(p,dtype=str); need=100*MIN/883
if 'avg_monthly_kwh_per_unit' in t:
    lab=list(dict.fromkeys(t.avg_monthly_kwh_per_unit)); W=t.assign(v=t.percent_of_units.astype(float)).pivot(index='avg_monthly_kwh_per_unit',columns='year',values='v').loc[lab]
    lb=(W-0.05).clip(lower=0); groups=[]; cur=[]
    for k in lab:
        if k=='650' and cur: groups[-1]+=cur; cur=[]      # keep the 640/650 edge quoted in findings/DB2
        cur.append(k)
        if (lb.loc[cur].sum()>=need).all(): groups.append(cur); cur=[]
    if cur: groups[-1]+=cur
    out=[]
    for g in groups:
        lo='0' if g[0]=='<100' else g[0]; hi='' if g[-1]=='>2000' else ('100' if g[-1]=='<100' else str(int(g[-1])+10)); assert (lb.loc[g].sum()>=need).all()
        for y in W.columns: out.append((y,lo,hi,round(W.loc[g,y].sum(),1),t.pdf_page.iloc[0],t.source_id.iloc[0]))
    print('master-metered bands',len(lab),'->',len(groups),[(g[0],g[-1]) for g in groups])
    X=pd.DataFrame(out,columns=['year','avg_monthly_kwh_per_unit_from','avg_monthly_kwh_per_unit_below','percent_of_accounts','pdf_page','source_id'])
    pages='-'.join(sorted({t.pdf_page.min(),t.pdf_page.max()})); X['pdf_page']=pages; X.to_csv(p,index=False)
    print(X.groupby('year').percent_of_accounts.sum(),X[X.avg_monthly_kwh_per_unit_from.astype(int)<650].groupby('year').percent_of_accounts.sum())
