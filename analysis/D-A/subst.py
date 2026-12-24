import re,glob,subprocess,csv,sys
R=sys.argv[1]; O=sys.argv[2]
V={'2015':'54919','2016':'59862','2017':'63901','2018':'78952','2021':'126064','2022':'167027','2024':'202348','2025':'220297','2026':'239935'}
num=lambda s: float(s.replace(',',''))
def pages(fid):
    return open(glob.glob(f'{R}/{fid}_*.txt')[0]).read().split('\f')
prev=[];cust=[];hist=[];fc=[];chk=[]
def subkey(line):
    m=re.match(r"\s*(Sta\.? ?['‘’\"]?B['‘’\"]?|\d{1,3}(?:-\d)?)\s*(\([^)]*\))?\s+(.*)$",line)
    if not m: return None
    s=m.group(1); s='B' if 'B' in s else s
    return s,(m.group(2) or '').strip('()').replace(' ',''),m.group(3)
for v,fid in V.items():
    pp=pages(fid)
    for i,p in enumerate(pp):
        if not re.search(r'KVLEV|Loads in Mega',p) and len(re.findall(r'Ward \d +Sub\. Number',p))<2: continue
        kind='cust' if 'KVLEV' in p else None
        years=None; ward=None; tot={}; tab=None
        lines=p.split('\n')
        for L in lines:
            if kind=='cust':
                ys=re.findall(r'\b(20[0-2]\d)\b(?! *-)',re.split(r'20\d\d *- *20\d\d',L)[0])
                if len(ys)>=5 and years is None: years=ys[:6]
            else:
                pass
            m=re.search(r'Ward (\d)',L)
            if m and 'ubtotal' not in L:
                ward=m.group(1)
            if kind!='cust':
                ys=re.findall(r'\b(20[0-3]\d)\b',L)
                if len(ys)>=5 and 'Attach' not in L: years=ys
            if not years: continue
            n=len(years)
            if re.search(r'ubtotal|DC TOTAL|DC Total',L):
                body=re.split(r'Avg',re.sub(r'.*?(ubtotal *[-–]? *Ward *\d|DC TOTAL|DC Total)','',L))[0]
                x=[num(a) for a in re.findall(r'(?<![\d.])-?[\d,]+(?:\.\d+)?(?!%|[\d.]*%)',body)]
                tot['W'+ward if 'ubtotal' in L else 'DC']=x[:n*3 if kind=='cust' else n]; continue
            k=subkey(L)
            if not k or ward is None: continue
            s,note,rest=k
            x=[num(a) for a in re.findall(r'(?<![\d.])[\d,]+(?:\.\d+)?(?!%)',rest) if re.search(r'\d',a)]
            if kind=='cust':
                if len(x)<n*3+1: continue
                kv=x[0]; x=x[1:1+n*3]
                for j,y in enumerate(years):
                    cust.append([f'ACR{v}',i+1,ward,s,note,kv,y,int(x[3*j]),int(x[3*j+1]),int(x[3*j+2])])
            else:
                if len(x)<n: continue
                t=prev if 'reviously Forecasted' in p else hist if int(years[-1])<int(v) else fc
                tab=t
                for j,y in enumerate(years): t.append([f'ACR{v}',i+1,ward,s,note,y,x[j]])
        # checks
        if years:
            rows=[r for r in (cust if kind=='cust' else (tab or [])) if r[0]==f'ACR{v}' and r[1]==i+1]
            for j,y in enumerate(years):
                if kind=='cust':
                    s=sum(r[9] for r in rows if r[6]==y); T=tot.get('DC'); T=T[3*j+2] if T and len(T)>=3*j+3 else None
                else:
                    s=round(sum(r[6] for r in rows if r[5]==y),1); T=tot.get('DC'); T=T[j] if T and len(T)>j else None
                chk.append((v,i+1,kind or ('prev' if tab is prev else 'load'),y,len([r for r in rows if y in r]),s,T,None if T is None else round(s-T,1)))
sys.path.insert(0,sys.argv[3]); import transcribed as T
for v,pg,tx,tt,y0 in (('2023','267-268',T.FC23,T.T23,2023),('2020','24-25',T.FC20,T.T20,2020)):
    rr=[l.split('|') for l in tx.split('\n')]; tt=[float(a) for a in tt.split()]
    for j in range(10):
        s=round(sum(float(r[2].split()[j]) for r in rr),1); chk.append((v,pg,'load',y0+j,len(rr),s,tt[j],round(s-tt[j],1)))
        for r in rr: fc.append([f'ACR{v}',pg,r[0],r[1],'transcribed from image',y0+j,float(r[2].split()[j])])
# combine split pages (wards 1-4 on one page, 5-8 on the next)
g={}
for v,pg,k,y,n,s,T_,d in chk:
    a=g.setdefault((v,k,y,'fc' if int(y)>=int(v) else 'hist'),[0,None,0]); a[0]+=s; a[2]+=n
    if T_ is not None: a[1]=T_
for r in prev: fc.append(['ACR2010 as reprinted in ACR2015']+r[1:])
bad=0
for k,a in sorted(g.items(),key=str):
    ok=a[1] is not None and abs(a[0]-a[1])<=0.35
    bad+=not ok
    if not ok: print('CHECK',k,round(a[0],1),a[1],a[2])
print('year-columns checked',len(g),'not matching',bad)
def w(n,h,r):
    with open(f'{O}/{n}','w',newline='') as f: c=csv.writer(f); c.writerow(h); c.writerows(r)
w('substation_customers.csv',['source_id','pdf_page','ward_of_substation','substation_no','note','kv','year','residential','commercial','total'],cust)
w('substation_peak_history.csv',['source_id','pdf_page','ward_of_substation','substation_no','note','year','peak_mva'],hist)
w('substation_peak_forecast.csv',['source_id','pdf_page','ward_of_substation','substation_no','note','year','forecast_mva'],fc)
print(len(cust),len(hist),len(fc))
