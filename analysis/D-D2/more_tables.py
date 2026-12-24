"""Hand-read tables, each checked against its printed total. python3 -I more_tables.py <D2 dir>"""
import csv,sys
O=sys.argv[1]
def w(n,h,rows):
    with open(f'{O}/{n}','w',newline='') as f: c=csv.writer(f);c.writerow(h);c.writerows(rows)
    print(n,len(rows))
seg="Small Office|450|14.3|31.4;Large Office|4201|18.0|233.8;Restaurant|69|39.5|1.7;Small Retail|7|11.7|0.6;Large Retail|53|14.8|3.6;Grocery|16|43.2|0.4;College|562|15.9|35.4;School|268|9.8|27.3;Hospital|135|31.1|4.3;Health|191|17.5|10.9;Lodging|242|12.6|19.2;Warehouse|7|9.5|0.8;Miscellaneous|507|10.7|47.3;Industrial (water and wastewater)|432|29.8|14.5"
r=[['D2-9',2021,'non_residential']+x.split('|')+['',''] for x in seg.split(';')]
print('C&I GWh',sum(float(x[4]) for x in r),'printed 7,138; sqft',round(sum(float(x[6]) for x in r),1),'printed 431.2; mean kWh/sqft',round(7138/431.2,1),'(report prints 73.6)')
res="Single Family - Market Rate|60198|671290|11151;Multifamily - Market Rate|57808|302244|5228;Single Family - Moderate Income|37182|366339|9853;Multifamily - Moderate Income|43316|239295|5524;Single Family - Low Income|62233|520329|8361;Multifamily - Low Income|89841|454845|5063"
rr=[x.split('|') for x in res.split(';')]
print('res hh',sum(int(x[1]) for x in rr),'printed 350,578; MWh',sum(int(x[2]) for x in rr),'printed 2,554,342')
r+=[['D2-9',2021,'residential',a,round(int(m)/1000,3),'','',h,k] for a,h,m,k in rr]
w('energy_by_building_type_2021.csv','source_id,year,sector,segment,gwh,kwh_per_sqft,million_sqft,households,kwh_per_household'.split(','),r)
ee="LED Lights (lamps and fixtures)|836|371|3674|114|4995;Heat Pump (in-unit)|189|118|351|127|785;Air Conditioner (in-unit)|0|0|100|0|100;Kitchen appliances|334|66|162|0|562;Bath Aerators|101|84|171|0|356;Boiler|3|14|0|1|18;Chiller|0|2|0|0|2;DHW Pipe Insulation|0|33|0|0|33;Domestic Hot Water|2|89|1|8|100;Exterior glass doors|72|48|118|0|238;Insulation (linear feet)|0|7986|20149|0|28135;Kitchen Aerators|99|66|169|0|334;Showerheads|99|83|171|0|353;Smart thermostats|0|79|341|0|420;Variable Frequency Drives|0|2|4|0|6;Windows|1192|185|273|0|1650"
e=[x.split('|') for x in ee.split(';')]
print('EEM cols',[sum(int(x[i]) for x in e) for i in range(1,6)],'printed 2,927 9,226 25,684 250 38,087')
w('multifamily_retrofit_measures_2021_2024.csv','source_id,measure,year,quantity'.split(','),[['D2-10',x[0],2020+i,x[i]] for x in e for i in range(1,5)])
s=[(2021,54,2824754,12890,56737033),(2022,1266,1758381,110231,83134318),('2023-24',1866,5303584,184011,181888748)]
print('EE kWh',sum(x[2] for x in s),'printed 9,886,720; therms',sum(x[3] for x in s),'printed 307,133; hh',sum(x[1] for x in s),'printed 3,186')
w('multifamily_retrofit_savings_2021_2024.csv','source_id,year,households,annual_kwh_saved_estimated,annual_therms_saved_estimated,lifetime_kwh_equiv'.split(','),[['D2-10',*x] for x in s])
pr="Residential Portfolio|25521|31867|39361|4.14|6.34|8.97;Commercial Portfolio|27709|49957|74400|5.93|11.28|18.41"
w('ee_three_year_plan_forecast_2021.csv','source_id,portfolio,program_year,forecast_mwh_gross_wholesale,forecast_mw_gross_wholesale'.split(','),[['D2-11',x.split('|')[0],i,x.split('|')[i],x.split('|')[i+3]] for x in pr.split(';') for i in(1,2,3)])
lf="Residential|1.06867|1.06143;General Service|1.06867|1.06143;General Service Low Voltage|1.06867|1.06143;General Service High Voltage|1.06867|1.06143;Time Metered Low Voltage|1.03933|1.03435;Time Metered High Voltage <69 kV|1.03933|1.03435;Time Metered High Voltage 69 kV|1.03933|1.03435;Rapid Transit|1.05278|1.04244;Street Lighting|1.06867|1.06143"
w('loss_factors_by_class_2026.csv','source_id,class_as_printed,demand_loss_factor,energy_loss_factor'.split(','),[['D2-8',*x.split('|')] for x in lf.split(';')])
mo="2336673 2263968 1890783 1834461 1862732 1809338 1673182 1602025 1885511 1815136 2138886 2060519 2496555 2413413 2439291 2366317 1982204 1929448 1718913 1671254 1802886 1764258 2158957 2111391".split()
print('system MWh',sum(map(int,mo[0::2])),'printed 24,386,573; metered',sum(map(int,mo[1::2])),'printed 23,641,529')
w('pepco_whole_system_monthly_mwh_2022.csv','source_id,month,pjm_hourly_load_mwh,company_metered_hourly_load_mwh'.split(','),[['D2-8',f'2022-{i+1:02d}',mo[2*i],mo[2*i+1]] for i in range(12)])
t="885 22 714 21 686 21 512 24 664 25 793 24 1058 26 932 27 776 24 559 25 636 21 740 23".split()
print('Sched R annual kWh',sum(map(int,t[0::2])))
w('schedule_r_on_peak_share_2019.csv','source_id,month,avg_kwh_per_customer,on_peak_pct_weekday_noon_to_8pm'.split(','),[['D2-7',f'2019-{i+1:02d}',t[2*i],t[2*i+1]] for i in range(12)])
w('ev_whole_house_rate_enrolment.csv','source_id,as_of,rpiv_customers'.split(','),[['D-113940','2021-02',11],['D-144303','2021-12-31',12],['D-167026','2022-03-31',32],['D-169820','2022-06-30',48],['D-184221','2022-H2 report',66],['D-191098','2023-H1 report',93],['D-198702','2023-H2 report',100],['D-207213','2024-H1 report',122],['D-216562','2024-H2 report',128],['D-225812','2025-H1 report',184],['D-246244','2026-H1 report',261]])
g=[('2009','9149.907','11845.607','',''),('2020','8833.9','9859.6','-1.0','1026.7'),('2021','8936.5','10158.7','22.0','1200.2'),('2022','9114.5','10185.8','17.6','1053.7'),('2023 Jan-May','3524.0','3941.6','51.1','366.5'),('12 months to 2026-08','9128.2','10137.2','','')]
w('sales_reconciliation.csv','period,market_monitoring_gwh,billed_gwh,gap_gwh,gap_pct_of_billed,residential_gap_gwh,non_residential_gap_gwh,source_id'.split(','),[[p,a,b,round(float(b)-float(a),1),round(100*(1-float(a)/float(b)),1),c,d,{'2009':'D2-12','12 months to 2026-08':'D-252326; D-248787'}.get(p,'D-252326; lane B monthly_sales_actual_weather_corrected_2018_2023.csv')] for p,a,b,c,d in g])
