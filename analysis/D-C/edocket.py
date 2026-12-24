"""List every public filing in a DC PSC docket. Usage: python3 -I edocket.py OUTDIR CASE [CASE...]"""
import sys,json,subprocess,time,urllib.parse
A="https://edocket.dcpsc.org/apis/api/Filing/GetFilings?"
out=sys.argv[1]
for case in sys.argv[2:]:
    rows=[];skip=0
    while True:
        q=urllib.parse.urlencode(dict(caseNumber=case,industryType="",startDate="",endDate="",orderByColumn="receivedDate",sortBy="DESC",isAdmin="false",recordsToSkip=skip,recordsToShow=200,keywords=""))
        for t in range(3):
            r=subprocess.run(["curl","-s","--max-time","90",A+q],capture_output=True,text=True).stdout
            try: d=json.loads(r);break
            except Exception: d=None;time.sleep(3)
        if not d: print(case,"FAIL",r[:200]);break
        rows+=d["resultsSet"];skip+=200
        if not d["resultsSet"] or skip>=d["totalRecords"]:break
    json.dump(rows,open(f"{out}/{case}.json","w"))
    print(case,d and d["totalRecords"],len(rows))
