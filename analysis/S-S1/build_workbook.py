"""S1 step 2: build models/S1-residential-stock.xlsx with live formulas. Usage: python3 -I build_workbook.py inputs.json from_S2.json out.xlsx
from_S2.json holds workbook S2's class totals (analysis/S-combine/); pathB_inputs.json (same folder as inputs.json) comes from prep_pathB.py. Then recalculate with LibreOffice and run verify_workbook.py."""
import sys,json,os
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill,Alignment,Border,Side
from openpyxl.utils import get_column_letter as L
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import FormulaRule
D=json.load(open(sys.argv[1]));XS=json.load(open(sys.argv[2]));X2,X2B=XS['A'],XS['B'];B=json.load(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),'pathB_inputs.json')));OUT=sys.argv[3];RULE=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','S-combine','rule.txt')).read().strip();wb=Workbook();wb.remove(wb.active)
S={n:wb.create_sheet(n) for n in('README','Inputs','Assumptions','Rake','Units','Use_per_Home','Stock_Before','Weather','Stock_Energy','Heat_Split','Heat_Cases','PathB_Library','PathB_Stock','PathB_Score','PathB_Bands','Calibration','Checks','Results','Combine','Sources')}
HF=PatternFill('solid',fgColor='1F3864');SF=PatternFill('solid',fgColor='D9E1F2');YF=PatternFill('solid',fgColor='FFF2CC');TF=PatternFill('solid',fgColor='EDEDED');thin=Side(style='thin',color='BFBFBF')
N={}  # name -> absolute address
I0='#,##0';I1='#,##0.0';I2='#,##0.00';R3='0.000';P1='0.0%'
def put(sh,r,c,v,fmt=None,bold=False,fill=None,inp=False,wrap=False,name=None):
  x=S[sh].cell(r,c,v);x.font=Font(name='Calibri',size=10,bold=bold,color='0000FF' if inp else '000000')
  if fmt:x.number_format=fmt
  if fill:x.fill=fill
  x.alignment=Alignment(wrap_text=wrap,vertical='top')
  if name:N[name]=f"{sh}!${L(c)}${r}"
  return f"{sh}!${L(c)}${r}"
def title(sh,t,sub):
  S[sh].cell(1,1,t).font=Font(name='Calibri',size=15,bold=True,color='1F3864');S[sh].cell(2,1,sub).font=Font(name='Calibri',size=10,italic=True,color='595959')
def sec(sh,r,t,n=8):
  for c in range(1,n+1):S[sh].cell(r,c).fill=SF
  S[sh].cell(r,1,t).font=Font(name='Calibri',size=11,bold=True)
def head(sh,r,hs,c0=1):
  for i,h in enumerate(hs):
    x=S[sh].cell(r,c0+i,h);x.font=Font(name='Calibri',size=10,bold=True,color='FFFFFF');x.fill=HF;x.alignment=Alignment(wrap_text=True,vertical='center');x.border=Border(bottom=thin)
def widths(sh,ws):
  for i,w in enumerate(ws):S[sh].column_dimensions[L(i+1)].width=w
def rng(sh,c,a,b):return f"{sh}!${L(c)}${a}:${L(c)}${b}"
T=['SFD','SFA','MF2-4','MF5-49','MF50+'];TL={'SFD':'Single-family detached','SFA':'Attached / row','MF2-4':'Apartment, 2-4 units','MF5-49':'Apartment, 5-49 units','MF50+':'Apartment, 50+ units'}
TG={'SFD':'1 unit','SFA':'1 unit','MF2-4':'2-4','MF5-49':'5-49','MF50+':'50+'};G=['1 unit','2-4','5-49','50+'];V=['pre-1940','1940-79','1980-99','2000 on'];F=['Gas','Resistance','Heat pump','Other/none']
SFO='Single-family, type not split'
A=D['acs'];Y=range(2018,2026);PS_ROW=19 # first segment row on PathB_Stock
# ---------------- Inputs
sh='Inputs';title(sh,'Inputs: source data','Blue = typed or extracted from a source. To move to another community, replace every data block and rerun the scripts: the Community block holds labels only and drives nothing. IDs refer to the Sources sheet.')
widths(sh,[38,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15])
r=4;sec(sh,r,'A. Community block: labels only. Changing these does not move the model (see README)');r+=1
for k,v in(('Community','Washington, DC'),('Electric utility (residential classes used)','Pepco DC: Schedule R (individually metered, includes all-electric and discount) and Schedule MMA (master-metered apartments, counted per dwelling)'),('Gas utility','Washington Gas'),('Weather station','NOAA USW00013743, Reagan National'),('Housing survey geography','Census state 11, county 11001'),('Sub-areas','8 wards (2022 boundaries)')):
  put(sh,r,1,k);put(sh,r,2,v,inp=True,name='comm' if k=='Community' else None);r+=1
r+=1;sec(sh,r,'B. Annual control data, 2018-2025',14);r+=1
head(sh,r,['Year','Dwellings, 1 July (units) [C1]','Schedule R sold (kWh) [P1]','Schedule R customers (average) [P1]','Schedule MMA sold (kWh) [P1]','Schedule MMA dwellings (average) [P1]','EIA residential sales (GWh) [E1]','EIA residential customers (average) [E1]','EIA residential gas (MMcf) [E2]','EIA small-scale residential solar (GWh) [E3]. Flag U: an estimate; holds community solar from January 2025','Heat content of gas (Btu per cu ft) [E4]','All Pepco DC schedules (kWh) [P1]','Provenance']);r+=1;a0=r
for y in Y:
  put(sh,r,1,y);c=D['class'];p=D['pep'].get(str(y))
  row=[p,c[f'R|{y}|kwh'],c[f'R|{y}|customers_average'],c[f'MMA|{y}|kwh'],c[f'MMA|{y}|customers_average'],D['eia'][str(y)][0],D['eia'][str(y)][1],D['gas'][str(y)],D['solar'].get(str(y)),D['heat'][str(y)],D['allkwh'].get(str(y))]
  if y==2025:row[2]=round(D['b08_R_2025'],1)
  for i,v in enumerate(row):put(sh,r,2+i,v if v is not None else 'n/a',I0 if i not in(5,8) else I1,inp=True)
  put(sh,r,13,'M; solar U' if y<2023 else 'Sum of R and MMA: M. Split between them: C (30 kWh per bill added back; on that method 2022 comes out 2.4% low for R and 5.9% high for MMA). Solar: U'+('. Schedule R customers: Pepco monthly filing B08, grade A' if y==2025 else ''));r+=1
a1=r-1;put(sh,r,1,'2025 customers use the graded-A monthly filing (323,828), not the count implied by the billing determinants (324,391).');r+=1
def ann(c):return f"INDEX({rng('Inputs',c,a0,a1)},MATCH({{Y}},{rng('Inputs',1,a0,a1)},0))"
r+=1;sec(sh,r,'C. Dwellings by building type, 2025 American Community Survey, 1-year [C2]: tables B25024 (all) and B25032 (occupied)',14);r+=1
head(sh,r,['Units in structure','All dwellings','90% margin, all (+/-)','Owner-occupied','Renter-occupied','Occupied','Model type','Provenance']);r+=1;c0=r
q,w=A['b25024'],A['b25032'];e=lambda t,i:t[f'E{i:03d}'];m=lambda t,i:t[f'M{i:03d}']
for lab,i,o1,o2,t in(('1, detached',2,3,14,'SFD'),('1, attached',3,4,15,'SFA'),('2',4,5,16,'MF2-4'),('3 or 4',5,6,17,'MF2-4'),('5 to 9',6,7,18,'MF5-49'),('10 to 19',7,8,19,'MF5-49'),('20 to 49',8,9,20,'MF5-49'),('50 or more',9,10,21,'MF50+'),('Mobile home',10,11,22,'SFD'),('Boat, RV, van',11,12,23,'SFD')):
  put(sh,r,1,lab)
  for j,v in enumerate((e(q,i),m(q,i),e(w,o1),e(w,o2))):put(sh,r,2+j,v,I0,inp=True)
  put(sh,r,6,f'=D{r}+E{r}',I0);put(sh,r,7,t);put(sh,r,8,'M (survey), not checked by a second reader');r+=1
c1=r-1;put(sh,r,1,'Total',bold=True)
for c in(2,4,5,6):put(sh,r,c,f'=SUM({L(c)}{c0}:{L(c)}{c1})',I0,True,name={2:'acs_all',6:'acs_occ'}.get(c))
r+=1;put(sh,r,1,'Published total: all / occupied / vacant (B25002)');
for j,(i,nm) in enumerate(((1,'pub_all'),(2,'pub_occ'),(3,'pub_vac'))):put(sh,r,2+j,e(A['b25002'],i),I0,inp=True,name=nm)
put(sh,r,5,'90% margin, vacant');put(sh,r,6,m(A['b25002'],3),I0,inp=True,name='moe_vac')
r+=2;sec(sh,r,'D. Occupied dwellings by year built and building size, 2025 ACS 1-year, table B25127 (owner + renter) [C2]',14);r+=1
head(sh,r,['Year built','1 unit','2-4','5-49','50+','Model vintage','Provenance']);r+=1;v0=r;b=A['b25127']
for k,(lab,vv) in enumerate((('2020 or later','2000 on'),('2000 to 2019','2000 on'),('1980 to 1999','1980-99'),('1960 to 1979','1940-79'),('1940 to 1959','1940-79'),('1939 or earlier','pre-1940'))):
  s=[sum(e(b,base+7*k+j) for base in(4,47) for j in js) for js in((0,5),(1,),(2,3),(4,))]
  put(sh,r,1,lab)
  for j,v in enumerate(s):put(sh,r,2+j,v,I0,inp=True)
  put(sh,r,6,vv);put(sh,r,7,'M (survey); mobile homes and boats added to 1 unit');r+=1
v1=r-1
r+=1;sec(sh,r,'E. Heating fuel, occupied dwellings, 2025 ACS 1-year, table B25040 [C2]',14);r+=1
head(sh,r,['Fuel','Occupied dwellings','90% margin (+/-)','Model fuel','Provenance']);r+=1;f0=r;b=A['b25040']
for i,(lab,ff) in enumerate((('Utility gas','Gas'),('Bottled, tank or LP gas','Other/none'),('Electricity','Electric'),('Fuel oil, kerosene','Other/none'),('Coal or coke','Other/none'),('Wood','Other/none'),('Solar energy','Other/none'),('Other fuel (would include district steam)','Other/none'),('No fuel used','Other/none'))):
  put(sh,r,1,lab);put(sh,r,2,e(b,i+2),I0,inp=True);put(sh,r,3,m(b,i+2),I0,inp=True);put(sh,r,4,ff);put(sh,r,5,'M (survey, as reported by residents)');r+=1
f1=r-1
r+=1;sec(sh,r,'F. ResStock 2025.1, DC, 2018 weather [N1]: mean use per OCCUPIED dwelling by segment. Simulated homes, not meters',22);r+=1
SC=['Library samples, occupied (n)','Heating (kWh)','Cooling (kWh)','Water heating (kWh)','Other (kWh)','Gas heating (therms)','Gas water heating (therms)','Gas other (therms)','Oil and propane (therms)','Floor area (sq ft)','Share with ducts','Share on shared heating','Share with gas water heating','Std error, electricity (kWh)','Std error, gas (therms)']
head(sh,r,['Segment ID','Building type','Year built','Heating fuel']+SC+['Provenance']);r+=1;s0=r;SEG=[]
for i,s in enumerate(D['seg']):
  ty=TL[s['types'][0]] if len(s['types'])==1 else SFO;fu=s['fuel'];sid=f'S{i+1:02d}';SEG.append((sid,s['types'],s['vs'],fu,ty,s['vint']))
  for j,v in enumerate((sid,ty,s['vint'],fu)):put(sh,r,1+j,v)
  for j,v in enumerate([s['n']]+s['mean']+[s['se_kwh'],s['se_th']]):put(sh,r,5+j,round(v,3),I0 if j<10 or j>12 else '0%',inp=True)
  put(sh,r,20,'U (library)');r+=1
s1=r-1;NS=len(SEG)
r+=1;sec(sh,r,'G. ResStock library facts, DC, 2018 weather [N1]',14);r+=1
for lab,v,fm,nm in(('Dwellings in library',D['lib']['dwellings'],I0,'lib_dw'),('Occupied dwellings in library',D['lib']['occ'],I0,'lib_occ'),('Samples',D['lib']['n'],I0,'lib_n'),('Electricity (GWh)',D['lib']['gwh'],I1,'lib_gwh'),('Gas (therms)',D['lib']['therms'],I0,'lib_th'),('Gas used by dwellings on shared heating (therms)',D['lib']['therms_shared'],I0,'lib_sh')):
  put(sh,r,1,lab);put(sh,r,2,v,fm,inp=True,name=nm);put(sh,r,3,'U (library)');r+=1
r+=1;head(sh,r,['Vacant dwelling use as a share of occupied use','Heating (elec.)','Cooling (elec.)','Water heating (elec.)','Other (elec.)','Gas heating','Gas water heating','Gas other','Oil and propane','Provenance']);r+=1
put(sh,r,1,'Vacant / occupied, mean of 125 and 1,134 samples')
for j,k in enumerate(('e_heat','e_cool','e_wh','e_oth','g_heat','g_wh','g_oth','o_tot')):put(sh,r,2+j,round(D['vac'][k],4),P1,inp=True,name='vr_'+k)
put(sh,r,10,'U (library)');r+=1
r+=1;head(sh,r,['Library samples by cell (seed for the raking), occupied + vacant']+V+['Building type','Heating fuel']);r+=1;seed={(t,v,f):n for t,v,f,n in D['seed']};SD={}
for t in T:
  for f in F:
    put(sh,r,1,f'{TL[t]}, {f}')
    for j,v in enumerate(V):SD[(t,v,f)]=put(sh,r,2+j,seed.get((t,v,f),0),I0,inp=True)
    put(sh,r,6,t);put(sh,r,7,f);r+=1
r+=1;sec(sh,r,'H. Master-metered accounts by number of dwellings on the account, 2014-16 list of 883 accounts [P2]',14);r+=1
head(sh,r,['Dwellings on account','Accounts','Dwellings','Model type','Provenance']);r+=1
for (n_,u),lab,t in zip(D['mma'],('4 or fewer','5 to 49','50 or more'),T[2:]):
  put(sh,r,1,lab);put(sh,r,2,n_,I0,inp=True);put(sh,r,3,u,I0,inp=True,name='mma_'+t);put(sh,r,4,t);put(sh,r,5,'M; an account may cover several small buildings');r+=1
r+=1;sec(sh,r,'I. Washington Gas, normal-weather therms, 12 months to March 2024 [G1]',14);r+=1
head(sh,r,['Class','Bills in year','Therms','Bills / 12 (accounts)','Provenance']);r+=1;g0=r
for lab,bl,th,nm in(('Residential, heating or cooling',1627379,84793166,'wg_h'),('Residential, non-heating, individually metered apartments',131084,677620,'wg_i'),('Residential, non-heating, other',42794,1703534,'wg_o'),('Group-metered apartments, under 3,075 therms',7177,999179,'wg_a'),('Group-metered apartments, 3,075 therms or more',20485,29674103,'wg_b'),('Group-metered apartments, non-heating',10430,3929848,'wg_c')):
  put(sh,r,1,lab);put(sh,r,2,bl,I0,inp=True);put(sh,r,3,th,I0,inp=True,name=nm);put(sh,r,4,f'=B{r}/12',I0,name=nm+'_n');put(sh,r,5,'M, but weather-adjusted by the company, so not a pure meter reading');r+=1
r+=1;sec(sh,r,'J. Degree days (F), Reagan National, from daily (min + max) / 2 [W1]. "Calendar" = calendar year; "Billing" = half this month, half last month, to match bills',14);r+=1
DC=D['ddcols'];head(sh,r,['Year']+[c+' calendar' for c in DC]+[c+' billing' for c in DC]+['Provenance']);r+=1;d0=r
for y in range(1991,2026):
  put(sh,r,1,y)
  for j,v in enumerate(D['dd_cal'][str(y)]):put(sh,r,2+j,v,I0,inp=True)
  for j,v in enumerate(D['dd_bill'].get(str(y),['n/a']*6)):put(sh,r,8+j,v,I0,inp=True)
  put(sh,r,14,'M (calculated from daily record)');r+=1
d1=r-1
for lab,a,b_ in(('Normal 1991-2020',1991,2020),('Recent 2011-2025',2011,2025)):
  put(sh,r,1,lab,bold=True)
  for j in range(6):put(sh,r,2+j,f'=AVERAGE({L(2+j)}{d0+a-1991}:{L(2+j)}{d0+b_-1991})',I0,True)
  put(sh,r,14,'M (average)');r+=1
d2=r-1
r+=1;sec(sh,r,'K. Monthly residential sales, solar, gas and billing degree days, 2023-2025 [E1, E2, E3, W1]',14);r+=1
head(sh,r,['Year','Month','Days','EIA residential sales (GWh)','EIA residential solar (GWh)','EIA residential gas (MMcf)']+[c+' billing' for c in DC]+['Provenance']);r+=1;m0=r
for a in D['monthly']:
  for j,v in enumerate(a):put(sh,r,1+j,v,I0 if j in(2,5) or j>5 else (I1 if j>2 else '0'),inp=True)
  put(sh,r,13,'M; solar is an EIA estimate');r+=1
m1=r-1
r+=1;sec(sh,r,'L. All-electric schedule (AE) against the rest of Schedule R, 2009-2022 [P3]',14);r+=1
head(sh,r,['Year','AE customers','AE sold (kWh)','All Schedule R customers','All Schedule R sold (kWh)','Provenance']);r+=1;e0=r
for y in range(2009,2023):
  x=D['ae'][str(y)]
  for j,v in enumerate((y,x[0],x[1],D['class'][f'R|{y}|customers_average'],D['class'][f'R|{y}|kwh'])):put(sh,r,1+j,v,I0 if j else '0',inp=True)
  put(sh,r,6,'M; AE closed to new customers in August 2018');r+=1
e1=r-1
r+=1;head(sh,r,['Supplier-site average home, 2025 [P4]','kWh per customer','Provenance']);r+=1
put(sh,r,1,'No electric space heating (code RDNS)');put(sh,r,2,6649,I0,inp=True,name='rdns');put(sh,r,3,'M; code meaning inferred. Source reuse terms unread');r+=1
put(sh,r,1,'Electric space heating (code RDSH)');put(sh,r,2,7541,I0,inp=True,name='rdsh');put(sh,r,3,'M; code meaning inferred. Source reuse terms unread');r+=1
r+=1;sec(sh,r,'M. Housing by ward, ACS 5-year 2020-2024, table DP04 [C3]',18);r+=1
head(sh,r,['Ward','Dwellings','Occupied','Vacant','1 detached','1 attached','2 units','3-4 units','5-9 units','10-19 units','20+ units','Mobile','Boat, RV','Gas-heated households','Electric-heated households','Provenance']);r+=1;w0=r
for k in sorted(D['ward']):
  put(sh,r,1,k)
  for j,v in enumerate(D['ward'][k]):put(sh,r,2+j,v,I0,inp=True)
  put(sh,r,16,'M (survey)');r+=1
w1=r-1
r+=1;sec(sh,r,'N. Apartment buildings in DC benchmarking, 2024 reports [B1]: evidence on apartment gas',14);r+=1
for lab,v,nm in(('Multifamily buildings reporting (0.5-40 kWh per sq ft kept)',D['bench'][0],'b_n'),('Whole-building grid electricity (kWh)',D['bench'][1],'b_kwh'),('Whole-building gas (therms)',D['bench'][2],'b_th'),('Floor area (sq ft)',D['bench'][3],'b_sf')):
  put(sh,r,1,lab);put(sh,r,2,v,I0,inp=True,name=nm);put(sh,r,3,'M (self-reported), light screen only; S2 owns the final figure');r+=1
for lab,v,nm in(('S2: benchmarked apartments with gas or oil heat, gas (therms)',X2['mf_thG'],'s2_th'),('S2: their floor area (sq ft)',X2['mf_AG'],'s2_ag'),('S2: floor area per flat, benchmarked apartments (sq ft)',X2['sfM'],'s2_sf')):
  put(sh,r,1,lab);put(sh,r,2,v,I0,inp=True,name=nm);put(sh,r,3,'M for gas and area; flats per building U. From workbook S2, Inputs G and J');r+=1
# ---------------- Assumptions
sh='Assumptions';title(sh,'Assumptions: every judgment in one place','Change only the yellow cells. Each is a judgment (J) with its range; the workbook recalculates.')
widths(sh,[54,18,10,14,14,70,8]);r=4;head(sh,r,['Assumption','Value','Unit','Low','High','Why, and what moves it','Label']);r+=1
def asm(nm,lab,v,u,lo,hi,why,fmt=None,dv=None):
  global r
  put(sh,r,1,lab,wrap=True);put(sh,r,2,v,fmt,inp=True,fill=YF,name=nm);put(sh,r,3,u)
  put(sh,r,4,lo,fmt);put(sh,r,5,hi,fmt);put(sh,r,6,why,wrap=True);put(sh,r,7,'J')
  if dv:
    x=DataValidation(type='list',formula1=f'"{dv}"',allow_blank=False);S[sh].add_data_validation(x);x.add(f'B{r}')
  r+=1
def asec(t):
  global r
  sec(sh,r,t,7);r+=1
asec('Path')
asm('path','Path that drives Results: A = local data, B = national library','A','switch','A','B','A fits two electricity classes and two gas groups with Pepco and Washington Gas data. B uses only files any US community can get (ResStock, Census, EIA, NOAA) and one factor per fuel. PathB sheets are always live, whatever is chosen here. Leave at A when exchanging totals with S2.',None,'A,B')
asm('cntB','Path B dwelling counts: 1 = Census, 2 = the library\'s own weights',1,'switch',1,2,'The library stands for 2015-2019, so option 2 leaves out homes built since. It is there to show what the count is worth.','0','1,2')
asm('mmB','Path B: master-metered apartments are inside EIA residential sales: 1 = yes, 0 = no',1,'switch',0,1,'Yes in DC (Schedule MMA). Elsewhere ask the utility: PathB_Score, part G.','0','0,1')
asm('bsc','Path B has been scored in this community (1 = yes, 0 = no)',1,'switch',0,1,'1 for DC. Set to 0 anywhere else: every Path B flag then turns U.','0','0,1')
asm('gsB','Path B: scale gas in houses to EIA residential sales (1 = yes, 0 = no)',0,'switch',0,1,'0 leaves houses at library use and shows the rest of residential gas as "apartment gas not placed". Do not apply the residential gas factor to houses where gas customers are well below the number of gas-heated homes: DC has 153,691 customers and about 212,000 library homes using gas.','0','0,1')
asm('bmg','Path B bands: power applied to the largest DC miss',1.5,'power',1,2,'Same value as S2. 1.5 turns a miss of 1.20 times into 1.31 times, before rounding up. One city is one test.','0.00')
asm('bmn','Path B bands: narrowest band allowed',0.15,'share',0.10,0.25,'Same value as S2.','0%')
asm('swW','Path B scoring: move library heating and cooling to the scored year: 1 = yes, 0 = no',1,'switch',0,1,'Degree days, heating and cooling only.','0','0,1')
asm('cAk','Common areas of apartment buildings: electricity per flat',600,'kWh a year',300,1500,'The library leaves out hallways, lifts and laundries. 600 is the assumption in methods/M1; no measured DC figure. A placeholder: test (c) depends on it.','#,##0')
asm('n2g','Flats: in-unit floor area as a share of gross building area',0.75,'share',0.70,0.85,'0.75 on 347 DC condominium buildings (S2). A placeholder: test (c) depends on it.','0%')
asec('Year and count')
asm('Y','Calibration year',2025,'year',2023,2025,'2023, 2024 or 2025. Sales, gas, solar, weather and dwelling count all follow. Type, age and fuel shares stay at 2025.','0','2023,2024,2025')
asm('cnt','Dwelling count: 1 = Census, 2 = billed homes (Schedule R customers + MMA dwellings)',1,'switch',1,2,'The two differ by about 1% in 2025, within the error of both sources (see Units).','0','1,2')
asm('cy','Year used on the Combine sheet',2024,'year',2023,2025,'2024, because workbook S2 is measured in 2024. Moves S1 with its own sales and degree days.','0','2023,2024,2025')
asm('vm','Vacancy against the 2025 survey (1 = as surveyed)',1,'ratio',0.85,1.15,'Multiplies the vacant share of every building type. The 90% survey margin on vacant homes is about 9%.','0.00')
asm('vu','Energy use of a vacant home against the library ratio (1 = as in Inputs G)',1,'ratio',0,2,'The library ratios on Inputs, block G, are simulated. No DC meter data on vacant homes was found.','0.00')
put(sh,r,1,'Vacant homes have the age, type and fuel mix of occupied homes',wrap=True);put(sh,r,2,'fixed in Rake');put(sh,r,6,'Survey tables for age and fuel cover occupied homes only. Change it in Rake if you have vacant-home data.',wrap=True);put(sh,r,7,'J');r+=1
asec('Splits the survey does not give')
put(sh,r,1,'Share of homes heated by electricity',wrap=True);put(sh,r,2,f"=SUMIFS({rng('Inputs',2,f0,f1)},{rng('Inputs',4,f0,f1)},\"Electric\")/SUM({rng('Inputs',2,f0,f1)})",P1,fill=YF,inp=True,name='el');put(sh,r,3,'share');put(sh,r,4,0.28,P1);put(sh,r,5,0.53,P1);put(sh,r,6,'Default: Census survey, as residents report (a formula; type over it). This share drives every factor. Specification 5.3(5) asks for 41% and 44% (library) and a 28% floor (the all-electric schedule before it closed). High: survey plus its margin. Results, part I, shows what each does. Gas heat takes up the difference.',wrap=True);put(sh,r,7,'J');r+=1
asm('hp','Share of electric-heated homes that use a heat pump',0.41,'share',0.30,0.55,'ResStock DC: 41% (225 of 549 samples). The Census asks fuel, not equipment. No measured DC figure.','0%')
asm('mel','Share of master-metered dwellings whose residents report electric heat',0.25,'share',0.10,0.40,'Only 692 of 55,512 dwellings (2015) are on the all-electric MMA rate. But residents of centrally served buildings may report electricity, and the survey finds too few gas-heated flats in large old buildings to hold every master-metered home unless some do. Watch the capacity check if you change this.','0%')
asm('gar','Share of dwellings on accounts of 50+ that sit in smaller buildings (garden apartments)',0.30,'share',0.10,0.50,'One account may cover several buildings. No DC count was found.','0%')
for nm,v,val in zip(('mv1','mv2','mv3','mv4'),V,(1,1,.5,.1)):asm(nm,f'Chance of being master-metered, built {v} (relative weight)',val,'weight',0,1,'Older buildings are more often master-metered. No DC table by age was found.','0.00')
asec('Solar')
asm('sol','Add on-site solar back to billed sales before calibrating: 1 = yes, 0 = no',1,'switch',0,1,'Billed sales are net of rooftop solar; the library is not. Off reproduces "sales as recorded".','0','0,1')
asm('ons25','Share of EIA residential solar that is on site, 2025',0.74,'share',0.5,0.8,'From January 2025 the EIA series includes community solar (45 MW entered in one month). 141 of 190 MW is on site. The result is near an upper bound.','0%')
asm('ons24','Same, 2024',0.98,'share',0.95,1,'About 2.7 MW of some 109 MW was virtual in April and May 2024 (EIA-861M net metering).','0%')
asm('ons23','Same, 2023',1,'share',0.98,1,'The series held on-site capacity only (0.014 MW virtual).','0%')
asm('sw','Solar behind the meter of a flat in a 5+ unit building, per kWh used, against a house (1 = same, 0 = none)',1,'ratio',0,1,'All solar sits on Schedule R and is spread in proportion to use. Few flats own a roof array, so the truth is probably lower; 0 raises the billed use of these flats.','0.00')
asec('Weather')
asm('hb','Heating degree-day base',60,'F',55,65,'60 F for electricity follows the residential check. Choose 55, 60, 62 or 65.','0','55,60,62,65')
asm('cb','Cooling degree-day base',65,'F',65,70,'Choose 65 or 70.','0','65,70')
asm('sh','Heating slope: % change in heating per 1% change in degree days',1,'ratio',0.8,1.2,'1.0 means proportional. Heat pumps may exceed 1 in cold years.','0.00')
asm('sc','Cooling slope: % change in cooling per 1% change in degree days',1,'ratio',0.7,1.2,'1.0 means proportional. Humidity is ignored.','0.00')
asm('tw','Weather year to report',"Normal 1991-2020",'year',2018,'Normal','"Normal 1991-2020", "Recent 2011-2025", or any year 1991-2025.',None,'Normal 1991-2020,Recent 2011-2025,2018,2023,2024,2025')
asec('Calibration')
asm('mode','Method: 1 = one factor per rate class and fuel; 2 = separate heating, cooling and base factors, then the class factor',1,'switch',1,2,'2 uses a regression of 36 monthly bills on degree days (Calibration, part C). It moves energy between end uses, not the total. It raises electric heating; it does not test whether the library overstates it.','0','1,2')
asm('gm','Gas factors: 1 = one factor, 2 = separate factors for 1-4 unit and 5+ unit buildings',2,'switch',1,2,'Washington Gas bills group-metered apartments separately (28% of the two). One factor would push that gas into houses.','0','1,2')
asm('grp','Gas of group-metered apartments is billed as: 1 = residential, 0 = commercial',1,'switch',0,1,'EIA-176 instructions list master-metered apartments and individually metered multi-family dwellings as Residential. Unknown: how Washington Gas files mixed-use buildings. Set the matching switch in S2 as well.','0','0,1')
asm('gs','Share of the residential heating and non-heating classes used in 5+ unit buildings',0.075,'share',0.01,0.15,'Washington Gas has about 32,000 more residential heating accounts than there are gas-heated homes in 1-4 unit buildings. At library use per flat they burn 7 to 8% of the class (Calibration, part F).','0.0%')
asm('gi','Indicative gas factor for flats in 5+ unit buildings (library use is multiplied by this)',1.5,'ratio',1,2,'U. Gas-heated benchmarked apartments use about 274 therms a flat; the library has about 181 (Calibration, part F). Apartment gas above this level is shown as a separate block, not as use per flat.','0.00')
asm('wlo','Factor below this is marked "at limit"',0.8,'ratio',0.5,0.9,'Judgment of this workbook, tighter than the specification.','0.00')
asm('whi','Factor above this is marked "at limit"',1.25,'ratio',1.1,2,'Judgment of this workbook, tighter than the specification.','0.00')
asm('lo','Factor below this is outside the specification',0.5,'ratio',0.5,0.5,'Specification 5.3(3): 0.5 to 2.0.','0.00')
asm('hi','Factor above this is outside the specification',2,'ratio',2,2,'Specification 5.3(3): 0.5 to 2.0.','0.00')
put(sh,r,1,'Heat content of gas, calibration year',wrap=True);put(sh,r,2,'=INDEX('+rng('Inputs',11,a0,a1)+',MATCH('+N['Y']+','+rng('Inputs',1,a0,a1)+',0))',I0,fill=YF,inp=True,name='btu');put(sh,r,3,'Btu per cu ft');put(sh,r,4,1029,I0);put(sh,r,5,1037,I0);put(sh,r,6,'EIA value for DC by year (a formula; type over it). Version 1.0 used 1,037 for all years; S2 uses the same DC series.',wrap=True);put(sh,r,7,'J');r+=1
asm('tol','Largest acceptable gap between dwellings and billed homes',0.05,'share',0.02,0.11,'Specification 5.1 test.','0%')
S[sh].freeze_panes='A5'
AY=lambda c:ann(c).replace('{Y}',N['Y'])
# ---------------- Rake
sh='Rake';title(sh,'Rake: fit library samples to Census totals (working sheet, do not quote single rows)','Each row starts as a library sample count and is scaled in turn to dwellings by size and age, by heating fuel, and by building type. Ten rounds. Flag: C (fitted to survey margins).')
r=4;head(sh,r,['Target: building type','Code','All dwellings (survey)','Occupied (survey)','Occupancy rate','Target dwellings (model year)']);r+=1;t0=r
for t in T:
  put(sh,r,1,TL[t]);put(sh,r,2,t)
  put(sh,r,3,f"=SUMIFS({rng('Inputs',2,c0,c1)},{rng('Inputs',7,c0,c1)},B{r})",I0);put(sh,r,4,f"=SUMIFS({rng('Inputs',6,c0,c1)},{rng('Inputs',7,c0,c1)},B{r})",I0);put(sh,r,5,f"=1-(1-D{r}/C{r})*{N['vm']}",P1,name='occ_'+t);r+=1
t1=r-1
put(sh,r,1,'Total',bold=True);put(sh,r,3,f'=SUM(C{t0}:C{t1})',I0,True);put(sh,r,4,f'=SUM(D{t0}:D{t1})',I0,True);put(sh,r,5,f'=SUMPRODUCT(E{t0}:E{t1},F{t0}:F{t1})/F{r}',P1,True)
put(sh,r,6,f"=IF({N['cnt']}=1,{AY(2)},{AY(4)}+{AY(6)})",I0,True,name='dw');tt=r
for i in range(t0,t1+1):put(sh,i,6,f'=$F${tt}*C{i}/$C${tt}',I0)
r+=2;head(sh,r,['Target: size by age (dwellings)','Size']+V+['Total']);r+=1;j0=r
for j,g in enumerate(G):
  put(sh,r,1,g+' unit building' if j else g);put(sh,r,2,g);col=2+j
  tot='+'.join(f'$F${t0+i}' for i,t in enumerate(T) if TG[t]==g)
  for k,v in enumerate(V):put(sh,r,3+k,f"=({tot})*SUMIFS({rng('Inputs',col,v0,v1)},{rng('Inputs',6,v0,v1)},{L(3+k)}${j0-1})/SUM({rng('Inputs',col,v0,v1)})",I0)
  put(sh,r,7,f'=SUM(C{r}:F{r})',I0);r+=1
r+=1;head(sh,r,['Target: heating fuel','Code','Target dwellings','Share']);r+=1;u0=r;tf=f"SUM({rng('Inputs',2,f0,f1)})";onsf=lambda y:f"IF({y}>=2025,{N['ons25']},IF({y}=2024,{N['ons24']},{N['ons23']}))";sf=lambda x:f"SUMIFS({rng('Inputs',2,f0,f1)},{rng('Inputs',4,f0,f1)},\"{x}\")"
for f in F:
  put(sh,r,1,f);put(sh,r,2,f);put(sh,r,4,{'Gas':f"=1-{N['el']}-{sf('Other/none')}/{tf}",'Resistance':f"={N['el']}*(1-{N['hp']})",'Heat pump':f"={N['el']}*{N['hp']}",'Other/none':f"={sf('Other/none')}/{tf}"}[f],P1);put(sh,r,3,f'=$F${tt}*D{r}',I0);r+=1
u1=r-1
r+=1;RN=10;hh=['Building type','Size','Year built','Heating fuel','Library samples (seed)','Start']
for k in range(RN):hh+=[f'Round {k+1}: size x age',f'Round {k+1}: fuel',f'Round {k+1}: type']
head(sh,r,hh);r+=1;k0=r;k1=r+79;GRID={}
for t in T:
  for v in V:
    for f in F:
      GRID[(t,v,f)]=r
      for j,x in enumerate((t,TG[t],v,f)):put(sh,r,1+j,x)
      put(sh,r,5,'='+SD[(t,v,f)],I0);put(sh,r,6,f"=E{r}*$F${tt}/SUM($E${k0}:$E${k1})",I0)
      for n in range(RN*3):
        c=7+n;pc=L(c-1);pr=f'{pc}${k0}:{pc}${k1}'
        if n%3==0:tg=f'INDEX($C${j0}:$F${j0+3},MATCH($B{r},$B${j0}:$B${j0+3},0),MATCH($C{r},$C${j0-1}:$F${j0-1},0))';sm=f'SUMIFS({pr},$B${k0}:$B${k1},$B{r},$C${k0}:$C${k1},$C{r})'
        elif n%3==1:tg=f'INDEX($C${u0}:$C${u1},MATCH($D{r},$B${u0}:$B${u1},0))';sm=f'SUMIFS({pr},$D${k0}:$D${k1},$D{r})'
        else:tg=f'INDEX($F${t0}:$F${t1},MATCH($A{r},$B${t0}:$B${t1},0))';sm=f'SUMIFS({pr},$A${k0}:$A${k1},$A{r})'
        put(sh,r,c,f'=IF({pc}{r}=0,0,{pc}{r}*{tg}/{sm})',I0)
      r+=1
RC=6+RN*3;widths(sh,[30,12,14,14,14,16]+[12]*(RN*3));S[sh].freeze_panes='A4'
RK=lambda c:rng('Rake',c,k0,k1)
# ---------------- Units
sh='Units';title(sh,'Units: dwellings by segment, occupancy and metering','Dwellings C (survey totals, library mix); metering C at the total (Pepco count), U by segment.')
widths(sh,[34,24,12,14,15,15,15,17,17,14,14,14])
r=4;sec(sh,r,'A. Do the homes match the bills?',12);r+=1
head(sh,r,['Year','Dwellings, Census (units)','Schedule R customers','Master-metered dwellings','Billed homes','Dwellings minus billed homes','Gap as % of dwellings']);r+=1;h0=r
for y in range(2020,2026):
  i=a0+y-2018;put(sh,r,1,y);put(sh,r,2,f'=Inputs!B{i}',I0);put(sh,r,3,f'=Inputs!D{i}',I0);put(sh,r,4,f'=Inputs!F{i}',I0);put(sh,r,5,f'=C{r}+D{r}',I0);put(sh,r,6,f'=B{r}-E{r}',I0);put(sh,r,7,f'=F{r}/B{r}',P1);r+=1
put(sh,r,1,'In 2025 billed homes pass the Census count by about 1%. The Census figure is an estimate and Pepco\'s own counts differ by more than that (its substation report has 310,487 residential customers), so the gap is within the error of both sources. Possible causes: accounts that are not homes, extra bills when tenants change, a lagging Census estimate.');r+=2
head(sh,r,['Balance for the calibration year','Units','How']);r+=1
def bal(lab,f,how,nm,fmt=I0):
  global r
  put(sh,r,1,lab,wrap=True);put(sh,r,2,f,fmt,name=nm);put(sh,r,3,how);r+=1
bal('Dwellings used in the model',f"=IF({N['path']}=\"B\",PathB_Stock!$J${PS_ROW+NS},{N['dw']})",'Assumptions: path and count switches','u_dw')
bal('Occupied',f"=IF({N['path']}=\"B\",PathB_Stock!$AC${PS_ROW+NS},SUMPRODUCT(Rake!$F${t0}:$F${t1},Rake!$E${t0}:$E${t1}))",'survey occupancy by type','u_occ')
bal('Vacant',f"={N['u_dw']}-{N['u_occ']}",'by difference','u_vac')
bal('Individually metered customers',f'={AY(4)}','Schedule R','u_r')
bal('Master-metered dwellings',f'={AY(6)}','Schedule MMA','u_m')
bal('Billed homes',f"={N['u_r']}+{N['u_m']}",'','u_b')
bal('Accounts that must sit on vacant homes (balancing item)',f"={N['u_b']}-{N['u_occ']}",'billed homes minus occupied','u_bv')
bal('Vacant homes that hold an account, at most',f"=MAX(0,MIN({N['u_bv']},{N['u_vac']}))",'cannot exceed vacant homes','u_vh')
bal('Accounts left with no dwelling (unexplained)',f"=MAX(0,{N['u_b']}-{N['u_dw']})",'possible house meters, second meters or a low Census count','u_x')
bal('Dwellings left with no account',f"=MAX(0,{N['u_dw']}-{N['u_b']})",'','u_na')
r+=1;sec(sh,r,'B. Segment table',12);r+=1
head(sh,r,['Segment','Building type','Year built','Heating fuel','Dwellings (units)','Occupied (units)','Vacant (units)','Individually metered (units)','Master-metered (units)','Library samples (n)','Weight for master-metering','Provenance']);r+=1;n0=r;n1=r+NS-1
# master-meter weights by type x electric flag, worked on the grid in columns after the rake
gc=RC+2;head('Rake',k0-1,['Master-meter weight','Master-metered dwellings'],gc);S['Rake'].column_dimensions[L(gc)].width=14;S['Rake'].column_dimensions[L(gc+1)].width=16
for (t,v,f),i in GRID.items():
  if t in('SFD','SFA'):put('Rake',i,gc,0,I0);put('Rake',i,gc+1,0,I0);continue
  put('Rake',i,gc,f"={L(RC)}{i}*{N['mv%d'%(V.index(v)+1)]}",I0)
  el=f in('Resistance','Heat pump');fs=('Resistance','Heat pump') if el else('Gas','Other/none')
  den='+'.join(f'SUMIFS({L(gc)}${k0}:{L(gc)}${k1},$A${k0}:$A${k1},$A{i},$D${k0}:$D${k1},"{x}")' for x in fs)
  sh_t={'MF2-4':N['mma_MF2-4'],'MF5-49':f"({N['mma_MF5-49']}+{N['gar']}*{N['mma_MF50+']})",'MF50+':f"({N['mma_MF50+']}*(1-{N['gar']}))"}[t]+f"/({N['mma_MF2-4']}+{N['mma_MF5-49']}+{N['mma_MF50+']})"
  put('Rake',i,gc+1,f"={N['u_m']}*{sh_t}*{N['mel'] if el else '(1-'+N['mel']+')'}*{L(gc)}{i}/({den})",I0)
for i,(sid,ts,vs,f,ty,vl) in enumerate(SEG):
  rr=n0+i;cells=[GRID[(t,v,f)] for t in ts for v in vs]
  put(sh,rr,1,sid);put(sh,rr,2,ty);put(sh,rr,3,vl);put(sh,rr,4,f)
  put(sh,rr,5,f'=IF({N["path"]}="B",PathB_Stock!J{PS_ROW+i},'+'+'.join(f'Rake!{L(RC)}{c}' for c in cells)+')',I0)
  put(sh,rr,6,f'=IF({N["path"]}="B",PathB_Stock!AC{PS_ROW+i},'+'+'.join(f"Rake!{L(RC)}{GRID[(t,v,f)]}*{N['occ_'+t]}" for t in ts for v in vs)+')',I0)
  put(sh,rr,7,f'=E{rr}-F{rr}',I0);put(sh,rr,9,'='+'+'.join(f'Rake!{L(gc+1)}{c}' for c in cells),I0);put(sh,rr,8,f'=E{rr}-I{rr}',I0)
  put(sh,rr,10,f'=Inputs!E{s0+i}',I0);put(sh,rr,11,f'=I{rr}/E{rr}',P1);put(sh,rr,12,'C total, U split')
S[sh].cell(n0-1,11).value='Master-metered share'
r=n1+1;put(sh,r,1,'Total',bold=True)
for c in range(5,11):put(sh,r,c,f'=SUM({L(c)}{n0}:{L(c)}{n1})',I0,True,TF)
put(sh,r,11,f'=I{r}/E{r}',P1,True,TF);uT=r
r+=2;put(sh,r,1,'"Single-family, type not split" holds the few detached and row homes heated by oil, propane, other fuels or nothing: five library samples, too few to split.')
U=lambda c:rng('Units',c,n0,n1)
# ---------------- Use per home
sh='Use_per_Home';title(sh,'Use per home: library averages before calibration (occupied dwelling, 2018 weather, site energy)','All U: simulated, not metered. The checked comparison: the library used about 16% more electricity per home than was billed in 2018.')
widths(sh,[10,28,12,13]+[13]*12);r=4;head(sh,r,['Segment','Building type','Year built','Heating fuel','Heating (kWh)','Cooling (kWh)','Water heating (kWh)','Other (kWh)','Electricity total (kWh)','Gas heating (therms)','Gas water heating (therms)','Gas other (therms)','Gas total (therms)','Oil and propane (therms)','Floor area (sq ft)','Electricity, low (kWh)','Electricity, high (kWh)','Provenance']);p0=5;p1=p0+NS-1
for i,g in enumerate(SEG):
  rr=p0+i;q=s0+i
  for j,v in enumerate((g[0],g[4],g[5],g[3])):put(sh,rr,1+j,v)
  for c,ic in((5,'F'),(6,'G'),(7,'H'),(8,'I'),(10,'J'),(11,'K'),(12,'L'),(14,'M'),(15,'N')):put(sh,rr,c,f'=Inputs!{ic}{q}',I0)
  put(sh,rr,9,f'=SUM(E{rr}:H{rr})',I0);put(sh,rr,13,f'=SUM(J{rr}:L{rr})',I0);put(sh,rr,16,f'=I{rr}-1.96*Inputs!R{q}',I0);put(sh,rr,17,f'=I{rr}+1.96*Inputs!R{q}',I0);put(sh,rr,18,'U')
r=p1+1;put(sh,r,1,'All occupied, model mix',bold=True)
for c in list(range(5,16)):put(sh,r,c,f'=SUMPRODUCT({L(c)}{p0}:{L(c)}{p1},{U(6)})/SUM({U(6)})',I0,True,TF)
put(sh,r+1,1,'Low and high are 95% sampling error only. They do not cover the library being wrong. Vacant homes use the shares in Inputs G.');S[sh].freeze_panes='E5'
# ---------------- Weather
sh='Weather';title(sh,'Weather: degree days and the move from the calibration year to another year','End uses other than heating and cooling are held constant. Library year is 2018 (calendar); bills use a half-month lag.')
widths(sh,[46,18,18,18,18,18,18,18,18,18]);cal=f"Inputs!$B${d0}:$G${d2}";bil=f"Inputs!$H${d0}:$M${d1}";yr=f"Inputs!$A${d0}:$A${d2}";yb=f"Inputs!$A${d0}:$A${d1}"
hc=f"MATCH({N['hb']},{{55,60,62,65}},0)";cc=f"(4+MATCH({N['cb']},{{65,70}},0))"
r=4;head(sh,r,['Degree days (F-days)','Heating','Cooling','How']);r+=1
for lab,nm,yy,bk in(('Library weather, 2018','18','2018','c'),('Calibration year, billing lag','cy',N['Y'],'b'),('Calibration year, calendar','cyc',N['Y'],'c'),('Year to report','tw',f"IF(ISNUMBER(MATCH({N['tw']},{yr},0)),{N['tw']},VALUE({N['tw']}))",'c')):
  R_,Yc=(cal,yr) if bk=='c' else(bil,yb)
  put(sh,r,1,lab)
  for c,k,x in((2,'h',hc),(3,'c',cc)):put(sh,r,c,f"=INDEX({R_},MATCH({yy},{Yc},0),{x})",I0,name=f'dd{k}{nm}')
  put(sh,r,4,'calendar year' if bk=='c' else 'half this month, half last month');r+=1
r+=1;head(sh,r,['Multiplier','Heating','Cooling','How']);r+=1
put(sh,r,1,'Library 2018 to calibration year')
for c,k,s in((2,'h','sh'),(3,'c','sc')):put(sh,r,c,f"=1+{N[s]}*({N['dd'+k+'cy']}/{N['dd'+k+'18']}-1)",R3,name='wc'+k)
r+=1;put(sh,r,1,'Calibration year to year to report')
for c,k,s in((2,'h','sh'),(3,'c','sc')):put(sh,r,c,f"=1+{N[s]}*({N['dd'+k+'tw']}/{N['dd'+k+'cyc']}-1)",R3,name='wt'+k)
put(sh,r,4,'used below; both years on calendar degree days, so the calibration year returns its own total');r+=2;WR=r
# ---------------- Stock sheets
EU=['Heating','Cooling','Water heating','Other'];GU=['Gas heating','Gas water heating','Gas other']
def stock(shn,ttl,sub,x=0):
  title(shn,ttl,sub);widths(shn,[10,28,12,13]+[13]*18)
  head(shn,4,['Segment','Building type','Year built','Heating fuel']+[f'Individually metered: {x} (MWh)' for x in EU]+[f'MEMO, counted in S2. Master-metered: {x} (MWh)' for x in EU]+['Electricity total, residential accounts (MWh)']+[f'{x} (therms)' for x in GU]+['Gas total (therms)','Oil and propane (therms)'])
  for i,g in enumerate(SEG):
    for j,v in enumerate((g[0],g[4],g[5],g[3])):put(shn,5+i,1+j,v)
    rr=5+i;put(shn,rr,13,f'=SUM(E{rr}:H{rr})',I0);put(shn,rr,17,f'=SUM(N{rr}:P{rr})',I0)
  rr=5+NS+x;put(shn,rr,1,'Total',bold=True)
  if x:put(shn,rr-1,1,'Block');put(shn,rr-1,2,'Central-plant gas, 5+ unit buildings');put(shn,rr-1,3,'not known');put(shn,rr-1,4,'Flats served not known')
  for c in range(5,19):put(shn,rr,c,f'=SUM({L(c)}5:{L(c)}{4+NS+x})',I0,True,TF)
  S[shn].freeze_panes='E5'
b0,b1,bT=5,4+NS,5+NS
stock('Stock_Before','Stock energy before calibration: dwellings x library use, 2018 weather','Consumption, including any used from rooftop solar. U throughout.')
VR=['vr_e_heat','vr_e_cool','vr_e_wh','vr_e_oth']
for i in range(NS):
  rr=5+i;u=n0+i;p=p0+i
  eq=lambda cu,vr:f"Units!{cu}{u}*(Units!F{u}+Units!G{u}*{N[vr]}*{N['vu']})/Units!E{u}"
  for j in range(4):
    put('Stock_Before',rr,5+j,f"={eq('H',VR[j])}*Use_per_Home!{L(5+j)}{p}/1000",I0);put('Stock_Before',rr,9+j,f"={eq('I',VR[j])}*Use_per_Home!{L(5+j)}{p}/1000",I0)
  for j,vr in enumerate(('vr_g_heat','vr_g_wh','vr_g_oth')):put('Stock_Before',rr,14+j,f"={eq('E',vr)}*Use_per_Home!{L(10+j)}{p}",I0)
  put('Stock_Before',rr,18,f"={eq('E','vr_o_tot')}*Use_per_Home!N{p}",I0)
# ---------------- Path B: national library (PathB_Library, PathB_Stock, PathB_Score)
sh='PathB_Library';title(sh,'Path B, library and national inputs','ResStock 2025.1, DC baseline (upgrade 0), 2018 weather, and the other national files Path B needs. Simulated homes, not meters: U. Blocks marked DC ONLY score the method; another community leaves them out.')
widths(sh,[50]+[14]*15);r=4;FB=B['fact']
def fact(lab,v,fm,note,nm=None,inp=True):
  global r
  put(sh,r,1,lab,wrap=True);put(sh,r,2,v,fm,inp=inp,name=nm);put(sh,r,3,note);r+=1
sec(sh,r,'A. What the library is',14);r+=1;head(sh,r,['Item','Value','Note']);r+=1
fact('Release','ResStock 2025 release 1',None,'OEDI data lake, 2025/resstock_amy2018_release_1, baseline only [N1]');fact('Weather year',2018,'0','Actual year 2018, one DC file: '+FB['wcity'])
fact('Stock year it represents','2015-2019',None,'Type, age, fuel and tenure come from Census PUMS 2015-2019, placed by 2012-2016 Census tract counts; equipment mainly from RECS 2020 (ResStock technical reference guide, 2025.1). The total equals the July 2018 housing estimate within 0.1%')
fact('Models for DC',FB['n'],I0,'Smallest areas published: five PUMAs with '+', '.join(str(v) for v in FB['puma'].values())+' models. Too few for the segments below, so DC is used whole','pb_n');fact('Of which occupied',FB['n_occ'],I0,'','pb_no')
fact('Dwellings each model stands for',FB['weight'],I1,'The same for every model','pb_w');fact('Dwellings in the library',f"={N['pb_n']}*{N['pb_w']}",I0,'','pb_dw',False)
fact('Vacant share of dwellings',f"=1-{N['pb_no']}/{N['pb_n']}",P1,'Census 2015-2019: see block B','pb_vac',False);fact('Models with any gas use',FB['gas_n'],I0,'','pb_gn');fact('Models with rooftop solar',FB['pv_n'],I0,'So the library is close to a stock without solar')
fact('Heating degree days, library weather file (base 60 F)',B['wfile'][0],I0,f"Station at {FB['lat']}, {FB['lon']}: Reagan National, the airport used for DC. The file is DC's own weather",'pb_wh');fact('Same, NOAA station record, 2018',f"=INDEX(Inputs!$C${d0}:$C${d2},MATCH(2018,Inputs!$A${d0}:$A${d2},0))",I0,'USW00013743 [W1]','pb_nh',False)
fact('Cooling degree days, library weather file (base 65 F)',B['wfile'][2],I0,'','pb_wc');fact('Same, NOAA station record, 2018',f"=INDEX(Inputs!$F${d0}:$F${d2},MATCH(2018,Inputs!$A${d0}:$A${d2},0))",I0,'','pb_nc',False)
r+=1;sec(sh,r,'B. Library dwellings against the Census, by building type',14);r+=1
head(sh,r,['Units in structure','Library models (n)','Library dwellings','ACS 2015-2019 dwellings [C4]','90% margin (+/-)','Library / ACS 2015-2019 - 1','ACS 2025 dwellings [C2]','Library share','ACS 2025 share','Flag']);r+=1;pt0=r;ac=B['acs19']['b25024']
for i,(lab,k,j) in enumerate((('1, detached','Single-Family Detached',(2,)),('1, attached','Single-Family Attached',(3,)),('2','2 Unit',(4,)),('3 or 4','3 or 4 Unit',(5,)),('5 to 9','5 to 9 Unit',(6,)),('10 to 19','10 to 19 Unit',(7,)),('20 to 49','20 to 49 Unit',(8,)),('50 or more','50 or more Unit',(9,)),('Mobile home, boat, RV',None,(10,11)))):
  put(sh,r,1,lab);put(sh,r,2,B['types'].get(k,0),I0,inp=True);put(sh,r,3,f"=B{r}*{N['pb_w']}",I0);put(sh,r,4,sum(ac[f'E{x:03d}'] for x in j),I0,inp=True);put(sh,r,5,sum(ac[f'M{x:03d}']**2 for x in j)**.5,I0,inp=True)
  put(sh,r,6,f'=C{r}/D{r}-1',P1);put(sh,r,7,f'=Inputs!B{c0+i}'+(f'+Inputs!B{c0+i+1}' if len(j)>1 else ''),I0);put(sh,r,10,'U; M (survey)');r+=1
put(sh,r,1,'Total',bold=True)
for c in(2,3,4,7,8,9):put(sh,r,c,f'=SUM({L(c)}{pt0}:{L(c)}{r-1})',P1 if c>7 else I0,True,TF)
put(sh,r,6,f'=C{r}/D{r}-1',P1,True,TF)
for i in range(pt0,r):put(sh,i,8,f'=C{i}/C${r}',P1);put(sh,i,9,f'=G{i}/G${r}',P1)
N['pb_a19']=f'PathB_Library!$D${r}';r+=1;ae=B['acs19']['b25002'];put(sh,r,1,'Vacant share, ACS 2015-2019');put(sh,r,4,ae['E003']/ae['E001'],P1,inp=True);r+=2
sec(sh,r,'C. National annual series Path B needs beyond Inputs, block B',14);r+=1
head(sh,r,['Year','Dwellings, 1 July [C1, C5]','EIA residential sales (GWh) [E1]','EIA residential customers [E1]','EIA residential solar (GWh) [E3]','Of which on site (share)','EIA residential gas (therms) [E2, E4]','EIA residential gas customers [E6]','Customers / dwellings, electricity','Flag']);r+=1;pa0=r
for y in Y:
  i=a0+y-2018;put(sh,r,1,y,'0');put(sh,r,2,f'=Inputs!B{i}' if y>2019 else B['pep'][str(y)],I0,inp=y<2020);put(sh,r,3,f'=Inputs!G{i}',I1);put(sh,r,4,f'=Inputs!H{i}',I0);put(sh,r,5,B['solar'][str(y)],I1,inp=True)
  put(sh,r,6,f"=IF(A{r}>=2025,{N['ons25']},IF(A{r}=2024,{N['ons24']},{N['ons23']}))",P1);put(sh,r,7,f'=Inputs!I{i}*Inputs!K{i}*10',I0);put(sh,r,8,B['gascust'][str(y)],I0,inp=True);put(sh,r,9,f'=D{r}/B{r}',P1);put(sh,r,10,'M; solar U');r+=1
pa1=r-1;PA=lambda c,y:f"INDEX(PathB_Library!${c}${pa0}:${c}${pa1},MATCH({y},PathB_Library!$A${pa0}:$A${pa1},0))"
put(sh,r,1,'Customers well below dwellings are the sign of master metering: see PathB_Score, part G.');r+=2
sec(sh,r,'D. Library electricity by month, all DC homes, 2018 weather (GWh, calendar months)',14);r+=1;head(sh,r,['Month','Total','Heating','Cooling','Other (days only)','Flag']);r+=1;pm0=r
for m_,a in enumerate(B['months']):
  put(sh,r,1,m_+1,'0')
  for j,v in enumerate(a):put(sh,r,2+j,round(v,4),I1,inp=True)
  put(sh,r,5,f'=B{r}-C{r}-D{r}',I1);put(sh,r,6,'U');r+=1
put(sh,r,1,'Year',bold=True)
for c in(2,3,4,5):put(sh,r,c,f'=SUM({L(c)}{pm0}:{L(c)}{r-1})',I1,True,TF)
pmT=r;r+=2
sec(sh,r,'E. Spread across homes: annual electricity (kWh) at each percentile, all homes',14);r+=1;head(sh,r,['Percentile (% of homes below)','ResStock DC','RECS 2020, South Atlantic, DC type mix [R1]','RECS 2020, DC sample, DC type mix [R1]','Flag']);r+=1;pp0=r
put(sh,r,1,0,I1);[put(sh,r,c,0,I0) for c in(2,3,4)];put(sh,r,5,'zero point, for interpolation');r+=1
for a,b_,c_ in zip(B['pct'],B['recs']['SA']['pct'],B['recs']['DC']['pct']):
  put(sh,r,1,a[0],I1);put(sh,r,2,round(a[1],1),I0,inp=True);put(sh,r,3,round(b_[1],1),I0,inp=True);put(sh,r,4,round(c_[1],1),I0,inp=True);put(sh,r,5,'U; M (survey)');r+=1
pp1=r-1;r+=1
sec(sh,r,'F. RECS 2020 averages per occupied home: the naive rival (South Atlantic) and, as a memo, the DC sample [R1]',16);r+=1
head(sh,r,['Building type','Electric heat (1 = yes)','South Atlantic: homes in sample','Electricity (kWh)','Heating (kWh)','Cooling (kWh)','Gas (therms)','Floor area (sq ft)','DC: homes in sample','Electricity (kWh)','Heating (kWh)','Cooling (kWh)','Gas (therms)','Floor area (sq ft)','Flag']);r+=1;RC_={}
for a,b_ in zip(B['recs']['SA']['cells'],B['recs']['DC']['cells']):
  put(sh,r,1,a[0]);put(sh,r,2,a[1])
  for j,v in enumerate(a[2:]+b_[2:]):put(sh,r,3+j,round(v,2),I0,inp=True)
  put(sh,r,15,'M (survey, modelled end uses)'+('; DC: average of the type, too few homes in the cell' if (a[0],a[1])==('SFD',1) else ''));RC_[(a[0],a[1])]=r;r+=1
head(sh,r,['Gas-heated homes only','','South Atlantic: homes','','','','Gas (therms)','','DC: homes','','','','Gas (therms)','','Flag']);r+=1;RG={}
for a,b_ in zip(B['recs']['SA']['gas'],B['recs']['DC']['gas']):
  put(sh,r,1,a[0]);put(sh,r,3,a[1],I0,inp=True);put(sh,r,7,round(a[2],2),I0,inp=True);put(sh,r,9,b_[1],I0,inp=True);put(sh,r,13,round(b_[2],2),I0,inp=True);put(sh,r,15,'M (survey)');RG[a[0]]=r;r+=1
r+=1;sec(sh,r,'G. Degree days by month for the monthly test (F-days, base 60 heating, 65 cooling) and DC ONLY: residential sales as billed',14);r+=1
head(sh,r,['Month','Days','2018: heating','2018: cooling','2018: billed, R + MMA (GWh) [P1]','2018: EIA solar (GWh)','2022: heating','2022: cooling','2022: billed, R + MMA (GWh) [P1]','2022: EIA solar (GWh)','Flag']);r+=1;pd0=r;ML=[31,31,28,31,30,31,30,31,31,30,31,30,31]
for i in range(13):
  put(sh,r,1,'December before' if i==0 else i);put(sh,r,2,ML[i],I0)
  for c,y in((3,'2018'),(7,'2022')):
    put(sh,r,c,round(B['mdd'][y][i][0],2),I0,inp=True);put(sh,r,c+1,round(B['mdd'][y][i][1],2),I0,inp=True)
    if i:put(sh,r,c+2,B['bill'][y][i-1],I1,inp=True);put(sh,r,c+3,B['msol'][y][i-1],I2,inp=True)
  put(sh,r,11,'M; solar U');r+=1
r+=1;sec(sh,r,'H. DC ONLY: residential accounts by monthly use, 2017-18 [P6]',14);r+=1
head(sh,r,['Band (kWh a month)','Upper limit','Not on discount rate, sample (accounts)','Average (kWh a month)','On discount rate (accounts)','Average (kWh a month)','Share of all, weighted','Cumulative share','Flag']);r+=1;pb0=r
for a in B['dist']:
  put(sh,r,1,f'{a[0]}-{a[1]}' if a[1] else f'{a[0]} and over');put(sh,r,2,a[1] if a[1] else 'open',I0)
  for j,v in enumerate(a[2:]):put(sh,r,3+j,v,I0,inp=True)
  r+=1
pb1=r-1
put(sh,r,1,'Total',bold=True)
for c in(3,5):put(sh,r,c,f'=SUM({L(c)}{pb0}:{L(c)}{pb1})',I0,True,TF)
for i in range(pb0,pb1+1):put(sh,i,7,f'=C{i}/C${r}*(1-B${r+1})+E{i}/E${r}*B${r+1}',P1);put(sh,i,8,f'=SUM(G${pb0}:G{i})',P1);put(sh,i,9,'M; first group is a sample')
r+=1;put(sh,r,1,'Weight of discount customers');put(sh,r,2,f'=E{r-1}/Inputs!D{a0}',P1);put(sh,r,3,'All discount customers over Schedule R customers, 2018. No distribution for 2021-22 was found: that filing gives only kWh in and above the first 400 a month');r+=2
sec(sh,r,'I. DC ONLY: master-metered apartments and heat-pump rate',14);r+=1;head(sh,r,['Item','Value','Note']);r+=1
fact('Master-metered accounts in the 2014-16 list',B['mma'][0],I0,'[P2]');fact('Dwellings on them',B['mma'][1],I0,'');fact('Average use per dwelling (kWh a year)',B['mma'][2],I0,'Weighted by dwellings; source rounds to 10 kWh a month','pb_mmal')
for y in('2014','2015','2016'):fact(f'Median account, {y}, from the merged bands (kWh per dwelling a month)',B['mmaband'][y],I0,'Accounts, not dwellings [P2]')
r+=1;sec(sh,r,'J. Spread by segment, occupied homes. Percentiles need ten models or more',14);r+=1
head(sh,r,['Segment','Models, all','Models, occupied','Electricity, mean (kWh)','Std deviation (kWh)','10th percentile','Median','90th percentile','Gas, mean (therms)','Std deviation (therms)','10th percentile','Median','90th percentile','Flag']);r+=1;pj0=r
for i,(s,g) in enumerate(zip(B['seg'],SEG)):
  put(sh,r,1,f'{g[0]}: {g[4]}, {g[5]}, {g[3]}');put(sh,r,2,s['n_all'],I0,inp=True);put(sh,r,3,f'=Inputs!E{s0+i}',I0);put(sh,r,4,f'=Use_per_Home!I{p0+i}',I0);put(sh,r,9,f'=Use_per_Home!M{p0+i}',I0)
  for c,k,qk in((5,'sd_e','q_e'),(10,'sd_g','q_g')):
    put(sh,r,c,round(s[k],1),I0,inp=True)
    for j,v in enumerate(s[qk]):put(sh,r,c+1+j,'n/a' if v is None else round(v,1),I0,inp=True)
  put(sh,r,14,'U');r+=1
pj1=r-1;S[sh].freeze_panes='B4'
r+=1;sec(sh,r,'K. DC ONLY: Schedule R, all customers, 2022, use in and above the first 400 kWh of each month [P8]',14);r+=1
head(sh,r,['Month','Customers','First 400 kWh (kWh)','Above 400 kWh (kWh)','First 400, per customer (kWh)','All, per customer (kWh)','Flag']);r+=1;pk0=r
for i,a in enumerate(B['blk']):
  put(sh,r,1,i+1,'0')
  for j,v in enumerate(a):put(sh,r,2+j,v,I0,inp=True)
  put(sh,r,5,f'=C{r}/B{r}',I1);put(sh,r,6,f'=(C{r}+D{r})/B{r}',I1);put(sh,r,7,'M');r+=1
put(sh,r,1,'Year',bold=True)
for c in(5,6):put(sh,r,c,f'=SUM({L(c)}{pk0}:{L(c)}{r-1})',I0,True,TF)
N['blk']=f'PathB_Library!$E${r}';N['blka']=f'PathB_Library!$F${r}';r+=2
sec(sh,r,'L. Yearly use in the first 400 kWh of each billed month of 2022 (kWh), by segment, if yearly use is multiplied by the factor in the heading. Worked out home by home in prep_pathB.py',44);r+=1
gr_=B['b400']['grid'];BK4=(('adj','ResStock, 2022 degree days'),('raw','ResStock, 2018 weather'),('SA','RECS South Atlantic'),('DC','RECS DC sample'));nG=len(gr_)
for q_,(k_,l_) in enumerate(BK4):put(sh,r,2+q_*nG,l_,bold=True)
r+=1;put(sh,r,1,'Factor',bold=True);pg=r
for q_ in range(4):
  for j,v in enumerate(gr_):put(sh,r,2+q_*nG+j,v,I2,True,inp=True)
r+=1;pl0=r
for i,g in enumerate(SEG):
  put(sh,r,1,g[0])
  for q_,(k_,l_) in enumerate(BK4):
    for j,v in enumerate(B['b400'][k_][i]):put(sh,r,2+q_*nG+j,round(v,1),I0,inp=True)
  r+=1
pl1=r-1;put(sh,r,1,'U; RECS M (survey). Other rows of the RECS homes: vacant homes at zero use, as elsewhere');r+=1
# ---- PathB_Stock
sh='PathB_Stock';title(sh,'Path B, stock: ResStock use per home x national counts, scaled to EIA sales','No Pepco, Washington Gas or DC table is used, except the master-metered share (column I), which only applies the overlap rule with S2 and weights the scoring. Totals are fitted to EIA sales; the split is U.')
widths(sh,[10,28,12,13]+[13]*30);r=4;sec(sh,r,'A. Calibration: one factor per fuel, as any community could do it',12);r+=1
head(sh,r,['Step','','','','Electricity (GWh)','Gas (therms)','Flag','Note']);r+=1
PS0=PS_ROW;PS1=PS0+NS-1;PQ=lambda c:f'PathB_Stock!${c}${PS0}:${c}${PS1}'
def pl(lab,e_,g_,fl_,note,nm,fe=I1,fg=I0):
  global r
  put(sh,r,1,lab);put(sh,r,5,e_,fe,name='pb_e'+nm);put(sh,r,6,g_,fg,name='pb_g'+nm);put(sh,r,7,f'=IF({N["bsc"]}=1,"C","U")' if fl_=='C' else fl_);put(sh,r,8,note);r+=1
wtot=lambda W,h,c,b,x,y_:f"SUMPRODUCT({PQ(W)},{PQ(h)}*{x}+{PQ(c)}*{y_}+{PQ(b)})"
gtot=lambda W,h,b,x:f"SUMPRODUCT({PQ(W)},{PQ(h)}*{x}+{PQ(b)})"
pl('Uncalibrated, 2018 weather','='+wtot('J','L','M','N',1,1)+'/1000000','='+gtot('J','O','P',1),'U','Dwellings in use x library use per home','0')
pl('Uncalibrated, calibration-year weather','='+wtot('J','L','M','N',N['wch'],N['wcc'])+'/1000000','='+gtot('J','O','P',N['wch']),'U','Heating and cooling moved by degree days; nothing else moves','1')
pl('Share of dwellings covered by residential sales',f"=IF({N['mmB']}=1,1,MIN(1,{PA('D',N['Y'])}/{PA('B',N['Y'])}))",f"=E{r}",'J','Assumptions: 1 if the utility files master-metered apartments as residential, else customers / dwellings','cov',P1,P1)
pl('Control: EIA residential sales plus on-site solar; EIA residential gas',f"={PA('C',N['Y'])}+{N['sol']}*{PA('E',N['Y'])}*{PA('F',N['Y'])}",f"={PA('G',N['Y'])}",'M; solar U','EIA-861 or 861M; EIA-176 or the state series','c')
pl('FACTOR: library to calibrated',f"={N['pb_ec']}/({N['pb_e1']}*{N['pb_ecov']})",f"={N['pb_gc']}/{N['pb_g1']}",'C','One factor per fuel for every home','k',R3,R3)
pl('Calibrated',f"={N['pb_e1']}*{N['pb_ek']}",f"={N['pb_g1']}*IF({N['gsB']}=1,{N['pb_gk']},1)",'C','Electricity equals the control when every dwelling is covered. Gas: at library use unless the gas switch is 1','x')
put(sh,r,1,'APARTMENT GAS NOT PLACED: residential gas the library does not hold');put(sh,r,6,f"={N['pb_gc']}-{N['pb_gx']}",I0,True,name='pb_gnp');put(sh,r,7,'U');put(sh,r,8,'Shown as one block, not spread over houses. In DC it is mostly central boilers in apartment buildings');r+=1
pl('Uncalibrated / control - 1',f"={N['pb_e1']}*{N['pb_ecov']}/{N['pb_ec']}-1",f"={N['pb_g1']}/{N['pb_gc']}-1",'','Error of the library as published, once homes are counted by the Census','err',P1,P1)
assert r<PS0-2
r=PS0-2;sec(sh,r,'B. Segments. Per-dwelling columns blend occupied and vacant homes, 2018 weather',33);r+=1
head(sh,r,['Segment','Building type','Year built','Heating fuel','Library dwellings','Library occupied','Census dwellings','Census occupied','Master-metered share (overlap rule only)','Dwellings in use','Heating by electricity (1 = yes)','Electric heating (kWh)','Cooling (kWh)','Other electricity (kWh)','Gas heating (therms)','Other gas (therms)','5+ unit building (1 = yes)','Library mix: electric heating (kWh)','Library mix: cooling (kWh)','Library mix: other electricity (kWh)','Library mix: gas heating (therms)','Library mix: other gas (therms)','RECS South Atlantic (kWh)','RECS South Atlantic (therms)','RECS DC sample (kWh)','RECS DC sample (therms)','RECS South Atlantic heating (kWh)','RECS South Atlantic cooling (kWh)','Occupied in use','Uncalibrated, calibration year (kWh per home)','Calibrated (kWh per home)','Uncalibrated (therms per home)','As used: gas switch on Assumptions (therms per home)','Calibrated electricity (MWh)','Gas as used (therms)','Flag'])
CDW=f"({AY(2)}/{N['dw']})";S[sh].column_dimensions['A'].width=34
for i,(g,s) in enumerate(zip(SEG,B['seg'])):
  rr=PS0+i;cells=[GRID[(t,v,g[3])] for t in g[1] for v in g[2]];q=p0+i;big_=g[1][0] in('MF5-49','MF50+');eh=int(g[3] in('Resistance','Heat pump'))
  for j,v in enumerate((g[0],g[4],g[5],g[3])):put(sh,rr,1+j,v)
  put(sh,rr,5,f"=PathB_Library!B{pj0+i}*{N['pb_w']}",I0);put(sh,rr,6,f"=PathB_Library!C{pj0+i}*{N['pb_w']}",I0)
  put(sh,rr,7,'=('+'+'.join(f'Rake!{L(RC)}{c}' for c in cells)+f')*{CDW}',I0);put(sh,rr,8,'=('+'+'.join(f"Rake!{L(RC)}{GRID[(t,v,g[3])]}*{N['occ_'+t]}" for t in g[1] for v in g[2])+f')*{CDW}',I0)
  put(sh,rr,9,'=('+'+'.join(f'Rake!{L(gc+1)}{c}' for c in cells)+f')/({"+".join(f"Rake!{L(RC)}{c}" for c in cells)})',P1)
  put(sh,rr,10,f"=IF({N['cntB']}=1,G{rr},E{rr})",I0);put(sh,rr,11,eh);put(sh,rr,17,int(big_))
  put(sh,rr,29,f"=IF({N['cntB']}=1,H{rr},F{rr})",I0)
  def bl(col,vr,o_,d_):return f"Use_per_Home!{col}{q}*({o_}+({d_}-{o_})*{N[vr]}*{N['vu']})/{d_}"
  for c,o_,d_ in((12,f'AC{rr}',f'J{rr}'),(18,f'F{rr}',f'E{rr}')):
    put(sh,rr,c,'='+bl('E','vr_e_heat',o_,d_),I0);put(sh,rr,c+1,'='+bl('F','vr_e_cool',o_,d_),I0);put(sh,rr,c+2,'='+bl('G','vr_e_wh',o_,d_)+'+'+bl('H','vr_e_oth',o_,d_),I0)
    put(sh,rr,c+3,'='+bl('J','vr_g_heat',o_,d_),I0);put(sh,rr,c+4,'='+bl('K','vr_g_wh',o_,d_)+'+'+bl('L','vr_g_oth',o_,d_),I0)
  T4=lambda t:'MF5+' if t in('MF5-49','MF50+') else t
  def rc(c):return '=('+'+'.join(f'PathB_Library!{c}{RC_[(T4(t),eh)]}' for t in g[1])+f')/{len(g[1])}'
  def rg2(c):return '=('+'+'.join(f'PathB_Library!{c}{RG[T4(t)] if g[3]=="Gas" else RC_[(T4(t),eh)]}' for t in g[1])+f')/{len(g[1])}'
  for c,f_ in((23,rc('D')),(24,rg2('G')),(25,rc('J')),(26,rg2('M')),(27,rc('E')),(28,rc('F'))):put(sh,rr,c,f_,I0)
  put(sh,rr,30,f"=L{rr}*{N['wch']}+M{rr}*{N['wcc']}+N{rr}",I0);put(sh,rr,31,f"=AD{rr}*{N['pb_ek']}",I0);put(sh,rr,32,f"=O{rr}*{N['wch']}+P{rr}",I0);put(sh,rr,33,f"=AF{rr}*IF({N['gsB']}=1,{N['pb_gk']},1)",I0);put(sh,rr,34,f'=AE{rr}*J{rr}/1000',I0);put(sh,rr,35,f'=AG{rr}*J{rr}',I0);put(sh,rr,36,'U')
rr=PS1+1;put(sh,rr,1,'Total',bold=True)
for c in(5,6,7,8,10,29,34,35):put(sh,rr,c,f'=SUM({L(c)}{PS0}:{L(c)}{PS1})',I0,True,TF)
pT=rr
for c,f_ in((30,f"={N['pb_e1']}*1000000/J{rr}"),(31,f"={N['pb_ex']}*1000000/J{rr}"),(32,f"={N['pb_g1']}/J{rr}"),(33,f"={N['pb_gx']}/J{rr}")):put(sh,rr,c,f_,I0,True,TF)
r=rr+2;sec(sh,r,'C. By building type and heating, calibration year',12);r+=1
head(sh,r,['Group','','','','Dwellings','Uncalibrated (kWh per home)','Calibrated (kWh per home)','Path A (kWh per home, individually metered)','Uncalibrated (therms per home)','As used (therms per home)']);r+=1
def grp(lab,mk,ptA=None):
  global r
  put(sh,r,1,lab);put(sh,r,5,f'=SUMPRODUCT({mk}*{PQ("J")})',I0)
  for c,k in((6,'AD'),(7,'AE'),(9,'AF'),(10,'AG')):put(sh,r,c,f'=SUMPRODUCT({mk}*{PQ("J")}*{PQ(k)})/E{r}',I0)
  put(sh,r,8,ptA,I0);r+=1
for t in [TL[x] for x in T[:2]]+[SFO]+[TL[x] for x in T[2:]]:grp(t,f'({PQ("B")}="{t}")',f"=IF({N['path']}=\"A\",SUMIFS({rng('Stock_Energy',13,5,4+NS)},{rng('Stock_Energy',2,5,4+NS)},A{r})*1000/SUMIFS({U(8)},{U(2)},A{r}),\"switch to A\")")
for f in F:grp('Heated by: '+f,f'({PQ("D")}="{f}")')
S[sh].freeze_panes=None
# ---- PathB_Score
sh='PathB_Score';title(sh,'Path B, scored against what DC measures and most places do not','Error = method / measured - 1, so plus means too high. No 2025 benchmarking record was opened. C where scored here; U in any other community. Every score is from one city.')
widths(sh,[64,11,15]+[13]*13+[70]);r=4;sec(sh,r,'A. Library, weather and factors for each scored year',17);r+=1
YS=(2018,2022,2024);head(sh,r,['Quantity','Unit','2018','2022','2024','','Note']);r+=1;YC={2018:'C',2022:'D',2024:'E'};A_={}
def ya(k,lab,u,f,fm,note=''):
  global r
  put(sh,r,1,lab,wrap=True);put(sh,r,2,u)
  for j,y in enumerate(YS):put(sh,r,3+j,'='+f(y),fm);A_[(k,y)]=f'PathB_Score!${YC[y]}${r}'
  put(sh,r,7,note);r+=1
dcal=lambda y,c:f"INDEX(Inputs!${c}${d0}:${c}${d1},MATCH({y},Inputs!$A${d0}:$A${d1},0))"
BS=lambda y:('E','R','S','T','U','V','F') if y==2018 else('J','L','M','N','O','P','AC')
ya('hd','Heating degree days, billing lag (base 60)','F-days',lambda y:dcal(y,'I'),I0,'NOAA USW00013743. Library: 2018 calendar year, 2,909');ya('cd','Cooling degree days, billing lag (base 65)','F-days',lambda y:dcal(y,'L'),I0)
ya('wh','Heating multiplier on library','ratio',lambda y:f"1+{N['swW']}*({A_[('hd',y)]}/{dcal(2018,'C')}-1)",R3,'Heating and cooling only. Switch on Assumptions');ya('wc','Cooling multiplier on library','ratio',lambda y:f"1+{N['swW']}*({A_[('cd',y)]}/{dcal(2018,'F')}-1)",R3)
ya('dw','Dwellings','units',lambda y:PA('B',y) if y==2018 else f"IF({N['cntB']}=1,{PA('B',y)},{N['pb_dw']})",I0,'Census. For 2018 the library keeps its own mix; for 2022 and 2024 the mix in use (2025 survey, or the library\'s, by switch)')
ya('sol','On-site solar added to sales','GWh',lambda y:f"{PA('E',y)}*{PA('F',y)}*{N['sol']}",I1);ya('cE','Control, electricity: EIA sales plus solar','GWh',lambda y:f"{PA('C',y)}+{A_[('sol',y)]}",I1);ya('cG','Control, gas: EIA residential','therms',lambda y:PA('G',y),I0)
mE=lambda y:(lambda b:f"{wtot(b[0],b[1],b[2],b[3],A_[('wh',y)],A_[('wc',y)])}/SUM({PQ(b[0])})")(BS(y));mG=lambda y:(lambda b:f"{gtot(b[0],b[4],b[5],A_[('wh',y)])}/SUM({PQ(b[0])})")(BS(y))
ya('uE','Library electricity per home, uncalibrated','kWh',mE,I0,'All dwellings, occupied or vacant');ya('uG','Library gas per home, uncalibrated','therms',mG,I0)
ya('eE','CITYWIDE ERROR, uncalibrated: electricity','share',lambda y:f"{A_[('uE',y)]}*{A_[('dw',y)]}/1000000/{A_[('cE',y)]}-1",P1,'Library x Census homes against EIA');ya('eG','CITYWIDE ERROR, uncalibrated: gas','share',lambda y:f"{A_[('uG',y)]}*{A_[('dw',y)]}/{A_[('cG',y)]}-1",P1)
ya('dr','Sensitivity: homes if 2018 is raised to the 2020 Census base','units',lambda y:f"{A_[('dw',y)]}"+(f"*(1+({PA('B',2020)}/({PA('B',2019)}*2-{PA('B',2018)})-1)*0.825)" if y==2018 else ''),I0,'The 2010-2019 estimates ran low: the 2020 Census found about 8% more homes. The miss is spread evenly over the decade (8.25 of 10 years)')
ya('kE','Path B factor, electricity','ratio',lambda y:f"1/(1+{A_[('eE',y)]})",R3,'The only calibration: total to total');ya('kr','Same, on the raised 2018 count','ratio',lambda y:f"{A_[('kE',y)]}*{A_[('dw',y)]}/{A_[('dr',y)]}",R3,'In line with the later years, so scaled 2018 electricity results may read about 6% high')
ya('kG','Path B factor, gas','ratio',lambda y:f"1/(1+{A_[('eG',y)]})",R3)
recs=lambda c,y:(lambda b:f"SUMPRODUCT({PQ(b[6])},{PQ(c)})/SUM({PQ(b[0])})")(BS(y))
ya('rE','RECS South Atlantic x occupied homes, electricity, per dwelling','kWh',lambda y:recs('W',y),I0,'By building type and heating; vacant homes at zero');ya('rG','Same, gas','therms',lambda y:recs('X',y),I0)
ya('rkE','RECS factor if also scaled to EIA, electricity','ratio',lambda y:f"{A_[('cE',y)]}*1000000/({A_[('rE',y)]}*{A_[('dw',y)]})",R3);ya('rkG','Same, gas','ratio',lambda y:f"{A_[('cG',y)]}/({A_[('rG',y)]}*{A_[('dw',y)]})",R3)
ya('aE','Citywide average per electricity customer','kWh',lambda y:f"{PA('C',y)}*1000000/{PA('D',y)}",I0,'EIA sales over EIA customers, as published');ya('aG','Citywide average per gas customer','therms',lambda y:f"{PA('G',y)}/{PA('H',y)}",I0)
ya('es','Library homes with their own meter: share that heat with electricity','share',lambda y:f"SUMPRODUCT(({PQ('K')}=1)*{PQ(BS(y)[0])}*(1-{PQ('I')}))/SUMPRODUCT({PQ(BS(y)[0])}*(1-{PQ('I')}))",P1,'Input to test (a)')
ya('ex','Schedule R customers NOT on the all-electric rate: share that must heat with electricity','share',lambda y:'0' if y==2024 else (lambda q:f"MAX(0,{A_[('es',y)]}-{q})/(1-{q})")(f"Inputs!$B${e0+y-2009}/Inputs!$D${e0+y-2009}"),P1,'Input to test (a). The rate closed in August 2018, so many electrically heated homes are on the ordinary rate. No 2024 count: zero and not used')
hN=f"(1+{N['swW']}*(Inputs!$C${d2-1}/{dcal(2018,'C')}-1))"
r+=1;sec(sh,r,'B. Monthly test: working rows (GWh). Bills lag use: 47% this month, 53% last month (findings/DB, Check). RECS DC sample not taken: too few homes to give months',17);r+=1
hm=['Month','','2018: billed plus solar','Library as billed, uncalibrated','Calibrated','RECS South Atlantic','RECS, scaled','Citywide average','2022: billed plus solar','Library as billed, uncalibrated','Calibrated','RECS South Atlantic','RECS, scaled','Citywide average','2022 with no weather adjustment'];head(sh,r,hm);r+=1
ms0=r;CAL={}
# calendar rows first (working), then billed
wr0=r+15
for yi,(y,hc_,cc_2,bc,sc_) in enumerate(((2018,'C','D','E','F'),(2022,'G','H','I','J'))):
  b=BS(y);c_=3+yi*6;PL=lambda c,i:f'PathB_Library!${c}${pd0+i}'
  rh=f"(SUMPRODUCT({PQ(b[0])},{PQ(b[1])})/SUM({PQ(b[0])})*{A_[('dw',y)]}/1000000)";rk=f"(SUMPRODUCT({PQ(b[0])},{PQ(b[2])})/SUM({PQ(b[0])})*{A_[('dw',y)]}/1000000)";rb=f"(SUMPRODUCT({PQ(b[0])},{PQ(b[3])})/SUM({PQ(b[0])})*{A_[('dw',y)]}/1000000)"
  for i in range(13):
    w_=wr0+i;mm=pm0+(i-1 if i else 11);PM=lambda c:f'PathB_Library!${c}${mm}';HT=f"{PL(hc_,i)}/{dcal(2018,'C')}";CT=f"{PL(cc_2,i)}/{dcal(2018,'F')}"
    put(sh,w_,1,'December before' if i==0 else i)
    sim=f"{PM('C')}/PathB_Library!$C${pmT}*{rh}+{PM('D')}/PathB_Library!$D${pmT}*{rk}";adj=f'{HT}*{rh}+{CT}*{rk}';base=f"{PM('E')}/PathB_Library!$E${pmT}*{rb}"
    put(sh,w_,3+yi*2,f"={base}+"+(sim if y==2018 and i else adj),I1)
    rcs=lambda c:f"SUMPRODUCT({PQ(b[6])},{PQ(c)})/SUM({PQ(b[0])})*{A_[('dw',y)]}/1000000"
    tot_=lambda c:f"SUM(PathB_Library!${c}${pd0+1}:${c}${pd0+12})"
    put(sh,w_,4+yi*2,f"=({rcs('W')}-{rcs('AA')}-{rcs('AB')})*{PL('B',i)}/365+{rcs('AA')}*{PL(hc_,i)}/{tot_(hc_)}+{rcs('AB')}*{PL(cc_2,i)}/{tot_(cc_2)}",I1)
    if y==2022:put(sh,w_,7,f'={base}+{sim}',I1)
  for i in range(1,13):
    a=ms0+i-1;w_=wr0+i;lg=lambda c:f'0.47*{c}{w_}+0.53*{c}{w_-1}';lc=L(3+yi*2);rcn=L(4+yi*2)
    put(sh,a,1,i);put(sh,a,c_,f"={PL(bc,i)}+{PL(sc_,i)}*{N['sol']}*{PA('F',y)}",I1);put(sh,a,c_+1,'='+lg(lc),I1);put(sh,a,c_+2,f"={L(c_+1)}{a}*{A_[('kE',y)]}",I1);put(sh,a,c_+3,'='+lg(rcn),I1);put(sh,a,c_+4,f"={L(c_+3)}{a}*{A_[('rkE',y)]}",I1);put(sh,a,c_+5,f"={PA('C',y)}*(0.47*{PL('B',i)}+0.53*{PL('B',i-1)})/365",I1)
    if y==2022:put(sh,a,15,'='+lg('G'),I1)
ms1=ms0+11;r=ms1+1;put(sh,r,1,'Year',bold=True)
for c in range(3,16):put(sh,r,c,f'=SUM({L(c)}{ms0}:{L(c)}{ms1})',I1,True,TF)
msT=r;r=wr0-1;head(sh,r,['Calendar-month working rows (GWh)','','2018: library','2018: RECS','2022: library','2022: RECS','2022: library, 2018 weather']);r=wr0+14
mae=lambda c,m_:f"=SUMPRODUCT(ABS({c}{ms0}:{c}{ms1}/{m_}{ms0}:{m_}{ms1}-1))/12"
shp=lambda c,m_:f"=SUMPRODUCT(ABS(({c}{ms0}:{c}{ms1}/{c}{msT})/({m_}{ms0}:{m_}{ms1}/{m_}{msT})-1))/12"
# tests
sec(sh,r,'C. The six tests. Rows marked 1 make the score; the others show whether the result repeats',17);r+=1
head(sh,r,['Test','In score','Measured','Path B, uncalibrated','Path B, calibrated','RECS South Atlantic','RECS, scaled to EIA','Citywide average','RECS DC sample (221 homes)','Error: Path B, uncalibrated','Error: Path B, calibrated','Error: RECS South Atlantic','Error: RECS, scaled','Error: citywide average','Error: RECS DC sample','Unit','What it says']);r+=1;tc0=r;TS={}
def tr(k,lab,sc,ms,vals,u,say,fm=I0,dc=None):
  global r
  put(sh,r,1,lab,wrap=True);put(sh,r,2,sc);put(sh,r,3,'='+ms,fm)
  for j,v in enumerate(vals+[dc]):
    if v is None:continue
    put(sh,r,4+j,'='+v,fm);put(sh,r,10+j,f'={L(4+j)}{r}/$C{r}-1',P1)
  put(sh,r,16,u);put(sh,r,17,say,wrap=True);TS[k]=r;r+=1
def trm(k,lab,sc,cs,m_,u,say,f=mae):  # monthly rows: errors only
  global r
  put(sh,r,1,lab,wrap=True);put(sh,r,2,sc);put(sh,r,3,'see part B')
  for j,c in enumerate(cs):
    if c:put(sh,r,10+j,f(c,m_),P1)
  put(sh,r,16,u);put(sh,r,17,say,wrap=True);TS[k]=r;r+=1
def EL(y,mk,met=True,uw=True):
  b=BS(y);W=f'{PQ(b[0])}'+(f'*(1-{PQ("I")})' if met else '');wh,wc=(A_[('wh',y)],A_[('wc',y)]) if uw else(1,1)
  return f"SUMPRODUCT({mk}*{W}*({PQ(b[1])}*{wh}+{PQ(b[2])}*{wc}+{PQ(b[3])}))/SUMPRODUCT({mk}*{W})"
def GA(y,mk,wh=None):
  b=BS(y);return f"SUMPRODUCT({mk}*{PQ(b[0])}*({PQ(b[4])}*{wh or A_[('wh',y)]}+{PQ(b[5])}))/SUMPRODUCT({mk}*{PQ(b[0])})"
def RE(y,mk,c,met=False):
  b=BS(y);W=PQ(b[0])+(f'*(1-{PQ("I")})' if met else '');return f"SUMPRODUCT({mk}*{W}*{PQ(c)})/SUMPRODUCT({mk}*{W})"
def full(y,u_,re_,av,dc,k='E'):return([u_,f"({u_})*{A_[('k'+k,y)]}",re_,f"({re_})*{A_[('rk'+k,y)]}",av],dc)
Hh,Hn=f'({PQ("K")}=1)',f'({PQ("K")}=0)';F5=f'({PQ("Q")}=1)';H4=f'({PQ("Q")}=0)';GH=f'({PQ("D")}="Gas")'
for y in(2018,2022):
  e_=e0+y-2009;so=f"{A_[('sol',y)]}*1000000/Inputs!$D${e_}";s1_=1 if y==2018 else ''
  mixa=lambda n_,h_:f"((1-{A_[('ex',y)]})*({n_})+{A_[('ex',y)]}*({h_}))"
  v,d_=full(y,mixa(EL(y,Hn),EL(y,Hh)),mixa(RE(y,Hn,'W',True),RE(y,Hh,'W',True)),A_[('aE',y)],mixa(RE(y,Hn,'Y',True),RE(y,Hh,'Y',True)));tr(f'an{y}',f'(a) Schedule R customers not on the all-electric rate, {y}, against a like mix of library homes',s1_,f"(Inputs!$E${e_}-Inputs!$C${e_})/(Inputs!$D${e_}-Inputs!$B${e_})+{so}",v,'kWh a year','Solar added back. Some of these customers heat with electricity, so the library side holds the same share (rows above). Until version 1.3 it held none, which made the library look too low',dc=d_)
  v,d_=full(y,EL(y,Hh),RE(y,Hh,'W',True),A_[('aE',y)],RE(y,Hh,'Y',True));tr(f'ae{y}',f'(a) All-electric rate customers, {y}, against homes with electric heat',s1_,f"Inputs!$C${e_}/Inputs!$B${e_}+{so}",v,'kWh a year','Too high before scaling, less so after: the library gives electric heat too much, or these homes are smaller than the library thinks. The filing gives no home sizes',dc=d_)
for y in(2018,2024):
  i=a0+y-2018;v,d_=full(y,EL(y,F5,False),RE(y,F5,'W'),A_[('aE',y)],RE(y,F5,'Y'));tr(f'b{y}',f'(b) Master-metered apartments (MMA), {y}, per dwelling, against library flats in 5+ unit buildings',1 if y==2018 else '',f'Inputs!$E${i}/Inputs!$F${i}',v,'kWh a year','Measured includes hallways and laundry; the library does not. So the library should come out lower, not higher',dc=d_)
v,d_=full(2018,EL(2018,F5,False),RE(2018,F5,'W'),A_[('aE',2018)],RE(2018,F5,'Y'));tr('bc','(b) Same, 2018, common areas added to the library side','',f'Inputs!$E${a0}/Inputs!$F${a0}',[f"{x}+{N['cAk']}" if j<4 else x for j,x in enumerate(v)],'kWh a year','The master meter also serves hallways and laundry. With the allowance on Assumptions the scaled library reads further above the bill than the scored row shows',dc=d_+f"+{N['cAk']}")
u_=EL(2018,F5+'*'+Hn,False);re_=RE(2018,F5+'*'+Hn,'W');tr('bl','(b) Same, 2014-16 list of 883 accounts, against library flats without electric heat','',N['pb_mmal'],[u_,f"{u_}*{A_[('kE',2018)]}",re_,f"{re_}*{A_[('rkE',2018)]}",None],'kWh a year','2018 factor and weather used. Fewer than 2% of these dwellings are on the all-electric MMA rate',dc=RE(2018,F5+'*'+Hn,'Y'))
y=2024;bk,bt=f"{N['b_kwh']}/{N['b_sf']}",f"{N['b_th']}/{N['b_sf']}";sfm=N['s2_sf'];b=BS(y);ca=N['cAk']
ue,ug=EL(y,F5,False),GA(y,F5);re_,rg_=RE(y,F5,'W'),RE(y,F5,'X');ae_,ag_=A_[('aE',y)],f"{A_[('cG',y)]}/{PA('D',y)}"
sfl=f"(SUMPRODUCT({F5}*{PQ('J')}*Use_per_Home!$O${p0}:$O${p1})/SUMPRODUCT({F5}*{PQ('J')})/{N['n2g']})"
KB=lambda e_,g_:f"(({e_}+{ca})*3.41214+({g_})*100)/{sfl}"
tr('c','(c) Benchmarked apartment buildings, 2024: site energy per gross sq ft, against library flats plus common areas',1,f"{bk}*3.41214+{bt}*100",[KB(ue,ug),KB(f"({ue})*{A_[('kE',y)]}",f"({ug})*{A_[('kG',y)]}"),KB(re_,rg_),KB(f"({re_})*{A_[('rkE',y)]}",f"({rg_})*{A_[('rkG',y)]}"),f"({ae_}*3.41214+{ag_}*100)/{sfm}"],'kBtu per sq ft','DEFINITION MISMATCH, not a library error: the library side rests on two placeholders, common areas and net-to-gross floor area. Part C2 shows the range. The gap is mostly gas: next two rows',I1,KB(RE(y,F5,'Y'),RE(y,F5,'Z')))
v,d_=full(y,ue,re_,ae_,RE(y,F5,'Y'));tr('ce','(c) Of which electricity, per flat, common areas added','',f"{bk}*{sfm}",[f"{x}+{ca}" if j<4 else x for j,x in enumerate(v)],'kWh a year','1,014 gross sq ft a flat, from S2',dc=d_+f'+{ca}')
v,d_=full(y,ug,rg_,ag_,RE(y,F5,'Z'),'G');tr('cg','(c) Of which gas, per flat','',f"{bt}*{sfm}",v,'therms a year','Benchmarked buildings with gas or oil heat hold 78% of apartment floor area; flats that report gas heat are about 30%. Wrong heating share, not only wrong use',dc=d_)
CUM=lambda T_:f"INDEX(PathB_Library!$H${pb0}:$H${pb1},MATCH({T_},PathB_Library!$B${pb0}:$B${pb1},0))"
def mq(p_):  # measured use at a cumulative share, by interpolation in the bands
  H_=f'PathB_Library!$H${pb0}:$H${pb1-1}';B_=f'PathB_Library!$B${pb0}:$B${pb1-1}';i_=f'MATCH({p_},{H_},1)'
  return f"12*(INDEX({B_},{i_})+100*({p_}-INDEX({H_},{i_}))/(INDEX(PathB_Library!$H${pb0}:$H${pb1},{i_}+1)-INDEX({H_},{i_})))"
def lq(c,p_):return f"INDEX(PathB_Library!${c}${pp0}:${c}${pp1},MATCH({p_*100:g},PathB_Library!$A${pp0}:$A${pp1},0))"
sd=f"{A_[('sol',2018)]}*1000000/{PA('D',2018)}"
for p_ in(.5,.75):
  v,d_=full(2018,lq('B',p_),lq('C',p_),A_[('aE',2018)],lq('D',p_));tr(f'd{int(p_*100)}',f'(d) Spread of use, 2017-18: '+('the median customer' if p_==.5 else 'the customer three-quarters of the way up'),'',mq(p_)+'+'+sd,v,'kWh a year','Library homes include flats behind master meters; the measured group does not. That accounts for part of a low reading. Memo since version 1.3: the 2017-18 group is a sample; the whole-class block table replaces it',dc=d_)
def g4x(q_,met,W0,k):  # first-400 use at factor k: weighted mean at each grid point, then a straight line between points
  c0=2+q_*nG;w_=f'{PQ(W0)}*(1-{PQ("I")})';b=BS(2022);d_=f'SUMPRODUCT({PQ(b[0])}*(1-{PQ("I")}))';col=lambda off:f'OFFSET(PathB_Library!${L(c0)}${pl0}:${L(c0)}${pl1},0,{off})';G_=f'PathB_Library!${L(c0)}${pg}:${L(c0+nG-1)}${pg}';i_=f'MIN({nG-1},MATCH({k},{G_},1))'
  va=lambda o_:f'SUMPRODUCT({w_}*{col(o_)})/{d_}';return f'({va(i_+"-1")}+({va(i_)}-{va(i_+"-1")})*({k}-INDEX({G_},{i_}))/(INDEX({G_},{i_}+1)-INDEX({G_},{i_})))'
gA=lambda W0,k:f"IF({N['swW']}=1,{g4x(0,1,W0,k)},{g4x(1,1,W0,k)})";b=BS(2022)
tr('d22','(d) Use in the first 400 kWh of each month, all Schedule R customers, 2022',1,N['blk'],[gA(b[0],'1'),gA(b[0],A_[('kE',2022)]),g4x(2,1,b[6],'1'),g4x(2,1,b[6],A_[('rkE',2022)]),f"MIN(4800,{A_[('aE',2022)]})"],'kWh a year','Whole class, 2021-22 filing. It tests how many small users there are, not only the average. Average monthly use is above 400 kWh in every month, so the citywide average gives 4,800. Net of solar, which was not added back',dc=g4x(3,1,b[6],'1'))
def sbl(c,k):  # share of homes under 400 kWh a month at factor k
  t_=f"(4800+{sd})/{k}";X_=f'PathB_Library!${c}${pp0}:${c}${pp1}';P_=f'PathB_Library!$A${pp0}:$A${pp1}';i_=f'MATCH({t_},{X_},1)'
  return f"(INDEX({P_},{i_})+(INDEX({P_},{i_}+1)-INDEX({P_},{i_}))*({t_}-INDEX({X_},{i_}))/(INDEX({X_},{i_}+1)-INDEX({X_},{i_})))/100"
tr('dl','(d) Share of homes using 400 kWh a month or less','',f'PathB_Library!$H${pb0}',[sbl('B','1'),sbl('B',A_[('kE',2018)]),sbl('C','1'),sbl('C',A_[('rkE',2018)]),None],'share','Read the values; an error on a share is easy to misread',P1,sbl('D','1'))
g4=f"SUMPRODUCT({H4}*{GH}*{PQ('J')})";acn=N['wg_h_n'];mixg=lambda a_,b_:f"(({a_})*{g4}+({b_})*({acn}-{g4}))/{acn}"
y=2024;v,d_=full(y,mixg(GA(y,H4+'*'+GH,hN),GA(y,F5+'*'+GH,hN)),mixg(RE(y,H4+'*'+GH,'X'),RE(y,F5+'*'+GH,'X')),A_[('aG',y)],mixg(RE(y,H4+'*'+GH,'Z'),RE(y,F5+'*'+GH,'Z')),'G')
tr('e','(e) Gas per Washington Gas residential heating account, normal weather, year to March 2024',1,f"{N['wg_h']}/{acn}",v,'therms a year','Accounts beyond the gas-heated homes in 1-4 unit buildings are taken as flats. Before scaling the library is close; scaling gas to EIA sales spoils it, because group-metered apartment gas is spread over houses',dc=d_)
u_=GA(y,H4+'*'+GH,hN);re_=RE(y,H4+'*'+GH,'X');tr('eh','(e) Gas-heated homes in 1-4 unit buildings against Path A\'s estimate, normal weather','',f"{N['wg_h']}*(1-{N['gs']})/{g4}",[u_,f"{u_}*{A_[('kG',y)]}",re_,f"{re_}*{A_[('rkG',y)]}",A_[('aG',y)]],'therms a year','Measured side rests on Path A\'s 7.5% judgment: U',dc=RE(y,H4+'*'+GH,'Z'))
y=2018;gu=f"({A_[('uG',y)]}*{N['pb_n']}/{N['pb_gn']})";tr('ei','(e) EIA residential gas per EIA gas customer, 2018, against library homes that use any gas','',A_[('aG',y)],[gu,f"{gu}*{A_[('kG',y)]}",None,None,A_[('aG',y)]],'therms a year','Not like for like: EIA counts 153,691 customers, the library has about 212,000 homes using gas, because one apartment account serves many flats')
ghx=f"({A_[('cG',2024)]}*(1-WSH)*(1-{N['gs']})/({GA(2024,H4)}*SUMPRODUCT({H4}*{PQ('J')})))";y=2024;u_=mixg(GA(y,H4+'*'+GH,hN),GA(y,F5+'*'+GH,hN))
tr('ex2','(e) Memo: same, if gas of group-metered apartments is first taken out of EIA sales and only houses are scaled','',f"{N['wg_h']}/{acn}",[u_,f"{u_}*{ghx}",None,None,None],'therms a year','DC only: the split comes from Washington Gas. Most of the scaling error goes')
trm('f','(f) Residential months, 2018: average monthly error, either sign',1,['D','E','F','G','H'],'C','mean absolute error','Same weather year as the library, so no adjustment beyond the billing lag')
trm('f22','(f) Residential months, 2022: average monthly error, either sign','',['J','K','L','M','N'],'I','mean absolute error','After the degree-day adjustment')
trm('fs','(f) Shape only, 2018: average error in each month\'s share of the year','',['D','E','F','G','H'],'C','mean absolute error','No level error here: scaling cannot improve it',shp)
for lab,m_ in(('January',0),('July',6),('October',9)):
  a=ms0+m_;put(sh,r,1,f'(f) {lab} 2018');put(sh,r,3,f'=C{a}',I1)
  for j in range(5):put(sh,r,4+j,f'={L(4+j)}{a}',I1);put(sh,r,10+j,f'={L(4+j)}{r}/$C{r}-1',P1)
  put(sh,r,16,'GWh');TS['f_'+lab]=r;r+=1
tc1=r-1;r+=1
sec(sh,r,'D. Score: average size of error over the six tests (test (a) is the mean of its two rows)',17);r+=1
head(sh,r,['Test','','','','','','','','','Path B, uncalibrated','Path B, calibrated','RECS South Atlantic','RECS, scaled to EIA','Citywide average','RECS DC sample (221 homes)']);r+=1;sc0=r
for lab,ks in(('(a) Bills by heating type',('an2018','ae2018')),('(b) Master-metered apartments',('b2018',)),('(c) Benchmarked apartment buildings',('c',)),('(d) First 400 kWh a month',('d22',)),('(e) Gas per heating account',('e',)),('(f) Months',('f',))):
  put(sh,r,1,lab)
  for c in range(10,16):
    if not(ks[0]=='f' and c==15):put(sh,r,c,'=('+'+'.join(f'ABS({L(c)}{TS[k]})' for k in ks)+f')/{len(ks)}',P1)
  r+=1
put(sh,r,1,'AVERAGE, six tests',bold=True)
for c in range(10,16):put(sh,r,c,f'=AVERAGE({L(c)}{sc0}:{L(c)}{r-1})',P1,True,TF,name=f'sc_{c}')
scT=r;r+=1;put(sh,r,1,'Same, tests (a) to (e): the five the RECS DC sample can take',bold=True)
for c in range(10,16):put(sh,r,c,f'=AVERAGE({L(c)}{sc0}:{L(c)}{sc0+4})',P1,True,name=f'sf_{c}')
r+=1;put(sh,r,1,'Same, all but test (c), which rests on two placeholders')
for c in range(10,15):put(sh,r,c,f'=AVERAGE({L(c)}{sc0}:{L(c)}{sc0+1},{L(c)}{sc0+3}:{L(c)}{sc0+5})',P1,name=f'sg_{c}')
put(sh,r,17,'This split is shown because of the placeholders. It was chosen after seeing the results, so do not quote it alone');r+=1;put(sh,r,1,'Tests where calibrated Path B has the smaller error (of six; RECS DC of five)')
for c in(10,12,13,14,15):e_=sc0+(4 if c==15 else 5);put(sh,r,c,f'=SUMPRODUCT(--($K{sc0}:$K{e_}<{L(c)}{sc0}:{L(c)}{e_}))',I0,name=f'sw_{c}')
r+=1
for lab,c in(('uncalibrated Path B',10),('RECS South Atlantic, as published',12),('RECS South Atlantic, scaled to EIA like Path B',13),('one citywide average per customer',14)):
  put(sh,r,1,f'="Calibrated Path B against {lab}: average error "&TEXT({N["sc_11"]},"0%")&" against "&TEXT({N[f"sc_{c}"]},"0%")&"; ahead on "&{N[f"sw_{c}"]}&" of 6 tests"');r+=1
put(sh,r,1,f'="RECS DC sample, 221 homes, on the five tests it can take: "&TEXT({N["sf_15"]},"0%")&". On the same five: unscaled Path B "&TEXT({N["sf_10"]},"0%")&", scaled "&TEXT({N["sf_11"]},"0%")&". Every state has such a sample, and it costs nothing"');r+=1
put(sh,r,1,'WHAT THIS SAYS: scaled ResStock, unscaled ResStock and scaled RECS are level. The order changes with the set of tests, and with the weather adjustment (part E). The small DC survey sample does better on the tests it can take.',bold=True);r+=1
r+=1;sec(sh,r,'C2. Test (c) across the range of its two placeholders: error of the unscaled library, site energy per gross sq ft',17);r+=1
head(sh,r,['Common areas (kWh per flat)','','Net-to-gross 0.70','Net-to-gross 0.75','Net-to-gross 0.80','Net-to-gross 0.85','','What it says']);hr_=r;r+=1;c20=r
sfn=f"(SUMPRODUCT({F5}*{PQ('J')}*Use_per_Home!$O${p0}:$O${p1})/SUMPRODUCT({F5}*{PQ('J')}))";n_=2024
for j,v in enumerate((.7,.75,.8,.85)):put(sh,hr_,3+j,v,'"Net-to-gross "0.00',bold=True)
for v in(300,600,1000,1500):
  put(sh,r,1,v,I0)
  for j in range(4):put(sh,r,3+j,f"=((({EL(n_,F5,False)})+$A{r})*3.41214+({GA(n_,F5)})*100)/({sfn}/{L(3+j)}${hr_})/$C{TS['c']}-1",P1)
  r+=1
put(sh,c20,8,f'="The result moves from "&TEXT(MIN(C{c20}:F{r-1}),"0%")&" to "&TEXT(MAX(C{c20}:F{r-1}),"0%")&" on the placeholders alone. It is a definition mismatch, not a measure of library error."')
put(sh,c20+1,8,f'="By fuel, at the values on Assumptions: electricity "&TEXT(J{TS["ce"]},"+0%;-0%")&", gas "&TEXT(J{TS["cg"]},"+0%;-0%")&". The gas gap is real: central boilers. The electricity gap is within what the placeholders can move."');r+=1
sec(sh,r,'E. Weather: how far 2018 is from each year, and what the adjustment does',17);r+=1
head(sh,r,['Year','','Heating degree days','Against 2018','Cooling degree days','Against 2018']);r+=1
for lab,row_ in[(str(y),d0+y-1991) for y in(2018,2022,2024,2025)]+[('Normal 1991-2020',d2-1)]:
  put(sh,r,1,lab);put(sh,r,3,f'=Inputs!C{row_}',I0);put(sh,r,4,f'=C{r}/Inputs!C{d0+27}-1',P1);put(sh,r,5,f'=Inputs!F{row_}',I0);put(sh,r,6,f'=E{r}/Inputs!F{d0+27}-1',P1);r+=1
r+=1;head(sh,r,['Test','','Uncalibrated, no adjustment','Uncalibrated, adjusted','Measured','Error, no adjustment','Error, adjusted','Effect (points)','Scaled, no adjustment: error','RECS, scaled: error (not affected)','Note']);r+=1;we0=r
kE0=lambda y:f"({A_[('cE',y)]}*1000000/(SUMPRODUCT({PQ(BS(y)[0])},{PQ(BS(y)[1])}+{PQ(BS(y)[2])}+{PQ(BS(y)[3])})/SUM({PQ(BS(y)[0])})*{A_[('dw',y)]}))";kG0=lambda y:f"({A_[('cG',y)]}/(SUMPRODUCT({PQ(BS(y)[0])},{PQ(BS(y)[4])}+{PQ(BS(y)[5])})/SUM({PQ(BS(y)[0])})*{A_[('dw',y)]}))";WE={}
def we(lab,un,k,scl,note=''):
  global r
  WE[k]=r;put(sh,r,9,'='+scl+f'/E{r}-1',P1);put(sh,r,10,f'=M{TS[k]}',P1)
  put(sh,r,1,lab);put(sh,r,3,'='+un,I1);put(sh,r,4,f'=D{TS[k]}',I1);put(sh,r,5,f'=C{TS[k]}',I1);put(sh,r,6,f'=C{r}/E{r}-1',P1);put(sh,r,7,f'=D{r}/E{r}-1',P1);put(sh,r,8,f'=G{r}-F{r}',P1);put(sh,r,11,note);r+=1
mx0=lambda y:f"((1-{A_[('ex',y)]})*({EL(y,Hn,uw=False)})+{A_[('ex',y)]}*({EL(y,Hh,uw=False)}))"
for y in(2018,2022):
  we(f'(a) Not on the all-electric rate, {y}'+(': lag only' if y==2018 else ''),mx0(y),f'an{y}',f'{mx0(y)}*{kE0(y)}');u_=EL(y,Hh,uw=False);we(f'(a) With electric heat, {y}'+(': lag only' if y==2018 else ''),u_,f'ae{y}',f'({u_})*{kE0(y)}')
u_=EL(2018,F5,False,False);we('(b) Master-metered apartments, 2018: lag only',u_,'b2018',f'({u_})*{kE0(2018)}');u_=EL(2024,F5,False,False);we('(b) Master-metered apartments, 2024',u_,'b2024',f'({u_})*{kE0(2024)}')
ue0,ug0=EL(2024,F5,False,False),GA(2024,F5,'1');we('(c) Benchmarked apartments, 2024 (kBtu per sq ft)',KB(ue0,ug0),'c',KB(f'({ue0})*{kE0(2024)}',f'({ug0})*{kG0(2024)}'))
we('(d) First 400 kWh a month, 2022',g4x(1,1,BS(2022)[0],'1'),'d22',g4x(1,1,BS(2022)[0],kE0(2022)))
u_=mixg(GA(2024,H4+'*'+GH,'1'),GA(2024,F5+'*'+GH,'1'));we('(e) Gas per heating account, normal weather',u_,'e',f'({u_})*{kG0(2024)}')
put(sh,r,1,'(f) Months, 2018: average size of error');put(sh,r,6,mae('D','C'),P1);put(sh,r,7,f'=J{TS["f"]}',P1);put(sh,r,8,f'=G{r}-F{r}',P1);put(sh,r,9,f"=SUMPRODUCT(ABS(D{ms0}:D{ms1}*{kE0(2018)}/C{ms0}:C{ms1}-1))/12",P1);put(sh,r,10,f'=M{TS["f"]}',P1);WE['f']=r;r+=1
put(sh,r,1,'AVERAGE, six tests, no weather adjustment (test (a) is the mean of its two 2018 rows)',bold=True)
for c in(6,7,9,10):put(sh,r,c,f"=((ABS({L(c)}{WE['an2018']})+ABS({L(c)}{WE['ae2018']}))/2+"+'+'.join(f'ABS({L(c)}{WE[k]})' for k in('b2018','c','d22','e','f'))+')/6',P1,True,TF,name=f'na_{c}')
r+=1;put(sh,r,1,f'="Fragile: scaled Path B averages "&TEXT({N["sc_11"]},"0.0%")&" with the adjustment and "&TEXT({N["na_9"]},"0.0%")&" without, against "&TEXT({N["na_10"]},"0.0%")&" for scaled RECS either way."');r+=1
put(sh,r,1,'(f) Months, 2022: mean absolute error');put(sh,r,6,mae('O','I'),P1);put(sh,r,7,f'=J{TS["f22"]}',P1);put(sh,r,8,f'=G{r}-F{r}',P1);r+=1
put(sh,r,1,'(d) Spread, 2017-18 (memo): no adjustment made; the filing does not state its months');r+=2
sec(sh,r,'F. What stays uncorrected since the library\'s stock years (2015-2019)',17);r+=1
for a,b_ in(('New buildings',f"=\"Census homes rose from \"&TEXT({PA('B',2018)},\"#,##0\")&\" (2018) to \"&TEXT({PA('B',2025)},\"#,##0\")&\" (2025). The count and mix are updated, but use per home in new buildings is the library's, built to older codes.\""),('Heat pumps','The heating-fuel share is updated from the Census. The split between heat pumps and resistance (41%) and heat pump efficiency are the library\'s.'),('Solar','Added back to sales from EIA estimates. The library has almost none.'),('Lighting, appliances, electric cars, home working','Not updated. The electricity factor absorbs them, spread over every home and hour.'),('Efficiency upgrades','Not updated. Absorbed by the factors in the same way.')):
  put(sh,r,1,a,wrap=True);put(sh,r,3,b_);r+=1
r+=1;sec(sh,r,'G. What a community without master-metering data gets wrong, in DC numbers',17);r+=1
head(sh,r,['Item','','2018','2024','','','Note']);r+=1;g0_=r
def gg(lab,f,fm,note,nm=None):
  global r
  put(sh,r,1,lab,wrap=True);put(sh,r,3,'='+f(2018),fm,name=nm and nm+'18');put(sh,r,4,'='+f(2024),fm,name=nm and nm+'24');put(sh,r,7,note);r+=1
IY=lambda c,y:f'Inputs!${c}${a0+y-2018}'
gg('Master-metered electricity filed as residential (GWh)',lambda y:IY('E',y)+'/1000000',I1,'Inside EIA residential sales');gg('Dwellings behind those meters (units)',lambda y:IY('F',y),I0,'Outside the EIA customer count')
gg('EIA sales / EIA customers: what the naive reader takes as use per home (kWh)',lambda y:PA('C',y)+f"*1000000/{PA('D',y)}",I0,'');gg('EIA sales / homes actually served (kWh)',lambda y:f"{PA('C',y)}*1000000/({PA('D',y)}+{IY('F',y)})",I0,'')
gg('ERROR in use per home',lambda y:f"{'CD'[y==2024]}{g0_+2}/{'CD'[y==2024]}{g0_+3}-1",P1,'Too high','mw');gg('ERROR in the city total, if that figure is multiplied by Census homes',lambda y:f"{'CD'[y==2024]}{g0_+2}*{PA('B',y)}/1000000/{PA('C',y)}-1",P1,'Too high','mt')
gg('Path B factor if master-metered flats are wrongly left out of the stock',lambda y:f"{A_[('kE',y)]}*{PA('B',y)}/{PA('D',y)}",R3,'Same mistake in the other direction: the setting is on Assumptions');gg('Path B factor, right setting',lambda y:A_[('kE',y)],R3,'')
put(sh,r,1,'RULE for any community',bold=True);r+=1
for t_ in('1. Scale total to total: EIA residential sales against library use x Census dwellings. Never compare EIA sales per customer with use per home.','2. Divide EIA residential customers by Census dwellings. Below 95%, some homes are behind master meters. (A few extra accounts for garages or hallways push it the other way.)','3. Ask the utility one question: on which rate are master-metered apartments billed, and does it report them to EIA as residential or commercial?','4. If residential (as in DC), leave the setting at 1. If commercial, set it to 0: the stock is then cut to the share of homes that hold accounts. If unknown, run both and quote the range.','5. For gas, do the same with EIA-176 customers against homes the Census says heat with gas. Do not apply the residential gas factor to houses where gas customers are well below the number of gas-heated homes. Show the shortfall as apartment gas not placed.'):put(sh,r,1,t_);r+=1
r+=1;put(sh,r,1,'H. Error bands: now on sheet PathB_Bands, by one rule shared with S2.',bold=True);r+=2
sec(sh,r,'I. How DC differs from most places',17);r+=1;head(sh,r,['Trait','','DC','','','','Why it matters']);r+=1
for lab,f_,fm,why in(('Flats in 5+ unit buildings, share of homes',f"=SUMPRODUCT({PQ('Q')}*{PQ('G')})/SUM({PQ('G')})",P1,'More than half. Path B is weakest on apartments, so a suburb of houses should do better in total'),('Homes behind master meters',f"={IY('F',2025)}/{IY('B',2025)}",P1,'Rare elsewhere outside old large cities. The gas trouble in test (c) and (e) comes from here'),('Row houses, share of homes',f"=Inputs!$B${c0+1}/{N['acs_all']}",P1,'Row houses share walls. No DC test separates houses by type'),('Homes that heat with gas',f"=Inputs!$B${f0}/SUM({rng('Inputs',2,f0,f1)})",P1,'Reported by residents. Flats with central gas boilers may report something else'),('Climate',"Mixed",None,'Heating and cooling both matter. Cold or hot regions put more weight on one end use, which no DC test isolates')):
  put(sh,r,1,lab);put(sh,r,3,f_,fm);put(sh,r,7,why);r+=1
S[sh].freeze_panes='B4'
for row_ in S['PathB_Score'].iter_rows():
  for x in row_:
    if isinstance(x.value,str) and 'WSH' in x.value:x.value=x.value.replace('WSH','@WS@')
# ---- PathB_Bands
sh='PathB_Bands';title(sh,'Path B: error bands to attach in another community','One rule for both workbooks. Every band comes from one city.');widths(sh,[58,46,16,16,36,14,16,16,16,58]);LBL='from one city (Washington, DC); not validated elsewhere';r=4
sec(sh,r,'The rule (the same in S1 and S2; proposed by the independent check, applied as written)',10);r+=1
for t_ in('Take the largest like-for-like miss found in DC, in any year from 2018 to 2024, unscaled or scaled to sales. Write it as a ratio above 1. Raise it to the power on Assumptions, round up to the next 0.05, and never go below the narrowest band allowed.','Where nothing was scored, use the widest band among related scored items and mark it untested.','To use: the true figure is probably between the estimate divided by the band and the estimate multiplied by it.','For a client: "In the one city where we could check, this method missed by up to the amount shown, and we have widened that by half again. The true figure is probably between the estimate divided by the band and multiplied by it. One city cannot prove the band holds in yours."'):
  put(sh,r,1,t_);r+=1
put(sh,r,1,'Power');put(sh,r,2,'='+N['bmg'],I2);r+=1;put(sh,r,1,'Lowest band allowed');put(sh,r,2,f"=1+{N['bmn']}",I2);fl0=f'PathB_Bands!$B${r}';pw0=f'PathB_Bands!$B${r-1}';r+=2
up=lambda x:f"MAX({fl0},ROUNDUP(({x})^{pw0}/0.05-0.000001,0)*0.05)";PSx='PathB_Score!'
rat=lambda xs:'='+'MAX('+','.join(f'1+{x},1/(1+{x})' for x in xs)+')'
def bh(t):
  global r
  sec(sh,r,t,10);r+=1;head(sh,r,['Quantity','Evidence in DC','Largest miss, unscaled (ratio)','Largest miss, scaled (ratio)','Tests used','Miss used (ratio)','BAND: divide or multiply by','Low: estimate times','High: estimate times','Label']);r+=1
def bnd(nm,l,ev,un,sc,why,lab=LBL,ub=None,fixed=None):
  global r
  put(sh,r,1,l,wrap=True);put(sh,r,2,ev,wrap=True)
  if un:put(sh,r,3,un,R3)
  if sc:put(sh,r,4,sc,R3)
  put(sh,r,5,why,wrap=True)
  if ub:put(sh,r,7,ub,I2,True,name='bd_'+nm)
  elif fixed:put(sh,r,7,fixed,I2,True,name='bd_'+nm)
  else:put(sh,r,6,f'=MAX(C{r}:D{r})',R3);put(sh,r,7,'='+up(f'F{r}'),I2,True,name='bd_'+nm)
  if not(fixed and not fixed.startswith('=')):put(sh,r,8,f'=1/G{r}',I2);put(sh,r,9,f'=G{r}',I2)
  put(sh,r,10,lab,wrap=True);r+=1
J_=lambda *k:[f'{PSx}$J${TS[x]}' for x in k];K_=lambda *k:[f'{PSx}$K${TS[x]}' for x in k];bh('Electricity')
bnd('city','City total, NOT scaled','Library on Census homes against EIA sales, 2018, 2022, 2024',rat([A_[('eE',y)] for y in YS]),None,'part A');bnd('cityS','City total, scaled to EIA','Fitted',None,None,'','The total equals sales by construction. That is not evidence',fixed='no band: fitted')
b1_=r;bnd('flat','Per home, flats in 5+ unit buildings','Master-metered flats 2018, 2024; benchmarked buildings, electricity only, 2024',rat(J_('b2018','b2024','ce')),rat(K_('b2018','b2024','ce')),'(b), (c) electricity');bnd('neh','Per home, not on an all-electric rate','Bills, 2018 and 2022',rat(J_('an2018','an2022')),rat(K_('an2018','an2022')),'(a)')
bnd('eh','Per home, electric heat','Bills on a rate closed in 2018',rat(J_('ae2018','ae2022')),rat(K_('ae2018','ae2022')),'(a). Do not size heat pump savings from Path B');bnd('sml','Use in the first 400 kWh of each month','Whole class, 2022',rat(J_('d22')),rat(K_('d22')),'(d)')
mm_=lambda c,m_,op:f"SUMPRODUCT({op}({PSx}${c}${ms0}:${c}${ms1}/{PSx}${m_}${ms0}:${m_}${ms1}))"
mr=lambda cs:'=MAX('+','.join(f"{mm_(c,m_,'MAX')},1/{mm_(c,m_,'MIN')}" for c,m_ in cs)+')'
bnd('mon','Any one month, city','Billed months, 2018 and 2022',mr((('D','C'),('J','I'))),mr((('E','C'),('K','I'))),'(f), largest single month');b2_=r-1
bnd('house','Per home, houses','UNTESTED: no DC source separates houses. Widest band above',None,None,'','UNTESTED; '+LBL,ub=f'=MAX(G{b1_}:G{b2_})')
bnd('end','Heating, cooling or any other end use','UNTESTED: only an indirect check against 36 months of bills. Widest band above',None,None,f"=\"Factors against the bill regression, 2025: heating \"&TEXT({N['pb_ek']}/@IH@,\"0.00\")&\", cooling \"&TEXT({N['pb_ek']}/@IC@,\"0.00\")&\", other \"&TEXT({N['pb_ek']}/@IB@,\"0.00\")",'UNTESTED; '+LBL,ub=f'=MAX(G{b1_}:G{b2_})')
r+=1;bh('Gas: order of magnitude only')
bnd('gu','Gas per gas-heated house, NOT scaled','One test, gas per heating account',rat(J_('e')),None,'(e). The rule gives the narrowest band on one test. Version 1.2 judged the method could read 20% low, so 1.25 is the least used here','order of magnitude only; '+LBL,ub=f'=MAX(1.25,{up("C"+str(r))})')
bnd('gs','Gas per gas-heated house, scaled to EIA','One test',None,rat(K_('e')),'(e). Scaling puts apartment boiler gas on houses','do not use where homes are behind master gas meters; '+LBL)
bnd('gf','Gas in apartment buildings','Benchmarked buildings, 2024',rat(J_('cg')),rat(K_('cg')),'(c) gas','DO NOT USE: ResStock misses central boilers',fixed='do not use')
r+=1;put(sh,r,1,f'="The independent check, on version 1.2 figures, expected 1.35 for the city total and 1.70 for flats and houses. The same rule on the corrected scores gives "&TEXT({N["bd_city"]},"0.00")&", "&TEXT({N["bd_flat"]},"0.00")&" and "&TEXT({N["bd_house"]},"0.00")&"."');S[sh].freeze_panes='B4'
# ---------------- Calibration
PB=lambda b,a:f'IF({N["path"]}="B",{b},{a})'
sh='Calibration';title(sh,'Calibration: scale the stock to what was billed','A fitted total is bookkeeping, not proof. One stock total is tied to one bill total; the split below it is not confirmed.')
widths(sh,[56,17,17,17,17,17,17,40]);r=4;sec(sh,r,'A. Control totals, calibration year');r+=1
head(sh,r,['Control total','Value','Unit','Flag','Source']);r+=1
def ct(lab,f,u,fl,src,nm,fmt=I1):
  global r
  put(sh,r,1,lab,wrap=True);put(sh,r,2,f,fmt,name=nm);put(sh,r,3,u);put(sh,r,4,fl);put(sh,r,5,src);r+=1
ct('Schedule R billed: S1\'s own class total',f'={AY(3)}/1000000','GWh','C','P1; the split from MMA is C, the sum is M','cR')
ct('Schedule MMA billed (memo: counted in S2)',f'={AY(5)}/1000000','GWh','C','P1','cM')
ct('Residential billed, both',f"={N['cR']}+{N['cM']}",'GWh','M','sum','cE')
ct('On-site solar used behind the meter (all put on Schedule R)',f"={N['sol']}*{onsf(N['Y'])}*{AY(10)}",'GWh','U','E3 x assumption','cS')
ct('Schedule R consumption = billed + solar',f"={N['cR']}+{N['cS']}",'GWh','C','','cRg')
ct('Cross-check: EIA residential sales',f'={AY(7)}','GWh','M','E1','cEIA')
ct('All Pepco DC billed sales, 2025 (context, not a target here)',f'=Inputs!$L${a1}/1000000','GWh','M; "B, unchecked"','Inputs, block B','cT')
ct('Residential share of all billed sales, 2025',f"=(Inputs!$C${a1}+Inputs!$E${a1})/1000000/{N['cT']}",'share','C','','cSh',P1)
ct('Residential gas, including group-metered apartments',f"={AY(9)}*{N['btu']}*10",'therms','M','E2, E5; EIA-176 definitions, see part E','cG',I0)
r+=1;sec(sh,r,'B. Factors by rate class and fuel');r+=1
head(sh,r,['Step','Schedule R (GWh)','Schedule MMA, memo (GWh)','Both schedules (GWh), to compare with earlier work','Gas, all (therms)','Gas, 1-4 unit buildings (therms)','Gas, 5+ unit buildings, all apartment gas (therms)','Note']);r+=1
def g5(c):return '('+'+'.join(f'SUMIFS(Stock_Before!${L(c)}${b0}:${L(c)}${b1},Stock_Before!$B${b0}:$B${b1},"{TL[t]}")' for t in T[3:])+')'
def gx(k):  # gas after weather (and component factors), 5+ unit buildings
  return f"={g5(14)}*{N['wch']}"+(f"*{N['gh']}" if k else '')+f"+({g5(15)}+{g5(16)})"+(f"*{N['gb']}" if k else '')
def two(nm,f5,f1=None,fmt=I0):  # fill F and G on the row just written
  put(sh,r-1,7,f5,fmt,name=nm+'G5');put(sh,r-1,6,f1 or f'=E{r-1}-G{r-1}',fmt,name=nm+'G1')
q=lambda c:f'Stock_Before!${L(c)}${bT}'
def line(lab,a,b_,g,nm,note='',fmt=I1,fg=I0,both=None):
  global r
  put(sh,r,1,lab,wrap=True);put(sh,r,2,a,fmt,name=nm+'R');put(sh,r,3,b_,fmt,name=nm+'M');put(sh,r,4,both or f'=B{r}+C{r}',fmt,name=nm+'E');put(sh,r,5,g,fg,name=nm+'G');put(sh,r,8,note,wrap=True);r+=1
line('Before, 2018 weather',f'=SUM({q(5)}:{q(8)})/1000',f'=SUM({q(9)}:{q(12)})/1000',f'={q(17)}','x0','U')
two('x0','='+g5(17))
wx=lambda a:f"=({q(a)}*{N['wch']}+{q(a+1)}*{N['wcc']}+{q(a+2)}+{q(a+3)})/1000"
line('Before, calibration-year weather',wx(5),wx(9),f"={q(14)}*{N['wch']}+{q(15)}+{q(16)}",'x1','U')
two('x1',gx(0))
compnames=['kh','kc','kb','gh','gb']
cr=r+14+4  # placeholder rows computed below for part C
# part C addresses must exist before use: lay out part C first at fixed rows
PC=45
sec(sh,PC,'C. Heating, cooling and base check: 36 months of bills regressed on days and degree days (half-month billing lag)')
head(sh,PC+1,['Electricity, calibration year','Base','Heating','Cooling','Total','','','Note'])
cs,ce=PC+30,PC+30+(m1-m0)
def lin(col,k,n):return f"INDEX(LINEST(${col}${cs}:${col}${ce},$C${cs}:${'E' if n==3 else 'D'}${ce},FALSE),1,{k})"
rr=PC+2;put(sh,rr,1,'Fitted slope (GWh per day; GWh per degree day)')
for c,k in((2,3),(3,2),(4,1)):put(sh,rr,c,'='+lin('F',k,3),'0.0000')
rr+=1;put(sh,rr,1,'Days or degree days in the year')
for c,cl in((2,'C'),(3,'D'),(4,'E')):put(sh,rr,c,f"=SUMIFS(${cl}${cs}:${cl}${ce},$A${cs}:$A${ce},{N['Y']})",I0)
rr+=1;put(sh,rr,1,'Measured, from bills (GWh)')
for c in(2,3,4):put(sh,rr,c,f'={L(c)}{rr-2}*{L(c)}{rr-1}',I1,name={2:'mb',3:'mh',4:'mc'}[c])
put(sh,rr,5,f'=SUM(B{rr}:D{rr})',I1);put(sh,rr,8,'C. EIA sales plus on-site solar')
rr+=1;put(sh,rr,1,'Model before calibration (GWh)')
put(sh,rr,2,f'=({q(7)}+{q(8)}+{q(11)}+{q(12)})/1000',I1);put(sh,rr,3,f"=({q(5)}+{q(9)})*{N['wch']}/1000",I1);put(sh,rr,4,f"=({q(6)}+{q(10)})*{N['wcc']}/1000",I1);put(sh,rr,5,f'=SUM(B{rr}:D{rr})',I1);put(sh,rr,8,'U')
rr+=1;put(sh,rr,1,'Factor this implies (measured / model)',bold=True)
for c,nm in((2,'ib'),(3,'ih'),(4,'ic'),(5,'it')):put(sh,rr,c,f'={L(c)}{rr-2}/{L(c)}{rr-1}',R3,True,name=nm)
put(sh,rr,8,'Used only when the method switch is 2',wrap=True)
rr+=2;head(sh,rr,['Gas, calibration year','Base','Heating','','Total','','','Note'])
rr+=1;put(sh,rr,1,'Fitted slope (therms per day; therms per degree day)')
for c,k in((2,2),(3,1)):put(sh,rr,c,'='+lin('G',k,2),I0)
rr+=1;put(sh,rr,1,'Measured, from bills (therms)');put(sh,rr,2,f'=B{rr-1}*B{PC+3}',I0);put(sh,rr,3,f'=C{rr-1}*C{PC+3}',I0);put(sh,rr,5,f'=B{rr}+C{rr}',I0);put(sh,rr,8,'C')
rr+=1;put(sh,rr,1,'Model before calibration (therms)');put(sh,rr,2,f'={q(15)}+{q(16)}',I0);put(sh,rr,3,f"={q(14)}*{N['wch']}",I0);put(sh,rr,5,f'=B{rr}+C{rr}',I0);put(sh,rr,8,'U')
rr+=1;put(sh,rr,1,'Factor this implies (measured / model)',bold=True)
for c,nm in((2,'igb'),(3,'igh'),(5,'igt')):put(sh,rr,c,f'={L(c)}{rr-2}/{L(c)}{rr-1}',R3,True,name=nm)
rr+=2;head(sh,rr,['Component factors in use','Base','Heating','Cooling','Gas base','Gas heating','','Note']);rr+=1;put(sh,rr,1,'1.000 when the method switch is 1')
for c,nm,s in((2,'kb','ib'),(3,'kh','ih'),(4,'kc','ic'),(5,'gb','igb'),(6,'gh','igh')):put(sh,rr,c,f"=IF({N['mode']}=2,{N[s]},1)",R3,name=nm)
sec(sh,cs-2,'Working rows for the regression');head(sh,cs-1,['Year','Month','Days','Heating degree days (billing)','Cooling degree days (billing)','Sales + on-site solar (GWh)','Gas (therms)'])
for i in range(m1-m0+1):
  a,b_=cs+i,m0+i
  put(sh,a,1,f'=Inputs!A{b_}','0');put(sh,a,2,f'=Inputs!B{b_}','0');put(sh,a,3,f'=Inputs!C{b_}',I0)
  put(sh,a,4,f'=INDEX(Inputs!$G{b_}:$L{b_},1,{hc})',I0);put(sh,a,5,f'=INDEX(Inputs!$G{b_}:$L{b_},1,{cc})',I0)
  put(sh,a,6,f"=Inputs!D{b_}+{N['sol']}*{onsf(f'A{a}')}*Inputs!E{b_}",I1);put(sh,a,7,f"=Inputs!F{b_}*{N['btu']}*10",I0)
wk=lambda a:f"=({q(a)}*{N['wch']}*{N['kh']}+{q(a+1)}*{N['wcc']}*{N['kc']}+({q(a+2)}+{q(a+3)})*{N['kb']})/1000"
line('After component factors',wk(5),wk(9),f"={q(14)}*{N['wch']}*{N['gh']}+({q(15)}+{q(16)})*{N['gb']}",'x2','Equals the line above when the method switch is 1')
two('x2',gx(1))
line('Control total','='+PB(f"{N['pb_ek']}*{N['x1R']}",N['cRg']),'='+PB(f"{N['pb_ek']}*{N['x1M']}",N['cM']),f"={N['cG']}",'x3','Path A: Schedule R includes on-site solar; gas is split by Washington Gas class shares (part E). Path B: electricity takes one factor on every home; gas in houses stays at library use unless the gas switch is 1, and the rest is apartment gas')
two('x3',f"=IF(AND({N['path']}=\"B\",{N['gsB']}=0),MAX(0,{N['x3G']}-{N['x2G1']}),IF(AND({N['gm']}=2,{N['path']}=\"A\"),{N['cG']}*({N['grp']}*WSH+(1-{N['grp']}*WSH)*{N['gs']}),{N['x3G']}*{N['x2G5']}/{N['x2G']}))")
line('Factor applied on top of any component factors',f"={N['x3R']}/{N['x2R']}",f"={N['x3M']}/{N['x2M']}",f"={N['x3G']}/{N['x2G']}",'k','C. Used in Stock_Energy',R3,R3,f"={N['x3E']}/{N['x2E']}")
two('k',f"={N['x3G5']}/{N['x2G5']}",f"={N['x3G1']}/{N['x2G1']}",R3)
line('TOTAL FACTOR, library to calibrated',f"={N['x3R']}/{N['x1R']}",f"={N['x3M']}/{N['x1M']}",f"={N['x3G']}/{N['x1G']}",'t','C. Read this one. Column G is NOT use per flat: it divides all apartment gas by the library use of only those flats whose residents report gas heat (part F)',R3,R3,f"={N['x3E']}/{N['x1E']}")
two('t',f"={N['x3G5']}/{N['x1G5']}",f"={N['x3G1']}/{N['x1G1']}",R3)
for c in(1,2,3,4,5,6,7):S[sh].cell(r-1,c).font=Font(name='Calibri',size=11,bold=True)
fl=lambda a:f'=IF(OR({N[a]}<{N["lo"]},{N[a]}>{N["hi"]}),"outside specification",IF(OR({N[a]}<{N["wlo"]},{N[a]}>{N["whi"]}),"at limit","within limits"))'
N['tE_'],N['tG_']=N['tE'],N['tG']
line('Flag',fl('tR'),fl('tM'),fl('tG'),'fl','"At limit": outside this workbook\'s own limits. "Outside specification": beyond 0.5-2.0 (specification 5.3(3)). Limits are on Assumptions',None,None,fl('tE'))
two('fl',fl('tG5'),fl('tG1'),None)
line('After calibration',f"={N['x2R']}*{N['kR']}",f"={N['x2M']}*{N['kM']}",f"={N['x2G']}*{N['kG']}",'x4','C')
two('x4',f"={N['x2G5']}*{N['kG5']}",f"={N['x2G1']}*{N['kG1']}")
line('Less on-site solar',f"=-{N['cS']}",0,0,'x5','')
line('Billed, as modelled',f"={N['x4R']}+{N['x5R']}",f"={N['x4M']}",f"={N['x4G']}",'x6','')
line('Average per home, consumption (kWh; therms)',f"={N['x4R']}*1000000/Units!$H${uT}",f"={N['x4M']}*1000000/Units!$I${uT}",f"={N['x4G']}/Units!$E${uT}",'x7','Per dwelling, occupied or vacant',I0,I0,f"={N['x4E']}*1000000/Units!$E${uT}")
r+=1;sec(sh,r,'D. How this squares with the earlier check (electricity, library as published)');r+=1
head(sh,r,['Bridge','Factor','','','','','','Reading']);r+=1
libw=f"{N['x1E']}/{N['x0E']}"
def br(lab,f,note,nm=None):
  global r
  put(sh,r,1,lab,wrap=True);put(sh,r,2,f,R3,name=nm);put(sh,r,8,note,wrap=True);r+=1
br("Billed / library total, on the library's own 319,665 homes",f"={N['cE']}/({N['lib_gwh']}*{libw})",'Earlier check: about 0.90')
br('Same, after raising the home count',f"={N['cE']}/({N['lib_gwh']}*{libw}*{N['u_dw']}/{N['lib_dw']})",'Earlier check: 0.76, on 376,497 homes','br2')
br('Same, after adding on-site solar',f"=({N['cE']}+{N['cS']})/({N['lib_gwh']}*{libw}*{N['u_dw']}/{N['lib_dw']})",'Earlier check: 0.80 to 0.83. Its low end used the 2023-2025 solar series without the change of definition in January 2025, so it may carry the same error corrected here','br3')
br('Same, after re-mixing homes to the 2025 survey = the model factor',f"={N['kE'] if False else N['x3E']+'/'+N['x1E']}",'More new, small, electric apartments than the library holds','br4')
br('Gas: sales / library gas, own homes, calibration-year weather',f"={N['cG']}/({N['lib_th']}*{N['x1G']}/{N['x0G']})",'Earlier check: 1.41 on 2018 sales')
br('Gas: same, after raising the home count',f"={N['cG']}/({N['lib_th']}*{N['x1G']}/{N['x0G']}*{N['u_dw']}/{N['lib_dw']})",'Earlier check: about 1.15, if gas homes grew like all homes')
br('Gas: same, after re-mixing homes to the 2025 survey = the model factor',f"={N['x3G']}/{N['x1G']}",'Fewer homes report gas heat than the library holds (54%), so each must use more. Uses the electric-heat share on Assumptions')
assert r<PC,r
for x in S['PathB_Bands']['E']:
  if isinstance(x.value,str):
    for k_,n_ in(('@IH@','ih'),('@IC@','ic'),('@IB@','ib')):x.value=x.value.replace(k_,N[n_])
for x in S['PathB_Score']['E']:
  if isinstance(x.value,str):
    pass
r=ce+2;sec(sh,r,'E. Gas boundary: does the EIA residential figure include group-metered apartments?');r+=1
head(sh,r,['Item','Therms','','','','','','Reading']);r+=1
def ge(lab,f,note,nm,fmt=I0):
  global r
  put(sh,r,1,lab,wrap=True);put(sh,r,2,f,fmt,name=nm);put(sh,r,8,note,wrap=True);r+=1
ge('Washington Gas residential classes, normal weather',f"={N['wg_h']}+{N['wg_i']}+{N['wg_o']}",'M; year to March 2024','wr')
ge('Washington Gas group-metered apartments, normal weather',f"={N['wg_a']}+{N['wg_b']}+{N['wg_c']}",'M; heat and hot water billed to the building','wa')
ge('Both together',f"={N['wr']}+{N['wa']}",'','wb')
ge('EIA residential gas, 2023 and 2024 average',f"=AVERAGE(Inputs!$I${a0+5}:$I${a0+6})*{N['btu']}*10",'Two mild years. It exceeds the residential classes alone, as the federal definitions (EIA-176) say it should: master-metered apartments are Residential','we')
ge('Group-metered share of the two',f"={N['wa']}/{N['wb']}",'Applied to the control total to separate group-metered apartment gas','ws',P1)
ge('Benchmarked apartment buildings, whole-building gas, 2024','='+N['b_th'],'M, light screen. Close to the group-metered class. S2\'s fuller screen, with earlier years carried forward, has 37.9 million, more than the class holds','wbm')
ge('Model: gas-heated dwellings in 1-4 unit buildings (units, not therms)',f"=SUMIFS({U(5)},{U(4)},\"Gas\")-SUMIFS({U(5)},{U(4)},\"Gas\",{U(2)},\"{TL['MF5-49']}\")-SUMIFS({U(5)},{U(4)},\"Gas\",{U(2)},\"{TL['MF50+']}\")",'C','wh1')
ge('Washington Gas residential heating accounts (units, not therms)',f"={N['wg_h_n']}",'M. The excess over the line above is probably flats in larger buildings (see part F)','wh2')
r+=1;sec(sh,r,'F. Apartment gas: how much belongs to flats that can be counted');r+=1
head(sh,r,['Item','Value','Unit','Flag','','','','Reading']);r+=1
def gf(lab,f,u,fl_,note,nm,fmt=I0):
  global r
  put(sh,r,1,lab,wrap=True);put(sh,r,2,f,fmt,name=nm);put(sh,r,3,u);put(sh,r,4,fl_);put(sh,r,8,note,wrap=True);r+=1
def g5f(cs):return '('+'+'.join(f'SUMIFS({c},Units!$B${n0}:$B${n1},"{TL[t]}",Units!$D${n0}:$D${n1},"Gas")' for t in T[3:] for c in cs)+')'
SB=lambda c:f'Stock_Before!${L(c)}${b0}:${L(c)}${b1}'
gf('Flats in 5+ unit buildings whose residents report gas heat',f'={g5f([U(5)])}','units','C','Residents of centrally heated buildings may not know the fuel, so this is probably too low','f_n')
gf('Library gas per such flat, calibration-year weather',f"=({g5f([SB(14)])}*{N['wch']}+{g5f([SB(15),SB(16)])})/{N['f_n']}",'therms','U','','f_l')
gf('Gas per flat in benchmarked apartment buildings with gas heat',f"={N['s2_th']}/{N['s2_ag']}*{N['s2_sf']}",'therms','U','S2: gas per sq ft x sq ft per flat, 2024','f_b')
gf('Indicative factor this suggests',f"={N['f_b']}/{N['f_l']}",'ratio','U','Near 1.5. The value used is on Assumptions','f_r',I2)
gf('All apartment gas in the control total',f"={N['x3G5']}",'therms','C','Real gas: the group-metered class plus a share of the other classes','f_t')
gf('Of which assigned to flats, at the indicative factor','='+PB(f"IF({N['gsB']}=0,MIN({N['x3G5']},{N['x2G5']}),{N['x3G5']})",f"MIN({N['x3G5']},{N['gi']}*{N['x1G5']})"),'therms','U','Used in Stock_Energy. Path B: library use, not the indicative factor','f_a')
gf('Not assigned: central-plant gas, flats served not known',f"={N['f_t']}-{N['f_a']}",'therms','C total, U split','Shown as a separate block in Results','f_u')
gf('Factor on flats used in Stock_Energy, on top of any component factors',f"={N['f_a']}/{N['x2G5']}",'ratio','U','','kF5',R3)
gf('Flats with gas heat that would explain all of it, at the indicative factor',f"={N['f_n']}*{N['f_t']}/{N['f_a']}",'units','U','S2 floor area suggests about 135,000 gas-heated flats, or 111,000 after scaling to the Census count of flats','f_x')
gf('DO NOT QUOTE: all apartment gas over the flats counted',f"={N['f_t']}/{N['f_n']}",'therms','U','What version 1.0 showed as use per flat. The gas is real; the count of flats is probably wrong','f_d')
gf('Washington Gas heating accounts beyond gas-heated homes in 1-4 unit buildings',f"={N['wh2']}-{N['wh1']}",'accounts','U','Probably flats with their own gas account','f_e')
gf('Their gas as a share of the residential classes, at library use per flat',f"={N['f_e']}*{N['f_l']}/({N['cG']}*(1-WSH))",'share','U','Supports the 7.5% on Assumptions. At 1% each account would burn only about 27 therms','f_s',P1)
for row in S['PathB_Score'].iter_rows():
  for x in row:
    if isinstance(x.value,str) and '@WS@' in x.value:x.value=x.value.replace('@WS@',N['ws'])
for row in S[sh].iter_rows():
  for x in row:
    if isinstance(x.value,str) and 'WSH' in x.value:x.value=x.value.replace('WSH',N['ws'])
S[sh].freeze_panes='A4'
# ---------------- Stock energy
stock('Stock_Energy','Stock energy after calibration, calibration year','Consumption, including on-site solar. Total C (fitted to residential-class bills); segment and end-use split U. Oil and propane are not calibrated: U. Master-metered columns are a memo: that energy is counted in S2.',1)
for i in range(NS):
  rr=5+i
  for a,k in((5,'kR'),(9,'kM')):
    for j,s in enumerate((f"*{N['wch']}*{N['kh']}",f"*{N['wcc']}*{N['kc']}",f"*{N['kb']}",f"*{N['kb']}")):put('Stock_Energy',rr,a+j,f"=Stock_Before!{L(a+j)}{rr}{s}*{N[k]}",I0)
  for j,s in enumerate((f"*{N['wch']}*{N['gh']}",f"*{N['gb']}",f"*{N['gb']}")):put('Stock_Energy',rr,14+j,f"=Stock_Before!{L(14+j)}{rr}{s}*{N['kF5' if SEG[i][1][0] in('MF5-49','MF50+') else 'kG1']}",I0)
  put('Stock_Energy',rr,18,f"=Stock_Before!R{rr}*{N['wch']}",I0)
for j,(c,m_) in enumerate(((14,f"*{N['wch']}*{N['gh']}"),(15,f"*{N['gb']}"),(16,f"*{N['gb']}"))):put('Stock_Energy',5+NS,14+j,f"={g5(c)}{m_}*({N['kG5']}-{N['kF5']})",I0)
put('Stock_Energy',5+NS,17,f'=SUM(N{5+NS}:P{5+NS})',I0);eT=6+NS;BK=lambda c:f'Stock_Energy!${L(c)}${5+NS}'
SE=lambda c:rng('Stock_Energy',c,5,4+NS);ST=lambda c:f'Stock_Energy!${L(c)}${eT}'
# ---------------- Weather lower part
sh='Weather';r=WR;sec(sh,r,'City total by end use on residential accounts, moved to the year to report',6);r+=1
head(sh,r,['End use','Calibration year','Year to report','Change','Unit','Flag']);r+=1;x0=r
for lab,c,mm in(('Electric heating',5,'wth'),('Electric cooling',6,'wtc'),('Electric water heating',7,None),('Electric other',8,None)):
  put(sh,r,1,lab);put(sh,r,2,f'={ST(c)}/1000',I1);put(sh,r,3,f'=B{r}*{N[mm]}' if mm else f'=B{r}',I1);put(sh,r,4,f'=C{r}-B{r}',I1);put(sh,r,5,'GWh');put(sh,r,6,'U');r+=1
put(sh,r,1,'Electricity total',bold=True)
for c in(2,3,4):put(sh,r,c,f'=SUM({L(c)}{x0}:{L(c)}{r-1})',I1,True,TF)
N['wnE']=f'Weather!$C${r}';N['wcE']=f'Weather!$B${r}';put(sh,r,5,'GWh');put(sh,r,6,'C');r+=1;x0=r
for lab,c,mm in(('Gas heating',14,'wth'),('Gas water heating',15,None),('Gas other',16,None)):
  put(sh,r,1,lab);put(sh,r,2,f'={ST(c)}/1000000',I1);put(sh,r,3,f'=B{r}*{N[mm]}' if mm else f'=B{r}',I1);put(sh,r,4,f'=C{r}-B{r}',I1);put(sh,r,5,'million therms');put(sh,r,6,'U');r+=1
put(sh,r,1,'Gas total',bold=True)
for c in(2,3,4):put(sh,r,c,f'=SUM({L(c)}{x0}:{L(c)}{r-1})',I1,True,TF)
N['wnG']=f'Weather!$C${r}';put(sh,r,5,'million therms');put(sh,r,6,'C');r+=2
sec(sh,r,'Base and slopes per dwelling, both schedules (calibrated model against bills)',6);r+=1
head(sh,r,['Quantity','Model','From monthly bills (Calibration C)','Unit','Flag']);r+=1
dw=N['u_dw']
for lab,a,b_,u,fm in(('Base (water heating + other)',f"=({ST(7)}+{ST(8)}+{ST(11)}+{ST(12)})*1000/{dw}",f"={N['mb']}*1000000/{dw}",'kWh a year',I0),('Heating slope',f"=({ST(5)}+{ST(9)})*1000/{dw}/{N['ddhcy']}",f"={N['mh']}*1000000/{dw}/{N['ddhcy']}",'kWh per heating degree day',I2),('Cooling slope',f"=({ST(6)}+{ST(10)})*1000/{dw}/{N['ddccy']}",f"={N['mc']}*1000000/{dw}/{N['ddccy']}",'kWh per cooling degree day',I2)):
  put(sh,r,1,lab);put(sh,r,2,a,fm);put(sh,r,3,b_,fm);put(sh,r,4,u);put(sh,r,5,'U against C');r+=1
r+=1;sec(sh,r,'By segment, year to report',8);r+=1
head(sh,r,['Segment','Building type','Year built','Heating fuel','Electricity, calibration year (MWh)','Electricity, year to report (MWh)','Gas, calibration year (therms)','Gas, year to report (therms)']);r+=1;y0=r
for i,g in enumerate(SEG):
  q_=5+i
  for j,v in enumerate((g[0],g[4],g[5],g[3])):put(sh,r,1+j,v)
  put(sh,r,5,f'=Stock_Energy!M{q_}',I0);put(sh,r,6,f"=Stock_Energy!E{q_}*{N['wth']}+Stock_Energy!F{q_}*{N['wtc']}+Stock_Energy!G{q_}+Stock_Energy!H{q_}",I0)
  put(sh,r,7,f'=Stock_Energy!Q{q_}',I0);put(sh,r,8,f"=Stock_Energy!N{q_}*{N['wth']}+Stock_Energy!O{q_}+Stock_Energy!P{q_}",I0);r+=1
put(sh,r,1,'Block');put(sh,r,2,'Central-plant gas, 5+ unit buildings');put(sh,r,7,f'={BK(17)}',I0);put(sh,r,8,f"={BK(14)}*{N['wth']}+{BK(15)}+{BK(16)}",I0);r+=1
put(sh,r,1,'Total',bold=True)
for c in(5,6,7,8):put(sh,r,c,f'=SUM({L(c)}{y0}:{L(c)}{r-1})',I0,True,TF)
N['wsE']=f'Weather!$F${r}'
# ---------------- Heat split
sh='Heat_Split';title(sh,'Heat split: homes with and without electric heat, bills against model','Schedule AE stopped measuring electric heat when it closed in August 2018. Its share of Schedule R peaked in 2017.')
widths(sh,[46,18,18,18,18,18,40]);r=4;head(sh,r,['Year','AE customers','AE share of Schedule R','AE (kWh per customer)','Rest of Schedule R (kWh per customer)','AE / rest','Flag']);r+=1;z0=r
for i in range(e1-e0+1):
  a=e0+i;put(sh,r,1,f'=Inputs!A{a}','0');put(sh,r,2,f'=Inputs!B{a}',I0);put(sh,r,3,f'=Inputs!B{a}/Inputs!D{a}',P1);put(sh,r,4,f'=Inputs!C{a}/Inputs!B{a}',I0);put(sh,r,5,f'=(Inputs!E{a}-Inputs!C{a})/(Inputs!D{a}-Inputs!B{a})',I0);put(sh,r,6,f'=D{r}/E{r}',I2);put(sh,r,7,'M');r+=1
r+=1;head(sh,r,['Electric heat against other, calibration year','Electric heat (kWh)','Other heat (kWh)','Ratio','','','Reading']);r+=1
put(sh,r,1,'Supplier-site average home, 2025 (source reuse terms unread)');put(sh,r,2,'='+N['rdsh'],I0);put(sh,r,3,'='+N['rdns'],I0);put(sh,r,4,f'=B{r}/C{r}',I2,name='hs_b');put(sh,r,7,'M; code meaning inferred',wrap=True);r+=1
def hs(c1_,cu):
  el=lambda R_:f'(SUMIFS({R_},{SE(4)},"Resistance")+SUMIFS({R_},{SE(4)},"Heat pump"))'
  s=lambda R_,k:el(R_) if k else f'(SUM({R_})-{el(R_)})'
  uu=lambda k:s(U(8),k).replace(SE(4),U(4))
  return[f"=({'+'.join(s(SE(c),k) for c in range(5,9))})*1000/{uu(k)}" for k in(1,0)]
a,b_=hs(0,0)
put(sh,r,1,'Model, individually metered dwellings, consumption');put(sh,r,2,a,I0);put(sh,r,3,b_,I0);put(sh,r,4,f'=B{r}/C{r}',I2,name='hs_m');put(sh,r,7,'U; includes solar and vacant dwellings',wrap=True);r+=1
put(sh,r,1,'Model ratio / supplier-site ratio',bold=True);put(sh,r,4,f"={N['hs_m']}/{N['hs_b']}",I2,True,name='hs_r');put(sh,r,7,'Above 1: the library overstates what electric heat adds. Homes differ in size and type, so this is a warning, not an error measure',wrap=True);r+=2
head(sh,r,['Share of occupied homes heated by electricity','Share','','','','','Flag']);r+=1
put(sh,r,1,'Used in the model (Assumptions)');put(sh,r,2,f"={N['el']}",P1);put(sh,r,7,'J');r+=1
put(sh,r,1,'Census survey, 2025');put(sh,r,2,f"=SUMIFS({rng('Inputs',2,f0,f1)},{rng('Inputs',4,f0,f1)},\"Electric\")/SUM({rng('Inputs',2,f0,f1)})",P1);put(sh,r,7,'M (survey)',name='sv_el');r+=1
put(sh,r,1,'ResStock library');put(sh,r,2,'=('+'+'.join(SD[k] for k in SD if k[2] in('Resistance','Heat pump'))+f")/{N['lib_n']}",P1);put(sh,r,7,'U; all dwellings');r+=1
put(sh,r,1,'Schedule AE, 2022 (not a count of electric heat)');put(sh,r,2,f'=C{z0+13}',P1);put(sh,r,7,'M');r+=1
r+=1;put(sh,r,1,'The two tests disagree: supplier-site averages say the library overstates electric heat; monthly bills (Calibration, part C) say the calibrated model holds slightly too little of it.')
# ---------------- Heat cases
sh='Heat_Cases';title(sh,'Heat cases: what the electric-heat share does to every factor','The raking is repeated for four shares, live. Case 1 is the share on Assumptions and must reproduce the model. Working sheet: quote the summary only.')
r=4;head(sh,r,['Case','Share of homes heated by electricity','Gas-heated homes (units)','Library electricity, both schedules (GWh)','Library gas (therms)','Library gas, 5+ unit buildings (therms)','Library electric heating (GWh)','Electricity factor','Gas factor, all','Gas factor, 1-4 unit buildings','Apartment gas / library use of flats reporting gas heat','Electric heating after calibration, both schedules (GWh)','Source of the share']);r+=1;hc0=r;CASES=[(f"={N['el']}",'Assumptions (default: Census survey)'),(0.44,'ResStock library; specification 5.3(5)'),(0.41,'Brattle; specification 5.3(5)'),(0.28,'All-electric schedule before it closed: a floor; specification 5.3(5)')];CR=r+len(CASES)+2
gc0=CR+1;SI={}
for i,g in enumerate(SEG):
  for t in g[1]:
    for v in g[2]:SI[(t,v,g[3])]=i
hh=['Case','Building type','Size','Year built','Heating fuel','Start'];
for k in range(RN):hh+=[f'Round {k+1}: size x age',f'Round {k+1}: fuel',f'Round {k+1}: type']
hh+=['Library electricity (kWh)','Of which heating (kWh)','Library gas (therms)'];head(sh,CR,hh);r=gc0;oth=f"{sf('Other/none')}/{tf}"
for ci,(sv,src) in enumerate(CASES):
  z=hc0+ci;e_=f'$B${z}';k0_=r;k1_=r+79
  put(sh,z,1,ci+1);put(sh,z,2,sv,P1,inp=ci>0);put(sh,z,13,src)
  for t in T:
    for v in V:
      for f in F:
        for j,x in enumerate((ci+1,t,TG[t],v,f)):put(sh,r,1+j,x)
        put(sh,r,6,f"=Rake!F{GRID[(t,v,f)]}",I0);ft={'Gas':f'(1-{e_}-{oth})','Resistance':f"({e_}*(1-{N['hp']}))",'Heat pump':f"({e_}*{N['hp']})",'Other/none':f'({oth})'}[f]
        for n in range(RN*3):
          c=7+n;pc=L(c-1);pr=f'{pc}${k0_}:{pc}${k1_}'
          if n%3==0:tg=f"Rake!${L(3+V.index(v))}${j0+G.index(TG[t])}";sm=f'SUMIFS({pr},$C${k0_}:$C${k1_},$C{r},$D${k0_}:$D${k1_},$D{r})'
          elif n%3==1:tg=f"Rake!$F${tt}*{ft}";sm=f'SUMIFS({pr},$E${k0_}:$E${k1_},$E{r})'
          else:tg=f'Rake!$F${t0+T.index(t)}';sm=f'SUMIFS({pr},$B${k0_}:$B${k1_},$B{r})'
          put(sh,r,c,f'=IF({pc}{r}=0,0,{pc}{r}*{tg}/{sm})',I0)
        i=SI.get((t,v,f));nn=f'{L(RC)}{r}'
        if i is None:
          for j in range(3):put(sh,r,RC+1+j,0,I0)
        else:
          q=p0+i;w_=lambda vr:f"({N['occ_'+t]}+(1-{N['occ_'+t]})*{N[vr]}*{N['vu']})"
          put(sh,r,RC+1,f"={nn}*(Use_per_Home!E{q}*{w_(VR[0])}*{N['wch']}+Use_per_Home!F{q}*{w_(VR[1])}*{N['wcc']}+Use_per_Home!G{q}*{w_(VR[2])}+Use_per_Home!H{q}*{w_(VR[3])})",I0)
          put(sh,r,RC+2,f"={nn}*Use_per_Home!E{q}*{w_(VR[0])}*{N['wch']}",I0)
          put(sh,r,RC+3,f"={nn}*(Use_per_Home!J{q}*{w_('vr_g_heat')}*{N['wch']}+Use_per_Home!K{q}*{w_('vr_g_wh')}+Use_per_Home!L{q}*{w_('vr_g_oth')})",I0)
        r+=1
  rg_=lambda c:f'${L(c)}${k0_}:${L(c)}${k1_}'
  put(sh,z,3,f'=SUMIFS({rg_(RC)},{rg_(5)},"Gas")',I0);put(sh,z,4,f'=SUM({rg_(RC+1)})/1000000',I1);put(sh,z,5,f'=SUM({rg_(RC+3)})',I0)
  put(sh,z,6,f'=SUMIFS({rg_(RC+3)},{rg_(3)},"5-49")+SUMIFS({rg_(RC+3)},{rg_(3)},"50+")',I0);put(sh,z,7,f'=SUM({rg_(RC+2)})/1000000',I1)
  put(sh,z,8,f"={N['x3E']}/D{z}",R3,name=f'hcE{ci}');put(sh,z,9,f"={N['cG']}/E{z}",R3,name=f'hcG{ci}');put(sh,z,10,f"=({N['cG']}-{N['x3G5']})/(E{z}-F{z})",R3,name=f'hc1{ci}');put(sh,z,11,f"={N['x3G5']}/F{z}",R3,name=f'hc5{ci}');put(sh,z,12,f'=G{z}*H{z}',I0,name=f'hcH{ci}')
widths(sh,[7,16,14,14,14,14]+[13]*(RN*3+3));S[sh].freeze_panes='A5'
# ---------------- Combine: S1 lines for one common year (names used on Results, Checks and README)
sh='Combine';title(sh,'Combine: S1 and S2 added once, against all billed sales','Both workbooks on one year. Shaded cells come from workbook S2: paste its new values if S2 changes.')
widths(sh,[78,18,18,18,14,80,14,14,14,14,14,14]);r=4;sec(sh,r,'The rule (identical in both workbooks)',6);r+=1
put(sh,r,1,RULE,wrap=True);S[sh].merge_cells(start_row=r,start_column=1,end_row=r,end_column=6);S[sh].row_dimensions[r].height=92;r+=2
sec(sh,r,f"Inputs from workbook S2 (version {XS['version']}, measured year {X2['year']}). Both switch states are held; column B follows the switch",6);r+=1
head(sh,r,['Item','In use','Low','High','Unit','What it is','S2 on Path A','S2 on Path B','Low, Path A','High, Path A','Low, Path B','High, Path B']);r+=1;TW={}
def x2(k,lab,u,note,lo=None,hi=None,fmt=I1):
  global r
  put(sh,r,1,lab,wrap=True);put(sh,r,2,'='+PB(f'H{r}',f'G{r}'),fmt,name='z_'+k);put(sh,r,7,X2.get(k,0),fmt,inp=True,fill=YF);put(sh,r,8,X2B.get(k,0),fmt,inp=True,fill=YF);put(sh,r,5,u);put(sh,r,6,note,wrap=True)
  if lo:
    put(sh,r,3,'='+PB(f'K{r}',f'I{r}'),fmt,name='z_'+lo);put(sh,r,4,'='+PB(f'L{r}',f'J{r}'),fmt,name='z_'+hi)
    for c_,X_,k_ in((9,X2,lo),(10,X2,hi),(11,X2B,lo),(12,X2B,hi)):put(sh,r,c_,X_[k_],fmt,inp=True,fill=YF)
  r+=1
x2('stockE','S2 stock, whole buildings: electricity','GWh','Grid electricity, after S2\'s factor. M + C + U');x2('resE','S2, of which billed to residential accounts (counted in S1): electricity','GWh','Low and high: 3,500 to 6,000 kWh a flat on S2\'s own, probably too high, count of flats, less Schedule MMA','resE_lo','resE_hi')
x2('stockG','S2 stock, whole buildings: gas','million therms','Measured and modelled');x2('resG','S2, of which billed to residential accounts (counted in S1): gas','million therms','All apartment gas, by the EIA-176 definitions. Low: what S1 can place in apartments inside the residential class','resG_lo','resG_hi')
x2('plantsE','Water, wastewater and utility plants: electricity','GWh','Not buildings');x2('nonbE','Metro traction, street lights, signals, telecoms, temporary service','GWh','Separate Pepco schedules');x2('plantsG','Three federal plants: gas','million therms','EPA greenhouse gas data, 2023. GSA heating plant, Capitol Power Plant, Naval Research Laboratory')
x2('comG','Commercial gas sales, EIA','million therms','2024');x2('preE','S2 stock before its factor: electricity','GWh','Measured plus unscaled model');x2('ownE','S2\'s own estimate of the residential-billed line: electricity','GWh','Floor area per flat x 4,662 kWh, less Schedule MMA. Not used above; it feeds test B');x2('cogE','Electricity generated at the GSA and Capitol plants','GWh','EIA-923, 2024. Never billed by Pepco, so outside every total here');x2('MMAe','Schedule MMA sales, counted in S2','GWh','To check both workbooks use one figure');x2('npE','S2, Path B only: billed electricity not placed on any building type','GWh','Zero on Path A. The library\'s shortfall against commercial sales, kept as one line');x2('c_bE','Billed electricity, all sectors, as S2 has it','GWh','Path A: Pepco. Path B: EIA-861, all classes');x2('c_tE','S2\'s Combine sheet: electricity counted once','GWh','For the agreement test on Checks');x2('c_tG','S2\'s Combine sheet: gas counted once','million therms','As above');x2('c_gG','S2\'s Combine sheet: gas gap','million therms','As above')
r+=1;sec(sh,r,'S1 lines for the common year (live)',6);r+=1
head(sh,r,['Item','Value','','','Unit','How']);r+=1
def cl(lab,f,u,note,nm,fmt=I1):
  global r
  put(sh,r,1,lab,wrap=True);put(sh,r,2,f,fmt,name=nm);put(sh,r,5,u);put(sh,r,6,note,wrap=True);r+=1
CY=N['cy'];ACY=lambda c:ann(c).replace('{Y}',CY);hb_=f"INDEX({bil},MATCH({CY},{yb},0),{hc})";cb_=f"INDEX({bil},MATCH({CY},{yb},0),{cc})"
cl('Common year','='+CY,'year','Assumptions','v_y','0')
cl('S1\'s electricity class total',f"={PB(f"{PA('C',CY)}-{ACY(5)}/1000000",f'{ACY(3)}/1000000')}",'GWh','Path A: Schedule R as Pepco bills it. Path B: EIA residential sales less master-metered apartments, which S2 counts','v_R');cl('Schedule R billed, Pepco (sets the overlap line on both paths)',f'={ACY(3)}/1000000','GWh','S2 holds one overlap line for both paths','v_Ra');cl('On-site solar, not billed and so left out',f"={N['sol']}*{onsf(CY)}*{ACY(10)}",'GWh','S2 is grid electricity only','v_S')
cl('Heating multiplier, 2018 to the common year',f"=1+{N['sh']}*({hb_}/{N['ddh18']}-1)",'ratio','S1 degree-day sheet, billing lag','v_wh',R3);cl('Cooling multiplier, 2018 to the common year',f"=1+{N['sc']}*({cb_}/{N['ddc18']}-1)",'ratio','','v_wc',R3)
five=lambda c:'('+'+'.join(f'SUMIFS(Stock_Before!${L(c)}${b0}:${L(c)}${b1},Stock_Before!$B${b0}:$B${b1},"{TL[t]}")' for t in T[3:])+')'
mixE=lambda f:f"({f(5)}*{N['v_wh']}*{N['kh']}+{f(6)}*{N['v_wc']}*{N['kc']}+({f(7)}+{f(8)})*{N['kb']})"
citySB=lambda c:f'Stock_Before!${L(c)}${bT}'
cl('Share of Schedule R use that is in flats in buildings of 5+ units',f"={mixE(five)}/{mixE(citySB)}",'share','Library use x dwellings; survey mix of 2025','v_s5',P1)
cl('Individually metered flats in buildings of 5+ units: billed',f"={N['v_s5']}*({N['v_Ra']}+{N['v_S']})-{N['v_S']}*{N['sw']}*{N['v_s5']}/({N['sw']}*{N['v_s5']}+1-{N['v_s5']})",'GWh','THE OVERLAP LINE. U: rests on S1\'s split between houses and flats. S2 takes this figure','v_fl')
cl('Homes in 1-4 unit buildings: billed',f"={N['v_R']}-{N['v_fl']}",'GWh','U','v_h14')
un5=lambda c:'('+'+'.join(f'SUMIFS({U(c)},{U(2)},"{TL[t]}")' for t in T[3:])+')'
cl('All flats in buildings of 5+ units',f"={un5(5)}*{ACY(2)}/{AY(2)}",'units','Census survey share x housing estimate','v_c5',I0);cl('Of which individually metered',f"={N['v_c5']}-{un5(9)}*{ACY(6)}/{AY(6)}",'units','Less master-metered flats','v_n5',I0);cl('Billed use per individually metered flat',f"={N['v_fl']}*1000000/{N['v_n5']}",'kWh','','v_k5',I0)
cl('Homes, Census estimate','='+ACY(2),'units','For S2: national route to flats billed as homes','v_dw',I0);cl('Schedule MMA billed (memo, S2)',f'={ACY(5)}/1000000','GWh','','v_M')
cl('EIA residential gas = S1\'s gas class total',f"={ACY(9)}*{ACY(11)}/100000",'million therms','Includes group-metered apartments','v_G');cl('Of which in buildings of 5+ units, by S1','='+PB(f"MAX(0,{N['v_G']}-(({citySB(14)}-{five(14)})*{N['v_wh']}+{citySB(15)}+{citySB(16)}-{five(15)}-{five(16)})/1000000)",f"{N['v_G']}*({N['grp']}*{N['ws']}+(1-{N['grp']}*{N['ws']})*{N['gs']})"),'million therms','Path A: group-metered share of Washington Gas classes, plus the 7.5% share of the rest. Path B: EIA residential gas less library gas in houses','v_G5')
r+=1;sec(sh,r,'Citywide total, counted once',6);r+=1
head(sh,r,['Line','Electricity (GWh)','Gas (million therms)','','Flag','Note']);r+=1;m0_=r
def cb2(lab,e_,g_,fl_,note,nm,bold=False,fmt=I1):
  global r
  put(sh,r,1,lab,bold=bold,wrap=True);put(sh,r,2,e_,fmt,bold,name=nm+'e');put(sh,r,3,g_,fmt,bold,name=nm+'g');put(sh,r,5,fl_);put(sh,r,6,note,wrap=True);r+=1
cb2('S1: residential accounts','='+N['v_R'],'='+N['v_G'],'C; M','Rooftop solar left out','w1')
cb2('S2: whole buildings','='+N['z_stockE'],'='+N['z_stockG'],'M + C + U','','w2');cb2('Less: S2 energy billed to residential accounts (counted in S1)','=-'+N['z_resE'],'=-'+N['z_resG'],'U','The overlap line','w3')
cb2('S2, Path B only: billed electricity not placed on any building type','='+N['z_npE'],0,'U','Zero on Path A. Negative means the library is above sales','w10');cb2('Water and utility plants; three federal gas plants','='+N['z_plantsE'],'='+N['z_plantsG'],'M','Gas is 2023; sales are 2024','w4');cb2('Schedules that are not buildings','='+N['z_nonbE'],0,'M','','w5')
cb2('Total, counted once',f'=SUM(B{r-6}:B{r-1})',f'=SUM(C{r-6}:C{r-1})','','','w6',True)
cb2('Billed sales, all sectors','='+PB(N['z_c_bE'],f'{ACY(12)}/1000000'),f"={N['v_G']}+{N['z_comG']}",'M','Path A: Pepco, all schedules. Path B: EIA-861, all classes. Gas: EIA residential plus commercial','w7',True)
cb2('Gap: counted minus billed',f"={N['w6e']}-{N['w7e']}",f"={N['w6g']}-{N['w7g']}",'','Electricity closes BY CONSTRUCTION: both workbooks are fitted to their own class (Path B by the not placed line), so near zero proves only the bookkeeping. Gas is not fitted in S2: the gap is unexplained commercial gas','w8',True)
cb2('Gap as a share of billed sales',f"={N['w8e']}/{N['w7e']}",f"={N['w8g']}/{N['w7g']}",'','','w9',True,P1)
r+=1;sec(sh,r,'Less circular tests',6);r+=1
head(sh,r,['Test','Counted','Billed','Gap','Gap share','What it tests']);r+=1
def tst(lab,a,b_,note,nm):
  global r
  put(sh,r,1,lab,wrap=True);put(sh,r,2,a,I1);put(sh,r,3,b_,I1);put(sh,r,4,f'=B{r}-C{r}',I1,name=nm);put(sh,r,5,f'=D{r}/C{r}',P1,True,name=nm+'p');put(sh,r,6,note,wrap=True);r+=1
tst('A. Electricity: S2 whole buildings before any factor + S1 homes in 1-4 unit buildings + plants + other schedules (GWh)',f"={N['z_preE']}+{N['v_h14']}+{N['z_plantsE']}+{N['z_nonbE']}",f"={N['w7e']}",'S2 is unscaled. Still relies on S1\'s split between houses and flats, which is fitted to Schedule R','ta')
tst('B. Electricity: S2 whole buildings, solved with S2\'s own estimate of in-flat use, + the same other lines (GWh)',f"={N['z_stockE']}-{N['z_resE']}+{N['z_npE']}+{N['z_ownE']}+{N['v_h14']}+{N['z_plantsE']}+{N['z_nonbE']}",f"={N['w7e']}",'The independent check\'s test (+1.3%). It equals the difference between the two workbooks\' estimates of in-flat use','tb')
tst('C. Gas: if the apartment gas S1 cannot hold is on commercial accounts (million therms)',f"={N['w6g']}+{N['z_resG']}-{N['v_G5']}",f"={N['w7g']}",'S2 has more apartment gas than S1 finds in the residential class. If the excess is billed as commercial, the gap shrinks to this. A hypothesis, not a finding','tc')
r+=1;sec(sh,r,'Year difference',6);r+=1
put(sh,r,1,'S1\'s headline year against the common year: Schedule R billed (GWh)',wrap=True);put(sh,r,2,f"={N['cR']}-{N['v_R']}",I1,name='yd');put(sh,r,6,'Added to a 2024 S2, the headline S1 would be off by this much. Use the lines above instead',wrap=True);r+=1
put(sh,r,1,'S1\'s headline year against the common year: residential gas (million therms)',wrap=True);put(sh,r,2,f"={N['cG']}/1000000-{N['v_G']}",I1);r+=1
S[sh].freeze_panes='A4'
# ---------------- Results
sh='Results';title(sh,'Results: the DC residential stock and its energy use','Site energy on residential accounts, calibration year. M measured, C calibrated to bills, U unvalidated. Totals are fitted to bills, so a match is not evidence; every split below the total is U.')
widths(sh,[46,24,15,15,15,15,15,15,15,15,15,15,15,15,15,15,18]);put(sh,3,1,f"=IF({N['path']}=\"A\",\"PATH A, LOCAL DATA: fitted to Pepco and Washington Gas classes.\",\"PATH B, NATIONAL LIBRARY: electricity scaled to EIA sales; gas in houses \"&IF({N['gsB']}=1,\"scaled to EIA sales\",\"as the library gives it\")&\". \"&IF({N['bsc']}=1,\"C = scored in DC, U = not scored\",\"Every flag is U: not scored in this community\")&\". Rows on Schedule R and MMA are modelled shares, not bills. Gas is order of magnitude only; apartment gas, do not use. Notes marked Path A do not apply. Bands: PathB_Bands, from one city (Washington, DC); not validated elsewhere.\")",bold=True);r=4;sec(sh,r,'A. Headline',17);r+=1
head(sh,r,['Result','Value','Low','High','Unit','Flag','Note']);r+=1
def hl(lab,f,lo,hi,u,fl_,note='',fmt=I0,fB='U',nB=None,bd=None):
  global r
  st=lambda x:str(x).lstrip('=');bx=lambda sg:f"B{r}{sg}{N['bd_'+bd]}" if bd else '"PathB_Bands"'
  if lab!='Homes':lo,hi=[x if x is None else '='+PB(bx(sg),st(x)) for x,sg in((lo,'/'),(hi,'*'))]
  fl_='='+PB(f'"{fB}"' if fB!='C' else f'IF({N["bsc"]}=1,"C","U")',f'"{fl_}"');note='='+PB('"'+(nB if nB is not None else 'Path B: read with PathB_Bands').replace('"','""')+'"','"'+note.replace('"','""')+'"')
  put(sh,r,1,lab,wrap=True);put(sh,r,2,f,fmt,True);put(sh,r,3,lo,fmt);put(sh,r,4,hi,fmt);put(sh,r,5,u);put(sh,r,6,fl_);put(sh,r,7,note);r+=1
A5=lambda k,c:f"Assumptions!${c}${N[k].split('$')[-1]}"
hl('Homes','='+N['u_dw'],f"=MIN({N['u_dw']},{N['u_b']})",f"=MAX({N['u_dw']},{N['u_b']})",'units','M','A Census estimate, not a count. Range: Census estimate and homes billed by Pepco, which differ by about 1%',fB='M',nB='Census estimate')
hl('Of which behind a master meter (memo)','='+N['u_m'],None,None,'units','M','Their electricity is counted in S2: zero here')
hl('Occupied homes','='+N['u_occ'],f"=B{r}-{N['moe_vac']}",f"=B{r}+{N['moe_vac']}",'units','C','Survey occupancy by type; range is the 90% margin on vacant homes')
hl('Electricity billed on residential accounts (Schedule R)','='+N['x6R'],f"=B{r}",'='+PB(f'B{r}',f"{N['cE']}-{N['cM']}/1.08"),'GWh','C','S1\'s class total. High: master-metered sales overstated by 8% (DB2 Check). The sum of both schedules is M',fB='C',nB='Fitted: EIA residential sales, less the library\'s share for master-metered flats. No band on a fitted total')
hl('Rooftop solar used at home, not billed','='+N['cS'],f"={N['cS']}*{A5('ons25','D')}/{N['ons25']}",f"={N['cS']}*{A5('ons25','E')}/{N['ons25']}",'GWh','U','An EIA estimate x an on-site share; the value is near an upper bound')
hl('Electricity consumed on residential accounts','='+N['x4R'],f'=C{r-2}+C{r-1}',f'=D{r-2}+D{r-1}','GWh','U','Billed plus estimated solar')
hl('Gas billed on residential accounts','='+N['x4G']+'/1000000',f"={N['cG']}/1000000*{A5('btu','D')}/{N['btu']}",f"={N['cG']}/1000000*{A5('btu','E')}/{N['btu']}",'million therms','M','EIA sales. Includes all apartment gas filed as residential. Range: heat content only',I1,fB='M',nB='EIA sales, not a result of the library')
hl('Electricity per individually metered home','='+N['x7R'],f"=C{r-2}*1000000/Units!$H${uT}",f"=D{r-2}*1000000/Units!$H${uT}",'kWh','C','Consumption, not bills; occupied or vacant',nB='Band: flats, the widest scored. Houses are untested',bd='house')
g14='('+'+'.join(f'SUMIFS({SE(17)},{SE(4)},"Gas",{SE(2)},"{TL[t]}")' for t in T[:3])+')'
r1=lambda gs:f"({N['cG']}*(1-({N['grp']}*{N['ws']}+(1-{N['grp']}*{N['ws']})*{gs}))/{N['x1G1']})"
hl('Gas per gas-heated home, 1-4 unit buildings',f"={g14}/{N['wh1']}",f"=B{r}*{r1(A5('gs','E'))}/{N['tG1']}",f"=B{r}*{r1(A5('gs','D'))}/{N['tG1']}",'therms','U','Range: share of residential-class gas in larger buildings, 15% to 1%',nB='ORDER OF MAGNITUDE ONLY. One test in DC',bd='gu')
hl('Gas per gas-heated flat, 5+ unit buildings: indicative only','='+PB(N['f_l'],f"{N['gi']}*{N['f_l']}"),f"={A5('gi','D')}*{N['f_l']}",f"={A5('gi','E')}*{N['f_l']}",'therms','U','Do not size equipment from this. Near what benchmarked apartments use (274)',nB='DO NOT USE: ResStock misses central boilers. Library figure, unscaled')
hl('Apartment gas not assigned to flats','='+N['f_u']+'/1000000',f"=({N['f_t']}-{A5('gi','E')}*{N['x1G5']})/1000000",f"=({N['f_t']}-{A5('gi','D')}*{N['x1G5']})/1000000",'million therms','C total, U split','Central plants. We do not know how many flats it serves',I1,nB='Apartment gas NOT PLACED: EIA residential gas the library does not hold. One block, not spread over houses')
hl('Electricity factor, all homes, both schedules','='+N['tE_'],0.83,0.90,'ratio','C','Library use is multiplied by this. Range from the independent check; it runs to 1.00 if only 28% of homes heat with electricity (part I). Without solar: 0.79',I2,fB='C',nB='EIA sales plus solar over library use. Fitted')
hl('Electricity factor, Schedule R (the one S1 uses)','='+N['tR'],None,None,'ratio','C','',I2)
hl('Electricity factor, Schedule MMA (memo, S2)','='+N['tM'],f"=B{r}/1.06",f"=B{r}",'ratio','C','Low: 2022 filed sales against the method used for 2023-2025',I2)
hl('Gas factor, all homes','='+N['tG_'],f"={N['hcG3']}",f"={N['hcG0']}",'ratio','C','Low: 28% electric heat. Carries both use per home and the count of gas homes',I2,nB='EIA gas over library gas. Not applied to houses unless the gas switch is 1')
hl('Gas factor, 1-4 unit buildings','='+N['tG1'],'='+r1(A5('gs','E')),'='+r1(A5('gs','D')),'ratio','C','Range: 15% and 1% of residential-class gas in larger buildings',I2,nB='1.00: library use kept')
hl('Indicative gas factor, flats in 5+ unit buildings','='+PB('1',N['gi']),'='+A5('gi','D'),'='+A5('gi','E'),'ratio','U','Evidence: Calibration, part F',I2,nB='Not used on Path B')
hl('Electricity in the year to report','='+N['wnE'],None,None,'GWh','C','Residential accounts, with solar. Year chosen on Assumptions (default: normal 1991-2020)');hl('Gas in the year to report','='+N['wnG'],None,None,'million therms','C','',I1)
put(sh,r,1,'Apartment gas divided by the library use of flats reporting gas heat gives a ratio of',wrap=True);put(sh,r,2,'='+N['tG5'],I2);put(sh,r,7,'NOT use per flat. The gas is real; the flats it serves are probably undercounted by half. Version 1.0 printed this as a factor (2.39)');r+=1
r+=1;sec(sh,r,'B. Stock table: every published segment',17);r+=1
head(sh,r,['Segment','Building type','Year built','Heating fuel','Dwellings (units)','Of which master-metered (memo, units)','Electricity, residential accounts (MWh)','Gas (therms)','Electricity per individually metered dwelling (kWh)','Low (kWh)','High (kWh)','Gas per dwelling (therms)','Low (therms)','High (therms)','Site energy per dwelling (kBtu)','Site energy intensity (kBtu per sq ft)','Library samples (n); flag']);r+=1;q0=r
for i,g in enumerate(SEG):
  a=5+i;u=n0+i;p=p0+i;big_=g[1][0] in('MF5-49','MF50+')
  for j,v in enumerate((g[0],g[4],g[5],g[3])):put(sh,r,1+j,v)
  put(sh,r,5,f'=Units!E{u}',I0);put(sh,r,6,f'=Units!I{u}',I0);put(sh,r,7,f'=Stock_Energy!M{a}',I0);put(sh,r,8,f'=Stock_Energy!Q{a}',I0);put(sh,r,9,f'=G{r}*1000/(E{r}-F{r})',I0)
  put(sh,r,10,f'=I{r}*Use_per_Home!P{p}/Use_per_Home!I{p}',I0);put(sh,r,11,f'=I{r}*Use_per_Home!Q{p}/Use_per_Home!I{p}',I0);put(sh,r,12,f'=H{r}/E{r}',I0)
  for c,sg_ in((13,'-'),(14,'+')):put(sh,r,c,f'=IF(Use_per_Home!M{p}=0,0,MAX(0,L{r}*(1{sg_}1.96*Inputs!S{s0+i}/Use_per_Home!M{p})))',I0)
  put(sh,r,15,f'=I{r}*3.41214+(H{r}+Stock_Energy!R{a})*100/E{r}',I0);put(sh,r,16,f'=O{r}/Use_per_Home!O{p}',I1);put(sh,r,17,f'=Units!J{u}&"; U'+('; gas indicative"' if big_ else '"'));r+=1
q1=r-1;put(sh,r,1,'Block');put(sh,r,2,'Central-plant gas, 5+ unit buildings');put(sh,r,3,'not known');put(sh,r,4,'Flats served not known');put(sh,r,8,'='+BK(17),I0);put(sh,r,17,'C total, U split');bkr=r;r+=1
put(sh,r,1,'Total',bold=True)
for c in(5,6,7,8):put(sh,r,c,f'=SUM({L(c)}{q0}:{L(c)}{bkr})',I0,True,TF)
put(sh,r,9,f'=G{r}*1000/(E{r}-F{r})',I0,True,TF);put(sh,r,12,f'=H{r}/E{r}',I0,True,TF);put(sh,r,15,f'=(SUMPRODUCT(O{q0}:O{q1},E{q0}:E{q1})+H{bkr}*100)/E{r}',I0,True,TF);put(sh,r,16,f"=O{r}*E{r}/SUMPRODUCT(E{q0}:E{q1},Use_per_Home!O{p0}:O{p1})",I1,True,TF);rT=r
put(sh,r+1,1,'Low and high are 95% sampling error of the library only: they do not cover the library being wrong. Gas for flats in 5+ unit buildings is library use x the indicative factor; the rest of that gas is the block row. Site energy per dwelling assumes master-metered flats use electricity like others. Floor area is the library average for occupied homes (U).');r+=3
RR=lambda c:f'${L(c)}${q0}:${L(c)}${q1}'
def tab(lab,keys,kc,nm):
  global r
  sec(sh,r,lab,17);r+=1;head(sh,r,[lab.split('. ')[1],'Of which master-metered (memo, units)','Dwellings (units)','Share of dwellings','Electricity, residential accounts (GWh)','Share of electricity','Gas (million therms)','Share of gas','Electricity per individually metered dwelling (kWh)','Gas per dwelling (therms)','Site energy, residential accounts (billion Btu)','Site energy intensity (kBtu per sq ft)','Flag']);r+=1;a=r;b_=r+len(keys)
  for k in keys:
    put(sh,r,1,k);put(sh,r,2,f'=SUMIFS({RR(6)},{RR(kc)},$A{r})',I0);put(sh,r,3,f'=SUMIFS({RR(5)},{RR(kc)},$A{r})',I0);put(sh,r,5,f'=SUMIFS({RR(7)},{RR(kc)},$A{r})/1000',I1);put(sh,r,7,f'=SUMIFS({RR(8)},{RR(kc)},$A{r})/1000000',I2)
    put(sh,r,9,f'=E{r}*1000000/(C{r}-B{r})',I0);put(sh,r,10,f'=G{r}*1000000/C{r}',I0);put(sh,r,11,f'=E{r}*3.41214+G{r}*100+SUMIFS({SE(18)},{SE(kc)},$A{r})/10000',I0);put(sh,r,12,f"=SUMPRODUCT(({RR(kc)}=$A{r})*{RR(15)}*{RR(5)})/SUMPRODUCT(({RR(kc)}=$A{r})*{RR(5)}*Use_per_Home!$O${p0}:$O${p1})",I1);put(sh,r,13,'U');r+=1
  put(sh,r,1,'Central-plant gas, flats served not known');put(sh,r,3,0,I0);put(sh,r,5,0,I1);put(sh,r,7,f'=$H${bkr}/1000000',I2);put(sh,r,11,f'=G{r}*100',I0);put(sh,r,13,'C total, U split');r+=1
  for i in range(a,r):
    for c,s_ in((4,'C'),(6,'E'),(8,'G')):put(sh,i,c,f'={s_}{i}/{s_}${b_+1}',P1)
  put(sh,r,1,'Total',bold=True)
  for c in(2,3,4,5,6,7,8,11):put(sh,r,c,f'=SUM({L(c)}{a}:{L(c)}{b_})',{4:P1,6:P1,8:P1,5:I1,7:I2}.get(c,I0),True,TF)
  put(sh,r,13,'C');N[nm]=r;r+=2;return a
rt=tab('C. By building type',[TL[t] for t in T[:2]]+[SFO]+[TL[t] for t in T[2:]],2,'tT')
head(sh,rt-1,['90% margin, survey (+/-, units)'],14)
for j,t in enumerate(T):put(sh,rt+j+(j>1),14,f"=SUMPRODUCT((Inputs!$G${c0}:$G${c1}=\"{t}\")*Inputs!$C${c0}:$C${c1}^2)^0.5",I0)
rf=tab('D. By heating fuel',F,4,'tF')
sec(sh,r,'E. By end use',17);r+=1;head(sh,r,['End use','','Electricity, residential accounts (GWh)','Share','Memo: master-metered, counted in S2 (GWh)','','Gas (million therms)','Share','Flag']);r+=1;a=r
for j,x in enumerate(EU):
  put(sh,r,1,x);put(sh,r,3,f'={ST(5+j)}/1000',I1);put(sh,r,5,f'={ST(9+j)}/1000',I1)
  if x!='Cooling':put(sh,r,7,f'={ST(14+[0,0,1,2][j])}/1000000',I2)
  put(sh,r,4,f'=C{r}/C${a+4}',P1);put(sh,r,8,f'=G{r}/G${a+4}',P1);put(sh,r,9,'U');r+=1
put(sh,r,1,'Total',bold=True)
for c in(3,4,5,7,8):put(sh,r,c,f'=SUM({L(c)}{a}:{L(c)}{r-1})',{4:P1,8:P1,7:I2}.get(c,I1),True,TF)
put(sh,r,9,'C total');N['tE']=r;re_=a;r+=2
sec(sh,r,'F. Electrification readiness: homes heated by gas',17);r+=1
head(sh,r,['Building type','','Gas-heated dwellings (units)','90% margin, survey (+/-, units)','Share of the type','Gas for heating (million therms)','Heating per gas-heated dwelling (therms)','Have ducts (share)','On shared heating (share)','Gas water heating (share)','Ducted gas-heated dwellings (units)','Flag']);r+=1;a=r
I_=lambda c:rng('Inputs',c,s0,s1)
for t in T:
  put(sh,r,1,TL[t]);cond=f'({RR(2)}=$A{r})*({RR(4)}="Gas")'
  put(sh,r,3,f'=SUMIFS({RR(5)},{RR(2)},$A{r},{RR(4)},"Gas")',I0);put(sh,r,5,f'=C{r}/SUMIFS({RR(5)},{RR(2)},$A{r})',P1);put(sh,r,6,f'=SUMIFS({SE(14)},{SE(2)},$A{r},{SE(4)},"Gas")/1000000',I2);put(sh,r,7,f'=F{r}*1000000/C{r}',I0)
  for c,ic in((8,15),(9,16),(10,17)):put(sh,r,c,f'=SUMPRODUCT({cond}*{RR(5)}*{I_(ic)})/C{r}','0%')
  put(sh,r,11,f'=C{r}*H{r}',I0);put(sh,r,12,'U'+('; do not size equipment from column G' if t in T[3:] else ''));r+=1
put(sh,r,1,'Central-plant gas, flats served not known');put(sh,r,6,f'={BK(14)}/1000000',I2);put(sh,r,12,'U');r+=1
put(sh,r,1,'Total',bold=True)
for c in(3,6,11):put(sh,r,c,f'=SUM({L(c)}{a}:{L(c)}{r-1})',I2 if c==6 else I0,True,TF)
put(sh,r,4,f'=Inputs!C{f0}',I0,True);put(sh,r,5,f"=C{r}/$E${rT}",P1,True,TF);put(sh,r,8,f'=K{r}/C{r}','0%',True,TF);put(sh,r,12,'C total');N['tG']=r;r+=1
put(sh,r,1,'Homes on shared heating need a building project, not a home one. Ducts, shared heating and water heating shares are library averages (U).');r+=2
sec(sh,r,'G. Ward split: an allocation by housing counts, not a measurement (U)',17);r+=1
head(sh,r,['Ward','','Dwellings (share of city, survey)','Dwellings allocated (units)','Electricity allocated, residential accounts (GWh)','Gas allocated (million therms)','Flag']);r+=1;a=r
sf50=f"(Inputs!$B${c0+7}/(Inputs!$B${c0+6}+Inputs!$B${c0+7}))"  # share of 20+ dwellings in 50+ buildings
for i in range(w1-w0+1):
  w_=w0+i;col=lambda c:f'SUM(Inputs!${c}${w0}:${c}${w1})'
  SH=[f'(Inputs!E{w_}+Inputs!L{w_}+Inputs!M{w_})/({col("E")}+{col("L")}+{col("M")})',f'Inputs!F{w_}/{col("F")}',f'(Inputs!E{w_}+Inputs!F{w_})/({col("E")}+{col("F")})',f'(Inputs!G{w_}+Inputs!H{w_})/({col("G")}+{col("H")})',f'(Inputs!I{w_}+Inputs!J{w_}+Inputs!K{w_}*(1-{sf50}))/({col("I")}+{col("J")}+{col("K")}*(1-{sf50}))',f'Inputs!K{w_}/{col("K")}',f'(Inputs!I{w_}+Inputs!J{w_}+Inputs!K{w_})/({col("I")}+{col("J")}+{col("K")})']
  put(sh,r,1,f'=Inputs!A{w_}');put(sh,r,3,f'=Inputs!B{w_}/SUM(Inputs!$B${w0}:$B${w1})',P1)
  for c,src,fm in((4,'C',I0),(5,'E',I1),(6,'G',I2)):put(sh,r,c,'='+'+'.join(f'${src}${rt+j}*{x}' for j,x in enumerate(SH)),fm)
  put(sh,r,7,'U');r+=1
put(sh,r,1,'Total',bold=True)
for c in(3,4,5,6):put(sh,r,c,f'=SUM({L(c)}{a}:{L(c)}{r-1})',{3:P1,4:I0,5:I1,6:I2}[c],True,TF)
N['tW']=r;r+=1;put(sh,r,1,'Every home of a type is given the city average for that type. Real ward differences in size, income and heating are not in these numbers.');r+=2
sec(sh,r,'H. Overlap with workbook S2 (the same figures appear in S2)',17);r+=1
head(sh,r,['Line','Value','Low','High','Unit','Flag','Note']);r+=1
hl('S2, of which billed to residential accounts (counted in S1): electricity','='+N['v_fl'],'='+N['z_resE_lo'],'='+N['z_resE_hi'],'GWh','U','Common year. S1 keeps it; S2 shows it and leaves it out of its class total')
hl('S2, of which billed to residential accounts (counted in S1): gas','='+N['z_resG'],'='+N['z_resG_lo'],'='+N['z_resG_hi'],'million therms','U','S2\'s estimate of all apartment gas. S1 places only the low figure in apartments',I1)
hl('Master-metered apartments (Schedule MMA): counted in S2, zero in S1','='+N['v_M'],None,None,'GWh','C','Common year',I1)
r+=1;sec(sh,r,'I. What the share of homes heated by electricity does to every factor (live, from Heat_Cases)',17);r+=1
head(sh,r,['Source of the share','Share of homes heated by electricity','Electricity factor','Gas factor, all','Gas factor, 1-4 unit buildings','Apartment gas ratio (not use per flat)','Electric heating, both schedules (GWh)','Gas-heated homes (units)']);r+=1
for ci in range(len(CASES)):
  z=hc0+ci;put(sh,r,1,f'=Heat_Cases!M{z}',wrap=True)
  for c,cc_,fm in((2,'B',P1),(3,'H',I2),(4,'I',I2),(5,'J',I2),(6,'K',I2),(7,'L',I0),(8,'C',I0)):put(sh,r,c,f'=Heat_Cases!{cc_}{z}',fm)
  r+=1
put(sh,r,1,'No DC meter data settles this share. Quote the electricity factor with this range.');S[sh].freeze_panes='A4'
# ---------------- Checks
sh='Checks';title(sh,'Checks: what must hold, and what does not','Only rows marked "Test" can fail in normal use. "Holds" on an identity or a fitted total is not evidence that the model is right.')
widths(sh,[66,18,18,18,14,26,18,70]);r=4;head(sh,r,['Check','Left side','Right side','Difference','Allowed','Result','Kind','Meaning']);r+=1;ck0=r
def chk(lab,a,b_,tol,mean,fmt=I0,kind='Identity'):
  global r
  ok='PASS' if kind=='Test' else 'Holds'
  put(sh,r,1,lab,wrap=True);put(sh,r,2,'='+a,fmt);put(sh,r,3,'='+b_,fmt);put(sh,r,4,f'=B{r}-C{r}',fmt);put(sh,r,5,'='+tol if isinstance(tol,str) and tol[0]=='I' else tol,fmt if isinstance(tol,str) and tol[0] not in '0I' or not isinstance(tol,str) and tol>=1 else '0.######');put(sh,r,6,f'=IF(ABS(D{r})<=E{r},"{ok}","GAP "&TEXT(D{r},"#,##0.0"))',bold=True);put(sh,r,7,kind);put(sh,r,8,mean,wrap=True);r+=1
u=lambda c:f'Units!${L(c)}${uT}'
def row(lab,b_,c_,d_,e_,f_,mean,fm):
  global r
  put(sh,r,1,lab,wrap=True);put(sh,r,2,b_,fm[0]);put(sh,r,3,c_,fm[0]);put(sh,r,4,d_,fm[1]);put(sh,r,5,e_,fm[1]);put(sh,r,6,f_,bold=True);put(sh,r,7,'Test');put(sh,r,8,mean,wrap=True);r+=1
row('Billed homes lie between occupied dwellings and all dwellings (the vacancy range)','='+N['u_b'],'='+N['u_dw'],f'=B{r}-C{r}',0,f'=IF(B{r}<{N["u_occ"]},"GAP "&TEXT(B{r}-{N["u_occ"]},"#,##0"),IF(B{r}<=C{r},"PASS","GAP "&TEXT(D{r},"#,##0")))','Strict test. The gap is within the error of both sources: the Census figure is an estimate, and Pepco\'s own counts differ by more. It passes for 2020 to 2024 and fails for 2025',(I0,I0))
row('Billed homes within the tolerance of the dwelling count','='+N['u_b'],'='+N['u_dw'],f'=B{r}/C{r}-1','='+N['tol'],f'=IF(ABS(D{r})<=E{r},"PASS","GAP "&TEXT(D{r},"0.0%"))','Specification 5.1 test: within 5%',(I0,P1))
chk('Segments with more master-metered dwellings than dwellings',f"SUMPRODUCT(--({U(9)}>{U(5)}))",'0',0,'Must be none. If not, raise the electric share or newer-building weights in Assumptions',kind='Test')
chk('Pepco class table against EIA residential sales (GWh)',N['cE'],N['cEIA'],f'=0.02*C{r}','Independent records; allowed 2%',I1,'Test')
chk('Regression reproduces the control total (GWh)',f"{N['mb']}+{N['mh']}+{N['mc']}",N['x3E'],f'=0.03*C{r}','Allowed 3%. Both schedules. Version 1.0 failed (89 GWh) because it cut 2023-24 solar by 26% that was never in it',I1,'Test')
for l_,a_,b9 in(('electricity counted once (GWh)','w6e','z_c_tE'),('electricity billed (GWh)','w7e','z_c_bE'),('gas counted once (million therms)','w6g','z_c_tG'),('gas gap, counted minus billed (million therms)','w8g','z_c_gG')):chk('Active path. Combine agrees with the Combine sheet in S2: '+l_,N[a_],N[b9],0.01,'S2 total as last exchanged, for the same switch state. Fails if either workbook has changed since, or if the two switches differ',I1,'Test')
chk('Overlap line: S1\'s live figure against the one S2 uses (GWh)',N['v_fl'],N['z_resE'],0.5,'Fails if either workbook has changed since they were last exchanged. Update the shaded cells on Combine',I1,'Test')
chk('Master-metered sales: S1 against S2 (GWh)',N['v_M'],N['z_MMAe'],0.5,'Same filing, read twice',I1,'Test')
for lab,k in(('Schedule R','tR'),('Schedule MMA (memo)','tM'),('Electricity, both schedules','tE_'),('Gas, all homes','tG_'),('Gas, 1-4 unit buildings','tG1')):
  row(f'Calibration factor within limits: {lab}','='+N[k],'='+N['wlo'],'='+N['whi'],None,f'=IF(OR(B{r}<{N["lo"]},B{r}>{N["hi"]}),"GAP outside specification",IF(OR(B{r}<C{r},B{r}>D{r}),"GAP at limit","PASS"))','Columns C and D are this workbook\'s own limits; the specification allows 0.5 to 2.0. At limit means the library needs a large correction, so its splits deserve less trust',(I2,I2))
row('All apartment gas can be placed in flats that are counted','='+N['f_t'],'='+N['f_a'],f'=B{r}-C{r}',f'=0.05*B{r}',f'=IF(ABS(D{r})<=E{r},"PASS","GAP "&TEXT(D{r},"#,##0"))','Therms. The gas is real, but the flats that report gas heat cannot account for it at any believable use per flat. Shown as a separate block',(I0,I0))
ckT=r-1
chk('Dwellings = occupied + vacant',u(5),f'{u(6)}+{u(7)}',.5,'');chk('Segments add to the dwelling count',u(5),N['u_dw'],.5,'Nothing lost in raking')
chk('Dwellings = individually metered + master-metered',u(5),f'{u(8)}+{u(9)}',.5,'');chk('Master-metered dwellings add to Pepco\'s count',u(9),N['u_m'],.5,'Schedule MMA')
chk('Survey occupied total: table B25032 against B25002',N['acs_occ'],N['pub_occ'],.5,'Extraction check');chk('Survey dwelling total: table B25024 against B25002',N['acs_all'],N['pub_all'],.5,'Extraction check')
RKc=lambda f:f'SUMIFS({RK(RC)},{RK(4)},"{f}")'
for i,f in enumerate(F):chk(f'Raking holds the fuel total: {f}',RKc(f),f'Rake!$C${u0+i}',50,'Ten rounds; allowed 50 dwellings',kind='Fitted')
for j,g in enumerate(G):
  chk(f'Raking holds the age totals: {g} (largest miss of four ages)','MAX('+','.join(f'ABS(SUMIFS({RK(RC)},{RK(2)},"{g}",{RK(3)},"{v}")-Rake!${L(3+k)}${j0+j})' for k,v in enumerate(V))+')','0',100,'Allowed 100 dwellings',kind='Fitted')
chk('Electricity on residential accounts, less solar, equals Schedule R billed (GWh)',f"({ST(13)})/1000-{N['cS']}",PB(f"{N['x3R']}-{N['cS']}",N['cR']),.001,'Fitted, so it must hold. It proves nothing about the split',I1,'Fitted');chk('Memo: master-metered electricity equals Schedule MMA billed (GWh)',f'SUM({ST(9)}:{ST(12)})/1000',PB(N['x3M'],N['cM']),.001,'Counted in S2, not in S1\'s total',I1,'Fitted')
chk('Calibrated gas, with the block, equals the control total (therms)',ST(17),N['cG'],1,'',kind='Fitted')
hcx=lambda a,b_:f"IF(AND({N['path']}=\"B\",{N['cntB']}=2),{b_},{a})"
chk('Heat case 1 reproduces the model: electricity factor',hcx(N['hcE0'],N['tE_']),N['tE_'],.0001,'The four cases repeat the raking on their own sheet. Not tested when Path B uses the library\'s own counts: the cases use Census counts',R3);chk('Heat case 1 reproduces the model: gas factor',hcx(N['hcG0'],N['tG_']),N['tG_'],.0001,'As above',R3)
chk('Reporting the calibration year returns the calibrated total (GWh)',f"({ST(5)}*(1+{N['sh']}*(INDEX({cal},MATCH({N['Y']},{yr},0),{hc})/{N['ddhcyc']}-1))+{ST(6)}*(1+{N['sc']}*(INDEX({cal},MATCH({N['Y']},{yr},0),{cc})/{N['ddccyc']}-1))+{ST(7)}+{ST(8)})/1000",N['wcE'],.001,'Both years on calendar degree days. Version 1.0 mixed two bases and missed by 13 GWh',I1)
chk('End uses add to total electricity (GWh)',f"Results!$C${N['tE']}",N['x4R'],.001,'',I1);chk('End uses add to total gas (million therms)',f"Results!$G${N['tE']}",N['x4G']+'/1000000',.0001,'',I2)
for lab,k in(('building type','tT'),('heating fuel','tF')):
  chk(f'Electricity by {lab} adds to the total (GWh)',f'Results!$E${N[k]}',N['x4R'],.001,'',I1);chk(f'Gas by {lab} adds to the total (million therms)',f'Results!$G${N[k]}',N['x4G']+'/1000000',.0001,'',I2)
  chk(f'Shares by {lab} add to 100% (dwellings, electricity, gas)',f'Results!$D${N[k]}+Results!$F${N[k]}+Results!$H${N[k]}','3',.000001,'Three shares, so 3.0',I1)
chk('Ward electricity adds to the total (GWh)',f"Results!$E${N['tW']}",N['x4R'],.001,'Allocation',I1);chk('Ward gas adds to the total (million therms)',f"Results!$F${N['tW']}",N['x4G']+'/1000000',.0001,'Allocation',I2);chk('Ward dwellings add to the total',f"Results!$D${N['tW']}",N['u_dw'],.5,'Allocation')
chk('Weather sheet: segments add to the city total (GWh)',f"{N['wsE']}/1000",N['wnE'],.001,'',I1)
chk('Combined electricity, counted once, against all billed sales (GWh)',N['w6e'],N['w7e'],PB('5','0.5'),'Closes by construction: both workbooks are fitted. Path B is allowed 5 GWh, because S2 takes Pepco\'s figure for flats and two EIA forms differ. See Combine for the less circular tests',I1,'Fitted')
ck1=r-1;r+=1
for lab,f,nm in(('Tests that pass',f'=COUNTIF(F{ck0}:F{ckT},"PASS")','np'),('Tests with a gap',f'=COUNTIF(F{ck0}:F{ckT},"GAP*")','ng'),('Identities and fitted totals that hold (not evidence)',f'=COUNTIF(F{ckT+1}:F{ck1},"Holds")','nh'),('Identities and fitted totals that do not hold (an error in the workbook)',f'=COUNTIF(F{ckT+1}:F{ck1},"GAP*")','nx')):put(sh,r,1,lab,bold=True);put(sh,r,2,f,I0,True,name=nm);r+=1
r+=1;sec(sh,r,'Path B: national library (counted apart from the rows above)',8);r+=1;ckB0=r;PSB=lambda c:f'PathB_Stock!${c}${pT}'
chk('Path B: library dwellings against the Census of its own stock years',N['pb_dw'],N['pb_a19'],f'=0.03*C{r}','ACS 2015-2019. Allowed 3%',kind='Test')
chk('Path B: library weather file against the NOAA station, heating degree days 2018',N['pb_wh'],N['pb_nh'],f'=0.02*C{r}','Allowed 2%. Shows DC\'s models run on DC weather',kind='Test')
chk('Path B: library weather file against the NOAA station, cooling degree days 2018',N['pb_wc'],N['pb_nc'],f'=0.02*C{r}','Allowed 2%. The file averages cooler than the station\'s daily high and low',kind='Test')
chk('Path B: segments add to the library\'s published electricity (GWh)','SUMPRODUCT('+PQ('E')+','+PQ('R')+'+'+PQ('S')+'+'+PQ('T')+')/1000000',N['lib_gwh'],f'=0.01*C{r}','Allowed 1%. Vacant homes use one ratio for all segments, so it is not exact',I1,'Test')
chk('Path B: segments add to the library\'s published gas (therms)','SUMPRODUCT('+PQ('E')+','+PQ('U')+'+'+PQ('V')+')',N['lib_th'],f'=0.02*C{r}','Allowed 2%',kind='Test')
row('Path B: EIA customers at least 95% of Census homes (master-metering alarm)','='+PA('D',N['Y']),'='+PA('B',N['Y']),f'=B{r}/C{r}',0.95,f'=IF(D{r}>=E{r},"PASS","GAP "&TEXT(D{r},"0%"))','A gap is the signal to ask how master-metered apartments are filed (PathB_Score, part G). It is expected in DC',(I0,P1))
for lab,k in(('electricity','pb_ek'),('gas','pb_gk')):
  row(f'Path B: factor within limits: {lab}','='+N[k],'='+N['wlo'],'='+N['whi'],None,f'=IF(OR(B{r}<{N["lo"]},B{r}>{N["hi"]}),"GAP outside specification",IF(OR(B{r}<C{r},B{r}>D{r}),"GAP at limit","PASS"))','Same limits as Path A',(I2,I2))
for lab,c in(('RECS South Atlantic, as published',12),('RECS South Atlantic, scaled to EIA',13),('the citywide average',14)):
  row(f'Path B, calibrated, beats {lab} over the six tests','='+N['sc_11'],'='+N[f'sc_{c}'],f'=B{r}-C{r}',0,f'=IF(D{r}<E{r},"PASS","GAP "&TEXT(D{r},"+0%"))','Average size of error (PathB_Score, part D). A pass or a gap of a few points on six tests in one city picks no winner',(P1,P1))
row('Path B, calibrated, beats the RECS DC sample (221 homes) on the five tests it can take','='+N['sf_11'],'='+N['sf_15'],f'=B{r}-C{r}',0,f'=IF(D{r}<E{r},"PASS","GAP "&TEXT(D{r},"+0%"))','Tests a to e. A free sample exists for every state',(P1,P1))
row('Path B, unscaled, beats scaled RECS over the six tests','='+N['sc_10'],'='+N['sc_13'],f'=B{r}-C{r}',0,f'=IF(D{r}<E{r},"PASS","GAP "&TEXT(D{r},"+0%"))','Unscaled library against the best regional rival',(P1,P1))
row('Path B, calibrated, still beats scaled RECS with no weather adjustment (fragility)','='+N['na_9'],'='+N['na_10'],f'=B{r}-C{r}',0,f'=IF(D{r}<E{r},"PASS","GAP "&TEXT(D{r},"+0%"))','PathB_Score, part E. If this differs from the row with the adjustment, the ranking is not firm',(P1,P1))
row('Path B: city electricity, unscaled, within 10% of EIA in every year scored',f"=MAX({A_[('eE',2018)]},{A_[('eE',2022)]},{A_[('eE',2024)]})",0,f'=B{r}-C{r}',0.1,f'=IF(D{r}<=E{r},"PASS","GAP "&TEXT(D{r},"+0%"))','Library use on Census homes, before any fitting. Reads high in all three years',(P1,P1))
row('Path B: scaling to EIA makes the library better over the six tests','='+N['sc_11'],'='+N['sc_10'],f'=B{r}-C{r}',0,f'=IF(D{r}<E{r},"PASS","GAP "&TEXT(D{r},"+0%"))','Calibrated against uncalibrated',(P1,P1))
ckBT=r-1
chk('Path B: calibrated electricity equals the control (GWh)',f"{PSB('AH')}/1000*{N['pb_ecov']}",N['pb_ec'],.001,'Fitted, so it proves nothing',I1,'Fitted');chk('Path B: gas as used, plus apartment gas not placed, equals the control (therms)',f"{PSB('AI')}+{N['pb_gnp']}",N['pb_gc'],1,'',kind='Fitted')
chk('Path B: library months add to the library\'s year (GWh)',f'PathB_Library!$B${pmT}',N['lib_gwh'],.01,'Two separate files of the same release',I1);chk('Path B: segment models add to all models',f'SUM(PathB_Library!$B${pj0}:$B${pj1})',N['pb_n'],0,'')
chk('Path B: smallest segment rests on five or more models',f'MIN(5,MIN(PathB_Library!$C${pj0}:$C${pj1}))','5',0,'Repository rule')
ckB1=r-1;r+=1
for lab,f,nm in(('Path B tests that pass',f'=COUNTIF(F{ckB0}:F{ckBT},"PASS")','npB'),('Path B tests with a gap',f'=COUNTIF(F{ckB0}:F{ckBT},"GAP*")','ngB'),('Path B identities and fitted totals that do not hold (an error in the workbook)',f'=COUNTIF(F{ckBT+1}:F{ckB1},"GAP*")','nxB')):put(sh,r,1,lab,bold=True);put(sh,r,2,f,I0,True,name=nm);r+=1
r+=1;sec(sh,r,'Overlap with workbook S2 (rule and figures identical in both workbooks)',8);r+=1
put(sh,r,1,RULE,wrap=True);S[sh].merge_cells(start_row=r,start_column=1,end_row=r,end_column=8);S[sh].row_dimensions[r].height=80;r+=1
head(sh,r,['Overlap line, common year','Value','Low','High','Unit','','','Basis']);r+=1
for lab,k,u_,a_,b3,no,fm in(('S2, of which billed to residential accounts (counted in S1): electricity','v_fl','GWh','z_resE_lo','z_resE_hi','S1: individually metered flats in 5+ unit buildings, Census count x Schedule R use. Range: 3,500 to 6,000 kWh a flat on S2\'s own count of flats, less MMA',I1),('S2, of which billed to residential accounts (counted in S1): gas','z_resG','million therms','z_resG_lo','z_resG_hi','S2: all apartment gas, by the EIA-176 definitions. Low: what S1 can place in apartments',I1),('Master-metered apartments, Schedule MMA: counted in S2','v_M','GWh',None,None,'Zero in S1; memo count of flats only',I1)):
  put(sh,r,1,lab,wrap=True);put(sh,r,2,'='+N[k],fm);put(sh,r,5,u_);put(sh,r,8,no,wrap=True)
  if a_:put(sh,r,3,'='+N[a_],fm);put(sh,r,4,'='+N[b3],fm)
  r+=1
g_=PatternFill('solid',bgColor='C6EFCE');b_=PatternFill('solid',bgColor='FFC7CE');S[sh].conditional_formatting.add(f'F{ck0}:F{ckB1}',FormulaRule(formula=[f'F{ck0}="PASS"'],fill=g_));S[sh].conditional_formatting.add(f'F{ck0}:F{ckB1}',FormulaRule(formula=[f'LEFT(F{ck0},3)="GAP"'],fill=b_));S[sh].freeze_panes='A5'
# ---------------- Sources
sh='Sources';title(sh,'Sources','"Checked" = verified by this programme\'s independent check. "Unchecked" = opened and read by the builder only, on 28 or 30 December 2026.')
widths(sh,[6,62,14,24,110]);head(sh,4,['ID','Source','Data year','Status','URL or repository path']);r=5
O='https://www2.census.gov/programs-surveys/'
for x in[('C1','Census, housing unit estimates for DC, CO-EST2025-HU-11 (release May 2026)','2020-2025','Unchecked',O+'popest/tables/2020-2025/housing/totals/CO-EST2025-HU-11.xlsx'),
('C2','Census, 2025 ACS 1-year, tables B25002, B25024, B25032, B25040, B25127, state 11','2025','Unchecked',O+'acs/summary_file/2025/table-based-SF/data/1YRData/ (acsdt1y2025-b25024.dat and so on)'),
('C3','Census ACS 5-year DP04 by ward, as served by DC GIS','2020-2024','Atlas input','data/pepco-public/atlas/ward_housing_acs_2020_2024.json'),
('P1','Pepco DC class table: customers and kWh by schedule','2009-2025','Checked to 2022; 2023-25 graded "B, unchecked"','data/pepco-public/atlas/class_table_annual.csv; findings/DB-pepco-rate-cases.md; findings/DB2-rate-case-followup.md'),
('P5','Pepco monthly customers and billed revenue (B08): Schedule R customers, 2025','2025','Graded A in the atlas','data/pepco-public/B/monthly_customers_and_billed_revenue_2025_2026.csv; data/pepco-public/atlas/reconciliation_2025.csv'),
('P2','Pepco PEPCO (E)-5, FC1150: 883 master-metered accounts, dwellings per account','2014-2016','Checked','data/pepco-public/B2/master_metered_accounts_units_and_usage.csv; data/pepco-public/B/apartment_buildings_master_metered.csv'),
('P3','Pepco monthly billing determinants, all-electric schedule','2009-2022','Checked','data/pepco-public/B/monthly_billing_determinants_2009_2023.csv; findings/DB-pepco-rate-cases.md, Check'),
('P4','Pepco supplier-site average home profiles (RDNS, RDSH)','2025','Checked; source reuse terms unread','findings/Q5a-pepco-hourly-class-load.md'),
('E1','EIA-861M, DC residential sales and customers','2018-2025','Checked','https://www.eia.gov/electricity/data/eia861m/xls/sales_revenue.xlsx; synthesis/check-residential-gap.md'),
('E2','EIA, DC residential gas consumption, series N3010DC2 (release 30 Nov 2026)','2018-2025','Checked','https://www.eia.gov/dnav/ng/hist_xls/N3010DC2m.xls; synthesis/review-4.md'),
('E4','EIA, heat content of gas delivered to DC consumers (NGA_EPG0_VGTH_SDC_BTUCF)','2018-2025','Fetched for S2; values read by the S2 check','https://www.eia.gov/dnav/ng/xls/NG_CONS_HEAT_DCU_SDC_A.xls'),
('E5','EIA-176 instructions, "How to Report Type of Consumer"','Form in force','Read by the S2 check','https://www.eia.gov/survey/form/eia_176/instructions.pdf'),
('E3','EIA small-scale solar estimates, DC residential','2018, 2023-2025','Checked; an estimate','https://www.eia.gov/electricity/data/eia861m/archive/xls/small_scale_solar_2025.xlsx; net_metering2025.xlsx in the same folder; synthesis/check-residential-gap.md S6, S7; analysis/S-S1-check/solar_and_regression.py (change of definition, January 2025)'),
('C4','Census, 2015-2019 ACS 5-year, tables B25002 and B25024, DC','2015-2019','Unchecked',O+'acs/summary_file/2019/prototype/5YRData/ (acsdt5y2019-b25024.dat and so on; table B25040 was refused by the server)'),
('C5','Census, housing unit estimates for DC, CO-EST2019-ANNHU-11','2018, 2019','Unchecked. Before the 2020 Census, so probably low',O+'popest/tables/2010-2019/housing/totals/CO-EST2019-ANNHU-11.xlsx'),
('E6','EIA, DC number of residential gas consumers (NA1501_SDC_8)','2018-2025','Unchecked','https://www.eia.gov/dnav/ng/xls/NG_CONS_NUM_DCU_SDC_A.xls'),
('E7','EIA small-scale solar estimates, DC residential','2019-2022','Unchecked; an estimate','https://www.eia.gov/electricity/data/eia861m/archive/xls/ (small_scale_solar_2019.xlsx to 2022)'),
('R1','EIA, Residential Energy Consumption Survey 2020, public microdata v7','2020','Unchecked','https://www.eia.gov/consumption/residential/data/2020/csv/recs2020_public_v7.csv'),
('P6','Pepco FC1149 usage distribution (B01) and monthly billing determinants (B07)','2017-18; 2018, 2022','Checked','data/pepco-public/B/residential_usage_distribution_2018.csv; monthly_billing_determinants_2009_2023.csv; findings/DB-pepco-rate-cases.md, Check'),
('P8','Pepco billing determinants, Schedule R by block of use, 2021-22 (B06)','2022','Read by the independent check','data/pepco-public/B/billing_determinants_blocks_rad_2021_2022.csv'),
('N2','ResStock 2025.1, DC 15-minute state aggregates, DC weather file, technical reference guide','2018 weather','Unchecked','https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/2025/resstock_amy2018_release_1/ (timeseries_aggregates/by_state/upgrade=0/state=DC/; weather/state=DC/G1100010_2018.csv; ResStockTechnicalReferenceGuide_2025_1.pdf)'),
('G1','Washington Gas compliance filing FC1180-2025-G-258, revenue by class','Year to Mar 2024','Filing checked; these rows unchecked','https://edocket.dcpsc.org/apis/api/Filing/download?attachId=233562&guidFileName=bca3a533-1c9d-4ffc-8611-747c9e078799.pdf'),
('N1','ResStock 2025.1, DC baseline, 2018 weather, 1,259 samples','2018 weather','Totals checked; segment means unchecked','https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/2025/resstock_amy2018_release_1/README.md; synthesis/check-residential-gap.md'),
('W1','NOAA daily record, USW00013743','1991-2025','Source checked; degree days unchecked','https://noaa-ghcn-pds.s3.amazonaws.com/csv.gz/by_station/USW00013743.csv.gz; methods/M11'),
('B1','DC building energy benchmarking, layer 45, 2024 reports only (2025 reports are locked for testing)','2024','Unchecked','https://maps2.dcgis.dc.gov/dcgis/rest/services/DCGIS_DATA/Environment_Energy_WebMercator/MapServer/45; findings/Q3.md'),
('S2','Workbook S2, commercial, institutional and multifamily stock','2024','Checked, then revised','models/S2-commercial-institutional-stock.xlsx; analysis/S-combine/from_S2.json'),
('--','Tried and not usable: api.census.gov (now needs a key); www.census.gov QuickFacts (no answer). www2.census.gov works and gives the same data','','','')]:
  for j,v in enumerate(x):put(sh,r,1+j,v,wrap=True)
  r+=1
# ---------------- README
sh='README';title(sh,'S1. Residential building stock and energy use: Washington, DC','Version 1.3, 30 December 2026. Path B corrected after an independent check (models/pathB-check.md, 13 corrections; the response is at its end). These corrections have not themselves been checked. Path A is unchanged from versions 1.1 and 1.2.')
S[sh].column_dimensions['A'].width=34;S[sh].column_dimensions['B'].width=120;r=4
def rd(a,b_=None,h=False):
  global r
  if h:sec(sh,r,a,2)
  else:put(sh,r,1,a,bold=True,wrap=True);put(sh,r,2,b_,wrap=True)
  r+=1
tx=lambda a,f:f'TEXT({a},"{f}")'
rd('The question',h=True);rd('Two paths',f"=\"Path A fits the stock to DC's own utility records. Path B uses only national files that any US community can get. Results now shows path \"&{N['path']}&\". The switch is the first yellow cell on Assumptions.\"");rd('Purpose','How many homes of each kind does DC have, how much electricity and gas is billed to them, and does the stock add up to what the utilities bill?')
rd('Answer now',f"={tx(N['u_dw'],'#,##0')}&\" homes in \"&{N['Y']}&\". Residential accounts bought \"&{tx(N['x6R'],'#,##0')}&\" GWh and used about \"&{tx(N['cS'],'0')}&\" GWh of rooftop solar and \"&{tx(N['cG']+'/1000000','0')}&\" million therms of gas. The \"&{tx(N['u_m'],'#,##0')}&\" homes behind master meters are listed here, but their electricity is counted in S2. The totals match the bills because they are fitted. Library electricity per home is multiplied by \"&{tx(N['tE_'],'0.00')}&IF(AND({N['path']}=\"B\",{N['gsB']}=0),\"; gas in houses is left at library use.\",\" and gas by \"&{tx(N['tG_'],'0.00')}&\".\")")
rd('Checks now',f"=\"Of \"&({N['np']}+{N['ng']})&\" tests that can fail, \"&{N['np']}&\" pass and \"&{N['ng']}&\" show a gap. Another \"&{N['nh']}&\" rows are identities or fitted totals: they hold by design and are not evidence.\"")
rd('Path B, scored in DC',f"=\"Scaled to utility sales, ResStock missed six DC tests by \"&{tx(N['sc_11'],'0%')}&\" on average, against \"&{tx(N['sc_10'],'0%')}&\" unscaled and \"&{tx(N['sc_13'],'0%')}&\" for a scaled regional survey average, so the tests show no clear winner. One citywide average misses by \"&{tx(N['sc_14'],'0%')}&\". On the five tests it can take, the free 221-home DC survey sample misses by \"&{tx(N['sf_15'],'0%')}&\", scaled ResStock by \"&{tx(N['sf_11'],'0%')}&\". Test (c) rests on two placeholders and is a definition mismatch, not a library error.\"")
rd('Path B: what it is good for','A starting stock where nothing is measured: homes by type, age and fuel from the Census, with an electricity figure for each. The structure of segments. A first split into heating, cooling and other uses, which no DC data tests: flagged U.')
rd('Path B: what it is not good for','Gas in apartment buildings: do not use. Gas elsewhere: order of magnitude only. Use per house: untested. Sizing equipment, savings from an upgrade, or any claim of accuracy in another city.')
rd('Path B: error to attach elsewhere',f"=\"City electricity, unscaled: divide and multiply by \"&{tx(N['bd_city'],'0.00')}&\". Per flat: \"&{tx(N['bd_flat'],'0.00')}&\". Per house: \"&{tx(N['bd_house'],'0.00')}&\", untested. One rule sets them all (PathB_Bands). They come from one city (Washington, DC); not validated elsewhere. In the one city where we could check, this method missed by up to the amount shown, and we have widened that by half again.\"")
rd('To validate elsewhere','UNVERIFIED LEADS from the independent check, which could not open the data sites: confirm the fields first. New York City: monthly utility use by ZIP code for 2016 to 2021 (Utility Energy Registry), which could test houses, and Local Law 84 records for apartment buildings over 25,000 sq ft. Seattle: records for 2015 to 2024 over 20,000 sq ft and one city-owned utility; its territory is larger than the city. Los Angeles: EBEWE records over 20,000 sq ft and one city-owned utility, whose figures were not confirmed. Links: models/pathB-check.md.')
rd('How to use',h=True);rd('1. Change','Yellow cells on Assumptions and Combine only. The calibration year, weather year, solar, electric-heat share, vacancy and method switches all flow through.');rd('2. Look','Checks first, then Results. If a test says GAP, read its meaning before quoting anything.');rd('3. Follow a number','Inputs > Rake > Units > Use_per_Home > Stock_Before > Weather and Calibration > Stock_Energy > Results. Heat_Cases repeats the raking for four electric-heat shares. Combine adds S2. Path B: PathB_Library > PathB_Stock > PathB_Score.')
rd('What it can and cannot claim',h=True);rd('Can','City totals by fuel (fitted to bills). Counts of homes by type, age and fuel (survey, with margins). Planning-level electricity per home by kind of home.')
rd('Cannot','Prove use by end use, segment or ward: no meter data tests them. Give gas per flat in large buildings: do not size heat pumps from it. Say who saves from an upgrade. Give any hourly or peak figure. Support a filing.')
rd('Flags: Path B','C only where it is scored here, in DC. U in any other community: set the "scored" switch on Assumptions to 0 and every flag turns U.');rd('Flags','M measured or surveyed; C calibrated to a measured total; U unvalidated or assumed; J judgment. Low and high on segments are library sampling error only.')
rd('Smallest cells','Each segment rests on 10 or more occupied library samples, except "Other/none" fuel (5 or more). Library samples are simulated homes. Rake and Heat_Cases hold finer working rows: do not quote them.')
rd('Known weak points',h=True)
rd('Apartment gas',f"=\"Apartment buildings burn about \"&{tx(N['f_t']+'/1000000','0')}&\" million therms on this method, perhaps more. We do not know how many flats that serves: residents of centrally heated buildings may not report gas. At the use seen in benchmarked apartments (about \"&{tx(N['f_b'],'0')}&\" therms a flat), the flats that report gas heat explain \"&{tx(N['f_a']+'/1000000','0')}&\" million; the other \"&{tx(N['f_u']+'/1000000','0')}&\" is shown as a separate block. Do not size heat pumps from the per-flat figure.\"")
rd('Electric-heat share',f"=\"The survey says \"&{tx(N['el'],'0%')}&\" of homes heat with electricity; other sources say 28% to 44%. The electricity factor moves from \"&{tx(N['hcE0'],'0.00')}&\" to \"&{tx(N['hcE3'],'0.00')}&\" across that range, and the gas factor from \"&{tx(N['hcG0'],'0.00')}&\" to \"&{tx(N['hcG3'],'0.00')}&\" (Results, part I).\"")
rd('Home count',f"=\"Pepco billed \"&{tx(N['u_b'],'#,##0')}&\" homes against \"&{tx(N['u_dw'],'#,##0')}&\" in the Census estimate, a difference of \"&{tx('ABS('+N['u_b']+'/'+N['u_dw']+'-1)','0.0%')}&\". That is within the error of both sources.\"")
rd('Electric heat per home','Two tests point in opposite directions. Supplier-site averages say the library overstates what electric heat adds to a home (Heat_Split). Monthly bills say the calibrated model holds slightly too little heating: method 2 on Assumptions raises it. Neither settles it.')
rd('Solar','EIA\'s residential series takes in community solar from January 2025. This workbook counts on-site solar only: all of the series in 2023, 98% in 2024, 74% in 2025. The figures are estimates near an upper bound.')
rd('Overlap with workbook S2',h=True);rd('Rule',RULE);S[sh].row_dimensions[r-1].height=100
rd('The overlap lines',f"=\"In \"&{N['v_y']}&\", S2 whole-building energy billed to residential accounts and counted here: \"&{tx(N['v_fl'],'#,##0')}&\" GWh (\"&{tx(N['z_resE_lo'],'#,##0')}&\" to \"&{tx(N['z_resE_hi'],'#,##0')}&\") and \"&{tx(N['z_resG'],'0.0')}&\" million therms (\"&{tx(N['z_resG_lo'],'0.0')}&\" to \"&{tx(N['z_resG_hi'],'0.0')}&\"). Master-metered sales counted in S2: \"&{tx(N['v_M'],'#,##0')}&\" GWh.\"")
rd('Adding S1 and S2',f"=\"Use the Combine sheet, which puts both on \"&{N['v_y']}&\". Electricity closes by construction. Without S2's factor the gap is \"&{tx(N['tap'],'+0.0%;-0.0%')}&\"; with S2's own estimate of in-flat use it is \"&{tx(N['tbp'],'+0.0%;-0.0%')}&\". Gas is \"&{tx('-'+N['w8g'],'0')}&\" million therms (\"&{tx('-'+N['w9g'],'0%')}&\") short of billed sales.\"")
rd('Needs data',h=True);rd('Placeholders in use','Share of homes heated by electricity; heat pump share of electric heat; master-metering by age, building size and heating fuel; on-site share of solar; use and mix of vacant homes; flats served by central gas plants. All on Assumptions, all J.')
rd('Would settle the most','From Pepco: accounts by premise type, and accounts at vacant homes. From Washington Gas: customers and therms by class for 2025, how it files mixed-use buildings with EIA, and flats served per group-metered account. From DC: district heat to homes (none found; any falls under "Other/none").')
rd('Reuse terms','Two supplier-site averages on Inputs, block L, are labelled "source reuse terms unread".')
rd('Using this for another community',h=True);rd('Start with Path B','Set the path to B. Then replace the blocks below, in this order. Blocks marked DC ONLY and the PathB_Score sheet can be left out. Set the scored switch to 0: everything Path B gives is then flagged U, with the bands on PathB_Bands.')
rd('1. Homes','Census American Community Survey tables B25002, B25024, B25032, B25040 and B25127 (Inputs C to E), and Census housing unit estimates by county (Inputs B). Use the 5-year tables below about 65,000 people.')
rd('2. Use per home','ResStock 2025.1, "metadata and annual results" for the state, on the OEDI data lake, cut to the county or PUMA in the in.county and in.puma columns (Inputs F and G, PathB_Library). Merge segments with fewer than five models. State extracts of the 15-minute files give the months.')
rd('3. Electricity sales and customers','EIA-861, "Sales to Ultimate Customers", residential, by utility and state (Inputs B). If the utility serves more than your community, ask it for the community total: do not scale by population without saying so.')
rd('4. Gas sales and customers','EIA-176 by company, or the state residential series and customer count (Inputs B, PathB_Library C). Add propane and oil from RECS if they matter. Do not apply the residential gas factor to houses where gas customers are well below the number of gas-heated homes. Show the shortfall as apartment gas not placed.')
rd('5. Solar','EIA-861M small-scale solar and net metering by state (PathB_Library C). Outside DC, share it to the community by the utility\'s net-metering count.')
rd('6. Weather','NOAA daily record for the nearest airport (Inputs J). Check it against the weather file ResStock used for your county: PathB_Library A shows how.')
rd('7. Rival','RECS 2020 microdata, your census division; every state also has its own sample (PathB_Library F). In DC the regional average was level with Path B, and the 221-home DC sample did better on the five tests it can take. Run your state\'s sample beside Path B and quote both.')
rd('8. Master meters',f"=\"Divide EIA customers by Census homes. DC gives \"&{tx(PA('D',N['Y'])+'/'+PA('B',N['Y']),'0%')}&\": the alarm that led to its master-metered flats. A user who divided sales by customers would set use per home \"&{tx(N['mw18'],'0%')}&\" too high (2018). The rule is on PathB_Score, part G.\"")
rd('Path A: what must change','The Community block holds labels only and drives nothing. Replace every data block on Inputs and rerun the scripts. The 41 segments and eight wards are fixed in the scripts. prep_inputs.py has DC filters written in: the ResStock DC extract; State = DC in the EIA sales and solar files; the DC gas and heat-content series; Census state record 11; District of Columbia in the housing estimates; Pepco schedules R and MMA, the list of all schedules, and the all-electric schedule; the Reagan National weather file; the ward file. The Washington Gas rows and supplier-site averages are typed in build_workbook.py.')
rd('Path A: home counts','Census ACS tables B25002, B25024, B25032, B25040, B25127 and county housing estimates.');rd('Path A: use per home','ResStock, same release, filtered to the state or county.');rd('Path A: electricity control','EIA-861 by utility, or utility rate-case class tables. Ask how master-metered apartments are counted.');rd('Path A: gas control','EIA-176 by company or the state series; utility rate cases for classes.');rd('Path A: solar and weather','As Path B. Check what the EIA solar series includes in each year.')
rd('Rebuild','Run analysis/S-combine/rebuild.sh, which builds both workbooks in order and exchanges their class totals. Scripts: analysis/S-S1/prep_inputs.py, prep_pathB.py, build_workbook.py, verify_workbook.py.')
for n,s in S.items():
  s.sheet_view.showGridLines=False
  s.sheet_properties.tabColor={'README':'1F3864','Inputs':'5B9BD5','Assumptions':'FFC000','Checks':'70AD47','Results':'1F3864','Combine':'70AD47','PathB_Library':'7030A0','PathB_Stock':'7030A0','PathB_Score':'7030A0','PathB_Bands':'7030A0'}.get(n,'A5A5A5')
  s.page_setup.orientation='landscape';s.page_setup.fitToWidth=1;s.page_setup.fitToHeight=0;s.sheet_properties.pageSetUpPr.fitToPage=True
json.dump({k:v for k,v in N.items()},open(OUT+'.names.json','w'))
wb.save(OUT);print('saved',NS,'segments')
