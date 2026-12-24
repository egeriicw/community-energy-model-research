"""e-docket helper: list filings, attachments. Public API used by the web app."""
import json,subprocess,sys,urllib.parse,os,csv
A="https://edocket.dcpsc.org/apis/api/"
R="/tmp/claude-0/s/105343616819/scratchpad/data-B2/raw/"
def get(p,**q):
    u=A+p+"?"+urllib.parse.urlencode(q)
    for _ in range(3):
        o=subprocess.run(["curl","-sL","--max-time","120",u],capture_output=True).stdout
        try:return json.loads(o)
        except Exception: pass
    return None
def filings(n=1000,**q):
    d=dict(isAdmin="false",orderByColumn="receivedDate",sortBy="desc",recordsToSkip=0,recordsToShow=n,searchThruPDF="false");d.update(q)
    return get("Filing/GetFilings",**d)
def atts(fid): return get("Filing/getAttachmentsByFilingId",filingId=fid)
