"""Public DC PSC e-docket search. usage: edk.py key=value ... ; prints filings"""
import sys,json,urllib.parse,subprocess
B="https://edocket.dcpsc.org/apis/api/"
def get(path,p):
    u=B+path+"?"+urllib.parse.urlencode(p)
    r=subprocess.run(["curl","-sL","--max-time","110",u],capture_output=True).stdout
    try: return json.loads(r)
    except Exception: print("BAD",u,r[:300]); return {}
def search(n=50,skip=0,**k):
    p=dict(industryType="",startDate="",endDate="",orderByColumn="receivedDate",sortBy="DESC",recordsToSkip=skip,recordsToShow=n,keywords="",isAdmin="false",caseNumber="",companyIndividual="",caseTypeId="",itemNumber="",orderNumber="",filingTypeId="",isOrder="false",isExactMatch="false",searchThruPDF="false")
    p.update(k); return get("Filing/GetFilings",p)
if __name__=="__main__":
    k=dict(a.split("=",1) for a in sys.argv[1:]); n=int(k.pop("n",50))
    d=search(n,**k); 
    if "raw" in k: print(json.dumps(d)[:3000])
    print(d.get("totalRecords"))
    import re
    for f in d.get("resultsSet") or []:
        print(f.get("filingId"),f.get("docketNumber"),str(f.get("receivedDate"))[:10],"|",f.get("companyName") or f.get("companyIndividual"),"|",re.sub("<[^>]+>","",str(f.get("description")))[:260].replace("\n"," "))
