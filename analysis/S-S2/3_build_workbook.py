"""Build models/S2 workbook with live formulas from agg.json (2_aggregate.py) and public tables.
Usage: python3 -I 3_build_workbook.py agg.json from_S1.json EIA_DIR REPO OUT.xlsx
from_S1.json holds workbook S1's class totals (analysis/S-combine/). REPO/analysis/S-S2/pathB.json holds the Path B inputs (5_pathB.py)."""
import sys,json,csv,datetime
import openpyxl,pandas as pd
from openpyxl.styles import Font,PatternFill,Alignment,Border,Side
from openpyxl.utils import get_column_letter as CL
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.chart import BarChart,Reference
AGG,FS1,EIA,REPO,OUT=sys.argv[1:6];R=json.load(open(AGG));XS=json.load(open(FS1));X1,X1B=XS['A'],XS['B'];PB=json.load(open(REPO+'/analysis/S-S2/pathB.json'));RULE=open(REPO+'/analysis/S-combine/rule.txt').read().strip()
USES=['Office','Multifamily','K-12 school','College/university','Hospital and health','Hotel','Retail','Food service','Worship','Warehouse','District government','Federal','Other and mixed use']
BANDS=['Under 10,000','10,000-25,000','25,000-50,000','50,000 and over'];FU={'G':'Gas or oil heat seen','N':'No gas or oil heat seen','A':'All (not split)'}
wb=openpyxl.Workbook();wb.remove(wb.active)
S={n:wb.create_sheet(n) for n in['README','Inputs','Assumptions','Step1_Measured','Step2_Whole_stock','Step3_Unmeasured','Step4_Stock_energy','PathB_Library','PathB_Stock','PathB_Score','PathB_Bands','Active_stock','Calibration','Checks','Results','Combine','Sources']}
H=Font(bold=True,color='FFFFFF');HF=PatternFill('solid',fgColor='1F3A5F');T=Font(bold=True,size=14,color='1F3A5F');B=Font(bold=True);SEC=PatternFill('solid',fgColor='DCE6F1');INP=PatternFill('solid',fgColor='FFF2CC');PH=PatternFill('solid',fgColor='F8CBAD');OTH=PatternFill('solid',fgColor='D9D9D9');G=Font(italic=True,color='666666');TOP=Border(top=Side(style='thin'))
W=Alignment(wrap_text=True,vertical='top')
def put(ws,r,c,v,fmt=None,font=None,fill=None,wrap=False):
    x=ws.cell(r,c,v)
    if fmt:x.number_format=fmt
    if font:x.font=font
    if fill:x.fill=fill
    if wrap:x.alignment=W
    return x
def title(ws,t,sub=None):
    put(ws,1,1,t,font=T)
    if sub:put(ws,2,1,sub,font=G)
def sec(ws,r,t,n=8):
    for c in range(1,n+1):ws.cell(r,c).fill=SEC
    put(ws,r,1,t,font=B,fill=SEC)
def head(ws,r,hs):
    for i,h in enumerate(hs,1):
        x=put(ws,r,i,h,font=H,fill=HF);x.alignment=Alignment(wrap_text=True,vertical='center')
    ws.row_dimensions[r].height=62
def widths(ws,w):
    for i,x in enumerate(w,1):ws.column_dimensions[CL(i)].width=x
I0='#,##0';D1='#,##0.0';D2='0.00';D3='0.000';P='0.0%';D4='0.0000'
# ======================= INPUTS
ws=S['Inputs'];title(ws,'Inputs: source data','Aggregates only. No individual buildings, accounts or addresses, except three federal plants in block O taken from public EPA reports. Source IDs are listed on Sources.');widths(ws,[36,26,26,16,16,16,16,16,16,16,18,18,16])
A={}   # named addresses
def name(k,r,c):A[k]=f"Inputs!${CL(c)}${r}"
r=4;sec(ws,r,'A. Community block: change this to move the model to another place',12);r+=1
for k,l,v,n in[('place','Community','Washington, DC','City-state; utility territory and city limits coincide'),('base','Base year of measured energy',2024,'2025 energy records are a locked test set in the specification (2.4) and were not opened'),('hc','Heat content of gas, 2024 (Btu per cubic foot)',1029,'S5, NGA_EPG0_VGTH_SDC_BTUCF, 2024'),('kb','kBtu per kWh',3.412,'Definition'),('kt','kBtu per therm',100,'Definition')]:
    put(ws,r,1,l);put(ws,r,2,v);put(ws,r,4,n,font=G);name(k,r,2);r+=1
r+=1;sec(ws,r,'B. Electricity billed by Pepco DC, by rate schedule (kWh). Source S4: data/pepco-public/atlas/class_table_annual.csv. 2022 grade A; 2023-2025 from annual determinants (B2-01), re-read against the filing in findings/DB2 Check',12);r+=1
cl={}
for q in csv.DictReader(open(f'{REPO}/data/pepco-public/atlas/class_table_annual.csv')):
    if q['measure']=='kwh' and q['year'] in('2022','2023','2024','2025'):cl[(q['schedule_or_class'],int(q['year']))]=float(q['value'])
head(ws,r,['Rate schedule','What it covers','Group used here',2022,2023,2024,2025]);YR=r;r+=1;r0=r
for s,d,g in[('R','Homes, individually metered','Residential'),('MMA','Apartments behind a master meter (Pepco files it as residential; the shared rule counts it here)','Master-metered apartments'),('GS ND','Small commercial, no demand charge','Commercial'),('GS LV','Commercial, low voltage','Commercial'),('GS 3A','Commercial, primary voltage','Commercial'),('MGT LV','Medium commercial, low voltage','Commercial'),('GT LV','Large commercial, low voltage','Commercial'),('GT 3A+3B','Largest customers, primary and high voltage','Commercial'),('TEMP','Temporary (construction) service','Not a building'),('RT','Metro (rapid transit) traction','Not a building'),('SL','Street lighting','Not a building'),('TS','Traffic signals','Not a building'),('TN','Telecommunications network','Not a building')]:
    put(ws,r,1,s);put(ws,r,2,d);put(ws,r,3,g)
    for j,y in enumerate((2022,2023,2024,2025)):put(ws,r,4+j,cl[(s,y)],I0)
    A['sch_'+s]=r;r+=1
SCH=(r0,r-1);put(ws,r,1,'All schedules',font=B)
for j in range(4):put(ws,r,4+j,f'=SUM({CL(4+j)}{r0}:{CL(4+j)}{r-1})',I0,B)
A['sch_total']=r;r+=1;put(ws,r,1,'Street lighting falls sharply in the filing after 2023 (cause not known); it does not affect the building totals.',font=G);r+=2
sec(ws,r,'C. Gas delivered to DC consumers (million cubic feet). Source S5: EIA series N3020DC2 (commercial) and N3010DC2 (residential). Fetched for this workbook, not second-checked',12);r+=1
head(ws,r,['Sector','EIA series','',2022,2023,2024,2025]);GYR=r;r+=1
for k,f in(('Commercial','N3020DC2'),('Residential','N3010DC2')):
    x=pd.read_excel(f'{EIA}/{f}a.xls',sheet_name='Data 1',header=None);v={pd.Timestamp(a).year:b for a,b in zip(x[0][3:],x[1][3:])}
    put(ws,r,1,k);put(ws,r,2,f)
    for j,y in enumerate((2022,2023,2024,2025)):put(ws,r,4+j,float(v[y]),I0)
    A['gas_'+k]=r;r+=1
r+=1;sec(ws,r,'D. Benchmarking records and why they were screened out, by reporting year. Source S1 (2025: status counts only)',12);r+=1
ys=[str(y) for y in range(2018,2025)];head(ws,r,['Count of records','','']+[int(y) for y in ys]);r+=1;r0=r
put(ws,r,1,'Records in the public layer',font=B);[put(ws,r,4+j,R['screen'][y]['records'],I0) for j,y in enumerate(ys)];A['scr_rec']=r;r+=1
for l in R['screen_labels']:
    if all(R['screen'][y][l]==0 for y in ys):continue
    put(ws,r,1,'Screened out: '+l);[put(ws,r,4+j,R['screen'][y][l],I0) for j,y in enumerate(ys)];r+=1
A['scr']=(r0+1,r-1);put(ws,r,1,'Usable records',font=B);[put(ws,r,4+j,R['screen'][y]['usable'],I0,B) for j,y in enumerate(ys)];A['scr_use']=r;r+=1
put(ws,r,1,'Electricity of usable records (GWh)');[put(ws,r,4+j,R['screen'][y]['usable_gwh'],I0) for j,y in enumerate(ys)];r+=1
for bd in BANDS[1:]:
    put(ws,r,1,f'Usable, {bd} sq ft');[put(ws,r,4+j,R['usable_by_band'][y].get(bd,0),I0) for j,y in enumerate(ys)];r+=1
put(ws,r,1,'A floor-area mismatch with the tax record does not screen a record out (findings/Q3 Check). Reasons are applied in the order shown; a record is counted once.',font=G);r+=1
q=R['status2025'];put(ws,r,1,f"2025 (year still locked for testing): {sum(q.values()):,} records, of which {q['In Compliance']:,} in compliance, {q['Exempt from this year'+chr(39)+'s disclosure']:,} exempt from disclosure, {q['Incomplete Report']} incomplete, {q['No Report Received']} not received, {q['Data Under Review by DOEE']} under review.",font=G);r+=2
sec(ws,r,'E. Reporting threshold by year, as seen in the data',12);r+=1;head(ws,r,['Reporting year','Who had to report','Evidence']);r+=1
for a,c,e in[('To 2021','Private buildings of 50,000 sq ft and over; District buildings of 10,000 and over','Layer description (S1) for 50,000; the District tier is inferred from usable 10,000-25,000 records, nearly all District-owned'),('2022 to 2024','Private buildings of 25,000 sq ft and over added','Usable 25,000-50,000 records rise from 100 (2021) to 678 (2022), block D'),('2025','Private buildings of 10,000 sq ft and over listed, first-year results withheld','findings/Q3 Check: 2,632 exempt, 93% of them 10,000-25,000 sq ft; only 17 usable (specification G2)')]:
    put(ws,r,1,a);put(ws,r,2,c);put(ws,r,3,e);r+=1
r+=1;sec(ws,r,'F. Measured layer: benchmarked buildings by segment. Source S1, aggregated by analysis/S-S2/2_aggregate.py. Provenance M',13);r+=1
put(ws,r,1,f"Year: {R['fit_n'] and 2024}; {R['n_old']:,} of {R['measured_total']['n']:,} records use 2023 or 2022 because the 2024 record failed the screen (not weather-adjusted). Cells under five records are moved to the unmeasured layer.",font=G);r+=1
head(ws,r,['Building use','Size band (sq ft)','Main heating fuel','Records','Floor area (sq ft)','Grid electricity (kWh)','Gas (therms)','Other energy: district, oil, on-site solar (kBtu)','Site intensity, lower quartile (kBtu/sq ft)','Site intensity, median (kBtu/sq ft)','Site intensity, upper quartile (kBtu/sq ft)']);r+=1;r0=r
seg=[s for s in R['seg']];KB=3.412
for s in seg:
    if s['n']==0:continue
    v=[s['use'],s['band'],FU[s['fuel']],s['n'],s['A'],s['kwh'],s['th'],s['other_kbtu'],s['q1'],s['q2'],s['q3']]
    for c,x in enumerate(v,1):put(ws,r,c,x,I0 if 4<=c<=8 else D1 if c>8 else None)
    r+=1
MS=(r0,r-1);r+=1
sec(ws,r,'G. Benchmarked buildings with gas or oil heat, by use. Heat is "seen" when December-March gas exceeds summer gas by 2 kBtu/sq ft or more (or oil is 5 or more). Provenance M',12);r+=1
head(ws,r,['Building use','Records','Records with heat seen','Floor area (sq ft)','Floor area with heat seen (sq ft)','Gas of those buildings (therms)']);r+=1;r0=r
for k in USES:
    q=R['use_heat'].get(k)
    if q:
        for c,x in enumerate([k,q['n'],q['nG'],q['A'],q['AG'],q['thG']],1):put(ws,r,c,x,I0)
        r+=1
UH=(r0,r-1);put(ws,r,1,'Gas in buildings with no heat seen (therms/sq ft)');put(ws,r,2,R['gas_nonheat'],D4);name('gnh',r,2);r+=2
sec(ws,r,'H. Unmeasured layer: assessor floor area not covered by a benchmarked record. Sources S2, S3. A property is a tax lot or a condominium complex. Provenance: area is the assessor'+chr(39)+'s; mean ln(area) and year built are area-weighted',12);r+=1
head(ws,r,['Building use','Size band (sq ft)','Properties','Buildings','Floor area (sq ft)','Mean of ln(area) - 11','Vintage term (year built - 1960)/40','Of which area imputed from assessed value (sq ft)']);r+=1;r0=r
UN=sorted(R['unm'],key=lambda x:(USES.index(x['use']),BANDS.index(x['band'])))
for q in UN:
    for c,x in enumerate([q['use'],q['band'],q['n'],q['bldg'],q['A'],q['lA'],q['yb'],q['A_imp']],1):put(ws,r,c,x,I0 if c in(3,4,5,8) else D3 if c>5 else None)
    r+=1
UM=(r0,r-1);r+=1
sec(ws,r,'I. Floor-area bridge from the assessor to the two layers. Sources S1-S3',12);r+=1
br={}
for k,l,v,n in[('at','All assessor floor area in scope (sq ft)',R['assessor_total'][1],f"{R['assessor_total'][0]:,} properties. Commercial table plus condominium complexes of 5+ units, net area divided by {R['net_to_gross'][0]:.2f} (ratio from {R['net_to_gross'][1]} matched complexes)"),('ac','Less: assessor floor area covered by a benchmarked record (sq ft)',R['cov_assessor'][1],f"Matched by tax lot {R['match']['lot']:,}; condominium complex {R['match']['condo']}; same square and area {R['match'].get('square and area',0)}; plus {R['campus_lots'][0]} campus lots by owner"),('sm','Plus: benchmarked records in cells under five, treated as unmeasured (sq ft)',R['small_measured']['area'],f"{R['small_measured']['records']} records, {R['small_measured']['kwh']/1e6:.1f} GWh"),('mm','Benchmarked records not matched to any assessor property (sq ft)',R['unmatched'][1],f"{R['unmatched'][0]} records, {R['unmatched'][2]/1e6:.0f} GWh: possible double count of floor area, tested on Checks"),('cs','Condominium complexes under 5 units left to workbook S1 (sq ft, net)',R['condo_small'][2],f"{R['condo_small'][0]:,} complexes, {R['condo_small'][1]:,} units"),('sk','Garages, vacant and house codes left out (sq ft)',sum(v[1] for k,v in R['skipped'].items() if k not in('216','217')),'Codes listed in block N'),('rp','Repeated whole-building areas removed from commercial condominium units (sq ft)',R['condo_repeat'][1],f"{R['condo_repeat'][0]} units carried the whole building's area"),('zl','Properties left with no usable area (count)',R['zero_left'],'After using the benchmarking list and assessed value; mostly minor structures')]:
    put(ws,r,1,l);put(ws,r,4,v,I0);put(ws,r,5,n,font=G);name('br_'+k,r,4);r+=1
r+=1;sec(ws,r,'J. Apartment units behind the floor area. Sources S1-S3',12);r+=1
for k,l,v in[('uk','Units in benchmarked apartment records with a believable count',R['mf_units']['known_units']),('ua','Floor area of those records (sq ft)',R['mf_units']['known_area']),('nk','Units in unmeasured apartment properties with a believable count',R['mf_units_unm']['known_units']),('na','Floor area of those properties (sq ft)',R['mf_units_unm']['known_area'])]:
    put(ws,r,1,l);put(ws,r,4,v,I0);name('mf_'+k,r,4);r+=1
r+=1;sec(ws,r,'K. District heat, solar and oil in benchmarked buildings. Source S1. Provenance M',12);r+=1
d=R['district']
for k,l,v in[('dn','Records with district steam or hot water as main heat',d['n']),('da','Their floor area (sq ft)',d['area']),('dk','Their district heat (kBtu)',d['kbtu']),('pv','On-site or off-site renewable electricity reported (kWh), all measured records',d['pv']),('oil','Fuel oil (kBtu), all measured records',d['oil'])]:
    put(ws,r,1,l);put(ws,r,4,v,I0);name('dh_'+k,r,4);r+=1
c=R['comstock_district'];put(ws,r,1,'ComStock: share of DC commercial floor area on district heat');put(ws,r,4,c['share'],P);name('cs_sh',r,4);r+=1
put(ws,r,1,'ComStock: district heat per sq ft where used (kBtu/sq ft)');put(ws,r,4,c['kbtu_sf'],D1);name('cs_kb',r,4);r+=2
sec(ws,r,'L. Library and national survey intensities. Library: ComStock 2025 release 3 and ResStock 2025 release 1, DC, 2018 weather (S6). Survey: CBECS 2018 tables C4, C14, C24 (S7), all US',13);r+=1
head(ws,r,['Building use','CBECS activity used','ComStock / ResStock type','Library electricity (kWh/sq ft)','Library gas where gas-heated (therms/sq ft)','CBECS electricity, mean (kWh/sq ft)','CBECS electricity, lower quartile','CBECS electricity, upper quartile','CBECS gas in gas-using buildings (cu ft/sq ft)','CBECS all fuels, mean (kBtu/sq ft)','CBECS all fuels, lower quartile (kBtu/sq ft)','CBECS all fuels, upper quartile (kBtu/sq ft)']);r+=1;r0=r
def cb(t):
    w=openpyxl.load_workbook(f'{EIA}/{t}.xlsx',data_only=True).worksheets[0];o={}
    for x in w.iter_rows(values_only=True):
        if x[0] and str(x[0]).strip() not in o:o[str(x[0]).strip()]=x
    return o
c4,c14,c24=cb('c4'),cb('c14'),cb('c24')
CB={'Office':'Office','Multifamily':None,'K-12 school':'Education','College/university':'Education','Hospital and health':'Health care','Hotel':'Lodging','Retail':'Mercantile','Food service':'Food service','Worship':'Religious worship','Warehouse':'Warehouse and storage','District government':'Public order and safety','Federal':'Federal','Other and mixed use':'Public assembly'}
LT={'Office':'Office (3 sizes)','Multifamily':'ResStock, 5+ units','K-12 school':'Primary and secondary school','Hospital and health':'Hospital, outpatient','Hotel':'Small and large hotel','Retail':'Retail, strip mall, grocery','Food service':'Full and quick service','Warehouse':'Warehouse','Federal':'Office (3 sizes)'}
for k in USES:
    q=R['library'].get('Office' if k=='Federal' else k);a=CB[k];put(ws,r,1,k);put(ws,r,2,a or 'Not covered (homes)');put(ws,r,3,LT.get(k,'Not modelled'))
    if q:put(ws,r,4,q['kwh_all'],D1);put(ws,r,5,q['th_G'],D3)
    if a:
        for c,v in zip(range(6,13),[c14[a][2],c14[a][4],c14[a][6],c24[a][2],c4[a][2],c4[a][4],c4[a][6]]):put(ws,r,c,v,D1)
    r+=1
LB=(r0,r-1)
q=[c14['Federal'][i] for i in(2,4,5,6)]+[c4['Federal'][i] for i in(2,4,6)]+[c24['Federal'][2]];put(ws,r,1,'CBECS row "Federal" (all federal buildings, US)',font=B);put(ws,r,2,'Federal')
for c,v in zip((6,7,8,9,10,11,12),(q[0],q[1],q[3],q[7],q[4],q[5],q[6])):put(ws,r,c,v,D1)
A['fedrow']=r;put(ws,r+1,1,f'Median of the Federal row: {q[2]} kWh/sq ft. Survey-wide figure, not DC.',font=G);r+=2
r+=1
sec(ws,r,'M. Federal buildings: what is known. Sources S2, S3, S8',12);r+=1
for l,v,n in[('Federal-owned floor area in assessor records (sq ft)',R['federal_assessor'][1],f"{R['federal_assessor'][0]} properties, by owner name (US government, Postal Service, Smithsonian)"),('GSA-owned buildings, rentable area (sq ft)',R['gsa']['F'][1],f"{R['gsa']['F'][0]} buildings with an area"),('GSA-leased space, rentable area (sq ft)',R['gsa']['L'][1],'Sits in private buildings, so it is counted under Office, not Federal'),('Federal-owned buildings with benchmarked energy',0,'Federal agencies do not report. Records on US-owned land are District schools, courts and recreation centers')]:
    put(ws,r,1,l);put(ws,r,4,v,I0);put(ws,r,5,n,font=G);r+=1
r+=1;sec(ws,r,'N. Assessor use code to building use (reviewed by hand). Ownership overrides the code: US-owned = Federal; District-owned (not schools or housing) = District government; university-owned = College/university',12);r+=1
head(ws,r,['Use code','Assessor description','Building use here']);r+=1
for q in R['codes']:
    if q['code'] in('nan','000'):continue
    put(ws,r,1,q['code']);put(ws,r,2,(q['name'] or '').strip());put(ws,r,3,q['use']);r+=1
for k,v in R['skip_names'].items():
    if k in('216','217','016','017'):continue
    put(ws,r,1,k);put(ws,r,2,(v or '').strip());put(ws,r,3,'Left out (house, garage, land)');r+=1
put(ws,r,1,'016, 017, 216, 217');put(ws,r,2,'Residential condominium units');put(ws,r,3,'Multifamily, grouped into complexes')
r+=1;sec(ws,r,'O. Gas burned at three federal sites that no benchmarking record covers. Source S10 (EPA greenhouse gas reporting, 2023). Provenance M for the emissions; therms worked out here. Not second-checked',12);r+=1
head(ws,r,['Site','EPA facility ID','','Methane from natural gas (t CO2e, 2023)','Gas burned (million therms)']);r+=1;r0=r
for l,i,v in(('GSA Central Heating and Refrigeration Plant',1000088,53.75),('Capitol Power Plant',1006733,28.25),('Naval Research Laboratory',1005679,10.75)):
    put(ws,r,1,l);put(ws,r,2,i);put(ws,r,4,v,D2);put(ws,r,5,f'=D{r}/$D${r0+4}/$D${r0+5}*1000*10/1E6',D1);r+=1
put(ws,r,1,'Total',font=B);put(ws,r,5,f'=SUM(E{r0}:E{r-1})',D1,B);name('plG',r,5);r+=1
put(ws,r,1,'Warming factor of methane used by EPA');put(ws,r,4,25);r+=1;put(ws,r,1,'Methane factor (kg per million Btu of gas)');put(ws,r,4,0.001,D3);r+=1
put(ws,r,1,'Power generated at the GSA and Capitol plants, 2024 (GWh, EIA-923, S11). Never billed by Pepco');put(ws,r,4,99,I0);name('cogE',r,4);r+=1
put(ws,r,1,'Both facilities also report cogeneration gas to EIA (GSA 7.6, Capitol 7.4 million therms, 2024). That is inside the EPA figures: do not add it.',font=G);r+=2
sec(ws,r,'P. Records carried forward because the 2024 record failed the screen. Source S1. Provenance M, older year, not weather-adjusted',12);r+=1
head(ws,r,['Record year','','','Records','Floor area (sq ft)','Grid electricity (kWh)','Gas (therms)']);r+=1;r0=r
for y in('2023','2022'):
    q=R['carried'][y];put(ws,r,1,int(y))
    for c,k in((4,'n'),(5,'A'),(6,'kwh'),(7,'th')):put(ws,r,c,q[k],I0)
    r+=1
put(ws,r,1,'Total',font=B)
for c in range(4,8):put(ws,r,c,f'=SUM({CL(c)}{r0}:{CL(c)}{r-1})',I0,B)
A['car']=r;r+=2
sec(ws,r,'Q. Trial of the rule used under 25,000 sq ft: middle of regression, type average and library. Trained on 50,000+ sq ft, tested on 10,000-25,000 sq ft, 2024 records. Bias in total electricity',12);r+=1
head(ws,r,['Records tested','','','Records','Regression alone','Type average alone','Library alone','Middle of three: the rule used','Its 95% range, low','Its 95% range, high']);r+=1
for k,l in(('10-25k','All'),('10-25k District-owned','District-owned'),('10-25k other owners','Other owners')):
    q=R['mid3'][k];put(ws,r,1,l);put(ws,r,4,q['n'],I0)
    for c,v in zip(range(5,11),(*[q['bias'][z] for z in('regression','type average','library','middle')],q['low'][3],q['high'][3])):put(ws,r,c,v,'+0%;-0%')
    if k=='10-25k':name('mid',r,8);name('midlo',r,9);name('midhi',r,10)
    r+=1
put(ws,r,1,'Range from 200 redraws of the 2024 records. The independent check found -15%, range -24% to +3%, with its own fit. No tested building is under 10,000 sq ft and few are shops or walk-ups.',font=G);r+=2
sec(ws,r,'R. Other figures used on Checks',12);r+=1
bp=sum(v for k,v in R['bldg_pred'].items() if k.split('|')[0] not in('Food service','Federal') and k.split('|')[1] in BANDS[2:])
for k,l,v,n in(('eia25','EIA total billed sales, DC, 2025 (kWh)',10237.9e6,'EIA-861M (data/pepco-public/atlas/reconciliation_2025.csv)'),('bpred','Building-by-building prediction, C rows (kWh)',bp,'Computed in 2_aggregate.py with the same coefficients'),('lots','Apartment lots of 50,000+ sq ft on no 2022-2024 benchmarking list (lots)',94,'Found by the independent check; 21 million sq ft'),('lotA','Of these, floor area next to a listed record of similar size (sq ft)',9.7e6,'Automated look only, not reviewed by hand: 39 lots. Up to this much may be counted twice. No adjustment made')):
    put(ws,r,1,l);put(ws,r,4,v,I0);put(ws,r,5,n,font=G);name(k,r,4);r+=1
r+=1;sec(ws,r,'S. Version 1.0 of this workbook, kept so the change can be followed (GWh, 2024). Not used in any calculation',12);r+=1
head(ws,r,['Item','','','Before factor','After factor']);r+=1;A['v10']=r
for l,a,b in(('Benchmarked (M)',5091.6476,5091.6476),('Modelled (C and U)',2963.4540,3252.2841),('In-flat use billed as homes, with master-metered',-1241.5474,-1241.5474),('Water and utility plants',0,200),('Commercial schedules billed, without MMA',7302.3843,7302.3843)):
    put(ws,r,1,l);put(ws,r,4,a,D1);put(ws,r,5,b,D1);r+=1
r+=1;sec(ws,r,'T. Path B: local property records by use and size, no benchmarking used. Sources S2, S3. What any community with an assessor file has',12);r+=1
head(ws,r,['Building use','Size band (sq ft)','Properties','','Floor area (sq ft)']);r+=1;r0=r
for q in sorted(PB['assessor'],key=lambda x:(USES.index(x['use']),BANDS.index(x['band']))):
    put(ws,r,1,q['use']);put(ws,r,2,q['band']);put(ws,r,3,q['n'],I0);put(ws,r,5,q['A'],I0);r+=1
AP=(r0,r-1);r+=1
sec(ws,r,'U. Path B: electricity sales by class, DC (kWh). Source S14, EIA-861M, twelve months summed (2025 preliminary). Not second-checked',12);r+=1
head(ws,r,['EIA class','What it holds in DC','',2022,2023,2024,2025,2018]);EY=r;r+=1
for i,(k,n) in enumerate((('Residential','Schedule R and, by its size, most of the master-metered apartment schedule'),('Commercial','Commercial schedules, street lighting and small non-building schedules'),('Industrial','One customer. Its size fits the wastewater plant, so plants stay out of the commercial class'),('Transportation','Metro traction'),('All classes',''))):
    put(ws,r,1,k);put(ws,r,2,n)
    for j,y in enumerate((2022,2023,2024,2025,2018)):put(ws,r,4+j,PB['eia861m'][str(y)][i],I0)
    A['e8_'+k]=r;r+=1
put(ws,r,1,'Commercial, annual form EIA-861, Pepco bundled plus delivery (S15)');put(ws,r,6,PB['eia861_utility']['com'],I0);A['e8ann']=f'Inputs!$F${r}';r+=2
sec(ws,r,'V. Path B: degree days, base 65 F, NOAA station USW00013743 (Washington National). Source S16. Mean of daily high and low',12);r+=1
head(ws,r,['Measure','','',2018,2022,2023,2024,'2024 against 2018','Weather files behind the DC models, area-weighted, 2018','Washington National weather file, 2018']);r+=1
for i,(k,l) in enumerate((('hdd','Heating degree days'),('cdd','Cooling degree days'))):
    put(ws,r,1,l)
    for j,y in enumerate(('2018','2022','2023','2024')):put(ws,r,4+j,PB['dd'][y][i],I0)
    put(ws,r,8,f'=G{r}/D{r}-1','+0.0%;-0.0%');put(ws,r,9,PB['simdd'][k],I0);put(ws,r,10,PB['simdd']['dc_'+k],I0);A[k]=r;r+=1
r+=1;sm=PB['sample'];sec(ws,r,'W. Path B: the library sample for DC. Source S6',12);r+=1
for k,l,v,n,m in(('n','ComStock models (different simulations)',sm['models'],f"{sm['rows']:,} rows: a model is reused for similar buildings. {sm['count']:,.0f} real buildings stand behind them",I0),('A','ComStock weighted floor area (sq ft)',sm['A'],'Whole of DC: state DC and county G1100010 are the same place. The file also carries 5 census PUMAs and tracts, but those reuse the same models',I0),('wx','Share of floor area simulated on the Washington National weather file',sm['dcwx'],f"{sm['dcwx_models']} models. The rest uses {sm['files']-1} other files, Virginia to Georgia (methods/M4 Check, problem 2)",P),('dist','Share of floor area on district heat',sm['dist'],'Synthesis check RT2: about 20%',P),('gas','Share of floor area heated by gas, oil or propane',sm['gas'],'Used for uses the library does not model',P),('dc','Share of ComStock office floor area modelled with a data center',sm['dc'],'',P),('big','Large offices, share of ComStock floor area',sm['big'],'',P),('rn','ResStock homes in buildings of 5+ units',sm['res_n'],'ResStock gives use inside homes only, not halls or shared plant',I0),('rA','ResStock weighted floor area of those homes (sq ft)',sm['res_A'],'Home floor area, not gross building area',I0)):
    put(ws,r,1,l);put(ws,r,4,v,m);put(ws,r,5,n,font=G);name('sm_'+k,r,4);r+=1
r+=1;sec(ws,r,'X. Hospitals and colleges, measured, against the survey row that fits (site energy). Source S1, S7. Groups of five records or more. Provenance M',12);r+=1
head(ws,r,['Group','CBECS row that fits','','Records','Floor area (sq ft)','Electricity (kWh/sq ft)','Gas (therms/sq ft)','Site intensity, area-weighted (kBtu/sq ft)','Site intensity, median record (kBtu/sq ft)','CBECS electricity, mean (kWh/sq ft)','CBECS all fuels, mean (kBtu/sq ft)']);r+=1;A['dg']=r
for q in PB['diag']:
    z=PB['cbecs_inout'][q['cbecs']]
    for c,v,m in((1,q['group'],None),(2,q['cbecs'],None),(4,q['n'],I0),(5,q['A'],I0),(6,q['k'],D1),(7,q['g'],D3),(8,q['eui'],D1),(9,q['med'],D1),(10,z['k'],D1),(11,z['eui'],D1)):put(ws,r,c,v,m)
    r+=1
for k in('Hospital','Outpatient'):
    q=PB['comstock_health'][k];put(ws,r,1,f'ComStock {k.lower()} models, DC');put(ws,r,4,q['models'],I0);put(ws,r,6,q['k'],D1);put(ws,r,7,q['g'],D3);put(ws,r,8,q['eui'],D1);r+=1
r+=1;sec(ws,r,'Y. Resampling test of the Path B scoring: electricity, average segment error. Computed in 5_pathB.py: 1,000 redraws of the benchmarked buildings and of the library models',12);r+=1
head(ws,r,['Method','Group','','Error','95% low','95% high','Share of redraws in which it beats the survey','Share in which it beats the citywide average']);r+=1;A['bo']=r;bo=PB['boot']
for g,gl in(('modelled|','Types ComStock models'),('all|','All measured segments')):
    for k,l,w1,w2 in(('B','ComStock path, uncalibrated','B<C','B<avg'),('Bcal','ComStock path, calibrated','Bcal<Ccal','Bcal<avg'),('C','National survey, uncalibrated',None,None),('Ccal','National survey, calibrated',None,None),('avg','One citywide average',None,None)):
        put(ws,r,1,l);put(ws,r,2,gl);put(ws,r,4,bo['point'][g+k],P);put(ws,r,5,bo['low'][g+k],P);put(ws,r,6,bo['high'][g+k],P)
        if w1:put(ws,r,7,bo['win'][g+w1],P);put(ws,r,8,bo['win'][g+w2],P)
        r+=1
put(ws,r,1,'Uncalibrated is compared with uncalibrated, calibrated with calibrated. The citywide average is calibrated by definition.',font=G)
r+=2
YUSE=[u for u in USES if u in('Office','K-12 school','Hospital and health','Hotel','Retail','Warehouse')];YUSE+=[u for u in USES if u not in YUSE and any(q['use']==u for q in PB['years'])];yv={(q['use'],q['year']):q for q in PB['years']}
sec(ws,r,'Z. Benchmarked buildings of 50,000 sq ft and over, by reporting year, 2018 to 2024. Source S1, same screens as block D. Zero = fewer than five records. 2025 energy records were not opened. Provenance M',12);r+=1
for k,l,m in(('n','Records',I0),('A','Floor area (sq ft)',I0),('kwh','Grid electricity (kWh)',I0),('th','Gas (therms)',I0)):
    head(ws,r,[l,'','']+[int(y) for y in ys]);ws.row_dimensions[r].height=20;r+=1;A['y'+k[0]]=r
    for u in YUSE:
        put(ws,r,1,u)
        for j,y in enumerate(ys):put(ws,r,4+j,yv[(u,int(y))][k] if (u,int(y)) in yv else 0,m)
        r+=1
q=PB['same_offices']
for k,l,v in(('so_n','Offices with usable records in both 2018 and 2024 and floor area within 5%',q['n']),('so_18','Their electricity, 2018 (kWh)',q['k18']),('so_24','Their electricity, 2024 (kWh)',q['k24'])):put(ws,r,1,l);put(ws,r,4,v,I0);name(k,r,4);r+=1
r+=1;sec(ws,r,'AA. ComStock shops under 10,000 sq ft, DC. Source S6, weighted sums over models. Already inside the library segments',14);r+=1
head(ws,r,['Type','','','Models','Floor area (sq ft)','Of which heated by gas, oil or propane (sq ft)','Electricity (kWh)','Gas (therms)','Electricity where gas-heated (kWh)','Gas where gas-heated (therms)','Electric heating (kWh)','Cooling (kWh)','Gas heating (therms)','District heat (kBtu)']);r+=1;A['sr']=r
for q in PB['small_retail']:
    put(ws,r,1,q['type'])
    for c,k in enumerate(('models','A','AG','kwh','th','kwhG','thG','e_heat','e_cool','g_heat','dist'),4):put(ws,r,c,q[k],I0)
    r+=1
r+=1;sec(ws,r,'AB. ResStock, all DC homes. Source S6, 2018 weather. For the national route to electricity billed in flats',12);r+=1;q=PB['res_all']
for k,l,v in(('ra_h','Homes in the library (weighted)',q['homes']),('ra_kwh','Their electricity (kWh)',q['kwh']),('ra_h5','Of which flats in buildings of 5+ units',q['homes5']),('ra_k5','Their electricity (kWh)',q['kwh5']),('ra_dw','DC homes, Census estimate, 2024 (from S1)',X1['dw'])):put(ws,r,1,l);put(ws,r,4,v,I0);name(k,r,4);r+=1
ws.freeze_panes='A4'
INR=lambda c,rg:f"Inputs!${c}${rg[0]}:${c}${rg[1]}"
# ======================= ASSUMPTIONS
ws=S['Assumptions'];title(ws,'Assumptions: every judgment in one place','Yellow cells are for you to change. Orange cells are placeholders that need data. J = judgment; E = estimated from data.');widths(ws,[52,18,12,12,10,80])
r=4;head(ws,r,['Assumption','Value','Low','High','Label','Basis']);r+=1
def asm(k,l,v,lo,hi,lab,basis,fmt=None,ph=False):
    global r
    put(ws,r,1,l,wrap=True);put(ws,r,2,v,fmt,fill=PH if ph else INP);put(ws,r,3,lo,fmt);put(ws,r,4,hi,fmt);put(ws,r,5,lab);put(ws,r,6,basis,wrap=True);A[k]=f'Assumptions!$B${r}';r+=1
asm('path','PATH SWITCH. A = local measured data (benchmarking). B = national library (ComStock, ResStock, survey)','A','A','B','J','Drives Results, Combine and the active rows of Checks. Type A or B. A is the default for DC, where measured data exists')
dv=DataValidation(type='list',formula1='"A,B"',allow_blank=False);ws.add_data_validation(dv);dv.add(A['path'].split('!')[1].replace('$',''))
asm('yr','Control year for billed sales (2022-2025)',2024,2022,2025,'J','Same year as the measured layer. Set to 2025 to compare with the 10.2 TWh control total; measured energy stays 2024')
asm('on','Apply the calibration factor to modelled energy (1 = yes, 0 = no)',1,0,1,'J','Measured buildings are never scaled (specification 2.3)')
asm('fmin','Lowest calibration factor allowed',0.5,None,None,'J','Specification 5.3(3)',D2);asm('fmax','Highest calibration factor allowed',2.0,None,None,'J','Specification 5.3(3)',D2)
put(ws,r,1,'Taken from workbook S1 (grey): change both together, or the factor breaks',font=B);r+=1
asm('nfl','Individually metered flats in buildings of 5+ units (count, 2024)',X1['n5'],None,None,'S1','Census survey share x housing estimate, less master-metered flats. This workbook\'s own count from floor area is higher (Calibration) and is not used for the total',I0);ws.cell(r-1,2).fill=OTH
asm('flat','Electricity billed to each of them (kWh per flat per year, 2024)',X1['k5'],None,None,'S1','Schedule R billed sales split between houses and flats by S1',I0);ws.cell(r-1,2).fill=OTH
asm('cen5','All flats in buildings of 5+ units, Census (count, 2024)',X1['c5'],None,None,'S1','For the check on flat counts',I0);ws.cell(r-1,2).fill=OTH
asm('flatown','Cross-check only: use per flat on this workbook\'s own flat count (kWh per flat per year)',4662,3500,6000,'J','Billed use per master-metered flat in 2024 (S4: 242.1 GWh over 51,932 flats). Low and high set the range of the overlap line. Counting too many flats at too little use nearly cancels, so never change one alone',I0)
asm('fed','Federal buildings, electricity (kWh/sq ft)',f"=Inputs!$F${A['fedrow']}",f"=Inputs!$G${A['fedrow']}",f"=Inputs!$H${A['fedrow']}",'U','National survey, "Federal" row (CBECS 2018, C14): mean, lower and upper quartile. No federal building in DC reports energy. Version 1.0 used the office regression, 12.2 after its factor',D1)
asm('sbias','Small buildings (under 25,000 sq ft and other untested): bias of the rule used',f"={A['mid']}",f"={A['midlo']}",f"={A['midhi']}",'E','Trial on Inputs, block Q. Used only for the low and high on Results; the estimate itself is not corrected, because 61 of the 89 test buildings are District-owned','+0%;-0%')
asm('plants','Gas burned at three federal plants (therms, 2023)',f"={A['plG']}*1E6",None,None,'M','Inputs, block O. Not billed to any building in the stock',I0)
asm('infra','Water, wastewater and utility plants on commercial schedules (kWh)',200e6,180e6,220e6,'E','Benchmarking records of fewer than five plants, 2018-2023 (197-212 GWh), rounded and shown as one figure. The largest plant has no 2024 record, so 2023 is carried forward',I0)
asm('metro','Metro stations, offices and yards on commercial schedules, beyond the assessor floor area (kWh)',0,0,100e6,'J','NEEDS DATA. Metro traction has its own schedule and is excluded; station use on commercial schedules is not public. The high value is a placeholder, not an estimate',I0,True)
asm('gascom','Share of apartment-building gas billed as commercial',0,0,1,'J','EIA-176 instructions (S12) list master-metered apartments and individually metered multi-family dwellings as Residential, so 0. NEEDS CONFIRMATION from Washington Gas: how it files mixed-use buildings. Set the matching switch in S1 as well',P,True)
asm('fdh','Federal floor area on district steam',0.6,0.3,0.8,'J',"NEEDS DATA from GSA and the Architect of the Capitol. Set so that steam-heated area is near ComStock's 20% of DC commercial floor area (see Calibration)",P,True)
asm('fdk','District heat per steam-heated federal sq ft (kBtu/sq ft)',35,round(R['comstock_district']['kbtu_sf'],1),60.6,'J','NEEDS DATA. Value: the GSA and Capitol plants burned about 3.3 trillion Btu in 2023; at 80% efficiency, less the power they made and steam already measured, about 2 trillion is left for 56 million sq ft. Low: ComStock. High: the 12 benchmarked steam buildings, mostly hospitals',D1,True)
asm('gc','Scale modelled gas to billed gas (1 = yes, 0 = no)',0,0,1,'J','Specification 5.3(6): do not scale commercial gas; report the rest as unexplained')
r+=1;sec(ws,r,'Path B: national library',6);r+=1
asm('bvar','Floor area used by Path B: 1 = local property records, 2 = ComStock and ResStock floor area',1,1,2,'J','Use 2 only where the assessor file is unusable. ComStock has no floor area for colleges, worship or public assembly, and puts government space in offices')
asm('bon','Scale Path B building types to commercial-class sales (1 = yes, 0 = no)',0,0,1,'J','Off by default since version 1.3. One factor spreads the shortfall of apartments, colleges and federal buildings over types that did not have it. Types are reported unscaled and the gap to sales is one "not placed" line. The city total still equals sales')
asm('bgas','Calibrate Path B gas to commercial gas sales (1 = yes, 0 = no)',0,0,1,'J','Off, as in Path A and specification 5.3(6). In DC the gas factor is about 2 and makes the modelled building types much worse (PathB_Score)')
asm('bpl','Take large federal and campus plants out of commercial gas first (1 = yes, 0 = no)',1,0,1,'J','EPA greenhouse gas reporting lists large gas users in every US community (Inputs, block O)')
asm('bwx','Adjust library heating and cooling from 2018 to 2024 degree days (1 = yes, 0 = no)',0,0,1,'J','Off by default: the effect is shown on PathB_Score. Applies to ComStock and ResStock end uses only')
asm('bsc','Was Path B scored against measured data in this community? (1 = yes, 0 = no)',1,0,1,'J','1 for DC. Set to 0 anywhere else: every Path B flag then turns U')
asm('bn2g','Apartments: floor area inside homes as a share of gross building area',0.75,0.70,0.85,'J','ResStock use is per sq ft inside the home; property records give gross area. 0.75 on 347 DC condominium buildings; S1 uses the same figure',P)
asm('bcak','Apartments: common-area electricity (kWh per flat per year)',600,300,1500,'J','Hallways, lifts, laundries: ResStock leaves them out. The assumption in methods/M1; no measured DC figure',I0)
asm('bgsf','Apartments: gross sq ft per flat',f"={A['mf_ua']}/{A['mf_uk']}",900,1300,'E','Benchmarked DC buildings with a believable unit count (Inputs, block J). Elsewhere: ResStock floor area per flat, divided by the share above',I0)
asm('bstr','Shops under 10,000 sq ft: share taken as strip malls',0,0,0.84,'J','0 = separate street shops. ComStock\'s own mix at this size in DC is 84% strip malls, which hold restaurants and use twice as much. Set it to what the property records show',P)
asm('bmg','Margin on the DC errors when carried to another community (power)',1.5,1,2,'J','1.5 turns a miss of 1.20 times into 1.31 times, before rounding up. One city is one test. No research figure exists for how the error varies between cities. Used on PathB_Bands; S1 uses the same value',D2)
asm('bmn','Smallest error band to attach to any Path B electricity figure',0.15,0.1,0.25,'J','So that a lucky match in DC is not passed on as precision',P)
r+=1;sec(ws,r,'Path B: building use to library type. Set before scoring; not tuned to DC results',6);r+=1
head(ws,r,['Building use (local property records)','Source','Library type','','Direct match? (1/0)','Basis and what does not map']);r+=1;MP0=r
MAPB={'Office':('Library','Office',1,'ComStock small, medium and large office'),'Multifamily':('Library','Multifamily',1,'ResStock, buildings of 5+ units: use inside homes only. ComStock has no apartments. Units in the building set the size band (5-9, 10-19, 20-49, 50+)'),'K-12 school':('Library','K-12 school',1,'ComStock primary and secondary school. Day care sits here in the measured data'),'College/university':('Survey','',0,'ComStock has no colleges. CBECS "Education", which is mostly schools'),'Hospital and health':('Library','Hospital and health',1,'ComStock hospital and outpatient'),'Hotel':('Library','Hotel',1,'ComStock small and large hotel'),'Retail':('Library','Retail',1,'ComStock standalone retail, strip mall and grocery. Ground-floor shops in mixed-use buildings are inside other uses'),'Food service':('Library','Food service',1,'ComStock full and quick service restaurant. Restaurants inside other buildings are not separate'),'Worship':('Survey','',0,'ComStock has no worship. CBECS "Religious worship"'),'Warehouse':('Library','Warehouse',1,'ComStock warehouse. Self-storage and light industry are in here too'),'District government':('Survey','',0,'City-owned police, fire, recreation, libraries, offices. CBECS "Public order and safety"'),'Federal':('Library','Office',0,'By owner, not use. Taken as offices. Museums, laboratories and military sites do not fit'),'Other and mixed use':('Survey','',0,'Theaters, clubs, museums, mixed use. CBECS "Public assembly"')}
for k in USES:
    a,b,c_,n=MAPB[k];put(ws,r,1,k);put(ws,r,2,a,fill=INP);put(ws,r,3,b or None,fill=INP);put(ws,r,5,c_,fill=INP);put(ws,r,6,n,wrap=True);r+=1
MP=(MP0,r-1);put(ws,r,1,'Left out of both paths: parking garages and vacant or house codes (Inputs, block I). Source: Library or Survey. Library type must be a use that has rows on PathB_Library.',font=G);r+=1
r+=1;sec(ws,r,'Which intensity each use takes',6);r+=1
head(ws,r,['Building use','Regression line used','Fitted? (Y/N)','Measured type for the average','','Basis']);r+=1;PX0=r
for k in USES:
    fit='N' if k in('Food service',) else 'Y';px='Office' if k=='Federal' else ('Pooled' if k=='Food service' else k)
    put(ws,r,1,k);put(ws,r,2,px,fill=INP);put(ws,r,3,fit,fill=INP);put(ws,r,4,px if k!='Food service' else 'None');put(ws,r,6,{'Federal':'No federal building reports. Electricity comes from the national survey (above), not from this line. Gas still borrows the office line; all federal energy is U','Food service':'Only 3 usable records. Mean of library and national survey used instead'}.get(k,f"{R['fit_n'].get(k,0)} usable 2024 records of 10,000+ sq ft"));r+=1
PX=(PX0,r-1)
put(ws,r,1,'Rule (specification 2.2): at 25,000 sq ft and over use the regression; below 25,000 use the middle value of regression, measured type average, and library (or national survey where the library has no such type). Federal electricity: national survey at every size.',font=G);r+=2
for key,co,st,lab in(('e',R['coef_e'],R['stat_e'],'Electricity: ln(kWh/sq ft)'),('g',R['coef_g'],R['stat_g'],'Gas in buildings with gas heat: ln(therms/sq ft)')):
    sec(ws,r,f'Size regression, {lab} = intercept + use + (size + use x size)(ln area - 11) + vintage (year - 1960)/40'+(' + gas heat' if key=='e' else ''),6);r+=1
    for k,l in(('intercept','Intercept'),('lnA','Size, all uses'),('vintage','Vintage'))+((('gasheat','Gas or oil heat seen'),) if key=='e' else ()):
        put(ws,r,1,l);put(ws,r,2,co[k],D4,fill=INP);put(ws,r,5,'E');A[f'{key}_{k}']=f'Assumptions!$B${r}';r+=1
    head(ws,r,['Use','Use term','Use x size','Correction to recover measured energy','Label','']);r+=1;a0=r
    for k in USES+['Pooled']:
        if k in co:
            put(ws,r,1,k);put(ws,r,2,co[k]['use'],D4,fill=INP);put(ws,r,3,co[k]['slope'],D4,fill=INP);put(ws,r,4,co[k]['smear'],D4,fill=INP);put(ws,r,5,'E');r+=1
    A[key+'_rg']=(a0,r-1)
    put(ws,r,1,f"Fit (ridge, penalty {st['alpha']:.1f}): {st['n']:,} usable 2024 records of 10,000+ sq ft. R2 on ln intensity {st['r2_log']:.2f} in sample, {st['r2_log_cv']:.2f} held out. Median single-building miss, held out: {st['median_abs_err_cv']:.0%}. Bias in the total, held out: {st['total_bias_cv']:+.1%}.",font=G);r+=1
    a,c=st['size_25-50k'],st['size_10-25k'];put(ws,r,1,f"Size trial, trained on 50,000+ sq ft: 25,000-50,000 bias {a['reg_bias']:+.0%} (type average {a['type_bias']:+.0%}, {a['n']} records); 10,000-25,000 bias {c['reg_bias']:+.0%} (type average {c['type_bias']:+.0%}, {c['n']} records, mostly District-owned).",font=G);A[key+'_b1']=a['reg_bias'];A[key+'_b2']=c['reg_bias'];r+=2
put(ws,r,1,'This is a trial on 2024 records already seen, not a pass of gate G2. The gate is scored once on 2025 records, which this workbook did not open.',font=B);r+=2
sec(ws,r,'Trial results used on Checks',6);r+=1
for k,l,v in(('g2e','Electricity bias, 25,000-50,000 sq ft',R['stat_e']['size_25-50k']['reg_bias']),('g2g','Gas bias, 25,000-50,000 sq ft',R['stat_g']['size_25-50k']['reg_bias']),('g2s','Electricity bias of the regression alone, 10,000-25,000 sq ft (not the rule used; see Inputs, block Q)',R['stat_e']['size_10-25k']['reg_bias'])):
    put(ws,r,1,l);put(ws,r,2,v,P);A[k]=f'Assumptions!$B${r}';r+=1
ws.freeze_panes='A5'
AR=lambda c,rg:f"Assumptions!${c}${rg[0]}:${c}${rg[1]}"
# ======================= 1_MEASURED
ws=S['Step1_Measured'];title(ws,'Step 1. Measured layer: benchmarked buildings','Provenance M throughout. Year 2024, with 2023 or 2022 records where 2024 failed the screen. Site energy.');widths(ws,[24,18,24,10,16,17,15,17,12,12,12,12,12,12,12])
r=4;head(ws,r,['Building use','Size band (sq ft)','Main heating fuel','Records','Floor area (sq ft)','Grid electricity (kWh)','Gas (therms)','Other energy (kBtu)','Electricity (kWh/sq ft)','Gas (therms/sq ft)','Site intensity, area-weighted (kBtu/sq ft)','Lower quartile (kBtu/sq ft)','Median (kBtu/sq ft)','Upper quartile (kBtu/sq ft)','Flag']);r+=1;m0=r
for i in range(MS[0],MS[1]+1):
    for c in range(1,9):put(ws,r,c,f'=Inputs!{CL(c)}{i}',I0 if c>3 else None)
    put(ws,r,9,f'=F{r}/E{r}',D1);put(ws,r,10,f'=G{r}/E{r}',D3);put(ws,r,11,f'=(F{r}*{A["kb"]}+G{r}*{A["kt"]}+H{r})/E{r}',D1)
    for c,s in((12,'I'),(13,'J'),(14,'K')):put(ws,r,c,f'=Inputs!{s}{i}',D1)
    put(ws,r,15,'M');r+=1
M1=(m0,r-1);put(ws,r,1,'Total',font=B)
for c in range(4,9):put(ws,r,c,f'=SUM({CL(c)}{m0}:{CL(c)}{r-1})',I0,B)
put(ws,r,9,f'=F{r}/E{r}',D1,B);put(ws,r,10,f'=G{r}/E{r}',D3,B);put(ws,r,11,f'=(F{r}*{A["kb"]}+G{r}*{A["kt"]}+H{r})/E{r}',D1,B);A['m1t']=r;r+=2
MR=lambda c:f"'Step1_Measured'!${c}${M1[0]}:${c}${M1[1]}"
sec(ws,r,'By use (feeds the type averages in step 3)',15);r+=1
head(ws,r,['Building use','','','Records','Floor area (sq ft)','Grid electricity (kWh)','Gas (therms)','Other energy (kBtu)','Electricity (kWh/sq ft)','Gas (therms/sq ft)','Site intensity, area-weighted (kBtu/sq ft)','Share of floor area with gas or oil heat','Gas where heat seen (therms/sq ft)','Share on large-building average only','']);ws.cell(r,14).value='Share of electricity in 50,000+ sq ft';r+=1;b0=r
for k in USES:
    if k not in R['use_heat']:continue
    put(ws,r,1,k)
    for c in range(4,9):put(ws,r,c,f'=SUMIFS({CL(c)}${M1[0]}:{CL(c)}${M1[1]},$A${M1[0]}:$A${M1[1]},$A{r})',I0)
    put(ws,r,9,f'=F{r}/E{r}',D1);put(ws,r,10,f'=G{r}/E{r}',D3);put(ws,r,11,f'=(F{r}*{A["kb"]}+G{r}*{A["kt"]}+H{r})/E{r}',D1)
    ix=lambda c:f"INDEX({INR(c,UH)},MATCH($A{r},{INR('A',UH)},0))"
    put(ws,r,12,f'={ix("E")}/{ix("D")}',P);put(ws,r,13,f'={ix("F")}/{ix("E")}',D3);put(ws,r,14,f'=SUMIFS(F${M1[0]}:F${M1[1]},$A${M1[0]}:$A${M1[1]},$A{r},$B${M1[0]}:$B${M1[1]},"{BANDS[3]}")/F{r}',P);r+=1
BU=(b0,r-1);ws.freeze_panes='D5'
BUI=lambda c,k:f"INDEX('Step1_Measured'!${c}${BU[0]}:${c}${BU[1]},MATCH({k},'Step1_Measured'!$A${BU[0]}:$A${BU[1]},0))"
r+=1;put(ws,r,1,'District heat',font=B);put(ws,r,4,f'={A["dh_dn"]}',I0);put(ws,r,5,f'={A["dh_da"]}',I0);put(ws,r,8,f'={A["dh_dk"]}',I0);put(ws,r,11,f'=H{r}/E{r}',D1);put(ws,r,12,'kBtu of district heat per sq ft, 12 buildings, mostly hospital area. Too few to split by use.',font=G);A['dhr']=r
# ======================= 2_WHOLE_STOCK
ws=S['Step2_Whole_stock'];title(ws,'Step 2. Whole stock: floor area and how much of it is measured','Measured area is as reported to DOEE; unmeasured area is the assessor'+chr(39)+'s. Year: 2024 reports; assessor records downloaded 28 December 2026.');widths(ws,[24,18,12,14,17,17,17,12,17,12])
r=4;head(ws,r,['Building use','Size band (sq ft)','Benchmarked records','Unmeasured properties','Benchmarked floor area (sq ft)','Unmeasured floor area (sq ft)','Total floor area (sq ft)','Coverage (benchmarked share)','Of unmeasured: area imputed from assessed value (sq ft)','Flag, unmeasured area']);r+=1;w0=r
keys=[(u,b) for u in USES for b in BANDS if any(s['use']==u and s['band']==b and s['n']>0 for s in R['seg']) or any(q['use']==u and q['band']==b for q in R['unm'])]
for u,b in keys:
    put(ws,r,1,u);put(ws,r,2,b);k=f',{{}},$A{r},{{}},$B{r})'
    mf=lambda c:f"=SUMIFS({MR(c)},{MR('A')},$A{r},{MR('B')},$B{r})";uf=lambda c:f"=SUMIFS({INR(c,UM)},{INR('A',UM)},$A{r},{INR('B',UM)},$B{r})"
    put(ws,r,3,mf('D'),I0);put(ws,r,4,uf('C'),I0);put(ws,r,5,mf('E'),I0);put(ws,r,6,uf('E'),I0);put(ws,r,7,f'=E{r}+F{r}',I0);put(ws,r,8,f'=E{r}/G{r}',P);put(ws,r,9,uf('H'),I0);put(ws,r,10,f'=IF(F{r}=0,"none",IF(I{r}/F{r}>0.25,"U","assessor"))');r+=1
W2=(w0,r-1);put(ws,r,1,'Total',font=B)
for c in(3,4,5,6,7,9):put(ws,r,c,f'=SUM({CL(c)}{w0}:{CL(c)}{r-1})',I0,B)
put(ws,r,8,f'=E{r}/G{r}',P,B);A['w2t']=r;r+=2
for lab,items,col in(('By use',USES,'A'),('By size band',BANDS,'B')):
    sec(ws,r,lab,10);r+=1
    for k in items:
        put(ws,r,1,k)
        for c in(3,4,5,6,7,9):put(ws,r,c,f'=SUMIFS({CL(c)}${w0}:{CL(c)}${W2[1]},${col}${w0}:${col}${W2[1]},$A{r})',I0)
        put(ws,r,8,f'=E{r}/G{r}',P);r+=1
    r+=1
sec(ws,r,'Bridge from the assessor to the unmeasured layer',10);r+=1
for l,f in(('All assessor floor area in scope',f"={A['br_at']}"),('Less: covered by a benchmarked record',f"=-{A['br_ac']}"),('Plus: small measured cells moved here',f"={A['br_sm']}")):put(ws,r,1,l);put(ws,r,6,f,I0);r+=1
put(ws,r,1,'Unmeasured floor area by the bridge',font=B);put(ws,r,6,f'=SUM(F{r-3}:F{r-1})',I0,B);A['brt']=f"'Step2_Whole_stock'!$F${r}";r+=1
put(ws,r,1,'Benchmarked area as reported, against the assessor area of the same properties');put(ws,r,6,f"=E{A['w2t']}/{A['br_ac']}",D2);r+=2
put(ws,r,1,'Federal buildings: assessor records cover the floor area. No federal-owned building reports energy, so all federal energy is modelled and flagged U. GSA-leased space is inside private offices.',font=G);r+=1
put(ws,r,1,'Two open stadiums, wastewater and water plants, garages and houses are outside this floor area.',font=G);ws.freeze_panes='C5'
# ======================= 3_UNMEASURED
def alt(k,c):return f"Assumptions!${c}${A[k].split('$')[-1]}"
ws=S['Step3_Unmeasured'];title(ws,'Step 3. Unmeasured buildings: regression, with the type average beside it','C = regression in a tested size band (25,000 sq ft and over, a use that reports). U = untested: under 25,000 sq ft, federal, or food service. Federal electricity is the national survey figure. Before calibration.');widths(ws,[24,18,11,16,11,11,13]+[13]*22)
r=4;hd=['Building use','Size band (sq ft)','Properties','Floor area (sq ft)','Mean ln(area) - 11','Vintage term','Regression line','Share on district steam','Share with gas or oil heat','Regression, gas-heated (kWh/sq ft)','Regression, not gas-heated (kWh/sq ft)','Regression, blended (kWh/sq ft)','Measured type average (kWh/sq ft)','Library or survey (kWh/sq ft)','Electricity used (kWh/sq ft)','How chosen','Flag','Electricity (kWh)','Low (kWh)','High (kWh)','Of which gas-heated part (kWh)','Gas regression (therms/heated sq ft)','Gas type average (therms/heated sq ft)','Gas library or survey (therms/heated sq ft)','Gas used (therms/heated sq ft)','Gas (therms)','District heat (kBtu)','Alternative: type average only (kWh)','Regression minus type average'];head(ws,r,hd);ws.row_dimensions[r].height=64;r+=1;u0=r
eL=lambda c,k:f"INDEX({AR(c,A['e_rg'])},MATCH({k},{AR('A',A['e_rg'])},0))";gL=lambda c,k:f"INDEX({AR(c,A['g_rg'])},MATCH({k},{AR('A',A['g_rg'])},0))"
px=lambda c:f"INDEX({AR(c,PX)},MATCH($A{r},{AR('A',PX)},0))";lb=lambda c:f"INDEX({INR(c,LB)},MATCH($A{r},{INR('A',LB)},0))"
for i in range(UM[0],UM[1]+1):
    for c,s in((1,'A'),(2,'B'),(3,'C'),(4,'E'),(5,'F'),(6,'G')):put(ws,r,c,f'=Inputs!{s}{i}',I0 if c in(3,4) else D2 if c>4 else None)
    put(ws,r,7,f'={px("B")}')
    put(ws,r,8,f'=IF(A{r}="Federal",{A["fdh"]},0)',P)
    put(ws,r,9,f'=IF({px("C")}="N",1,(1-H{r})*{BUI("L",f"$G{r}")})',P)
    pre=f'{A["e_intercept"]}+{eL("B",f"$G{r}")}+({A["e_lnA"]}+{eL("C",f"$G{r}")})*E{r}+{A["e_vintage"]}*F{r}'
    put(ws,r,10,f'=IF({px("C")}="N","",EXP({pre}+{A["e_gasheat"]})*{eL("D",f"$G{r}")})',D1);put(ws,r,11,f'=IF({px("C")}="N","",EXP({pre})*{eL("D",f"$G{r}")})',D1)
    put(ws,r,12,f'=IF({px("C")}="N","",I{r}*J{r}+(1-I{r})*K{r})',D1)
    put(ws,r,13,f'=IF({px("C")}="N","",{BUI("I",f"$G{r}")})',D1)
    put(ws,r,14,f'=IF({lb("D")}>0,{lb("D")},{lb("F")})',D1)
    big=f'OR(B{r}="{BANDS[2]}",B{r}="{BANDS[3]}")'
    put(ws,r,15,f'=IF(A{r}="Federal",{A["fed"]},IF({px("C")}="N",AVERAGE(N{r},{lb("F")}),IF({big},L{r},MEDIAN(L{r},M{r},N{r}))))',D1)
    put(ws,r,16,f'=IF(A{r}="Federal","national survey",IF({px("C")}="N","library and survey mean",IF({big},"regression","middle of three")))')
    put(ws,r,17,f'=IF(AND({big},{px("C")}="Y",A{r}<>"Federal"),"C","U")')
    put(ws,r,18,f'=D{r}*O{r}',I0);put(ws,r,19,f'=D{r}*IF(A{r}="Federal",{alt("fed","C")},IF({px("C")}="N",MIN(N{r},{lb("F")}),MIN(L{r},M{r},N{r})))',I0);put(ws,r,20,f'=D{r}*IF(A{r}="Federal",{alt("fed","D")},IF({px("C")}="N",MAX(N{r},{lb("F")}),MAX(L{r},M{r},N{r})))',I0)
    put(ws,r,21,f'=IF({px("C")}="N",R{r},R{r}*I{r}*J{r}/L{r})',I0)
    put(ws,r,22,f'=IF({px("C")}="N","",EXP({A["g_intercept"]}+{gL("B",f"$G{r}")}+({A["g_lnA"]}+{gL("C",f"$G{r}")})*E{r}+{A["g_vintage"]}*F{r})*{gL("D",f"$G{r}")})',D3)
    put(ws,r,23,f'=IF({px("C")}="N","",{BUI("M",f"$G{r}")})',D3)
    put(ws,r,24,f'=IF({lb("E")}>0,{lb("E")},{lb("I")}*{A["hc"]}/100000)',D3)
    put(ws,r,25,f'=IF({px("C")}="N",AVERAGE(X{r},{lb("I")}*{A["hc"]}/100000),IF({big},V{r},MEDIAN(V{r},W{r},X{r})))',D3)
    put(ws,r,26,f'=D{r}*(I{r}*Y{r}+(1-I{r})*{A["gnh"]})',I0);put(ws,r,27,f'=D{r}*H{r}*{A["fdk"]}',I0)
    put(ws,r,28,f'=IF(OR(A{r}="Federal",{px("C")}="N"),R{r},D{r}*M{r})',I0);put(ws,r,29,f'=IF({px("C")}="N","",L{r}/M{r}-1)',P);r+=1
U3=(u0,r-1);put(ws,r,1,'Total',font=B)
for c in(3,4,18,19,20,21,26,27,28):put(ws,r,c,f'=SUM({CL(c)}{u0}:{CL(c)}{r-1})',I0,B)
A['u3t']=r;r+=1
for f in'CU':
    put(ws,r,1,f'Flag {f}')
    for c in(3,4,18,19,20,26,27,28):put(ws,r,c,f'=SUMIFS({CL(c)}{u0}:{CL(c)}{U3[1]},Q{u0}:Q{U3[1]},"{f}")',I0)
    A['u3'+f]=r;r+=1
put(ws,r,1,'Low and high take the lowest and highest of the three methods in every row at once. For federal buildings they are the survey quartiles. They bracket the choice of method, not the true error, and floor-area error is not included. Results gives the wider range to quote.',font=G);r+=1
put(ws,r,1,'Library intensities use 2018 weather and national survey intensities are US averages; measured and regression values are 2024 DC.',font=G);ws.freeze_panes='C5'
UR=lambda c:f"'Step3_Unmeasured'!${c}${U3[0]}:${c}${U3[1]}"
# ======================= CALIBRATION
ws=S['Calibration'];title(ws,'Step 5. Calibration to billed sales','Measured buildings are fixed. Only the C and U layers are scaled.');widths(ws,[74,20,20,20,60])
def line(l,f,fmt=I0,note=None,bold=False,key=None):
    global r
    put(ws,r,1,l,font=B if bold else None,wrap=True);put(ws,r,2,f,fmt,B if bold else None)
    if note:put(ws,r,5,note,font=G,wrap=True)
    if key:A[key]=f'Calibration!$B${r}'
    r+=1
Y=f"MATCH({A['yr']},Inputs!$D${YR}:$G${YR},0)"
sg=lambda g:f"SUMPRODUCT((Inputs!$C${SCH[0]}:$C${SCH[1]}=\"{g}\")*INDEX(Inputs!$D${SCH[0]}:$G${SCH[1]},0,{Y}))"
r=4;sec(ws,r,'Electricity: control total (kWh)',5);r+=1
line('Control year',f"={A['yr']}",'0')
line('All billed sales, Pepco DC','='+'+'.join(sg(g) for g in('Residential','Master-metered apartments','Commercial','Not a building')),key='c_all',note='10.2 TWh in 2025')
line('Less: Schedule R, homes and individually metered flats','='+sg('Residential'),key='c_res',note='S1 owns this class total')
line('Less: Metro traction, street lights, signals, telecoms, temporary service','='+sg('Not a building'),key='c_nb',note='Separate schedules, so excluded from both sides')
line('Class total for this workbook: commercial schedules plus master-metered apartments',f"={A['c_all']}-{A['c_res']}-{A['c_nb']}",bold=True,key='c_com')
line('Of which commercial schedules','='+sg('Commercial'),key='c_co0');line('Of which master-metered apartments (Schedule MMA)','='+sg('Master-metered apartments'),key='c_mma',note='Pepco files it as residential. The shared rule counts it here because the meter serves the whole building')
r+=1;sec(ws,r,'Overlap: apartment energy inside this workbook that is billed to residential accounts (counted in S1)',5);r+=1
line('Floor area per flat, benchmarked buildings (sq ft)',f"={A['mf_ua']}/{A['mf_uk']}",I0,key='sfM');line('Floor area per flat, unmeasured buildings (sq ft)',f"={A['mf_na']}/{A['mf_nk']}",I0,key='sfU')
sU=lambda c,k:f"SUMIFS({UR(c)},{UR('A')},\"{k}\")";sM=lambda c,k:f"SUMIFS({MR(c)},{MR('A')},\"{k}\")"
line('Flats, benchmarked buildings (estimate)',f"={sM('E','Multifamily')}/{A['sfM']}",key='flM');line('Flats, unmeasured buildings (estimate)',f"={sU('D','Multifamily')}/{A['sfU']}",key='flU',note='Together well above the Census count, so not used for the total')
line('Electricity billed to residential accounts, all apartment buildings (kWh)',f"={A['nfl']}*{A['flat']}",bold=True,key='iuT',note='S1: individually metered flats x billed use per flat. The one figure used in both workbooks')
line('Low (kWh)',f"=({A['flM']}+{A['flU']})*{alt('flatown','C')}-{A['c_mma']}",key='iuLo',note='This workbook\'s own flats at 3,500 kWh, less master-metered sales');line('High (kWh)',f"=({A['flM']}+{A['flU']})*{alt('flatown','D')}-{A['c_mma']}",key='iuHi',note='The same at 6,000 kWh')
line('Cross-check: this workbook\'s own estimate (kWh)',f"=({A['flM']}+{A['flU']})*{A['flatown']}-{A['c_mma']}",key='iuOwn',note='Own flats x 4,662 kWh, less master-metered sales. Feeds test B on Combine')
line('Of the line used: benchmarked buildings',f"={A['iuT']}*{A['flM']}/({A['flM']}+{A['flU']})",key='iuM',note='Split by floor-area count of flats. The measured whole-building figure is not changed');line('Of the line used: unmeasured buildings',f"={A['iuT']}-{A['iuM']}",key='iuU')
r+=1;sec(ws,r,'Electricity: before calibration (kWh, billed to this workbook\'s class)',5);r+=1
line('Measured, all buildings except apartments (M)',f"='Step1_Measured'!F{A['m1t']}-{sM('F','Multifamily')}",key='mN');line('Measured apartments: master-metered, common-area and central-plant part (M)',f"={sM('F','Multifamily')}-{A['iuM']}",key='mA')
line('Modelled, tested band (C), all buildings except apartments',f"=SUMIFS({UR('R')},{UR('Q')},\"C\")-SUMIFS({UR('R')},{UR('Q')},\"C\",{UR('A')},\"Multifamily\")",key='uC')
line('Modelled, untested (U), federal',f"={sU('R','Federal')}",key='uF')
line('Modelled, untested (U), other',f"=SUMIFS({UR('R')},{UR('Q')},\"U\")-SUMIFS({UR('R')},{UR('Q')},\"U\",{UR('A')},\"Multifamily\")-{A['uF']}",key='uO')
line('Modelled apartments (C and U), whole building',f"={sU('R','Multifamily')}",key='uA')
line('Modelled apartments: master-metered, common-area and central-plant part',f"={A['uA']}-{A['iuU']}",key='uAc')
line('Sum billed to this class, before calibration',f"={A['mN']}+{A['mA']}+{A['uC']}+{A['uF']}+{A['uO']}+{A['uAc']}",bold=True,key='pre')
line('Billed minus modelled, before calibration',f"={A['c_com']}-{A['pre']}",bold=True,key='res0');line('Same, as a share of the control total',f"={A['res0']}/{A['c_com']}",P,key='res0p')
r+=1;sec(ws,r,'Electricity: where the residual goes (kWh)',5);r+=1
line('Water, wastewater and utility plants (not buildings)',f"={A['infra']}",key='rI',note='Assigned from Assumptions');line('Metro stations and yards on commercial schedules',f"={A['metro']}",key='rM',note='Placeholder: needs data')
line('Left for unbenchmarked small buildings, federal and other modelled buildings to absorb',f"={A['res0']}-{A['rI']}-{A['rM']}",key='rL',note='Losses are not an item: billed sales are at the meter')
line('Factor that would close it exactly',f"=({A['c_com']}-{A['mN']}-{A['mA']}-{A['rI']}-{A['rM']}+{A['iuU']})/({A['uC']}+{A['uF']}+{A['uO']}+{A['uA']})",D3,key='fr')
line('Factor applied to C and U electricity',f"=IF({A['on']}=1,MAX({A['fmin']},MIN({A['fmax']},{A['fr']})),1)",D3,bold=True,key='f',note='Limits from Assumptions. It scales whole apartment buildings while the residential-billed part is held fixed, so common areas move by more: see the next line')
line('What the factor does to the common part of modelled apartments',f"=({A['uA']}*{A['f']}-{A['iuU']})/{A['uAc']}",D3,key='fca')
r+=1;sec(ws,r,'Electricity: after calibration (kWh)',5);r+=1
head(ws,r,['Layer','Before','After','Change','']);r+=1;c0=r
def ba(l,a,f,k):
    global r
    put(ws,r,1,l);put(ws,r,2,f'={a}',I0);put(ws,r,3,f,I0);put(ws,r,4,f'=C{r}-B{r}',I0);A[k]=f'Calibration!$C${r}';r+=1
ba('Measured (M): never scaled',f"{A['mN']}+{A['mA']}",f"={A['mN']}+{A['mA']}",'aM');ba('Modelled, tested band (C), not apartments',A['uC'],f"={A['uC']}*{A['f']}",'aC');ba('Modelled, federal (U)',A['uF'],f"={A['uF']}*{A['f']}",'aF');ba('Modelled, other untested (U)',A['uO'],f"={A['uO']}*{A['f']}",'aO');ba('Modelled apartments, common part',A['uAc'],f"={A['uA']}*{A['f']}-{A['iuU']}",'aA');ba('Water, wastewater and utility plants',A['rI'],f"={A['rI']}",'aI');ba('Metro stations and yards',A['rM'],f"={A['rM']}",'aS')
put(ws,r,1,'Sum',font=B);put(ws,r,2,f'=SUM(B{c0}:B{r-1})',I0,B);put(ws,r,3,f'=SUM(C{c0}:C{r-1})',I0,B);A['aT']=f'Calibration!$C${r}';r+=1
put(ws,r,1,'Unexplained residual (billed minus sum)',font=B);put(ws,r,2,f"={A['c_com']}-B{r-1}",I0,B);put(ws,r,3,f"={A['c_com']}-C{r-1}",I0,B);A['aR']=f'Calibration!$C${r}';r+=1
put(ws,r,1,'The match is bookkeeping, not proof: the factor is solved from the control total. Only its distance from 1 says anything.',font=G);r+=2
sec(ws,r,'How the factor moves with the assumptions (each changed alone)',5);r+=1;head(ws,r,['Case','Factor','','','']);r+=1
ff=lambda com=A['c_com'],inf=A['rI'],met=A['rM'],iu=A['iuT'],den=None:f"=({com}-'Step1_Measured'!$F${A['m1t']}-{inf}-{met}+{iu})/({den or A['uC']+'+'+A['uF']+'+'+A['uO']+'+'+A['uA']})"
nf_=f"{A['uC']}+{A['uO']}+{A['uA']}"
Y25=f"SUMPRODUCT((Inputs!$C${SCH[0]}:$C${SCH[1]}=\"Commercial\")*Inputs!$G${SCH[0]}:$G${SCH[1]})+Inputs!$G${A['sch_MMA']}"
A['alt0']=r
for l,f in(('Residential-billed flats at the low value',ff(iu=A['iuLo'])),('Residential-billed flats at the high value',ff(iu=A['iuHi'])),('Residential-billed flats at this workbook\'s own estimate',ff(iu=A['iuOwn'])),('Federal buildings at the survey\'s lower quartile',ff(den=f"{nf_}+{sU('D','Federal')}*{alt('fed','C')}")),('Federal buildings at the survey\'s upper quartile',ff(den=f"{nf_}+{sU('D','Federal')}*{alt('fed','D')}")),('Metro stations at the high placeholder',ff(met=alt('metro','D'))),('All modelled rows at the lowest of the three methods',ff(den=f"'Step3_Unmeasured'!S{A['u3t']}")),('All modelled rows at the highest of the three methods',ff(den=f"'Step3_Unmeasured'!T{A['u3t']}")),('Type averages in place of the regression',ff(den=f"'Step3_Unmeasured'!AB{A['u3t']}")),('2025 sales against 2024 measured energy',ff(com=Y25))):
    put(ws,r,1,l);put(ws,r,2,f,D2);r+=1
A['alt25']=f'Calibration!$B${r-1}';A['alt1']=r-1
put(ws,r,1,'Version 1.0 ran from 0.99 to 1.22 on the in-flat judgment alone. The federal range now matters more.',font=G);r+=1
r+=1;sec(ws,r,'Gas (therms)',5);r+=1
GY=f"MATCH({A['yr']},Inputs!$D${GYR}:$G${GYR},0)"
line('Commercial gas sales, EIA',f"=INDEX(Inputs!$D${A['gas_Commercial']}:$G${A['gas_Commercial']},{GY})*{A['hc']}*10",key='gC',note='Million cubic feet x Btu per cubic foot x 10 = therms. Heat content is the 2024 value')
line('Measured gas, all buildings except apartments (M)',f"='Step1_Measured'!G{A['m1t']}-{sM('G','Multifamily')}",key='gmN');line('Apartment gas in this workbook, measured and modelled',f"={sM('G','Multifamily')}+{sU('Z','Multifamily')}",key='gA',note='37.9 million of it is measured: more than Washington Gas\'s whole group-metered class, 34.6 in a normal year');line('Of which billed to residential accounts (counted in S1)',f"={A['gA']}*(1-{A['gascom']})",bold=True,key='gRes',note='EIA-176 classes apartment gas as Residential. S1 can place only the low figure in apartments')
line('Measured apartment gas billed as commercial (M x assumed share)',f"={sM('G','Multifamily')}*{A['gascom']}",key='gmA')
line('Modelled gas, all buildings except apartments (C and U)',f"='Step3_Unmeasured'!Z{A['u3t']}-{sU('Z','Multifamily')}",key='guN');line('Modelled apartment gas billed as commercial (x assumed share)',f"={sU('Z','Multifamily')}*{A['gascom']}",key='guA')
line('Three federal plants (M, 2023)',f"={A['plants']}",key='gP',note='EPA greenhouse gas data. GSA heating plant, Capitol Power Plant, Naval Research Laboratory');line('Unexplained gas, before any scaling (billed minus the sum)',f"={A['gC']}-{A['gmN']}-{A['gmA']}-{A['guN']}-{A['guA']}-{A['gP']}",bold=True,key='gR',note='Unresolved: apartments and mixed-use buildings on commercial accounts, military sites and restaurants are candidates. Do not spread it over the building types')
line('Unexplained share of commercial gas sales',f"={A['gR']}/{A['gC']}",P,key='gRp')
line('Factor applied to C and U gas',f"=IF({A['gc']}=1,MAX({A['fmin']},MIN({A['fmax']},({A['gC']}-{A['gmN']}-{A['gmA']}-{A['gP']})/({A['guN']}+{A['guA']}))),1)",D3,key='gf',note='1.0 by default: the specification does not scale commercial gas')
r+=1;sec(ws,r,'District heat (kBtu)',5);r+=1
line('Control total: steam sold by the federal and Capitol plants','needs data',None,note='No public figure found. Ask GSA (heating operations) and the Architect of the Capitol');line('Steam the two plants could have made in 2023 (kBtu, estimate)',f"=(Inputs!$E${int(A['plG'].split('$')[-1])-3}+Inputs!$E${int(A['plG'].split('$')[-1])-2})*1E6*{A['kt']}*0.8-{A['cogE']}*1E6*{A['kb']}",key='dC',note='Their gas at 80% efficiency, less the power they made. Judgment of the independent check')
line('Measured district heat (M)',f"={A['dh_dk']}",key='dM');line('Modelled federal steam (U, placeholder)',f"='Step3_Unmeasured'!AA{A['u3t']}",key='dU')
line('Steam-heated floor area, measured plus assumed (sq ft)',f"={A['dh_da']}+{sU('D','Federal')}*{A['fdh']}",key='dA');line('Its share of floor area outside apartments',f"={A['dA']}/('Step2_Whole_stock'!G{A['w2t']}-SUMIFS('Step2_Whole_stock'!$G${W2[0]}:$G${W2[1]},'Step2_Whole_stock'!$A${W2[0]}:$A${W2[1]},\"Multifamily\"))",P,key='dS',note='ComStock: about 20% of DC commercial floor area')
# ======================= 4_STOCK_ENERGY
ws=S['Step4_Stock_energy'];title(ws,'Step 4. Stock energy by segment, after calibration','Measured (M) plus modelled (C or U). Site energy, 2024. Set the calibration switch on Assumptions to 0 to see the uncalibrated stock.');widths(ws,[24,18,24,11,16,16,16,17,17,17,15,15,15,16,16,18,12,12,12,10])
r=4;head(ws,r,['Building use','Size band (sq ft)','Main heating fuel','Benchmarked records','Benchmarked floor area (sq ft)','Modelled floor area (sq ft)','Total floor area (sq ft)','Electricity, measured M (kWh)','Electricity, modelled (kWh)','Electricity, total (kWh)','Gas, measured M (therms)','Gas, modelled (therms)','Gas, total (therms)','Other energy, measured (kBtu)','District heat, modelled U (kBtu)','Site energy, total (kBtu)','Electricity (kWh/sq ft)','Gas (therms/sq ft)','Site energy (kBtu/sq ft)','Flag, modelled part']);r+=1;s0=r
rows=[]
for u,b in keys:
    ss=[s for s in seg if s['use']==u and s['band']==b];rows+=[(u,b,s['fuel']) for s in ss] or [(u,b,'A')]
for u,b,f in rows:
    put(ws,r,1,u);put(ws,r,2,b);put(ws,r,3,FU[f])
    mm=lambda c:f"SUMIFS({MR(c)},{MR('A')},$A{r},{MR('B')},$B{r},{MR('C')},$C{r})";uu=lambda c:f"SUMIFS({UR(c)},{UR('A')},$A{r},{UR('B')},$B{r})"
    put(ws,r,4,'='+mm('D'),I0);put(ws,r,5,'='+mm('E'),I0)
    if f=='A':a,e,g=uu('D'),uu('R'),uu('Z')
    elif f=='G':a=f"{uu('D')}*{uu('I')}";e=uu('U');g=f"{uu('D')}*{uu('I')}*{uu('Y')}"
    else:a=f"{uu('D')}*(1-{uu('I')})";e=f"({uu('R')}-{uu('U')})";g=f"{uu('D')}*(1-{uu('I')})*{A['gnh']}"
    put(ws,r,6,'='+a,I0);put(ws,r,7,f'=E{r}+F{r}',I0);put(ws,r,8,'='+mm('F'),I0);put(ws,r,9,f"={e}*{A['f']}",I0);put(ws,r,10,f'=H{r}+I{r}',I0);put(ws,r,11,'='+mm('G'),I0);put(ws,r,12,f"={g}*{A['gf']}",I0);put(ws,r,13,f'=K{r}+L{r}',I0);put(ws,r,14,'='+mm('H'),I0)
    put(ws,r,15,'='+(uu('AA') if f=='A' else '0'),I0);put(ws,r,16,f"=J{r}*{A['kb']}+M{r}*{A['kt']}+N{r}+O{r}",I0)
    for c,n in((17,'J'),(18,'M'),(19,'P')):put(ws,r,c,f'={n}{r}/G{r}',D1 if c!=18 else D3)
    put(ws,r,20,f"=IF(F{r}=0,\"none\",INDEX({UR('Q')},MATCH(1,INDEX(({UR('A')}=$A{r})*({UR('B')}=$B{r}),0),0)))");r+=1
S4=(s0,r-1);put(ws,r,1,'Total',font=B)
for c in range(4,17):put(ws,r,c,f'=SUM({CL(c)}{s0}:{CL(c)}{r-1})',I0,B)
for c,n in((17,'J'),(18,'M'),(19,'P')):put(ws,r,c,f'={n}{r}/G{r}',D1 if c!=18 else D3,B)
A['s4t']=r;ws.freeze_panes='D5'
r+=2;put(ws,r,1,'"No gas or oil heat seen" can be electric heat, district steam, or a tenant-paid gas meter. It never means "electric" by itself (specification 5.3).',font=G)
SRA=lambda c:f"'Step4_Stock_energy'!${c}${S4[0]}:${c}${S4[1]}";STA=lambda c:f"'Step4_Stock_energy'!${c}${A['s4t']}"
SR=lambda c:f"Active_stock!${c}${S4[0]}:${c}${S4[1]}";ST=lambda c:f"Active_stock!${c}${A['s4t']}"
exec(open(REPO+'/analysis/S-S2/3b_pathB_sheets.py').read())
AB=lambda a,b:f'=IF({A["path"]}="B",{b},{a})'
# ======================= RESULTS
ws=S['Results'];title(ws,'Results: DC commercial, institutional and multifamily stock','After calibration. M measured, C calibrated from a tested size band, U untested. Apartments are whole-building energy. Electricity is grid only (S1 includes rooftop solar).')
ws.cell(2,1).value=AB('"'+ws.cell(2,1).value+'"','"Path B: library energy per square foot times local floor area. C scored in DC, U not scored. Apartments are whole-building energy. Electricity is grid only."');widths(ws,[34,20,24,17,17,17,17,17,14,14,14,14])
put(ws,3,1,AB('"SHOWING PATH A: local measured data, 2024. Change the switch on Assumptions."','"SHOWING PATH B: national library, 2018 stock and weather, building types "&IF('+A['bon']+'=1,"scaled to billed electricity","not scaled")&". Nothing here is measured. "&IF('+A['bsc']+'=1,"C = scored in DC, U = not scored","Every flag is U: not scored in this community")&". Attach the bands on PathB_Bands: from one city (Washington, DC); not validated elsewhere."'),font=Font(bold=True,color='C00000'));r=4;sec(ws,r,'Headlines',12);r+=1
def hl(l,f,fmt,flag,key=None,lo=None,hi=None,note=None,fB='U',nB=None):
    global r
    put(ws,r,1,l);put(ws,r,4,f,fmt,B);put(ws,r,5,lo,fmt);put(ws,r,6,hi,fmt);put(ws,r,7,AB('"'+flag+'"','"'+fB+'"' if fB in('U','','M','fitted','none applied') else f'IF({A["bsc"]}=1,"{fB}","U")'),font=G)
    put(ws,r,8,note if nB is None or not note and not nB else AB('"'+(note or '').replace('"','""')+'"','"'+nB+'"'),font=G)
    if key:A[key]=f'Results!$D${r}'
    r+=1
put(ws,r,1,AB('"The electricity total closes by construction: modelled buildings are multiplied by whatever factor makes the sum equal billed sales. A match is not evidence that any segment is right."','"Building types are the library as published, not fitted. The class total closes only because of the not placed line. A match is not evidence that any segment is right."'),font=B);r+=1
head(ws,r,['Headline','','','Value','Low','High','Flag','Note']);r+=1
fr_=f"Calibration!$B${A['alt0']}:$B${A['alt0']+4}";FA=A['f']
hl('Floor area (million sq ft)',f"={ST('G')}/1E6",D1,'M and assessor',fB='property records or library');hl('Share of floor area benchmarked',f"={ST('E')}/{ST('G')}",P,'Zero on Path B',fB='')
hl('Electricity, whole buildings (GWh)',f"={ST('J')}/1E6",I0,'M+C+U','stockE',AB(f"({ST('J')}-{A['iuT']}+{A['iuLo']})/1E6",f"IF({A['bon']}=1,\"fitted\",{ST('J')}/1E6/{A['bnd_all']})"),AB(f"({ST('J')}-{A['iuT']}+{A['iuHi']})/1E6",f"IF({A['bon']}=1,\"fitted\",{ST('J')}/1E6*{A['bnd_all']})"),'Not itself tied to bills. It moves one for one with the next line',fB='C + U',nB='As the library gives it, types unscaled. Low and high: the citywide band on PathB_Bands, from one city')
hl('Of which billed to residential accounts, counted in S1 (GWh)',f"={A['iuT']}/1E6",I0,'U','resE',f"={A['iuLo']}/1E6",f"={A['iuHi']}/1E6",'S1: individually metered flats in 5+ unit buildings, Census count x Schedule R use. Range: 3,500 to 6,000 kWh a flat on S2\'s own count of flats, less MMA')
hl('Billed to this workbook\'s class (Path A: with 200 GWh of plants) (GWh)',AB(f"({ST('J')}-{A['iuT']}+{A['rI']}+{A['rM']})/1E6",f"({ST('J')}-{A['iuT']}+{A['bnp']})/1E6"),I0,'C','clsE',note='Equals commercial schedules plus master-metered apartments, by construction',fB='fitted',nB='With the not placed line below. Equals sales by construction: not evidence')
hl('Factor applied to modelled electricity',AB(A['f'],A['bf']),D2,'C','facR',AB(f"MIN({fr_})",A['bf']),AB(f"MAX({fr_})",A['bf']),'Range: residential-billed flats and federal intensity, each changed alone (Calibration)',fB='none applied',nB='1.00: building types are not scaled. The factor that would close sales is on PathB_Stock')
hl('Federal buildings, electricity before the factor (GWh)',AB(f"{A['uF']}/1E6",f"{A['bfed']}/1E6"),I0,'U','fedE',f"={sU('D','Federal')}*{alt('fed','C')}/1E6",f"={sU('D','Federal')}*{alt('fed','D')}/1E6",'Path A: national survey, federal buildings. Path B: ComStock offices. Range: survey quartiles. No DC federal building is measured')
hl('Gas, whole buildings (million therms)',f"={ST('M')}/1E6",D1,'M+C+U','stockG',note='Excludes federal plants and unexplained gas',nB='ORDER OF MAGNITUDE ONLY. Excludes large plants and unexplained gas')
hl('Of which billed to residential accounts, counted in S1 (million therms)',AB(f"{A['gRes']}/1E6",f"{A['bgA']}*(1-{A['gascom']})/1E6"),D1,'U','resG',AB(str(X1['G5']),f"MIN({A['bgA']}/1E6,{X1B['G5']})"),AB(f"{A['gA']}/1E6",f"MAX({A['bgA']}/1E6,{X1B['G5']})"),'All apartment gas, by the EIA-176 definitions. Low: what S1 can place in apartments',nB='DO NOT USE: ResStock misses central boilers. High: EIA residential gas less library gas in houses (S1, Path B)')
ws.cell(r-1,5).fill=OTH
hl('Three federal plants, gas (million therms, 2023)',f"={A['gP']}/1E6",D1,'M','pltG',fB='M',note='About half of what version 1.0 called unexplained. Burned to heat other buildings, so not added to the stock')
hl('Unexplained commercial gas (million therms)',AB(f"{A['gR']}/1E6",f"{A['bgR']}/1E6"),D1,'','unxG',AB(f"({A['gR']}-{A['gRes']})/1E6+E{r-2}",f"{A['bgR']}/1E6"),AB(f"{A['gR']}/1E6",f"{A['bgR']}/1E6"),'Unresolved. Low: if the apartment gas that S1 cannot place is on commercial accounts',nB='Commercial gas the library does not hold, after large plants. Not spread over building types')
hl('District heat (billion kBtu)',AB(f"({A['dM']}+{A['dU']})/1E9",f"{ST('O')}/1E9"),D2,'M, and U for federal','dhR',AB(f"({A['dM']}+{A['dU']}*{alt('fdk','C')}/{A['fdk']})/1E9",f"{ST('O')}/1E9"),AB(f"({A['dM']}+{A['dU']}*{alt('fdk','D')}/{A['fdk']})/1E9",f"{ST('O')}/1E9"),'Federal part is a placeholder. The gas that makes it is in the plants line: do not add both',nB='ComStock\'s share of floor area on district heat times its use')
hl('Path B only: billed electricity not placed on any building type (GWh)',AB('0',f"{A['bnp']}/1E6"),I0,'zero on Path A','npE',note='Zero on Path A',fB='fitted',nB='Sales less the unscaled library. Kept as one line, not spread over types')
r+=1;sec(ws,r,'Path A only: how 8,344 GWh and "6.7% below 7,302" fit together (GWh, 2024)',12);r+=1
head(ws,r,['Step','','','Version 1.0, before factor','Version 1.0, after factor','This version, before factor','This version, after factor','What changed']);r+=1;a=r;v=A['v10']
mt=f"'Step1_Measured'!$F${A['m1t']}/1E6";md=f"'Step3_Unmeasured'!$R${A['u3t']}/1E6"
for l,b,c_,d_,e_,n in(('Benchmarked (M)',f'=Inputs!D{v}',f'=Inputs!E{v}','='+mt,'='+mt,''),('Modelled (C and U, federal included)',f'=Inputs!D{v+1}',f'=Inputs!E{v+1}','='+md,f"={md}*{FA}",'Federal intensity from the national survey, 13.9 in place of about 11 kWh/sq ft before the factor'),
  ('Stock, whole buildings',*[f'=SUM({x}{a}:{x}{a+1})' for x in'DEFG'],'8,344 is this line: it includes flats that pay their own bills'),('Less: billed to residential accounts',f'=Inputs!D{v+2}',f'=Inputs!E{v+2}',f"=-{A['iuT']}/1E6",f"=-{A['iuT']}/1E6",'S1\'s figure. Version 1.0 also took out master-metered flats (242)'),
  ('Buildings billed to this class',*[f'={x}{a+2}+{x}{a+3}' for x in'DEFG'],''),('Water and utility plants',f'=Inputs!D{v+3}',f'=Inputs!E{v+3}',0,f"=({A['rI']}+{A['rM']})/1E6",'Not in the "before" figure'),
  ('Billed sales compared',f'=Inputs!D{v+4}',f'=Inputs!E{v+4}',f"={A['c_com']}/1E6",f"={A['c_com']}/1E6",'Version 1.0: commercial schedules (7,302). Now with master-metered apartments')):
    put(ws,r,1,l,font=B if l.startswith('Stock') or l.startswith('Buildings') else None)
    for c,f in zip((4,5,6,7),(b,c_,d_,e_)):put(ws,r,c,f,I0)
    put(ws,r,8,n,font=G);r+=1
put(ws,r,1,'Gap: model minus billed',font=B);[put(ws,r,c,f'={CL(c)}{r-3}+{CL(c)}{r-2}-{CL(c)}{r-1}',I0,B) for c in(4,5,6,7)];r+=1
put(ws,r,1,'Gap as a share of billed',font=B);[put(ws,r,c,f'={CL(c)}{r-1}/{CL(c)}{r-2}','+0.0%;-0.0%;0.0%',B) for c in(4,5,6,7)];put(ws,r,8,'6.7% is this line before the factor. After it, zero by construction',font=G);r+=1
r+=1;sec(ws,r,'How much is measured (site energy excludes unexplained gas)',12);r+=1
head(ws,r,['Layer','','','Floor area (million sq ft)','Electricity (GWh)','Share of electricity','Gas (million therms)','Share of gas','Site energy (TBtu = billion kBtu)','Share of site energy']);r+=1;l0=r
for f,l in(('M','M: benchmarked'),('C','C: Path A regression in a tested band; Path B rows scored in DC'),('U','U: untested')):
    put(ws,r,1,l)
    if f=='M':v=[f"={ST('E')}/1E6",f"={ST('H')}/1E6",f"={ST('K')}/1E6",f"=({ST('H')}*{A['kb']}+{ST('K')}*{A['kt']}+{ST('N')})/1E9"]
    else:
        q=lambda c:f"SUMIFS({SR(c)},{SR('T')},\"{f}\")";v=[f"={q('F')}/1E6",f"={q('I')}/1E6",f"={q('L')}/1E6",f"=({q('I')}*{A['kb']}+{q('L')}*{A['kt']}+{q('O')})/1E9"]
    put(ws,r,4,v[0],D1);put(ws,r,5,v[1],I0);put(ws,r,7,v[2],D1);put(ws,r,9,v[3],D2);r+=1
put(ws,r,1,'Total',font=B);[put(ws,r,c,f'=SUM({CL(c)}{l0}:{CL(c)}{r-1})',f,B) for c,f in((4,D1),(5,I0),(7,D1),(9,D2))]
for i in range(l0,r+1):put(ws,i,6,f'=E{i}/E${r}',P);put(ws,i,8,f'=G{i}/G${r}',P);put(ws,i,10,f'=I{i}/I${r}',P)
A['lay']=(l0,r);r+=1
put(ws,r,1,'Of M: 2022 or 2023 records carried forward');put(ws,r,4,AB(f"Inputs!E{A['car']}/1E6",'0'),D1);put(ws,r,5,AB(f"Inputs!F{A['car']}/1E6",'0'),I0);put(ws,r,6,f'=IF(E{l0}=0,0,E{r}/E{l0})',P);put(ws,r,7,AB(f"Inputs!G{A['car']}/1E6",'0'),D1);put(ws,r,8,f'=IF(G{l0}=0,0,G{r}/G{l0})',P);put(ws,r,11,'Shares are of M. Sound for electricity; gas from 2022 is probably about 9% high (independent check)',font=G);r+=2
A['tab']={}
for lab,items,col,k in(('By building use',USES,'A','use'),('By size band (chart data)',BANDS,'B','band'),('By main heating fuel (cells too small to split are shown as "not split")',list(FU.values()),'C','fuel')):
    sec(ws,r,lab,12);r+=1;head(ws,r,[lab.split('(')[0].replace('By ','').strip().capitalize(),'','','Floor area (million sq ft)','Share of floor area benchmarked','Electricity (GWh)','Gas (million therms)','Site energy (TBtu = billion kBtu)','Electricity (kWh/sq ft)','Gas (therms/sq ft)','Site energy (kBtu/sq ft)','Share of electricity measured']);r+=1;t0=r
    for x in items:
        put(ws,r,1,x);q=lambda c:f"SUMIFS({SR(c)},{SR(col)},$A{r})"
        for c,f,m in((4,f"={q('G')}/1E6",D1),(5,f"=IF({q('G')}=0,0,{q('E')}/{q('G')})",P),(6,f"={q('J')}/1E6",I0),(7,f"={q('M')}/1E6",D1),(8,f"={q('P')}/1E9",D2),(9,f"=IF({q('G')}=0,0,{q('J')}/{q('G')})",D1),(10,f"=IF({q('G')}=0,0,{q('M')}/{q('G')})",D3),(11,f"=IF({q('G')}=0,0,{q('P')}/{q('G')})",D1),(12,f"=IF({q('J')}=0,0,{q('H')}/{q('J')})",P)):put(ws,r,c,f,m)
        r+=1
    put(ws,r,1,'Total',font=B)
    for c,m in((4,D1),(6,I0),(7,D1),(8,D2)):put(ws,r,c,f'=SUM({CL(c)}{t0}:{CL(c)}{r-1})',m,B)
    A['tab'][k]=(t0,r);r+=2
t0,t1=A['tab']['band'];ch=BarChart();ch.type='bar';ch.grouping='clustered';ch.title='Electricity by size band (GWh)';ch.add_data(Reference(ws,min_col=6,min_row=t0,max_row=t1-1));ch.set_categories(Reference(ws,min_col=1,min_row=t0,max_row=t1-1));ch.legend=None;ch.height=7;ch.width=15;ch.x_axis.delete=False;ch.y_axis.delete=False;ch.y_axis.numFmt='#,##0';ch.y_axis.title='GWh';ws.add_chart(ch,'N4')
for lab,col,un,d,ff_,note in(('Ten largest segments by site energy','P','Site energy (TBtu = billion kBtu)',1e9,D2,None),('Ten largest segments by gas use (electrification targets)','M','Gas (million therms)',1e6,D1,'Large segments, not a savings estimate. Gas use at city level carries the unexplained share shown above.')):
    sec(ws,r,lab,12);r+=1;head(ws,r,['Building use','Size band (sq ft)','Main heating fuel',un,'Share of the stock total','Floor area (million sq ft)','Site energy (kBtu/sq ft)','Gas (therms/sq ft)','Share of floor area benchmarked','Flag, modelled part','Rank']);r+=1
    for i in range(1,11):
        k=f"MATCH(LARGE({SR(col)},$K{r}),{SR(col)},0)";ix=lambda c:f"INDEX({SR(c)},{k})"
        for c,s in((1,'A'),(2,'B'),(3,'C')):put(ws,r,c,'='+ix(s))
        put(ws,r,4,f"={ix(col)}/{d:.0f}",ff_);put(ws,r,5,f"={ix(col)}/{ST(col)}",P);put(ws,r,6,f"={ix('G')}/1E6",D1);put(ws,r,7,f"={ix('S')}",D1);put(ws,r,8,f"={ix('R')}",D3);put(ws,r,9,f"={ix('E')}/{ix('G')}",P);put(ws,r,10,f"={ix('T')}");put(ws,r,11,i);r+=1
    if note:put(ws,r,1,note,font=G);r+=1
    r+=1
sec(ws,r,'Path A only: low and high for modelled electricity (GWh). For Path B use PathB_Bands',12);r+=1;head(ws,r,['Layer','','','Low','Used, after calibration','High','Before calibration','Basis of the range']);r+=1;a=r
n=A['u3C'];put(ws,r,1,'C: tested band');put(ws,r,4,f"='Step3_Unmeasured'!S{n}*{A['f']}/1E6",I0);put(ws,r,5,f"=SUMIFS({SRA('I')},{SRA('T')},\"C\")/1E6",I0);put(ws,r,6,f"='Step3_Unmeasured'!T{n}*{A['f']}/1E6",I0);put(ws,r,7,f"='Step3_Unmeasured'!R{n}/1E6",I0);put(ws,r,8,'Lowest and highest of the three methods',font=G);r+=1
put(ws,r,1,'U: federal');put(ws,r,4,f"={sU('S','Federal')}/1E6",I0);put(ws,r,5,f"={sU('R','Federal')}*{A['f']}/1E6",I0);put(ws,r,6,f"={sU('T','Federal')}/1E6",I0);put(ws,r,7,f"={sU('R','Federal')}/1E6",I0);put(ws,r,8,'National survey quartiles, not scaled',font=G);r+=1
put(ws,r,1,'U: small buildings and food service');put(ws,r,5,f"=SUMIFS({SRA('I')},{SRA('T')},\"U\")/1E6-E{r-1}",I0);put(ws,r,4,f"=E{r}/(1+{alt('sbias','D')})",I0);put(ws,r,6,f"=E{r}/(1+{alt('sbias','C')})",I0);put(ws,r,7,f"='Step3_Unmeasured'!R{A['u3U']}/1E6-G{r-1}",I0);put(ws,r,8,'95% range of the trial of the rule used. The independent check suggests 865 to 1,175 on version 1.0',font=G);A['smallE']=f'Results!$E${r}';r+=1
put(ws,r,1,'All U',font=B);[put(ws,r,c,f'={CL(c)}{r-2}+{CL(c)}{r-1}',I0,B) for c in(4,5,6,7)];put(ws,r,8,'Both at their low or high together: the widest case',font=G);A['allU']=r;r+=1
put(ws,r,1,f"=\"The rule used under 25,000 sq ft came out \"&TEXT({A['sbias']},\"+0%;-0%\")&\" on 89 test buildings (10,000 to 25,000 sq ft), so small buildings may be low. None tested is under 10,000 sq ft.\"",font=G);r+=2
sec(ws,r,'Stock table',12);r+=1;head(ws,r,['Building use','Size band (sq ft)','Main heating fuel','Total floor area (sq ft)','Share benchmarked','Electricity (kWh)','Gas (therms)','Site energy (kBtu)','Electricity (kWh/sq ft)','Gas (therms/sq ft)','Site energy (kBtu/sq ft)','Provenance']);r+=1;a0=r
for i in range(S4[0],S4[1]+1):
    q=lambda c:f"=Active_stock!{c}{i}"
    for c,s,m in((1,'A',None),(2,'B',None),(3,'C',None),(4,'G',I0),(6,'J',I0),(7,'M',I0),(8,'P',I0),(9,'Q',D1),(10,'R',D3),(11,'S',D1)):put(ws,r,c,q(s),m)
    put(ws,r,5,f"=IF(Active_stock!G{i}=0,0,Active_stock!E{i}/Active_stock!G{i})",P);put(ws,r,12,f"=IF(Active_stock!E{i}=0,Active_stock!T{i},IF(Active_stock!F{i}=0,\"M\",\"M + \"&Active_stock!T{i}))");r+=1
A['st']=(a0,r-1);put(ws,r,1,'Total',font=B);[put(ws,r,c,f'=SUM({CL(c)}{a0}:{CL(c)}{r-1})',I0,B) for c in(4,6,7,8)];ws.freeze_panes='A4'
# ======================= CHECKS
ws=S['Checks'];title(ws,'Checks. Identity and Fitted rows hold by design and are not evidence. Only PASS and FLAG rows test anything');widths(ws,[78,20,20,18,12,60])
r=3;head(ws,r,['Check','This','Should equal, or limit','Gap','Result','Note']);r+=1;k0=r
def ck(l,a,b,tol,note='',fmt=I0,mode='rel',ok='PASS'):
    global r
    put(ws,r,1,l,wrap=True);put(ws,r,2,a,fmt);put(ws,r,3,b,fmt)
    if mode=='rel':put(ws,r,4,f'=IF(C{r}=0,B{r}-C{r},B{r}/C{r}-1)','0.000%');t=f'=IF(ABS(D{r})<={tol},"{ok}","FAIL")'
    elif mode=='max':put(ws,r,4,f'=B{r}-C{r}',fmt);t=f'=IF(B{r}<=C{r},"{ok}","FLAG")'
    elif mode=='min':put(ws,r,4,f'=B{r}-C{r}',fmt);t=f'=IF(B{r}>=C{r},"PASS","FAIL")'
    put(ws,r,5,t,font=B);put(ws,r,6,note,font=G,wrap=True);r+=1
ck('Floor area: benchmarked + unmeasured = total',f"='Step1_Measured'!E{A['m1t']}+'Step3_Unmeasured'!D{A['u3t']}",f"={STA('G')}",1e-6,ok='Identity')
ck('Floor area: unmeasured layer = assessor total less covered lots plus moved cells',f"='Step3_Unmeasured'!D{A['u3t']}",f"={A['brt']}",1e-4,'Independent of the segment table')
ck('Properties: benchmarked + unmeasured = step 2 total',f"='Step1_Measured'!D{A['m1t']}+'Step3_Unmeasured'!C{A['u3t']}",f"='Step2_Whole_stock'!C{A['w2t']}+'Step2_Whole_stock'!D{A['w2t']}",1e-9,ok='Identity')
l0,lt=A['lay']
ck('Active path. Electricity: M + C + U = stock total (GWh)',f'=SUM(Results!E{l0}:E{lt-1})',f"={ST('J')}/1E6",1e-6,ok='Identity')
ck('Active path. Gas: M + C + U = stock total (million therms)',f'=SUM(Results!G{l0}:G{lt-1})',f"={ST('M')}/1E6",1e-6,fmt=D1,ok='Identity')
ck('Active path. Site energy: M + C + U = stock total (billion kBtu)',f'=SUM(Results!I{l0}:I{lt-1})',f"={ST('P')}/1E9",1e-6,fmt=D2,ok='Identity')
ck('Measured electricity in the stock table = measured layer (nothing scaled)',f"={STA('H')}",f"='Step1_Measured'!F{A['m1t']}",1e-9,ok='Identity')
ck('Calibrated electricity + stated residual items + unexplained = control total',f"={A['aT']}+{A['aR']}",f"={A['c_com']}",1e-9,ok='Identity')
ck('Unexplained electricity after calibration, share of control total (limit 2%)',f"=ABS({A['aR']}/{A['c_com']})",'=0.02',0,'Zero by construction while the factor is on. Flags if the factor hits its limits or the switch is off',P,'max',ok='Fitted')
ck('Stock less residential-billed line + plants + Metro + unexplained = class total',f"={STA('J')}-{A['iuM']}-{A['iuU']}+{A['rI']}+{A['rM']}+{A['aR']}",f"={A['c_com']}",1e-6,'Ties the stock table to the Calibration sheet',ok='Fitted')
ck('Billed sales by schedule = EIA total for DC, 2025 (kWh)',f"=Inputs!G{A['sch_total']}",f"={A['eia25']}",0.01,'EIA-861M, 10,237.9 GWh (data/pepco-public/atlas/reconciliation_2025.csv)')
ck('Gas: measured + modelled + federal plants + unexplained = commercial sales (therms)',f"={A['gmN']}+{A['gmA']}+{A['guN']}+{A['guA']}+{A['gP']}+{A['gR']}",f"={A['gC']}",1e-9,ok='Identity')
ck('Unexplained share of commercial gas (flag above 25%, a judgment)',f"=ABS({A['gRp']})",'=0.25',0,'Not forced to fit. Just under the limit since the three federal plants were added (50% before); still a quarter of sales with no owner',P,'max')
ck('Smallest benchmarked count in any segment shown',f"=MIN('Step1_Measured'!D{M1[0]}:D{M1[1]})",'=5',0,'No segment under five buildings',I0,'min')
ck('Smallest unmeasured property count in any segment shown',f"=MIN('Step3_Unmeasured'!C{U3[0]}:C{U3[1]})",'=5',0,f"{R['small_unmeasured']['properties']} properties ({R['small_unmeasured']['area']/1e6:.1f} million sq ft) in cells under five were moved to Other and mixed use",I0,'min')
ck('Screened out + usable = records, 2018-2024',f"=SUM(Inputs!D{A['scr'][0]}:J{A['scr'][1]})+SUM(Inputs!D{A['scr_use']}:J{A['scr_use']})",f"=SUM(Inputs!D{A['scr_rec']}:J{A['scr_rec']})",1e-9,ok='Identity')
ck('Size trial, electricity bias at 25,000-50,000 sq ft within 10%',f"=ABS({A['g2e']})",'=0.1',0,'Trial on 2024 records, trained on 50,000+. Not the gate itself, which needs the 2025 records',P,'max')
ck('Size trial, gas bias at 25,000-50,000 sq ft within 10%',f"=ABS({A['g2g']})",'=0.1',0,'As above',P,'max')
ck('Size trial, 10,000-25,000 sq ft: the rule used (middle of three) within 10%',f"=ABS({A['mid']})",'=0.1',0,'Runs low, range -29% to +2%, so everything under 25,000 sq ft stays U with a wide range',P,'max')
ck('Size trial, 10,000-25,000 sq ft: the regression alone within 10%',f"=ABS({A['g2s']})",'=0.1',0,'Not the rule used; shown for comparison',P,'max')
ck('Segment-average formula against building-by-building prediction, C rows (kWh)',f"='Step3_Unmeasured'!R{A['u3C']}",f"={A['bpred']}",0.05,'Second figure computed in Python with the same coefficients; tests the shortcut of using one mean size per segment')
ck('Benchmarked floor area not matched to an assessor property, share of total (limit 3%)',f"={A['br_mm']}/{STA('G')}",'=0.03',0,'If all of it were counted twice, floor area would be overstated by this share',P,'max')
ck('Flats counted from floor area against Census flats in 5+ unit buildings',f"={A['flM']}+{A['flU']}",f"={A['cen5']}",0,'About a fifth too many. Floor area per flat or apartment floor area is off; 94 large apartment lots are on no benchmarking list (Inputs, block R). The overlap line uses the Census count instead',I0,'max')
ck('Overlap line against all Schedule R sales',f"={A['iuT']}",f"={A['c_res']}",0,'Must be below Schedule R sales, which include houses',I0,'max')
ck('Overlap line: S1\'s figure against S2\'s own estimate, within 20%',f"={A['iuT']}",f"={A['iuOwn']}",0.2,'Two routes: Census flats x Schedule R use, and floor area x master-metered use')
ck('Overlap line = the figure S1 reports (GWh)',f"={A['iuT']}/1E6",X1['fl'],1e-6,'Fails if either workbook changes since they were last exchanged',D1)
ck('Residential class total = the figure S1 reports (GWh)',f"={A['c_res']}/1E6",X1['R'],1e-6,'Same filing, read twice. Fails if the control year is not 2024',D1)
ck('Steam assumed for federal and measured buildings against what the two plants could make (kBtu)',f"={A['dM']}+{A['dU']}",f"={A['dC']}",0.15,'The placeholder was set to fit this, so it is a weak test')
def inf(l,a,b,note,t,fmt=P):
    global r
    put(ws,r,1,l,wrap=True);put(ws,r,2,a,fmt);put(ws,r,3,b,fmt);put(ws,r,4,f'=B{r}-C{r}',fmt);put(ws,r,5,t,font=B);put(ws,r,6,note,font=G,wrap=True);r+=1
ck('Path B. Local floor area by use and size = assessor total in the bridge (sq ft)',f"=SUM(Inputs!E{AP[0]}:E{AP[1]})",f"={A['br_at']}",1e-6,'Two routes through the property records')
ck('Path B. Library segments = published weighted floor area of the DC sample (sq ft)',f"=SUM({LBR('F')})",f"={A['sm_A']}+{A['sm_rA']}",1e-6,'ComStock plus ResStock 5+ units')
ck('Path B. Library end uses add to total electricity (kWh)',f"=SUM({LBR('I')},{LBR('J')},{LBR('K')},{LBR('L')},{LBR('M')},{LBR('N')},{LBR('O')})",f"=SUM({LBR('H')})",1e-4,'Second set of published columns')
ck('Path B. Library end uses add to total gas (therms)',f"=SUM({LBR('Q')},{LBR('R')},{LBR('S')})",f"=SUM({LBR('P')})",1e-4)
ck('Path B. Stock rows add to the floor area chosen (sq ft)',f"=PathB_Stock!F{A['s4t']}",A['bAact'],1e-6,ok='Identity')
ck('Path B. Electricity on building types, less residential-billed flats, plus the not placed line = control total (kWh)',f"=PathB_Stock!J{A['s4t']}-{A['iuT']}+{A['bnp']}",f"={A['bC']}",1e-6,'The not placed line is the difference, so this proves only the bookkeeping',ok='Fitted')
ck('Path B. Modelled gas + unexplained = commercial gas sales less plants (therms)',f"=PathB_Stock!L{A['s4t']}-{A['bgAc']}+{A['bgR']}",f"={A['bgC']}",1e-6,ok='Identity')
ck('Path B. Floor area whose use is in the mapping table',f"=SUMPRODUCT(COUNTIF({MPR('A')},Inputs!A{AP[0]}:A{AP[1]})*Inputs!E{AP[0]}:E{AP[1]})/SUM(Inputs!E{AP[0]}:E{AP[1]})",'=1',1e-9,'Covers 100%. The next row says how much of it is a direct match',P)
inf('Path B. Of which matched directly to a library type',f"=SUMPRODUCT(SUMIFS({MPR('E')},{MPR('A')},Inputs!A{AP[0]}:A{AP[1]})*Inputs!E{AP[0]}:E{AP[1]})/SUM(Inputs!E{AP[0]}:E{AP[1]})",'=1','Remainder: federal (taken as offices); colleges, worship, District government, other and mixed use (national survey). Garages are left out of both paths','LISTED')
ck('Path B. Fewest models behind any library segment',f"=MIN({LBR('E')})",'=5',0,'No segment under five models',I0,'min')
ck('Path B. Commercial sales: monthly form summed = annual form EIA-861, 2024 (kWh)',f"=Inputs!F{A['e8_Commercial']}",f"={A['e8ann']}",0.01,'Two EIA forms')
ck('Path B. Electricity factor needed, distance from 1 (limit 25%, a judgment)',f"=ABS({A['bfn']}-1)",'=0.25',0,'Tests library intensity times floor area against sales before any fitting',P,'max')
ck('Path B. Gas factor needed is under the specification limit',f"={A['bfgn']}",f"={A['fmax']}",0,'Above the limit of 2: the gap is mostly gas the library does not hold, not weak heating. So gas is not scaled',D2,'max')
ck('Path B. Segment error, energy-weighted, 2024: unscaled ComStock below the unscaled survey',f"={A['v_B_se']}",f"={A['v_C_se']}",0,'PathB_Score, section 7. Rests on large offices; the next two rows show the other weightings',P,'max')
ck('Path B. Same, weighted by floor area',f"={A['v_B_sa']}",f"={A['v_C_sa']}",0,'PathB_Score, section 7',P,'max')
ck('Path B. Same, every segment counted once',f"={A['v_B_sq']}",f"={A['v_C_sq']}",0,'PathB_Score, section 7. If this flags, ComStock has no clear win over the free national survey',P,'max')
ck('Path B. Unscaled ComStock below one citywide average, energy-weighted, 2024',f"={A['w_B']}",f"={A['w_avg']}",0,'PathB_Score',P,'max')
ck('Path B. Unscaled ComStock total within 10% of the same types in 2018, the year it describes',f"=ABS({A['b18']})",'=0.1',0,'PathB_Score, section 6. The close match to 2024 comes from a fall in measured use',P,'max')
ck('Path B. Unscaled ComStock total within 10% of the same types in 2024',f"=ABS({A['b_B']})",'=0.1',0,'Read with the row above',P,'max')
ck('Path B. Scaling to sales does not raise the electricity error on the types ComStock models',f"={A['w_Bcal']}",f"={A['w_B']}",0,'It does: the factor pays for uses the library misses by raising the ones it gets right. So types are left unscaled',P,'max')
ck('Path B. National route to flats billed as homes gives the same factor within 5%',f"={A['fnat']}",f"={A['bfn']}",0.05,'PathB_Score, section 10',D3)
CKC=[]
for l_,k_,t_ in(('electricity counted once (GWh)','tE',1e-6),('electricity billed (GWh)','bE',1e-6),('gas counted once (million therms)','tG',1e-6),('gas gap, counted minus billed (million therms)','gG',1e-6)):CKC.append((r,k_));ck('Active path. Combine agrees with the Combine sheet in S1: '+l_,0,0,t_,'S1 total as last exchanged, for the same switch state. Fails if either workbook has changed since')
KE=r-1;r+=1
sec(ws,r,'Intensity against the national survey (CBECS 2018, all US). FLAG means outside half to double the survey mean, or outside its quartiles. It does not mean wrong. Federal electricity is taken from the survey, so its row is not a test. Hospitals and colleges: Inputs, block X, gives the better comparison',6);r+=1
head(ws,r,['Building use','Measured or used, site energy (kBtu/sq ft)','CBECS mean (kBtu/sq ft)','Ratio','Result','CBECS quartiles (kBtu/sq ft)']);r+=1;z0=r
for i,k in enumerate(USES):
    if k=='Multifamily':continue
    li=LB[0]+i;put(ws,r,1,k);put(ws,r,2,f"=IF(SUMIFS({SR('G')},{SR('A')},$A{r})=0,0,SUMIFS({SR('P')},{SR('A')},$A{r})/SUMIFS({SR('G')},{SR('A')},$A{r}))",D1);put(ws,r,3,f'=Inputs!J{li}',D1);put(ws,r,4,f'=B{r}/C{r}',D2);put(ws,r,5,f'=IF(B{r}=0,"no area",IF(OR(D{r}<0.5,D{r}>2),"FLAG",IF(OR(B{r}<Inputs!K{li},B{r}>Inputs!L{li}),"FLAG: outside quartiles","PASS")))',font=B);put(ws,r,6,f'=TEXT(Inputs!K{li},"0")&" to "&TEXT(Inputs!L{li},"0")');r+=1
put(ws,r,1,'Apartments are not in CBECS. ResStock electricity for DC 5+ unit buildings is in-unit only, so it is not a like-for-like test.',font=G);Z=(z0,r-1);r+=2
sec(ws,r,'Overlap with workbook S1 (rule and figures identical in both workbooks)',6);r+=1
put(ws,r,1,RULE,wrap=True);ws.merge_cells(start_row=r,start_column=1,end_row=r,end_column=6);ws.row_dimensions[r].height=92;r+=1
head(ws,r,['Overlap line, 2024','Value','Low','High','Unit','Basis']);r+=1
for l,f,lo,hi,u,n,m in(('S2, of which billed to residential accounts (counted in S1): electricity',A['resE'],None,None,'GWh','S1: individually metered flats in 5+ unit buildings, Census count x Schedule R use. Range: 3,500 to 6,000 kWh a flat on S2\'s own count of flats, less MMA',D1),('S2, of which billed to residential accounts (counted in S1): gas',A['resG'],None,None,'million therms','S2: all apartment gas, by the EIA-176 definitions. Low: what S1 can place in apartments',D1),('Master-metered apartments, Schedule MMA: counted in S2',A['c_mma']+'/1E6',0,0,'GWh','Zero in S1; memo count of flats only',D1)):
    put(ws,r,1,l,wrap=True);put(ws,r,2,'='+f,m,B);put(ws,r,5,u);put(ws,r,6,n,font=G,wrap=True)
    if lo is None:put(ws,r,3,'='+f.replace('$D$','$E$'),m);put(ws,r,4,'='+f.replace('$D$','$F$'),m)
    r+=1
r+=1;put(ws,r,1,'Checks not passed (of the reconciliations above)',font=B);put(ws,r,2,f'=COUNTIF(E{k0}:E{KE},"FAIL")+COUNTIF(E{k0}:E{KE},"FLAG")',I0,B);A['nf']=f'Checks!$B${r}';ws.freeze_panes='A4'
# ======================= COMBINE
ws=S['Combine'];title(ws,'Combine: S1 and S2 added once, against all billed sales','Follows the path switch. Both workbooks on 2024. Grey cells come from workbook S1: paste its new values if S1 changes.');widths(ws,[78,18,18,18,14,80])
r=4;sec(ws,r,'The rule (identical in both workbooks)',6);r+=1
put(ws,r,1,RULE,wrap=True);ws.merge_cells(start_row=r,start_column=1,end_row=r,end_column=6);ws.row_dimensions[r].height=92;r+=2
sec(ws,r,f"Inputs from workbook S1 (version {XS['version']}, on year {X1['year']}). Both switch states are held; column B follows the switch",6);r+=1;head(ws,r,['Item','In use','S1 on Path A','S1 on Path B','Unit','What it is']);r+=1
for k,l,u,n,m in(('R','S1\'s electricity class total: Schedule R billed','GWh','Path A: Pepco. Path B: EIA residential sales less master-metered apartments, which S2 counts',D1),('S','On-site solar in S1, not billed and so left out','GWh','S2 is grid electricity only',D1),('fl','Individually metered flats in buildings of 5+ units: billed','GWh','The overlap line. U: rests on S1\'s split between houses and flats',D1),('h14','Homes in 1-4 unit buildings: billed','GWh','U',D1),('G','S1\'s gas class total: EIA residential','million therms','Includes group-metered apartments',D1),('G5','Of which in buildings of 5+ units, by S1','million therms','Group-metered share of Washington Gas classes, plus 7.5% of the rest',D1),('Rhead','S1\'s headline year, 2025: Schedule R billed','GWh','For the year difference below',D1),('Ghead','S1\'s headline year, 2025: residential gas','million therms','',D1)):
    put(ws,r,1,l);put(ws,r,2,AB(f'C{r}',f'D{r}'),m);put(ws,r,3,X1[k],m,fill=OTH);put(ws,r,4,X1B[k],m,fill=OTH);put(ws,r,5,u);put(ws,r,6,n,wrap=True);A['x_'+k]=f'Combine!$B${r}';r+=1
r+=1;sec(ws,r,'S2 lines (live)',6);r+=1
for k,l,f,u,n in(('preE','S2 stock before its factor: electricity',AB(f"('Step1_Measured'!F{A['m1t']}+'Step3_Unmeasured'!R{A['u3t']})/1E6",f"{A['bU']}/1E6"),'GWh','Measured plus unscaled model'),('ownE','S2\'s own estimate of the residential-billed line: electricity',f"={A['iuOwn']}/1E6",'GWh','Floor area per flat x 4,662 kWh, less Schedule MMA. Not used in the total; it feeds test B'),('nonbE','Metro traction, street lights, signals, telecoms, temporary service',AB(f"{A['c_nb']}/1E6",f"(Inputs!$F${A['e8_Industrial']}+Inputs!$F${A['e8_Transportation']})/1E6"),'GWh','Separate Pepco schedules. Path B: EIA industrial and transportation classes'),('plantsE','Water, wastewater and utility plants: electricity',AB(f"({A['rI']}+{A['rM']})/1E6",'0'),'GWh','Not buildings. Path B: inside EIA industrial'),('comG','Commercial gas sales, EIA',f"={A['gC']}/1E6",'million therms','2024'),('cogEx','Electricity generated at the GSA and Capitol plants','='+A['cogE'],'GWh','EIA-923, 2024. Never billed by Pepco, so outside every total here'),('MMAe','Schedule MMA sales, counted in S2',f"={A['c_mma']}/1E6",'GWh','')):
    put(ws,r,1,l);put(ws,r,2,f,D1);put(ws,r,5,u);put(ws,r,6,n,wrap=True);A['y_'+k]=f'Combine!$B${r}';r+=1
r+=1;sec(ws,r,'Citywide total, counted once',6);r+=1;head(ws,r,['Line','Electricity (GWh)','Gas (million therms)','','Flag','Note']);r+=1
def cb2(l,e,g,fl,n,k,b=False,m=D1):
    global r
    put(ws,r,1,l,font=B if b else None,wrap=True);put(ws,r,2,e,m,B if b else None);put(ws,r,3,g,m,B if b else None);put(ws,r,5,fl);put(ws,r,6,n,wrap=True);A[k+'e']=f'Combine!$B${r}';A[k+'g']=f'Combine!$C${r}';r+=1
cb2('S1: residential accounts','='+A['x_R'],'='+A['x_G'],'C; M','Rooftop solar left out','w1')
cb2('S2: whole buildings','='+A['stockE'],'='+A['stockG'],'M + C + U','','w2');cb2('Less: S2 energy billed to residential accounts (counted in S1)','=-'+A['resE'],'=-'+A['resG'],'U','The overlap line','w3')
cb2('S2, Path B only: billed electricity not placed on any building type','='+A['npE'],0,'U','Zero on Path A. Negative means the library is above sales','w10');cb2('Water and utility plants; three federal gas plants','='+A['y_plantsE'],'='+A['pltG'],'M','Gas is 2023; sales are 2024','w4');cb2('Schedules that are not buildings','='+A['y_nonbE'],0,'M','','w5')
cb2('Total, counted once',f'=SUM(B{r-6}:B{r-1})',f'=SUM(C{r-6}:C{r-1})','','','w6',True)
cb2('Billed sales, all sectors',AB(f"{A['c_all']}/1E6",f"Inputs!$F${A['e8_All classes']}/1E6"),f"={A['x_G']}+{A['y_comG']}",'M','Path A: Pepco, all schedules. Path B: EIA-861, all classes. Gas: EIA residential plus commercial','w7',True)
cb2('Gap: counted minus billed',f"={A['w6e']}-{A['w7e']}",f"={A['w6g']}-{A['w7g']}",'','Electricity closes BY CONSTRUCTION: both workbooks are fitted to their own class, so zero proves only the bookkeeping. Gas is not fitted here: the gap is unexplained commercial gas','w8',True)
cb2('Gap as a share of billed sales',f"={A['w8e']}/{A['w7e']}",f"={A['w8g']}/{A['w7g']}",'','','w9',True,P)
r+=1;sec(ws,r,'Less circular tests',6);r+=1;head(ws,r,['Test','Counted','Billed','Gap','Gap share','What it tests']);r+=1
def tst(l,a,b_,n,k):
    global r
    put(ws,r,1,l,wrap=True);put(ws,r,2,a,D1);put(ws,r,3,b_,D1);put(ws,r,4,f'=B{r}-C{r}',D1);put(ws,r,5,f'=D{r}/C{r}','+0.0%;-0.0%;0.0%',B);put(ws,r,6,n,wrap=True);A[k]=f'Combine!$E${r}';r+=1
tst('A. Electricity: S2 whole buildings before any factor + S1 homes in 1-4 unit buildings + plants + other schedules (GWh)',f"={A['y_preE']}+{A['x_h14']}+{A['y_plantsE']}+{A['y_nonbE']}",'='+A['w7e'],'S2 is unscaled. Still relies on S1\'s split between houses and flats, which is fitted to Schedule R','ta')
tst('B. Electricity: S2 whole buildings, solved with S2\'s own estimate of in-flat use, + the same other lines (GWh)',f"={A['stockE']}-{A['resE']}+{A['npE']}+{A['y_ownE']}+{A['x_h14']}+{A['y_plantsE']}+{A['y_nonbE']}",'='+A['w7e'],'The independent check\'s test (+1.3%). It equals the difference between the two workbooks\' estimates of in-flat use','tb')
tst('C. Gas: if the apartment gas S1 cannot hold is on commercial accounts (million therms)',f"={A['w6g']}+{A['resG']}-{A['x_G5']}",'='+A['w7g'],'S2 has more apartment gas than S1 finds in the residential class. If the excess is billed as commercial, the gap shrinks to this. A hypothesis, not a finding','tc')
r+=1;sec(ws,r,'Year difference',6);r+=1
for l,a,b_ in(('S1\'s headline year (2025) against 2024: Schedule R billed (GWh)','x_Rhead','x_R'),('S1\'s headline year (2025) against 2024: residential gas (million therms)','x_Ghead','x_G')):put(ws,r,1,l);put(ws,r,2,f'={A[a]}-{A[b_]}',D1);put(ws,r,6,'Adding the headline S1 to this workbook would be off by this much. Use the lines above instead',wrap=True);r+=1
for r_,k_ in CKC:
    a_={'tE':A['w6e'],'bE':A['w7e'],'tG':A['w6g'],'gG':A['w8g']}[k_];S['Checks'].cell(r_,2).value='='+a_;S['Checks'].cell(r_,2).number_format=D1;S['Checks'].cell(r_,3).value=AB(str(X1.get('c_'+k_,0)),str(X1B.get('c_'+k_,0)));S['Checks'].cell(r_,3).number_format=D1
ws.freeze_panes='A4'
# ======================= README
ws=S['README'];widths(ws,[28,120]);title(ws,'S2. DC commercial, institutional and large multifamily building stock: energy use')
r=3
def rd(a,b,bold=False):
    global r
    put(ws,r,1,a,font=B);x=put(ws,r,2,b,font=B if bold else None,wrap=True);r+=1
tx=lambda a,f:f'TEXT({a},"{f}")'
rd('Question','How much floor area of each building use does DC have, how much energy does each use per square foot, how much is measured, and does it add up to what the utilities bill?')
rd('Version and date','1.3, 30 December 2026. Path B corrected after an independent check (models/pathB-check.md, 13 corrections; the response is at its end). These corrections have not themselves been checked. Path A is unchanged from versions 1.1 and 1.2. Built by analysis/S-S2/.')
rd('Two paths','Path A, local measured: DC benchmarking records plus a regression for the rest. Use it where a benchmarking law exists. Path B, national library: ComStock and ResStock intensity, national survey where they have no such building type, times local floor area. Building types are not scaled to sales; the gap to sales is one "not placed" line for the city. The switch is the first cell on Assumptions; it drives Results and Combine.')
rd('Path B: how good in DC',f'="Unscaled ComStock came within "&{tx("ABS("+A["b_B"]+")","0%")}&" of the 2024 electricity of DC\'s benchmarked offices, schools, hospitals, hotels, shops and warehouses together, but it is a 2018 library and read "&{tx("ABS("+A["b18"]+")","0%")}&" low against the same kinds of building in 2018. It is close on 2024 totals only because measured use fell. It beats one citywide average, does not clearly beat the free national survey, and should not be relied on for shops, warehouses, small buildings or gas."')
rd('Path B: average error',f'="2024, by segment, unscaled ComStock against the unscaled survey: "&{tx(A["v_B_se"],"0.0%")}&" and "&{tx(A["v_C_se"],"0.0%")}&" weighted by energy; "&{tx(A["v_B_sa"],"0.0%")}&" and "&{tx(A["v_C_sa"],"0.0%")}&" weighted by floor area; "&{tx(A["v_B_sq"],"0%")}&" and "&{tx(A["v_C_sq"],"0%")}&" with every segment equal. Large offices are "&{tx(A["bigo"],"0%")}&" of the energy-weighted figure, and ComStock beats the survey on large offices only. Against 2018: "&{tx(A["v_B_18e"],"0%")}&" and "&{tx(A["v_C_18e"],"0%")}&" (PathB_Score, sections 6 and 7)."')
rd('Path B: what it is good for','A starting stock where nothing is measured: floor area by type and size, an electricity figure for each, and one honest line for what does not fit. The structure of segments. A first split into heating, cooling, lighting and other end uses, which no DC data tests: flagged U.')
rd('Path B: what it is not good for','Picking or sizing projects. Saying which building type is above or below normal. Shops, warehouses, small buildings, federal buildings and gas. Any claim of accuracy in another city.')
rd('Path B: gas',f'="Order of magnitude only; apartment gas, do not use. Do not scale it: the factor that closes commercial gas is "&{tx(A["bfgn"],"0.0")}&" and it takes the total for the types ComStock models from "&{tx(A["bg_B"],"+0%;-0%")}&" to "&{tx(A["bg_Bcal"],"+0%;-0%")}&". The missing gas is in uses the library does not hold."')
rd('Path B: error to attach elsewhere',f'="City electricity, unscaled: divide and multiply by "&{tx(A["bnd_all"],"0.00")}&". Single building types: from "&{tx(A["bnd_lo"],"0.00")}&" to "&{tx(A["bnd_hi"],"0.00")}&". Under 10,000 sq ft: "&{tx(A["bnd_small"],"0.00")}&", untested. One rule sets them all (PathB_Bands). They come from one city (Washington, DC); not validated elsewhere. In the one city where we could check, this method missed by up to the amount shown, and we have widened that by half again."')
rd('To validate elsewhere','UNVERIFIED LEADS from the independent check, which could not open the data sites: confirm the fields first. Seattle: records for 2015 to 2024 over 20,000 sq ft, covering 2018, and one city-owned utility; its territory is larger than the city. New York City: Local Law 84 records over 25,000 sq ft, and monthly utility use by ZIP code for 2016 to 2021, which could also test houses. Los Angeles: EBEWE records over 20,000 sq ft and one city-owned utility, whose figures were not confirmed. Links: models/pathB-check.md. Repeat PathB_Score there for 2018 and the latest year.')
lo_=A['facR'].replace('$D$','$E$');hi_=A['facR'].replace('$D$','$F$')
rd('The electricity total (Path A)',f"=\"The electricity total closes by construction. Modelled buildings are multiplied by \"&{tx(A['f'],'0.00')}&\" so that the sum equals billed sales; a match proves nothing. The factor runs from \"&{tx(f'MIN({fr_})','0.00')}&\" to \"&{tx(f'MAX({fr_})','0.00')}&\" as the two weakest inputs move: use in flats billed as homes, and federal buildings (on flats alone, \"&{tx('Calibration!$B$'+str(A['alt0']),'0.00')}&\" to \"&{tx('Calibration!$B$'+str(A['alt0']+1),'0.00')}&\"; 0.99 to 1.22 in version 1.0). Results shows how the whole-building total, the billed class and the gap before the factor fit together.\"")
rd('Year','Measured energy: reporting year 2024, with 362 records from 2023 or 2022 (shown on Results). Billed sales: 2024 by default, 2022 to 2025 selectable. Floor area: assessor records downloaded 28 December 2026.')
rd('How to use','Change yellow cells on Assumptions; everything recalculates. Grey cells come from S1: change them only with S1. Read Checks after each change. Results has the tables; the Step sheets show the working.')
rd('Size bands','The size bands are fixed. Areas arrive already grouped and the 25,000 sq ft threshold sits inside formulas. New bands need 2_aggregate.py rerun; editing a label breaks the workbook.')
rd('Provenance flags','M measured (benchmarked, not scaled). C calibrated: size regression in a tested size band, scaled to billed sales. U untested: under 25,000 sq ft, all federal, food service.')
rd('What it can claim','City totals by building use and size; how much of each is measured; which segments hold the most energy and gas.')
rd('What it cannot claim','Nothing by neighborhood, hour or kW. No single building. No savings. Federal energy has no measured evidence: quote it only with its range. Under 25,000 sq ft the rule used ran 15% low on 89 test buildings, none under 10,000 sq ft. Electricity is grid only; S1 includes rooftop solar.')
rd('Gas',f"=\"Of \"&{tx(A['gC']+'/1E6','0')}&\" million therms of commercial gas, \"&{tx(A['gP']+'/1E6','0')}&\" is burned in two federal heating plants and a naval laboratory, which heat or serve buildings outside the measured data. Another \"&{tx(A['gR']+'/1E6','0')}&\" (\"&{tx(A['gRp'],'0%')}&\") is unresolved: apartments and mixed-use buildings on commercial accounts, military sites and restaurants are candidates. Do not spread it over the building types.\"")
rd('2025 records','The specification locks 2025 benchmarking energy for one scoring of gates G1 to G3 (2.4). This workbook therefore uses 2024 and counts 2025 records only by status. The size test shown is a trial, not a pass of G2.')
rd('Overlap with S1: the rule',RULE)
rd('The overlap lines',f"=\"In 2024, S2 whole-building energy billed to residential accounts and counted in S1: \"&{tx(A['resE'],'#,##0')}&\" GWh (\"&{tx(A['resE'].replace('$D$','$E$'),'#,##0')}&\" to \"&{tx(A['resE'].replace('$D$','$F$'),'#,##0')}&\") and \"&{tx(A['resG'],'0.0')}&\" million therms (\"&{tx(A['resG'].replace('$D$','$E$'),'0.0')}&\" to \"&{tx(A['resG'].replace('$D$','$F$'),'0.0')}&\"). Master-metered sales counted in S2: \"&{tx(A['c_mma']+'/1E6','#,##0')}&\" GWh.\"")
rd('Adding S1 and S2',f"=\"Use the Combine sheet, which puts both on 2024. Electricity closes by construction. Without S2's factor the gap is \"&{tx(A['ta'],'+0.0%;-0.0%')}&\"; with S2's own estimate of in-flat use it is \"&{tx(A['tb'],'+0.0%;-0.0%')}&\". Gas is \"&{tx('-'+A['w8g'],'0')}&\" million therms (\"&{tx('-'+A['w9g'],'0%')}&\") short of billed sales.\"")
rd('Checks now',f"=\"Tests flagged or failed: \"&{A['nf']}&\". Rows marked Identity or Fitted hold by design. See Checks.\"")
rd('Needs data','1. Any energy for federal buildings. 2. Steam sold by the GSA and Capitol plants, and which buildings take it. 3. How Washington Gas files mixed-use apartment buildings with EIA. 4. Commercial and residential split of apartment electricity (Pepco). 5. Metro station use on commercial schedules. Placeholders are orange on Assumptions.')
rd('Using this for another community','With no benchmarking law, use Path B: set the path switch to B and the "scored" cell to 0. Fill the blocks below, all from national sources except the assessor file. With a benchmarking law, fill block F as well and use Path A.')
for a_,b_ in(('  1. Place and year','Inputs block A. Gas heat content: EIA, by state.'),('  2. Library','PathB_Library, top table. ComStock metadata_and_annual_results, by state and county (or PUMA), and ResStock 5+ units, same place: OEDI data lake (S6). Run 5_pathB.py. Read the known-issues list first: the 2025 ComStock releases overstate building counts in 27 states (DC is not one), which affects floor area (switch value 2), not intensity.'),('  3. Floor area','Inputs block T. County or city assessor file by use code, size and owner; edit the code table (block N). If it is unusable, set the floor-area switch to 2 and use ComStock and ResStock floor area. That fallback holds NO colleges, worship, city, federal or assembly buildings. Get their area elsewhere and type it into block T: colleges, each campus\'s facilities office or NCES; federal, the GSA inventory; city buildings, the city\'s own property or insurance schedule; worship and assembly, permits, fire inspection lists or building footprints with heights (suggested places, not tested here). Until then say they are missing.'),('  4. Electricity sales','Inputs block U. EIA-861, sales to ultimate customers, by utility and class. It is by utility and state, not by city: outside a city utility or a city-state, ask the utility for the community total, or scale by commercial customers and say so.'),('  5. Gas sales','Inputs block C. EIA-176, by company and state. Same limit. Take out large plants first (EPA greenhouse gas reporting, block O).'),('  6. Apartments','Assumptions, grey cells. Flats in buildings of 5+ units: Census ACS B25024. Use per flat: residential sales, EIA-861, split with ResStock. Master-metered apartment sales: utility tariff filings, or zero. In DC this line uses Pepco class data, so the DC score is not purely national. The national route moves the citywide factor only a little and leaves the unscaled scores alone (PathB_Score, section 10).'),('  7. Survey intensities','Inputs block L. CBECS 2018 tables C4, C14, C24. National; no change needed.'),('  8. Weather','Inputs block V. NOAA daily summaries for the nearest airport, 2018 and the study year.'),('  9. Federal and large campuses','GSA inventory (FRPP) for area; EPA greenhouse gas reporting for plants. No national source gives their energy by building.'),('  10. Read the result','Results, with the bands on PathB_Bands. Everything is U. Report building types unscaled and show the gap to sales as "not placed". Quote the scaled total for the city only. Do not scale gas. Do not read the closed electricity total as proof.')):rd(a_,b_)
rd('Rebuild','analysis/S-combine/rebuild.sh builds both workbooks in order and exchanges their class totals.')
rd('Method note','models/S2-commercial-institutional-stock.md')
# ======================= SOURCES
ws=S['Sources'];title(ws,'Sources');widths(ws,[8,60,30,16,80,40]);head(ws,3,['ID','Source','Publisher','Year or date','URL or repository path','Status']);r=4
BU_='https://maps2.dcgis.dc.gov/dcgis/rest/services/DCGIS_DATA/'
for x in[('S1','Building Energy Benchmarks layer (energy fields 2018-2024; non-energy fields 2025)','DC DOEE via DC GIS','Downloaded 2026-12-28',BU_+'Environment_Energy_WebMercator/MapServer/45','Source checked in findings/Q3 and M5 Checks; aggregation here is new and unreviewed'),('S2','CAMA commercial and condominium tables','DC Office of Tax and Revenue via DC GIS','Downloaded 2026-12-28',BU_+'Property_and_Land_WebMercator/MapServer/23 and /24','Completeness checked in findings/Q3 Check'),('S3','Tax system public extract (use code, owner, assessed improvement value)','DC Office of Tax and Revenue via DC GIS','Downloaded 2026-12-28',BU_+'Property_and_Land_WebMercator/MapServer/53','As S2. Owner names used only to sort federal, District and university property'),('S4','Pepco DC sales by rate schedule','Pepco filings, extracted by this programme','2022-2025','data/pepco-public/atlas/class_table_annual.csv (B07, B2-01)','Checked: findings/DB and DB2 Checks'),('S5','DC gas deliveries, commercial N3020DC2, residential N3010DC2; heat content','US EIA','2022-2025','https://www.eia.gov/dnav/ng/hist_xls/N3020DC2a.xls ; https://www.eia.gov/dnav/ng/hist_xls/N3010DC2a.xls ; https://www.eia.gov/dnav/ng/xls/NG_CONS_HEAT_DCU_SDC_A.xls','Fetched for this workbook; unchecked'),('S6','ComStock 2025 release 3 and ResStock 2025 release 1, DC baseline metadata','NREL (OEDI)','2018 weather','https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/2025/','ComStock file: comstock_amy2018_release_3/metadata_and_annual_results/by_state_and_county/full, DC, upgrade 0. Weather: .../weather/amy2018/<county>_2018.csv. Files used in synthesis checks; aggregation here is new and unchecked'),('S14','Form EIA-861M, sales by state and class, monthly','US EIA','2018, 2022-2025','https://www.eia.gov/electricity/data/eia861m/','Fetched earlier in this programme; unchecked'),('S15','Form EIA-861, 2024, Sales to Ultimate Customers (utility 15270)','US EIA','2024','https://www.eia.gov/electricity/data/eia861/zip/f8612024.zip','Fetched for this version; unchecked'),('S16','Daily weather, station USW00013743','NOAA','2018-2024','https://noaa-ghcn-pds.s3.amazonaws.com/csv.gz/by_station/USW00013743.csv.gz','Fetched earlier in this programme; degree days worked out here'),('S17','ComStock reference documentation 2025.3: section 2.4 (stock as it looked in 2018), 3.4.3 (weather)','NLR (formerly NREL)','2025','https://raw.githubusercontent.com/NatLabRockies/ComStock.github.io/main/assets/files/comstock_reference_documentation_2025_3.pdf','Weather point checked in methods/M4 Check'),('S7','CBECS 2018 tables C4, C14, C24','US EIA','2018','https://www.eia.gov/consumption/commercial/data/2018/ce/xls/c4.xlsx ; c14.xlsx ; c24.xlsx','Fetched for this workbook; unchecked. The research cites CBECS but gives no intensity figures'),('S8','GSA Federal Locations','GSA via DC GIS','2024-09-30',BU_+'Facility_and_Structure_WebMercator/MapServer/12','Area total matches findings/Q3 Check (53.8 million sq ft)'),('S10','Greenhouse Gas Reporting Program, 2023: facilities 1000088, 1006733, 1005679','US EPA','2023','https://www.epa.gov/system/files/other-files/2024-10/2023_data_summary_spreadsheets.zip ; https://www.epa.gov/system/files/other-files/2024-10/emissions_by_unit_and_fuel_type_c_d_aa.zip','Found by the independent check and read again for this revision; therms are worked out here'),('S11','Form EIA-923, 2024: plants 57788 and 63347','US EIA','2024','https://www.eia.gov/electricity/data/eia923/archive/xls/f923_2024.zip','Read by the independent check only'),('S12','EIA-176 instructions, "How to Report Type of Consumer"','US EIA','Form in force','https://www.eia.gov/survey/form/eia_176/instructions.pdf','Read by the independent check only'),('S13','Workbook S1, residential stock','This programme','2024 view','models/S1-residential-stock.xlsx, sheet Combine; analysis/S-combine/from_S1.json','Checked, then revised'),('S9','Model specification 2.1-2.4, 5.1-5.4, 6 (G2); recommendation; findings Q3, Q5, DB, DB2; methods M3, M4, M5','This programme','2026-12','synthesis/ ; findings/ ; methods/','Method and screens')]:
    for c,v in enumerate(x,1):put(ws,r,c,v,wrap=True)
    r+=1
for w in wb.worksheets:
    w.sheet_view.showGridLines=False;w.page_setup.orientation='landscape';w.page_setup.fitToWidth=1;w.page_setup.fitToHeight=0;w.sheet_properties.pageSetUpPr=openpyxl.worksheet.properties.PageSetupProperties(fitToPage=True)
wb.save(OUT);json.dump({k:v for k,v in A.items()},open(AGG.replace('.json','_addr.json'),'w'));print('saved',OUT)
