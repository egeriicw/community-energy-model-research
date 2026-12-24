"""Compare map-implied substation peak (rating - capacity) with ACR Attachment A actual/forecast tables."""
import re,csv,sys,statistics as S
M={'133':'12th & Irving Sub. 133','124':'22nd St. Sub. 124','136':'Alabama Ave. Sub. 136','7':'Benning Sub. 7','25':'Champlain Sub. 25','74':'F Street Sub. 74','10':'Florida Ave. Sub. 10','190':'Fort Slocum Sub. 190','12':'Georgetown Sub. 12-13kV','38':'Harrison Sub. 38','13':'Harvard Sub. 13','197':'I St. Sub. 197','21':'L St. Sub. 21','77':'Little Falls Sub. 77','230':'Mt. Vernon Sub. 230','168':'Naval Research Lab Sub. 168','161':'New Jersey Ave Sub. 161','117':'Ninth St. Sub. 117','212':'Northeast Sub. 212','2':'O St. Sub 2','18':'Southwest Sub. 18','27':'Takoma Sub. 27','52':'Tenth St Sub. 52','129':'Van Ness Sub.129','223':'Waterfront Sub. 223'}
sub={r['substation']:r for r in csv.DictReader(open(sys.argv[1]))}
for path in sys.argv[2:]:
    t=open(path).read()
    for name,n in(('Historical District of Columbia Loads',6),('Forecasted District of Columbia Loads',10)):
        p=t.rfind(name); block=t[p:p+14000].split('\n'); yrs=None;d={}
        for l in block:
            m=re.findall(r'\b20[1-3]\d\b',l)
            if 'Sub. Number' in l and len(m)==n: yrs=m
            m=re.match(r'^\s+(\d+)(?: \((?:13|13\.8) ?kV\))?((?:\s+\d+\.\d){%d})\s*$'%n,l)
            if m and m[1] in M and m[1] not in d: d[m[1]]=list(map(float,m[2].split()))
            if 'DC TOTAL' in l: break
        print('\n',path.split('/')[-1],name,len(d),yrs)
        for i,y in enumerate(yrs):
            e=[(float(sub[M[k]]['implied_substation_peak_mw'])-v[i],k) for k,v in d.items() if v[i]>0]
            print(y,'n',len(e),'mean abs diff',round(S.mean(abs(a) for a,_ in e),2),'median',round(S.median(abs(a) for a,_ in e),2),'within 1:',sum(abs(a)<=1 for a,_ in e),'sum map',round(sum(float(sub[M[k]]['implied_substation_peak_mw']) for _,k in e),1),'sum ACR',round(sum(d[k][i] for _,k in e),1))
            if '--detail' in ''.join(sys.argv[0:1]) or (y=='2027' and '221776' in path): print([(k,round(a,2)) for a,k in e if abs(a)>.06])
