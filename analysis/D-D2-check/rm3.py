import sys,re,html,subprocess,os,concurrent.futures as cf
sys.path.insert(0,'/home/user/community-energy-model-research/analysis/D-B')
import edk
seen={}
for q in ('Consumer Bill of Rights','customer information','privacy','Green Button','aggregated data','customer data','energy usage data','benchmarking'):
    r=edk.get('Filing/GetFilings',keywords=q,isExactMatch='true',searchThruPDF='false',isAdvanced='true',isAdmin='false',orderByColumn='receivedDate',sortBy='desc',recordsToSkip=0,recordsToShow=300)
    L=(r or {}).get('resultsSet') or []; print(q,(r or {}).get('totalRecords'),len(L))
    for x in L:
        d=x.get('docketNumber') or ''
        if re.search(r'RM3-|RM41|FC1130|FC1114|FC1056|FC1160|FC1163|FC945|FC1086|RM\d+|FC11\d\d',d) and not x.get('isConfidential') and x['filingId'] not in seen: seen[x['filingId']]=(x['rDate'][:10],d,re.sub(r'<[^>]+>|\s+',' ',html.unescape(x.get('description') or ''))[:100])
print(len(seen))
def one(fid):
    out=[]
    for a in (edk.atts(fid) or []):
        aid=a.get('attachmentId') or a.get('attachId') or a.get('id'); g=a.get('guidFilename') or a.get('attachmentFileName')
        if not aid or not g: return [('nokey',list(a.keys()))]
        p=f'rm3/{fid}_{aid}.pdf'
        if not os.path.exists(p): subprocess.run(['curl','-sL','--max-time','90','--max-filesize','20000000','-o',p,f'https://edocket.dcpsc.org/apis/api/Filing/download?attachId={aid}&guidFileName={g}'])
        t=subprocess.run(['pdftotext','-layout',p,'-'],capture_output=True,text=True,errors='ignore').stdout; open(p[:-3]+'txt','w').write(t)
        if re.search(r'34\W{0,3}1507',t): out.append((p,len(re.findall(r'34\W{0,3}1507',t))))
    return out
with cf.ThreadPoolExecutor(5) as ex:
    for fid,o in zip(seen,ex.map(one,seen)):
        if o: print(fid,seen[fid],o)
