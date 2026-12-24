"""Tables read by eye from image-only pages, or typed from short text tables."""
import csv
O="/home/user/community-energy-model-research/data/pepco-public/D/"
def W(f,h,r):
    w=csv.writer(open(O+f,"w"));w.writerow(h.split(','));w.writerows(r);print(f,len(r))
ev=[]
def add(per,vals,src,tot):
    s=sum(v for v in vals.values() if v is not None); print(per,s,tot,'ok' if abs(s-tot)<=2 else 'DIFF')
    for (off,lev,q,wd),v in vals.items():
        if v is not None: ev.append([per,wd,off,lev,q,v,'likely Wh not kWh' if off=='11' else '',src])
K=[('7','Level II',4,1),('7','Level II',18,2),('7 & 8','Level II + DCFC',8,3),('7 & 8','Level II + DCFC',10,4),('7 & 8','Level II + DCFC',8,6),('8','DCFC',2,7),('7','Level II',2,8),('11','DC bus depot',6,8)]
z=lambda *v:dict(zip(K,v)); S='D-246244'
add('2022',z(None,13347,1278,78,8547),S,23250); add('2023',z(None,16107,4605,7016,22782),S,50509)
add('2024',z(18434,25588,330601,524134,959562,None,21051),S,1879371)
add('2025',z(10834,23945,463446,704589,1104572,208699,14446,336851994),S,339382525)
add('2026Q1',z(436,7983,283790,183203,516762,154618,None,193868905),S,195015697)
add('2026Q2',z(891,7426,228826,181988,511455,128692,None,141859539),S,142918817)
S='D-216562'
add('2024Q1',z(5059,7545,None,98651,12441,None,2247),S,125943);add('2024Q2',z(None,7555,None,104396,6951),S,118902)
add('2024Q3',z(5623,5172,155084,152433,425300,None,7059),S,750671);add('2024Q4',z(7752,5316,175517,168654,514870,None,11746),S,883855)
W("ev_charger_kwh_by_ward.csv","period,ward,pepco_offering,charger_level,chargers_latest,printed_kwh,unit_flag,source_id",ev)
W("ev_registrations_by_ward.csv","data_through,ward,battery_electric_vehicles,source_id",
 [[d,w,v,s] for d,s,l in (('2023H2','D-198702',[486,503,831,743,551,594,275,191]),('2024-06','D-207213',[544,657,1231,949,616,725,283,191]),('2024-12','D-216562',[663,825,1543,1224,820,919,377,264]),('2025-06','D-225812',[911,1090,2053,1629,1276,1350,593,519]),('2026-06','D-246244',[1033,1291,2526,2052,1815,1642,808,628])) for w,v in zip(range(1,9),l)])
print([sum(x) for x in ([486,503,831,743,551,594,275,191],[544,657,1231,949,616,725,283,191],[663,825,1543,1224,820,919,377,264],[911,1090,2053,1629,1276,1350,593,519],[1033,1291,2526,2052,1815,1642,808,628])])
W("dlc_events_2023_2025.csv","date,start,end,hours,type,source_id",[
['2023-04-25','13:00','15:00',2,'Test','D-201588'],['2023-07-20','14:00','16:00',2,'PJM test','D-201588'],['2023-08-29','12:15','18:15',6,'Targeted: Georgetown substation','D-201588'],['2023-09-07','15:00','17:00',2,'Economic','D-201588'],
['2024-05-09','13:00','15:00',2,'Pre-season test','D-219516'],['2024-08-23','13:00','15:00',2,'PJM test','D-219516'],
['2025-04-24','13:00','15:00',2,'Pre-season test','D-238584'],['2025-06-12','13:00','15:00',2,'Economic','D-238584'],['2025-07-03','15:00','17:00',2,'Economic','D-238584'],['2025-07-17','14:00','16:00',2,'Economic','D-238584'],['2025-07-29','16:00','18:00',2,'Economic','D-238584'],['2025-09-05','17:00','19:00',2,'Economic','D-238584'],['2025-09-10','11:00','13:00',2,'PJM test','D-238584']])
Z=dict(zip("20001 20002 20003 20004 20005 20007 20008 20009 20010 20011 20012 20015 20016 20017 20018 20019 20020 20024 20032 20036 20037".split(),[534,1310,645,40,75,465,421,564,509,2586,780,521,721,1006,900,1666,1385,130,596,65,100]))
W("senior_disabled_credit_customers_by_zip_2025.csv","zip_code,customers,source_id",[[k,v,'D-231328'] for k,v in Z.items()]); print(sum(Z.values()),'vs 14,903 participants in 2025 (D-238965)')
