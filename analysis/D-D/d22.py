import sys;sys.path.insert(0,'/tmp/claude-0/s/105343616819/scratchpad/data-D/code')
from edk import *
for a,b in (("01/01/2023","02/15/2023"),("01/01/2022","02/15/2022"),("01/01/2021","02/20/2021"),("01/01/2020","02/20/2020")):
    r=filings(n=1000,startDate=a,endDate=b,companyIndividual="Potomac Electric Power Company")
    for f in r['resultsSet']:
        d=clean(f['description'])
        if re.search('monthly.*outage|outage.*(december|monthly)|monthly report',d,re.I) and re.search('SO|982|1002',f['docketNumber']):
            print(f['rDate'][:10],f['filingId'],f['docketNumber'],d[:100])
            for x in atts(f['filingId']):
                o=f"{R}pdf/{f['filingId']}_{x['attachmentId']}.pdf"; subprocess.run(["curl","-sL","--max-time","200","-o",o,url(x)]); subprocess.run(["pdftotext","-layout",o,o.replace('pdf/','txt/').replace('.pdf','.txt')]); print('  ',url(x),x['pageCount'])
