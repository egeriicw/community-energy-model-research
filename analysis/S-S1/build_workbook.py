"""S1 step 2: build models/S1-residential-stock.xlsx with live formulas. Usage: python3 -I build_workbook.py inputs.json out.xlsx
Then recalculate with LibreOffice and run verify_workbook.py."""
import sys,json
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill,Alignment,Border,Side
from openpyxl.utils import get_column_letter as L
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import FormulaRule
D=json.load(open(sys.argv[1]));wb=Workbook();wb.remove(wb.active)
S={n:wb.create_sheet(n) for n in('README','Inputs','Assumptions','Rake','Units','Use_per_Home','Stock_Before','Weather','Stock_Energy','Heat_Split','Calibration','Checks','Results','Sources')}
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
A=D['acs'];Y=range(2018,2026)
# ---------------- Inputs
sh='Inputs';title(sh,'Inputs: source data','Blue = typed or extracted from a source. To move to another community, replace the Community block and every block below it. IDs refer to the Sources sheet.')
widths(sh,[38,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15])
r=4;sec(sh,r,'A. Community block (everything specific to Washington, DC starts here)');r+=1
for k,v in(('Community','Washington, DC'),('Electric utility (residential classes used)','Pepco DC: Schedule R (individually metered, includes all-electric and discount) and Schedule MMA (master-metered apartments, counted per dwelling)'),('Gas utility','Washington Gas'),('Weather station','NOAA USW00013743, Reagan National'),('Housing survey geography','Census state 11, county 11001'),('Sub-areas','8 wards (2022 boundaries)')):
  put(sh,r,1,k);put(sh,r,2,v,inp=True,name='comm' if k=='Community' else None);r+=1
r+=1;sec(sh,r,'B. Annual control data, 2018-2025',14);r+=1
head(sh,r,['Year','Dwellings, 1 July (units) [C1]','Schedule R sold (kWh) [P1]','Schedule R customers (average) [P1]','Schedule MMA sold (kWh) [P1]','Schedule MMA dwellings (average) [P1]','EIA residential sales (GWh) [E1]','EIA residential customers (average) [E1]','EIA residential gas (MMcf) [E2]','EIA small-scale residential solar (GWh) [E3]','Provenance']);r+=1;a0=r
for y in Y:
  put(sh,r,1,y);c=D['class'];p=D['pep'].get(str(y))
  row=[p,c[f'R|{y}|kwh'],c[f'R|{y}|customers_average'],c[f'MMA|{y}|kwh'],c[f'MMA|{y}|customers_average'],D['eia'][str(y)][0],D['eia'][str(y)][1],D['gas'][str(y)],D['solar'].get(str(y))]
  for i,v in enumerate(row):put(sh,r,2+i,v if v is not None else 'n/a',I0 if i not in(5,8) else I1,inp=True)
  put(sh,r,11,'M' if y<2023 else 'M; R and MMA graded "B, unchecked" in the atlas (30 kWh per bill added back)');r+=1
a1=r-1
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
  put(sh,r,1,lab);put(sh,r,2,bl,I0,inp=True);put(sh,r,3,th,I0,inp=True,name=nm);put(sh,r,4,f'=B{r}/12',I0,name=nm+'_n');put(sh,r,5,'M (filed, weather-adjusted by the company); not checked by a second reader');r+=1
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
put(sh,r,1,'No electric space heating (code RDNS)');put(sh,r,2,6649,I0,inp=True,name='rdns');put(sh,r,3,'M; code meaning inferred. Reuse terms unread: do not republish');r+=1
put(sh,r,1,'Electric space heating (code RDSH)');put(sh,r,2,7541,I0,inp=True,name='rdsh');put(sh,r,3,'M; same caution');r+=1
r+=1;sec(sh,r,'M. Housing by ward, ACS 5-year 2020-2024, table DP04 [C3]',18);r+=1
head(sh,r,['Ward','Dwellings','Occupied','Vacant','1 detached','1 attached','2 units','3-4 units','5-9 units','10-19 units','20+ units','Mobile','Boat, RV','Gas-heated households','Electric-heated households','Provenance']);r+=1;w0=r
for k in sorted(D['ward']):
  put(sh,r,1,k)
  for j,v in enumerate(D['ward'][k]):put(sh,r,2+j,v,I0,inp=True)
  put(sh,r,16,'M (survey)');r+=1
w1=r-1
r+=1;sec(sh,r,'N. Overlap with workbook S2: apartment buildings in DC benchmarking, 2024 reports [B1]',14);r+=1
for lab,v,nm in(('Multifamily buildings reporting (0.5-40 kWh per sq ft kept)',D['bench'][0],'b_n'),('Whole-building grid electricity (kWh)',D['bench'][1],'b_kwh'),('Whole-building gas (therms)',D['bench'][2],'b_th'),('Floor area (sq ft)',D['bench'][3],'b_sf')):
  put(sh,r,1,lab);put(sh,r,2,v,I0,inp=True,name=nm);put(sh,r,3,'M (self-reported), light screen only; S2 owns the final figure');r+=1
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
asec('Year and count')
asm('Y','Calibration year',2025,'year',2023,2025,'2023, 2024 or 2025. Sales, gas, solar, weather and dwelling count all follow. Type, age and fuel shares stay at 2025.','0','2023,2024,2025')
asm('cnt','Dwelling count: 1 = Census, 2 = billed homes (Schedule R customers + MMA dwellings)',1,'switch',1,2,'Census says 371,606 for July 2025; Pepco billed 376,127. The 4,521 difference is unexplained (see Units).','0','1,2')
asec('Splits the survey does not give')
asm('hp','Share of electric-heated homes that use a heat pump',0.41,'share',0.30,0.55,'ResStock DC: 41% (225 of 549 samples). The Census asks fuel, not equipment. No measured DC figure.','0%')
asm('mel','Share of master-metered dwellings whose residents report electric heat',0.25,'share',0.10,0.40,'Only 692 of 55,512 dwellings (2015) are on the all-electric MMA rate. But residents of centrally served buildings may report electricity, and the survey finds too few gas-heated flats in large old buildings to hold every master-metered home unless some do. Watch the capacity check if you change this.','0%')
asm('gar','Share of dwellings on accounts of 50+ that sit in smaller buildings (garden apartments)',0.30,'share',0.10,0.50,'One account may cover several buildings. No DC count was found.','0%')
for nm,v,val in zip(('mv1','mv2','mv3','mv4'),V,(1,1,.5,.1)):asm(nm,f'Chance of being master-metered, built {v} (relative weight)',val,'weight',0,1,'Older buildings are more often master-metered. No DC table by age was found.','0.00')
asec('Solar')
asm('sol','Add on-site solar back to billed sales before calibrating: 1 = yes, 0 = no',1,'switch',0,1,'Billed sales are net of rooftop solar; the library is not. Off reproduces "sales as recorded".','0','0,1')
asm('ons','Share of EIA residential solar that is on site',0.74,'share',0.5,1,'74% of 2025 net-metered capacity is on site; the rest is virtual (community). Applied to all years.','0%')
asec('Weather')
asm('hb','Heating degree-day base',60,'F',55,65,'60 F for electricity follows the residential check. Choose 55, 60, 62 or 65.','0','55,60,62,65')
asm('cb','Cooling degree-day base',65,'F',65,70,'Choose 65 or 70.','0','65,70')
asm('sh','Heating slope: % change in heating per 1% change in degree days',1,'ratio',0.8,1.2,'1.0 means proportional. Heat pumps may exceed 1 in cold years.','0.00')
asm('sc','Cooling slope: % change in cooling per 1% change in degree days',1,'ratio',0.7,1.2,'1.0 means proportional. Humidity is ignored.','0.00')
asm('tw','Weather year to report',"Normal 1991-2020",'year',2018,'Normal','"Normal 1991-2020", "Recent 2011-2025", or any year 1991-2025.',None,'Normal 1991-2020,Recent 2011-2025,2018,2023,2024,2025')
asec('Calibration')
asm('mode','Method: 1 = one factor per rate class and fuel; 2 = separate heating, cooling and base factors, then the class factor',1,'switch',1,2,'2 uses a regression of 36 monthly bills on degree days (Calibration, part C). It moves energy between end uses, not the total.','0','1,2')
asm('gm','Gas factors: 1 = one factor, 2 = separate factors for 1-4 unit and 5+ unit buildings',2,'switch',1,2,'Washington Gas bills group-metered apartments separately (28% of the two). Benchmarked apartment buildings report almost the same gas. One factor would push that gas into houses.','0','1,2')
asm('gs','Share of residential-class gas used in 5+ unit buildings',0.01,'share',0,0.15,'0.8% is the filed individually metered apartment class. Some flats with their own furnace are in the heating class too; raising this widens the gap between the two factors.','0%')
asm('lo','Lower limit before a factor is marked "at limit"',0.8,'ratio',0.5,0.9,'Set by the brief.','0.00')
asm('hi','Upper limit before a factor is marked "at limit"',1.25,'ratio',1.1,2,'Set by the brief.','0.00')
asm('btu','Heat content of gas',1037,'Btu per cu ft',1030,1045,'EIA convention used in the earlier checks (1,037).',I0)
asm('tol','Largest acceptable gap between dwellings and billed homes',0.05,'share',0.02,0.11,'Specification 5.1 test.','0%')
S[sh].freeze_panes='A5'
AY=lambda c:ann(c).replace('{Y}',N['Y'])
# ---------------- Rake
sh='Rake';title(sh,'Rake: fit library samples to Census totals (working sheet, do not quote single rows)','Each row starts as a library sample count and is scaled in turn to dwellings by size and age, by heating fuel, and by building type. Ten rounds. Flag: C (fitted to survey margins).')
r=4;head(sh,r,['Target: building type','Code','All dwellings (survey)','Occupied (survey)','Occupancy rate','Target dwellings (model year)']);r+=1;t0=r
for t in T:
  put(sh,r,1,TL[t]);put(sh,r,2,t)
  put(sh,r,3,f"=SUMIFS({rng('Inputs',2,c0,c1)},{rng('Inputs',7,c0,c1)},B{r})",I0);put(sh,r,4,f"=SUMIFS({rng('Inputs',6,c0,c1)},{rng('Inputs',7,c0,c1)},B{r})",I0);put(sh,r,5,f'=D{r}/C{r}',P1,name='occ_'+t);r+=1
t1=r-1
put(sh,r,1,'Total',bold=True);put(sh,r,3,f'=SUM(C{t0}:C{t1})',I0,True);put(sh,r,4,f'=SUM(D{t0}:D{t1})',I0,True);put(sh,r,5,f'=D{r}/C{r}',P1,True)
put(sh,r,6,f"=IF({N['cnt']}=1,{AY(2)},{AY(4)}+{AY(6)})",I0,True,name='dw');tt=r
for i in range(t0,t1+1):put(sh,i,6,f'=$F${tt}*C{i}/$C${tt}',I0)
r+=2;head(sh,r,['Target: size by age (dwellings)','Size']+V+['Total']);r+=1;j0=r
for j,g in enumerate(G):
  put(sh,r,1,g+' unit building' if j else g);put(sh,r,2,g);col=2+j
  tot='+'.join(f'$F${t0+i}' for i,t in enumerate(T) if TG[t]==g)
  for k,v in enumerate(V):put(sh,r,3+k,f"=({tot})*SUMIFS({rng('Inputs',col,v0,v1)},{rng('Inputs',6,v0,v1)},{L(3+k)}${j0-1})/SUM({rng('Inputs',col,v0,v1)})",I0)
  put(sh,r,7,f'=SUM(C{r}:F{r})',I0);r+=1
r+=1;head(sh,r,['Target: heating fuel','Code','Target dwellings','Share']);r+=1;u0=r;tf=f"SUM({rng('Inputs',2,f0,f1)})";sf=lambda x:f"SUMIFS({rng('Inputs',2,f0,f1)},{rng('Inputs',4,f0,f1)},\"{x}\")"
for f in F:
  put(sh,r,1,f);put(sh,r,2,f);put(sh,r,4,{'Gas':f"={sf('Gas')}/{tf}",'Resistance':f"={sf('Electric')}/{tf}*(1-{N['hp']})",'Heat pump':f"={sf('Electric')}/{tf}*{N['hp']}",'Other/none':f"={sf('Other/none')}/{tf}"}[f],P1);put(sh,r,3,f'=$F${tt}*D{r}',I0);r+=1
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
put(sh,r,1,'Billed homes grew faster than dwellings. In 2025 they pass the Census count, so some accounts are not dwellings, or the Census count is low.');r+=2
head(sh,r,['Balance for the calibration year','Units','How']);r+=1
def bal(lab,f,how,nm,fmt=I0):
  global r
  put(sh,r,1,lab,wrap=True);put(sh,r,2,f,fmt,name=nm);put(sh,r,3,how);r+=1
bal('Dwellings used in the model','='+N['dw'],'Assumptions: count switch','u_dw')
bal('Occupied',f"=SUMPRODUCT(Rake!$F${t0}:$F${t1},Rake!$E${t0}:$E${t1})",'survey occupancy by type','u_occ')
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
  put(sh,rr,5,'='+'+'.join(f'Rake!{L(RC)}{c}' for c in cells),I0)
  put(sh,rr,6,'='+'+'.join(f"Rake!{L(RC)}{GRID[(t,v,f)]}*{N['occ_'+t]}" for t in ts for v in vs),I0)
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
for lab,nm,yy,bk in(('Library weather, 2018','18','2018','c'),('Calibration year, billing lag','cy',N['Y'],'b'),('Year to report','tw',f"IF(ISNUMBER(MATCH({N['tw']},{yr},0)),{N['tw']},VALUE({N['tw']}))",'c')):
  R_,Yc=(cal,yr) if bk=='c' else(bil,yb)
  put(sh,r,1,lab)
  for c,k,x in((2,'h',hc),(3,'c',cc)):put(sh,r,c,f"=INDEX({R_},MATCH({yy},{Yc},0),{x})",I0,name=f'dd{k}{nm}')
  put(sh,r,4,'calendar year' if bk=='c' else 'half this month, half last month');r+=1
r+=1;head(sh,r,['Multiplier','Heating','Cooling','How']);r+=1
put(sh,r,1,'Library 2018 to calibration year')
for c,k,s in((2,'h','sh'),(3,'c','sc')):put(sh,r,c,f"=1+{N[s]}*({N['dd'+k+'cy']}/{N['dd'+k+'18']}-1)",R3,name='wc'+k)
r+=1;put(sh,r,1,'Calibration year to year to report')
for c,k,s in((2,'h','sh'),(3,'c','sc')):put(sh,r,c,f"=1+{N[s]}*({N['dd'+k+'tw']}/{N['dd'+k+'cy']}-1)",R3,name='wt'+k)
put(sh,r,4,'used below');r+=2;WR=r
# ---------------- Stock sheets
EU=['Heating','Cooling','Water heating','Other'];GU=['Gas heating','Gas water heating','Gas other']
def stock(shn,ttl,sub):
  title(shn,ttl,sub);widths(shn,[10,28,12,13]+[13]*18)
  head(shn,4,['Segment','Building type','Year built','Heating fuel']+[f'Individually metered: {x} (MWh)' for x in EU]+[f'Master-metered: {x} (MWh)' for x in EU]+['Electricity total (MWh)']+[f'{x} (therms)' for x in GU]+['Gas total (therms)','Oil and propane (therms)'])
  for i,g in enumerate(SEG):
    for j,v in enumerate((g[0],g[4],g[5],g[3])):put(shn,5+i,1+j,v)
    rr=5+i;put(shn,rr,13,f'=SUM(E{rr}:L{rr})',I0);put(shn,rr,17,f'=SUM(N{rr}:P{rr})',I0)
  rr=5+NS;put(shn,rr,1,'Total',bold=True)
  for c in range(5,19):put(shn,rr,c,f'=SUM({L(c)}5:{L(c)}{4+NS})',I0,True,TF)
  S[shn].freeze_panes='E5'
b0,b1,bT=5,4+NS,5+NS
stock('Stock_Before','Stock energy before calibration: dwellings x library use, 2018 weather','Consumption, including any used from rooftop solar. U throughout.')
VR=['vr_e_heat','vr_e_cool','vr_e_wh','vr_e_oth']
for i in range(NS):
  rr=5+i;u=n0+i;p=p0+i
  eq=lambda cu,vr:f"Units!{cu}{u}*(Units!F{u}+Units!G{u}*{N[vr]})/Units!E{u}"
  for j in range(4):
    put('Stock_Before',rr,5+j,f"={eq('H',VR[j])}*Use_per_Home!{L(5+j)}{p}/1000",I0);put('Stock_Before',rr,9+j,f"={eq('I',VR[j])}*Use_per_Home!{L(5+j)}{p}/1000",I0)
  for j,vr in enumerate(('vr_g_heat','vr_g_wh','vr_g_oth')):put('Stock_Before',rr,14+j,f"={eq('E',vr)}*Use_per_Home!{L(10+j)}{p}",I0)
  put('Stock_Before',rr,18,f"={eq('E','vr_o_tot')}*Use_per_Home!N{p}",I0)
# ---------------- Calibration
sh='Calibration';title(sh,'Calibration: scale the stock to what was billed','A fitted total is bookkeeping, not proof. One stock total is tied to one bill total; the split below it is not confirmed.')
widths(sh,[56,17,17,17,17,17,17,40]);r=4;sec(sh,r,'A. Control totals, calibration year');r+=1
head(sh,r,['Control total','Value','Unit','Flag','Source']);r+=1
def ct(lab,f,u,fl,src,nm,fmt=I1):
  global r
  put(sh,r,1,lab,wrap=True);put(sh,r,2,f,fmt,name=nm);put(sh,r,3,u);put(sh,r,4,fl);put(sh,r,5,src);r+=1
ct('Schedule R billed',f'={AY(3)}/1000000','GWh','M','P1','cR')
ct('Schedule MMA billed',f'={AY(5)}/1000000','GWh','M','P1','cM')
ct('Residential billed, both',f"={N['cR']}+{N['cM']}",'GWh','M','sum','cE')
ct('On-site solar used behind the meter (all put on Schedule R)',f"={N['sol']}*{N['ons']}*{AY(10)}",'GWh','U','E3 x assumption','cS')
ct('Schedule R consumption = billed + solar',f"={N['cR']}+{N['cS']}",'GWh','C','','cRg')
ct('Cross-check: EIA residential sales',f'={AY(7)}','GWh','M','E1','cEIA')
ct('All Pepco DC billed sales, 2025 (context, not a target here)',10213.4,'GWh','M; "B, unchecked"','data/pepco-public/atlas/reconciliation_2025.csv','cT')
S[sh].cell(r-1,2).font=Font(name='Calibri',size=10,color='0000FF')
ct('Residential share of all billed sales, 2025',f"=(Inputs!$C${a1}+Inputs!$E${a1})/1000000/{N['cT']}",'share','C','','cSh',P1)
ct('Residential gas, including group-metered apartments',f"={AY(9)}*{N['btu']}*10",'therms','M','E2; boundary inferred, see part E','cG',I0)
r+=1;sec(sh,r,'B. Factors by rate class and fuel');r+=1
head(sh,r,['Step','Schedule R (GWh)','Schedule MMA (GWh)','Electricity (GWh)','Gas, all (therms)','Gas, 1-4 unit buildings (therms)','Gas, 5+ unit buildings (therms)','Note']);r+=1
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
  put(sh,a,6,f"=Inputs!D{b_}+{N['sol']}*{N['ons']}*Inputs!E{b_}",I1);put(sh,a,7,f"=Inputs!F{b_}*{N['btu']}*10",I0)
wk=lambda a:f"=({q(a)}*{N['wch']}*{N['kh']}+{q(a+1)}*{N['wcc']}*{N['kc']}+({q(a+2)}+{q(a+3)})*{N['kb']})/1000"
line('After component factors',wk(5),wk(9),f"={q(14)}*{N['wch']}*{N['gh']}+({q(15)}+{q(16)})*{N['gb']}",'x2','Equals the line above when the method switch is 1')
two('x2',gx(1))
line('Control total',f"={N['cRg']}",f"={N['cM']}",f"={N['cG']}",'x3','Schedule R includes on-site solar. Gas is split by Washington Gas class shares (part E)')
two('x3',f"=IF({N['gm']}=2,{N['cG']}*(WSH+(1-WSH)*{N['gs']}),{N['x3G']}*{N['x2G5']}/{N['x2G']})")
line('Factor applied on top of any component factors',f"={N['x3R']}/{N['x2R']}",f"={N['x3M']}/{N['x2M']}",f"={N['x3G']}/{N['x2G']}",'k','C. Used in Stock_Energy',R3,R3,f"={N['x3E']}/{N['x2E']}")
two('k',f"={N['x3G5']}/{N['x2G5']}",f"={N['x3G1']}/{N['x2G1']}",R3)
line('TOTAL FACTOR, library to calibrated',f"={N['x3R']}/{N['x1R']}",f"={N['x3M']}/{N['x1M']}",f"={N['x3G']}/{N['x1G']}",'t','C. Read this one. Same under either method',R3,R3,f"={N['x3E']}/{N['x1E']}")
two('t',f"={N['x3G5']}/{N['x1G5']}",f"={N['x3G1']}/{N['x1G1']}",R3)
for c in(1,2,3,4,5,6,7):S[sh].cell(r-1,c).font=Font(name='Calibri',size=11,bold=True)
fl=lambda a:f'=IF(OR({N[a]}<{N["lo"]},{N[a]}>{N["hi"]}),"at limit","within limits")'
N['tE_'],N['tG_']=N['tE'],N['tG']
line('Flag',fl('tR'),fl('tM'),fl('tG'),'fl','Outside 0.80-1.25 is "at limit"',None,None,fl('tE'))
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
br('Same, after adding on-site solar',f"=({N['cE']}+{N['cS']})/({N['lib_gwh']}*{libw}*{N['u_dw']}/{N['lib_dw']})",'Earlier check: 0.80 to 0.83','br3')
br('Same, after re-mixing homes to the 2025 survey = the model factor',f"={N['kE'] if False else N['x3E']+'/'+N['x1E']}",'More new, small, electric apartments than the library holds','br4')
br('Gas: sales / library gas, own homes, calibration-year weather',f"={N['cG']}/({N['lib_th']}*{N['x1G']}/{N['x0G']})",'Earlier check: 1.41 on 2018 sales')
br('Gas: same, after raising the home count',f"={N['cG']}/({N['lib_th']}*{N['x1G']}/{N['x0G']}*{N['u_dw']}/{N['lib_dw']})",'Earlier check: about 1.15, if gas homes grew like all homes')
br('Gas: same, after re-mixing homes to the 2025 survey = the model factor',f"={N['x3G']}/{N['x1G']}",'Fewer homes report gas heat (45%) than the library holds (54%), so each must use more')
assert r<PC,r
r=ce+2;sec(sh,r,'E. Gas boundary: does the EIA residential figure include group-metered apartments?');r+=1
head(sh,r,['Item','Therms','','','','','','Reading']);r+=1
def ge(lab,f,note,nm,fmt=I0):
  global r
  put(sh,r,1,lab,wrap=True);put(sh,r,2,f,fmt,name=nm);put(sh,r,8,note,wrap=True);r+=1
ge('Washington Gas residential classes, normal weather',f"={N['wg_h']}+{N['wg_i']}+{N['wg_o']}",'M; year to March 2024','wr')
ge('Washington Gas group-metered apartments, normal weather',f"={N['wg_a']}+{N['wg_b']}+{N['wg_c']}",'M; heat and hot water billed to the building','wa')
ge('Both together',f"={N['wr']}+{N['wa']}",'','wb')
ge('EIA residential gas, 2023 and 2024 average',f"=AVERAGE(Inputs!$I${a0+5}:$I${a0+6})*{N['btu']}*10",'Two mild years. It exceeds the residential classes alone, so EIA appears to include group-metered apartments (inference)','we')
ge('Group-metered share of the two',f"={N['wa']}/{N['wb']}",'Applied to the control total for the S2 overlap','ws',P1)
ge('Benchmarked apartment buildings, whole-building gas, 2024','='+N['b_th'],'M, light screen. Close to the group-metered class: independent support for putting this gas in 5+ unit buildings','wbm')
ge('Model: gas-heated dwellings in 1-4 unit buildings (units, not therms)',f"=SUMIFS({U(5)},{U(4)},\"Gas\")-SUMIFS({U(5)},{U(4)},\"Gas\",{U(2)},\"{TL['MF5-49']}\")-SUMIFS({U(5)},{U(4)},\"Gas\",{U(2)},\"{TL['MF50+']}\")",'C','wh1')
ge('Washington Gas residential heating accounts (units, not therms)',f"={N['wg_h_n']}",'M. The excess over the line above suggests some flats in larger buildings are in the residential heating class (see the 1% assumption)','wh2')
for row in S[sh].iter_rows():
  for x in row:
    if isinstance(x.value,str) and 'WSH' in x.value:x.value=x.value.replace('WSH',N['ws'])
S[sh].freeze_panes='A4'
# ---------------- Stock energy
stock('Stock_Energy','Stock energy after calibration, calibration year','Consumption, including on-site solar. Total C (fitted to bills); segment and end-use split U. Oil and propane are not calibrated: U.')
for i in range(NS):
  rr=5+i
  for a,k in((5,'kR'),(9,'kM')):
    for j,s in enumerate((f"*{N['wch']}*{N['kh']}",f"*{N['wcc']}*{N['kc']}",f"*{N['kb']}",f"*{N['kb']}")):put('Stock_Energy',rr,a+j,f"=Stock_Before!{L(a+j)}{rr}{s}*{N[k]}",I0)
  for j,s in enumerate((f"*{N['wch']}*{N['gh']}",f"*{N['gb']}",f"*{N['gb']}")):put('Stock_Energy',rr,14+j,f"=Stock_Before!{L(14+j)}{rr}{s}*{N['kG5' if SEG[i][1][0] in('MF5-49','MF50+') else 'kG1']}",I0)
  put('Stock_Energy',rr,18,f"=Stock_Before!R{rr}*{N['wch']}",I0)
SE=lambda c:rng('Stock_Energy',c,5,4+NS);ST=lambda c:f'Stock_Energy!${L(c)}${bT}'
# ---------------- Weather lower part
sh='Weather';r=WR;sec(sh,r,'City total by end use, moved to the year to report',6);r+=1
head(sh,r,['End use','Calibration year','Year to report','Change','Unit','Flag']);r+=1;x0=r
for lab,c,mm in(('Electric heating',(5,9),'wth'),('Electric cooling',(6,10),'wtc'),('Electric water heating',(7,11),None),('Electric other',(8,12),None)):
  put(sh,r,1,lab);put(sh,r,2,f'=({ST(c[0])}+{ST(c[1])})/1000',I1);put(sh,r,3,f'=B{r}*{N[mm]}' if mm else f'=B{r}',I1);put(sh,r,4,f'=C{r}-B{r}',I1);put(sh,r,5,'GWh');put(sh,r,6,'U');r+=1
put(sh,r,1,'Electricity total',bold=True)
for c in(2,3,4):put(sh,r,c,f'=SUM({L(c)}{x0}:{L(c)}{r-1})',I1,True,TF)
N['wnE']=f'Weather!$C${r}';N['wcE']=f'Weather!$B${r}';put(sh,r,5,'GWh');put(sh,r,6,'C');r+=1;x0=r
for lab,c,mm in(('Gas heating',14,'wth'),('Gas water heating',15,None),('Gas other',16,None)):
  put(sh,r,1,lab);put(sh,r,2,f'={ST(c)}/1000000',I1);put(sh,r,3,f'=B{r}*{N[mm]}' if mm else f'=B{r}',I1);put(sh,r,4,f'=C{r}-B{r}',I1);put(sh,r,5,'million therms');put(sh,r,6,'U');r+=1
put(sh,r,1,'Gas total',bold=True)
for c in(2,3,4):put(sh,r,c,f'=SUM({L(c)}{x0}:{L(c)}{r-1})',I1,True,TF)
N['wnG']=f'Weather!$C${r}';put(sh,r,5,'million therms');put(sh,r,6,'C');r+=2
sec(sh,r,'Base and slopes per dwelling (calibrated model against bills)',6);r+=1
head(sh,r,['Quantity','Model','From monthly bills (Calibration C)','Unit','Flag']);r+=1
dw=N['u_dw']
for lab,a,b_,u,fm in(('Base (water heating + other)',f"=({ST(7)}+{ST(8)}+{ST(11)}+{ST(12)})*1000/{dw}",f"={N['mb']}*1000000/{dw}",'kWh a year',I0),('Heating slope',f"=({ST(5)}+{ST(9)})*1000/{dw}/{N['ddhcy']}",f"={N['mh']}*1000000/{dw}/{N['ddhcy']}",'kWh per heating degree day',I2),('Cooling slope',f"=({ST(6)}+{ST(10)})*1000/{dw}/{N['ddccy']}",f"={N['mc']}*1000000/{dw}/{N['ddccy']}",'kWh per cooling degree day',I2)):
  put(sh,r,1,lab);put(sh,r,2,a,fm);put(sh,r,3,b_,fm);put(sh,r,4,u);put(sh,r,5,'U against C');r+=1
r+=1;sec(sh,r,'By segment, year to report',8);r+=1
head(sh,r,['Segment','Building type','Year built','Heating fuel','Electricity, calibration year (MWh)','Electricity, year to report (MWh)','Gas, calibration year (therms)','Gas, year to report (therms)']);r+=1;y0=r
for i,g in enumerate(SEG):
  q_=5+i
  for j,v in enumerate((g[0],g[4],g[5],g[3])):put(sh,r,1+j,v)
  put(sh,r,5,f'=Stock_Energy!M{q_}',I0);put(sh,r,6,f"=(Stock_Energy!E{q_}+Stock_Energy!I{q_})*{N['wth']}+(Stock_Energy!F{q_}+Stock_Energy!J{q_})*{N['wtc']}+Stock_Energy!G{q_}+Stock_Energy!H{q_}+Stock_Energy!K{q_}+Stock_Energy!L{q_}",I0)
  put(sh,r,7,f'=Stock_Energy!Q{q_}',I0);put(sh,r,8,f"=Stock_Energy!N{q_}*{N['wth']}+Stock_Energy!O{q_}+Stock_Energy!P{q_}",I0);r+=1
put(sh,r,1,'Total',bold=True)
for c in(5,6,7,8):put(sh,r,c,f'=SUM({L(c)}{y0}:{L(c)}{r-1})',I0,True,TF)
N['wsE']=f'Weather!$F${r}'
# ---------------- Heat split
sh='Heat_Split';title(sh,'Heat split: homes with and without electric heat, bills against model','Schedule AE stopped measuring electric heat when it closed in August 2018. Its share of Schedule R peaked in 2017.')
widths(sh,[46,18,18,18,18,18,40]);r=4;head(sh,r,['Year','AE customers','AE share of Schedule R','AE (kWh per customer)','Rest of Schedule R (kWh per customer)','AE / rest','Flag']);r+=1;z0=r
for i in range(e1-e0+1):
  a=e0+i;put(sh,r,1,f'=Inputs!A{a}','0');put(sh,r,2,f'=Inputs!B{a}',I0);put(sh,r,3,f'=Inputs!B{a}/Inputs!D{a}',P1);put(sh,r,4,f'=Inputs!C{a}/Inputs!B{a}',I0);put(sh,r,5,f'=(Inputs!E{a}-Inputs!C{a})/(Inputs!D{a}-Inputs!B{a})',I0);put(sh,r,6,f'=D{r}/E{r}',I2);put(sh,r,7,'M');r+=1
r+=1;head(sh,r,['Electric heat against other, calibration year','Electric heat (kWh)','Other heat (kWh)','Ratio','','','Reading']);r+=1
put(sh,r,1,'Supplier-site average home, 2025');put(sh,r,2,'='+N['rdsh'],I0);put(sh,r,3,'='+N['rdns'],I0);put(sh,r,4,f'=B{r}/C{r}',I2,name='hs_b');put(sh,r,7,'M; code meaning inferred',wrap=True);r+=1
def hs(c1_,cu):
  el=lambda R_:f'(SUMIFS({R_},{SE(4)},"Resistance")+SUMIFS({R_},{SE(4)},"Heat pump"))'
  s=lambda R_,k:el(R_) if k else f'(SUM({R_})-{el(R_)})'
  uu=lambda k:s(U(8),k).replace(SE(4),U(4))
  return[f"=({'+'.join(s(SE(c),k) for c in range(5,9))})*1000/{uu(k)}" for k in(1,0)]
a,b_=hs(0,0)
put(sh,r,1,'Model, individually metered dwellings, consumption');put(sh,r,2,a,I0);put(sh,r,3,b_,I0);put(sh,r,4,f'=B{r}/C{r}',I2,name='hs_m');put(sh,r,7,'U; includes solar and vacant dwellings',wrap=True);r+=1
put(sh,r,1,'Model ratio / supplier-site ratio',bold=True);put(sh,r,4,f"={N['hs_m']}/{N['hs_b']}",I2,True,name='hs_r');put(sh,r,7,'Above 1: the library overstates what electric heat adds. Homes differ in size and type, so this is a warning, not an error measure',wrap=True);r+=2
head(sh,r,['Share of occupied homes heated by electricity','Share','','','','','Flag']);r+=1
put(sh,r,1,'Census survey, 2025');put(sh,r,2,f"=SUMIFS({rng('Inputs',2,f0,f1)},{rng('Inputs',4,f0,f1)},\"Electric\")/SUM({rng('Inputs',2,f0,f1)})",P1);put(sh,r,7,'M (survey)');r+=1
put(sh,r,1,'ResStock library');put(sh,r,2,'=('+'+'.join(SD[k] for k in SD if k[2] in('Resistance','Heat pump'))+f")/{N['lib_n']}",P1);put(sh,r,7,'U; all dwellings');r+=1
put(sh,r,1,'Schedule AE, 2022 (not a count of electric heat)');put(sh,r,2,f'=C{z0+13}',P1);put(sh,r,7,'M');r+=1
# ---------------- Results
sh='Results';title(sh,'Results: the DC residential stock and its energy use','Site energy, calibration year. M measured, C calibrated to bills, U unvalidated. Totals are fitted to bills; every split below the total is U.')
widths(sh,[34,26,15,15,15,15,15,15,15,15,15,15,15,15,18]);r=4;sec(sh,r,'A. Headline',15);r+=1
head(sh,r,['Result','Value','Unit','Flag','Note']);r+=1
def hl(lab,f,u,fl_,note='',fmt=I0,nm=None):
  global r
  put(sh,r,1,lab,wrap=True);put(sh,r,2,f,fmt,name=nm);put(sh,r,3,u);put(sh,r,4,fl_);put(sh,r,5,note);r+=1
hl('Dwellings','='+N['u_dw'],'units','M','Census, or billed homes if switched');hl('Occupied dwellings','='+N['u_occ'],'units','C','Survey occupancy by type')
hl('Electricity billed','='+N['x6E'],'GWh','M','Fitted: equals Pepco sales',I0);hl('Electricity consumed, with on-site solar','='+N['x4E'],'GWh','C','',I0,'r_e')
hl('Gas','='+N['x4G']+'/1000000','million therms','C','Fitted to EIA; includes group-metered apartments',I1)
hl('Electricity per dwelling','='+N['x7E'],'kWh','C','Consumption, not bills');hl('Gas per gas-heated dwelling',f'=SUMIFS({SE(17)},{SE(4)},"Gas")/SUMIFS({U(5)},{U(4)},"Gas")','therms','U','')
hl('Electricity factor (all homes)','='+N['tE_'],'ratio','C','Library use is multiplied by this',R3);hl('Gas factor (all homes)','='+N['tG_'],'ratio','C','',R3);hl('Gas factor, 1-4 unit buildings','='+N['tG1'],'ratio','C','',R3);hl('Gas factor, 5+ unit buildings','='+N['tG5'],'ratio','C','',R3)
hl('Electricity in the year to report','='+N['wnE'],'GWh','C','Year chosen in Assumptions (default: normal 1991-2020)');hl('Gas in the year to report','='+N['wnG'],'million therms','C','',I1)
r+=1;sec(sh,r,'B. Stock table: every published segment',15);r+=1
head(sh,r,['Segment','Building type','Year built','Heating fuel','Dwellings (units)','Of which master-metered (units)','Electricity (MWh)','Gas (therms)','Electricity per dwelling (kWh)','Low (kWh)','High (kWh)','Gas per dwelling (therms)','Site energy per dwelling (kBtu)','Site energy intensity (kBtu per sq ft)','Library samples (n); flag']);r+=1;q0=r
for i,g in enumerate(SEG):
  a=5+i;u=n0+i;p=p0+i
  for j,v in enumerate((g[0],g[4],g[5],g[3])):put(sh,r,1+j,v)
  put(sh,r,5,f'=Units!E{u}',I0);put(sh,r,6,f'=Units!I{u}',I0);put(sh,r,7,f'=Stock_Energy!M{a}',I0);put(sh,r,8,f'=Stock_Energy!Q{a}',I0);put(sh,r,9,f'=G{r}*1000/E{r}',I0)
  put(sh,r,10,f'=I{r}*Use_per_Home!P{p}/Use_per_Home!I{p}',I0);put(sh,r,11,f'=I{r}*Use_per_Home!Q{p}/Use_per_Home!I{p}',I0);put(sh,r,12,f'=H{r}/E{r}',I0)
  put(sh,r,13,f'=(G{r}*3412.14+H{r}*100+Stock_Energy!R{a}*100)/E{r}',I0);put(sh,r,14,f'=M{r}/Use_per_Home!O{p}',I1);put(sh,r,15,f'=Units!J{u}&"; U"');r+=1
q1=r-1;put(sh,r,1,'Total',bold=True)
for c in(5,6,7,8):put(sh,r,c,f'=SUM({L(c)}{q0}:{L(c)}{q1})',I0,True,TF)
put(sh,r,9,f'=G{r}*1000/E{r}',I0,True,TF);put(sh,r,12,f'=H{r}/E{r}',I0,True,TF);put(sh,r,13,f'=SUMPRODUCT(M{q0}:M{q1},E{q0}:E{q1})/E{r}',I0,True,TF);put(sh,r,14,f"=SUMPRODUCT(M{q0}:M{q1},E{q0}:E{q1})/SUMPRODUCT(E{q0}:E{q1},Use_per_Home!O{p0}:O{p1})",I1,True,TF);rT=r
put(sh,r+1,1,'Low and high are 95% sampling error of the library only. Floor area is the library average for occupied homes (U).');r+=3
RR=lambda c:f'$E$0'.replace('$E$0',f'${L(c)}${q0}:${L(c)}${q1}')
def tab(lab,keys,kc,nm):
  global r
  sec(sh,r,lab,15);r+=1;head(sh,r,[lab.split('. ')[1],'','Dwellings (units)','Share of dwellings','Electricity (GWh)','Share of electricity','Gas (million therms)','Share of gas','Electricity per dwelling (kWh)','Gas per dwelling (therms)','Site energy (billion Btu)','Site energy intensity (kBtu per sq ft)','Flag']);r+=1;a=r;b_=r+len(keys)-1
  for k in keys:
    put(sh,r,1,k);put(sh,r,3,f'=SUMIFS({RR(5)},{RR(kc)},$A{r})',I0);put(sh,r,5,f'=SUMIFS({RR(7)},{RR(kc)},$A{r})/1000',I1);put(sh,r,7,f'=SUMIFS({RR(8)},{RR(kc)},$A{r})/1000000',I2)
    put(sh,r,9,f'=E{r}*1000000/C{r}',I0);put(sh,r,10,f'=G{r}*1000000/C{r}',I0);put(sh,r,11,f'=SUMPRODUCT(({RR(kc)}=$A{r})*{RR(13)}*{RR(5)})/1000000',I0);put(sh,r,12,f"=K{r}*1000000/SUMPRODUCT(({RR(kc)}=$A{r})*{RR(5)}*Use_per_Home!$O${p0}:$O${p1})",I1);put(sh,r,13,'U')
    for c,s in((4,'C'),(6,'E'),(8,'G')):put(sh,r,c,f'={s}{r}/{s}${b_+1}',P1)
    r+=1
  put(sh,r,1,'Total',bold=True)
  for c in(3,4,5,6,7,8,11):put(sh,r,c,f'=SUM({L(c)}{a}:{L(c)}{b_})',{4:P1,6:P1,8:P1,5:I1,7:I2}.get(c,I0),True,TF)
  put(sh,r,13,'C');N[nm]=r;r+=2;return a
rt=tab('C. By building type',[TL[t] for t in T[:2]]+[SFO]+[TL[t] for t in T[2:]],2,'tT')
put(sh,rt-1,14,'90% margin, survey (+/-, units)');head(sh,rt-1,['90% margin, survey (+/-, units)'],14)
for j,t in enumerate(T):put(sh,rt+j+(j>1),14,f"=SUMPRODUCT((Inputs!$G${c0}:$G${c1}=\"{t}\")*Inputs!$C${c0}:$C${c1}^2)^0.5",I0)
rf=tab('D. By heating fuel',F,4,'tF')
sec(sh,r,'E. By end use',15);r+=1;head(sh,r,['End use','','Electricity (GWh)','Share','Individually metered (GWh)','Master-metered (GWh)','Gas (million therms)','Share','Flag']);r+=1;a=r
for j,x in enumerate(EU):
  put(sh,r,1,x);put(sh,r,3,f'=E{r}+F{r}',I1);put(sh,r,5,f'={ST(5+j)}/1000',I1);put(sh,r,6,f'={ST(9+j)}/1000',I1)
  if x!='Cooling':put(sh,r,7,f'={ST(14+[0,0,1,2][j])}/1000000',I2)
  put(sh,r,4,f'=C{r}/C${a+4}',P1);put(sh,r,8,f'=G{r}/G${a+4}',P1);put(sh,r,9,'U');r+=1
put(sh,r,1,'Total',bold=True)
for c in range(3,9):put(sh,r,c,f'=SUM({L(c)}{a}:{L(c)}{r-1})',{4:P1,8:P1,7:I2}.get(c,I1),True,TF)
put(sh,r,9,'C');N['tE']=r;re_=a;r+=2
sec(sh,r,'F. Electrification readiness: homes heated by gas',15);r+=1
head(sh,r,['Building type','','Gas-heated dwellings (units)','90% margin, survey (+/-, units)','Share of the type','Gas for heating (million therms)','Heating per gas-heated dwelling (therms)','Have ducts (share)','On shared heating (share)','Gas water heating (share)','Ducted gas-heated dwellings (units)','Flag']);r+=1;a=r
I_=lambda c:rng('Inputs',c,s0,s1)
for t in T:
  put(sh,r,1,TL[t]);cond=f'({RR(2)}=$A{r})*({RR(4)}="Gas")'
  put(sh,r,3,f'=SUMIFS({RR(5)},{RR(2)},$A{r},{RR(4)},"Gas")',I0);put(sh,r,5,f'=C{r}/SUMIFS({RR(5)},{RR(2)},$A{r})',P1);put(sh,r,6,f'=SUMIFS({SE(14)},{SE(2)},$A{r},{SE(4)},"Gas")/1000000',I2);put(sh,r,7,f'=F{r}*1000000/C{r}',I0)
  for c,ic in((8,15),(9,16),(10,17)):put(sh,r,c,f'=SUMPRODUCT({cond}*{RR(5)}*{I_(ic)})/C{r}','0%')
  put(sh,r,11,f'=C{r}*H{r}',I0);put(sh,r,12,'U');r+=1
put(sh,r,1,'Total',bold=True)
for c in(3,6,11):put(sh,r,c,f'=SUM({L(c)}{a}:{L(c)}{r-1})',I2 if c==6 else I0,True,TF)
put(sh,r,4,f'=Inputs!C{f0}',I0,True);put(sh,r,5,f"=C{r}/$E${rT}",P1,True,TF);put(sh,r,7,f'=F{r}*1000000/C{r}',I0,True,TF);put(sh,r,8,f'=K{r}/C{r}','0%',True,TF);put(sh,r,12,'C total');N['tG']=r;r+=1
put(sh,r,1,'Homes on shared heating need a building project, not a home one. Ducts, shared heating and water heating shares are library averages (U).');r+=2
sec(sh,r,'G. Ward split: an allocation by housing counts, not a measurement (U)',15);r+=1
head(sh,r,['Ward','','Dwellings (share of city, survey)','Dwellings allocated (units)','Electricity allocated (GWh)','Gas allocated (million therms)','Flag']);r+=1;a=r
sf50=f"(Inputs!$B${c0+7}/(Inputs!$B${c0+6}+Inputs!$B${c0+7}))"  # share of 20+ dwellings in 50+ buildings
for i in range(w1-w0+1):
  w_=w0+i;col=lambda c:f'SUM(Inputs!${c}${w0}:${c}${w1})'
  SH=[f'(Inputs!E{w_}+Inputs!L{w_}+Inputs!M{w_})/({col("E")}+{col("L")}+{col("M")})',f'Inputs!F{w_}/{col("F")}',f'(Inputs!E{w_}+Inputs!F{w_})/({col("E")}+{col("F")})',f'(Inputs!G{w_}+Inputs!H{w_})/({col("G")}+{col("H")})',f'(Inputs!I{w_}+Inputs!J{w_}+Inputs!K{w_}*(1-{sf50}))/({col("I")}+{col("J")}+{col("K")}*(1-{sf50}))',f'Inputs!K{w_}/{col("K")}']
  put(sh,r,1,f'=Inputs!A{w_}');put(sh,r,3,f'=Inputs!B{w_}/SUM(Inputs!$B${w0}:$B${w1})',P1)
  for c,src,fm in((4,'C',I0),(5,'E',I1),(6,'G',I2)):put(sh,r,c,'='+'+'.join(f'${src}${rt+j}*{x}' for j,x in enumerate(SH)),fm)
  put(sh,r,7,'U');r+=1
put(sh,r,1,'Total',bold=True)
for c in(3,4,5,6):put(sh,r,c,f'=SUM({L(c)}{a}:{L(c)}{r-1})',{3:P1,4:I0,5:I1,6:I2}[c],True,TF)
N['tW']=r;r+=1;put(sh,r,1,'Every home of a type is given the city average for that type. Real ward differences in size, income and heating are not in these numbers.');r+=2
sec(sh,r,'H. Adding S1 to workbook S2 without counting apartments twice',15);r+=1
head(sh,r,['Item','','Electricity (GWh)','Gas (million therms)','Owner','Flag','Note']);r+=1
def ov(lab,f,g,ow,fl_,note,nm):
  global r
  put(sh,r,1,lab,wrap=True);put(sh,r,3,f,I1,name=nm+'e');put(sh,r,4,g,I1,name=nm+'g');put(sh,r,5,ow);put(sh,r,6,fl_);put(sh,r,7,note);r+=1
ov('All homes in S1 (consumption)','='+N['x4E'],'='+N['x4G']+'/1000000','S1','C','','oa')
ov('Master-metered electricity; group-metered gas','='+N['x4M'],f"={N['x4G']}*{N['ws']}/1000000",'S2','C','Whole-building meters. Remove from S1 when S2 is added; gas share from Washington Gas classes','om')
ov('S1 to carry into a combined total',f"={N['oae']}-{N['ome']}",f"={N['oag']}-{N['omg']}",'S1','C','In-unit energy of individually metered homes','oc')
big=lambda c:'+'.join(f'SUMIFS({SE(c)},{SE(2)},"{TL[t]}")' for t in T[3:])
ov('Of which: individually metered flats in buildings of 5+ units',f"=({'+'.join(big(c) for c in range(5,9))})/1000",None,'S1','U','Upper bound on what S2 must take out of benchmarked buildings','oi')
ov('Benchmarked apartment buildings, whole building, 2024','='+N['b_kwh']+'/1000000','='+N['b_th']+'/1000000','S2','M','Light screen; includes in-unit use that S1 also holds','ob')
S[sh].freeze_panes='A4'
# ---------------- Checks
sh='Checks';title(sh,'Checks: what must hold, and what does not','PASS, or the size of the gap. A GAP is reported, not hidden.')
widths(sh,[66,18,18,18,14,26,70]);r=4;head(sh,r,['Check','Left side','Right side','Difference','Allowed','Result','Meaning']);r+=1;ck0=r
def chk(lab,a,b_,tol,mean,fmt=I0):
  global r
  put(sh,r,1,lab,wrap=True);put(sh,r,2,'='+a,fmt);put(sh,r,3,'='+b_,fmt);put(sh,r,4,f'=B{r}-C{r}',fmt);put(sh,r,5,tol,fmt if tol>=1 else '0.######');put(sh,r,6,f'=IF(ABS(D{r})<=E{r},"PASS","GAP "&TEXT(D{r},"#,##0.0"))',bold=True);put(sh,r,7,mean,wrap=True);r+=1
u=lambda c:f'Units!${L(c)}${uT}'
chk('Dwellings = occupied + vacant',u(5),f'{u(6)}+{u(7)}',.5,'Identity');chk('Segments add to the dwelling count',u(5),N['u_dw'],.5,'Nothing lost in raking')
chk('Dwellings = individually metered + master-metered',u(5),f'{u(8)}+{u(9)}',.5,'Identity');chk('Master-metered dwellings add to Pepco\'s count',u(9),N['u_m'],.5,'Schedule MMA')
put(sh,r,1,'Billed homes lie between occupied dwellings and all dwellings (the vacancy range)',wrap=True);put(sh,r,2,'='+N['u_b'],I0);put(sh,r,3,'='+N['u_dw'],I0);put(sh,r,4,f'=B{r}-C{r}',I0);put(sh,r,5,0,I0)
put(sh,r,6,f'=IF(B{r}<{N["u_occ"]},"GAP "&TEXT(B{r}-{N["u_occ"]},"#,##0"),IF(B{r}<=C{r},"PASS","GAP "&TEXT(D{r},"#,##0")))',bold=True);put(sh,r,7,'Strict test. Even if every vacant home held an account, this many billed homes have no Census dwelling. It passes for 2020 to 2024 and fails for 2025.',wrap=True);r+=1
put(sh,r,1,'Billed homes within the tolerance of the dwelling count',wrap=True);put(sh,r,2,'='+N['u_b'],I0);put(sh,r,3,'='+N['u_dw'],I0);put(sh,r,4,f'=B{r}/C{r}-1',P1);put(sh,r,5,'='+N['tol'],P1);put(sh,r,6,f'=IF(ABS(D{r})<=E{r},"PASS","GAP "&TEXT(D{r},"0.0%"))',bold=True);put(sh,r,7,'Specification 5.1 test: within 5%',wrap=True);r+=1
mx=f"SUMPRODUCT(--({U(9)}>{U(5)}))";chk('Segments with more master-metered dwellings than dwellings',mx,'0',0,'Must be none. If not, raise the electric share or newer-building weights in Assumptions')
chk('Survey occupied total: table B25032 against B25002',N['acs_occ'],N['pub_occ'],.5,'Extraction check');chk('Survey dwelling total: table B25024 against B25002',N['acs_all'],N['pub_all'],.5,'Extraction check')
RKc=lambda f:f'SUMIFS({RK(RC)},{RK(4)},"{f}")'
for i,f in enumerate(F):chk(f'Raking holds the fuel total: {f}',RKc(f),f'Rake!$C${u0+i}',50,'Ten rounds; allowed 50 dwellings')
for j,g in enumerate(G):
  chk(f'Raking holds the age totals: {g} (largest miss of four ages)','MAX('+','.join(f'ABS(SUMIFS({RK(RC)},{RK(2)},"{g}",{RK(3)},"{v}")-Rake!${L(3+k)}${j0+j})' for k,v in enumerate(V))+')','0',100,'Allowed 100 dwellings')
chk('Calibrated electricity, less solar, equals Pepco billed (GWh)',f"({ST(13)})/1000-{N['cS']}",N['cE'],.001,'Fitted, so it must hold',I1);chk('Calibrated Schedule MMA equals billed (GWh)',f'SUM({ST(9)}:{ST(12)})/1000',N['cM'],.001,'Fitted',I1)
chk('Calibrated gas equals the control total (therms)',ST(17),N['cG'],1,'Fitted')
chk('Pepco class table against EIA residential sales (GWh)',N['cE'],N['cEIA'],50,'Independent records; allowed 2%',I1)
chk('End uses add to total electricity (GWh)',f"Results!$C${N['tE']}",N['x4E'],.001,'Identity',I1);chk('End uses add to total gas (million therms)',f"Results!$G${N['tE']}",N['x4G']+'/1000000',.0001,'Identity',I2)
for lab,k in(('building type','tT'),('heating fuel','tF')):
  chk(f'Electricity by {lab} adds to the total (GWh)',f'Results!$E${N[k]}',N['x4E'],.001,'Identity',I1)
  chk(f'Shares by {lab} add to 100% (dwellings, electricity, gas)',f'Results!$D${N[k]}+Results!$F${N[k]}+Results!$H${N[k]}','3',.000001,'Three shares, so 3.0',I1)
chk('End-use shares add to 100% (electricity, gas)',f"Results!$D${N['tE']}+Results!$H${N['tE']}",'2',.000001,'Two shares, so 2.0',I1);chk('Ward electricity adds to the total (GWh)',f"Results!$E${N['tW']}",N['x4E'],.001,'Allocation',I1);chk('Ward dwellings add to the total',f"Results!$D${N['tW']}",N['u_dw'],.5,'Allocation')
chk('Weather sheet: segments add to the city total (GWh)',f"{N['wsE']}/1000",N['wnE'],.001,'Identity',I1)
chk('Regression reproduces the control total (GWh)',f"{N['mb']}+{N['mh']}+{N['mc']}",N['x3E'],75,'Allowed 3%. Tests the heating, cooling and base check',I1)
chk('S1 + S2 rule: carried electricity + master-metered = all homes (GWh)',f"{N['oce']}+{N['ome']}",N['x4E'],.001,'Identity',I1)
for lab,k in(('Schedule R','tR'),('Schedule MMA','tM'),('Gas, all homes','tG_'),('Gas, 1-4 unit buildings','tG1'),('Gas, 5+ unit buildings','tG5'),('Electricity, both classes','tE_')):
  put(sh,r,1,f'Calibration factor within limits: {lab}');put(sh,r,2,'='+N[k],R3);put(sh,r,3,'='+N['lo'],I2);put(sh,r,4,'='+N['hi'],I2);put(sh,r,6,f'=IF(OR(B{r}<C{r},B{r}>D{r}),"GAP at limit","PASS")',bold=True);put(sh,r,7,'Columns C and D are the limits. At limit means the library needs a large correction, so its splits deserve less trust.',wrap=True);r+=1
ck1=r-1;r+=1;put(sh,r,1,'Checks that pass',bold=True);put(sh,r,2,f'=COUNTIF(F{ck0}:F{ck1},"PASS")',I0,True,name='np');r+=1;put(sh,r,1,'Checks with a gap',bold=True);put(sh,r,2,f'=COUNTIF(F{ck0}:F{ck1},"GAP*")',I0,True,name='ng')
r+=2;sec(sh,r,'Overlap with workbook S2',7);r+=1
put(sh,r,1,'Apartments in benchmarked buildings appear in both workbooks. Rule: S1 owns in-unit energy of individually metered apartments; S2 owns whole-building energy of master-metered and benchmarked buildings.',wrap=True);r+=1
for lab,k in(('kWh at stake: master-metered (S2 owns; remove from S1)','ome'),('kWh at stake: individually metered flats in 5+ unit buildings (S1 owns; upper bound to remove from S2)','oie')):put(sh,r,1,lab,wrap=True);put(sh,r,2,f'={N[k]}*1000000',I0);put(sh,r,3,'kWh');r+=1
put(sh,r,1,'Therms at stake: group-metered gas (S2 owns; remove from S1)',wrap=True);put(sh,r,2,f"={N['omg']}*1000000",I0);put(sh,r,3,'therms')
g_=PatternFill('solid',bgColor='C6EFCE');b_=PatternFill('solid',bgColor='FFC7CE');S[sh].conditional_formatting.add(f'F{ck0}:F{ck1}',FormulaRule(formula=[f'F{ck0}="PASS"'],fill=g_));S[sh].conditional_formatting.add(f'F{ck0}:F{ck1}',FormulaRule(formula=[f'LEFT(F{ck0},3)="GAP"'],fill=b_));S[sh].freeze_panes='A5'
# ---------------- Sources
sh='Sources';title(sh,'Sources','"Checked" = verified by this programme\'s independent check. "Unchecked" = opened and read by the builder on 2026-12-28 only.')
widths(sh,[6,62,14,24,110]);head(sh,4,['ID','Source','Data year','Status','URL or repository path']);r=5
O='https://www2.census.gov/programs-surveys/'
for x in[('C1','Census, housing unit estimates for DC, CO-EST2025-HU-11 (release May 2026)','2020-2025','Unchecked',O+'popest/tables/2020-2025/housing/totals/CO-EST2025-HU-11.xlsx'),
('C2','Census, 2025 ACS 1-year, tables B25002, B25024, B25032, B25040, B25127, state 11','2025','Unchecked',O+'acs/summary_file/2025/table-based-SF/data/1YRData/ (acsdt1y2025-b25024.dat and so on)'),
('C3','Census ACS 5-year DP04 by ward, as served by DC GIS','2020-2024','Atlas input','data/pepco-public/atlas/ward_housing_acs_2020_2024.json'),
('P1','Pepco DC class table: customers and kWh by schedule','2009-2025','Checked to 2022; 2023-25 graded "B, unchecked"','data/pepco-public/atlas/class_table_annual.csv; findings/DB-pepco-rate-cases.md; findings/DB2-rate-case-followup.md'),
('P2','Pepco PEPCO (E)-5, FC1150: 883 master-metered accounts, dwellings per account','2014-2016','Checked','data/pepco-public/B2/master_metered_accounts_units_and_usage.csv; data/pepco-public/B/apartment_buildings_master_metered.csv'),
('P3','Pepco monthly billing determinants, all-electric schedule','2009-2022','Checked','data/pepco-public/B/monthly_billing_determinants_2009_2023.csv; findings/DB-pepco-rate-cases.md, Check'),
('P4','Pepco supplier-site average home profiles (RDNS, RDSH)','2025','Checked; terms unread','findings/Q5a-pepco-hourly-class-load.md'),
('E1','EIA-861M, DC residential sales and customers','2018-2025','Checked','https://www.eia.gov/electricity/data/eia861m/xls/sales_revenue.xlsx; synthesis/check-residential-gap.md'),
('E2','EIA, DC residential gas consumption, series N3010DC2 (release 30 Nov 2026)','2018-2025','Checked','https://www.eia.gov/dnav/ng/hist_xls/N3010DC2m.xls; synthesis/review-4.md'),
('E3','EIA small-scale solar estimates, DC residential','2018, 2023-2025','Checked; an estimate','https://www.eia.gov/electricity/data/eia861m/archive/xls/small_scale_solar_2025.xlsx; synthesis/check-residential-gap.md S6, S7'),
('G1','Washington Gas compliance filing FC1180-2025-G-258, revenue by class','Year to Mar 2024','Filing checked; these rows unchecked','https://edocket.dcpsc.org/apis/api/Filing/download?attachId=233562&guidFileName=bca3a533-1c9d-4ffc-8611-747c9e078799.pdf'),
('N1','ResStock 2025.1, DC baseline, 2018 weather, 1,259 samples','2018 weather','Totals checked; segment means unchecked','https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/2025/resstock_amy2018_release_1/README.md; synthesis/check-residential-gap.md'),
('W1','NOAA daily record, USW00013743','1991-2025','Source checked; degree days unchecked','https://noaa-ghcn-pds.s3.amazonaws.com/csv.gz/by_station/USW00013743.csv.gz; methods/M11'),
('B1','DC building energy benchmarking, layer 45, 2024 reports only (2025 reports are locked for testing)','2024','Unchecked','https://maps2.dcgis.dc.gov/dcgis/rest/services/DCGIS_DATA/Environment_Energy_WebMercator/MapServer/45; findings/Q3.md'),
('--','Tried and not usable: api.census.gov (now needs a key); www.census.gov QuickFacts (no answer). www2.census.gov works and gives the same data','','','')]:
  for j,v in enumerate(x):put(sh,r,1+j,v,wrap=True)
  r+=1
# ---------------- README
sh='README';title(sh,'S1. Residential building stock and energy use: Washington, DC','Version 1.0, 28 December 2026. Part of the community energy model research programme. Not yet independently checked.')
S[sh].column_dimensions['A'].width=34;S[sh].column_dimensions['B'].width=120;r=4
def rd(a,b_=None,h=False):
  global r
  if h:sec(sh,r,a,2)
  else:put(sh,r,1,a,bold=True,wrap=True);put(sh,r,2,b_,wrap=True)
  r+=1
rd('The question',h=True);rd('Purpose','How many homes of each kind does DC have, how much electricity and gas does each kind use, and does that add up to what the utilities bill?')
rd('Answer now',f"=TEXT({N['u_dw']},\"#,##0\")&\" dwellings used \"&TEXT({N['x4E']},\"#,##0\")&\" GWh (\"&TEXT({N['x6E']},\"#,##0\")&\" billed, the rest rooftop solar) and \"&TEXT({N['x4G']}/1000000,\"0\")&\" million therms in \"&{N['Y']}&\". The totals match the bills because they are fitted. Library electricity use per home is multiplied by \"&TEXT({N['tE_']},\"0.00\")&\" and gas by \"&TEXT({N['tG_']},\"0.00\")&\". \"&{N['np']}&\" checks pass; \"&{N['ng']}&\" show a gap.\"")
rd('How to use',h=True);rd('1. Change','Yellow cells on Assumptions only. The calibration year, weather year, solar and method switches all flow through.');rd('2. Look','Checks first, then Results. If a check says GAP, read its meaning before quoting anything.');rd('3. Follow a number','Inputs > Rake > Units > Use_per_Home > Stock_Before > Weather and Calibration > Stock_Energy > Results.')
rd('What it can and cannot claim',h=True);rd('Can','City totals by fuel (fitted to bills). Counts of homes by type, age and fuel (survey, with margins). Planning-level use per home by kind of home.')
rd('Cannot','Prove use by end use, segment or ward: no meter data tests them. Say who saves from an upgrade. Give any hourly or peak figure. Support a filing.')
rd('Flags','M measured or surveyed; C calibrated to a measured total; U unvalidated or assumed; J judgment. Low and high on segments are library sampling error only.')
rd('Smallest cells','Each segment rests on 10 or more occupied library samples, except "Other/none" fuel (5 or more). Library samples are simulated homes. Rake holds finer working rows: do not quote them.')
rd('Known weak points',h=True);rd('Home count','In 2025 Pepco billed more homes than the Census counts. The excess cannot be explained by vacant homes holding accounts.')
rd('Gas','The gas control total appears to include group-metered apartment buildings (inference: Calibration, part E). Resident-reported fuel puts gas-heated homes at 45%; the library has 54%. The gas factor carries both. The gap sits mostly in buildings of 5+ units: with separate factors, houses need a modest correction and large buildings more than double.')
rd('Electric heat','The library appears to overstate what electric heat adds to a home (Heat_Split). Method 2 on Assumptions tests this.')
rd('Solar','EIA\'s estimate rose 71% in 2025, and the on-site share is an assumption.')
rd('Overlap with workbook S2',h=True);rd('Rule','S1 owns in-unit energy of individually metered apartments. S2 owns whole-building energy of master-metered and benchmarked buildings.')
rd('At stake',f"=\"Master-metered electricity: \"&TEXT({N['ome']}*1000000,\"#,##0\")&\" kWh, in both workbooks; remove it from S1 when adding S2. Individually metered flats in buildings of 5+ units: up to \"&TEXT({N['oie']}*1000000,\"#,##0\")&\" kWh, which S2 must take out of benchmarked buildings. Group-metered gas: \"&TEXT({N['omg']}*1000000,\"#,##0\")&\" therms, remove from S1.\"")
rd('Needs data',h=True);rd('Placeholders in use','Heat pump share of electric heat; master-metering by age, building size and heating fuel; on-site share of solar. All on Assumptions, all J.')
rd('Would settle the most','From Pepco: accounts by premise type, and accounts at vacant homes. From Washington Gas: customers and therms by class for 2025, and how it reports group-metered apartments to EIA. From DC: district heat to homes (none found; any falls under "Other/none").')
rd('Using it for another community',h=True);rd('Home counts','Census ACS tables B25002, B25024, B25032, B25040, B25127 and county housing estimates.');rd('Use per home','ResStock, same release, filtered to the state or county.');rd('Electricity control total','EIA-861 by utility, or utility rate-case class tables. Ask how master-metered apartments are counted.');rd('Gas control total','EIA-176 by company or the state series; utility rate cases for classes.');rd('Solar','EIA-861M small-scale solar and net metering.');rd('Weather','NOAA daily records for the nearest airport station.')
rd('Rebuild','Scripts: analysis/S-S1/prep_inputs.py, build_workbook.py, verify_workbook.py.')
for n,s in S.items():
  s.sheet_view.showGridLines=False
  s.sheet_properties.tabColor={'README':'1F3864','Inputs':'5B9BD5','Assumptions':'FFC000','Checks':'70AD47','Results':'1F3864'}.get(n,'A5A5A5')
  s.page_setup.orientation='landscape';s.page_setup.fitToWidth=1;s.page_setup.fitToHeight=0;s.sheet_properties.pageSetUpPr.fitToPage=True
json.dump({k:v for k,v in N.items()},open(sys.argv[2]+'.names.json','w'))
wb.save(sys.argv[2]);print('saved',NS,'segments')
