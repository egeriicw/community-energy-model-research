# Copied unchanged from analysis/Q5a-check/get.py; used only to re-download supplier-site totals.
"""Own downloader. usage: get.py sales|prof FROM TO CHOICE out.csv  (dates mm/dd/yyyy)"""
import sys,subprocess,html,csv,os
from html.parser import HTMLParser
from urllib.parse import urlencode
kind,a,b,ch,out=sys.argv[1:]
U='https://supplierrt.pepcoholdings.com/login/suppliersupport/'+{'sales':'SalesWithoutUFE.aspx','prof':'ProfileData.aspx?cmp=Pepco'}[kind]
class P(HTMLParser):
    def __init__(s): super().__init__(); s.hid={}; s.rows=[]; s.cell=None
    def handle_starttag(s,t,at):
        at=dict(at)
        if t=='input' and at.get('type')=='hidden': s.hid[at['name']]=at.get('value','')
        if t=='tr': s.rows.append([])
        if t in('td','th'): s.cell=''
    def handle_data(s,d):
        if s.cell is not None: s.cell+=d
    def handle_endtag(s,t):
        if t in('td','th') and s.cell is not None and s.rows: s.rows[-1].append(s.cell.strip()); s.cell=None
def curl(*x,data=None): return subprocess.run(['curl','-sL','--max-time','400','-b',out+'.jar','-c',out+'.jar',*x,U],input=data,capture_output=True,text=True).stdout
p=P(); p.feed(curl()); f=p.hid; c='ctl00$cph_MainContent$'
f.update({c+'txtFromDate':a,c+'txtToDate':b,c+'ddldataRange':ch,c+'btnRefresh':'Submit'})
t=curl('--data-binary','@-',data=urlencode(f)); q=P(); q.feed(t)
R=[r for r in q.rows if len(r)>=26]
csv.writer(open(out,'w',newline='')).writerows(R); print(out.split('/')[-1],len(t),len(R),R[0] if R else t[-300:]); os.path.exists(out+'.jar') and os.remove(out+'.jar')
