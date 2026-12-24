import pandas as pd,glob,os,re
D='/tmp/claude-0/s/105343616819/scratchpad/data-E/'
rows=[];nm=[]
for f in sorted(glob.glob(D+'raw/m861/*')):
    b=os.path.basename(f)
    try: x=pd.read_excel(f,sheet_name=None,header=None)
    except Exception as e: print('ERR',b,str(e)[:80]); continue
    for n,d in x.items():
        m=d.apply(lambda r:('15270' in [str(v).split('.')[0] for v in r[:6]]) and ('DC' in list(r[:8])),axis=1)
        if not m.any(): continue
        hi=next(i for i in d.index if str(d.iat[i,0]).strip()=='Year'); H=d.loc[hi].tolist()
        if 'net_metering' in b or 'netmetering' in b:
            top=d.loc[hi-1].ffill().tolist(); tech=d.loc[hi-2].ffill().tolist()
            for r in d[m].values.tolist():
                for j,v in enumerate(r):
                    if str(tech[j]).startswith('Photovoltaic') and str(top[j])in('Capacity MW','Customers') and isinstance(v,(int,float)) and v==v: nm.append([r[0],r[1],top[j],H[j],v,b])
        else:
            g=d.loc[hi-2].ffill().tolist(); p=H.index('Part') if 'Part' in H else None; s=H.index('Service Type') if 'Service Type' in H else None
            for r in d[m].values.tolist():
                for j in range(len(r)):
                    if str(g[j]).strip().upper() in('RESIDENTIAL','COMMERCIAL','INDUSTRIAL','TRANSPORTATION','TOTAL') and isinstance(r[j],(int,float)) and r[j]==r[j]:
                        rows.append([int(r[0]),int(r[1]),(r[p] if p is not None else ''),(r[s] if s is not None else ''),str(g[j]).strip().lower(),d.loc[hi-1].tolist()[j],H[j],float(r[j]),b])
a=pd.DataFrame(rows,columns=['year','month','part','service_type','sector','measure','unit','value','file']); a=a.drop_duplicates(['year','month','part','service_type','sector','measure']); a['source_id']='E-861M'
print(a.groupby(['year','file']).month.nunique().to_string()); a.to_csv(D+'out/eia861m_pepco_dc_monthly_sales_customers.csv',index=False)
b=pd.DataFrame(nm,columns=['year','month','measure','sector','value','file']); b['source_id']='E-861M'; b.to_csv(D+'out/eia861m_pepco_dc_monthly_net_metered_solar.csv',index=False); print(len(b),b[(b.month==12)&(b.sector=='Total')].to_string()); print(len(a))
t=a[(a.measure=='Sales')].groupby(['year','service_type','sector']).value.sum().unstack().round(0); print(t.to_string())
