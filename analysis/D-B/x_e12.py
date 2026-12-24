"""PEPCO (E)-12 hourly load profiles. The charts are vector drawings, so hourly values are read from the line
coordinates and scaled on the chart's own gridlines and printed axis labels. pdf pages 980-985, attachment 209145.
usage: python3 -I x_e12.py direct.pdf out.csv"""
import pdfplumber,re,csv,sys,collections
SRC,OUT=sys.argv[1:3]
CL={980:'Residential',981:'GS LV',982:'MGT LV',983:'GT LV',984:'GS 3A',985:'GT 3A'}
YR={(0.93,0.49,0.19):2017,(0.65,0.65,0.65):2018,(1.0,0.75,0.0):2019,(0.36,0.61,0.83):2020,(0.36,0.61,0.84):2020,(0.44,0.68,0.28):2021}
pdf=pdfplumber.open(SRC);S=collections.defaultdict(float)
w=csv.writer(open(OUT,'w'));w.writerow("rate_class year season hour measure value source_page source_id".split())
for pn,cl in CL.items():
    pg=pdf.pages[pn-1];words=pg.extract_words(x_tolerance=2,y_tolerance=2)
    for q,(me,se,x0,x1,y0,y1) in enumerate([('max_kw_in_hour','summer',0,392,80,205),('max_kw_in_hour','winter',392,792,80,205),('season_kwh_in_hour','summer',0,392,265,390),('season_kwh_in_hour','winter',392,792,265,390)]):
        ln=[c for c in pg.curves if len(c['pts'])==24 and x0<=c['pts'][0][0]<x1 and y0<=c['pts'][0][1]<y1]
        xs=min(c['pts'][0][0] for c in ln)
        lab=sorted({((t['top']+t['bottom'])/2,float(t['text'].replace(',',''))) for t in words if re.fullmatch(r'[\d,]+',t['text']) and x0<=t['x0'] and t['x1']<xs and y0<t['top']<y1})
        g=sorted({round(l['pts'][0][1],1) for l in pg.lines+pg.curves if len(l['pts'])==2 and abs(l['pts'][0][1]-l['pts'][1][1])<.1 and abs(l['pts'][0][0]-l['pts'][1][0])>200 and x0<=l['pts'][0][0]<x1 and y0<l['pts'][0][1]<y1})
        use=[(gy,v) for gy,(ly,v) in zip(g,lab)] if len(g)==len(lab) else [(ly,v) for ly,v in lab]
        n=len(use);my=sum(y for y,v in use)/n;mv=sum(v for y,v in use)/n
        b=sum((y-my)*(v-mv) for y,v in use)/sum((y-my)**2 for y,v in use);a=mv-b*my
        res=max(abs(a+b*y-v) for y,v in use)/max(v for y,v in use)
        print(pn,cl,me,se,'lines',len(ln),'labels',len(lab),'gridlines',len(g),'max axis misfit',f'{res:.2%}')
        for c in ln:
            y=YR[tuple(round(z,2) for z in c['stroking_color'])]
            v=[a+b*p[1] for p in c['pts']]
            for h,z in enumerate(v,1): w.writerow([cl,y,se,h,me,round(z),pn,'B12'])
            S[cl,me,y,se]=sum(v) if me[0]=='s' else max(v)
            S[cl,me,y,se,'h']=max(range(24),key=lambda i:v[i])+1
for cl in CL.values():
    for y in range(2017,2022):
        if (cl,'season_kwh_in_hour',y,'summer') in S:
            print(cl,y,'kWh',round(S[cl,'season_kwh_in_hour',y,'summer']+S[cl,'season_kwh_in_hour',y,'winter']),'| max kW summer',round(S[cl,'max_kw_in_hour',y,'summer']),'hr',S[cl,'max_kw_in_hour',y,'summer','h'],'winter',round(S[cl,'max_kw_in_hour',y,'winter']),'hr',S[cl,'max_kw_in_hour',y,'winter','h'])
