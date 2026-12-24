import json,glob,subprocess,sys,os,concurrent.futures as cf
m={}
for f in glob.glob('*.json')+['/tmp/claude-0/s/105343616819/scratchpad/data-D/raw/all_filings.json','/tmp/claude-0/s/105343616819/scratchpad/data-D/raw/pepco_old.json']:
    d=json.load(open(f)); d=d if isinstance(d,list) else d.get('resultsSet',[])
    for r in d: m[str(r['attachmentId'])]=r['attachment']
def go(i):
    p=f'{i}.pdf'
    if not os.path.exists(p) or os.path.getsize(p)<2500:
        subprocess.run(['curl','-sL','--max-time','240',f'https://edocket.dcpsc.org/apis/api/Filing/download?attachId={i}&guidFileName={m[i]}','-o',p])
    subprocess.run(['pdftotext','-layout',p],stderr=subprocess.DEVNULL)
    t=open(f'{i}.txt',errors='replace').read() if os.path.exists(f'{i}.txt') else ''
    return i,os.path.getsize(p),t.count('\f'),len(t)
with cf.ThreadPoolExecutor(6) as ex:
    for x in ex.map(go,sys.argv[1:]): print(*x)
