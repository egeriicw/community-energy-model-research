"""Checker: DC plants in EIA Form 923. Run from a scratch folder holding f923_2022..2024.zip."""
import zipfile,openpyxl,sys
for y in (2022,2023,2024):
    z=zipfile.ZipFile(f'f923_{y}.zip'); n=[x for x in z.namelist() if '2_3_4_5' in x][0]
    wb=openpyxl.load_workbook(z.open(n),read_only=True); ws=wb['Page 1 Generation and Fuel Data']
    hd=None
    for r in ws.iter_rows(values_only=True):
        if hd is None:
            if r[0]=='Plant Id': hd=[str(x).replace('\n',' ') for x in r]; print(y,n)
            continue
        d=dict(zip(hd,r))
        if d.get('Plant State')=='DC': print({k:d[k] for k in hd if k in('Plant Id','Plant Name','Operator Name','Combined Heat And Power Plant','EIA Sector Number','Sector Name','Reported Prime Mover','Reported Fuel Type Code') or k.startswith(('Total Fuel','Elec Fuel','Net Gen'))and 'onsum' in k or 'Net Generation (M' in k})
