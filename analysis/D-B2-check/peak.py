"""Second reading of DR1150-19 pp. 441-1178 with pdftotext -raw: 25 July 2016 class-peak kW."""
import subprocess,re
f='/tmp/claude-0/s/105343616819/scratchpad/data-B2/raw/pdf/DR1150-19__77714.pdf'
t=subprocess.run(['pdftotext','-raw','-f','441','-l','1178',f,'-'],capture_output=True,text=True).stdout.replace('\u2010','-').replace(',','')
q=re.findall(r'D-(GT-LV|GT-3A)\s+(\d+)\s+25-Jul-16\s+(\d+)\s+(-?[\d.]+)',t)
for c in('GT-LV','GT-3A'):
    v=sorted(float(x[3]) for x in q if x[0]==c);print(c,len(v),len({x[1] for x in q if x[0]==c}),round(sum(v),1),v[len(v)//2],v[-1])
