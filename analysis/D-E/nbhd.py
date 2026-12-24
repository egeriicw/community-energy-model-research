"""Feeder - neighborhood rows printed in Pepco annual reports: (a) feeder inspection plan tables, (b) 'Priority feeder list since 2001/2002' tables."""
import re,glob,csv,collections,os
D='/tmp/claude-0/s/105343616819/scratchpad/'; R='/home/user/community-energy-model-research/data/pepco-public/'
ws={r['feeder_id']:r for r in csv.DictReader(open(R+'C/map-derived/dc_feeder_ward_shares.csv'))}; fm={r['feeder']:r for r in csv.DictReader(open(R+'D/feeder_master.csv'))}
known=set(ws)|set(fm)
def fix(s):
    s=re.sub(r'\b([A-Z][a-z]*) (?=[a-z])',r'\1',s) if re.search(r'\b[a-z]{1,2} [a-z]{1,2}\b',s) else s
    return re.sub(r'\s+',' ',s.replace('. ',', ')).strip(' .,')
YR={'49589':2012,'58518':2013,'24096':2014,'49290':2015,'46954':2016,'48015':2017,'78265':2018,'78934':2018,'80279':2018,'84036':2019,'221776':2025}
out={}
for f in sorted(glob.glob(D+'data-A/raw/*.txt')):
    att=os.path.basename(f)[:-4].split('_')[-1]
    if att=='80279' or att=='78265': continue   # repeats of 78934's table; keep one copy... priority list handled below
    for i,p in enumerate(open(f,errors='replace').read().split('\f')):
        mode=None
        ls=p.split('\n')
        for j,l in enumerate(ls):
            if re.search(r'Feeder\s+Neighborhood\(s\)\s+Substation',l): mode='a'; continue
            if re.search(r'Feeder List Since 200',l) or re.search(r'^\s+Since 2001',l): mode='b'; continue
            if mode=='a':
                m=re.match(r'\s*(\d{2,5})\s+([A-Za-z0-9].*?)\s{2,}(\S.*?)\s*$',l)
                if m and m[1].zfill(5) in known: out.setdefault((m[1].zfill(5),fix(m[2]),m[3],'inspection plan','no'),[]).append((att,i+1))
            if mode=='b':
                m=re.match(r'\s*(?:\d{1,3}\s+)?(\d{2,5})\s+((?:20\d\d[,\s]*)+)\s*(.*)$',l)
                if m and m[1].zfill(5) in known:
                    part='yes' if (not m[3].strip() or (j and re.match(r'\s{40,}[A-Z]',ls[j-1])) or (j+1<len(ls) and re.match(r'\s{40,}[A-Z]',ls[j+1]))) else 'no'
                    if m[3].strip() and not re.search(r'\d{4}',m[3]): out.setdefault((m[1].zfill(5),fix(m[3]),'','priority feeder list',part),[]).append((att,i+1))
rows=[]
for k,v in sorted(out.items()):
    v=sorted(v,key=lambda x:x[0]); rows.append(list(k[:4])+[k[4],v[-1][0],v[-1][1],'E-NBHD'])
print(len(rows),len({r[0] for r in rows}),collections.Counter(r[3] for r in rows),collections.Counter(r[5] for r in rows)); 
# the same table repeats across filings: check
for r in rows[::25]: print(r)
w=csv.writer(open(D+'data-E/out/feeder_neighborhoods.csv','w',newline='')); w.writerow(['feeder','neighborhoods','substation','table','text_may_be_cut','edocket_attachment_id','pdf_page','source_id']); w.writerows(rows)
print('not on 2026 map',len({r[0] for r in rows}-set(ws)))
