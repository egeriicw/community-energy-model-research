import pickle,csv
ann=pickle.load(open('/tmp/claude-0/s/105343616819/scratchpad/check-DB2-DD2/ann.pkl','rb'))
import subprocess,re
f='/tmp/claude-0/s/105343616819/scratchpad/data-B2/raw/pdf/DR1150-19__77714.pdf'
P=subprocess.run(['pdftotext','-layout','-f','1','-l','440',f,'-'],capture_output=True,text=True).stdout.replace('‐','-').split('\f')
rows=[]
for i,p in enumerate(P,1):
    for l in p.split('\n'):
        if re.search(r'\b\d{10,11}\b',l):
            pre=re.split(r'\b\d{10,11}\b',l)[0]; rows.append((i,[float(x) for x in re.findall(r'(-?[\d.]+)%',pre)]))
T=list(csv.DictReader(open('/home/user/community-energy-model-research/data/pepco-public/B2/large_customer_monthly_kwh_2016.csv')))
for cls,sel in(('GT-3A',[r for r in rows if r[0]<100]),('GT-LV',[r for r in rows if r[0]>=100])):
    t=[r for r in T if r['rate_schedule']==cls]; print(cls,len(sel),len(t))
    # test: December kWh zero <-> December load factor zero, aligned vs shifted by one row
    for sh in(0,1,5,50):
        n=ok=0;z=zok=0
        for k,(pg,v) in enumerate(sel):
            if k+sh>=len(t) or len(v)<6: continue
            x=t[k+sh]['kwh_dec']; zero=(x=='' or float(x)==0); lf=v[-2]
            n+=1; ok+=(zero==(lf==0)); 
            if zero: z+=1; zok+=(lf==0)
        print(' shift',sh,'agree',ok,'of',n,'zero rows',z,'matched',zok)
