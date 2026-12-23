"""Submit the public ProfileData form. usage: from to INITIAL|FINAL out"""
import re,sys,html,subprocess,urllib.parse
U='https://supplierrt.pepcoholdings.com/login/suppliersupport/ProfileData.aspx?cmp=Pepco'
t=subprocess.run(['curl','-sL','--max-time','60',U],capture_output=True,text=True).stdout
d={n:html.unescape(v) for n,v in re.findall(r'type="hidden" name="([^"]+)" id="[^"]*" value="([^"]*)"',t)}
p='ctl00$cph_MainContent$'
d.update({p+'txtFromDate':sys.argv[1],p+'txtToDate':sys.argv[2],p+'ddldataRange':sys.argv[3],p+'btnRefresh':'Submit'})
r=subprocess.run(['curl','-sL','--max-time','300','-D','-','-o',sys.argv[4],'--data-binary','@-',U],input=urllib.parse.urlencode(d),capture_output=True,text=True)
print(re.findall(r'(?im)^(?:HTTP|content-(?:type|disp|len)).*',r.stdout))
