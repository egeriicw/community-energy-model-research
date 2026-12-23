"""Red team 3. Is the size regression safe under 25,000 sq ft? Several years; leave-largest-out. No 2025 values used.
Usage: python3 -I r2_small.py s4_place_holdout.py bench.json com0.parquet DC_upgrade0.csv.gz"""
import sys
src=open(sys.argv[1]).read().split("print('=== same year 2024")[0];sys.argv=[sys.argv[0]]+sys.argv[2:];exec(src)
def prep(y):
  q=yr(y);vc=q['T'].value_counts();kp=set(vc[vc>=15].index);q['T2']=q['T'].where(q['T'].isin(kp),'Other');q['yb']=q.YEARBUILT.fillna(q.YEARBUILT.median());q['lA']=np.log(q.A);return q
for y in(2022,2023,2024):
  q=prep(y);cols=sorted(set(q.T2))
  for lo in(50000,25000):
    b,s=q[q.A>=lo],q[q.A.between(10000,24999.99)];o=[]
    for k in('type','library','size_reg'):
      p=pred(b,s,k);r=p/s.el.values;keep=s.el.rank(ascending=False).values>5
      o.append('%s total %+.2f, without 5 largest users %+.2f, median building %+.2f'%(k,p.sum()/s.el.sum()-1,p[keep].sum()/s.el[keep].sum()-1,np.median(r)-1))
    print(y,'train >=%d'%lo,'n',len(s),'|',' | '.join(o))
  if y==2024:print(q[q.A.between(10000,24999.99)]['T'].value_counts().head(8).to_dict())
