"""Independent look-ups for the other lane E tables."""
import pandas as pd,re,random,openpyxl,csv,json,warnings; warnings.filterwarnings('ignore')
D='/tmp/claude-0/s/105343616819/scratchpad/data-E/raw/';R='/home/user/community-energy-model-research/data/pepco-public/E/'
random.seed(11)
ed=lambda a:open(D+f'ed/{a}.txt',errors='replace').read().split('\f')
def rd(f): return pd.read_csv(R+f,dtype=str,keep_default_na=False)
# FERC
f=rd('ferc_form1_substations_2019_2020.csv')
for y,g in f.groupby('report_year'):
    c=pd.to_numeric(g.capacity_mva.str.replace(',',''),errors='coerce'); print('FERC',y,len(g),c.sum(),pd.to_numeric(g.transformers_in_service,errors='coerce').sum(),'blank cap',c.isna().sum(),'no number',(g.substation_no=='').sum())
    w=g[g.place.str.contains('Washington')]; print('  DC rows',len(w),pd.to_numeric(w.capacity_mva,errors='coerce').sum(),'subs',w.substation_no.nunique(),'distribution only',pd.to_numeric(w[w.function=='Distribution'].capacity_mva,errors='coerce').sum())
P={a:ed(a) for a in('102772','124207')}
for _,r in f.sample(12,random_state=3).iterrows():
    pg=P[r.edocket_attachment_id][int(r.pdf_page)-1]; l=[x.strip() for x in pg.split('\n') if re.search(r'No\.?\s*'+re.escape(r.substation_no)+r'\s*,',x)]; print(r.report_year,r.substation_no,r.place,r.function,r.primary_kv,r.secondary_kv,r.capacity_mva,r.transformers_in_service,'|',[re.sub(r'\s+',' ',x) for x in l][:4])
# riders / SOS: value printed on cited page
def look(docs,v,pg):
    t=re.sub(r'[\s,]','',docs[pg-1]); v=float(v)
    return any((s in t or s.lstrip('0') in t) for d in range(2,8) for s in [f'{v:.{d}f}'] if abs(float(s)-v)<1e-10)
import os
def path(k):
    for p in (f'ed/{k}.txt',f'arc/{k}.txt',f'ed/{k}',f'pep/{k}.txt',f'arc/s20261013.txt' if 'Surcharges' in k else 'x'):
        if os.path.exists(D+p) and os.path.isfile(D+p): return D+p
for fn,vc in (('tariff_riders_2000_2026.csv','value_usd_per_kwh'),('sos_generation_rates_2014_2027.csv','value'),('sos_transmission_rates_2015_2026.csv','value')):
    t=rd(fn); ok=no=unk=0; bad=[]
    for _,r in t.iterrows():
        if 'pdf_page' in t: k,p=r.source_document,r.pdf_page
        else: k,_,p=r.source_document_and_page.rpartition(':')
        q=path(k)
        if not q: unk+=1; bad.append(('nofile',k)) if unk<4 else None; continue
        dd=open(q,errors='replace').read().split('\f')
        if look(dd,r[vc],int(float(p))): ok+=1
        else: no+=1; bad.append((k,p,r[vc])+tuple(r.iloc[:4]))
    print(fn,'ok',ok,'not found',no,'no file',unk,bad[:8]); 
    if 'filings_disagreeing' in t: print('  disagreements>0:',(t.filings_disagreeing.astype(int)>0).sum())
# losses
print(rd('loss_factors_by_class_and_component.csv').drop(columns=['source_id']).to_string())
