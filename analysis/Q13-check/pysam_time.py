import time,numpy as np
import PySAM.Utilityrate5 as u
r=np.random.default_rng(0); L=[(r.random(8760)*2).tolist() for _ in range(100)]
def mk(dem):
    m=u.new(); m.ElectricityRates.ur_metering_option=0
    m.ElectricityRates.ur_monthly_fixed_charge=17
    m.ElectricityRates.ur_ec_sched_weekday=[[1]*24]*12; m.ElectricityRates.ur_ec_sched_weekend=[[1]*24]*12
    m.ElectricityRates.ur_ec_tou_mat=[[1,1,400,0,.01,0],[1,2,1e38,0,.04,0]]
    m.ElectricityRates.ur_dc_enable=0; m.ElectricityRates.ur_en_ts_sell_rate=0;m.ElectricityRates.ur_en_ts_buy_rate=0
    m.ElectricityRates.ur_nm_yearend_sell_rate=0;m.ElectricityRates.ur_monthly_min_charge=0;m.ElectricityRates.ur_annual_min_charge=0
    m.ElectricityRates.rate_escalation=[0]
    m.Lifetime.analysis_period=1;m.Lifetime.system_use_lifetime_output=0;m.Lifetime.inflation_rate=0
    m.SystemOutput.degradation=[0]; m.SystemOutput.gen=[0]*8760; m.Load.load=L[0]
    return m
m=mk(0); t=time.time()
for l in L: m.Load.load=l; m.execute(0)
print("ms/bill-year",(time.time()-t)*10)
