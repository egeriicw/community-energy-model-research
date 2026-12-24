"""Read 2024 feeder loading (dark grey bars) off Brattle summary report slide 5 embedded chart; compare distribution with the map.
Usage: digitise_brattle_feeders.py chart.png load_0.csv"""
import sys,csv,numpy as np
from PIL import Image
a=np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype(int);print(a.shape)
g=lambda c,t=30:(abs(a-np.array(c)).sum(2)<t)
dark=g((73,79,86),40);print('dark px',dark.sum())
rows=np.where(dark.sum(1)>50)[0];cols=np.where(dark.sum(0)>3)[0];print('rows',rows.min(),rows.max(),'cols',cols.min(),cols.max())
from collections import Counter
print(Counter(map(tuple,a.reshape(-1,3))).most_common(8))
print('gridline-like rows',[ (y,int((abs(a[y]-a[y,-3]).sum(1)<10).sum())) for y in range(a.shape[0]) if len(set(map(tuple,a[y,-6:-1])))==1 and tuple(a[y,-3]) not in ((255,255,255),(0,0,0))][:40])
np.save('/tmp/claude-0/s/105343616819/scratchpad/check-DC/raw/dark.npy',dark)
import statistics as S
gl=[y for y in range(a.shape[0]) if (abs(a[y]-217).sum(1)<20).sum()>100];print('gridlines',gl)
h=[]
for x in range(84,717):
    y=np.where(dark[:215,x])[0]
    if len(y): h.append((215-y.min())/((215-23.5)/160))
    else: h.append(0)
h=np.array(h);R=[r for r in csv.DictReader(open(sys.argv[2],encoding='utf-8-sig')) if r['State']=='DC']
L=np.array([100*(1-float(r['Feeder_Capacity_MW'])/float(r['Feeder_NormRating_MVA'])) for r in R])
q=[10,25,50,75,90];print('Brattle 2024 pct',np.percentile(h,q).round(0),'>75%:',round((h>75).mean(),3),'>90%:',round((h>90).mean(),3));print('map all',np.percentile(L,q).round(0),round((L>75).mean(),3),round((L>90).mean(),3));print('correlation n/a (no feeder names)')
