import json,csv,math,shapely
from shapely.geometry import shape
ids={r['feeder_id'] for r in csv.DictReader(open('out/dc_feeder_section_summary.csv'))}
K=111320;c=math.cos(math.radians(38.9));P={}
for n in(0,1):
    s=0;a=0;P[n]={}
    for f in json.load(open(f'raw/geo/load_{n}.geojson'))['features']:
        p=f['properties']
        if p['State']!='DC' or not f['geometry']:continue
        g=shapely.transform(shapely.force_2d(shape(f['geometry'])),lambda a:a*[K*c,K]);a+=g.length
        if p['FEEDERID'] in ids:s+=g.length;P[n][p['FEEDERID']]=g
    print(n,'106 feeders',round(s/1609.34),'all DC',round(a/1609.34))
k=sorted(ids)[:12]
for i in k:
    if i in P[0] and i in P[1]:
        a,b=P[0][i],P[1][i];print(i,round(a.length/1609,2),round(b.length/1609,2),'overlap',round(b.intersection(a.buffer(.5)).length/max(b.length,1),2))
