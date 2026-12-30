"""Verify the recalculated workbook: no errors, independent recomputation, and switch tests.
Usage: python3 -I 4_verify.py built.xlsx agg.json agg_addr.json WORKDIR [pathB.json] (needs LibreOffice)"""
import sys,json,math,statistics as st,subprocess,os,openpyxl
SRC,AG,AD,W=sys.argv[1:5];PBJ=sys.argv[5] if len(sys.argv)>5 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'pathB.json');R=json.load(open(AG));A=json.load(open(AD))
def calc(edits,tag):
    w=openpyxl.load_workbook(SRC)
    for k,v in edits.items():
        s,c=A[k].replace('$','').split('!');w[s][c]=v
    p=f'{W}/{tag}.xlsx';w.save(p);os.makedirs(f'{W}/c',exist_ok=True);subprocess.run(['soffice','--headless','--convert-to','xlsx','--outdir',f'{W}/c',p],capture_output=True);w=openpyxl.load_workbook(f'{W}/c/{tag}.xlsx',data_only=True)
    e=sum(1 for s in w for r in s.iter_rows() for c in r if isinstance(c.value,str) and c.value.startswith(('#','Err:')))
    g=lambda k:w[A[k].replace('$','').split('!')[0]][A[k].replace('$','').split('!')[1]].value
    ch=[(r[0].value[:70],r[4].value) for r in w['Checks'].iter_rows(min_row=4,max_row=48) if str(r[4].value).startswith(('FAIL','FLAG'))]
    print(tag,'errors',e,'| factor',round(g('f'),4),'| control',round(g('c_com')/1e6,1),'| residual',round(g('aR')/1e6,2),'| stock GWh',round(g('stockE'),1),'| gap test B',round(g('tb'),4),'| gas unexplained Mth',round(g('gR')/1e6,2),'gas factor',round(g('gf'),3),'|',ch);return w,g
w,g=calc({},'base')
L=R['library'];ce,cg=R['coef_e'],R['coef_g'];um={(q['use'],q['band']):q for q in R['unm']}
inp={r[0].value:r for r in w['Inputs'].iter_rows(min_row=1) if r[2].value and r[1].value and r[9].value and isinstance(r[9].value,(int,float)) and isinstance(r[5].value,(int,float)) and r[0].value in list(R['use_heat'])+['Food service','Federal'] and r[3].column==4 and isinstance(r[8].value,(int,float)) and r[1].value in('Office','Education','Health care','Lodging','Mercantile','Food service','Religious worship','Warehouse and storage','Public order and safety','Public assembly')}
ms={}
for s in R['seg']:
    q=ms.setdefault(s['use'],[0,0]);q[0]+=s['A'];q[1]+=s['kwh']
te=tg=0
for (u,b),q in um.items():
    p='Office' if u=='Federal' else u;big=b in('25,000-50,000','50,000 and over');l=L.get('Office' if u=='Federal' else u);row=inp.get(u)
    if u=='Food service':
        e=(l['kwh_all']+row[5].value)/2;h=1;gi=(l['th_G']+row[8].value*1029/1e5)/2
    else:
        h=(1-(.6 if u=='Federal' else 0))*R['use_heat'][p]['AG']/R['use_heat'][p]['A']
        x=ce['intercept']+ce[p]['use']+(ce['lnA']+ce[p]['slope'])*q['lA']+ce['vintage']*q['yb'];r=math.exp(x)*ce[p]['smear']*(h*math.exp(ce['gasheat'])+1-h);lib=l['kwh_all'] if l else row[5].value
        e=r if big else st.median([r,ms[p][1]/ms[p][0],lib])
        r=math.exp(cg['intercept']+cg[p]['use']+(cg['lnA']+cg[p]['slope'])*q['lA']+cg['vintage']*q['yb'])*cg[p]['smear'];lib=l['th_G'] if l else row[8].value*1029/1e5
        gi=r if big else st.median([r,R['use_heat'][p]['thG']/R['use_heat'][p]['AG'],lib])
    if u=='Federal':e=13.9  # national survey, Federal row (CBECS 2018 C14)
    te+=q['A']*e;tg+=q['A']*(h*gi+(1-h)*R['gas_nonheat'])
s=w['Step3_Unmeasured'];n=A['u3t'];print('independent recomputation: modelled kWh',round(te),'workbook',round(s.cell(n,18).value),'ratio',te/s.cell(n,18).value,'| therms',round(tg),round(s.cell(n,26).value),tg/s.cell(n,26).value)
calc({'on':0},'switch_off');calc({'yr':2025},'y2025');calc({'yr':2022},'y2022');calc({'gc':1},'gas_scaled');calc({'infra':3e9},'cap_low');calc({'gascom':1},'apt_gas_commercial')
# ---------- Path B: recomputed from pathB.json with separate code, then the switches
P=json.load(open(PBJ));S1=lambda k:w[A[k].replace('$','').split('!')[0]][A[k].replace('$','').split('!')[1]].value
CB={'College/university':'Education','Worship':'Religious worship','District government':'Public order and safety','Other and mixed use':'Public assembly','Office':'Office','K-12 school':'Education','Hospital and health':'Health care','Hotel':'Lodging','Retail':'Mercantile','Food service':'Food service','Warehouse':'Warehouse and storage','Federal':'Federal'}
sv={}
for r in w['Inputs'].iter_rows():
    if r[0].value in CB and r[1].value==CB[r[0].value] and isinstance(r[5].value,(int,float)):sv[r[0].value]=(r[5].value,r[8].value*1029/1e5)
gs=P['sample']['gas'];lib=lambda u,b,c:sum(s[c] for s in P['lib'] if s['use']==u and (b is None or s['band']==b))
def inten(u,b,path='B'):
    if u in('College/university','Worship','District government','Other and mixed use') or (path=='C' and u!='Multifamily'):return sv[u][0],sv[u][1]*gs
    k='Office' if u=='Federal' else u;b=b if lib(k,b,'models') else None;return lib(k,b,'kwh')/lib(k,b,'A'),lib(k,b,'th')/lib(k,b,'A')
ctl=P['eia861m']['2024'][1]+S1('c_mma')+S1('iuT');gct=S1('gC')-S1('gP')
def factors(path):
    e=sum(q['A']*inten(q['use'],q['band'],path)[0] for q in P['assessor']);g_=sum(q['A']*inten(q['use'],q['band'],path)[1] for q in P['assessor'] if q['use']!='Multifamily');return ctl/e,gct/g_
fB,fBg=factors('B');fC,fCg=factors('C');av=ctl/sum(q['A'] for q in P['assessor'])
M={}
for s in R['seg']:
    if s['n']:
        q=M.setdefault((s['use'],s['band']),[0,0,0]);q[0]+=s['A'];q[1]+=s['kwh'];q[2]+=s['th']
core=[k for k in M if k[0] in('Office','K-12 school','Hospital and health','Hotel','Retail','Food service','Warehouse')]
def sc(ks,f,i):
    t=sum(M[k][i] for k in ks);p={k:f(k)*M[k][0] for k in ks};return sum(p.values())/t-1,sum(abs(p[k]-M[k][i]) for k in ks)/t
bad=0
def eq(l,a,b):
    global bad
    ok=abs(a-b)<=1e-6*max(1,abs(a));bad+=not ok;print('  ',l,round(a,5),round(b,5),'ok' if ok else 'DIFFERS')
eq('factor electricity',fB,S1('bfn'));eq('factor gas',fBg,S1('bfgn'))
for ks,x in((core,''),(list(M),'_t')):
    for n,f in(('B',lambda k:inten(*k)[0]),('Bcal',lambda k:inten(*k)[0]*fB),('C',lambda k:inten(*k,'C')[0]),('Ccal',lambda k:inten(*k,'C')[0]*fC),('avg',lambda k:av)):
        a,b=sc(ks,f,1);eq('electricity '+n+x+' total',a,S1('b_'+n+x));eq('electricity '+n+x+' segment',b,S1('w_'+n+x))
    m=lambda k,z:1 if k[0]=='Multifamily' else z
    for n,f in(('B',lambda k:inten(*k)[1]),('Bcal',lambda k:inten(*k)[1]*m(k,fBg)),('C',lambda k:inten(*k,'C')[1]),('Ccal',lambda k:inten(*k,'C')[1]*m(k,fCg))):
        a,b=sc(ks,f,2);eq('gas '+n+x+' total',a,S1('bg_'+n+x));eq('gas '+n+x+' segment',b,S1('wg_'+n+x))
print('Path B recomputation:',bad,'differences')
def showB(ed,tag):
    w,g=calc(ed,tag);print('   active stock GWh',round(g('stockE'),1),'gas',round(g('stockG'),2),'factor',round(g('facR'),3),'class GWh',round(g('clsE'),1),'unexplained gas',round(g('unxG'),1),'combine gap',round(g('w8e'),1),round(g('w8g'),1),'needed',round(g('bfn'),3),round(g('bfgn'),3),'ComStock types error',round(g('b_B'),3),round(g('w_B'),3))
showB({'path':'B'},'pathB');showB({'path':'B','bvar':2},'pathB_library_area');showB({'path':'B','bon':0},'pathB_uncalibrated');showB({'path':'B','bgas':1},'pathB_gas_scaled');showB({'path':'B','bwx':1},'pathB_weather');showB({'path':'B','bpl':0},'pathB_plants_in');showB({'path':'B','bsc':0},'pathB_unscored')
