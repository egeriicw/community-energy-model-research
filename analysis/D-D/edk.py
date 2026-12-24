"""DC PSC e-docket public read endpoints. Confidential filings are never downloaded."""
import json,subprocess,urllib.parse,re,html,os,time
A="https://edocket.dcpsc.org/apis/api/"
R=os.environ.get("EDK_RAW","/tmp/claude-0/s/105343616819/scratchpad/data-D/raw/")
def get(p,**q):
    u=A+p+"?"+urllib.parse.urlencode(q)
    for i in range(3):
        o=subprocess.run(["curl","-sL","--max-time","120",u],capture_output=True).stdout
        try:return json.loads(o)
        except Exception: time.sleep(1+i)
    print("FAIL",u,o[:200])
def filings(n=1000,**q):
    d=dict(isAdmin="false",orderByColumn="receivedDate",sortBy="desc",recordsToSkip=0,recordsToShow=n,searchThruPDF="false");d.update(q)
    return get("Filing/GetFilings",**d)
def atts(fid): return get("Filing/getAttachmentsByFilingId",filingId=fid) or []
def clean(s): return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',s or ''))).strip()
def url(a): return f"{A}Filing/download?attachId={a['attachmentId']}&guidFileName={a['guidFilename']}"
