"""HTML table -> csv (date,service,h1..h24). usage: parse.py in.html out.csv"""
import re,sys,csv,html
t=open(sys.argv[1]).read()
t=t[t.index('gridUFEdata'):]
rows=[[html.unescape(re.sub(r'<[^>]+>','',c)).strip() for c in re.findall(r'(?s)<t[hd][^>]*>(.*?)</t[hd]>',r)] for r in re.findall(r'(?s)<tr[^>]*>(.*?)</tr>',t)]
rows=[r for r in rows if len(r)>20]
csv.writer(open(sys.argv[2],'w')).writerows(rows)
print(len(rows),rows[0],rows[1],rows[-1],sep='\n')
