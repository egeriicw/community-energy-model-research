"""Master-metered apartment building sizes and units (FC1139)"""
import csv,sys
O=sys.argv[1]+'/'
w=csv.writer(open(O+'apartment_buildings_master_metered.csv','w'));w.writerow('table year class_code units_band measure value source_page source_id'.split())
n={'1-20':(503,10,1,20),'21-100':(336,46,21,100),'101-250':(129,151,101,250),'over 250':(46,338,251,570)}
print('accounts',sum(v[0] for v in n.values()),'printed 1,014; implied units',sum(v[0]*v[1] for v in n.values()),'vs 56,278+692=56,970')
for b,v in n.items():
    w.writerow(['size_band','2016','MMA (R and AE)',b,'accounts',v[0],47,'B16'])
    for m,x in zip(('average_units_per_account','minimum_units','maximum_units'),v[1:]): w.writerow(['size_band','2016','MMA-R' ,b,m,x,7,'B17'])
R={2011:(1053,57153,326868852),2012:(1029,56623,313314682),2013:(1014,56136,297063469),2014:(1001,55485,311075381),2015:(1006,56278,317314214)}
A={2011:(12,859,6945435),2012:(13,1003,5378593),2013:(12,791,5692961),2014:(12,692,7491474),2015:(12,692,6782499)}
for c,T,p in (('MMA-R',R,(32,32,31)),('MMA-AE',A,(35,35,34))):
    for y,v in T.items():
        for m,x,q in zip(('accounts','dwelling_units','kwh'),v,p): w.writerow(['annual',y,c,'',m,x,q,'B17' if 0 else 'B18'])
        print(c,y,'kWh per unit',round(v[2]/v[1]))
