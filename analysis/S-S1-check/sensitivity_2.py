"""S1 check: change one cell at a time, recalculate in LibreOffice, print key results.
Usage: python3 sensitivity.py <workbook.xlsx> <scratch dir>   (never writes to the source workbook)"""
import sys,os,subprocess,openpyxl
src,out=sys.argv[1:3]; os.makedirs(out+'/in',exist_ok=True); os.makedirs(out+'/out',exist_ok=True)
A='Assumptions'
S={'00 base':[],
'a1 on-site solar 2023-24 at full EIA value, year 2024':[('Assumptions','B6',2024),('Inputs','J20',166.939405/.74)],
'a2 same, year 2023':[('Assumptions','B6',2023),('Inputs','J19',131.589661/.74)],
'a3 residential gas in 5+ = 10%':[('Assumptions','B28',.10)],
'a4 B08 customer count 323,828':[('Inputs','D21',323828.1)],
'a5 MMA weights: 0/0/1/1':[('Assumptions','B12',0),('Assumptions','B13',0),('Assumptions','B14',1),('Assumptions','B15',1)],
'a6 cooling slope 0.7':[('Assumptions','B23',.7)]}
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
