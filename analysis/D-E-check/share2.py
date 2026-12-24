"""Corrected DC share: EIA-861 sales anchor for energy; peak loss factors for the peak hour. Summaries only."""
import pandas as pd
S='/tmp/claude-0/s/105343616819/scratchpad/check-DE/'
p=pd.read_pickle(S+'dc.pkl'); z=pd.read_pickle(S+'pep.pkl').drop_duplicates('loc'); m=p.merge(z[['loc','pep']],on='loc').dropna(subset=['mw','pep']); m['y']=(m['loc']-pd.Timedelta(hours=1)).dt.year
LP=(944.057*1.0941+493.606*1.0595+24.872*1.0442+43.287*1.0589+.286*1.077)/(944.057+493.606+24.872+43.287+.286); print('large peak blend',round(LP,4))
m['pk']=(m.RESIDENTIAL*1.0963+m.SMALL*1.0964+m.LARGE*LP)/1000
eia={2021:3053190+7015797,2022:3756056+6471133,2023:3443220+6422278,2024:3208684+6920746,2025:3231861+7006085}
yr=p.assign(y=pd.to_datetime(p.Date).dt.year).groupby('y').mw.sum()
for y in range(2020,2027):
    h=m[m.y==y]; r=h.loc[h.pep.idxmax()]; c=(eia[y]/yr[y]) if y in eia else float('nan')
    ok=h[(h.e/h.pep).between(.2,.65)]; s=ok.e.sum()/ok.pep.sum()
    top=h.nlargest(5,'pep')
    print(y,'energy share',round(s,4),'site/EIA',round(1/c,3),'anchored',round(s*c,4),'| peak hr',r['loc'],'energyF',round(r.e/r.pep,4),'peakF',round(r.pk/r.pep,4),'peakF+anchor',round(r.pk/r.pep*c,4),'top5 mean peakF',round((top.pk/top.pep).mean(),4),'DC MW',round(r.pk),round(r.pk*c) if c==c else None)
