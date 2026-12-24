import re,html,subprocess,urllib.parse,sys
J='dcr.jar'
def curl(u,data=None):
    a=['curl','-sL','--max-time','110','-b',J,'-c',J,'-A','Mozilla/5.0',u]
    if data is not None: open('post.txt','w').write(urllib.parse.urlencode(data)); a+=['--data-binary','@post.txt','-H','Content-Type: application/x-www-form-urlencoded']
    return subprocess.run(a,capture_output=True,text=True,errors='ignore').stdout
def search(q,y0,y1):
    u='https://dcregs.dc.gov/ContentSearch.aspx?searchText='+urllib.parse.quote_plus(q)+'&DocType=DCR'
    h=curl(u); hid={m[0]:html.unescape(m[1]) for m in re.findall(r'<input type="hidden" name="([^"]+)"[^>]*value="([^"]*)"',h)}
    d=dict(hid); sel=lambda n:(re.search(r'name="ctl00\$MainContent\$%s".*?</select>'%n,h,re.S) or [''])[0]
    for n in('ddlAgency','ddlIssue','ddlnoticeCategories'):
        o=re.findall(r'<option([^>]*)value="([^"]*)"',sel(n)); d['ctl00$MainContent$'+n]=next((v for a,v in o if 'selected' in a),o[0][1] if o else '')
    d.update({'ctl00$MainContent$txtSearch':q,'ctl00$MainContent$ddlDocType':'DCRNotices','ctl00$MainContent$ddlFromYears':str(y0),'ctl00$MainContent$ddlToYears':str(y1),'ctl00$MainContent$txtNoticeNumber':'','ctl00$MainContent$btnFullTextSearch':'Full Text Search'})
    r=curl(u,d); open('cs_%s_%s.html'%(re.sub(r'\W','_',q),y0),'w').write(r)
    b=re.sub(r'<script.*?</script>|<style.*?</style>|<option.*?</option>','',r,flags=re.S); t=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',b)))
    i=t.find('How to use'); return len(r),t[i:i+1800]
for q in sys.argv[1:]:
    print('=====',q,search(q,2003,2026))
