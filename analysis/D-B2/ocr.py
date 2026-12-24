"""OCR attachments whose PDF has no usable text layer (pdftoppm 170 dpi + tesseract)"""
import subprocess,glob,os,sys
from concurrent.futures import ThreadPoolExecutor
S="/tmp/claude-0/s/105343616819/scratchpad/";O=S+"data-B2/raw/ocr/"
def pg(a):
    f,b,i=a;im=f"{S}data-B2/img/{b}_{i}"
    subprocess.run(["pdftoppm","-r","170","-gray","-f",str(i),"-l",str(i),"-singlefile","-png",f,im],stderr=subprocess.DEVNULL)
    r=subprocess.run(["tesseract",im+".png","-","--psm","6"],capture_output=True,text=True,env={**os.environ,"OMP_THREAD_LIMIT":"1"}).stdout
    if os.path.exists(im+".png"): os.remove(im+".png")
    return r
for id in sys.argv[1:]:
    f=[x for r in('data-B2','data-B') for x in glob.glob(f"{S}{r}/raw/pdf/*__{id}.pdf")][0];b=os.path.basename(f)[:-4]
    n=int([l for l in subprocess.run(["pdfinfo",f],capture_output=True,text=True).stdout.split('\n') if l.startswith('Pages')][0].split()[1])
    with ThreadPoolExecutor(4) as e: t=list(e.map(pg,[(f,b,i) for i in range(1,n+1)]))
    open(O+b+'.txt','w').write('\f'.join(t));print(b,n,sum(map(len,t)),flush=True)
