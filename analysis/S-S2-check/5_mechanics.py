"""Checker: recalculate S2 (and S1) in LibreOffice, count errors and typed numbers, change assumptions one at a time.
Usage: python3 -I 5_mechanics.py REPO OUTDIR"""
import sys,os,re,subprocess,openpyxl
R,O=sys.argv[1:3];F=f'{R}/models/S2-commercial-institutional-stock.xlsx';os.makedirs(O+'/lo',exist_ok=True)
wb=openpyxl.load_workbook(F);wv=openpyxl.load_workbook(F,data_only=True);nf=0
for ws in wb:
    f=[c for r in ws.iter_rows() for c in r if isinstance(c.value,str) and c.value.startswith('=')];nf+=len(f)
    h=[(c.coordinate,c.value) for r in ws.iter_rows() for c in r if isinstance(c.value,(int,float)) and not isinstance(c.value,bool)]
    emb=[c.coordinate for c in f if re.search(r'(?<![A-Z$\d.!_])\d{3,}(?:\.\d+)?(?![\d!:,]*[A-Z_])',re.sub(r'"[^"]*"','',re.sub(r"\$?[A-Z]{1,2}\$?\d+",'',c.value)))]
    print(ws.title,'formulas',len(f),'typed numbers',len(h),h[:14] if ws.title not in('Inputs','Assumptions') else '','| big numbers inside formulas',len(emb),emb[:4])
print('total formulas',nf)
def run(tag,ed,src=F):
    w=openpyxl.load_workbook(src)
    for (s,c),v in ed.items():w[s][c]=v
    p=f'{O}/{tag}.xlsx';w.save(p);subprocess.run(['soffice','--headless','--convert-to','xlsx','--outdir',O+'/lo',p],capture_output=True);return openpyxl.load_workbook(f'{O}/lo/{tag}.xlsx',data_only=True)
def rep(tag,w):
    er=sum(1 for s in w for r in s.iter_rows() for c in r if isinstance(c.value,str) and c.value.startswith(('#','Err:')))
    C,S,K=w['Calibration'],w['Results'],w['Checks']
    print(f"{tag:34s} err {er} factor {C['B36'].value:.4f} stock {S['D7'].value:.0f} GWh M/C/U {S['E15'].value:.0f}/{S['E16'].value:.0f}/{S['E17'].value:.0f} fed {S['F33'].value:.0f} office {S['F22'].value:.0f} gas {S['D8'].value:.1f} unexpl gas {C['B67'].value/1e6:.1f} resid GWh {C['C48'].value/1e6:.1f}",[ (r[0].row,r[4].value) for r in K.iter_rows(min_row=4,max_row=41) if r[4].value in('FAIL','FLAG')],'README:',w['README']['B13'].value[:36]);return w
base=rep('base',run('base',{}))
d=0
for ws in wv:
    for r in ws.iter_rows():
        for c in r:
            v=base[ws.title][c.coordinate].value
            if isinstance(c.value,(int,float)) and (not isinstance(v,(int,float)) or abs(v-c.value)>1e-6*max(1,abs(c.value))):d+=1
print('cells whose recalculated value differs from the saved one:',d)
A='Assumptions'
for t,e in [('office use coefficient +0.2',{(A,'B40'):0.10275+0.2}),('size slope 0.0308 -> 0.1',{(A,'B36'):0.1}),('calibration off',{(A,'B6'):0}),('factor cap 1.05',{(A,'B8'):1.05}),('federal line = District government',{(A,'B30'):'District government'}),('flat 3500',{(A,'B9'):3500}),('flat 6000',{(A,'B9'):6000}),('flat 5803 (S1 mean)',{(A,'B9'):5803}),('flat 8000 (outside range)',{(A,'B9'):8000}),('plants 0',{(A,'B10'):0}),('apt gas commercial 0.5',{(A,'B12'):.5}),('steam share 0.3',{(A,'B13'):.3}),('year 2025',{(A,'B5'):2025}),('scale gas on',{(A,'B15'):1}),('band label edited on Inputs',{('Inputs','B123'):'20,000-50,000'}),('CBECS federal typed as library',{('Inputs','D205'):13.9})]:
    rep(t,run(re.sub(r'\W+','_',t),e))
