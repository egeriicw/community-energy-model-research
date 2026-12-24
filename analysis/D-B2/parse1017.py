"""FC1017 retail transmission rate filings: annual billing determinants and transmission peak load contribution by schedule"""
import re,glob,csv
F={'862__89220':'2019-12-17','886__110342':'2020-12-14','898__125957':'2021-07-01','936__170809':'2022-07-18','967__191699':'2023-07-03','1009__207490':'2024-07-01','1066__225924':'2025-07-08','1145__247019':'2026-07-10'}
S="/tmp/claude-0/s/105343616819/scratchpad/"
bd=[];tp=[]
for k,date in F.items():
    f=[x for r in('data-B','data-B2') for x in glob.glob(f"{S}{r}/raw/txt/FC1017-{k}.txt")][0]
    for i,p in enumerate(open(f,errors='ignore').read().split('\f'),1):
        m=re.search(r'Billing Determinants \((20\d\d)\)\s*\n\s*(.+)',p)
        if m:
            yr=m[1];sch=m[2].strip();sect='';ob=''
            for l in p[m.end():].split('\n'):
                if re.search('Kilowatt Charge',l): sect='kW'
                if re.search('Kilowatt-?hour Charge',l,re.I): sect='kWh'
                if 'On Peak' in l: ob='On-peak kW '
                if 'Maximum' in l: ob='Maximum kW '
                x=re.match(r'\s*(.*?\S)\s{2,}([\d,]{1,15})\s+\$',l)
                if x and not re.search('Total|Change|Revenue',x[1]): bd.append([yr,sch,((ob if sect=='kW' else '')+x[1]).strip(),int(x[2].replace(',','')),'FC1017-'+k.split('__')[0],date,k.split('__')[1],i])
        m=re.search(r'Transmission Peak Load Contribution \((20\d\d)\)',p)
        if m:
            for x in re.finditer(r'\(\d+\)\s+([A-Za-z0-9 \-]+?)\s{2,}([\d,.]+)',p): tp.append([m[1],x[1].strip(),float(x[2].replace(',','')),'FC1017-'+k.split('__')[0],date,k.split('__')[1],i])
if __name__=='__main__':
    for y in sorted({r[0] for r in tp}):
        a=[r for r in tp if r[0]==y];print(y,a[0][3:],{r[1]:r[2] for r in a}, sum(r[2] for r in a if r[1]!='Total'))
    for r in bd: print(r)
