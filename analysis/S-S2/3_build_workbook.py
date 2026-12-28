"""Build models/S2 workbook with live formulas from agg.json (2_aggregate.py) and public tables.
Usage: python3 -I 3_build_workbook.py agg.json EIA_DIR REPO OUT.xlsx"""
import sys,json,csv,datetime
import openpyxl,pandas as pd
from openpyxl.styles import Font,PatternFill,Alignment,Border,Side
from openpyxl.utils import get_column_letter as CL
from openpyxl.chart import BarChart,Reference
AGG,EIA,REPO,OUT=sys.argv[1:5];R=json.load(open(AGG))
USES=['Office','Multifamily','K-12 school','College/university','Hospital and health','Hotel','Retail','Food service','Worship','Warehouse','District government','Federal','Other and mixed use']
BANDS=['Under 10,000','10,000-25,000','25,000-50,000','50,000 and over'];FU={'G':'Gas or oil heat seen','N':'No gas or oil heat seen','A':'All (not split)'}
wb=openpyxl.Workbook();wb.remove(wb.active)
S={n:wb.create_sheet(n) for n in['README','Inputs','Assumptions','1_Measured','2_Whole_stock','3_Unmeasured','4_Stock_energy','Calibration','Checks','Results','Sources']}
H=Font(bold=True,color='FFFFFF');HF=PatternFill('solid',fgColor='1F3A5F');T=Font(bold=True,size=14,color='1F3A5F');B=Font(bold=True);SEC=PatternFill('solid',fgColor='DCE6F1');INP=PatternFill('solid',fgColor='FFF2CC');PH=PatternFill('solid',fgColor='F8CBAD');G=Font(italic=True,color='666666');TOP=Border(top=Side(style='thin'))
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
ws=S['Inputs'];title(ws,'Inputs: source data','Aggregates only. No individual buildings, accounts or addresses. Source IDs are listed on Sources.');widths(ws,[36,26,26,16,16,16,16,16,16,16,18,18,16])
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
for s,d,g in[('R','Homes, individually metered','Residential'),('MMA','Apartments behind a master meter','Residential'),('GS ND','Small commercial, no demand charge','Commercial'),('GS LV','Commercial, low voltage','Commercial'),('GS 3A','Commercial, primary voltage','Commercial'),('MGT LV','Medium commercial, low voltage','Commercial'),('GT LV','Large commercial, low voltage','Commercial'),('GT 3A+3B','Largest customers, primary and high voltage','Commercial'),('TEMP','Temporary (construction) service','Not a building'),('RT','Metro (rapid transit) traction','Not a building'),('SL','Street lighting','Not a building'),('TS','Traffic signals','Not a building'),('TN','Telecommunications network','Not a building')]:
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
CB={'Office':'Office','Multifamily':None,'K-12 school':'Education','College/university':'Education','Hospital and health':'Health care','Hotel':'Lodging','Retail':'Mercantile','Food service':'Food service','Worship':'Religious worship','Warehouse':'Warehouse and storage','District government':'Public order and safety','Federal':'Office','Other and mixed use':'Public assembly'}
LT={'Office':'Office (3 sizes)','Multifamily':'ResStock, 5+ units','K-12 school':'Primary and secondary school','Hospital and health':'Hospital, outpatient','Hotel':'Small and large hotel','Retail':'Retail, strip mall, grocery','Food service':'Full and quick service','Warehouse':'Warehouse','Federal':'Office (3 sizes)'}
for k in USES:
    q=R['library'].get('Office' if k=='Federal' else k);a=CB[k];put(ws,r,1,k);put(ws,r,2,a or 'Not covered (homes)');put(ws,r,3,LT.get(k,'Not modelled'))
    if q:put(ws,r,4,q['kwh_all'],D1);put(ws,r,5,q['th_G'],D3)
    if a:
        for c,v in zip(range(6,13),[c14[a][2],c14[a][4],c14[a][6],c24[a][2],c4[a][2],c4[a][4],c4[a][6]]):put(ws,r,c,v,D1)
    r+=1
LB=(r0,r-1);r+=1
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
ws.freeze_panes='A4'
INR=lambda c,rg:f"Inputs!${c}${rg[0]}:${c}${rg[1]}"
# ======================= ASSUMPTIONS
ws=S['Assumptions'];title(ws,'Assumptions: every judgment in one place','Yellow cells are for you to change. Orange cells are placeholders that need data. J = judgment; E = estimated from data.');widths(ws,[52,18,12,12,10,80])
r=4;head(ws,r,['Assumption','Value','Low','High','Label','Basis']);r+=1
def asm(k,l,v,lo,hi,lab,basis,fmt=None,ph=False):
    global r
    put(ws,r,1,l,wrap=True);put(ws,r,2,v,fmt,fill=PH if ph else INP);put(ws,r,3,lo,fmt);put(ws,r,4,hi,fmt);put(ws,r,5,lab);put(ws,r,6,basis,wrap=True);A[k]=f'Assumptions!$B${r}';r+=1
asm('yr','Control year for billed sales (2022-2025)',2024,2022,2025,'J','Same year as the measured layer. Set to 2025 to compare with the 10.2 TWh control total; measured energy stays 2024')
asm('on','Apply the calibration factor to modelled energy (1 = yes, 0 = no)',1,0,1,'J','Measured buildings are never scaled (specification 2.3)')
asm('fmin','Lowest calibration factor allowed',0.5,None,None,'J','Specification 5.3(3)',D2);asm('fmax','Highest calibration factor allowed',2.0,None,None,'J','Specification 5.3(3)',D2)
asm('flat','Electricity inside a flat billed on residential schedules (kWh per unit per year)',4662,3500,6000,'J','Billed use per master-metered flat in 2024 (S4: 242.1 GWh over 51,932 flats). Applied to all flats because no split of individually metered flats is public. Includes some common areas',I0)
asm('infra','Water, wastewater and utility plants on commercial schedules (kWh)',200e6,180e6,220e6,'E','Benchmarking records of fewer than five plants, 2018-2023 (197-212 GWh), rounded and shown as one figure. The largest plant has no 2024 record, so 2023 is carried forward',I0)
asm('metro','Metro stations, offices and yards on commercial schedules, beyond the assessor floor area (kWh)',0,0,100e6,'J','NEEDS DATA. Metro traction has its own schedule and is excluded; station use on commercial schedules is not public. The high value is a placeholder, not an estimate',I0,True)
asm('gascom','Share of apartment-building gas billed as commercial',0,0,1,'J','NEEDS CONFIRMATION from Washington Gas. Set to 0 to agree with workbook S1 (Calibration, part E), which infers that EIA counts group-metered apartment gas as residential. An inference, not a published rule',P,True)
asm('fdh','Federal floor area on district steam',0.6,0.3,0.8,'J',"NEEDS DATA from GSA and the Architect of the Capitol. Set so that steam-heated area is near ComStock's 20% of DC commercial floor area (see Calibration)",P,True)
asm('fdk','District heat per steam-heated federal sq ft (kBtu/sq ft)',round(R['comstock_district']['kbtu_sf'],1),round(R['comstock_district']['kbtu_sf'],1),60.6,'J','NEEDS DATA. Low and value: ComStock. High: the 12 benchmarked steam buildings, mostly hospitals',D1,True)
asm('gc','Scale modelled gas to billed gas (1 = yes, 0 = no)',0,0,1,'J','Specification 5.3(6): do not scale commercial gas; report the rest as unexplained')
r+=1;sec(ws,r,'Which intensity each use takes',6);r+=1
head(ws,r,['Building use','Regression line used','Fitted? (Y/N)','Measured type for the average','','Basis']);r+=1;PX0=r
for k in USES:
    fit='N' if k in('Food service',) else 'Y';px='Office' if k=='Federal' else ('Pooled' if k=='Food service' else k)
    put(ws,r,1,k);put(ws,r,2,px,fill=INP);put(ws,r,3,fit,fill=INP);put(ws,r,4,px if k!='Food service' else 'None');put(ws,r,6,{'Federal':'No federal building reports. Office line borrowed; all federal energy is U','Food service':'Only 3 usable records. Mean of library and national survey used instead'}.get(k,f"{R['fit_n'].get(k,0)} usable 2024 records of 10,000+ sq ft"));r+=1
PX=(PX0,r-1)
put(ws,r,1,'Rule (specification 2.2): at 25,000 sq ft and over use the regression; below 25,000 use the middle value of regression, measured type average, and library (or national survey where the library has no such type).',font=G);r+=2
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
for k,l,v in(('g2e','Electricity bias, 25,000-50,000 sq ft',R['stat_e']['size_25-50k']['reg_bias']),('g2g','Gas bias, 25,000-50,000 sq ft',R['stat_g']['size_25-50k']['reg_bias']),('g2s','Electricity bias, 10,000-25,000 sq ft (89 records; band stays U)',R['stat_e']['size_10-25k']['reg_bias'])):
    put(ws,r,1,l);put(ws,r,2,v,P);A[k]=f'Assumptions!$B${r}';r+=1
ws.freeze_panes='A5'
AR=lambda c,rg:f"Assumptions!${c}${rg[0]}:${c}${rg[1]}"
# ======================= 1_MEASURED
ws=S['1_Measured'];title(ws,'Step 1. Measured layer: benchmarked buildings','Provenance M throughout. Year 2024, with 2023 or 2022 records where 2024 failed the screen. Site energy.');widths(ws,[24,18,24,10,16,17,15,17,12,12,12,12,12,12,12])
r=4;head(ws,r,['Building use','Size band (sq ft)','Main heating fuel','Records','Floor area (sq ft)','Grid electricity (kWh)','Gas (therms)','Other energy (kBtu)','Electricity (kWh/sq ft)','Gas (therms/sq ft)','Site intensity, area-weighted (kBtu/sq ft)','Lower quartile (kBtu/sq ft)','Median (kBtu/sq ft)','Upper quartile (kBtu/sq ft)','Flag']);r+=1;m0=r
for i in range(MS[0],MS[1]+1):
    for c in range(1,9):put(ws,r,c,f'=Inputs!{CL(c)}{i}',I0 if c>3 else None)
    put(ws,r,9,f'=F{r}/E{r}',D1);put(ws,r,10,f'=G{r}/E{r}',D3);put(ws,r,11,f'=(F{r}*{A["kb"]}+G{r}*{A["kt"]}+H{r})/E{r}',D1)
    for c,s in((12,'I'),(13,'J'),(14,'K')):put(ws,r,c,f'=Inputs!{s}{i}',D1)
    put(ws,r,15,'M');r+=1
M1=(m0,r-1);put(ws,r,1,'Total',font=B)
for c in range(4,9):put(ws,r,c,f'=SUM({CL(c)}{m0}:{CL(c)}{r-1})',I0,B)
put(ws,r,9,f'=F{r}/E{r}',D1,B);put(ws,r,10,f'=G{r}/E{r}',D3,B);put(ws,r,11,f'=(F{r}*{A["kb"]}+G{r}*{A["kt"]}+H{r})/E{r}',D1,B);A['m1t']=r;r+=2
MR=lambda c:f"'1_Measured'!${c}${M1[0]}:${c}${M1[1]}"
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
BUI=lambda c,k:f"INDEX('1_Measured'!${c}${BU[0]}:${c}${BU[1]},MATCH({k},'1_Measured'!$A${BU[0]}:$A${BU[1]},0))"
r+=1;put(ws,r,1,'District heat',font=B);put(ws,r,4,f'={A["dh_dn"]}',I0);put(ws,r,5,f'={A["dh_da"]}',I0);put(ws,r,8,f'={A["dh_dk"]}',I0);put(ws,r,11,f'=H{r}/E{r}',D1);put(ws,r,12,'kBtu of district heat per sq ft, 12 buildings, mostly hospital area. Too few to split by use.',font=G);A['dhr']=r
# ======================= 2_WHOLE_STOCK
ws=S['2_Whole_stock'];title(ws,'Step 2. Whole stock: floor area and how much of it is measured','Measured area is as reported to DOEE; unmeasured area is the assessor'+chr(39)+'s. Year: 2024 reports; assessor records downloaded 28 December 2026.');widths(ws,[24,18,12,14,17,17,17,12,17,12])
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
put(ws,r,1,'Unmeasured floor area by the bridge',font=B);put(ws,r,6,f'=SUM(F{r-3}:F{r-1})',I0,B);A['brt']=f"'2_Whole_stock'!$F${r}";r+=1
put(ws,r,1,'Benchmarked area as reported, against the assessor area of the same properties');put(ws,r,6,f"=E{A['w2t']}/{A['br_ac']}",D2);r+=2
put(ws,r,1,'Federal buildings: assessor records cover the floor area. No federal-owned building reports energy, so all federal energy is modelled and flagged U. GSA-leased space is inside private offices.',font=G);r+=1
put(ws,r,1,'Two open stadiums, wastewater and water plants, garages and houses are outside this floor area.',font=G);ws.freeze_panes='C5'
# ======================= 3_UNMEASURED
ws=S['3_Unmeasured'];title(ws,'Step 3. Unmeasured buildings: regression, with the type average beside it','C = regression in a tested size band (25,000 sq ft and over, a use that reports). U = untested: under 25,000 sq ft, federal, or food service. Before calibration.');widths(ws,[24,18,11,16,11,11,13]+[13]*22)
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
    put(ws,r,15,f'=IF({px("C")}="N",AVERAGE(N{r},{lb("F")}),IF({big},L{r},MEDIAN(L{r},M{r},N{r})))',D1)
    put(ws,r,16,f'=IF({px("C")}="N","library and survey mean",IF({big},"regression","middle of three"))')
    put(ws,r,17,f'=IF(AND({big},{px("C")}="Y",A{r}<>"Federal"),"C","U")')
    put(ws,r,18,f'=D{r}*O{r}',I0);put(ws,r,19,f'=D{r}*IF({px("C")}="N",MIN(N{r},{lb("F")}),MIN(L{r},M{r},N{r}))',I0);put(ws,r,20,f'=D{r}*IF({px("C")}="N",MAX(N{r},{lb("F")}),MAX(L{r},M{r},N{r}))',I0)
    put(ws,r,21,f'=IF({px("C")}="N",R{r},R{r}*I{r}*J{r}/L{r})',I0)
    put(ws,r,22,f'=IF({px("C")}="N","",EXP({A["g_intercept"]}+{gL("B",f"$G{r}")}+({A["g_lnA"]}+{gL("C",f"$G{r}")})*E{r}+{A["g_vintage"]}*F{r})*{gL("D",f"$G{r}")})',D3)
    put(ws,r,23,f'=IF({px("C")}="N","",{BUI("M",f"$G{r}")})',D3)
    put(ws,r,24,f'=IF({lb("E")}>0,{lb("E")},{lb("I")}*{A["hc"]}/100000)',D3)
    put(ws,r,25,f'=IF({px("C")}="N",AVERAGE(X{r},{lb("I")}*{A["hc"]}/100000),IF({big},V{r},MEDIAN(V{r},W{r},X{r})))',D3)
    put(ws,r,26,f'=D{r}*(I{r}*Y{r}+(1-I{r})*{A["gnh"]})',I0);put(ws,r,27,f'=D{r}*H{r}*{A["fdk"]}',I0)
    put(ws,r,28,f'=IF({px("C")}="N",R{r},D{r}*M{r})',I0);put(ws,r,29,f'=IF({px("C")}="N","",L{r}/M{r}-1)',P);r+=1
U3=(u0,r-1);put(ws,r,1,'Total',font=B)
for c in(3,4,18,19,20,21,26,27,28):put(ws,r,c,f'=SUM({CL(c)}{u0}:{CL(c)}{r-1})',I0,B)
A['u3t']=r;r+=1
for f in'CU':
    put(ws,r,1,f'Flag {f}')
    for c in(3,4,18,19,20,26,27,28):put(ws,r,c,f'=SUMIFS({CL(c)}{u0}:{CL(c)}{U3[1]},Q{u0}:Q{U3[1]},"{f}")',I0)
    A['u3'+f]=r;r+=1
put(ws,r,1,'Low and high take the lowest and highest of the three methods in every row at once. They bracket the choice of method, not the true error, and floor-area error is not included.',font=G);r+=1
put(ws,r,1,'Library intensities use 2018 weather and national survey intensities are US averages; measured and regression values are 2024 DC.',font=G);ws.freeze_panes='C5'
UR=lambda c:f"'3_Unmeasured'!${c}${U3[0]}:${c}${U3[1]}"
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
line('All billed sales, Pepco DC','='+'+'.join(sg(g) for g in('Residential','Commercial','Not a building')),key='c_all',note='10.2 TWh in 2025')
line('Less: residential schedules (R and MMA)','='+sg('Residential'),key='c_res',note='Homes and flats billed as homes: workbook S1')
line('Less: Metro traction, street lights, signals, telecoms, temporary service','='+sg('Not a building'),key='c_nb',note='Separate schedules, so excluded from both sides')
line('Commercial schedules: control total for this workbook',f"={A['c_all']}-{A['c_res']}-{A['c_nb']}",bold=True,key='c_com')
r+=1;sec(ws,r,'Apartments: the part of their electricity that is billed as homes (kWh)',5);r+=1
line('Floor area per flat, benchmarked buildings (sq ft)',f"={A['mf_ua']}/{A['mf_uk']}",I0,key='sfM');line('Floor area per flat, unmeasured buildings (sq ft)',f"={A['mf_na']}/{A['mf_nk']}",I0,key='sfU')
sU=lambda c,k:f"SUMIFS({UR(c)},{UR('A')},\"{k}\")";sM=lambda c,k:f"SUMIFS({MR(c)},{MR('A')},\"{k}\")"
line('Flats, benchmarked buildings (estimate)',f"={sM('E','Multifamily')}/{A['sfM']}",key='flM');line('Flats, unmeasured buildings (estimate)',f"={sU('D','Multifamily')}/{A['sfU']}",key='flU',note='About 376,500 billed homes of all kinds in 2025 (specification 5.1)')
line('In-unit electricity billed as homes, benchmarked buildings',f"={A['flM']}*{A['flat']}",key='iuM');line('In-unit electricity billed as homes, unmeasured buildings',f"={A['flU']}*{A['flat']}",key='iuU',note='Owned by workbook S1; removed here to avoid double counting')
r+=1;sec(ws,r,'Electricity: before calibration (kWh, on commercial schedules)',5);r+=1
line('Measured, all buildings except apartments (M)',f"='1_Measured'!F{A['m1t']}-{sM('F','Multifamily')}",key='mN');line('Measured apartments, common-area and central-plant part (M)',f"={sM('F','Multifamily')}-{A['iuM']}",key='mA')
line('Modelled, tested band (C), all buildings except apartments',f"=SUMIFS({UR('R')},{UR('Q')},\"C\")-SUMIFS({UR('R')},{UR('Q')},\"C\",{UR('A')},\"Multifamily\")",key='uC')
line('Modelled, untested (U), federal',f"={sU('R','Federal')}",key='uF')
line('Modelled, untested (U), other',f"=SUMIFS({UR('R')},{UR('Q')},\"U\")-SUMIFS({UR('R')},{UR('Q')},\"U\",{UR('A')},\"Multifamily\")-{A['uF']}",key='uO')
line('Modelled apartments (C and U), whole building',f"={sU('R','Multifamily')}",key='uA')
line('Modelled apartments, common-area and central-plant part',f"={A['uA']}-{A['iuU']}",key='uAc')
line('Sum on commercial schedules, before calibration',f"={A['mN']}+{A['mA']}+{A['uC']}+{A['uF']}+{A['uO']}+{A['uAc']}",bold=True,key='pre')
line('Billed minus modelled, before calibration',f"={A['c_com']}-{A['pre']}",bold=True,key='res0');line('Same, as a share of the control total',f"={A['res0']}/{A['c_com']}",P,key='res0p')
r+=1;sec(ws,r,'Electricity: where the residual goes (kWh)',5);r+=1
line('Water, wastewater and utility plants (not buildings)',f"={A['infra']}",key='rI',note='Assigned from Assumptions');line('Metro stations and yards on commercial schedules',f"={A['metro']}",key='rM',note='Placeholder: needs data')
line('Left for unbenchmarked small buildings, federal and other modelled buildings to absorb',f"={A['res0']}-{A['rI']}-{A['rM']}",key='rL',note='Losses are not an item: billed sales are at the meter')
line('Factor that would close it exactly',f"=({A['c_com']}-{A['mN']}-{A['mA']}-{A['rI']}-{A['rM']}+{A['iuU']})/({A['uC']}+{A['uF']}+{A['uO']}+{A['uA']})",D3,key='fr')
line('Factor applied to C and U electricity',f"=IF({A['on']}=1,MAX({A['fmin']},MIN({A['fmax']},{A['fr']})),1)",D3,bold=True,key='f',note='Limits from Assumptions. In-unit use of flats is held fixed')
r+=1;sec(ws,r,'Electricity: after calibration (kWh)',5);r+=1
head(ws,r,['Layer','Before','After','Change','']);r+=1;c0=r
def ba(l,a,f,k):
    global r
    put(ws,r,1,l);put(ws,r,2,f'={a}',I0);put(ws,r,3,f,I0);put(ws,r,4,f'=C{r}-B{r}',I0);A[k]=f'Calibration!$C${r}';r+=1
ba('Measured (M): never scaled',f"{A['mN']}+{A['mA']}",f"={A['mN']}+{A['mA']}",'aM');ba('Modelled, tested band (C), not apartments',A['uC'],f"={A['uC']}*{A['f']}",'aC');ba('Modelled, federal (U)',A['uF'],f"={A['uF']}*{A['f']}",'aF');ba('Modelled, other untested (U)',A['uO'],f"={A['uO']}*{A['f']}",'aO');ba('Modelled apartments, common part',A['uAc'],f"={A['uA']}*{A['f']}-{A['iuU']}",'aA');ba('Water, wastewater and utility plants',A['rI'],f"={A['rI']}",'aI');ba('Metro stations and yards',A['rM'],f"={A['rM']}",'aS')
put(ws,r,1,'Sum',font=B);put(ws,r,2,f'=SUM(B{c0}:B{r-1})',I0,B);put(ws,r,3,f'=SUM(C{c0}:C{r-1})',I0,B);A['aT']=f'Calibration!$C${r}';r+=1
put(ws,r,1,'Unexplained residual (billed minus sum)',font=B);put(ws,r,2,f"={A['c_com']}-B{r-1}",I0,B);put(ws,r,3,f"={A['c_com']}-C{r-1}",I0,B);A['aR']=f'Calibration!$C${r}';r+=1
put(ws,r,1,'The match is bookkeeping, not proof: the factor is solved from the control total. It is only informative because it is close to or far from 1.',font=G);r+=2
sec(ws,r,'How the factor moves with the assumptions (each changed alone)',5);r+=1;head(ws,r,['Case','Factor','','','']);r+=1
ff=lambda com=A['c_com'],inf=A['rI'],met=A['rM'],fl=A['flat'],den=None:f"=({com}-{A['mN']}-({sM('F','Multifamily')}-{A['flM']}*{fl})-{inf}-{met}+{A['flU']}*{fl})/({den or A['uC']+'+'+A['uF']+'+'+A['uO']+'+'+A['uA']})"
def alt(k,c):return f"Assumptions!${c}${A[k].split('$')[-1]}"
Y25=f"SUMPRODUCT((Inputs!$C${SCH[0]}:$C${SCH[1]}=\"Commercial\")*Inputs!$G${SCH[0]}:$G${SCH[1]})"
for l,f in(('In-flat use at the low value',ff(fl=alt('flat','C'))),('In-flat use at the high value',ff(fl=alt('flat','D'))),('Metro stations at the high placeholder',ff(met=alt('metro','D'))),('All modelled rows at the lowest of the three methods',ff(den=f"'3_Unmeasured'!S{A['u3t']}")),('All modelled rows at the highest of the three methods',ff(den=f"'3_Unmeasured'!T{A['u3t']}")),('Type averages in place of the regression',ff(den=f"'3_Unmeasured'!AB{A['u3t']}")),('2025 sales against 2024 measured energy',ff(com=Y25))):
    put(ws,r,1,l);put(ws,r,2,f,D2);r+=1
A['alt25']=f'Calibration!$B${r-1}'
r+=1;sec(ws,r,'Gas (therms)',5);r+=1
GY=f"MATCH({A['yr']},Inputs!$D${GYR}:$G${GYR},0)"
line('Commercial gas sales, EIA',f"=INDEX(Inputs!$D${A['gas_Commercial']}:$G${A['gas_Commercial']},{GY})*{A['hc']}*10",key='gC',note='Million cubic feet x Btu per cubic foot x 10 = therms. Heat content is the 2024 value')
line('Measured gas, all buildings except apartments (M)',f"='1_Measured'!G{A['m1t']}-{sM('G','Multifamily')}",key='gmN');line('Measured apartment gas billed as commercial (M x assumed share)',f"={sM('G','Multifamily')}*{A['gascom']}",key='gmA')
line('Modelled gas, all buildings except apartments (C and U)',f"='3_Unmeasured'!Z{A['u3t']}-{sU('Z','Multifamily')}",key='guN');line('Modelled apartment gas billed as commercial (x assumed share)',f"={sU('Z','Multifamily')}*{A['gascom']}",key='guA')
line('Unexplained gas, before any scaling (billed minus the sum)',f"={A['gC']}-{A['gmN']}-{A['gmA']}-{A['guN']}-{A['guA']}",bold=True,key='gR',note='Likely holds the steam plants that heat federal buildings, campus plants not benchmarked, cogeneration, and restaurant tenants. Not split: no source')
line('Unexplained share of commercial gas sales',f"={A['gR']}/{A['gC']}",P,key='gRp')
line('Factor applied to C and U gas',f"=IF({A['gc']}=1,MAX({A['fmin']},MIN({A['fmax']},({A['gC']}-{A['gmN']}-{A['gmA']})/({A['guN']}+{A['guA']}))),1)",D3,key='gf',note='1.0 by default: the specification does not scale commercial gas')
r+=1;sec(ws,r,'District heat (kBtu)',5);r+=1
line('Control total: steam sold by the federal and Capitol plants','needs data',None,note='No public figure found in the research. Ask GSA (heating operations) and the Architect of the Capitol')
line('Measured district heat (M)',f"={A['dh_dk']}",key='dM');line('Modelled federal steam (U, placeholder)',f"='3_Unmeasured'!AA{A['u3t']}",key='dU')
line('Steam-heated floor area, measured plus assumed (sq ft)',f"={A['dh_da']}+{sU('D','Federal')}*{A['fdh']}",key='dA');line('Its share of floor area outside apartments',f"={A['dA']}/('2_Whole_stock'!G{A['w2t']}-SUMIFS('2_Whole_stock'!$G${W2[0]}:$G${W2[1]},'2_Whole_stock'!$A${W2[0]}:$A${W2[1]},\"Multifamily\"))",P,key='dS',note='ComStock: about 20% of DC commercial floor area')
# ======================= 4_STOCK_ENERGY
ws=S['4_Stock_energy'];title(ws,'Step 4. Stock energy by segment, after calibration','Measured (M) plus modelled (C or U). Site energy, 2024. Set the calibration switch on Assumptions to 0 to see the uncalibrated stock.');widths(ws,[24,18,24,11,16,16,16,17,17,17,15,15,15,16,16,18,12,12,12,10])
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
SR=lambda c:f"'4_Stock_energy'!${c}${S4[0]}:${c}${S4[1]}";ST=lambda c:f"'4_Stock_energy'!${c}${A['s4t']}"
# ======================= RESULTS
ws=S['Results'];title(ws,'Results: DC commercial, institutional and multifamily stock, 2024','After calibration. M measured, C calibrated from a tested size band, U untested. Apartments are whole-building energy.');widths(ws,[30,20,24,17,17,17,17,17,14,14,14,14])
r=4;sec(ws,r,'Headlines',12);r+=1
def hl(l,f,fmt,flag,key=None):
    global r
    put(ws,r,1,l);put(ws,r,4,f,fmt,B);put(ws,r,5,flag,font=G)
    if key:A[key]=f'Results!$D${r}'
    r+=1
hl('Floor area (million sq ft)',f"={ST('G')}/1E6",D1,'M and assessor');hl('Share of floor area benchmarked',f"={ST('E')}/{ST('G')}",P,'')
hl('Electricity (GWh)',f"={ST('J')}/1E6",I0,'M+C+U');hl('Gas (million therms)',f"={ST('M')}/1E6",D1,'M+C+U; excludes unexplained gas')
hl('District heat (billion kBtu)',f"=({A['dM']}+{A['dU']})/1E9",D2,'Measured part M; federal part is a placeholder, U');hl('Factor applied to modelled electricity',f"={A['f']}",D2,'1.0 = the model already matched billed sales')
hl('Unexplained commercial gas (million therms)',f"={A['gR']}/1E6",D1,'Not assigned to any building')
r+=1;sec(ws,r,'How much is measured (site energy excludes unexplained gas)',12);r+=1
head(ws,r,['Layer','','','Floor area (million sq ft)','Electricity (GWh)','Share of electricity','Gas (million therms)','Share of gas','Site energy (TBtu = billion kBtu)','Share of site energy']);r+=1;l0=r
for f,l in(('M','M: benchmarked'),('C','C: regression, tested size band'),('U','U: untested band, federal, food service')):
    put(ws,r,1,l)
    if f=='M':v=[f"={ST('E')}/1E6",f"={ST('H')}/1E6",f"={ST('K')}/1E6",f"=({ST('H')}*{A['kb']}+{ST('K')}*{A['kt']}+{ST('N')})/1E9"]
    else:
        q=lambda c:f"SUMIFS({SR(c)},{SR('T')},\"{f}\")";v=[f"={q('F')}/1E6",f"={q('I')}/1E6",f"={q('L')}/1E6",f"=({q('I')}*{A['kb']}+{q('L')}*{A['kt']}+{q('O')})/1E9"]
    put(ws,r,4,v[0],D1);put(ws,r,5,v[1],I0);put(ws,r,7,v[2],D1);put(ws,r,9,v[3],D2);r+=1
put(ws,r,1,'Total',font=B);[put(ws,r,c,f'=SUM({CL(c)}{l0}:{CL(c)}{r-1})',f,B) for c,f in((4,D1),(5,I0),(7,D1),(9,D2))]
for i in range(l0,r+1):put(ws,i,6,f'=E{i}/E${r}',P);put(ws,i,8,f'=G{i}/G${r}',P);put(ws,i,10,f'=I{i}/I${r}',P)
A['lay']=(l0,r);r+=2
A['tab']={}
for lab,items,col,k in(('By building use',USES,'A','use'),('By size band (chart data)',BANDS,'B','band'),('By main heating fuel (cells too small to split are shown as "not split")',list(FU.values()),'C','fuel')):
    sec(ws,r,lab,12);r+=1;head(ws,r,[lab.split('(')[0].replace('By ','').strip().capitalize(),'','','Floor area (million sq ft)','Share of floor area benchmarked','Electricity (GWh)','Gas (million therms)','Site energy (TBtu = billion kBtu)','Electricity (kWh/sq ft)','Gas (therms/sq ft)','Site energy (kBtu/sq ft)','Share of electricity measured']);r+=1;t0=r
    for x in items:
        put(ws,r,1,x);q=lambda c:f"SUMIFS({SR(c)},{SR(col)},$A{r})"
        for c,f,m in((4,f"={q('G')}/1E6",D1),(5,f"={q('E')}/{q('G')}",P),(6,f"={q('J')}/1E6",I0),(7,f"={q('M')}/1E6",D1),(8,f"={q('P')}/1E9",D2),(9,f"={q('J')}/{q('G')}",D1),(10,f"={q('M')}/{q('G')}",D3),(11,f"={q('P')}/{q('G')}",D1),(12,f"={q('H')}/{q('J')}",P)):put(ws,r,c,f,m)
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
sec(ws,r,'Low and high for modelled electricity, before calibration (GWh)',12);r+=1;head(ws,r,['Layer','','','Low','Used','High','After calibration']);r+=1
for f in'CU':
    n=A['u3'+f];put(ws,r,1,f'Modelled, flag {f}');put(ws,r,4,f"='3_Unmeasured'!S{n}/1E6",I0);put(ws,r,5,f"='3_Unmeasured'!R{n}/1E6",I0);put(ws,r,6,f"='3_Unmeasured'!T{n}/1E6",I0);put(ws,r,7,f"=SUMIFS({SR('I')},{SR('T')},\"{f}\")/1E6",I0);r+=1
put(ws,r,1,'Low and high are the lowest and highest of regression, type average and library in every row. Not a confidence interval.',font=G);r+=2
sec(ws,r,'Stock table',12);r+=1;head(ws,r,['Building use','Size band (sq ft)','Main heating fuel','Total floor area (sq ft)','Share benchmarked','Electricity (kWh)','Gas (therms)','Site energy (kBtu)','Electricity (kWh/sq ft)','Gas (therms/sq ft)','Site energy (kBtu/sq ft)','Provenance']);r+=1;a0=r
for i in range(S4[0],S4[1]+1):
    q=lambda c:f"='4_Stock_energy'!{c}{i}"
    for c,s,m in((1,'A',None),(2,'B',None),(3,'C',None),(4,'G',I0),(6,'J',I0),(7,'M',I0),(8,'P',I0),(9,'Q',D1),(10,'R',D3),(11,'S',D1)):put(ws,r,c,q(s),m)
    put(ws,r,5,f"='4_Stock_energy'!E{i}/'4_Stock_energy'!G{i}",P);put(ws,r,12,f"=IF('4_Stock_energy'!E{i}=0,'4_Stock_energy'!T{i},IF('4_Stock_energy'!F{i}=0,\"M\",\"M + \"&'4_Stock_energy'!T{i}))");r+=1
A['st']=(a0,r-1);put(ws,r,1,'Total',font=B);[put(ws,r,c,f'=SUM({CL(c)}{a0}:{CL(c)}{r-1})',I0,B) for c in(4,6,7,8)];ws.freeze_panes='A4'
# ======================= CHECKS
ws=S['Checks'];title(ws,'Checks: reconciliations that must hold');widths(ws,[78,20,20,18,12,60])
r=3;head(ws,r,['Check','This','Should equal, or limit','Gap','Result','Note']);r+=1;k0=r
def ck(l,a,b,tol,note='',fmt=I0,mode='rel'):
    global r
    put(ws,r,1,l,wrap=True);put(ws,r,2,a,fmt);put(ws,r,3,b,fmt)
    if mode=='rel':put(ws,r,4,f'=IF(C{r}=0,B{r}-C{r},B{r}/C{r}-1)','0.000%');t=f'=IF(ABS(D{r})<={tol},"PASS","FAIL")'
    elif mode=='max':put(ws,r,4,f'=B{r}-C{r}',fmt);t=f'=IF(B{r}<=C{r},"PASS","FLAG")'
    elif mode=='min':put(ws,r,4,f'=B{r}-C{r}',fmt);t=f'=IF(B{r}>=C{r},"PASS","FAIL")'
    put(ws,r,5,t,font=B);put(ws,r,6,note,font=G,wrap=True);r+=1
ck('Floor area: benchmarked + unmeasured = total',f"='1_Measured'!E{A['m1t']}+'3_Unmeasured'!D{A['u3t']}",f"={ST('G')}",1e-6)
ck('Floor area: unmeasured layer = assessor total less covered lots plus moved cells',f"='3_Unmeasured'!D{A['u3t']}",f"={A['brt']}",1e-4,'Independent of the segment table')
ck('Properties: benchmarked + unmeasured = step 2 total',f"='1_Measured'!D{A['m1t']}+'3_Unmeasured'!C{A['u3t']}",f"='2_Whole_stock'!C{A['w2t']}+'2_Whole_stock'!D{A['w2t']}",1e-9)
l0,lt=A['lay']
ck('Electricity: M + C + U = stock total (GWh)',f'=SUM(Results!E{l0}:E{lt-1})',f"={ST('J')}/1E6",1e-6)
ck('Gas: M + C + U = stock total (million therms)',f'=SUM(Results!G{l0}:G{lt-1})',f"={ST('M')}/1E6",1e-6,fmt=D1)
ck('Site energy: M + C + U = stock total (billion kBtu)',f'=SUM(Results!I{l0}:I{lt-1})',f"={ST('P')}/1E9",1e-6,fmt=D2)
ck('Measured electricity in the stock table = measured layer (nothing scaled)',f"={ST('H')}",f"='1_Measured'!F{A['m1t']}",1e-9)
ck('Calibrated electricity + stated residual items + unexplained = control total',f"={A['aT']}+{A['aR']}",f"={A['c_com']}",1e-9)
ck('Unexplained electricity after calibration, share of control total (limit 2%)',f"=ABS({A['aR']}/{A['c_com']})",'=0.02',0,'Fails if the factor hits its limits, or if the switch is off',P,'max')
ck('Calibrated stock less in-flat use + plants + Metro + unexplained = control total',f"={ST('J')}-{A['iuM']}-{A['iuU']}+{A['rI']}+{A['rM']}+{A['aR']}",f"={A['c_com']}",1e-6,'Ties the stock table to the Calibration sheet')
ck('Billed sales by schedule = EIA total for DC, 2025 (kWh)',f"=Inputs!G{A['sch_total']}",'=10237900000',0.01,'EIA-861M, 10,237.9 GWh (data/pepco-public/atlas/reconciliation_2025.csv)')
ck('Gas: measured + modelled + unexplained = commercial sales (therms)',f"={A['gmN']}+{A['gmA']}+{A['guN']}+{A['guA']}+{A['gR']}",f"={A['gC']}",1e-9)
ck('Unexplained share of commercial gas (flag above 25%, a judgment)',f"=ABS({A['gRp']})",'=0.25',0,'Not forced to fit',P,'max')
ck('Smallest benchmarked count in any segment shown',f"=MIN('1_Measured'!D{M1[0]}:D{M1[1]})",'=5',0,'No segment under five buildings',I0,'min')
ck('Smallest unmeasured property count in any segment shown',f"=MIN('3_Unmeasured'!C{U3[0]}:C{U3[1]})",'=5',0,f"{R['small_unmeasured']['properties']} properties ({R['small_unmeasured']['area']/1e6:.1f} million sq ft) in cells under five were moved to Other and mixed use",I0,'min')
ck('Screened out + usable = records, 2018-2024',f"=SUM(Inputs!D{A['scr'][0]}:J{A['scr'][1]})+SUM(Inputs!D{A['scr_use']}:J{A['scr_use']})",f"=SUM(Inputs!D{A['scr_rec']}:J{A['scr_rec']})",1e-9)
ck('Size trial, electricity bias at 25,000-50,000 sq ft within 10%',f"=ABS({A['g2e']})",'=0.1',0,'Trial on 2024 records, trained on 50,000+. Not the gate itself, which needs the 2025 records',P,'max')
ck('Size trial, gas bias at 25,000-50,000 sq ft within 10%',f"=ABS({A['g2g']})",'=0.1',0,'As above',P,'max')
ck('Size trial, electricity bias at 10,000-25,000 sq ft within 10%',f"=ABS({A['g2s']})",'=0.1',0,'Fails, so everything under 25,000 sq ft stays U',P,'max')
bp=sum(v for k,v in R['bldg_pred'].items() if k.split('|')[0] not in('Food service','Federal') and k.split('|')[1] in BANDS[2:])
ck('Segment-average formula against building-by-building prediction, C rows (kWh)',f"='3_Unmeasured'!R{A['u3C']}",bp,0.05,'Second figure computed in Python with the same coefficients; tests the shortcut of using one mean size per segment')
ck('Benchmarked floor area not matched to an assessor property, share of total (limit 3%)',f"={A['br_mm']}/{ST('G')}",'=0.03',0,'If all of it were counted twice, floor area would be overstated by this share',P,'max')
ck('Flats estimated here against all billed homes, 2025',f"={A['flM']}+{A['flU']}",'=376497',0,'Must be below the city total (specification 5.1), which includes houses',I0,'max')
ck('In-flat electricity against all residential billed sales',f"={A['iuM']}+{A['iuU']}",f"={A['c_res']}",0,'Must be below residential sales, which include houses',I0,'max')
KE=r-1;r+=1
sec(ws,r,'Intensity against the national survey (CBECS 2018, all US). FLAG means outside half to double the survey mean, or outside its quartiles where noted. It does not mean wrong',6);r+=1
head(ws,r,['Building use','Measured or used, site energy (kBtu/sq ft)','CBECS mean (kBtu/sq ft)','Ratio','Result','CBECS quartiles (kBtu/sq ft)']);r+=1;z0=r
for i,k in enumerate(USES):
    if k=='Multifamily':continue
    li=LB[0]+i;put(ws,r,1,k);put(ws,r,2,f"=SUMIFS({SR('P')},{SR('A')},$A{r})/SUMIFS({SR('G')},{SR('A')},$A{r})",D1);put(ws,r,3,f'=Inputs!J{li}',D1);put(ws,r,4,f'=B{r}/C{r}',D2);put(ws,r,5,f'=IF(AND(D{r}>=0.5,D{r}<=2),"PASS","FLAG")',font=B);put(ws,r,6,f'=TEXT(Inputs!K{li},"0")&" to "&TEXT(Inputs!L{li},"0")');r+=1
put(ws,r,1,'Apartments are not in CBECS. ResStock electricity for DC 5+ unit buildings is in-unit only, so it is not a like-for-like test.',font=G);Z=(z0,r-1);r+=2
sec(ws,r,'Overlap with workbook S1 (homes)',6);r+=1
put(ws,r,1,'Rule: S2 owns the whole-building energy of benchmarked and master-metered apartment buildings. S1 owns the in-unit energy of individually metered apartments. Do not add the two totals without removing the lines below.',wrap=True,font=B);ws.row_dimensions[r].height=48;r+=1
for l,f,n in(('At stake: in-flat electricity of benchmarked apartment buildings (kWh)',f"={A['iuM']}",'S2 owns it. S1 must drop these flats. Includes master-metered flats'),('At stake: in-flat electricity of unmeasured apartment buildings (kWh)',f"={A['iuU']}",'S1 owns it, except flats behind master meters. S2 shows it inside whole-building energy; subtract before adding'),('Of both: billed on the master-metered schedule MMA (kWh)',f"=INDEX(Inputs!$D${A['sch_MMA']}:$G${A['sch_MMA']},{Y})",'S2 owns it in full'),('Gas of all apartments in this workbook (therms)',f"=SUMIFS({SR('M')},{SR('A')},\"Multifamily\")",'S1 also counts apartment gas, fitted to EIA residential sales: take one or the other'),('Whole-building electricity of all apartments in this workbook (kWh)',f"=SUMIFS({SR('J')},{SR('A')},\"Multifamily\")",'Includes the first two lines above')):
    put(ws,r,1,l,wrap=True);put(ws,r,2,f,I0);put(ws,r,6,n,font=G,wrap=True);r+=1
r+=1;put(ws,r,1,'Checks not passed (of the reconciliations above)',font=B);put(ws,r,2,f'=COUNTIF(E{k0}:E{KE},"FAIL")+COUNTIF(E{k0}:E{KE},"FLAG")',I0,B);A['nf']=f'Checks!$B${r}';ws.freeze_panes='A4'
# ======================= README
ws=S['README'];widths(ws,[28,120]);title(ws,'S2. DC commercial, institutional and large multifamily building stock: energy use')
r=3
def rd(a,b,bold=False):
    global r
    put(ws,r,1,a,font=B);x=put(ws,r,2,b,font=B if bold else None,wrap=True);r+=1
rd('Question','How much floor area of each building use does DC have, how much energy does each use per square foot, how much is measured, and does it add up to what the utilities bill?')
rd('Version and date','1.0, 28 December 2026. Built by analysis/S-S2/ (1_download.py, 2_aggregate.py, 3_build_workbook.py). Not yet read by a second reviewer.')
rd('Year','Measured energy: reporting year 2024. Billed sales: 2024 by default, 2022 to 2025 selectable. Floor area: assessor records downloaded 28 December 2026.')
rd('How to use','Change yellow cells on Assumptions; everything recalculates. Read Checks after each change. Results has the tables; the numbered sheets show the working.')
rd('Provenance flags','M measured (benchmarked, not scaled). C calibrated: size regression in a tested size band, scaled to billed sales. U untested: under 25,000 sq ft, all federal, food service.')
rd('What it can claim','City totals by building use and size; how much of each is measured; which segments hold the most energy and gas.')
rd('What it cannot claim','Nothing by neighborhood, hour or kW. No single building. No savings. Federal energy has no measured evidence. Under 25,000 sq ft has no accuracy evidence. Matching billed sales is bookkeeping, because the factor is solved from them.')
rd('2025 records','The specification locks 2025 benchmarking energy for one scoring of gates G1 to G3 (2.4). This workbook therefore uses 2024 and counts 2025 records only by status. The size test shown is a trial, not a pass of G2.')
rd('Overlap with S1 (homes)','S2 owns the whole-building energy of benchmarked and master-metered apartment buildings. S1 owns the in-unit energy of individually metered apartments. S2 also owns gas billed to apartment buildings as a group; S1 removes it. The amounts at stake are at the foot of Checks. Do not add S1 and S2 without removing them.')
rd('Overlap now (kWh)',None);ws.cell(r-1,2).value=f'="In-flat use inside S2: benchmarked "&TEXT({A["iuM"]}/1E6,"#,##0")&" GWh; unmeasured "&TEXT({A["iuU"]}/1E6,"#,##0")&" GWh. Estimates from a judgment on use per flat."'
rd('Checks now',None);ws.cell(r-1,2).value=f'="Reconciliations not passed: "&{A["nf"]}&". See Checks."'
rd('Needs data','1. Steam sold by the GSA and Capitol plants, and which buildings take it. 2. How Washington Gas and EIA class apartment gas (set here, as in S1, as residential). 3. Metro station use on commercial schedules. 4. Commercial and residential split of apartment electricity (Pepco). 5. Any energy for federal buildings. Placeholders are orange on Assumptions.')
rd('Moving to another community','Community block and control totals: utility sales by class from EIA-861 and state filings; gas from EIA-176 or the utility. Measured layer: the city benchmarking disclosure (many US cities and some states publish one; check the threshold and the units). Whole stock: the county assessor file. Library: ComStock and ResStock by county. Survey: CBECS. Federal: GSA inventory (FRPP). With no benchmarking law, leave block F empty and everything becomes U.')
rd('Method note','models/S2-commercial-institutional-stock.md')
# ======================= SOURCES
ws=S['Sources'];title(ws,'Sources');widths(ws,[8,60,30,16,80,40]);head(ws,3,['ID','Source','Publisher','Year or date','URL or repository path','Status']);r=4
BU_='https://maps2.dcgis.dc.gov/dcgis/rest/services/DCGIS_DATA/'
for x in[('S1','Building Energy Benchmarks layer (energy fields 2018-2024; non-energy fields 2025)','DC DOEE via DC GIS','Downloaded 2026-12-28',BU_+'Environment_Energy_WebMercator/MapServer/45','Source checked in findings/Q3 and M5 Checks; aggregation here is new and unreviewed'),('S2','CAMA commercial and condominium tables','DC Office of Tax and Revenue via DC GIS','Downloaded 2026-12-28',BU_+'Property_and_Land_WebMercator/MapServer/23 and /24','Completeness checked in findings/Q3 Check'),('S3','Tax system public extract (use code, owner, assessed improvement value)','DC Office of Tax and Revenue via DC GIS','Downloaded 2026-12-28',BU_+'Property_and_Land_WebMercator/MapServer/53','As S2. Owner names used only to sort federal, District and university property'),('S4','Pepco DC sales by rate schedule','Pepco filings, extracted by this programme','2022-2025','data/pepco-public/atlas/class_table_annual.csv (B07, B2-01)','Checked: findings/DB and DB2 Checks'),('S5','DC gas deliveries, commercial N3020DC2, residential N3010DC2; heat content','US EIA','2022-2025','https://www.eia.gov/dnav/ng/hist_xls/N3020DC2a.xls ; https://www.eia.gov/dnav/ng/hist_xls/N3010DC2a.xls ; https://www.eia.gov/dnav/ng/xls/NG_CONS_HEAT_DCU_SDC_A.xls','Fetched for this workbook; unchecked'),('S6','ComStock 2025 release 3 and ResStock 2025 release 1, DC baseline metadata','NREL (OEDI)','2018 weather','https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/2025/','Files used in synthesis checks; intensities here are new and unchecked'),('S7','CBECS 2018 tables C4, C14, C24','US EIA','2018','https://www.eia.gov/consumption/commercial/data/2018/ce/xls/c4.xlsx ; c14.xlsx ; c24.xlsx','Fetched for this workbook; unchecked. The research cites CBECS but gives no intensity figures'),('S8','GSA Federal Locations','GSA via DC GIS','2024-09-30',BU_+'Facility_and_Structure_WebMercator/MapServer/12','Area total matches findings/Q3 Check (53.8 million sq ft)'),('S9','Model specification 2.1-2.4, 5.1-5.4, 6 (G2); recommendation; findings Q3, Q5, DB, DB2; methods M3, M4, M5','This programme','2026-12','synthesis/ ; findings/ ; methods/','Method and screens')]:
    for c,v in enumerate(x,1):put(ws,r,c,v,wrap=True)
    r+=1
for w in wb.worksheets:
    w.sheet_view.showGridLines=False;w.page_setup.orientation='landscape';w.page_setup.fitToWidth=1;w.page_setup.fitToHeight=0;w.sheet_properties.pageSetUpPr=openpyxl.worksheet.properties.PageSetupProperties(fitToPage=True)
wb.save(OUT);json.dump({k:v for k,v in A.items()},open(AGG.replace('.json','_addr.json'),'w'));print('saved',OUT)
