"""Red team 3. How many benchmarked buildings would NOT find their assessor record on exact lot text, and so could be counted twice?
Usage: python3 -I r4_join.py bench.json camacom.json"""
import sys,json,re,pandas as pd
b=pd.DataFrame(json.load(open(sys.argv[1])));c=pd.DataFrame(json.load(open(sys.argv[2])))
M=['JANUARY','FEBRUARY','MARCH','APRIL','MAY','JUNE','JULY','AUGUST','SEPTEMBER','OCTOBER','NOVEMBER','DECEMBER']
b=b[b.REPORTINGYEAR==2024].copy();E=b[['ELECTRICITYUSE_KBTU_'+m for m in M]].apply(pd.to_numeric,errors='coerce');b=b[(E>0).all(axis=1)];b['g']=E.loc[b.index].sum(axis=1)/3.412e6;b=b[b.g<200]
n=lambda s:s.astype(str).str.replace(r'\s+',' ',regex=True).str.strip()
b['s']=n(b.SSL);S=set(n(c.SSL));m=b.s.isin(S);ap=b.PRIMARYPROPERTYTYPE_EPACALC.eq('Multifamily Housing')
print('records',len(b),'commercial-CAMA exact match %.0f%%, kWh %.0f%%'%(m.mean()*100,b.g[m].sum()/b.g.sum()*100));print('non-apartment: match %.0f%%, unmatched GWh %.0f of %.0f'%(m[~ap].mean()*100,b.g[~ap&~m].sum(),b.g[~ap].sum()));print('several lots in SSL text:',int(b.s.str.contains('[;,/&]').sum()),'| lots with more than one reporting record',int(b.s.duplicated(keep=False).sum()))
