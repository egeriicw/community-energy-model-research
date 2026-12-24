"""download public attachments for filings matching a description keyword; args: outdir keyword docket-prefix"""
import sys,subprocess,os;sys.path.insert(0,"/tmp/claude-0/s/105343616819/scratchpad/data-B/code")
import edk
o,q,px=sys.argv[1:4];os.makedirs(o,exist_ok=True)
for x in edk.filings(40,keywords=q)['resultsSet']:
    if x['isConfidential'] or not x['docketNumber'].startswith(px): continue
    for a in edk.atts(x['filingId']) or []:
        i=a.get('attachmentId') or a.get('attachId');g=a.get('guidFilename') or a.get('guidFileName')
        f=f"{o}/{x['docketNumber'].split(',')[0].replace(' ','')}__{i}.pdf"
        subprocess.run(['curl','-sL','--max-time','90','-o',f,f"{edk.A}Filing/download?attachId={i}&guidFileName={g}"])
        subprocess.run(['pdftotext','-layout',f,f[:-3]+'txt'],stderr=subprocess.DEVNULL)
        print(x['rDate'][:10],x['docketNumber'],i,g,a.get('pageCount'),os.path.getsize(f),flush=True)
