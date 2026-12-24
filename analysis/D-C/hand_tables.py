"""Tables transcribed by hand from filings (page references in each row). Usage: python3 -I hand_tables.py OUTDIR"""
import csv,sys
O=sys.argv[1]
def w(n,c,rows):
    with open(f'{O}/{n}','w',newline='') as g:
        k=csv.writer(g);k.writerow(c.split());k.writerows(rows)
    print(n,len(rows))
w('nwa_constraints.csv','cycle item location substation ward constraint_type size_as_published firm_capacity_mva projected_load_mva need_year requirement outcome source_id source_attachment_id',[
['1 (2020-21)','DSP/NWA solicitation','Southwest and Southeast DC','Waterfront Sub. 223','6','substation firm capacity','95% loaded, within 5% of firm capacity',216,206.2,'2026','Hourly profile given; MWh and hours of need marked N/A','16 responses to the request for information, 12 proposals; none cost-beneficial against the utility solution','C14','106258; 143887'],
['1 (2020-21), restated May 2022','DSP/NWA solicitation','Southwest and Southeast DC','Waterfront Sub. 223','6','substation firm capacity (summer peak)','1.9 MVA overload in 2027 growing to 8.9 MVA by 2029',216,'','2027','At least 500 kW of relief for up to 6 hours; online by 2023-06-01','closed without award','C15','168961 p.15'],
['2 (2022-23)','DSP/NWA solicitation','Columbian Quarter area of Ward 8','Alabama Ave. Sub. 136','8','substation overload','forecast 170 MVA, cut to 141.8 MVA in the 2023 Annual Consolidated Report','',170,'2029-2031','','request for proposals cancelled October 2023','C15','168476; 194900'],
['3','none','','','','','Pepco: no constraint in the next 3 years meets the criteria','','','','','no solicitation (letter 2025-04-15); no 2026 letter found','C16','221754'],
['demonstration','Battery (Order 20274 para 94)','Mt. Vernon Triangle','Mt. Vernon Sub. 230','6','defer fourth transformer','70 MVA transformer deferred','','','','feasibility study due end 2020','no completion report found in FC1130 or FC1144 listings','C17','107306'],
['demonstration','Battery (Order 20274 para 95)','Congress Heights substation property','Congress Heights','8','defer Ward 8 substation','1 MW, 3-hour battery','','','2029','planned in service 2022','no completion report found in FC1130 or FC1144 listings','C17','105137; 107306'],
['demonstration','Solar saturation microgrid','Ward 8','','8','defer Ward 8 substation','1 to 2 MW peak reduction','','','2029','could be implemented by 2024','no completion report found in FC1130 or FC1144 listings','C17','105137; 107306']])
L=lambda s:[x.split('|') for x in s.strip().split('\n')]
w('medsis_data_duties.csv','duty set_by text_reference where_met_today update_seen status source_id',L('''
Hosting capacity maps updated monthly|Order 20364 (2020-06-05)|paras 65-66, ordering para 97|pepco.maps.arcgis.com layers; CSV through hub.arcgis.com (items 4a2397f93cea42b09db96a4f03e13daf and b5d316d2c7e740b6bc8e7849889a876f)|Rows dated 2026-06-17 and 2026-09-29|Partly met: a stakeholder says monthly updates do not happen in practice (253213 p.59); the newest date found is 2026-09-29|C2
Report on finer map detail within 120 days|Order 20364|paras 65-66, ordering para 97; yearly update due each 31 March|Filed 2020-10-05; the line-section layer followed in April 2026|Sections dated 2026-03-14 and 2026-03-15|Met late: 106 of 670 DC feeders have line-section values|C4
System-level data page|Order 20364|paras 38-44, ordering para 91|Pepco reliability-projects web page named in the 2020-08-03 report (attachment 106121); the content is Annual Consolidated Report extracts|Not re-tested|Met narrowly: no feeder or substation load series added|C18
Secure web portal for feeder and transformer data|Order 20286 (2020-01-24)|paras 39 and 86|Exelon eSourcing platform, opened 2020-05-16 for non-wires bidders only|One solicitation (2020)|Met in form only: no standing portal found|C19
DSP/NWA process with a yearly constraints report|Order 20286|paras 37-38|FC1130 letters; last found 2025-04-15|Two cycles, none since|Dormant|C16
NWA demonstrations|Order 20364|para 72, ordering para 96|FC1130 filing 2020-09-03|One filing|No measured result found|C17
Green Button Connect My Data|Order 20364, then Orders 20717 and 22900 (2026-07-15)|para 16, ordering para 94; then cost|Pepco response 2026-09-14 (attachment 250092)|Cost estimate only|Not delivered: $400,000 or $900,000 up front quoted, and Pepco asks to wait for Maryland|C13
Monthly list of final interconnection approvals|15 DCMR 4008.5(b), FC1050|rule|FC1050 e-docket, public version monthly|Data to 2026-10-31|Met: street address, level, AC and DC size, type; no feeder number|C11
Public interconnection queue by feeder|Asked for in MEDSIS; Order 20364 called it premature|n/a|Pending and in-review kW by feeder on the hosting capacity map|2026-09-29|Partly met: totals by feeder, no project list found|C2
Pilot project data|Order 20286 (governance board)|para 69|GD-2020-02-M minutes and invoice orders|Minutes to 2026-01-14|Not delivered: no measured data filed; Ecogy deliverables cited in Order 23129 are not on the docket|C21
Integrated distribution system plan|FC1182, Order 22464 (2025-07-16)|working group|FC1182 e-docket|Framework due 2027-02-10|Pending: no data duty adopted yet|C23
CREF production and credit reconciliation|Orders 21600, 22295 and 22415 (FC1171)|para 40|FC1171 filings 2024-09-27 and 2025-06-10; spreadsheets in e-Bridge|One-off, 2017-2023|Met for meters; subscriber data confidential|C20
EV charging and registrations by ward|Orders 19898 and 22302 (FC1130/FC1155)|reporting terms|Semi-annual report, FC1130|Data to June 2026|Met; charger data missing for two vendors|C12
'''))
w('medsis_data_requests_2019.csv','data_type status_2019 public_route_found_2026 source_id source_page',L('''
Hourly load profiles for each substation service area|Conditional: secure portal and NDA|None beyond one sample day for Waterfront Sub. 223 (C14)|C24|82
Customer class in each substation|Conditional: extra analysis at ratepayer cost|Residential and commercial counts by substation, Annual Consolidated Report Table 1.1-A|C24|82
Fall and spring load profiles during solar hours|Conditional: extra analysis at ratepayer cost|None found|C24|82
Hourly DER supply and load per month by feeder|Conditional: secure portal and NDA|None hourly; generation kW by feeder on the maps (C2, C3)|C24|82
Voltage and power quality issues|Unavailable|None found|C24|82
Peak hour and capacity used per month by substation and feeder group|Conditional: secure portal and NDA|Forecast peak, rating and headroom for 670 feeders and 32 substation groups (C1); no monthly values|C24|82
Network demand data|Conditional: 5 or more customers, secure portal and NDA|Network feeder and network group headroom (C1)|C24|82
Network sizing|Conditional: secure portal and NDA|Feeder and substation ratings (C1)|C24|83
Aggregated load and demand by circuit or transformer|Conditional: secure portal and NDA|Forecast peak by feeder (C1); transformer level not found|C24|83
Geographic awareness|Conditional: secure portal and NDA|Feeder line geometry in the load map (C1)|C24|83
Voltage profile of feeders, transformers, reclosers|Conditional: secure portal and NDA|None; section voltage limit in kW only (C4)|C24|83
'''))
R=[]
D={'2022-01 filing':('145500',[376,502,884,604,421,365,71,96]),'2022-04 filing':('168273',[372,493,874,599,413,362,70,95]),'2022-08 filing':('171086',[383,556,844,590,406,589,183,155]),'2022-12':('185505',[422,596,920,664,446,620,198,163]),'2023-04':('192431',[387,343,553,547,425,446,202,122]),'2023-12':('200064',[486,503,831,743,551,594,275,191]),'2024-06':('208626',[544,657,1231,949,616,725,283,191]),'2024-12':('218012',[663,825,1543,1224,820,919,377,264]),'2025-06':('227331',[911,1090,2053,1629,1276,1350,593,519]),'2026-01 filing':('237736',[1000,1312,2504,1997,1825,1660,782,647]),'2026-06':('247848',[1033,1291,2526,2052,1815,1642,808,628])}
for p,(a,v) in D.items():
    for i,x in enumerate(v,1): R.append([p,i,x,'C12',a])
R.append(['2026-06','unassigned',303,'C12','247848'])
w('ev_registrations_by_ward.csv','period ward registered_evs source_id source_attachment_id',R)
print('2026-06 sum',sum(D['2026-06'][1])+303,'printed 12098; 2025-06 sum',sum(D['2025-06'][1]),'printed 9421 (229090)')
E7=[(1,'Level II',4,['','',18434,10834,436,891],30595),(2,'Level II',18,[13347,16107,25588,23945,7983,7426],94396),(3,'Level II and DCFC',8,[1278,4605,330601,463446,283790,228826],1312546),(4,'Level II and DCFC',10,[78,7016,524134,704589,183203,181988],1601009),(6,'Level II and DCFC',8,[8547,22782,959562,1104572,516762,511455],3123680),(7,'DCFC',2,['','','',208699,154618,128692],492009),(8,'Level II',2,['','',21051,14446,'',''],35497)]
R=[]
for wd,t,q,v,tot in E7:
    s=sum(x or 0 for x in v);print('ward',wd,s,tot,s-tot)
    for p,x in zip(['2022','2023','2024','2025','2026-Q1','2026-Q2'],v):
        if x!='': R.append([wd,t,q,p,x,'C12','247848 p.7'])
w('ev_public_charging_kwh_by_ward.csv','ward charger_type chargers period kwh source_id source_attachment_id',R)
for j,(p,t) in enumerate(zip(['2022','2023','2024'],[23250,50509,1879371])): print(p,sum((x[3][j] or 0) for x in E7),t)
print('2025 less bus',sum((x[3][3] or 0) for x in E7),339382525-336851994)
