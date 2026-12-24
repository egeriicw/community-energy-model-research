"""Compare profile codes: which codes carry identical hourly curves on a date. usage: profile_codes.py files..."""
import re,html,sys
for f in sys.argv[1:]:
    t=open(f).read();g={};date=''
    for r in re.findall(r'(?s)<tr[^>]*>(.*?)</tr>',t):
        c=[html.unescape(re.sub('<[^>]+>','',x)).strip() for x in re.findall(r'(?s)<t[dh][^>]*>(.*?)</t[dh]>',r)]
        if len(c)<27 or c[0]=='Date':continue
        date=c[0];g.setdefault((date,tuple(c[3:27])),[]).append(c[2])
    for dt in dict.fromkeys(k[0] for k in g):
        print(dt,' '.join('='.join(sorted(set(v))) for k,v in g.items() if k[0]==dt))
