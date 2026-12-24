"""Atlas table a: one row per Pepco feeder. Run: python3 -I a_feeders.py [--no-map]
--no-map leaves out every column and row that exists only because of Pepco's public map layers (reuse terms unread)."""
import sys, re, collections
import pandas as pd, numpy as np
ROOT='/home/user/community-energy-model-research/data/pepco-public/'
OUT=ROOT+'atlas/'; NOMAP='--no-map' in sys.argv
RAWMAP='/tmp/claude-0/s/105343616819/scratchpad/data-C/raw/hub/load_0.csv'   # local only: used for the Maryland flag
s=dict(dtype=str,keep_default_na=False)
rd=lambda p:pd.read_csv(ROOT+p,**s)
n=lambda x:x.strip().lstrip('0')
num=lambda x:pd.to_numeric(x,errors='coerce')
F=collections.defaultdict(dict); spell=collections.defaultdict(set); yrs=collections.defaultdict(set)
def see(raw,year=None):
    k=n(raw); spell[k].add(raw.strip())
    if year and str(year)[:4].isdigit(): yrs[k].add(int(str(year)[:4]))
    return k
# --- universe -----------------------------------------------------------
a=rd('A/feeder_substation_crosswalk.csv')
ev=rd('A/feeder_substation_evidence.csv')
for r in ev.itertuples(): see(r.feeder,r.report_or_data_year)
d=rd('D/feeder_master.csv')
for r in d.itertuples(): see(r.feeder,r.last_year_with_outage or None); 
rel=rd('D/feeder_reliability_indices_2019_2026.csv')
for r in rel.itertuples(): see(r.feeder,r.twelve_months_ending)
dl=rd('D/dlc_devices_by_feeder_quarterly.csv'); dl=dl[dl.feeder!='UNKNOWN']
for r in dl.itertuples(): see(r.feeder,r.quarter)
d21=rd('D2/dlc_by_feeder_2021.csv'); d18=rd('D2/dlc_premises_by_feeder_2018.csv'); d18=d18[d18.feeder!='Unknown']
for r in d21.itertuples(): see(r.feeder,2021)
for r in d18.itertuples(): see(r.feeder,2018)
m=rd('C/map-derived/dc_feeders_2026.csv')
ws=rd('C/map-derived/dc_feeder_ward_shares.csv')
if NOMAP: m=m.iloc[0:0]; ws=ws.iloc[0:0]
for r in m.itertuples(): see(r.feeder_id,2026)
xb=rd('A/feeder_cross_border_customers.csv')
for r in xb.itertuples(): see(r.feeder,r.year_end)
pr=rd('A/priority_feeders.csv')
for r in pr.itertuples(): see(r.feeder,r.program_year)
# --- substation ---------------------------------------------------------
NAME={'2':'O Street','7':'Benning','8':'Anacostia','9':'Fort Carroll area (4 kV)','10':'Florida Avenue','12':'Georgetown','13':'Harvard','18':'Southwest','21':'L Street','25':'Champlain','27':'Takoma','28':'G Street','38':'Harrison','40':'North Capitol','48':'53rd Street','52':'Tenth Street','61':'Wesley','64':'Congress Heights','70':'Fort Chaplin','71':'Randle Highlands','74':'F Street','77':'Little Falls','89':'Quesada','90':'Veazey','92':'Nebraska','93':'Westmoreland','100':'Fort Davis','117':'Ninth Street','124':'22nd Street','126':'12th Street SW','129':'Van Ness','133':'12th & Irving','136':'Alabama Avenue','145':'Palisades','146':'Oliver Street','150':'Twining City','161':'New Jersey Avenue','168':'Naval Research Lab','181':'Chesapeake Street','190':'Fort Slocum','197':'I Street','212':'Northeast','223':'Waterfront','230':'Mt. Vernon','B':'Buzzard Point','58':'Fort Dupont','9':''}
MAPNO={'12th & Irving Sub. 133':'133','22nd St. Sub. 124':'124','Alabama Ave. Sub. 136':'136','Anacostia Sub. 8 (4kV)':'8','Benning Sub. 7':'7','Champlain Sub. 25':'25','Chesapeake Street Sub 181':'181','F Street Sub. 74':'74','Florida Ave. Sub. 10':'10','Fort Slocum Sub. 190':'190','G Street Sub. 28':'28','Georgetown Sub. 12 - 4kV':'12','Georgetown Sub. 12-13kV':'12','Harrison Sub. 38':'38','Harvard Sub. 13':'13','I St. Sub. 197':'197','L St. Sub. 21':'21','Little Falls Sub. 77':'77','Mt. Vernon Sub. 230':'230','Naval Research Lab Sub. 168':'168','New Jersey Ave Sub. 161':'161','Ninth St. Sub. 117':'117','Northeast Sub. 212':'212','O St. Sub 2':'2','Southwest Sub. 18':'18','Takoma Sub. 27':'27','Tenth St Sub. 52':'52','Twining City Sub 150':'150','Van Ness Sub.129':'129','Waterfront Sub. 223':'223'}
A={r.feeder:r for r in a.itertuples()}
D={n(r.feeder):r for r in d.itertuples()}
M={n(r.feeder_id):r for r in m.itertuples()}
W={n(r.feeder_id):r for r in ws.itertuples()}
sub_conf=collections.Counter()
for k in spell:
    f=F[k]; cand=[]
    if k in A and A[k].substation_no: cand.append(('A',A[k].substation_no))
    if k in M and M[k].substation in MAPNO: cand.append(('C1-map',MAPNO[M[k].substation]))
    if k in D and D[k].substation_number: cand.append(('D',D[k].substation_number))
    f['map_group_only']=M[k].substation if k in M and M[k].substation not in MAPNO else ''
    if not cand: f['substation_no']=''; f['sub_src']=''; f['sub_grade']=''; f['sub_conflict']=''; continue
    nos=[c[1] for c in cand]; best=cand[0][1]
    f['substation_no']=best; f['sub_src']='+'.join(c[0] for c in cand if c[1]==best)
    f['sub_conflict']=';'.join(f'{c[0]}={c[1]}' for c in cand if c[1]!=best)
    amb = k in A and (A[k].status.startswith('conflict') or A[k].status.startswith('two-sub'))
    indep={c[0] for c in cand if c[1]==best}
    f['sub_grade']='C' if amb or f['sub_conflict'] else ('A' if ('A' in indep and 'C1-map' in indep) or (k in A and A[k].status.startswith('consistent')) else 'B')
# D's four known errors: A (or map) wins, noted by the DA/DD checks
# --- voltage / network ---------------------------------------------------
for k in spell:
    f=F[k]
    if k in M: f['kv']={'4.33':'4 kV'}.get(M[k].voltage_kv,'13 kV'); f['kv_src']='C1-map'; f['net']=M[k].supply_type
    else:
        dig=re.sub(r'\D','',k); f['kv']='13 kV' if len(dig)==5 else ('4 kV' if len(dig)<=3 else ''); f['kv_src']='inferred from number length'; f['net']=''
# check the length rule on the map
chk=[(len(re.sub(r'\D','',k))==5)==(M[k].voltage_kv!='4.33') for k in M]
# --- overhead/underground ----------------------------------------------
ug={}
for r in xb.itertuples():
    if num(r.pct_underground)==num(r.pct_underground): ug.setdefault(n(r.feeder),{})[int(r.year_end)]=(float(r.pct_underground),'A4 cross-border table')
for r in pr.itertuples():
    if r.pct_underground: ug.setdefault(n(r.feeder),{}).setdefault(int(r.program_year),(float(r.pct_underground),'A5 priority feeders'))
sec={n(r.feeder_id):r for r in rd('C/map-derived/dc_feeder_section_summary.csv').itertuples()} if not NOMAP else {}
# --- customers -----------------------------------------------------------
cu=rd('D/feeder_customers_inferred.csv'); CU={n(r.feeder):r for r in cu.itertuples()}
oe=rd('D/outage_events_by_feeder_2019_2026.csv'); oe['k']=oe.feeder.map(n); oe['ca']=num(oe.customers_affected)
oe['dt']=pd.to_datetime(oe.date,errors='coerce'); oe['win']=oe.dt.dt.year+(oe.dt.dt.month>9)
mx=oe.groupby(['k','win']).ca.max().to_dict()
XB={}; 
for r in xb.itertuples(): XB.setdefault(n(r.feeder),{})[int(r.year_end)]=(num(r.md_customers),num(r.dc_customers))
PR={}
for r in pr.itertuples():
    if r.customers_served: PR.setdefault(n(r.feeder),{})[int(r.program_year)]=float(r.customers_served)
def block(t): # privacy: whole hundred-blocks only, never a house number or a part-block; street corners pass unchanged
    q=re.match(r'^\s*(\d+)(?:\s*-\s*|\s+(?=\d+\s+(?:BLOCK|BLK)))?(\d+)?\s+(?:(?:UNIT\s+)?BL(?:OC)?K\s+(?:OF\s+)?)?(.+)$',t,flags=re.I)
    if not q: return t
    a_=int(q[1])//100*100; b_=int(q[2] or q[1])//100*100+99
    return f'{a_} - {b_} BLOCK OF {q[3].strip()}'
BAND={'high':5,'medium':10,'low':25}; dropped=[]; older=0
for k in spell:
    f=F[k]; opts=[]
    if k in XB: y=max(XB[k]); md,dc=XB[k][y]; opts.append((0 if y>=2024 else 3,-y,dc,1,'printed: cross-border table (DC customers only)','A4',y)); f['md_cust']=md; f['md_year']=y
    if k in PR and k not in XB: y=max(PR[k]); opts.append((0 if y>=2024 else 3,-y,PR[k][y],1,'printed: priority-feeder table','A5',y))
    if k in CU and CU[k].customers_latest:
        r=CU[k]; y=int(r.latest_year); v=float(r.customers_latest); b=BAND[r.confidence.split()[0]]; big=mx.get((k,y),0)
        if big>v*(1+b/100): dropped.append((k,v,big))
        else: opts.append((1 if y>=2025 and r.confidence!='low' else 2 if y>=2025 else 3,-y,v,b,'calculated: customers interrupted / SAIFI ('+r.confidence+')'+(' - includes Maryland customers' if k in XB else ''),'D1;D2',y))
    if opts:
        o=sorted(opts)[0]; f.update(cust=o[2],cband=o[3],cmeth=o[4],csrc=o[5],cyr=o[6])
# --- DLC, reliability -------------------------------------------------------
dl['k']=dl.feeder.map(n)
for c in ('devices_50pct','devices_75pct','devices_100pct','est_shed_kw'): dl[c]=num(dl[c]).fillna(0)
q=dl[dl.quarter=='2026Q3'].groupby('k')[['devices_50pct','devices_75pct','devices_100pct']].sum().sum(axis=1)
p21=d21.assign(k=d21.feeder.map(n),v=num(d21.participants)).groupby('k').v.sum(); p18=d18.assign(k=d18.feeder.map(n),v=num(d18.premises)).groupby('k').v.sum()
rel['k']=rel.feeder.map(n); rel['y']=rel.twelve_months_ending.str[:4].astype(int)
R={k:g.sort_values('y').iloc[-1] for k,g in rel.groupby('k')}
nout=oe.groupby('k').event_id.nunique()
# --- location ---------------------------------------------------------------
nb=rd('E/feeder_neighborhoods.csv'); NB={}
for r in nb.itertuples():
    if r.neighborhoods: NB.setdefault(n(r.feeder),collections.Counter())[r.neighborhoods.strip()]+=1
pe=rd('E/feeder_locations_from_ddot_permits.csv'); pe['k']=pe.feeder.map(n); PE={}
for k,g in pe.groupby('k'):
    g=g.assign(x=num(g.fewest_feeders_named_in_one_permit)).sort_values(['x','year'],ascending=[True,False]); PE[k]=(g.location.iloc[0],g.location.nunique(),int(num(g.permits).sum()),g)
dv={n(r.feeder):r for r in rd('A/feeder_location_from_outage_devices_2014_2015.csv').itertuples()}
vg=rd('A/feeder_ward_from_vegetation_schedules.csv'); VG={}
for r in vg.itertuples(): VG.setdefault(n(r.feeder),collections.Counter())[r.ward]+=1
# --- Maryland -------------------------------------------------------------
MD=set()
if not NOMAP:
    l=pd.read_csv(RAWMAP,**s); MD={n(x) for x in l[(l.State=='MD')&(l.Region=='Pepco')].FEEDERID}-set(M)
MDNAMES={'BELTSVILLE','FOUR CORNERS','GRANT AVENUE','GREEN MEADOWS','MIDDLEBROOK','WOODACRES','SUITLAND','TUXEDO','WALKER MILL RD','MACARTHUR BLVD','LINDEN','BEECH ROAD','BLADENSBURG','SEAT PLEASANT','OAK GROVE',"ST BARNABA ROAD"}
rows=[]
def band(x,e,l): 
    for a_,b_ in zip(e,l):
        if x<a_: return b_
    return l[-1]
for k in sorted(spell,key=lambda x:(len(re.sub(r'\D','',x)),x)):
    f=F[k]; y=yrs[k]; last=max(y) if y else ''; first=min(y) if y else ''
    mm=M.get(k); mdrow=k in MD; mainmd=False
    if k in XB: md,dc=XB[k][max(XB[k])]; mainmd=md>dc
    dn=D[k].substation_name if k in D else ''
    if mm is not None: st='active: on 2026 map'
    elif (mdrow and not (k in XB)) or (dn in MDNAMES and k not in A): st='Maryland feeder'
    elif mdrow: st='cross-border: listed under Maryland on the map'
    elif last and last>=2025: st='active: in 2025-26 filings; map not consulted' if NOMAP else 'active: in 2025-26 filings, not on map'
    elif last and last>=2023: st='probably active: last seen 2023-24'
    else: st='retired or unconfirmed: last seen before 2023'
    c=f.get('cust'); small=c is not None and c<10
    w=W.get(k); wsrc=''; wmain=''; wsh=['']*8; wconf=''
    if w is not None:
        wsh=[f'{round(float(getattr(w,f"share_ward_{i}")),2):.2f}' for i in range(1,9)]; wmain=w.main_ward; wsrc='C1-map line length'; wconf='A'
    elif k in VG: wmain=VG[k].most_common(1)[0][0]; wsrc='A6 vegetation schedule'; wconf='B'
    elif k in dv:
        z=[p.split(':') for p in dv[k].device_events_by_2022_ward.split(';') if ':' in p]
        if z: z=sorted(z,key=lambda t:-float(t[1])); wmain=z[0][0]; wsrc='A10 outage devices'; wconf='B' if len(z)==1 else 'C'
    elif k in PE:
        z=PE[k][3].ward.value_counts(); wmain=z.index[0]; wsrc='E-TOPS permits'; wconf='B' if PE[k][2]>1 else 'C'
    u=ug.get(k); uv,us=('','')
    if u: yy=max(u); uv,us=round(u[yy][0]),f'{u[yy][1]} {yy}'
    elif k in sec and sec[k].underground_share: uv=round(100*float(sec[k].underground_share)/5)*5; us='C4-map sections, rounded to 5'
    lat=lon=''
    if k in dv: # datum correction from DA Check: +27 m east, +12 m north; rounded to ~100 m
        lat=round(float(dv[k].median_lat)+12/111000,3); lon=round(float(dv[k].median_lon)+27/86500,3)
    r=R.get(k)
    pk=float(mm.implied_feeder_peak_mw) if mm is not None else None
    ld=float(mm.implied_loading_pct) if mm is not None and mm.implied_loading_pct else None
    act=float(mm.active_gen_kw_heatmap) if mm is not None and mm.active_gen_kw_heatmap!='' else None
    hc=float(mm.solar_hosting_capacity_kw) if mm is not None and mm.solar_hosting_capacity_kw!='' else None
    bad=mm is not None and any(t in mm.substation for t in ('Naval Research','Champlain','Mt. Vernon','Harvard','Northwest 4kV','Benning East'))
    rows.append(dict(feeder=k,feeder_5digit=(k if not k.isdigit() else k.zfill(5)),spellings_seen='|'.join(sorted(spell[k])),status=st,in_filings='yes' if (k in A or k in D) else 'no',first_year_seen=first,last_year_seen=last,
     substation_no=f['substation_no'],substation_name=NAME.get(f['substation_no'],'') ,substation_source=f['sub_src'],substation_grade=f['sub_grade'],substation_conflict=f['sub_conflict'],
     voltage_class=f['kv'],voltage_source=f['kv_src'],network_or_radial=f['net'],pct_underground=uv,pct_underground_source=us,
     customers='' if c is None else ('' if small else int(round(c))),customers_low='' if c is None or small else int(round(c*(1-f['cband']/100))),customers_high='' if c is None or small else int(round(c*(1+f['cband']/100))),
     customers_note='fewer than 10, not shown' if small else ('conflict: known feeders here add to 133% of the substation total printed for 2025; likely older counts from before load moved' if f['substation_no']=='52' and c is not None else ''),customers_method=f.get('cmeth',''),customers_year=f.get('cyr',''),customers_source=f.get('csrc',''),customers_grade='' if c is None else ('A' if f['cband']==1 and f['cyr']>=2024 else 'B' if f['cband']<=10 and f['cyr']>=2024 else 'C'),
     crosses_md_border='yes' if (k in XB or (mm is not None and mm.crosses_md_border=='yes')) else '',md_customers='' if 'md_cust' not in f else ('fewer than 10, not shown' if 0<f['md_cust']<10 else int(f['md_cust'])),
     map_rating_is_public='yes' if mm is not None else 'no',map_forecast_2027_peak_mw='' if pk is None else round(pk,1),map_peak_error_pct='' if pk is None else 'at least 30, unverified',map_peak_use='' if pk is None else ('do not use: substation fails the check' if bad else 'forecast, one-in-ten-year heat, own hour'),map_loading_band='' if ld is None else band(ld,(50,75,90),('under 50%','50-75%','75-90%','90% or more')),
     map_solar_hosting_band='' if hc is None else band(hc,(500,2000,5000,10000),('under 0.5 MW','0.5-2 MW','2-5 MW','5-10 MW','10 MW or more')),map_solar_share_of_peak_band='' if act is None or not pk else band(100*act/1000/pk,(10,25,50,100),('under 10%','10-25%','25-50%','50-100%','over 100%')),
     dlc_devices_2026q3='' if k not in q.index else ('' if q[k]<10 else int(q[k])),dlc_note='fewer than 10, not shown' if k in q.index and q[k]<10 else '',dlc_participants_2021='' if k not in p21.index or p21[k]<10 else int(p21[k]),dlc_premises_2018='' if k not in p18.index or p18[k]<10 else int(p18[k]),
     reliability_year='' if r is None else r.y,saifi='' if r is None else r.saifi,saidi_min='' if r is None else r.saidi_min,outage_events_2019_2026=int(nout.get(k,0)) or '',
     main_ward=wmain,ward_source=wsrc,ward_grade=wconf,**{f'map_share_ward_{i}':wsh[i-1] for i in range(1,9)},
     neighborhood=(NB[k].most_common(1)[0][0] if k in NB else ''),neighborhood_source='E-NBHD' if k in NB else '',street_block_example=block(PE[k][0]) if k in PE else '',street_blocks_known=PE[k][1] if k in PE else '',street_block_source='E-TOPS' if k in PE else '',
     approx_lat=lat,approx_lon=lon,location_points=dv[k].distinct_device_points if k in dv else '',
     source_terms_unread='map_ columns; network_or_radial; '+('row exists only on the map' if (k not in A and k not in D) else 'on-map flag') if mm is not None else ''))
T=pd.DataFrame(rows)
if __name__=='__main__':
    import os; os.makedirs(OUT,exist_ok=True); T.to_csv(OUT+('feeder_table_filings_only.csv' if NOMAP else 'feeder_table.csv'),index=False)
    print(len(T)); print(T.status.value_counts().to_string()); print('length rule right on map',sum(chk),len(chk)); print('dropped below largest outage',dropped)
    print('conflicts',T[T.substation_conflict!=''][['feeder','substation_no','substation_source','substation_conflict','status']].to_string())
    act=T[T.status.str.startswith('active')]; pa=T[T.status.str.startswith(('active','probably'))]
    fields=['substation_no','voltage_class','network_or_radial','pct_underground','customers_method','customers','map_forecast_2027_peak_mw','map_solar_hosting_band','map_solar_share_of_peak_band','dlc_devices_2026q3','saifi','main_ward','map_share_ward_1','neighborhood','street_block_example','approx_lat']
    cov=[]
    for c in fields:
        z=lambda t:int((t[c].astype(str)!='').sum())
        cov.append(dict(field=c,all_rows=z(T),dc_active_or_probable=z(pa),active=z(act),on_map=z(T[T.map_rating_is_public=='yes']),pct_of_772=round(100*z(pa)/772,1),pct_of_827=round(100*z(pa)/827,1)))
    cv=pd.DataFrame(cov); print(len(act),len(pa)); print(cv.to_string())
    if not NOMAP: cv.to_csv(OUT+'feeder_table_coverage.csv',index=False)
    print(T.customers_method[T.customers_method!=''].str.replace(r' - .*','',regex=True).value_counts().to_string()); print(pa.customers_grade.value_counts())
