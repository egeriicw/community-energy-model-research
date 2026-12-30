# Path B sheets of workbook S2. Run inside 3_build_workbook.py (exec), after Step 4: uses its helpers and addresses.
# Sheets: PathB_Library, PathB_Stock (same rows and columns A-T as Step4_Stock_energy), PathB_Score, Active_stock.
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
sec(ws,r,'2. Intensity used by Path B for each building use and size, after the mapping on Assumptions',20);r+=1
head(ws,r,['Building use','Size band (sq ft)','Source','Library type','Models at this size','Sizes used','Floor area behind it (sq ft)','Electricity (kWh/sq ft)','Gas (therms/sq ft)','Share heated by gas, oil or propane','Electricity where gas-heated (kWh/sq ft)','Gas where gas-heated (therms/sq ft)','District heat (kBtu/sq ft)','Of which electric heating (kWh/sq ft)','Of which cooling (kWh/sq ft)','Of which gas heating (therms/sq ft)','Electricity used, after the weather switch (kWh/sq ft)','Gas used, after the weather switch (therms/sq ft)','Electricity at 2024 degree days (kWh/sq ft)','Gas at 2024 degree days (therms/sq ft)']);r+=1;b0_=r
rh=f"(Inputs!$G${A['hdd']}/Inputs!$D${A['hdd']})";rc_=f"(Inputs!$G${A['cdd']}/Inputs!$D${A['cdd']})"
for u,b in keys:
    mp=lambda c:f"INDEX({MPR(c)},MATCH($A{r},{MPR('A')},0))"
    at=lambda c,x='':f'SUMIFS({LBR(c)},{LBR("B")},$D{r},{LBR("C")},$B{r}{x})';al=lambda c,x='':f'SUMIFS({LBR(c)},{LBR("B")},$D{r}{x})'
    q=lambda c,x='':f'IF($F{r}="this size",{at(c,x)},{al(c,x)})';gg=f',{LBR("D")},"Gas or oil heat"'
    sv=lambda a,b_:f'=IF($C{r}="Survey",{a},{b_})'
    put(ws,r,1,u);put(ws,r,2,b);put(ws,r,3,'='+mp('B'));put(ws,r,4,sv('""',mp('C')));put(ws,r,5,sv('0',at('E')),I0);put(ws,r,6,sv('"survey"',f'IF(E{r}>0,"this size","all sizes")'))
    put(ws,r,7,sv('0',q('F')),I0);put(ws,r,8,sv(f"INDEX({INR('F',LB)},MATCH($A{r},{INR('A',LB)},0))",f'({q("H")})/G{r}'),D1)
    cg=f"INDEX({INR('I',LB)},MATCH($A{r},{INR('A',LB)},0))*{A['hc']}/100000"
    put(ws,r,9,sv(f'{cg}*J{r}',f'({q("P")})/G{r}'),D3);put(ws,r,10,sv(A['sm_gas'],f'({q("G")})/G{r}'),P)
    put(ws,r,11,sv(f'H{r}',f'IF({q("F",gg)}>0,({q("H",gg)})/({q("F",gg)}),H{r})'),D1);put(ws,r,12,sv(cg,f'IF({q("F",gg)}>0,({q("P",gg)})/({q("F",gg)}),IF(J{r}>0,I{r}/J{r},0))'),D3)
    put(ws,r,13,sv('0',f'({q("T")})/G{r}'),D1);put(ws,r,14,sv('0',f'({q("I")})/G{r}'),D2);put(ws,r,15,sv('0',f'({q("J")})/G{r}'),D2);put(ws,r,16,sv('0',f'({q("Q")})/G{r}'),D3)
    put(ws,r,17,f'=IF({A["bwx"]}=1,S{r},H{r})',D1);put(ws,r,18,f'=IF({A["bwx"]}=1,T{r},I{r})',D3);put(ws,r,19,f'=H{r}+N{r}*({rh}-1)+O{r}*({rc_}-1)',D1);put(ws,r,20,f'=I{r}+P{r}*({rh}-1)',D3);r+=1
BB=(b0_,r-1);BL=lambda c,u='$A{r}',b='$B{r}':f"SUMIFS(PathB_Library!${c}${BB[0]}:${c}${BB[1]},PathB_Library!$A${BB[0]}:$A${BB[1]},{u.format(r=r)},PathB_Library!$B${BB[0]}:$B${BB[1]},{b.format(r=r)})"
put(ws,r,1,'"All sizes": no segment of five models at that size, so the average over all sizes is used. Survey rows: CBECS 2018 mean, one value for every size; gas is the survey figure for gas-using buildings times the ComStock share of DC floor area heated by gas.',font=G);ws.freeze_panes='E4'
# ----------------------------------------------------------------- PathB_Stock
ws=S['PathB_Stock'];title(ws,'Path B, stock: local floor area x library intensity, scaled to utility sales','Columns A to T match Step4_Stock_energy. Nothing here is measured. Flag C = the same use and size was scored against five or more DC buildings; U = not scored.')
widths(ws,[52,18,24,14,16,16,16,17,17,17,15,15,15,16,16,18,12,12,12,10]+[16]*17);r=4
head(ws,r,['Building use','Size band (sq ft)','Main heating fuel','Benchmarked records used','Benchmarked floor area (sq ft)','Modelled floor area (sq ft)','Total floor area (sq ft)','Electricity, measured (kWh)','Electricity, modelled (kWh)','Electricity, total (kWh)','Gas, measured (therms)','Gas, modelled (therms)','Gas, total (therms)','Other energy, measured (kBtu)','District heat, library (kBtu)','Site energy, total (kBtu)','Electricity (kWh/sq ft)','Gas (therms/sq ft)','Site energy (kBtu/sq ft)','Flag','Local records, this use and size (sq ft)','Library floor area, this use and size (sq ft)','Floor area chosen, this use and size (sq ft)','Share in this heating fuel','Electricity before calibration (kWh/sq ft)','Gas before calibration (therms/sq ft)','Electricity before calibration (kWh)','Gas before calibration (therms)','Electricity, local floor area (kWh)','Electricity, library floor area (kWh)','Gas, local floor area (therms)','Gas, library floor area (therms)','Rival: national survey, electricity (kWh)','Rival: national survey, gas (therms)','At 2024 degree days, electricity (kWh)','At 2024 degree days, gas (therms)']);r+=1;assert r==S4[0]
end=S4[1]+1;ca=end+9+len(USES)   # calibration block starts here (row numbers fixed below)
A['bf']=f'PathB_Stock!$B${ca+13}';A['bfg']=f'PathB_Stock!$B${ca+24}'
for u,b,f in rows:
    put(ws,r,1,u);put(ws,r,2,b);put(ws,r,3,FU[f])
    for c in(4,5,8,11,14):put(ws,r,c,0,I0)
    put(ws,r,21,f"=SUMIFS(Inputs!$E${AP[0]}:$E${AP[1]},Inputs!$A${AP[0]}:$A${AP[1]},$A{r},Inputs!$B${AP[0]}:$B${AP[1]},$B{r})",I0);put(ws,r,22,f'=SUMIFS({LBR("F")},{LBR("B")},$A{r},{LBR("C")},$B{r})',I0);put(ws,r,23,f'=IF({A["bvar"]}=1,U{r},V{r})',I0)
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
A['bAact']=f"=IF({A['bvar']}=1,SUM(Inputs!E{AP[0]}:E{AP[1]}),SUM({LBR('F')}))";A['bU']=f'PathB_Stock!$AA${T_}';A['bfed']=f'SUMIFS({PR("AA")},{PR("A")},"Federal")';A['bgA']=f'SUMIFS({PR("L")},{PR("A")},"Multifamily")';A['bgAc']=f'{A["bgA"]}*(1-{A["gascom"]})'
r+=2;sec(ws,r,'Floor area: the two choices beside what Path A finds for DC (million sq ft)',10);r+=1
hd_=['Building use','','','','Local property records','ComStock and ResStock','Path A: benchmarked as reported, plus assessor','Local records against Path A','Library against Path A','Direct match in the library?'];head(ws,r,hd_);r+=1;a0_=r
W2R=lambda c:f"'Step2_Whole_stock'!${c}${W2[0]}:${c}${W2[1]}"
for k in USES:
    put(ws,r,1,k);put(ws,r,5,f'=SUMIFS(Inputs!$E${AP[0]}:$E${AP[1]},Inputs!$A${AP[0]}:$A${AP[1]},$A{r})/1E6',D1);put(ws,r,6,f'=SUMIFS({LBR("F")},{LBR("B")},$A{r})/1E6',D1);put(ws,r,7,f"=SUMIFS({W2R('G')},{W2R('A')},$A{r})/1E6",D1)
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
put(ws,r,1,'ComStock counts government space as offices, so compare the group line. ResStock area is inside homes only, so it runs below gross building area. Path A area is itself part assessor: agreement of local records with it is partly built in.',font=G);r+=2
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
r=ca+13;c11=bl('Factor applied to electricity',[f"IF({A['bon']}=1,MAX({A['fmin']},MIN({A['fmax']},{x}{c8})),1)" for x in'BCD'],D3,b=True);assert c11==ca+13
r=ca+15;sec(ws,r,'Calibration: gas (therms)',10);r+=1
g1=bl('Commercial gas sales, EIA-176',same(A['gC']));g2=bl('Less: large plants (EPA greenhouse gas reporting)',same(f"{A['gP']}*{A['bpl']}"));g3=bl('Control total',[f'{x}{g1}-{x}{g2}' for x in'BCD'],b=True)
g4=bl('Path B gas on commercial accounts, before calibration',[f"SUM({k}{S4[0]}:{k}{S4[1]})-SUMIFS({k}{S4[0]}:{k}{S4[1]},$A{S4[0]}:$A{S4[1]},\"Multifamily\")*(1-{A['gascom']})" for k in G3],n='Apartment gas is residential by the EIA-176 rule, so it is left out and never scaled')
g5=bl('Path B against the control total',[f'{x}{g4}/{x}{g3}-1' for x in'BCD'],'+0.0%;-0.0%',b=True)
g6=bl('Factor that would close it on all sales, plants included',[f'{x}{g1}/{x}{g4}' for x in'BCD'],D3);g7=bl('Factor that would close it after plants',[f'{x}{g3}/{x}{g4}' for x in'BCD'],D3,'Above the specification limit of 2, and PathB_Score shows it hurts. Not applied by default')
r=ca+24;g8=bl('Factor applied to gas',[f"IF({A['bgas']}=1,MAX({A['fmin']},MIN({A['fmax']},{x}{g7})),1)" for x in'BCD'],D3,b=True);assert g8==ca+24
g9=bl('Unexplained commercial gas after Path B',[f'{x}{g3}-{x}{g4}*{x}{g8}' for x in'BCD'],b=True)
A['bC']=f'PathB_Stock!$B${c3}';A['bfn']=f'PathB_Stock!$B${c8}';A['bfgn']=f'PathB_Stock!$B${g7}';A['bgC']=f'PathB_Stock!$B${g3}';A['bgR']=f'PathB_Stock!$B${g9}';A['bpre']=f'PathB_Stock!$B${c7}';A['bfgraw']=f'PathB_Stock!$B${g6}';A['bfn2']=f'PathB_Stock!$D${c8}';A['bfgn2']=f'PathB_Stock!$D${g7}';A['bf18']=f'PathB_Stock!$B${c9}';A['bgpre']=f'PathB_Stock!$B${g5}'
r+=1;sec(ws,r,'Path B beside Path A, by building use (whole buildings). Not a test: both are fitted to nearly the same sales',10);r+=1
head(ws,r,['Building use','','','','Path A electricity (GWh)','Path B electricity, before (GWh)','Path B electricity, after (GWh)','After, against Path A','Path A gas (million therms)','Path B gas as used (million therms)']);r+=1;z_=r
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
ws=S['PathB_Score'];title(ws,'Path B, scored against DC measured buildings (2024 benchmarking)','Measured: Step1_Measured, by use and size. Predicted: library intensity x the measured floor area of the same buildings, so floor-area error is not in the score. 2025 records were not opened.')
widths(ws,[46,18]+[14]*50);r=4
put(ws,r,1,'Factors come from citywide sales (PathB_Stock), not from these buildings. "Survey" is CBECS national intensity by type. "Citywide average" is billed sales divided by floor area, one number for every building. Apartments: the survey has none, so it takes the same library value as Path B.',font=G);r+=2
sec(ws,r,'1. Factors and averages used in the score',14);r+=1;head(ws,r,['Item','Electricity','Gas','Basis']);r+=1
F_=S4[0];L_=S4[1];ctl=f"({A['bC']}+{A['iuT']})";fr2=r
for l,e,g,m,n in(('Path B factor',A['bfn'],A['bfgn'],D3,'Factor that closes sales, applied here even when the switch is off'),('National survey factor',f'{ctl}/PathB_Stock!$AG${T_}',f"{A['bgC']}/(PathB_Stock!$AH${T_}-SUMIFS({PR('AH')},{PR('A')},\"Multifamily\"))",D3,'Same floor area and sales'),('Citywide average (kWh/sq ft; therms/sq ft)',f'{ctl}/PathB_Stock!$F${T_}',f"{A['bgC']}/(PathB_Stock!$F${T_}-SUMIFS({PR('F')},{PR('A')},\"Multifamily\"))",D3,'Gas: outside apartments'),('Path B factor at 2024 degree days',f'{ctl}/PathB_Stock!$AI${T_}',f"{A['bgC']}/(PathB_Stock!$AJ${T_}-SUMIFS({PR('AJ')},{PR('A')},\"Multifamily\"))",D3,'')):
    put(ws,r,1,l);put(ws,r,2,'='+e,m);put(ws,r,3,'='+g,m);put(ws,r,4,n,font=G);r+=1
fB,fC,fA_,fW=[(f'$B${fr2+i}',f'$C${fr2+i}') for i in range(4)]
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
put(ws,r,1,f"=\"Resampling (Inputs, block Y): calibrated, ComStock beat the survey in \"&TEXT(Inputs!G{A['bo']+1},\"0%\")&\" of redraws and the citywide average in \"&TEXT(Inputs!H{A['bo']+1},\"0%\")&\" on the types it models. Uncalibrated, it beat the survey in \"&TEXT(Inputs!G{A['bo']},\"0%\")&\": not a clear win.\"",font=B);r+=2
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
nM=sum(1 for _,g in UI if g=='Modelled by ComStock');mr=lambda c:f'${c}${UT[0]}:${c}${UT[0]+nM-1}'
sec(ws,r,'6. What the scores say',14);r+=1
for t in(f"=\"Best of the types ComStock models, uncalibrated: \"&INDEX({mr('A')},MATCH(MIN({mr('R')}),{mr('R')},0))&\" (\"&TEXT(INDEX({mr('G')},MATCH(MIN({mr('R')}),{mr('R')},0)),\"+0%;-0%\")&\"). Worst: \"&INDEX({mr('A')},MATCH(MAX({mr('R')}),{mr('R')},0))&\" (\"&TEXT(INDEX({mr('G')},MATCH(MAX({mr('R')}),{mr('R')},0)),\"+0%;-0%\")&\"; \"&TEXT(INDEX({mr('H')},MATCH(MAX({mr('R')}),{mr('R')},0)),\"+0%;-0%\")&\" calibrated).\"",
  'Calibration helps the total and hurts the types ComStock gets right. Most of the measured shortfall sits in apartments (ResStock counts use inside homes only) and in uses ComStock does not hold (colleges, city buildings, assembly), but one factor spreads it over every building.',
  'Gas: ComStock\'s total for the types it models is close, but only because large misses cancel (hotels and schools high; hospitals low). Scaling to sales roughly doubles it. Do not calibrate gas.',
  f"=\"Hospitals failed the plausibility check against all health care. Against inpatient buildings, the row that fits, general hospitals use \"&TEXT(Inputs!H{A['dg']},\"0\")&\" kBtu/sq ft against \"&TEXT(Inputs!K{A['dg']},\"0\")&\", and electricity matches (\"&TEXT(Inputs!F{A['dg']},\"0.0\")&\" and \"&TEXT(Inputs!J{A['dg']},\"0.0\")&\"). The screens look sound; the comparison row was wrong, and ComStock hospitals run low (\"&TEXT(Inputs!H{A['dg']+4},\"0\")&\", from \"&Inputs!D{A['dg']+4}&\" models).\"",
  f"=\"Colleges: ComStock has none, so it is not at fault. The middle record uses \"&TEXT(Inputs!I{A['dg']+2},\"0\")&\" kBtu/sq ft, the same as the survey's \"&TEXT(Inputs!K{A['dg']+2},\"0\")&\"; the area-weighted \"&TEXT(Inputs!H{A['dg']+2},\"0\")&\" comes from a few very large campus-wide records with central plants. The records look real, but the survey row is mostly schools and is the wrong yardstick (judgment).\""):
    x=put(ws,r,1,t,wrap=True);ws.merge_cells(start_row=r,start_column=1,end_row=r,end_column=14);ws.row_dimensions[r].height=34;r+=1
r+=1;sec(ws,r,'7. Weather: 2018 library against 2024 measured',14);r+=1
for t in(f"=\"At Washington National, 2024 had \"&TEXT(Inputs!H{A['hdd']},\"+0%;-0%\")&\" heating degree days and \"&TEXT(Inputs!H{A['cdd']},\"+0%;-0%\")&\" cooling degree days against 2018 (\"&TEXT(Inputs!G{A['hdd']},\"#,##0\")&\" against \"&TEXT(Inputs!D{A['hdd']},\"#,##0\")&\"; \"&TEXT(Inputs!G{A['cdd']},\"#,##0\")&\" against \"&TEXT(Inputs!D{A['cdd']},\"#,##0\")&\").\"",
  f"=\"Only \"&TEXT({A['sm_wx']},\"0%\")&\" of ComStock's DC floor area ran on DC weather. For annual totals that nearly cancels: the files used average \"&TEXT(Inputs!I{A['hdd']},\"#,##0\")&\" heating and \"&TEXT(Inputs!I{A['cdd']},\"#,##0\")&\" cooling degree days, against \"&TEXT(Inputs!J{A['hdd']},\"#,##0\")&\" and \"&TEXT(Inputs!J{A['cdd']},\"#,##0\")&\" in the DC file. It does not cancel for hourly peaks (methods/M4 Check).\"",
  f"=\"Scaling heating and cooling end uses by degree days moves the average segment error, types ComStock models, from \"&TEXT({A['w_B']},\"0.0%\")&\" to \"&TEXT({A['w_W']},\"0.0%\")&\" for electricity and from \"&TEXT({A['wg_B']},\"0%\")&\" to \"&TEXT({A['wg_W']},\"0%\")&\" for gas. Total error moves from \"&TEXT({A['b_B']},\"+0.0%;-0.0%\")&\" to \"&TEXT({A['b_W']},\"+0.0%;-0.0%\")&\" and from \"&TEXT({A['bg_B']},\"+0%;-0%\")&\" to \"&TEXT({A['bg_W']},\"+0%;-0%\")&\". Weather is not the main source of error in electricity.\""):
    put(ws,r,1,t,wrap=True);ws.merge_cells(start_row=r,start_column=1,end_row=r,end_column=14);ws.row_dimensions[r].height=34;r+=1
r+=1;sec(ws,r,'8. Error band to attach in a community without benchmarking (J: one city, widened by a margin)',14);r+=1
put(ws,r,1,'Band = largest DC miss, as a ratio, calibrated or not, raised to the margin on Assumptions, rounded up to 0.05, never under the floor. Read it as: the true figure is probably between the Path B figure divided by the band and multiplied by it. A judgment, not a confidence interval.',font=G);r+=1
head(ws,r,['Result','DC evidence','Electricity: DC miss (ratio)','Electricity band: divide or multiply by','Electricity: low, times the figure','Electricity: high, times the figure','Gas, uncalibrated: DC miss (ratio)','Gas band: divide or multiply by','Gas: low, times the figure','Gas: high, times the figure']);r+=1;e0=r
up=lambda x:f"MAX(1+{A['bmn']},ROUNDUP({x}^{A['bmg']}/0.05-0.000001,0)*0.05)";rt=lambda *x:'MAX('+','.join(f'EXP(ABS(LN(1+{y})))' for y in x)+')'
def eb(l,ev,ex,gx=None,ub=None):
    global r
    put(ws,r,1,l);put(ws,r,2,ev,font=G)
    if ex:put(ws,r,3,'='+ex,D2)
    put(ws,r,4,'='+(ub or up(f'C{r}')),D2,B);put(ws,r,5,f'=1/D{r}',D2);put(ws,r,6,f'=D{r}',D2)
    if gx:put(ws,r,7,'='+gx,D2);put(ws,r,8,'='+up(f'G{r}'),D1,B);put(ws,r,9,f'=1/H{r}',D2);put(ws,r,10,f'=H{r}',D1)
    r+=1;return r-1
y=eb('Citywide total, before calibration','scored',rt(A['b_B_t'],A['bpre']),rt(A['bg_B_t']));A['bnd_all']=f'PathB_Score!$D${y}'
y=eb('Citywide total, after calibration to sales','fitted',rt(A['b_Bcal_t']));A['bdlo']=f'PathB_Score!$E${y}';A['bdhi']=f'PathB_Score!$F${y}'
for i,(k,g) in enumerate(UI):eb(k,g if g!='Modelled by ComStock' else 'scored',rt(f'G{UT[0]+i}',f'H{UT[0]+i}'),rt(f'M{UT[0]+i}'))
y=eb('Food service; federal buildings','not scored',None,ub=f"MAX(D{e0+2}:D{r-1})");bs=r
for i,b in enumerate(BANDS[1:]):eb(b+(' sq ft' if 'over' not in b else ' (sq ft)')+', all uses','scored' if i else 'scored, mostly city-owned',rt(f'G{BT[0]+i}',f'H{BT[0]+i}'),rt(f'M{BT[0]+i}'))
eb('Under 10,000 sq ft','not scored',None,ub=up(f'MAX(D{bs}:D{r-1})'))
put(ws,r,1,'After calibration the billed total closes by construction; the band there is for how it is shared out. A gas band of 2 or more means the library gives an order of magnitude, no more.',font=G);r+=2
sec(ws,r,'9. What makes DC unlike other places, and which way it pushes',14);r+=1
S2=lambda u,b=None:f"SUMIFS({W2R('G')},{W2R('A')},\"{u}\""+(f",{W2R('B')},\"{b}\"" if b else '')+')'
nonA=f"('Step2_Whole_stock'!$G${A['w2t']}-{S2('Multifamily')})"
for t in(f"=\"Federal buildings are \"&TEXT({S2('Federal')}/{nonA},\"0%\")&\" of floor area outside apartments. None is measured, so the citywide factor rests partly on a guess. Most places have far less, which should make their factor easier to read.\"",
  f"=\"Large private offices (50,000 sq ft and over) are another \"&TEXT({S2('Office',BANDS[3])}/{nonA},\"0%\")&\". Offices are among ComStock's best types here. A place with more shops, warehouses or restaurants should expect a worse match.\"",
  f"=\"District steam: ComStock puts \"&TEXT({A['sm_dist']},\"0%\")&\" of DC floor area on it. That lowers library gas, and few towns have such a system.\"",
  'Climate zone 4A, mixed and humid. Heating and cooling are both moderate. Colder or hotter places lean harder on the weather-driven end uses, which this score hardly tests.',
  'The scored buildings are mostly 25,000 sq ft and over. Small buildings, a larger share of most towns, are not scored.',
  f"=\"Sales fell: DC commercial electricity was \"&TEXT(PathB_Stock!$B${c10},\"+0%;-0%\")&\" in 2024 against 2018, the year the library describes. Against 2018 sales the factor would be \"&TEXT({A['bf18']},\"0.00\")&\". Places whose sales did not fall may need a larger factor.\""):
    put(ws,r,1,t,wrap=True);ws.merge_cells(start_row=r,start_column=1,end_row=r,end_column=14);ws.row_dimensions[r].height=32;r+=1
ws.freeze_panes='C4'
