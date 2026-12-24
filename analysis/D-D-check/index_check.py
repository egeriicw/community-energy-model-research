"""Independent pull: every filing by every filer, small windows (days), for sample months; and by docket for sample dockets. Compare with lane D index."""
import json,subprocess,urllib.parse,csv,collections,re,datetime,sys
B="https://edocket.dcpsc.org/apis/api/Filing/GetFilings?"
def q(**k):
    d=dict(isAdmin='false',orderByColumn='receivedDate',sortBy='asc',recordsToSkip=0,recordsToShow=1000,searchThruPDF='false');d.update(k)
    for _ in range(4):
        r=subprocess.run(['curl','-sL','--max-time','120',B+urllib.parse.urlencode(d)],capture_output=True,text=True).stdout
        try: return json.loads(r)
        except Exception: last=r[:200]
    print('FAIL',k,last); return {'resultsSet':[]}
if __name__=='__main__':
    I=list(csv.DictReader(open("/home/user/community-energy-model-research/data/pepco-public/D/pepco-filings-index.csv")))
    ids={r['filing_id'] for r in I}
    x=q(startDate='05/01/2024',endDate='05/03/2024'); print({k:v for k,v in x.items() if k not in('resultsSet','recordIds')})
    def cmp(name,got,mine):
        P=[f for f in got.values() if re.search('potomac elec|pepco',(f.get('companyOrIndividual') or '')+'',re.I)]
        pi={str(f['filingId']) for f in P}
        print(name,'all filings',len(got),'Pepco as filer',len(pi),'in index',len(mine),'missing from index',sorted(pi-mine),'extra',sorted(mine-pi))
        print('  filer spellings',collections.Counter(f.get('companyOrIndividual') for f in P))
        print('  others mentioning Pepco:',[(f['filingId'],f.get('companyOrIndividual'),re.sub('<.*?>','',f['description'])[:80]) for f in got.values() if str(f['filingId']) not in pi and re.search('pepco|potomac electric|PHI ',f['description'],re.I)][:60])
    for y,m,n in((2024,5,31),(2025,10,31),(2026,3,31)):
        got={};rep=0
        for a in range(1,n+1):
            b=a; r=q(startDate=f'{m:02d}/{a:02d}/{y}',endDate=f'{m:02d}/{b:02d}/{y}')
            c=[v for k,v in r.items() if isinstance(v,int)]; rep+=max(c or [0])
            for f in r['resultsSet']: got[f['filingId']]=f
        print('reported',rep); cmp(f'{y}-{m}',got,{r['filing_id'] for r in I if r['date'].startswith(f'{y}-{m:02d}')})
    for c in ('FC1156','FC1171','FC1050'):
        got={}
        for s in (0,):
            r=q(caseNumber=c,recordsToSkip=s,startDate='01/01/2024',endDate='12/24/2026')
            for f in r['resultsSet']: got[f['filingId']]=f
        got={k:f for k,f in got.items() if re.search(c+r'(\D|$)',f['docketNumber'])}
        cmp(c,got,{r['filing_id'] for r in I if c in r['cases'].split(';')})
