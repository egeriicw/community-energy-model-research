"""usage: att.py filingId... : list + download public attachments"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import edk,json,subprocess
R=sys.argv[1]
for fid in sys.argv[2:]:
    a=edk.get("Filing/GetAttachmentsByFilingId",{"filingId":fid})
    for x in (a if isinstance(a,list) else a.get("resultsSet") or a.get("data") or [a]):
        i=x.get("attachmentId") or x.get("attachId") or x.get("id"); g=x.get("guidFilename") or x.get("attachment") or x.get("guidFileName") or x.get("fileName")
        if not g or "." not in g: print(fid,"NOFILE",json.dumps(x)[:300]); continue
        u=f"https://edocket.dcpsc.org/apis/api/Filing/download?attachId={i}&guidFileName={g}"
        o=f"{R}/{fid}_{i}.{g.split('.')[-1]}"
        if not os.path.exists(o): subprocess.run(["curl","-sL","--max-time","400","-o",o,u])
        print(fid,os.path.getsize(o),x.get("filename") or json.dumps(x)[:300],u,flush=True)
