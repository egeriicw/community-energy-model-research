import pandas as pd,json,re,datetime
R='/tmp/claude-0/s/105343616819/scratchpad/data-E/raw/';O='/tmp/claude-0/s/105343616819/scratchpad/data-E/out/'
SRC={'E-T02':'pepco.com archived tariff book eff. 2010-03-23','E-T03':'FC1087 compliance filing 2012-10-12, attachId 17144','E-T04':'pepco.com archived tariff book eff. 2013-06-01','E-T05':'FC1103 compliance filing 2014-04-09, attachId 23994','E-T06':'FC1103 revised filing 2014-04-15, attachId 19237','E-T09':'pepco.com archived tariff book eff. 2018-05-01','E-T10':'FC1150 compliance filing 2018-08-10, attachId 80388','E-T11':'FC1156 compliance filing 2021-06-24, attachId 125824','E-T12':'FC1156 CY2023 compliance filing 2023-01-11, attachId 184833','E-T14':'pepco.com current tariff book eff. 2026-10-01'}
d=pd.read_csv(R+'tariff_raw.csv')
# choose one source per effective date (others are used as cross-checks)
def keep(r):
    s,e,sc=r.source_id,r.effective_from,r.schedule
    if s in('E-T02','E-T03','E-T10','E-T12','E-T14'): return True
    if s=='E-T06': return sc in('R','AE','R-TM')
    if s=='E-T05': return sc not in('R','AE','R-TM')
    if s=='E-T09': return True
    return False
k=d[d.apply(keep,axis=1)].copy()
k.loc[(k.source_id=='E-T09'),'effective_from']='2017-08-15'
k=k[~((k.source_id=='E-T09')&k.schedule.isin(['SL','TS']))]   # those two pages were unchanged since April 2014
k=k[~k.schedule.isin(['R-PIV'])]
def fix(r):
    if r.unit=='$/kWh' and r.value>1: return pd.Series(['demand, above first 25 kW','$/kW'])
    if r.schedule=='OL-LED': return pd.Series(['customer charge','$/month'] if r.value>1 else ['energy, all kWh','$/kWh'])
    return pd.Series([r.charge,r.unit])
k[['charge','unit']]=k.apply(fix,axis=1)
m=k.charge.str.startswith('demand')&k.source_id.isin(['E-T12','E-T14'])&(k.schedule!='GT 3B'); k.loc[m,'season']='all year'
# GT 3B prints the season on the line after the value: lower value is summer in every book that prints it on the same line
m=k.charge.str.startswith('demand')&k.source_id.isin(['E-T12','E-T14'])&(k.schedule=='GT 3B')
for e,g in k[m].groupby('effective_from'):
    s=g.sort_values('value'); k.loc[s.index[0],'season']='summer'; k.loc[s.index[-1],'season']='winter'
k=k[~((k.schedule=='TN')&(k.effective_from=='2010-03-23')&(k.value==6.62))]
k=k[~((k.schedule=='TS')&(k.effective_from=='2012-10-20'))]    # scanned page misread
# collapse equal summer and winter
rows=[]
for key,g in k.groupby(['schedule','charge','unit','effective_from','tariff_page','source_id']):
    v=dict(zip(g.season,g.value))
    if set(v)=={'summer','winter'} and v['summer']==v['winter']: rows.append([*key,'all year',v['summer'],int(g.pdf_page.iloc[0])])
    else:
        for s,x in v.items(): rows.append([*key,s,x,int(g.pdf_page.iloc[0])])
# R-PIV follows R
b=pd.DataFrame(rows,columns=['schedule','charge','unit','effective_from','tariff_page','source_id','season','value','pdf_page'])
b['component']='distribution'
b['source']=b.source_id.map(SRC)
# cross-check: same schedule/charge/season/date in a second copy
chk=d.copy(); chk.loc[chk.source_id.isin(['E-T08']),'effective_from']='2017-08-15'
two=[]
for i,r in b.iterrows():
    sid={'E-T03':'E-T04','E-T09':'E-T08','E-T12':'E-T11','E-T14':'E-T13'}.get(r.source_id)
    if not sid: two.append('');continue
    dt=r.effective_from if sid!='E-T04' else '2013-06-01'
    c=d[(d.source_id==sid)&(d.effective_from==dt)&(d.schedule==r.schedule)&((d.value-r.value).abs()<1e-9)]
    two.append('match' if len(c) else ('no match' if len(d[(d.source_id==sid)&(d.effective_from==dt)&(d.schedule==r.schedule)]) else ''))
b['second_copy_check']=two
print(b.second_copy_check.value_counts().to_dict()); print(b[b.second_copy_check=='no match'][['schedule','charge','season','effective_from','value','source_id']].to_string())
b=b[['component','schedule','charge','season','value','unit','effective_from','tariff_page','pdf_page','second_copy_check','source_id','source']].sort_values(['schedule','charge','season','effective_from'])
b.to_csv(O+'tariff_distribution_rates_2010_2026.csv',index=False); print(len(b),b.schedule.nunique())
# riders with one rate for all classes
r=json.load(open(R+'riders.json'));rows=[]
drop={('PSOS','2021-03-01',.00211),('PSOS','2024-03-01',.00228),('RADS','2026-06-01',.001155),('RADS','2026-06-01',.00125),('RADS','2016-11-01',.0004424),('RADS','2018-06-01',.000765),('RADS','2022-06-01',.000939),('RADS','2013-11-08',.000294),('RADS','2025-06-01',.001155)}
for a,e,v,docs in r:
    if a in('PSOS','RADS') and (a,e,v) not in drop and re.match(r'\d{4}-',e): rows.append([a,'all (RAD customers exempt)' if a=='RADS' else 'all',v,e,len(docs),docs[0][0],docs[0][1]])
m=[('EATF','all',0.0000607,'2010-08-15',113,'41699'),('EATF','all',0.0002322,'2017-10-01',85,'t20180501'),
('SETF','all (RAD customers exempt)',.00110,'2008-10-01',13,'26160'),('SETF','all (RAD customers exempt)',.00130,'2009-10-01',13,'26160'),('SETF','all (RAD customers exempt)',.00150,'2010-10-01',13,'26160'),('SETF','all (RAD customers exempt)',.001612,'2016-10-08',7,'26160'),('SETF','all (RAD customers exempt)',.0029016,'2019-10-01',1,'87519'),('SETF','all (RAD customers exempt)',.0065100,'2024-10-01',1,'DC_Applicable_Surcharges_for_Web_10.31.24'),('SETF','all (RAD customers exempt)',.002056,'2025-10-01',1,'238502'),('SETF','all (RAD customers exempt)',.001666,'2026-10-01',9,'249345'),
('MESF','all (RAD customers exempt)',.004854,'2025-10-01',1,'238502'),('MESF','all (RAD customers exempt)',.005544,'2026-10-01',43,'250709'),
('Delivery tax','residential',.0070,'2000-08-04',1,'DC_Applicable_Surcharges_for_Web_10.13.2026'),('Delivery tax','commercial',.0077,'2000-08-04',1,'DC_Applicable_Surcharges_for_Web_10.13.2026'),
('PIV-Green','R-PIV and MDU-PIV opt-in',.024080,'2026-03-01',90,'t20261001')]
rows+=[[a,s,v,e,1,doc,pg] for a,s,v,e,pg,doc in m]
q=pd.DataFrame(rows,columns=['rider','applies_to_schedule','value_usd_per_kwh','effective_from','n_filings_showing_value','source_document','pdf_page'])
# UPC and UR by schedule
u=[]
for l1,l2 in zip(*[iter([l for l in open(R+'ed/r2.txt') if not l.startswith('SETF')])]*2):
    m=re.match(r'(UPC|UR) (.+?) \[(.*)\]',l1)
    if not m: continue
    if m.group(2)=='?' : continue
    vals=[x.split('=') for x in re.findall(r'((?:GS|MGT|GT) \w+=\S+|SL/TS/OL LED=\S+|\S+=\S+)',l2)]
    if any('/' in v or len(v.strip('()'))>7 for _,v in vals): continue      # redline page: old and new value together
    e=datetime.datetime.strptime(m.group(2).replace(',',''),'%B %d %Y').date().isoformat()
    ds=re.findall(r"'?([\w.-]*|None)'?, '(\w+)', (\d+)",m.group(3))
    for s,v in vals: u.append([m.group(1),s,float(v.strip('()'))*(-1 if v[0]=='(' else 1),e,len(ds),ds[0][1],ds[0][2],ds[0][0]])
u=pd.DataFrame(u,columns=['rider','applies_to_schedule','value_usd_per_kwh','effective_from','n_filings_showing_value','source_document','pdf_page','filed'])
u=u[~((u.rider=='UR')&(u.source_document.isin(['200466'])))]    # superseded before taking effect
u=u[~((u.rider=='UR')&(u.effective_from=='2026-12-01'))]
u=u[~((u.rider=='UPC')&(u.effective_from=='2017-08-15')&(u.source_document=='76566'))]
print(u.groupby(['rider','effective_from']).agg(n=('value_usd_per_kwh','size'),doc=('source_document','first')).to_string())
q=pd.concat([q,u.drop(columns='filed')]); q['source_id']='E-T15'
q=q.sort_values(['rider','applies_to_schedule','effective_from']).drop_duplicates(['rider','applies_to_schedule','effective_from','value_usd_per_kwh']); q.to_csv(O+'tariff_riders_2000_2026.csv',index=False); print('riders',len(q))
# SOS
s=pd.read_csv(R+'sos_raw.csv')
def cl(c):
    c=c.lower()
    if 'adm' in c: return 'administrative charge (included in generation rate)'
    if 'minimum' in c: return 'minimum charge (first 30 kWh)'
    if 'excess of 30' in c or 'xcess of 30' in c: return 'energy, above 30 kWh'
    if 'first 6,000 kwh' in c: return 'energy, first 6,000 kWh'
    if 'add' in c and 'kwh' in c: return 'energy, above 6,000 kWh'
    if 'all kwh' in c or re.search('k[il]+owatt-? ?hour charge',c): return 'energy, all kWh'
    if re.match('(energy|demand), ',c): return c
    return None
s['c']=s.charge.map(cl); s=s[s.c.notna()]
s['schedule']=s.schedule.replace({'GS LV ND':'GS ND','R TM':'R-TM','SL AND OL LED':'SL and OL LED'})
g=s[s.component=='generation'].copy()
mm=lambda x:int(x[:4])*12+int(x[5:7])
g['len']=g.apply(lambda r:mm(r.period_end_or_effective)-mm(r.period_start_or_season)+1,axis=1); g=g[(g.len>0)&(g.len<=7)]
g=g[~((g.period_start_or_season=='2026-06')&(g.period_end_or_effective=='2026-10'))]
out=[]
for key,x in g.groupby(['schedule','c','unit','period_start_or_season','period_end_or_effective']):
    y=x.groupby('value').agg(n=('n_docs','sum'),d=('docs','first')).sort_values('n',ascending=False)
    out.append(['generation',*key,y.index[0],int(y.n.iloc[0]),int(y.n.sum()-y.n.iloc[0]),y.d.iloc[0].split()[0]])
g=pd.DataFrame(out,columns=['component','schedule','charge','unit','period_start','period_end','value','filings_agreeing','filings_disagreeing','source_document_and_page'])
g['source_id']='E-T16'; g=g[g.filings_agreeing>g.filings_disagreeing]; g.to_csv(O+'sos_generation_rates_2014_2027.csv',index=False)
print('SOS',len(g),g.schedule.value_counts().to_dict(),'disagree',int((g.filings_disagreeing>0).sum()),'single',int((g.filings_agreeing==1).sum()))
t=s[(s.component=='transmission')].copy()
M='January|February|March|April|May|June|July|August|September|October|November|December'
def dt(x):
    f=re.findall(rf'({M})\s*(\d{{1,2}}),?\s*(\d{{4}})',str(x))
    if len(f)!=1: return None
    return datetime.datetime.strptime(' '.join(f[0]),'%B %d %Y').date().isoformat()
t['e']=t.period_end_or_effective.map(dt); t=t[t.e.notna()&~t.c.str.startswith('admin')]
out=[]
for key,x in t.groupby(['schedule','c','unit','period_start_or_season','e']):
    y=x.groupby('value').agg(n=('n_docs','sum'),d=('docs','first')).sort_values('n',ascending=False)
    out.append(['transmission',*key,y.index[0],int(y.n.iloc[0]),int(y.n.sum()-y.n.iloc[0]),y.d.iloc[0].split()[0]])
t=pd.DataFrame(out,columns=['component','schedule','charge','unit','season','page_effective_date','value','filings_agreeing','filings_disagreeing','source_document_and_page']);t['source_id']='E-T16'
t=t[t.filings_agreeing>t.filings_disagreeing].sort_values(['schedule','charge','season','page_effective_date'])
t=t[t.value!=t.groupby(['schedule','charge','season']).value.shift()]   # keep only changes
t.to_csv(O+'sos_transmission_rates_2015_2026.csv',index=False);print('TR',len(t)); print(t[(t.schedule=='R')&(t.season=='summer')].to_string())
