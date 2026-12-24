import csv,json,re,pandas as pd,subprocess,glob
D='/tmp/claude-0/s/105343616819/scratchpad/data-E/'; O=D+'out/'
def W(n,h,r):
    with open(O+n,'w',newline='') as f: w=csv.writer(f); w.writerow(h); w.writerows(r)
    print(n,len(r))
# 1 loss factors
C=['Residential','General Service','General Service Low Voltage','General Service High Voltage','Large GT Low Voltage','Large GT High Voltage below 69 kV','Large GT High Voltage 69 kV','Rapid Transit','Street Lighting']
r=[]
def add(j,study,eff,cap,en,src,pg):
    for q,vs in (('capacity_and_transmission',cap),('hourly_energy',en)):
        for c,v in zip(C,vs):
            if v is not None: r.append([j,'tariff factor, meter to zone',c,q,v,'multiplier',study,eff,src,pg,'E-LOSS'])
add('DC','2000 study','2002-01-01',[1.093,1.093,1.093,1.073,1.089,1.052,1.037,1.049,1.091],[1.068,1.068,1.068,1.038,1.062,1.038,1.028,1.037,1.067],'e-docket 59805','redline page')
add('DC','2011 study','2014-06-01',[1.0963,1.0964,1.0964,1.0770,1.0941,1.0595,1.0442,1.0589,1.0989],[1.0572,1.0572,1.0572,1.0491,1.0559,1.0347,1.0268,1.0354,1.0624],'e-docket 28566','40')
add('MD','2024 study','2026-07-10',[1.06867,1.06867,1.06867,None,1.06867,1.05278,1.03661,1.05278,1.06867],[1.06143,1.06143,1.06143,None,1.06143,1.04244,1.03238,1.04244,1.06143],'Pepco MD supplier tariff July 2026','Schedule 2')
for comp,vals in {'power supply':1.4,'subtransmission':1.5}.items(): r.append(['Pepco zone','component loss at 2011 peak',comp,'demand',vals,'percent of input','2011 study','2011-07-22','e-docket 59805','14','E-LOSS'])
for k,v in {'13 kV overhead':(.5,2.7,1.0,.5),'13 kV underground':(.5,.3,1.0,1.5),'4 kV overhead':(.7,2.3,1.1,.3),'4 kV underground':(.7,1.3,1.0,.5),'weighted average':(.5,1.2,.7,1.0)}.items():
    for a,b in zip(('substation transformer','primary feeder','line transformer','secondary and service'),v): r.append(['Pepco zone','component loss at 2011 peak',f'{k}: {a}','demand',b,'percent of input','2011 study','2011-07-22','e-docket 59805','14','E-LOSS'])
for k,v in {'4 kV overhead':462348642,'4 kV underground':250501649,'13 kV overhead':6550417952,'13 kV underground':13462343551}.items(): r.append(['Pepco zone','substation energy by path, 2011',k,'energy',v,'kWh','2011 study','2011','e-docket 59805','22','E-LOSS'])
W('loss_factors_by_class_and_component.csv',['jurisdiction','table','class_or_component','quantity','value','unit','loss_study','effective_from_or_period','source','source_page','source_id'],r)
# 2 zone split
P={'Residential':(479362,522088),'Residential Aid Discount':(47408,51634),'Residential time-metered':(5572,6069),'Master-metered apartments':(72672,79150),'GS low voltage non-demand':(51907,56534),'GS low voltage demand':(116853,127270),'GS high voltage':(286,306),'GT low voltage':(944057,1026093),'GT high voltage below 69 kV':(493606,519531),'GT high voltage 69 kV':(24872,25800),'Rapid transit':(43287,45533),'Street lights':(1191,1309),'Telecom network':(299,325)}
print('DC peak check',[sum(v[i] for v in P.values()) for i in (0,1)],'printed 2281372 2461642')
z=[]
for c,v in P.items():
    for q,x in zip(('at customer meter','at generation level'),v): z.append(['2011 zone peak, July 22, hour 15','DC',c,q,x,'kW','e-docket 59805','48','E-ZONE'])
for j,c,a,b in [('DC','TOTAL',2281372,2461642),('MD','TOTAL',3412816,3699413),('SMECO','TOTAL',792481,815212),('Virginia','TOTAL',557,584),('Company use','TOTAL',20324,22149),('Pepco zone','TOTAL company load',6507550,6999000)]:
    for q,x in (('at customer meter',a),('at generation level',b)): z.append(['2011 zone peak, July 22, hour 15',j,c,q,x,'kW','e-docket 59805','48','E-ZONE'])
print('jurisdiction sum',2281372+3412816+792481+557+20324,2461642+3699413+815212+584+22149)
E11={'Residential':1823717576,'Residential Aid Discount':217755821,'Residential time-metered':19918305,'Master-metered apartments':332814153,'GS low voltage':912074384,'GS high voltage':1610710,'GT low voltage':4887404721,'GT high voltage below 69 kV':2742595806,'GT high voltage 69 kV':216260850,'Rapid transit':318865218,'Street lights':86418288,'Telecom network':2619580}
E15={'Residential':1964085788,'Residential Aid Discount':193855864,'Residential time-metered':18245371,'Master-metered apartments':320423577,'GS low voltage':986225474,'GS high voltage':1774911,'GT low voltage':4723426521,'GT high voltage below 69 kV':2456984595,'GT high voltage 69 kV':210137848,'Rapid transit':322451712,'Street lights':89508003,'Telecom network':2643579}
print('2011',sum(E11.values()),'printed 11562055412'); print('2015',sum(E15.values()),'printed 11289763243')
for y,e,s,pg in ((2011,E11,'e-docket 59805','20 and 46'),(2015,E15,'e-docket 86380, OPC DR 6-36 Att. R','2 of 28')):
    for c,x in e.items(): z.append([f'{y} annual energy','DC',c,'at customer meter',x,'kWh',s,pg,'E-ZONE'])
for y,j,a,b,s,pg in [(2011,'DC',11562055412,12083924149,'e-docket 59805','20 and 46'),(2011,'MD',15332820617,16073056743,'e-docket 59805','20 and 46'),(2011,'SMECO',3599171274,3654617249,'e-docket 59805','20 and 46'),(2011,'Pepco zone',None,31968498820,'e-docket 59805','20 and 46'),(2015,'DC',11289763243,11573535779,'e-docket 86380, OPC DR 6-36 Att. R','2 of 28'),(2015,'MD',14697668644,15102319609,'e-docket 86380, OPC DR 6-36 Att. R','2 of 28'),(2015,'SMECO',3646895842,None,'e-docket 86380, OPC DR 6-36 Att. R','2 of 28'),(2015,'Pepco zone',29726245512,30417191643,'e-docket 86380, OPC DR 6-36 Att. R','2 of 28')]:
    for q,x in (('at customer meter',a),('at generation level',b)):
        if x: z.append([f'{y} annual energy',j,'TOTAL',q,x,'kWh',s,pg,'E-ZONE'])
W('pepco_zone_split_dc_md_2011_2015.csv',['measure_and_period','jurisdiction','class','level','value','unit','source','source_page','source_id'],z)
# 3 dictionary
PD='Printed in the 2011 loss study, Exhibit 4A, PDF p.46 (e-docket 59805), as '
q=[('RDNS','DC residential, no electric space heating (Schedule R)','inference','Same hourly curve as code RAD from 2014 to July 2017; Schedule AE tariff wording; pair with RDSH'),
('RDSH','DC residential, electric space heating (former Schedule AE)','inference','Same hourly curve as code RADAE from 2014 to July 2017; AE definition in the tariff effective 2014-03-01, p. R-4'),
('RAD','DC Residential Aid Discount','primary',PD+'DCRAD'),('RADAE','DC Residential Aid Discount, all-electric','primary for DCRADAE as a class code (e-docket 86380, PDF p.46)','Class code DCRADAE'),
('DRTM','DC residential time-metered (Schedule R-TM)','primary',PD+'DCRTM, "Residential TOD"'),
('DCMMA','DC master-metered apartments','primary',PD+'DCMMA, "Master Metered Apts."'),('MMA1','Master-metered apartments, variant','inference','Same curve as MMA2'),('MMA2','Master-metered apartments, variant','inference','Same curve as MMA1'),
('DCND','DC General Service, non-demand (GS ND)','primary',PD+'DCDSND, General Service Low Voltage'),('DCNDT','DC General Service non-demand, temporary service','inference','Same curve as DCND; tariff has Schedule T'),
('DCGS','DC General Service, demand-metered (GS LV)','inference','DCDSGT and DCGS-HV are printed in Exhibit 4A; DCGS alone is not'),('DSGT','DC General Service, demand-metered','primary',PD+'DCDSGT'),
('DCGT','DC General Service Primary/time-metered large (GT low voltage)','primary',PD+'DCGT-LV'),('DCGTHV','DC large time-metered, high voltage','primary',PD+'DCGTHV<69KV and DCGTHV69KV'),('DCHV','DC high voltage','inference','Same curve as DCGTHV'),
('MGTLV','Medium time-metered low voltage','inference','Schedule MGT LV, created 2018-08-13'),
('SL','Street lighting','primary',PD+'DCST LIGHTS'),('TS','Traffic signals','primary',PD+'DCTS'),('TN','Telecommunications network','primary',PD+'DCTN'),
('MRTMNS','Maryland residential time-metered, no space heating','inference','MDRTM printed; NS and SH read as for DC'),('MRTMSH','Maryland residential time-metered, space heating','inference','as above'),
('RMNS','Maryland residential, no electric space heating','inference','MDRESIDNTL printed'),('RMSH','Maryland residential, electric space heating','inference','as above'),
('MDND','Maryland General Service non-demand','inference','MDGS-LV printed; ND read as for DC'),('MDMGT','Maryland medium time-metered','primary',PD+'MDMGT-LV / MDMGT-HV'),('MDGT','Maryland large time-metered','primary',PD+'MDGT-LV / MDGTHV')]
W('segment_code_dictionary.csv',['profile_code','meaning','basis_of_meaning','evidence','source_id'],[list(x)+['E-SEG'] for x in q])
# 4 EIA series
e=pd.read_csv(D+'raw/eia.csv'); print(e.shape,e.columns.tolist()); e.to_csv(O+'eia861_pepco_dc_2020_2025.csv',index=False)
# 5 PJM
x=pd.read_excel(D+'raw/pjm/2026-load-report-tables.xlsx',sheet_name=None,header=None); rows=[]
L={'Table B1':('summer non-coincident peak','MW'),'Table B2':('winter non-coincident peak','MW'),'Table B8a':('distributed solar cut to summer peak','MW'),'Table B8b':('battery storage cut to summer peak','MW'),'Table B8c':('plug-in vehicle addition to summer peak','MW'),'Table B9':('large-load addition to summer peak','MW'),'Table B10':('summer coincident peak','MW'),'Table D1':('summer extreme-weather (90/10) peak','MW'),'Table D2':('winter extreme-weather (90/10) peak','MW'),'Table E1':('annual net energy','GWh'),'Table E4':('plug-in vehicle energy','GWh')}
def yrs(d):
    for i,rw in d.iterrows():
        c={k:int(float(v)) for k,v in rw.items() if re.fullmatch(r'20\d\d(\.0)?',str(v))} or {k:2000+int(str(v)[-2:]) for k,v in rw.items() if re.fullmatch(r'\d\d/\d\d',str(v))}
        if len(c)>10: return c
for n,(t,u) in L.items():
    d=x[n]; c=yrs(d); 
    print(n,[str(v) for v in d.iloc[1:9].values.ravel() if str(v)!='nan'][:5])
    i=d.index[d[0].astype(str).str.strip()=='PEPCO'][0]
    for k,y in c.items(): rows.append(['PEPCO zone',y,t,round(float(d.loc[i,k]),3),u,n,'E-PJM'])
b=pd.read_excel(D+'raw/pjm/total-load-adjustments-breakdown.xlsx',sheet_name=None,header=None)
for n,d in b.items():
    j=d.index[d.apply(lambda r:r.astype(str).str.contains('PEPCO|SMECO').any(),axis=1)]
    print('ADJ',n,d.loc[j[:8]].values.tolist()[:4] if len(j) else '')
for f,t,u in (('distributed solar nameplate','distributed solar nameplate','MW'),('battery storage nameplate','battery storage nameplate','MW')):
    d=pd.read_excel(D+'raw/pjm/distributed-solar-battery-nameplate.xlsx',sheet_name=f,header=None); c=yrs(d); i=d.index[d[0].astype(str).str.strip()=='PEPCO'][0]
    for k,y in c.items(): rows.append(['PEPCO zone',y,t,round(float(d.loc[i,k]),3),u,'distributed-solar-battery-nameplate.xlsx','E-PJM'])
w=pd.read_excel(D+'raw/pjm/weather-normalized-peaks.xlsx'); w=w[w['ZONE']=='PEPCO']
for a in w.values.tolist(): rows.append(['PEPCO zone',a[1],f'weather-normalized {str(a[2]).lower()} peak',a[3],'MW','weather-normalized-peaks.xlsx','E-PJM'])
for d_,p,s in (('2026-07-02',5960.9,867.8),('2026-07-01',5734.3,815.4),('2026-07-15',5608.7,789.6),('2026-07-16',5754.0,816.0),('2026-09-01',5564.7,777.2)):
    for zn,v in (('PEPCO zone',p),('SMECO part',s),('PEPCO less SMECO',round(p-s,1))): rows.append([zn,2026,f'load at PJM coincident peak hour ending 18, {d_}',v,'MW','summer-2026-peaks-and-5cps.pdf (revised 2026-11-16)','E-PJM'])
W('pjm_pepco_zone_annual.csv',['zone','year','measure','value','unit','pjm_table_or_file','source_id'],rows)
m=pd.read_excel(D+'raw/pjm/2026-load-report-data.xlsx',sheet_name='PEPCO'); m['source_id']='E-PJM'; m.columns=[c.lower() for c in m.columns]; m.to_csv(O+'pjm_pepco_zone_monthly_forecast_2026_2046.csv',index=False); print('monthly',len(m),m.columns.tolist(),m[m.year==2026].energy_gwh.sum(),'vs E1 28552')
