# Digitise the stacked bar charts "Total Energy per Event in Kwh / Count of Charge Event BY START HOUR, PROVIDER"
# Totals are the printed labels where legible; pixel height (scaled to the labels) elsewhere and for the provider split.
from PIL import Image
import csv,sys
I='/tmp/claude-0/s/105343616819/scratchpad/data-D2/raw/img/'
B=(17,141,255);CP=(224,106,126);PK=(230,105,184);EN=(208,0,240);NV=(18,35,158);VO=(48,86,168);OR=(230,108,55);RD=(183,14,38);OL=(107,87,3)
C=dict(
 e=('2023-H2','kWh','198702',['n_e-000'],630,192,55.9,{'Blink':B,'ChargePoint':CP,'Enel X':EN,'EVgo':NV,'Volta':VO},{0:585,1:624,2:523,3:435,4:643,5:1946,6:1673,7:2722,8:4469,9:3626,10:2537,11:2133,12:2686,13:2194,14:1735,15:1189,17:1325,19:802,20:808,21:952,22:839},None),
 a=('2024-H1','kWh','207213',['n_a-001','n_a-002'],1922,186,54.4,{'Blink':B,'ChargePoint':CP,'Enel X':EN,'EVgo':NV,'Volta':VO},{0:5846,2:3963,3:2739,5:5917,6:9313,7:11975,8:17352,9:13178,11:13817,13:15317,14:14452,15:12272,17:12718,19:10187,21:10786,22:7849,23:6707},None),
 b=('2024 (period not stated)','kWh','216562',['n_b-001'],630,192,54.15,{'Blink':B,'ChargePoint':CP,'Enel X':EN,'EVgo':NV,'Tesla':OR},{0:89692,1:75631,2:58012,3:42942,5:30908,7:35012,8:46197,10:44195,11:54772,12:68616,13:84598,14:93030,16:106074,17:111584,19:109495,20:114887,21:121048,22:113046,23:100570},None),
 c=('2025-H1 (period not stated)','kWh','225812',['n_c-000'],630,192,54.15,{'Blink':B,'ChargePoint':PK,'EVgo':NV,'Tesla':RD},{0:99266,1:92552,2:73621,3:53555,4:38979,5:31935,6:23691,8:31667,10:40986,11:52736,12:65060,13:76971,14:92806,15:103673,16:113537,18:116723,20:121732,22:118167,23:107639},None),
 d=('2026-H1','kWh','246244',['n_d-001'],984,192,54.15,{'Blink':B,'ChargePoint':PK,'EVgo':NV,'Flo':OR,'Tesla':RD,'Volta':OL},{0:94023,2:69356,3:62384,5:49353,7:46755,9:58429,10:64841,11:81842,12:92303,13:103793,15:117711,16:125339,18:127064,20:131583,22:120303,23:106332},None),
 cc=('2025-H1','sessions','225812',['n_c1-001'],630,185,54.45,{'ChargePoint':PK,'WMATA bus':B,'EVgo':NV,'Tesla':OR,'Volta':OL},{0:2882,2:2174,3:1630,4:1173,5:976,6:723,7:691,8:962,9:922,10:1320,11:1643,12:1962,13:2371,14:2739,15:3020,16:3309,18:3353,20:3497,22:3363,23:3134},None),
 dc=('2026-H1','sessions','246244',['n_d-000'],630,185,54.45,{'Blink':B,'ChargePoint':PK,'EVgo':NV,'Flo':OR,'Its Electric':(116,0,120),'Tesla':RD},{0:2695,1:2490,2:2228,3:1987,4:1666,5:1489,6:1293,8:1521,9:1721,10:1972,11:2433,12:2854,14:3082,15:3261,17:3513,19:3510,21:3624,22:3374,23:2942},None),
 cb=('2025-H1','kWh as printed (likely Wh)','225812',['n_c-001'],630,185,54.45,{'WMATA bus':B},{},('20M',20e6)),
 db=('2026-H1','kWh as printed (likely Wh)','246244',['n_d-002'],630,185,54.45,{'WMATA bus':B},{},('80M',80e6)),
)
def load(fs):
    L=[Image.open(I+f+'.png').convert('RGB') for f in fs]
    if len(L)==1:return L[0]
    S=Image.new('RGB',(L[0].width,sum(i.height for i in L)));y=0
    for i in L:S.paste(i,(0,y));y+=i.height
    return S
rows=[]
for k,(per,unit,fid,fs,W,x0,dx,cols,lab,axis) in C.items():
    im=load(fs);s=im.width/1500;px=im.load()
    H=[]
    for h in range(24):
        cnt={}
        xs=[int((x0+dx*h)*s)+o for o in (-2,0,2)]
        best=None
        for x in xs:
            if x>=im.width: continue
            c={}
            for y in range(int(im.height*0.22),im.height):
                p=px[x,y]
                q=min(cols.items(),key=lambda z:sum((a-b)**2 for a,b in zip(z[1],p)))
                if sum((a-b)**2 for a,b in zip(q[1],p))<5200: c[q[0]]=c.get(q[0],0)+1
            if best is None or sum(c.values())>sum(best.values()): best=c
        H.append(best)
    tot=[sum(c.values()) for c in H]
    if lab: f=sum(lab.values())/sum(tot[h] for h in lab); err=max(abs(tot[h]*f-v)/v for h,v in lab.items())
    else:
        # gridlines: axis top value given; bars measured against light-grey dotted line spacing
        ys=[y for y in range(im.height) if sum(1 for x in range(int(150*s),int(1470*s)) if 215<px[x,y][0]<245 and abs(px[x,y][0]-px[x,y][2])<4)>60]
        g=[ys[0]]
        for y in ys[1:]:
            if y-g[-1]>3:g.append(y)
        print(k,'grid',g); base=g[-1]; f=axis[1]/(base-g[0]); err=0
    S=0
    for h in range(24):
        T=lab.get(h) or tot[h]*f; S+=T
        for p,n in H[h].items(): rows.append(['D-'+fid,per,unit,h,p,round(T*n/tot[h]),'label' if h in lab else 'pixel',round(T)])
    print(k,per,unit,'sum',round(S),'max pixel-label err %.1f%%'%(100*err),[ (h,round(tot[h]*f)) for h in range(24) if h not in lab][:6])
    byp={}
    for h in range(24):
        T=lab.get(h) or tot[h]*f
        for p,n in H[h].items(): byp[p]=byp.get(p,0)+T*n/tot[h]
    print('   ',{p:round(v) for p,v in byp.items()})
w=csv.writer(open(sys.argv[1],'w'));w.writerow('source_id,period,unit,start_hour,provider,value_est,hour_total_basis,hour_total'.split(','));w.writerows(rows)
