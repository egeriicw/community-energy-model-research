"""Submit the public Sales Without UFE form. usage: fetch.py from to outfile"""
import re,sys,html,subprocess,urllib.parse
U='https://supplierrt.pepcoholdings.com/login/suppliersupport/SalesWithoutUFE.aspx'
jar=sys.argv[3]+'.cookies'
t=subprocess.run(['curl','-sL','--max-time','60','-c',jar,U],capture_output=True,text=True).stdout
d={n:html.unescape(v) for n,v in re.findall(r'type="hidden" name="([^"]+)" id="[^"]*" value="([^"]*)"',t)}
p='ctl00$cph_MainContent$'
d.update({p+'txtFromDate':sys.argv[1],p+'txtToDate':sys.argv[2],p+'ddldataRange':'PEPCO DC',p+'btnRefresh':'Submit'})
r=subprocess.run(['curl','-sL','--max-time','300','-b',jar,'-D','-','-o',sys.argv[3],'--data-binary','@-',U],input=urllib.parse.urlencode(d),capture_output=True,text=True)
print(re.sub(r'(?im)^set-cookie.*\n','',r.stdout))
