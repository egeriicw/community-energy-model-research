"""Direct load control tables -> tidy CSV. Usage: python3 -I dlc_extract.py <txt dir> <out dir>"""
import re,sys,csv,os
T,O=sys.argv[1:3]
rd=lambda n:open(f'{T}/{n}.txt',errors='replace').read()
def w(n,h,rows):
    with open(f'{O}/{n}','w',newline='') as f: c=csv.writer(f);c.writerow(h);c.writerows(rows)
    print(n,len(rows))
# 2021 by substation and feeder
rows=[]
for l in rd('141824_143013').splitlines():
    l=re.sub(r'(STREET SE)(\d{3})',r'\1   \2',l)   # column overlap in the PDF
    m=re.match(r'^\s*(\S.*?)\s{2,}(\S+)\s+([\d,]+)\s+([\d,]+\.\d+)\s*$',l)
    if m and not m[1].startswith('Totals'):
        rows.append(['D2-1','2021',m[1],m[2],int(m[3].replace(',','')),float(m[4].replace(',',''))])
print('2021 sums',sum(r[4] for r in rows),round(sum(r[5] for r in rows),2),'printed 25,142 / 24,911.47')
w('dlc_by_feeder_2021.csv',['source_id','as_of','substation','feeder','participants','deemed_kw_reduction'],rows)
R21=rows
# 2018
t=rd('77700_77171'); a=t.index('DLC Devices and Premises per Substation- Pepco DC'); b=t.index('DLC Devices and Premises per Feeder')
sub=[]
for l in t[a:b].splitlines():
    m=re.match(r'^\s*(\S.*?)\s{2,}([\d,]+)\s*$',l)
    if m and 'Total' not in m[1]:
        n={'UTILE FALLS':'LITTLE FALLS','0 STREET':'O STREET','ST BARNABA ROAD':'ST BARNABAS ROAD'}.get(m[1],m[1])
        sub.append(['D2-2','2018-01-12',n,int(m[2].replace(',',''))])
print('2018 sub',sum(r[3] for r in sub),'printed 25,374')
fd=[]
for l in t[b:].splitlines():
    m=re.match(r'^\s*(\d+|Unknown)\s+([\d,]+|so)\s*$',l)   # 'so' = OCR of 50
    if m: fd.append(['D2-2','2018-01-12',m[1],int(m[2].replace('so','50').replace(',',''))])
print('2018 feeder',sum(r[3] for r in fd),'printed 25,374', 'dups',[f for f in {r[2] for r in fd} if sum(x[2]==f for x in fd)>1])
w('dlc_premises_by_feeder_2018.csv',['source_id','as_of','feeder','premises'],fd)
# 2016 substation kW (scan OCR; names normalised by order)
names="12th & Irving|Alabama Avenue|Anacostia|Beech Road|Benning|Bladensburg|Buzzard Point|Champlain|Florida Ave|Fort Slocum|Georgetown|Grant Avenue|Harrison|Harvard|Linden|Little Falls|Naval Research Lab|New Jersey Ave|Ninth Street|Northeast|Not Specified|O Street|Southwest|St. Barnabas Road|Suitland|Takoma|Tenth Street|Tuxedo|Twenty-Second St|Van Ness|Walker Mill Road".split('|')
a=t.index('KW(ICAP) per'); seg=t[a:t.index('Wetghted')]
v=[]
for l in seg.splitlines():
    m=re.search(r'\s{3,}([\d,]+)\s{3,}([\d,]+[ ]?[\d]*[ ]?\.\d)\s*$',l)
    if m and 'Total' not in l: v.append((int(m[1].replace(',','')),float(m[2].replace(',','').replace(' ',''))))
assert len(v)==len(names),(len(v),len(names))
print('2016',sum(x[0] for x in v),round(sum(x[1] for x in v),1),'printed 25,369 / 20,611.5')
w('dlc_by_substation_2016_2018.csv',['source_id','as_of','substation','premises','deemed_kw_icap'],
  [['D2-2','2016-05-18',n,x[0],x[1]] for n,x in zip(names,v)]+[r+[''] for r in sub])

ev="""2013-08-21|1700-2100|4|system|13498|11.78
2014-08-27|1400-1800|4|system|26995|23.57
2014-09-02|1400-1800|4|system|26995|23.57
2015-07-21|1400-1800|4|system|29098|25.4
2015-07-30|1400-1800|4|system|29098|25.4
2015-08-03|1400-1800|4|system|29098|25.4
2015-09-09|1400-1800|4|system|29098|25.4
2016-07-08|1300-1700|4|system|29028|25.34
2016-07-14|1400-1800|4|system|29028|25.34
2016-09-08|1400-1800|4|system|28924|25.25
2017-06-22|1200-1530|3.5|Harvard substation|357|0.31
2017-07-13|1400-1800|4|system|28941|25.27
2017-07-21|1300-1700|4|system|28905|25.23
2018-08-07|1300-1700|4|system|28205|24.62
2018-08-29|1300-1700|4|system|28426|24.82
2019-07-19|1300-1700|4|system|28778|25.12
2019-07-27|1650-2210|5|Florida Avenue substation|575|0.5
2021-06-30|1400-1800|4|system|28509|24.89
2021-08-26|1400-1800|4|system|28485|24.87
2022-09-19|1400-1800|4|system|28472|24.86"""
E=[["D2-3"]+l.split("|")[:5]+[0.873,l.split("|")[5]] for l in ev.splitlines()]
print("events MW",round(sum(float(e[-1]) for e in E),2),"printed 436.94; max |units*0.873-MW|",max(abs(int(e[5])*.000873-float(e[-1])) for e in E))
w("dlc_events_2013_2022.csv",["source_id","date","hours_printed","duration_h","area","ac_units_cycled","deemed_kw_per_unit","deemed_mw"],E)
