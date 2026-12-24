"""Performance Tracking Metrics (FC1156): DLC devices by feeder/substation, PV peak reduction by substation, DER adds by ward/substation."""
import re,csv,glob,collections
T="/tmp/claude-0/s/105343616819/scratchpad/data-D/raw/txt/";OUT="/home/user/community-energy-model-research/data/pepco-public/D/"
Q={199364:'2023Q4',203731:'2024Q1',207916:'2024Q2',212390:'2024Q3',217238:'2024Q4',221798:'2025Q1',226133:'2025Q2',231456:'2025Q3',236639:'2025Q4',241256:'2026Q1',247099:'2026Q2',251503:'2026Q3'}
fd=[];sb=[];pv=[];der=[];cem=[]
num=lambda s:float(s.replace(',',''))
for fid,q in Q.items():
    t=open(glob.glob(T+f"{fid}_*.txt")[0]).read(); L=t.split('\n')
    ib=max(i for i,l in enumerate(L) if re.match(r'\s*ATTACHMENT B',l)); ic=max(i for i,l in enumerate(L) if re.match(r'\s*ATTACHMENT C',l)); idd=max(i for i,l in enumerate(L) if re.match(r'\s*ATTACHMENT D',l))
    n1=n2=0;chk=None; tot=[]
    for l in L[ic:idd]:
        m=re.match(r'\s*([A-Z0-9][A-Z0-9 .&,\-\']*?)\s+(\d{2,5}[A-Z]?|UNKNOWN|Unknown)\s+([\d,]+)\s+([\d,]+)\s+([\d,]+)\s+([\d,.]+)\s+([\d,.]+)\s+([\d,.]+)\s+([\d,.]+)\s+([\d.]+)\s*$',l)
        if m: fd.append([q,m.group(1).strip(),m.group(2).zfill(5) if m.group(2)[0].isdigit() else 'UNKNOWN',*[int(num(x)) for x in m.groups()[2:5]],num(m.group(9)),f'D-{fid}']); n1+=1; continue
        m=re.match(r'\s*(\S.*?)\s+([\d,]+)\s+([\d,]+)\s+([\d,]+)\s+([\d,.]+)\s+([\d,.]+)\s+([\d,.]+)\s+([\d,.]+)\s+([\d.]+)\s*$',l)
        if m:
            r=[q,m.group(1),*[int(num(x)) for x in m.groups()[1:4]],num(m.group(8)),f'D-{fid}']
            if re.search('total',m.group(1),re.I) or re.search(r'  |Active',m.group(1)): tot.append(r)
            else: sb.append(r); n2+=1
    a=[x for x in fd if x[0]==q]; b=[x for x in sb if x[0]==q]
    print(q,'feeder rows',n1,'devices',sum(sum(x[3:6]) for x in a),'| substation rows',n2,'devices',sum(sum(x[2:5]) for x in b),'| totals printed',[(x[1],x[2:6]) for x in tot])
    kind='NEM';
    if q in('2023Q4','2025Q4'):
        for l in L[ib:ic]:
            if re.search('^\\s*Tracking Metric',l) and any(x[1]=='NEM' and x[4]==f'D-{fid}' for x in pv): kind='CREF'
            m=re.search(r'(District|Substation|MD Substations)\s+(\S.*?)?\s+((?:\d+(?:\.\d+)?\s+){3,5}\d+(?:\.\d+)?)\s*$',l)
            if m and 'by Substation' not in l:
                v=[float(x) for x in m.group(3).split()]; name=(m.group(2) or m.group(1)).strip()
                ny=6 if q=='2025Q4' else 4
                if len(v)>ny: name=(name+' '+' '.join(m.group(3).split()[:len(v)-ny])).strip(); v=v[-ny:]
                for y,x in zip(range(2020,2020+ny),v): pv.append([y,kind,'District' if m.group(1)=='District' else name,x,f'D-{fid}'])
    # Attachment D
    kinds=['NEM solar','CREF solar','Storage','CHP/cogeneration'];k=-1
    for l in L[idd:]:
        if re.search(r'\bDistrict\s+[\d.]+',l): k+=1
        m=re.search(r'\b(District|Ward\s+\d|Substation in MD|Substations? in MD|MD Substations?|Substation)\s*(\S.*?)??\s+([\d.]+)\s+([\d.,]+)\s+([\d.,]+)\s*$',l)
        if m and 0<=k<4:
            g=re.sub(r'\s+',' ',m.group(1)); nm=(m.group(2) or '').strip()
            der.append([q,kinds[k],'district' if g=='District' else 'ward' if g.startswith('Ward') else 'substation',g if g!='Substation' else nm,float(m.group(3)),num(m.group(4)),num(m.group(5)) if m.group(5) else '',f'D-{fid}'])
    for kk in kinds:
        d=[x for x in der if x[0]==q and x[1]==kk]
        if d: print('   ',kk,'district',[x[4:7] for x in d if x[2]=='district'],'wards',round(sum(x[4] for x in d if x[2]=='ward'),2),sum(x[5] for x in d if x[2]=='ward'),'subs',round(sum(x[4] for x in d if x[2]=='substation'),2),sum(x[5] for x in d if x[2]=='substation'),len(d))
def W(n,h,r):
    w=csv.writer(open(OUT+n,"w")); w.writerow(h.split(',')); w.writerows(r); print(n,len(r))
W("dlc_devices_by_feeder_quarterly.csv","quarter,substation,feeder,devices_50pct,devices_75pct,devices_100pct,est_shed_kw,source_id",fd)
W("dlc_devices_by_substation_quarterly.csv","quarter,substation,devices_50pct,devices_75pct,devices_100pct,est_shed_kw,source_id",sb)
W("pv_peak_reduction_by_substation_annual.csv","year,program,area,peak_reduction_mw,source_id",pv)
W("der_additions_by_ward_substation_quarterly.csv","quarter,resource,area_type,area,mw_added_in_quarter,number_added_in_quarter,number_added_year_to_date,source_id",der)
