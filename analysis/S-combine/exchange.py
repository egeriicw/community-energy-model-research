"""Write one workbook's class totals, in both path-switch states, for the other to read.
Usage: python3 -I exchange.py S1 recalculated_A.xlsx recalculated_B.xlsx raw.xlsx.names.json from_S1.json
       python3 -I exchange.py S2 recalculated_A.xlsx recalculated_B.xlsx aggregates_addr.json from_S2.json aggregates.json
       python3 -I exchange.py flip raw.xlsx raw_B.xlsx        (sets the path switch to B: first yellow cell on Assumptions)"""
import sys,json,openpyxl
W=sys.argv[1]
if W=='flip':
    w=openpyxl.load_workbook(sys.argv[2]);s=w['Assumptions'];c=[c for c in s['B'][:12] if c.value in('A','B')];assert len(c)==1;c[0].value='B';w.save(sys.argv[3]);sys.exit()
XA,XB,N,OUT=sys.argv[2:6];n=json.load(open(N));out={'version':'1.3'}
for st,X in(('A',XA),('B',XB)):
    w=openpyxl.load_workbook(X,data_only=True)
    def g(k):
        s,c=n[k].replace('$','').replace("'",'').split('!');return w[s][c].value
    def lohi(k):
        s,c=n[k].replace('$','').split('!');return w[s]['E'+c[1:]].value,w[s]['F'+c[1:]].value
    comb={'c_tE':g('w6e'),'c_bE':g('w7e'),'c_tG':g('w6g'),'c_gG':g('w8g')}   # Combine totals, for the agreement rows on Checks
    if W=='S1':
        assert g('path')==st
        o={'year':int(g('v_y')),'R':g('v_R'),'S':g('v_S'),'fl':g('v_fl'),'h14':g('v_h14'),'G':g('v_G'),'G5':g('v_G5'),'Rhead':g('cR'),'Ghead':g('cG')/1e6,'n5':g('v_n5'),'k5':g('v_k5'),'c5':g('v_c5'),'dw':g('v_dw')}
    else:
        assert g('path')==st
        m=json.load(open(sys.argv[6]))['use_heat']['Multifamily'];(el,eh),(gl,gh)=lohi('resE'),lohi('resG')
        o={'year':2024,'stockE':g('stockE'),'resE':g('resE'),'resE_lo':el,'resE_hi':eh,'stockG':g('stockG'),'resG':g('resG'),'resG_lo':gl,'resG_hi':gh,'npE':g('npE'),'plantsE':g('y_plantsE'),'nonbE':g('y_nonbE'),'plantsG':g('pltG'),'comG':g('y_comG'),'preE':g('y_preE'),'ownE':g('y_ownE'),'cogE':g('cogE'),'MMAe':g('y_MMAe'),'mf_thG':m['thG'],'mf_AG':m['AG'],'sfM':g('sfM')}
    o.update(comb);assert all(isinstance(v,(int,float)) for v in o.values()),o
    out[st]=o
json.dump(out,open(OUT,'w'),indent=1);print(W,out)
