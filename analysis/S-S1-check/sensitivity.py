"""S1 check: change one cell at a time, recalculate in LibreOffice, print key results.
Usage: python3 sensitivity.py <workbook.xlsx> <scratch dir>   (never writes to the source workbook)"""
import sys,os,subprocess,openpyxl
src,out=sys.argv[1:3]; os.makedirs(out+'/in',exist_ok=True); os.makedirs(out+'/out',exist_ok=True)
A='Assumptions'
S={'00 base':[],
'01 solar off':[(A,'B17',0)],
'02 on-site solar share 0.5':[(A,'B18',.5)],
'03 heat pump share 0.55':[(A,'B9',.55)],
'04 heating slope 1.2':[(A,'B22',1.2)],
'05 MMA electric share 0.40':[(A,'B10',.4)],
'06 MMA electric share 0.10':[(A,'B10',.1)],
'07 MMA small-building share 0.5':[(A,'B11',.5)],
'08 vacancy: 50+ occupied renters -20,000':[('Inputs','E32',86920)],
'09 residential gas in 5+ = 7.5%':[(A,'B28',.075)],
'10 one gas factor':[(A,'B27',1)],
'11 report year = 2025':[(A,'B24',2025)],
'12 calibration year 2024':[(A,'B6',2024)],
'13 calibration year 2023':[(A,'B6',2023)],
'14 billed home count':[(A,'B7',2)],
'15 method 2':[(A,'B26',2)],
'16 electric heat 44% (gas up)':[('Inputs','B51',146606),('Inputs','B49',175579)],
'17 electric heat 28% (gas up)':[('Inputs','B51',93295),('Inputs','B49',228890)],
'18 MMA kWh 6% lower':[('Inputs','E21',241442875/1.06)],
'19 upper limit 2.5':[(A,'B30',2.5)],
'20 summer base 70, HDD 65':[(A,'B21',70),(A,'B20',65)]}
for k,ch in S.items():
    wb=openpyxl.load_workbook(src)
    for s,c,v in ch: wb[s][c]=v
    wb.save(f"{out}/in/{k[:2]}.xlsx")
subprocess.run(['soffice','--headless','--convert-to','xlsx','--outdir',out+'/out']+[f"{out}/in/{k[:2]}.xlsx" for k in S],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
print('scenario | homes | occ | kWh/home | GWh | Mth | f_R f_MMA f_all | gas f all,1-4,5+ | heatGWh coolGWh | report GWh, Mth | 5+ IM GWh | pass gap | gaps')
for k in S:
    w=openpyxl.load_workbook(f"{out}/out/{k[:2]}.xlsx",data_only=True);r=w['Results'];c=w['Calibration'];h=w['Checks']
    err=sum(1 for s in w for q in s.iter_rows() for x in q if isinstance(x.value,str) and (x.value.startswith('#') or x.value.startswith('Err:')))
    f=lambda s,a:w[s][a].value
    print(k,'|%.0f|%.0f|%.0f|%.1f|%.2f|'%tuple(f('Results',a) for a in('B6','B7','B11','B9','B10')),'%.3f %.3f %.3f'%(c['B23'].value,c['C23'].value,c['D23'].value),'|%.3f %.3f %.3f|'%(c['E23'].value,c['F23'].value,c['G23'].value),'%.0f %.0f'%(r['C86'].value,r['C87'].value),'|%.1f %.2f|%.0f|'%(r['B17'].value,r['B18'].value,r['C120'].value),h['B45'].value,h['B46'].value,[h.cell(i,1).value[:45]+': '+str(h.cell(i,6).value) for i in range(5,44) if str(h.cell(i,6).value).startswith('GAP')],'errors',err)
