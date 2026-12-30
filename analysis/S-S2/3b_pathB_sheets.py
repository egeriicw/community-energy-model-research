# Path B sheets of workbook S2. Run inside 3_build_workbook.py (exec), after Step 4: uses its helpers and addresses.
# Sheets: PathB_Library, PathB_Stock (same rows and columns A-T as Step4_Stock_energy), PathB_Score, PathB_Bands, Active_stock.
LIBU=[]
ws=S['PathB_Library'];title(ws,'Path B, library: energy per square foot from national sources','ComStock 2025 release 3 and ResStock 2025 release 1, DC. 2018 stock, 2018 weather. Totals are weighted sums over models; intensities are worked out here. Site energy.')
widths(ws,[20,22,18,24,12,16,16,17]+[14]*36);r=4
sec(ws,r,'1. Library segments: building type x size x heating fuel. Source S6, aggregated by analysis/S-S2/5_pathB.py. No segment under five models. Provenance U until scored',38);r+=1
EN_=['Heating','Cooling','Fans and pumps','Lighting','Equipment','Refrigeration','Hot water'];GN_=['Heating','Hot water','Cooking and other']
head(ws,r,['Library','Building type','Size band (sq ft)','Heating fuel','Models','Weighted floor area (sq ft)','Of which heated by gas, oil or propane (sq ft)','Electricity (kWh)']+[x+' (kWh)' for x in EN_]+['Gas (therms)']+[x+' (therms)' for x in GN_]+['District heat (kBtu)','Electricity (kWh/sq ft)','Electricity (kBtu/sq ft)','Gas (therms/sq ft)','All fuels (kBtu/sq ft)']+[x+' (kWh/sq ft)' for x in EN_]+[x+', gas (therms/sq ft)' for x in GN_]+['Electricity, lower quartile of models (kWh/sq ft)','Electricity, upper quartile (kWh/sq ft)','Gas, lower quartile (therms/sq ft)','Gas, upper quartile (therms/sq ft)']);r+=1;l0_=r
for q in PB['lib']:
    v=[q['src'],q['use'],q['band'],q['fuel'],q['models'],q['A'],q['AG'],q['kwh']]+[q['e_'+k] for k in('heat','cool','fans','light','equip','refrig','water')]+[q['th'],q['g_heat'],q['g_water'],q['g_equip'],q['dist']]
    for c,x in enumerate(v,1):put(ws,r,c,x,I0 if c>4 else None)
    put(ws,r,21,f'=H{r}/F{r}',D1);put(ws,r,22,f'=U{r}*{A["kb"]}',D1);put(ws,r,23,f'=P{r}/F{r}',D3);put(ws,r,24,f'=(H{r}*{A["kb"]}+P{r}*{A["kt"]}+T{r})/F{r}',D1)
    for i in range(7):put(ws,r,25+i,f'={CL(9+i)}{r}/F{r}',D2)
    for i in range(3):put(ws,r,32+i,f'={CL(17+i)}{r}/F{r}',D3)
    for i,k in enumerate(('k25','k75','g25','g75')):put(ws,r,35+i,q[k],D1 if i<2 else D3)
    r+=1
LB_=(l0_,r-1);LBR=lambda c:f"PathB_Library!${c}${LB_[0]}:${c}${LB_[1]}";MPR=lambda c:f"Assumptions!${c}${MP[0]}:${c}${MP[1]}"
put(ws,r,1,'Total',font=B)
for c in range(5,21):
    if c!=5:put(ws,r,c,f'=SUM({CL(c)}{l0_}:{CL(c)}{r-1})',I0,B)
for c,f,m in((21,f'=H{r}/F{r}',D1),(22,f'=U{r}*{A["kb"]}',D1),(23,f'=P{r}/F{r}',D3),(24,f'=(H{r}*{A["kb"]}+P{r}*{A["kt"]}+T{r})/F{r}',D1)):put(ws,r,c,f,m,B)
r+=1;put(ws,r,1,'"Electric heat" and "district" groups with fewer than five models are joined. Quartiles are weighted by floor area. Model sizes are fixed points (1,000 to 1.1 million sq ft); a 10,000 sq ft model is placed in 10,000-25,000. ComStock sizes from its own list; ResStock homes are placed by units in the building.',font=G);r+=1
put(ws,r,1,'Oil and propane (under 1% of floor area) are not counted as energy here.',font=G);r+=2
sec(ws,r,'1b. Shops under 10,000 sq ft: stand-alone shops and strip malls apart. Memo: both are inside the segments above',13);r+=1
head(ws,r,['Type','','','','Models','','Weighted floor area (sq ft)','Electricity (kWh/sq ft)','Gas (therms/sq ft)','Share heated by gas, oil or propane','Electricity where gas-heated (kWh/sq ft)','Gas where gas-heated (therms/sq ft)','District heat (kBtu/sq ft)','Of which electric heating (kWh/sq ft)','Of which cooling (kWh/sq ft)','Of which gas heating (therms/sq ft)']);r+=1;sr0=r
for i,q in enumerate(PB['small_retail']):
    n=A['sr']+i;put(ws,r,1,f'=Inputs!A{n}');put(ws,r,5,f'=Inputs!D{n}',I0);put(ws,r,7,f'=Inputs!E{n}',I0)
    for c,a_,b_,m in((8,'G','E',D1),(9,'H','E',D3),(10,'F','E',P),(11,'I','F',D1),(12,'J','F',D3),(13,'N','E',D1),(14,'K','E',D2),(15,'L','E',D2),(16,'M','E',D3)):put(ws,r,c,f'=Inputs!{a_}{n}/Inputs!{b_}{n}',m)
    r+=1
sm_=A['bstr'];put(ws,r,1,'Used for small shops: blend by the strip-mall share on Assumptions',font=B)
put(ws,r,5,f'=IF({sm_}<1,E{sr0},0)+IF({sm_}>0,E{sr0+1},0)',I0,B);put(ws,r,7,f'=IF({sm_}<1,G{sr0},0)+IF({sm_}>0,G{sr0+1},0)',I0,B)
for c,m in((8,D1),(9,D3),(10,P),(13,D1),(14,D2),(15,D2),(16,D3)):put(ws,r,c,f'={sm_}*{CL(c)}{sr0+1}+(1-{sm_})*{CL(c)}{sr0}',m,B)
for c,m in((11,D1),(12,D3)):put(ws,r,c,f'=({sm_}*J{sr0+1}*{CL(c)}{sr0+1}+(1-{sm_})*J{sr0}*{CL(c)}{sr0})/J{r}',m,B)
SRW=r;r+=1;put(ws,r,1,'Strip malls hold restaurants and are 84% of ComStock floor area at this size in DC. A street of separate shops is closer to the stand-alone row (independent check, correction 10).',font=G);r+=2
sec(ws,r,'2. Intensity used by Path B for each building use and size, after the mapping on Assumptions. Per gross sq ft',22);r+=1
head(ws,r,['Building use','Size band (sq ft)','Source','Library type','Models at this size','Sizes used','Floor area behind it (sq ft)','Electricity (kWh/sq ft)','Gas (therms/sq ft)','Share heated by gas, oil or propane','Electricity where gas-heated (kWh/sq ft)','Gas where gas-heated (therms/sq ft)','District heat (kBtu/sq ft)','Of which electric heating (kWh/sq ft)','Of which cooling (kWh/sq ft)','Of which gas heating (therms/sq ft)','Electricity used, after the weather switch (kWh/sq ft)','Gas used, after the weather switch (therms/sq ft)','Electricity at 2024 degree days (kWh/sq ft)','Gas at 2024 degree days (therms/sq ft)','In-home sq ft per gross sq ft (apartments)','Common areas added (kWh/gross sq ft, apartments)']);r+=1;b0_=r
rh=f"(Inputs!$G${A['hdd']}/Inputs!$D${A['hdd']})";rc_=f"(Inputs!$G${A['cdd']}/Inputs!$D${A['cdd']})"
for u,b in keys:
    mp=lambda c:f"INDEX({MPR(c)},MATCH($A{r},{MPR('A')},0))"
    at=lambda c,x='':f'SUMIFS({LBR(c)},{LBR("B")},$D{r},{LBR("C")},$B{r}{x})';al=lambda c,x='':f'SUMIFS({LBR(c)},{LBR("B")},$D{r}{x})'
    q=lambda c,x='':f'IF($F{r}="this size",{at(c,x)},{al(c,x)})';gg=f',{LBR("D")},"Gas or oil heat"'
    sv=lambda a,b_:f'=IF($C{r}="Survey",{a},{b_})'
    ss_=b==BANDS[0];sh_=lambda c,x:f'IF($D{r}="Retail",{c}${SRW},{x})' if ss_ else x   # small shops: table 1b
    ap=lambda x,add=False:f'({x})*$U{r}'+(f'+$V{r}' if add else '')
    put(ws,r,1,u);put(ws,r,2,b);put(ws,r,3,'='+mp('B'));put(ws,r,4,sv('""',mp('C')));put(ws,r,5,sv('0',sh_('E',at('E'))),I0);put(ws,r,6,sv('"survey"',(f'IF($D{r}="Retail","table 1b",' if ss_ else '(')+f'IF(E{r}>0,"this size","all sizes"))'))
    put(ws,r,21,f'=IF($D{r}="Multifamily",{A["bn2g"]},1)',D2);put(ws,r,22,f'=IF($D{r}="Multifamily",{A["bcak"]}/{A["bgsf"]},0)',D2)
    put(ws,r,7,sv('0',sh_('G',q('F'))),I0);put(ws,r,8,sv(f"INDEX({INR('F',LB)},MATCH($A{r},{INR('A',LB)},0))",ap(sh_('H',f'({q("H")})/G{r}'),True)),D1)
    cg=f"INDEX({INR('I',LB)},MATCH($A{r},{INR('A',LB)},0))*{A['hc']}/100000"
    put(ws,r,9,sv(f'{cg}*J{r}',ap(sh_('I',f'({q("P")})/G{r}'))),D3);put(ws,r,10,sv(A['sm_gas'],sh_('J',f'({q("G")})/G{r}')),P)
    ks_=f'IF({q("F",gg)}>0,'+ap(f'({q("H",gg)})/MAX(1,{q("F",gg)})',True)+f',H{r})';ls_=f'IF({q("F",gg)}>0,'+ap(f'({q("P",gg)})/MAX(1,{q("F",gg)})')+f',IF(J{r}>0,I{r}/J{r},0))'
    put(ws,r,11,sv(f'H{r}',sh_('K',ks_)),D1);put(ws,r,12,sv(cg,sh_('L',ls_)),D3)
    for c_,k_,m_ in((13,'T',D1),(14,'I',D2),(15,'J',D2),(16,'Q',D3)):put(ws,r,c_,sv('0',ap(sh_(CL(c_),f'({q(k_)})/G{r}'))),m_)
    put(ws,r,17,f'=IF({A["bwx"]}=1,S{r},H{r})',D1);put(ws,r,18,f'=IF({A["bwx"]}=1,T{r},I{r})',D3);put(ws,r,19,f'=H{r}+N{r}*({rh}-1)+O{r}*({rc_}-1)',D1);put(ws,r,20,f'=I{r}+P{r}*({rh}-1)',D3);r+=1
BB=(b0_,r-1);BL=lambda c,u='$A{r}',b='$B{r}':f"SUMIFS(PathB_Library!${c}${BB[0]}:${c}${BB[1]},PathB_Library!$A${BB[0]}:$A${BB[1]},{u.format(r=r)},PathB_Library!$B${BB[0]}:$B${BB[1]},{b.format(r=r)})"
put(ws,r,1,'"All sizes": no segment of five models at that size, so the average over all sizes is used. Survey rows: CBECS 2018 mean, one value for every size; gas is the survey figure for gas-using buildings times the ComStock share of DC floor area heated by gas. Apartments: ResStock use is per sq ft inside the home, so it is multiplied by the in-home share of gross area, and common areas are added as their own line (correction 2).',font=G);ws.freeze_panes='E4'
# ----------------------------------------------------------------- PathB_Stock
ws=S['PathB_Stock'];title(ws,'Path B, stock: local floor area x library intensity. Building types are not scaled','Columns A to T match Step4_Stock_energy. Nothing here is measured. Flag C = the same use and size was scored against five or more DC buildings; U = not scored. The gap to utility sales is one "not placed" line, in the calibration block below.')
widths(ws,[52,18,24,14,16,16,16,17,17,17,15,15,15,16,16,18,12,12,12,10]+[16]*17);r=4
head(ws,r,['Building use','Size band (sq ft)','Main heating fuel','Benchmarked records used','Benchmarked floor area (sq ft)','Modelled floor area (sq ft)','Total floor area (sq ft)','Electricity, measured (kWh)','Electricity, modelled (kWh)','Electricity, total (kWh)','Gas, measured (therms)','Gas, modelled (therms)','Gas, total (therms)','Other energy, measured (kBtu)','District heat, library (kBtu)','Site energy, total (kBtu)','Electricity (kWh/sq ft)','Gas (therms/sq ft)','Site energy (kBtu/sq ft)','Flag','Local records, this use and size (sq ft)','Library floor area, this use and size (sq ft)','Floor area chosen, this use and size (sq ft)','Share in this heating fuel','Electricity before calibration (kWh/sq ft)','Gas before calibration (therms/sq ft)','Electricity before calibration (kWh)','Gas before calibration (therms)','Electricity, local floor area (kWh)','Electricity, library floor area (kWh)','Gas, local floor area (therms)','Gas, library floor area (therms)','Rival: national survey, electricity (kWh)','Rival: national survey, gas (therms)','At 2024 degree days, electricity (kWh)','At 2024 degree days, gas (therms)']);r+=1;assert r==S4[0]
end=S4[1]+1;ca=end+9+len(USES)   # calibration block starts here (row numbers fixed below)
A['bf']=f'PathB_Stock!$B${ca+16}';A['bfg']=f'PathB_Stock!$B${ca+28}'
for u,b,f in rows:
    put(ws,r,1,u);put(ws,r,2,b);put(ws,r,3,FU[f])
    for c in(4,5,8,11,14):put(ws,r,c,0,I0)
    put(ws,r,21,f"=SUMIFS(Inputs!$E${AP[0]}:$E${AP[1]},Inputs!$A${AP[0]}:$A${AP[1]},$A{r},Inputs!$B${AP[0]}:$B${AP[1]},$B{r})",I0);put(ws,r,22,f'=SUMIFS({LBR("F")},{LBR("B")},$A{r},{LBR("C")},$B{r})/IF($A{r}="Multifamily",{A["bn2g"]},1)',I0);put(ws,r,23,f'=IF({A["bvar"]}=1,U{r},V{r})',I0)
    J=BL('J');Q=BL('Q');H_=BL('H');K=BL('K');Rg=BL('R');Ig=BL('I');Lg=BL('L')
    ks=f'{K}*{Q}/{H_}';ls=f'IF({Ig}=0,0,{Lg}*{Rg}/{Ig})'
    if f=='A':x,y,z='1',Q,Rg
    elif f=='G':x,y,z=J,ks,ls
    else:x,y,z=f'1-{J}',f'IF({J}=1,0,({Q}-{J}*{ks})/(1-{J}))',f'IF({J}=1,0,({Rg}-{J}*{ls})/(1-{J}))'
    put(ws,r,24,'='+x,P);put(ws,r,25,'='+y,D1);put(ws,r,26,'='+z,D3)
    put(ws,r,6,f'=W{r}*X{r}',I0);put(ws,r,7,f'=E{r}+F{r}',I0);put(ws,r,27,f'=F{r}*Y{r}',I0);put(ws,r,28,f'=F{r}*Z{r}',I0)
    for c,a,i in((29,'U','Y'),(30,'V','Y'),(31,'U','Z'),(32,'V','Z')):put(ws,r,c,f'={a}{r}*X{r}*{i}{r}',I0)
    put(ws,r,9,f"=AA{r}*{A['bf']}",I0);put(ws,r,10,f'=H{r}+I{r}',I0);put(ws,r,12,f"=AB{r}*IF(A{r}=\"Multifamily\",1,{A['bfg']})",I0);put(ws,r,13,f'=K{r}+L{r}',I0)
    put(ws,r,15,'='+('0' if f=='G' else f'W{r}*{BL("M")}'),I0);put(ws,r,16,f"=J{r}*{A['kb']}+M{r}*{A['kt']}+N{r}+O{r}",I0)
    for c,n in((17,'J'),(18,'M'),(19,'P')):put(ws,r,c,f'=IF(G{r}=0,0,{n}{r}/G{r})',D1 if c!=18 else D3)
    put(ws,r,20,f"=IF(F{r}=0,\"none\",IF(AND({A['bsc']}=1,SUMIFS({MR('D')},{MR('A')},$A{r},{MR('B')},$B{r})>=5),\"C\",\"U\"))")
    put(ws,r,33,f"=IF(A{r}=\"Multifamily\",AA{r},F{r}*INDEX({INR('F',LB)},MATCH($A{r},{INR('A',LB)},0)))",I0);put(ws,r,34,f"=IF(A{r}=\"Multifamily\",AB{r},F{r}*INDEX({INR('I',LB)},MATCH($A{r},{INR('A',LB)},0))*{A['hc']}/100000*{A['sm_gas']})",I0)
    put(ws,r,35,f'=AA{r}*{BL("S")}/{Q}',I0);put(ws,r,36,f'=IF({Rg}=0,0,AB{r}*{BL("T")}/{Rg})',I0);r+=1
assert r==A['s4t'];put(ws,r,1,'Total',font=B)
for c in list(range(4,17))+list(range(27,37)):put(ws,r,c,f'=SUM({CL(c)}{S4[0]}:{CL(c)}{r-1})',I0,B)
for c,n in((17,'J'),(18,'M'),(19,'P')):put(ws,r,c,f'={n}{r}/G{r}',D1 if c!=18 else D3,B)
T_=r;PR=lambda c:f"PathB_Stock!${c}${S4[0]}:${c}${S4[1]}";NM=lambda c:f'SUMIFS({c}{S4[0]}:{c}{S4[1]},$A{S4[0]}:$A{S4[1]},"<>Multifamily")'
A['bAact']=f"=IF({A['bvar']}=1,SUM(Inputs!E{AP[0]}:E{AP[1]}),SUM({LBR('F')})+SUMIFS({LBR('F')},{LBR('B')},\"Multifamily\")*(1/{A['bn2g']}-1))";A['bU']=f'PathB_Stock!$AA${T_}';A['bfed']=f'SUMIFS({PR("AA")},{PR("A")},"Federal")';A['bgA']=f'SUMIFS({PR("L")},{PR("A")},"Multifamily")';A['bgAc']=f'{A["bgA"]}*(1-{A["gascom"]})'
r+=2;sec(ws,r,'Floor area: the two choices beside what Path A finds for DC (million sq ft)',10);r+=1
hd_=['Building use','','','','Local property records','ComStock and ResStock','Path A: benchmarked as reported, plus assessor','Local records against Path A','Library against Path A','Direct match in the library?'];head(ws,r,hd_);r+=1;a0_=r
W2R=lambda c:f"'Step2_Whole_stock'!${c}${W2[0]}:${c}${W2[1]}"
for k in USES:
    put(ws,r,1,k);put(ws,r,5,f'=SUMIFS(Inputs!$E${AP[0]}:$E${AP[1]},Inputs!$A${AP[0]}:$A${AP[1]},$A{r})/1E6',D1);put(ws,r,6,f'=SUMIFS({LBR("F")},{LBR("B")},$A{r})/IF($A{r}="Multifamily",{A["bn2g"]},1)/1E6',D1);put(ws,r,7,f"=SUMIFS({W2R('G')},{W2R('A')},$A{r})/1E6",D1)
    put(ws,r,8,f'=E{r}/G{r}-1','+0%;-0%');put(ws,r,9,f'=F{r}/G{r}-1','+0%;-0%');put(ws,r,10,f"=IF(INDEX({MPR('E')},MATCH($A{r},{MPR('A')},0))=1,\"yes\",\"no: \"&IF(INDEX({MPR('B')},MATCH($A{r},{MPR('A')},0))=\"Survey\",\"national survey\",\"proxy\"))");r+=1
def tot_(l,f,b=True):
    global r
    put(ws,r,1,l,font=B if b else None)
    for c in(5,6,7):put(ws,r,c,f(CL(c)),D1,B if b else None)
    put(ws,r,8,f'=E{r}/G{r}-1','+0%;-0%');put(ws,r,9,f'=F{r}/G{r}-1','+0%;-0%');r+=1
ix_=lambda k:a0_+USES.index(k)
tot_('Total',lambda c:f'=SUM({c}{a0_}:{c}{a0_+len(USES)-1})');A['areaT']=r-1
tot_('Office, Federal and District government together',lambda c:f"={c}{ix_('Office')}+{c}{ix_('Federal')}+{c}{ix_('District government')}",False)
tot_('Everything except apartments',lambda c:f"=SUM({c}{a0_}:{c}{a0_+len(USES)-1})-{c}{ix_('Multifamily')}",False)
put(ws,r,1,'ComStock counts government space as offices, so compare the group line. ResStock area is inside homes, divided here by the in-home share of gross area. Path A area is itself part assessor: agreement of local records with it is partly built in.',font=G);r+=2
assert r<=ca,(r,ca);r=ca
sec(ws,r,'Calibration: electricity (kWh)',10);r+=1
head(ws,r,['Line','Path B as set on Assumptions','Local floor area','Library floor area','','','','','','Note']);r+=1
IY=f"MATCH({A['yr']},Inputs!$D${EY}:$G${EY},0)";ey=lambda k:f"INDEX(Inputs!$D${A['e8_'+k]}:$G${A['e8_'+k]},{IY})"
def bl(l,fs,m=I0,n=None,b=False):
    global r
    put(ws,r,1,l,font=B if b else None,wrap=True)
    for c,f in zip((2,3,4),fs):put(ws,r,c,'='+f,m,B if b else None)
    if n:put(ws,r,10,n,font=G)
    r+=1;return r-1
same=lambda f:[f]*3;K3=('AA','AC','AD');G3=('AB','AE','AF')
c1=bl('Commercial-class sales, EIA-861',same(ey('Commercial')),n='Year set on Assumptions')
c2=bl('Plus: master-metered apartment schedule',same(A['c_mma']),n='The shared apartment rule counts it here; EIA appears to file it as residential. Zero where the utility has no such schedule')
c3=bl('Control total for this workbook\'s class',[f'{x}{c1}+{x}{c2}' for x in'BCD'],b=True,n='Path A uses Pepco schedules instead (Calibration). The large wastewater customer is in EIA\'s industrial class, so no plants line is needed')
c4=bl('Path B, whole buildings, before calibration',[f'{k}{T_}' for k in K3])
c5=bl('Less: billed to residential accounts (counted in S1)',same(A['iuT']),n='Overlap rule unchanged from Path A: individually metered flats')
c6=bl('Path B billed to this class, before calibration',[f'{x}{c4}-{x}{c5}' for x in'BCD'],b=True)
c7=bl('Path B against the control total, before calibration',[f'{x}{c6}/{x}{c3}-1' for x in'BCD'],'+0.0%;-0.0%',b=True)
c8=bl('Factor that would close it',[f'({x}{c3}+{x}{c5})/{x}{c4}' for x in'BCD'],D3,'Scales whole buildings, flats included, while the residential-billed line is held fixed, as in Path A')
c9=bl('Same, against 2018 sales (matches the stock and weather year)',[f"(Inputs!$H${A['e8_Commercial']}+{x}{c2}+{x}{c5})/{x}{c4}" for x in'BCD'],D3,'Only the commercial sales are 2018; the two apartment lines are 2024. DC commercial sales fell between the two years')
c10=bl('2024 commercial sales against 2018',same(f"Inputs!$F${A['e8_Commercial']}/Inputs!$H${A['e8_Commercial']}-1"),'+0.0%;-0.0%')
CM=[u for u in USES if MAPB[u][2]==1 and u!='Multifamily'];su=lambda k,l:'('+'+'.join(f'SUMIFS({PR(k)},{PR("A")},"{u}")' for u in l)+')';OT=[u for u in USES if u not in CM]
cca=bl('Of which common areas of apartment buildings (visible line, before calibration)',[f'SUMPRODUCT(({PR("A")}="Multifamily")*{PR(k)}*{PR("X")})*{A["bcak"]}/{A["bgsf"]}' for k in('W','U','V')],n='Kilowatt-hours a flat on Assumptions, over gross sq ft a flat. ResStock leaves these out')
cma=bl('Factor on the types ComStock models alone, if the other uses are right at library and survey levels',[f'({x}{c3}+{x}{c5}-{su(k,OT)})/{su(k,CM)}' for x,k in zip('BCD',K3)],D3,'Scaling only the modelled types is the right idea, but their share of sales is not known')
cmb=bl('Same, if the other uses are at Path A levels (DC only)',[f"({x}{c3}+{x}{c5}-("+'+'.join(f'SUMIFS({SRA("J")},{SRA("A")},"{u}")' for u in OT)+f'))/{su(k,CM)}' for x,k in zip('BCD',K3)],D3,'The two lines fall on either side of 1. A community without benchmarking cannot choose between them, so types are left unscaled')
r=ca+16;c11=bl('Factor applied to electricity',[f"IF({A['bon']}=1,MAX({A['fmin']},MIN({A['fmax']},{x}{c8})),1)" for x in'BCD'],D3,b=True,n='1.000 unless the scaling switch on Assumptions is on');assert c11==ca+16
cnp=bl('NOT PLACED: billed electricity the library does not put on any building type',[f'{x}{c3}+{x}{c5}-{x}{c4}*{x}{c11}' for x in'BCD'],b=True,n='One line for the whole city. It is not spread over building types. Positive = the library is short of sales')
A['bnp']=f'PathB_Stock!$B${cnp}';A['bfma']=f'PathB_Stock!$B${cma}';A['bfmb']=f'PathB_Stock!$B${cmb}';A['bcca']=f'PathB_Stock!$B${cca}'
r=ca+19;sec(ws,r,'Calibration: gas (therms)',10);r+=1
g1=bl('Commercial gas sales, EIA-176',same(A['gC']));g2=bl('Less: large plants (EPA greenhouse gas reporting)',same(f"{A['gP']}*{A['bpl']}"));g3=bl('Control total',[f'{x}{g1}-{x}{g2}' for x in'BCD'],b=True)
g4=bl('Path B gas on commercial accounts, before calibration',[f"SUM({k}{S4[0]}:{k}{S4[1]})-SUMIFS({k}{S4[0]}:{k}{S4[1]},$A{S4[0]}:$A{S4[1]},\"Multifamily\")*(1-{A['gascom']})" for k in G3],n='Apartment gas is residential by the EIA-176 rule, so it is left out and never scaled')
g5=bl('Path B against the control total',[f'{x}{g4}/{x}{g3}-1' for x in'BCD'],'+0.0%;-0.0%',b=True)
g6=bl('Factor that would close it on all sales, plants included',[f'{x}{g1}/{x}{g4}' for x in'BCD'],D3);g7=bl('Factor that would close it after plants',[f'{x}{g3}/{x}{g4}' for x in'BCD'],D3,'Above the specification limit of 2, and PathB_Score shows it hurts. Not applied by default')
r=ca+28;g8=bl('Factor applied to gas',[f"IF({A['bgas']}=1,MAX({A['fmin']},MIN({A['fmax']},{x}{g7})),1)" for x in'BCD'],D3,b=True);assert g8==ca+28
g9=bl('Unexplained commercial gas after Path B',[f'{x}{g3}-{x}{g4}*{x}{g8}' for x in'BCD'],b=True)
A['bC']=f'PathB_Stock!$B${c3}';A['bfn']=f'PathB_Stock!$B${c8}';A['bfgn']=f'PathB_Stock!$B${g7}';A['bgC']=f'PathB_Stock!$B${g3}';A['bgR']=f'PathB_Stock!$B${g9}';A['bpre']=f'PathB_Stock!$B${c7}';A['bfgraw']=f'PathB_Stock!$B${g6}';A['bfn2']=f'PathB_Stock!$D${c8}';A['bfgn2']=f'PathB_Stock!$D${g7}';A['bf18']=f'PathB_Stock!$B${c9}';A['bgpre']=f'PathB_Stock!$B${g5}'
r+=1;sec(ws,r,'Path B beside Path A, by building use (whole buildings). Not a test',10);r+=1
head(ws,r,['Building use','','','','Path A electricity (GWh)','Path B electricity, unscaled (GWh)','Path B electricity, as used (GWh)','As used, against Path A','Path A gas (million therms)','Path B gas as used (million therms)']);r+=1;z_=r
for k in USES:
    put(ws,r,1,k);q=lambda c,f:f"SUMIFS({f(c)},{f('A')},$A{r})/1E6"
    put(ws,r,5,'='+q('J',SRA),I0);put(ws,r,6,'='+q('AA',PR),I0);put(ws,r,7,'='+q('J',PR),I0);put(ws,r,8,f'=IF(E{r}=0,0,G{r}/E{r}-1)','+0%;-0%');put(ws,r,9,'='+q('M',SRA),D1);put(ws,r,10,'='+q('M',PR),D1);r+=1
put(ws,r,1,'Total',font=B)
for c,m in((5,I0),(6,I0),(7,I0),(9,D1),(10,D1)):put(ws,r,c,f'=SUM({CL(c)}{z_}:{CL(c)}{r-1})',m,B)
put(ws,r,8,f'=G{r}/E{r}-1','+0%;-0%',B);ws.freeze_panes='D5'
# ----------------------------------------------------------------- Active_stock
ws=S['Active_stock'];title(ws,'Active stock: Path A or Path B, by the switch on Assumptions','Pass-through only. Results and Combine read this sheet. Same rows and columns as Step4_Stock_energy and PathB_Stock.');widths(ws,[24,18,24,11,16,16,16,17,17,17,15,15,15,16,16,18,12,12,12,10])
for c in range(1,21):x=put(ws,4,c,f"='Step4_Stock_energy'!{CL(c)}4",font=H,fill=HF);x.alignment=Alignment(wrap_text=True,vertical='center')
ws.row_dimensions[4].height=62
for i in range(S4[0],A['s4t']+1):
    for c in range(1,21):
        if i==A['s4t'] and c in(2,3,20):continue
        if c<4:put(ws,i,c,f"='Step4_Stock_energy'!{CL(c)}{i}");continue
        put(ws,i,c,f"=IF({A['path']}=\"B\",PathB_Stock!{CL(c)}{i},'Step4_Stock_energy'!{CL(c)}{i})",D3 if c==18 else D1 if c in(17,19) else I0,B if i==A['s4t'] else None)
ws.freeze_panes='D5'
# ----------------------------------------------------------------- PathB_Score
ws=S['PathB_Score'];title(ws,'Path B, scored against DC measured buildings (benchmarking, 2018 to 2024)','Measured: Step1_Measured, by use and size. Predicted: library intensity x the measured floor area of the same buildings, so floor-area error is not in the score. 2025 records were not opened.')
widths(ws,[46,18]+[14]*50);r=4
put(ws,3,1,'PLACE',font=Font(bold=True,color='C00000'));put(ws,r,1,'Factors come from citywide sales (PathB_Stock), not from these buildings. "Survey" is CBECS national intensity by type. "Citywide average" is billed sales divided by floor area, one number for every building. Apartments: the survey has none, so it takes the same value as Path B, on gross area with common areas.',font=G);r+=2
sec(ws,r,'1. Factors and averages used in the score',14);r+=1;head(ws,r,['Item','Electricity','Gas','Basis']);r+=1
F_=S4[0];L_=S4[1];ctl=f"({A['bC']}+{A['iuT']})";fr2=r
for l,e,g,m,n in(('Path B factor',A['bfn'],A['bfgn'],D3,'Factor that closes sales, applied here even when the switch is off'),('National survey factor',f'{ctl}/PathB_Stock!$AG${T_}',f"{A['bgC']}/(PathB_Stock!$AH${T_}-SUMIFS({PR('AH')},{PR('A')},\"Multifamily\"))",D3,'Same floor area and sales'),('Citywide average (kWh/sq ft; therms/sq ft)',f'{ctl}/PathB_Stock!$F${T_}',f"{A['bgC']}/(PathB_Stock!$F${T_}-SUMIFS({PR('F')},{PR('A')},\"Multifamily\"))",D3,'Gas: outside apartments'),('Path B factor at 2024 degree days',f'{ctl}/PathB_Stock!$AI${T_}',f"{A['bgC']}/(PathB_Stock!$AJ${T_}-SUMIFS({PR('AJ')},{PR('A')},\"Multifamily\"))",D3,'')):
    put(ws,r,1,l);put(ws,r,2,'='+e,m);put(ws,r,3,'='+g,m);put(ws,r,4,n,font=G);r+=1
fB,fC,fA_,fW=[(f'$B${fr2+i}',f'$C${fr2+i}') for i in range(4)]
r+=1;head(ws,r,['Electricity, by year of sales']+[2018,2022,2023,2024]+['Basis']);r+=1;fy0=r;YC_={2018:'H',2022:'D',2023:'E',2024:'F'};FY={2018:'B',2022:'C',2023:'D',2024:'E'}   # column on Inputs, column here
for l,d_,m in(('Path B factor',f"PathB_Stock!$AA${T_}",D3),('National survey factor',f'PathB_Stock!$AG${T_}',D3),('Citywide average (kWh/sq ft)',f'PathB_Stock!$F${T_}',D3)):
    put(ws,r,1,l)
    for y_ in FY:put(ws,r,'ABCDE'.index(FY[y_])+1,f"=(Inputs!${YC_[y_]}${A['e8_Commercial']}+{A['c_mma']}+{A['iuT']})/{d_}",m)
    put(ws,r,6,'Commercial sales of that year (EIA-861M) plus the two apartment lines of 2024. No 2019 to 2021 sales are held here',font=G);r+=1
FYA=lambda i,y_:f'${FY[y_]}${fy0+i}'
r+=1;sec(ws,r,'2. Segment by segment',52);r+=1
M_=['Path B, uncalibrated','Path B, calibrated','Survey, uncalibrated','Survey, calibrated','Citywide average','Path B, 2024 degree days','Path B, 2024 degree days, calibrated']
hh=['Building use','Size band (sq ft)','Group','Records','Measured floor area (sq ft)','Measured electricity (kWh)','Measured gas (therms)','Measured electricity (kWh/sq ft)','Measured gas (therms/sq ft)']+['Electricity: '+x+' (kWh/sq ft)' for x in M_]+['Gas: '+x+' (therms/sq ft)' for x in M_]+['Electricity error: '+x for x in M_[:5]]+['Gas error: '+x for x in M_[:5]]
hh+=['Rank: measured electricity','Rank: Path B electricity','Rank: survey electricity','Rank: measured gas','Rank: Path B gas','Rank: survey gas','Rank within group: measured electricity','Rank within group: Path B electricity','Rank within group: survey electricity','Rank within group: measured gas','Rank within group: Path B gas','Rank within group: survey gas']
head(ws,r,hh);ws.row_dimensions[r].height=78;r+=1
mk=[k for k in keys if any(s_['use']==k[0] and s_['band']==k[1] and s_['n']>0 for s_ in seg)];GRP=[('Modelled by ComStock',[k for k in mk if MAPB[k[0]][2]==1 and k[0]!='Multifamily']),('Apartments (ResStock)',[k for k in mk if k[0]=='Multifamily']),('Not modelled (survey used)',[k for k in mk if MAPB[k[0]][2]==0])]
g0=r;gr={}
for g,ks_ in GRP:
    a_=r
    for u,b in ks_:
        put(ws,r,1,u);put(ws,r,2,b);put(ws,r,3,g);mm=lambda c:f"SUMIFS({MR(c)},{MR('A')},$A{r},{MR('B')},$B{r})"
        put(ws,r,4,'='+mm('D'),I0);put(ws,r,5,'='+mm('E'),I0);put(ws,r,6,'='+mm('F'),I0);put(ws,r,7,'='+mm('G'),I0);put(ws,r,8,f'=F{r}/E{r}',D1);put(ws,r,9,f'=G{r}/E{r}',D3)
        apt=u=='Multifamily';ci=lambda c:f"INDEX({INR(c,LB)},MATCH($A{r},{INR('A',LB)},0))"
        put(ws,r,10,'='+BL('Q'),D1);put(ws,r,11,f'=J{r}*{fB[0]}',D1);put(ws,r,12,f'=J{r}' if apt else '='+ci('F'),D1);put(ws,r,13,f'=L{r}*{fC[0]}',D1);put(ws,r,14,f'={fA_[0]}',D1);put(ws,r,15,'='+BL('S'),D1);put(ws,r,16,f'=O{r}*{fW[0]}',D1)
        x=lambda f:'' if apt else f'*{f}'   # apartment gas is residential: never scaled
        put(ws,r,17,'='+BL('R'),D3);put(ws,r,18,f'=Q{r}{x(fB[1])}',D3);put(ws,r,19,f'=Q{r}' if apt else f"={ci('I')}*{A['hc']}/100000*{A['sm_gas']}",D3);put(ws,r,20,f'=S{r}{x(fC[1])}',D3);put(ws,r,21,f'={fA_[1]}',D3);put(ws,r,22,'='+BL('T'),D3);put(ws,r,23,f'=V{r}{x(fW[1])}',D3)
        for i in range(5):put(ws,r,24+i,f'={CL(10+i)}{r}/$H{r}-1','+0%;-0%');put(ws,r,29+i,f'={CL(17+i)}{r}/$I{r}-1','+0%;-0%')
        r+=1
    gr[g]=(a_,r-1)
gE=r-1;rk=lambda c,a,b_:f'=SUMPRODUCT(({c}${a}:{c}${b_}<{c}{{i}})+0.5*({c}${a}:{c}${b_}={c}{{i}}))+0.5'
for g,(a,b_) in gr.items():
    for i in range(a,b_+1):
        for j,c in enumerate(('H','J','L','I','Q','S')):put(ws,i,34+j,rk(c,g0,gE).format(i=i),D1);put(ws,i,40+j,rk(c,a,b_).format(i=i),D1)
r+=1;sec(ws,r,'3. Scores by group of building types',14);r+=1
put(ws,r,1,'Total error: predicted over measured energy, less 1. Average segment error: absolute errors added up, as a share of measured energy. Rank match: 1 = the library puts segments in the measured order, 0 = no relation.',font=G);r+=1
SG=[('Modelled by ComStock',gr['Modelled by ComStock'],'m',40),('Modelled by ComStock, plus apartments',(g0,gr['Apartments (ResStock)'][1]),'a',None),('All measured segments',(g0,gE),'t',34)]
for fuel,mc,pc,rc0,fm in(('Electricity','F',10,0,'E'),('Gas','G',17,3,'G')):
    for gl,(a,b_),gk,rkc in SG:
        head(ws,r,[f'{fuel}: {gl}','Segments','Total error','Average segment error','Segments within 20%','Rank match']);ws.row_dimensions[r].height=34;r+=1
        for i,m in enumerate(M_):
            X_=f'${CL(pc+i)}${a}:${CL(pc+i)}${b_}';D_=f'$E${a}:$E${b_}';E_=f'${mc}${a}:${mc}${b_}';kk=('B','Bcal','C','Ccal','avg','W','Wcal')[i];pre='' if fuel=='Electricity' else 'g'
            put(ws,r,1,m);put(ws,r,2,b_-a+1);put(ws,r,3,f'=SUMPRODUCT({X_},{D_})/SUM({E_})-1','+0.0%;-0.0%',B);put(ws,r,4,f'=SUMPRODUCT(ABS({X_}*{D_}-{E_}))/SUM({E_})',P,B);put(ws,r,5,f'=SUMPRODUCT(--(ABS({X_}*{D_}/{E_}-1)<=0.2))',I0)
            if rkc and i<4:
                c1_,c2_=CL(rkc+rc0),CL(rkc+rc0+(1 if i<2 else 2));put(ws,r,6,f'=CORREL({c1_}{a}:{c1_}{b_},{c2_}{a}:{c2_}{b_})',D2)
            elif i==4:put(ws,r,6,'none')
            sfx='' if gk=='m' else '_'+gk;A[f'b{pre}_{kk}{sfx}']=f'PathB_Score!$C${r}';A[f'w{pre}_{kk}{sfx}']=f'PathB_Score!$D${r}'
            if rkc and i in(0,2):A[f'r{pre}_{kk}{sfx}']=f'PathB_Score!$F${r}'
            r+=1
        r+=1
put(ws,r,1,f"=\"Resampling (Inputs, block Y), energy-weighted, 2024: unscaled, ComStock beat the survey in \"&TEXT(Inputs!G{A['bo']},\"0%\")&\" of redraws, which is not a clear win, and the citywide average in \"&TEXT(Inputs!H{A['bo']},\"0%\")&\". Scaled, it beat the survey in \"&TEXT(Inputs!G{A['bo']+1},\"0%\")&\" but the citywide average in only \"&TEXT(Inputs!H{A['bo']+1},\"0%\")&\". Read section 7 before quoting either.\"",font=B);r+=2
def bytab(lab,items,col,key):
    global r
    sec(ws,r,lab,14);r+=1
    head(ws,r,[lab.split(',')[0].split('. ')[1],'Group','Records','Measured floor area (sq ft)','Measured (kWh/sq ft)','Path B, uncalibrated (kWh/sq ft)','Electricity error: uncalibrated','Electricity error: calibrated','Survey error: uncalibrated','Survey error: calibrated','Citywide average error','Measured gas (therms/sq ft)','Gas error: uncalibrated','Gas error: calibrated','Electricity error at 2024 degree days','Gas error at 2024 degree days','Larger electricity error of the two (size)','Error uncalibrated (size)']);r+=1;t0=r
    rg=lambda c:f'${c}${g0}:${c}${gE}'
    for k,g in items:
        put(ws,r,1,k);put(ws,r,2,g);z=lambda c:f'SUMIFS({rg(c)},{rg(col)},$A{r})';pz=lambda c:f'SUMPRODUCT(({rg(col)}=$A{r})*{rg(c)}*{rg("E")})'
        put(ws,r,3,'='+z('D'),I0);put(ws,r,4,'='+z('E'),I0);put(ws,r,5,f'={z("F")}/D{r}',D1);put(ws,r,6,f'={pz("J")}/D{r}',D1)
        for c,s_ in((7,'J'),(8,'K'),(9,'L'),(10,'M'),(11,'N'),(15,'O')):put(ws,r,c,f'={pz(s_)}/{z("F")}-1','+0%;-0%')
        put(ws,r,12,f'={z("G")}/D{r}',D3)
        for c,s_ in((13,'Q'),(14,'R'),(16,'V')):put(ws,r,c,f'={pz(s_)}/{z("G")}-1','+0%;-0%')
        put(ws,r,17,f'=MAX(ABS(G{r}),ABS(H{r}))',P);put(ws,r,18,f'=ABS(G{r})',P);r+=1
    r+=1;return(t0,r-2)
UI=[(u,g) for g,ks_ in GRP for u in dict.fromkeys(k[0] for k in ks_)]
UT=bytab('4. Building use, all sizes together',UI,'A','u');BT=bytab('5. Size band, all uses together',[(b,'') for b in BANDS[1:]],'B','b')
put(ws,r-1,1,'10,000-25,000 sq ft: mostly District-owned buildings, a type ComStock does not model. Nothing under 10,000 sq ft reports, so small buildings are not scored at all.',font=G);r+=1
# ---- 6. year by year, 7. three weightings
YS_=list(range(2018,2025));sec(ws,r,'6. The same comparison in every year, buildings of 50,000 sq ft and over: ComStock describes 2018',37);r+=1
put(ws,r,1,'Same screens every year. Only this size is used, because the reporting rule changed for smaller buildings in 2022. The 2024 column uses 2024 records only, so it differs a little from section 2, which carries some 2022 and 2023 records.',font=G);r+=1
head(ws,r,['Building use','Group','Library (kWh/sq ft)','Survey (kWh/sq ft)']+[f'Library error, {y_}' for y_ in YS_]+[f'Survey error, {y_}' for y_ in YS_]+[f'Measured, {y_} (kWh/sq ft)' for y_ in YS_]+[f'Library scaled to that year\'s sales, error, {y_}' for y_ in FY]+[f'Survey scaled, error, {y_}' for y_ in FY]+[f'Citywide average, error, {y_}' for y_ in FY]+['Buildings, 2018','Buildings, 2024']);ws.row_dimensions[r].height=78;r+=1
YU=[u for u in YUSE];ym=[u for u in YU if u in CM];yo=[u for u in YU if u not in CM];y0=r;YR_={}
IYc=lambda k,y_,n:f"Inputs!${CL(4+y_-2018)}${A[k]+n}"
def yrow(u):
    global r
    n=YUSE.index(u);put(ws,r,1,u);put(ws,r,2,'Modelled by ComStock' if u in CM else 'Apartments (ResStock)' if u=='Multifamily' else 'Not modelled (survey used)')
    put(ws,r,3,'='+BL('H',b=f'"{BANDS[3]}"'),D1);put(ws,r,4,f'=C{r}' if u=='Multifamily' else f"=INDEX({INR('F',LB)},MATCH($A{r},{INR('A',LB)},0))",D1)
    for i,y_ in enumerate(YS_):
        k_=f"{IYc('yk',y_,n)}/{IYc('yA',y_,n)}";bl_=lambda x:f"=IF({IYc('yn',y_,n)}=0,\"\",{x})"
        put(ws,r,5+i,bl_(f'$C{r}/({k_})-1'),'+0%;-0%');put(ws,r,12+i,bl_(f'$D{r}/({k_})-1'),'+0%;-0%');put(ws,r,19+i,bl_(k_),D1)
    for i,y_ in enumerate(FY):
        e_=CL(5+y_-2018);v_=CL(12+y_-2018);k_=CL(19+y_-2018)
        put(ws,r,26+i,f'=IF({e_}{r}="","",(1+{e_}{r})*{FYA(0,y_)}-1)','+0%;-0%');put(ws,r,30+i,f'=IF({v_}{r}="","",(1+{v_}{r})*{FYA(1,y_)}-1)','+0%;-0%');put(ws,r,34+i,f'=IF({k_}{r}="","",{FYA(2,y_)}/{k_}{r}-1)','+0%;-0%')
    put(ws,r,38,'='+IYc('yn',2018,n),I0);put(ws,r,39,'='+IYc('yn',2024,n),I0);YR_[u]=r;r+=1
assert YUSE[:len(ym)]==ym
for u in ym:yrow(u)
y1=r-1;put(ws,r,1,'Types ComStock models, together',font=B);yT=r;nm_=len(ym);Yk=lambda k,y_:f"Inputs!${CL(4+y_-2018)}${A[k]}:${CL(4+y_-2018)}${A[k]+nm_-1}"
for c0_,l_ in((5,YS_),(12,YS_),(26,FY),(30,FY),(34,FY)):
    for i,y_ in enumerate(l_):put(ws,r,c0_+i,f"=SUMPRODUCT({CL(c0_+i)}{y0}:{CL(c0_+i)}{y1}+1,{Yk('yk',y_)})/SUM({Yk('yk',y_)})-1",'+0.0%;-0.0%',B)
for i,y_ in enumerate(YS_):put(ws,r,19+i,f"=SUM({Yk('yk',y_)})/SUM({Yk('yA',y_)})",D1,B)
for c in(38,39):put(ws,r,c,f'=SUM({CL(c)}{y0}:{CL(c)}{y1})',I0,B)
r+=1
for u in yo:yrow(u)
A['b18']=f'PathB_Score!$E${yT}';A['b24y']=f'PathB_Score!$K${yT}';A['c18']=f'PathB_Score!$L${yT}';A['c24y']=f'PathB_Score!$R${yT}'
for t in(f"=\"Against 2018, its own stock and weather year, ComStock reads \"&TEXT(E{yT},\"+0%;-0%\")&\". Against 2024 it reads \"&TEXT(K{yT},\"+0%;-0%\")&\". The library did not change; measured use fell. \"&TEXT({A['so_n']},\"0\")&\" offices with stable floor area used \"&TEXT(1-{A['so_24']}/{A['so_18']},\"0%\")&\" less electricity in 2024 than in 2018. So the close 2024 match is two gaps cancelling: a library that was low for its own year, and a fall in use since. How far use has fallen differs by city, so the 2024 match does not carry over.\"",
  f"=\"The survey, also a 2018 source, was \"&TEXT(L{yT},\"+0%;-0%\")&\" in 2018 and \"&TEXT(R{yT},\"+0%;-0%\")&\" in 2024. The citywide factor says the same: \"&TEXT({FYA(0,2018)},\"0.00\")&\" on 2018 sales, \"&TEXT({FYA(0,2024)},\"0.00\")&\" on 2024 sales.\""):
    x=put(ws,r,1,t,wrap=True);ws.merge_cells(start_row=r,start_column=1,end_row=r,end_column=14);ws.row_dimensions[r].height=48;r+=1
r+=1;sec(ws,r,'7. Segment error three ways, for ComStock and each rival. Electricity, types ComStock models',18);r+=1
a_,b_=gr['Modelled by ComStock'];bo_=[i for i,k in enumerate(GRP[0][1]) if k==('Office',BANDS[3])][0]+a_
hh=['Method','']
for z in('2018: 50,000 sq ft and over','2024: 50,000 sq ft and over','2024: all segments','2024: all segments, large offices left out'):hh+=[z+'. Total error',z+'. Average error, weighted by energy',z+'. Weighted by floor area',z+'. Every type or segment equal']
head(ws,r,hh);ws.row_dimensions[r].height=92;r+=1;tw0=r
for i,m in enumerate(M_[:5]):
    put(ws,r,1,m.replace('uncalibrated','unscaled').replace('calibrated','scaled to sales'))
    yc=lambda y_:CL([5+y_-2018,26+list(FY).index(y_),12+y_-2018,30+list(FY).index(y_),34+list(FY).index(y_)][i])
    def tri(c0_,e_,k_,ar_,n_,x_=''):
        put(ws,r,c0_,f'=SUMPRODUCT({e_},{k_}{x_})/SUMPRODUCT({k_}{x_})','+0.0%;-0.0%');put(ws,r,c0_+1,f'=SUMPRODUCT(ABS({e_}),{k_}{x_})/SUMPRODUCT({k_}{x_})',P,B);put(ws,r,c0_+2,f'=SUMPRODUCT(ABS({e_}),{ar_}{x_})/SUMPRODUCT({ar_}{x_})',P);put(ws,r,c0_+3,f'=SUMPRODUCT(ABS({e_}){x_})/{n_}',P)
    for c0_,y_ in((3,2018),(7,2024)):tri(c0_,f'{yc(y_)}${y0}:{yc(y_)}${y1}',Yk('yk',y_),Yk('yA',y_),nm_)
    e_=f'{CL(24+i)}${a_}:{CL(24+i)}${b_}';k_,ar_=f'$F${a_}:$F${b_}',f'$E${a_}:$E${b_}';tri(11,e_,k_,ar_,b_-a_+1);tri(15,e_,k_,ar_,b_-a_,f'*(ROW({k_})<>{bo_})')
    for j,z in enumerate(('18','24','s','x')):
        for q_,w_ in enumerate(('t','e','a','q')):A[f'v_{("B","Bcal","C","Ccal","avg")[i]}_{z}{w_}']=f'PathB_Score!${CL(3+4*j+q_)}${r}'
    r+=1
put(ws,r,1,f'="Large offices are "&TEXT(F{bo_}/SUM(F{a_}:F{b_}),"0%")&" of the measured energy in these segments, so the energy-weighted average is mostly a score for large offices. ComStock beats the survey on large offices only: with them left out, or with every segment counted once, the survey does as well or better."',font=B);A['bigo']=f'PathB_Score!$F${bo_}/SUM(PathB_Score!$F${a_}:$F${b_})';r+=1
put(ws,r,1,'"Citywide average" is scaled by definition. Survey: CBECS 2018 national mean by building type, one value for every size.',font=G);r+=2
nM=sum(1 for _,g in UI if g=='Modelled by ComStock');mr=lambda c:f'${c}${UT[0]}:${c}${UT[0]+nM-1}'
sec(ws,r,'8. What the scores say',14);r+=1
for t in(f"=\"Best of the types ComStock models, uncalibrated: \"&INDEX({mr('A')},MATCH(MIN({mr('R')}),{mr('R')},0))&\" (\"&TEXT(INDEX({mr('G')},MATCH(MIN({mr('R')}),{mr('R')},0)),\"+0%;-0%\")&\"). Worst: \"&INDEX({mr('A')},MATCH(MAX({mr('R')}),{mr('R')},0))&\" (\"&TEXT(INDEX({mr('G')},MATCH(MAX({mr('R')}),{mr('R')},0)),\"+0%;-0%\")&\"; \"&TEXT(INDEX({mr('H')},MATCH(MAX({mr('R')}),{mr('R')},0)),\"+0%;-0%\")&\" calibrated).\"",
  'Do not scale building types to sales. One factor spreads the shortfall of apartments, colleges and federal buildings over offices and hotels, which did not have it. Path B now leaves types unscaled and shows the gap to sales as one line, "not placed" (PathB_Stock).',
  f"=\"Never scored: \"&TEXT(1-SUMPRODUCT((SUMIFS({MR('D')},{MR('A')},{PR('A')},{MR('B')},{PR('B')})>=5)*{PR('AA')})/{A['bU']},\"0%\")&\" of Path B's electricity sits in building types and sizes with no benchmarked buildings, mostly small buildings and federal ones.\"",
  'Gas: ComStock\'s total for the types it models is close, but only because large misses cancel (hotels and schools high; hospitals low). Scaling to sales roughly doubles it. Do not calibrate gas.',
  f"=\"Hospitals failed the plausibility check against all health care. Against inpatient buildings, the row that fits, general hospitals use \"&TEXT(Inputs!H{A['dg']},\"0\")&\" kBtu/sq ft against \"&TEXT(Inputs!K{A['dg']},\"0\")&\", and electricity matches (\"&TEXT(Inputs!F{A['dg']},\"0.0\")&\" and \"&TEXT(Inputs!J{A['dg']},\"0.0\")&\"). The screens look sound; the comparison row was wrong, and ComStock hospitals run low (\"&TEXT(Inputs!H{A['dg']+4},\"0\")&\", from \"&Inputs!D{A['dg']+4}&\" models).\"",
  f"=\"Colleges: ComStock has none, so it is not at fault. The middle record uses \"&TEXT(Inputs!I{A['dg']+2},\"0\")&\" kBtu/sq ft, the same as the survey's \"&TEXT(Inputs!K{A['dg']+2},\"0\")&\"; the area-weighted \"&TEXT(Inputs!H{A['dg']+2},\"0\")&\" comes from a few very large campus-wide records with central plants. The records look real, but the survey row is mostly schools and is the wrong yardstick (judgment).\""):
    x=put(ws,r,1,t,wrap=True);ws.merge_cells(start_row=r,start_column=1,end_row=r,end_column=14);ws.row_dimensions[r].height=34;r+=1
r+=1;sec(ws,r,'9. Weather: 2018 library against 2024 measured',14);r+=1
for t in(f"=\"At Washington National, 2024 had \"&TEXT(Inputs!H{A['hdd']},\"+0%;-0%\")&\" heating degree days and \"&TEXT(Inputs!H{A['cdd']},\"+0%;-0%\")&\" cooling degree days against 2018 (\"&TEXT(Inputs!G{A['hdd']},\"#,##0\")&\" against \"&TEXT(Inputs!D{A['hdd']},\"#,##0\")&\"; \"&TEXT(Inputs!G{A['cdd']},\"#,##0\")&\" against \"&TEXT(Inputs!D{A['cdd']},\"#,##0\")&\").\"",
  f"=\"Only \"&TEXT({A['sm_wx']},\"0%\")&\" of ComStock's DC floor area ran on DC weather. For annual totals that nearly cancels: the files used average \"&TEXT(Inputs!I{A['hdd']},\"#,##0\")&\" heating and \"&TEXT(Inputs!I{A['cdd']},\"#,##0\")&\" cooling degree days, against \"&TEXT(Inputs!J{A['hdd']},\"#,##0\")&\" and \"&TEXT(Inputs!J{A['cdd']},\"#,##0\")&\" in the DC file. It does not cancel for hourly peaks (methods/M4 Check).\"",
  f"=\"Scaling heating and cooling end uses by degree days moves the average segment error, types ComStock models, from \"&TEXT({A['w_B']},\"0.0%\")&\" to \"&TEXT({A['w_W']},\"0.0%\")&\" for electricity and from \"&TEXT({A['wg_B']},\"0%\")&\" to \"&TEXT({A['wg_W']},\"0%\")&\" for gas. Total error moves from \"&TEXT({A['b_B']},\"+0.0%;-0.0%\")&\" to \"&TEXT({A['b_W']},\"+0.0%;-0.0%\")&\" and from \"&TEXT({A['bg_B']},\"+0%;-0%\")&\" to \"&TEXT({A['bg_W']},\"+0%;-0%\")&\". Weather is not the main source of error in electricity.\""):
    put(ws,r,1,t,wrap=True);ws.merge_cells(start_row=r,start_column=1,end_row=r,end_column=14);ws.row_dimensions[r].height=34;r+=1
r+=1;sec(ws,r,'10. The DC score is not purely national: what the national route does to it',14);r+=1
put(ws,r,1,'The line for flats billed as homes uses Pepco class data. Elsewhere it comes from Census flats x ResStock use per flat, scaled to EIA residential sales, with no master-metered schedule (README, step 6).',font=G);r+=1
head(ws,r,['Item','As scored: Pepco class data','National sources only','Note']);r+=1;nr=r
fr_n=f"Inputs!$F${A['e8_Residential']}/({A['ra_kwh']}/{A['ra_h']}*{A['ra_dw']})"
for l,a1,b1,m,n in(('Use per flat billed to a residential account (kWh)',A['flat'],f"{A['ra_k5']}/{A['ra_h5']}*{fr_n}",I0,'National: ResStock 5+ units, scaled by EIA residential sales over ResStock use x Census homes. Rooftop solar ignored'),('Flats counted',A['nfl'],A['cen5'],I0,'National: all flats in 5+ unit buildings, because master-metered ones cannot be told apart'),('Overlap line (GWh)',f"{A['iuT']}/1E6",f'C{nr}*C{nr+1}/1E6',D1,'PLUS'),('Master-metered schedule counted here (GWh)',f"{A['c_mma']}/1E6",'0',D1,'Not visible in national files'),
  ('Path B factor, 2024',f'{fB[0]}',f"(Inputs!$F${A['e8_Commercial']}+C{nr+2}*1E6)/{A['bU']}",D3,'Unscaled scores do not use it, so they do not change'),('Total error, types ComStock models, scaled',A['b_Bcal'],f"(1+{A['b_B']})*C{nr+4}-1",'+0.0%;-0.0%',''),('Average segment error, energy-weighted, scaled',A['w_Bcal'],f"SUMPRODUCT(ABS($J${a_}:$J${b_}*C{nr+4}*$E${a_}:$E${b_}-$F${a_}:$F${b_}))/SUM($F${a_}:$F${b_})",P,'')):
    put(ws,r,1,l);put(ws,r,2,'='+a1,m);put(ws,r,3,'='+b1,m);put(ws,r,4,'' if n=='PLUS' else n,font=G);r+=1
A['fnat']=f'PathB_Score!$C${nr+4}';A['bnat']=f'PathB_Score!$C${nr+5}';r+=1
sec(ws,r,'11. What makes DC unlike other places, and which way it pushes',14);r+=1
S2=lambda u,b=None:f"SUMIFS({W2R('G')},{W2R('A')},\"{u}\""+(f",{W2R('B')},\"{b}\"" if b else '')+')'
nonA=f"('Step2_Whole_stock'!$G${A['w2t']}-{S2('Multifamily')})"
for t in(f"=\"Federal buildings are \"&TEXT({S2('Federal')}/{nonA},\"0%\")&\" of floor area outside apartments. None is measured, so the citywide factor rests partly on a guess. Most places have far less, which should make their factor easier to read.\"",
  f"=\"Large private offices (50,000 sq ft and over) are another \"&TEXT({S2('Office',BANDS[3])}/{nonA},\"0%\")&\". Offices are among ComStock's best types here. A place with more shops, warehouses or restaurants should expect a worse match.\"",
  f"=\"District steam: ComStock puts \"&TEXT({A['sm_dist']},\"0%\")&\" of DC floor area on it. That lowers library gas, and few towns have such a system.\"",
  'Climate zone 4A, mixed and humid. Heating and cooling are both moderate. Colder or hotter places lean harder on the weather-driven end uses, which this score hardly tests.',
  'The scored buildings are mostly 25,000 sq ft and over. Small buildings, a larger share of most towns, are not scored.',
  f"=\"Sales fell: DC commercial electricity was \"&TEXT(PathB_Stock!$B${c10},\"+0%;-0%\")&\" in 2024 against 2018, the year the library describes. Against 2018 sales the factor would be \"&TEXT({A['bf18']},\"0.00\")&\". Places whose sales did not fall as much should expect Path B to read low, as it did here for 2018.\""):
    put(ws,r,1,t,wrap=True);ws.merge_cells(start_row=r,start_column=1,end_row=r,end_column=14);ws.row_dimensions[r].height=32;r+=1
ws.freeze_panes='C4'
ws.cell(3,1).value=f"=\"Unscaled ComStock came within \"&TEXT(ABS({A['b_B']}),\"0%\")&\" of 2024 electricity for the types it models, but read \"&TEXT(ABS({A['b18']}),\"0%\")&\" low against the same kinds of building in 2018, the year it describes. The 2024 match comes from a fall in measured use (section 6). It does not clearly beat the free national survey (section 7).\""
# ----------------------------------------------------------------- PathB_Bands
wq=ws;ws=S['PathB_Bands'];title(ws,'Path B: error bands to attach in another community','One rule for both workbooks. Every band comes from one city.');widths(ws,[50,30,16,16,30,14,12,14,14,56]);r=4
LBL='from one city (Washington, DC); not validated elsewhere';OM='order of magnitude only'
sec(ws,r,'The rule (the same in S1 and S2; proposed by the independent check, a judgment)',10);r+=1
for t in('Take the largest like-for-like miss found in DC, in any year from 2018 to 2024, scaled to sales or not, as a ratio. Raise it to the power on Assumptions. Round up to 0.05. Never go below 1 plus the floor on Assumptions.','Where nothing was scored, use the widest band among related scored items and say "untested".','To use: the true figure is probably between the estimate divided by the band and the estimate multiplied by it.','For a client: "In the one city where we could check, this method missed by up to the amount shown, and we have widened that by half again. The true figure is probably between the estimate divided by the band and multiplied by it. One city cannot prove the band holds in yours."'):
    x=put(ws,r,1,t,wrap=True);ws.merge_cells(start_row=r,start_column=1,end_row=r,end_column=10);ws.row_dimensions[r].height=32;r+=1
put(ws,r,1,'Power');put(ws,r,2,f"={A['bmg']}",D2);pw=f'$B${r}';r+=1;put(ws,r,1,'Lowest band allowed');put(ws,r,2,f"=1+{A['bmn']}",D2);fl_=f'$B${r}';r+=2
sec(ws,r,'Electricity',10);r+=1;head(ws,r,['Quantity','Evidence in DC','Largest miss, unscaled (ratio)','Largest miss, scaled (ratio)','Largest single miss: year and method','Miss used (ratio)','BAND: divide or multiply by','Low: estimate times','High: estimate times','Label']);r+=1;q0=r
up=lambda x:f"MAX({fl_},ROUNDUP({x}^{pw}/0.05-0.000001,0)*0.05)"
SX=lambda c:f'PathB_Score!${c}'
RT=lambda c1,c2,rr:f"MAX(MAX({SX(c1)}${rr}:${c2}${rr})+1,1/(MIN({SX(c1)}${rr}:${c2}${rr})+1))"
r1_=lambda x:f'MAX(1+{x},1/(1+{x}))'
def bnd(l,ev,un=None,sc=None,who=None,ub=None,lab=LBL,none=None):
    global r
    put(ws,r,1,l,font=B);put(ws,r,2,ev,font=G)
    if un:put(ws,r,3,'='+un,D2)
    if sc:put(ws,r,4,'='+sc,D2)
    if who:put(ws,r,5,'='+who)
    if none:put(ws,r,7,none,font=B)
    else:
        if un:put(ws,r,6,f'=MAX(C{r}:D{r})',D2)
        put(ws,r,7,'='+(ub or up(f'F{r}')),D2,B,INP);put(ws,r,8,f'=1/G{r}',D2);put(ws,r,9,f'=G{r}',D2)
    put(ws,r,10,lab,font=G);r+=1;return r-1
fr_y=f"{SX('B')}${fy0}:$E${fy0}"
y=bnd('City total, unscaled','Closing factor on 2018, 2022, 2023, 2024 sales',f'MAX(MAX({fr_y}),1/MIN({fr_y}))',None,f'INDEX({SX("B")}${fy0-1}:$E${fy0-1},MATCH(MAX({fr_y}),{fr_y},0))&\", city sales\"');A['bnd_all']=f'PathB_Bands!$G${y}'
bnd('City total, scaled to sales','Fitted',none='no band: fitted',lab='The total equals billed sales by construction. That is not evidence')
SCV=[]
for i,(k,g) in enumerate(UI):
    yr_=YR_[k];tr_=UT[0]+i;e1=f"{RT('E','K',yr_)}";e2=f"{RT('Z','AC',yr_)}"
    un=f"MAX({e1},{r1_(SX('G')+'$'+str(tr_))})";sc=f"MAX({e2},{r1_(SX('H')+'$'+str(tr_))})"
    ex=lambda a,b_:f'MATCH(IF(MAX({SX(a)}${yr_}:${b_}${yr_})+1>=1/(MIN({SX(a)}${yr_}:${b_}${yr_})+1),MAX({SX(a)}${yr_}:${b_}${yr_}),MIN({SX(a)}${yr_}:${b_}${yr_})),{SX(a)}${yr_}:${b_}${yr_},0)'
    who=f'IF(C{r}>=D{r},IF({e1}>={r1_(SX("G")+"$"+str(tr_))},(2017+{ex("E","K")})&", unscaled","2024, unscaled, all sizes"),IF({e2}>={r1_(SX("H")+"$"+str(tr_))},CHOOSE({ex("Z","AC")},2018,2022,2023,2024)&", scaled","2024, scaled, all sizes"))'
    SCV.append(bnd(k,'scored' if g=='Modelled by ComStock' else g,un,sc,who))
rel=f'MAX(G{SCV[0]}:G{SCV[nM-1]},G{r}:G{r+2})'   # types ComStock models, and the size bands below
zb=[]
for i,b in enumerate(BANDS[1:]):zb.append(bnd(b+(' sq ft' if 'over' not in b else ' (sq ft)')+', all uses together','scored, 2024'+('' if i else ', mostly city-owned'),r1_(SX('G')+'$'+str(BT[0]+i)),r1_(SX('H')+'$'+str(BT[0]+i)),f'IF(C{r}>=D{r},"2024, unscaled","2024, scaled to sales")'))
bnd('Food service; federal buildings','untested: widest band of the types ComStock models and the size rows',ub=rel,lab='UNTESTED; '+LBL);y=bnd('Anything under 10,000 sq ft, small shops included','untested: as above, or the type\'s own band if wider',ub=rel,lab='UNTESTED; '+LBL);A['bnd_small']=f'PathB_Bands!$G${y}'
A['bnd_off']=f'PathB_Bands!$G${SCV[0]}';A['bnd_lo']=f'MIN(PathB_Bands!$G${SCV[0]}:$G${SCV[-1]})';A['bnd_hi']=f'MAX(PathB_Bands!$G${SCV[0]}:$G${SCV[-1]})'
r+=1;sec(ws,r,'Gas',10);r+=1;head(ws,r,['Quantity','Evidence in DC','DC miss, unscaled, 2024 (ratio)','','','','BAND','','','Label']);r+=1
for i,(k,g) in enumerate(UI):
    if k=='Multifamily':continue
    put(ws,r,3,'='+r1_(SX('M')+'$'+str(UT[0]+i)),D1);bnd(k,'2024 only',none=OM,lab=OM+'; '+LBL)
put(ws,r,3,'='+r1_(SX('M')+'$'+str(UT[0]+[k for k,_ in UI].index('Multifamily'))),D1);bnd('Apartments','2024 only',none='do not use',lab='do not use: ResStock misses central boilers')
bnd('City total','the factor to sales is above 2',none=OM,lab=OM+'; do not scale')
r+=1;put(ws,r,1,f"=\"The independent check expected \"&\"1.40 for the city total, unscaled, from the version 1.2 factors. Its own corrections to apartments and small shops lower the unscaled stock, so the 2018 factor rises to \"&TEXT({SX('B')}${fy0},\"0.00\")&\" and the same rule now gives \"&TEXT({A['bnd_all']},\"0.00\")&\". Most type bands are wider than the check's table too: here every year from 2018 to 2024 counts, scaled and unscaled, as the rule says.\"",wrap=True);ws.merge_cells(start_row=r,start_column=1,end_row=r,end_column=10);ws.row_dimensions[r].height=48
ws.freeze_panes='B4';ws=wq
