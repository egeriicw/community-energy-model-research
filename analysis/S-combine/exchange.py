"""Write one workbook's class totals for the other to read.
Usage: python3 -I exchange.py S1 recalculated.xlsx raw.xlsx.names.json from_S1.json
       python3 -I exchange.py S2 recalculated.xlsx aggregates_addr.json from_S2.json aggregates.json"""
import sys,json,openpyxl
W,X,N,OUT=sys.argv[1:5];w=openpyxl.load_workbook(X,data_only=True);n=json.load(open(N))
def g(k):
    s,c=n[k].replace('$','').replace("'",'').split('!');return w[s][c].value
def lohi(k):
    s,c=n[k].replace('$','').split('!');return w[s]['E'+c[1:]].value,w[s]['F'+c[1:]].value
if W=='S1':
    o={'version':'1.1','year':int(g('v_y')),'R':g('v_R'),'S':g('v_S'),'fl':g('v_fl'),'h14':g('v_h14'),'G':g('v_G'),'G5':g('v_G5'),'Rhead':g('cR'),'Ghead':g('cG')/1e6,'n5':g('v_n5'),'k5':g('v_k5'),'c5':g('v_c5')}
else:
    a=json.load(open(sys.argv[5]));m=a['use_heat']['Multifamily'];(el,eh),(gl,gh)=lohi('resE'),lohi('resG')
    o={'version':'1.1','year':2024,'stockE':g('stockE'),'resE':g('resE'),'resE_lo':el,'resE_hi':eh,'stockG':g('stockG'),'resG':g('resG'),'resG_lo':gl,'resG_hi':gh,'plantsE':g('y_plantsE'),'nonbE':g('y_nonbE'),'plantsG':g('pltG'),'comG':g('y_comG'),'preE':g('y_preE'),'ownE':g('y_ownE'),'cogE':g('cogE'),'MMAe':g('y_MMAe'),'mf_thG':m['thG'],'mf_AG':m['AG'],'sfM':g('sfM')}
assert all(v is not None for v in o.values()),o
json.dump(o,open(OUT,'w'),indent=1);print(W,o)
