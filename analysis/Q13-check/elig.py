import tarfile,csv,io,collections
csv.field_size_limit(10**9)
def rd(s,u):
    t=tarfile.open(f'md/{s}_{u}.csv.gz','r:gz'); m=t.next()
    r=csv.reader(io.TextIOWrapper(t.extractfile(m),encoding='utf-8')); h=next(r); return h,[x for x in r]
K=['bldg_id','weight','applicability','in.geometry_building_type_recs','in.vintage','in.heating_fuel']
out={}
for s,u in [('DC',0),('DC',4),('DC',5),('DC',9),('DC',26),('MD',0),('VA',0)]:
    h,R=rd(s,u)
    if (s,u)==('DC',0): print([x for x in h if x.startswith('in.') and any(k in x for k in('vintage','building_type','heating_fuel','duct','shared','hvac'))])
    ix=[h.index(k) for k in K]; D=[[r[i] for i in ix] for r in R]; out[s,u]=D
    tr=[d for d in D if d[2].lower()=='true']; W=sum(float(d[1]) for d in D)
    print(s,u,'rows',len(D),'applicable',len(tr),'weighted %',round(100*sum(float(d[1]) for d in tr)/W,1))
def tab(D,k): 
    c=collections.defaultdict(lambda:[0,0,0,0])
    for d in D:
        w=float(d[1]);a=d[2].lower()=='true';e=c[d[k]];e[0]+=1;e[1]+=a;e[2]+=w;e[3]+=w*a
    for x,e in sorted(c.items(),key=lambda z:-z[1][0]): print('  ',x,e[0],e[1],f'{100*e[3]/e[2]:.0f}%')
for u in (4,9,26):
    print('DC upgrade',u); tab(out['DC',u],3); tab(out['DC',u],5)
def old(v): return v in('<1940','1940s')
for s in('DC','MD','VA'):
    c=collections.Counter((d[3],'pre50' if old(d[4]) else 'post80' if d[4][:4] in('1980','1990','2000','2010','2020') else '50-79') for d in out[s,0]); print(s); [print('  ',k,n) for k,n in sorted(c.items()) if n>15]
D={d[0]:d for d in out['DC',4]}
print('HP-eligible pre50 SFA DC',sum(1 for d in out['DC',4] if d[3]=='Single-Family Attached' and old(d[4])))
h,R=rd('MD',4); ix=[h.index(k) for k in K]; M=[[r[i] for i in ix] for r in R]; print('MD hp rows',len(M),'pre50 SFA',sum(1 for d in M if d[3]=='Single-Family Attached' and old(d[4])))
b=collections.Counter(d[5] for d in out['DC',0]); print(b)
h,R=rd('DC',0); a=h.index('in.hvac_heating_type'); e={d[0] for d in out['DC',4]}; f=h.index('in.heating_fuel'); i=h.index('bldg_id'); print(collections.Counter((r[f],r[a],r[i] in e) for r in R).most_common(14))
v=h.index('in.vacancy_status') if 'in.vacancy_status' in h else None; print(v and collections.Counter(r[v] for r in R))
