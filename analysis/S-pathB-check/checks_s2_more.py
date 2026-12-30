"""Two further tests for S2: a better-built survey rival from CBECS 2018 microdata, and a robustness look at the 2018 same-year test.
Usage: python3 -I checks_s2_more.py cbecs2018_final_public.csv S2.xlsx RAWDIR com.parquet res.csv.gz"""
import sys,io,runpy,tempfile,os,numpy as np,pandas as pd,openpyxl
cb,x2,RAW,cf,rf=sys.argv[1:6]
q=pd.read_csv(cb,low_memory=False);q=q[q.ELCNS.notna()]
P={'Office':q.PBA==2,'K-12 school':(q.PBA==14)&~q.PBAPLUS.isin([27]),'Hospital and health':q.PBA.isin([8,16]),'Hotel':q.PBA==18,'Retail':q.PBA.isin([25,23,24,6]),'Warehouse':q.PBA.isin([5,11])}
W=openpyxl.load_workbook(x2,data_only=True)['PathB_Score'];M={(r[0],r[1]):(r[4],r[5]) for r in W.iter_rows(min_row=15,max_row=26,values_only=True)}
bd={'25,000-50,000':(25000,50000),'50,000 and over':(50000,1e12)}
def rate(m):
  a=q[m];return float((a.ELCNS*a.FINALWT).sum()/(a.SQFT*a.FINALWT).sum()),len(a)
for lab,ex in(('nation, by type',np.ones(len(q),bool)),('nation, type x size',None),('South Atlantic, by type',q.CENDIV==5),('South Atlantic, type x size',None)):
  T=E=S=0;o=[]
  for (u,b),(A,e) in M.items():
    m=P[u]
    if 'South' in lab:m=m&(q.CENDIV==5)
    if 'size' in lab:m=m&(q.SQFT>=bd[b][0])&(q.SQFT<bd[b][1])
    k,n=rate(m)
    if n<10:k,n=rate(P[u]&(q.SQFT>=bd[b][0])&(q.SQFT<bd[b][1]))
    o.append('%s %s %.1f n%d'%(u[:6],b[:2],k,n));T+=k*A;S+=e;E+=abs(k*A-e)
  print(lab,'total %+.3f weighted error %.3f'%(T/S-1,E/S),'|','; '.join(o))
sys.argv=['x',RAW,cf,rf,tempfile.mkdtemp()+'/a.json'];so=sys.stdout;sys.stdout=io.StringIO();G=runpy.run_path(os.path.dirname(os.path.abspath(__file__))+'/../S-S2/2_aggregate.py');sys.stdout=so
b=G['b'];b=b[(b.why=='')&(b.A>=5e4)];b['k']=b.kwh/b.A
for u in('Office','Hotel','Hospital and health','K-12 school'):
  z=b[b.use==u];print(u,{int(y):(len(g),round(g.k.median(),2),round(g.kwh.sum()/g.A.sum(),2),round(g.kwh.nlargest(10).sum()/g.kwh.sum(),2)) for y,g in z.groupby('REPORTINGYEAR')},'(n, median, area-weighted, share of ten largest)')
o=b[b.use=='Office'];p=o.pivot_table(index='PID',columns='REPORTINGYEAR',values=['kwh','A']);z=p[[('kwh',2018),('kwh',2024),('A',2018),('A',2024)]].dropna();z=z[(z['A',2018]/z['A',2024]).between(.95,1.05)];print('matched offices, area within 5%%: n %d; kWh ratio %.3f; median building ratio %.3f; 2018 intensity %.2f'%(len(z),z['kwh',2024].sum()/z['kwh',2018].sum(),(z['kwh',2024]/z['kwh',2018]).median(),z['kwh',2018].sum()/z['A',2018].sum()))
