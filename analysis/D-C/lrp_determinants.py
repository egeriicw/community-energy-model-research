"""Exhibit 5 of Pepco's Updated Long-Range Plan (FC1176/FC1182, 2025-06-27): monthly forecast sales, customers and billed demand by tariff class.
Usage: python3 -I lrp_determinants.py 225482.txt OUT.csv"""
import re,sys,csv
S='Res MMA GSND GS3A GSLV TN TEMP GT3A GT3B MGTLV GTLV SL SL_Unmetered TS RT'.split()
CU='Res MMA GSND GS3A GSLV TN TEMP GT3A GT3B GTLV MGTLV SL SL_Unmetered TS RT'.split()
DE='GS3A GSLV GT3A GT3B GTLV MGTLV'.split()
out=[];nc=0;bad=0;chk=0
for page in open(sys.argv[1]).read().split('\f'):
    if 'Exhibit 5' not in page: continue
    mode='customers' if re.search(r'^#### ',page,re.M) else 'demand' if 'Page 4 of 4' in page or re.search(r'Year\s+Month\s+GS3A',page) else 'sales'
    for l in page.split('\n'):
        m=re.match(r'^\s*(20\d\d|####)\s+(\d+)\s+(.*)$',l)
        if not m: continue
        v=[float(x.replace(',','')) for x in re.findall(r'[\d,]+(?:\.\d+)?',m[3])]
        mo=int(m[2])
        if mode=='customers': y=2025+nc//12;nc+=1;C,un=CU,'customers'
        elif mode=='sales': y=int(m[1]);C,un=S,'MWh'
        else: y=int(m[1]);C,un=DE,'MW'
        d=dict(zip(C,v))
        if mode!='demand':
            r=v[len(C):];sc=sum(d[k] for k in('GSND','GS3A','GSLV','TN','TEMP'));lc=sum(d[k] for k in('GT3A','GT3B','GTLV','MGTLV'))
            for a,b in((d['Res'],r[0]),(d['MMA'],r[1]),(sc,r[2]),(lc,r[3])):
                chk+=1; bad+=abs(a-b)>3
        for k in C: out.append([y,mo,mode if mode!='demand' else 'billed_demand',k,d[k]*(.001 if mode=='demand' else 1),un])
w=csv.writer(open(sys.argv[2],'w',newline=''));w.writerow('year month measure tariff_class value unit source_id'.split())
for r in out:w.writerow([*r[:4],round(r[4],3),r[5],'C27'])
print(len(out),'subtotal checks',chk,'failed',bad)
for y in(2025,2026):
    print(y,{k:round(sum(r[4] for r in out if r[0]==y and r[2]=='sales' and r[3]==k)/1000) for k in S},'GWh total',round(sum(r[4] for r in out if r[0]==y and r[2]=='sales')/1000))
