"""Read the 24-hour load curve off Pepco's Locational Constraints Report image. Usage: python3 digitise_profile.py IMG OUT.csv"""
import sys,csv
from PIL import Image
im=Image.open(sys.argv[1]).convert('RGB');W,H=im.size
px=im.load();print(W,H)
blue=lambda p:p[2]>150 and p[0]<120 and p[2]-p[0]>70
col={x:[y for y in range(H) if blue(px[x,y])] for x in range(W)}
xs=[x for x in col if col[x]];print('curve x',min(xs),max(xs))
grey=[y for y in range(H) if sum(max(px[x,y])<235 and max(px[x,y])-min(px[x,y])<12 for x in range(W//5,W-20))>0.6*(W-20-W//5)]
g=[];
for y in grey:
    if not g or y-g[-1][-1]>2:g.append([y])
    else:g[-1].append(y)
g=[sum(a)/len(a) for a in g];print('grid',g)
top,bot=g[0],g[-1];x0,x1=min(xs),max(xs);out=[]
for h in range(24):
    x=round(x0+(x1-x0)*h/23);y=[q for d in(-1,0,1) for q in col.get(x+d,[])];out.append((h,round(140*(bot-sum(y)/len(y))/(bot-top),1)))
print(out)
w=csv.writer(open(sys.argv[2],'w',newline=''));w.writerow(['hour','load_mva_read_from_chart','source_id'])
for h,v in out:w.writerow([h,v,'C14'])
