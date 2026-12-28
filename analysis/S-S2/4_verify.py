"""Verify the recalculated workbook: no errors, independent recomputation, and switch tests.
Usage: python3 -I 4_verify.py built.xlsx agg.json agg_addr.json WORKDIR (needs LibreOffice)"""
import sys,json,math,statistics as st,subprocess,os,openpyxl
SRC,AG,AD,W=sys.argv[1:5];R=json.load(open(AG));A=json.load(open(AD))
def calc(edits,tag):
    w=openpyxl.load_workbook(SRC)
    for k,v in edits.items():
        s,c=A[k].replace('$','').split('!');w[s][c]=v
    p=f'{W}/{tag}.xlsx';w.save(p);os.makedirs(f'{W}/c',exist_ok=True);subprocess.run(['soffice','--headless','--convert-to','xlsx','--outdir',f'{W}/c',p],capture_output=True);w=openpyxl.load_workbook(f'{W}/c/{tag}.xlsx',data_only=True)
    e=sum(1 for s in w for r in s.iter_rows() for c in r if isinstance(c.value,str) and c.value.startswith(('#','Err:')))
    g=lambda k:w[A[k].replace('$','').split('!')[0]][A[k].replace('$','').split('!')[1]].value
    ch=[(r[0].value[:70],r[4].value) for r in w['Checks'].iter_rows(min_row=4,max_row=60) if str(r[4].value).startswith(('FAIL','FLAG'))]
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
