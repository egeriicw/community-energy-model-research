"""DC share under each loss treatment, site-only and scaled to EIA-861 sales. Summaries only."""
import pandas as pd
S='/tmp/claude-0/s/105343616819/scratchpad/check-DE/'
p=pd.read_pickle(S+'dc.pkl'); z=pd.read_pickle(S+'pep.pkl').drop_duplicates('loc'); m=p.merge(z[['loc','pep']],on='loc').dropna(subset=['mw','pep']); m['y']=(m['loc']-pd.Timedelta(hours=1)).dt.year
eia={2021:10068987,2022:10227189,2023:9865498,2024:10129430,2025:10237946}
yr=p.assign(y=pd.to_datetime(p.Date).dt.year).groupby('y').mw.sum()
L={'2011 energy':(1.0572,1.0472),'2011 peak':(1.0963,1.0809),'2024 energy':(1.06143,1.03435),'2024 peak':(1.06867,1.03933)}
m['ok']=(m.e/m.pep).between(.2,.65)
for y in range(2020,2027):
    h=m[(m.y==y)&m.ok]; c=eia[y]/yr[y] if y in eia else None; o=[y]
    for k,(a,b) in L.items():
        d=(a*(h.RESIDENTIAL+h.SMALL)+b*h.LARGE)/1000
        s=d.sum()/h.pep.sum() if 'energy' in k else d[h.pep.idxmax()]/h.pep.max()
        o+=[k,round(s,4),round(s*c,4) if c else None]
    print(*o)
