"""The exact edits each dry run needed. Usage: python3 -I patch_copies.py WORK   (WORK/A, WORK/B, WORK/C are copies made by dry_run.sh)"""
import sys,json
W=sys.argv[1]
def sub(p,pairs):
    s=open(p).read()
    for a,b in pairs:
        assert s.count(a)==1,('text to change not found once',a,s.count(a));s=s.replace(a,b)
    open(p,'w').write(s)
sub(W+'/A/analysis/S-S1/prep_inputs.py',[("for y in(2018,2023,2024,2025):\n  z=","for y in(2018,2023,2024,2025,2026):\n  z="),
  ("if 2023<=y<=2025:","if (2023,1)<=(y,m)<=(2026,8):")]) # gas stops in August 2026; electricity runs to October
sub(W+'/B/analysis/S-S1/build_workbook.py',[("asm('cy','Year used on the Combine sheet',2024","asm('cy','Year used on the Combine sheet',2025")])
sub(W+'/B/analysis/S-S2/3_build_workbook.py',[("'Control year for billed sales (2022-2025)',2024,","'Control year for billed sales (2022-2025)',2025,"),
  ("'Heat content of gas, 2024 (Btu per cubic foot)',1029","'Heat content of gas, 2025 (Btu per cubic foot)',1030")])
sub(W+'/B/analysis/S-combine/exchange.py',[("'year':2024","'year':2025")])
# C: citywide end-use shares of the library (ComStock 2025.3 and ResStock 2025.1, DC) x degree days at Reagan National, 2018 -> 2024
p=W+'/C/analysis/S-S2/aggregates.json';d=json.load(open(p));h=2258/2909.3;c=1984/2008.8
f=lambda heat,cool,tot:1-heat/tot*(1-h)-cool/tot*(1-c)
ce,cg,st=f(1.4299,4.6755,21.0105),f(3.0485,0,6.0066),f(1.0983,0,1.1511) # trillion Btu
re,rg=f(639.7,811.8,3341.5),f(71.01,0,92.16)                             # S1 "Before" stock: GWh, million therms
for k,v in d['library'].items():
    e,g=(re,rg) if k=='Multifamily' else(ce,cg)
    for q in v:
        if v[q] and q.startswith('kwh'):v[q]*=e
        if v[q] and q.startswith('th'):v[q]*=g
d['comstock_district']['kbtu_sf']*=st;json.dump(d,open(p,'w'));print('library multipliers: electricity %.3f gas %.3f steam %.3f; homes %.3f %.3f'%(ce,cg,st,re,rg))
