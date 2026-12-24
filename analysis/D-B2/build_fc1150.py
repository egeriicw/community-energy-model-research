"""Formal Case 1150 tables (2017-18): large-customer billing 2016, demand at class peak, MMA usage distribution, hourly totals"""
import sys,re,csv,collections; sys.path.insert(0,'/tmp/claude-0/s/105343616819/scratchpad/data-B2/code')
from hcnca import rows
OUT='/home/user/community-energy-model-research/data/pepco-public/B2/'
RAW='/tmp/claude-0/s/105343616819/scratchpad/data-B2/raw/txt/'
M='Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()
def W(n,h,r):
    with open(OUT+n,'w',newline='') as f: w=csv.writer(f);w.writerow(h);w.writerows(r)
    print('wrote',n,len(r))
def grab(pages,cols):
    out={}
    for p in pages:
        for y,c in rows(p):
            d={}
            for a,b,t in c:
                m=re.match(r'^([-‐]?\d[\d.]*%?)(Page\d+)?$',t)
                if not m: continue
                for n,e in cols.items():
                    if abs(b-e)<1.6: d[n]=m.group(1).replace('‐','-')
            if d and y>50: out[p,round(y/3)]=d
    return out
def near(D,p,y):
    for k in (0,1,-1):
        if (p,y+k) in D: return D[p,y+k]
    return {}
f=lambda x: float(x) if x not in(None,'') else None
if __name__=='__main__':
    A=grab(range(3,7),dict(zip(['id']+M[:6],[174,266,316,367,418,469,519])))
    B=grab(range(7,11),dict(zip(M[6:]+['tot','id'],[99,150,201,252,303,353,417,542])))
    C=grab(range(25,128),dict(zip(['id']+M[:11],[171.5,221.5,271.5,322,372,422,472,522,572,622,673,723])))
    D=grab(range(128,231),dict(zip(['Dec','tot','id']+['kw'+m for m in M[:8]],[99,149,322,372,422,472,522,572,622,673,723])))
    for p in (11,15,231): 
        r=rows(p); print(p,[(round(b),t) for a,b,t in r[8][1]],[(round(b),t) for a,b,t in r[6][1]])
    recs=[]
    b={d['id']:d for d in B.values() if 'id' in d}
    a={d['id']:d for d in A.values() if 'id' in d}
    dd={d['id']:d for d in D.values() if 'id' in d}
    ce={d['id']:d for d in C.values() if 'id' in d}
    print(len(a),len(b),len(ce),len(dd), sorted(set(range(1,3469))-{int(i) for i in ce}))
    for i in sorted(a,key=int): recs.append(['GT-3A',i]+[f(a[i].get(m)) for m in M[:6]]+[f(b[i].get(m)) for m in M[6:]]+[f(b[i].get('tot'))])
    for i in sorted(ce,key=int): recs.append(['GT-LV',i]+[f(ce[i].get(m)) for m in M[:11]]+[f(dd[i].get('Dec'))]+[f(dd[i].get('tot'))])
    bad=[r[:2]+[sum(x or 0 for x in r[2:14]),r[14]] for r in recs if abs(sum(x or 0 for x in r[2:14])-(r[14] or 0))>2]
    print('rows not adding to printed grand total',len(bad),bad[:5])
    for c in('GT-3A','GT-LV'):
        print(c,{m:round(sum(r[2+k] or 0 for r in recs if r[0]==c)) for k,m in enumerate(M)},sum(r[14] or 0 for r in recs if r[0]==c))
    fmt=lambda x:'' if x is None else int(x) if x==int(x) else x
    # kW Jan-Aug for GT-LV
    W('large_customer_monthly_kwh_2016.csv',['rate_schedule','customer_number_in_source']+['kwh_'+m.lower() for m in M]+['kwh_total_printed','kwh_total_excluding_april','april_equals_july','source_id'],
      [r[:2]+[fmt(x) for x in r[2:15]]+[fmt((r[14] or 0)-(r[5] or 0)),int(r[5] is not None and r[5]==r[8]),'B2-05'] for r in recs])
    # bands; GT-LV annualised on 11 months because April repeats July
    ed=[0,1,25000,50000,100000,250000,500000,1000000,2500000,5000000,10000000,25000000,1e12]
    out=[]
    for c in('GT-3A','GT-LV'):
        v=[]
        for r in recs:
            if r[0]!=c: continue
            t=r[14] or 0
            if c=='GT-LV': t=(t-(r[5] or 0))*12/11
            v.append(t)
        T=sum(v);n=len(v)
        for lo,hi in zip(ed,ed[1:]):
            s=[x for x in v if (x<hi if lo==0 else lo<=x<hi)]
            out.append(['2016',c,'zero or negative' if lo==0 else lo,'' if hi>1e11 or lo==0 else int(hi),len(s),round(100*len(s)/n,2),round(sum(s)),round(100*sum(s)/T,2),'B2-05'])
        v.sort();print(c,n,'median',v[n//2],'mean',T/n,'top10% share',sum(v[-n//10:])/T,'top1%',sum(v[-n//100:])/T,'max',v[-1])
    W('large_customer_annual_kwh_bands_2016.csv',['year','rate_schedule','annual_kwh_from','annual_kwh_below','customers','percent_of_customers','kwh','percent_of_kwh','source_id'],out)
    # attachment B
    t=open(RAW+'DR1150-19__77714.txt',errors='ignore').read().replace('‐','-').split('\f')
    g=collections.defaultdict(list);left=0
    for p in t[440:]:
        x=' '.join(re.sub(r'FC 1150|HCNCA DR 2-1|Attachment B|Page\s*\d+\s*of\s*738|TDSPCODE|JURIS|CUSTCODE|UIDSERVICEPOINT|OPERATINGDATE|HOUR|KW',' ',p).split())
        q=re.findall(r'PEPCO DC D-(\S+) \d{7} (\d+-\w{3}-16) (\d{1,2}) ([\d.,-]+)',x);left+=x.count('PEPCO')-len(q)
        for c,d,h,k in q: g[c,d,h].append(float(k.replace(',','')))
    o=[]
    for (c,d,h),v in sorted(g.items(),key=lambda z:(z[0][0],M.index(z[0][1].split('-')[1]))):
        v.sort();n=len(v);q=lambda p:v[min(n-1,int(p*n))]
        o.append([c,d,h,n,round(sum(v),1),round(sum(v)/n,2),q(.1),q(.25),q(.5),q(.75),q(.9),v[-1],'B2-06'])
    print('unparsed lines',left,o[6],o[-6])
    W('large_customer_demand_at_class_peak_2016.csv',['rate_schedule','class_peak_date','class_peak_hour','service_points','class_kw','mean_kw','p10_kw','p25_kw','median_kw','p75_kw','p90_kw','max_kw','source_id'],o)
    # MMA per unit distribution
    P=open(RAW+'FC1150-1__76974.txt',errors='ignore').read().split('\f')
    o=[]
    for p in range(1315,1320):
        for l in P[p-1].split('\n'):
            m=re.match(r'\s*([<>]?\d[\d,]*)\s+([\d.]+)%\s+([\d.]+)%\s+([\d.]+)%\s*$',l)
            if m:
                for y,v in zip((2014,2015,2016),m.groups()[1:]): o.append([y,m[1].replace(',',''),float(v),p,'B2-03'])
    for y in(2014,2015,2016): 
        s=[r for r in o if r[0]==y]; print('MMA bands',y,len(s),round(sum(r[2] for r in s),1),'<=390:',round(sum(r[2] for r in s if r[1][0]!='>' and int(r[1].strip('<'))<400),1), '<=640',round(sum(r[2] for r in s if r[1][0]!='>' and int(r[1].strip('<'))<=640),1))
    W('master_metered_units_by_usage_band_2014_2016.csv',['year','avg_monthly_kwh_per_unit','percent_of_units','pdf_page','source_id'],o)
    o=[];
    for p in range(1320,1338):
        for l in P[p-1].split('\n'):
            m=re.match(r'\s*(\d+)\s+([\d,]+|-|‐)\s*$',l)
            if m: o.append([int(m[1]),0 if m[2] in'-‐' else int(m[2].replace(',','')),p,'B2-03'])
    u=sum(r[0] for r in o);print('MMA accounts',len(o),'units',u,'weighted kWh/unit',sum(r[0]*r[1] for r in o)/u,'accounts <640',sum(r[1]<640 for r in o)/len(o), 'units<100',sum(r[0] for r in o if r[1]<100)/u)
    ex=[l for p in range(1320,1338) for l in P[p-1].split('\n') if re.search(r'\d',l) and not re.match(r'\s*(\d+)\s+([\d,]+|-|‐)\s*$',l) and 'Page' not in l and 'PEPCO' not in l];print('unparsed',ex[:5])
    W('master_metered_accounts_units_and_usage.csv',['dwelling_units_on_account','avg_monthly_kwh_per_unit','pdf_page','source_id'],o)
