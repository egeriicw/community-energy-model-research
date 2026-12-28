"""Download public DC layers used by workbook S2. Usage: python3 -I 1_download.py OUTDIR
Energy fields are requested for reporting years 2018-2024 only. The 2025 records are the
locked test set (model-specification 2.4), so only non-energy fields are fetched for them."""
import json,subprocess,sys,urllib.parse,concurrent.futures as cf
OUT=sys.argv[1];B="https://maps2.dcgis.dc.gov/dcgis/rest/services/DCGIS_DATA/"
M=['JANUARY','FEBRUARY','MARCH','APRIL','MAY','JUNE','JULY','AUGUST','SEPTEMBER','OCTOBER','NOVEMBER','DECEMBER']
ID=['PID','SSL','PMPROPERTYID','PMPARENTPROPERTYID','PROPERTYNAME','PARENTPROPERTYNAME','OWNEROFRECORD','REPORTINGYEAR','REPORTSTATUS','WARD','YEARBUILT','PRIMARYPROPERTYTYPE_SELFSELECT','PRIMARYPROPERTYTYPE_EPACALC','TAXRECORDFLOORAREA','REPORTEDBUILDINGGROSSFLOORAREA','METEREDAREAS_ENERGY','OBJECTID']
EN=['SITEEUI_KBTU_FT','NATURALGASUSE_THERMS','FUELOILANDDIESELFUELUSEKBTU','DISTRCHILLEDWATER_KBTU','DISTRHOTWATER_KBTU','DISTRSTEAM_KBTU','ELECTRICITYUSE_RENEWABLE_KWH','ELECTRICITYUSE_GRID_KWH']+['NATURALGAS_KBTU_'+m for m in M]+['ELECTRICITYUSE_KBTU_'+m for m in M]
def q(path,**k):
    k.update(f='json',returnGeometry='false')
    for i in range(4):
        r=subprocess.run(['curl','-sL','--max-time','120',B+path+'/query?'+urllib.parse.urlencode(k)],capture_output=True,text=True).stdout
        try:
            d=json.loads(r)
            if 'features' in d or 'count' in d:return d
            print(path,str(d)[:200])
        except Exception as e:print('retry',path,r[:100])
    raise SystemExit('failed '+path)
def get(path,out,where,fields):
    n=q(path,where=where,returnCountOnly='true')['count'];rows=[]
    while len(rows)<n:
        f=q(path,where=where,outFields=','.join(fields),orderByFields='OBJECTID',resultOffset=len(rows),resultRecordCount=1000)['features']
        if not f:break
        rows+=[x['attributes'] for x in f]
    json.dump(rows,open(f'{OUT}/{out}','w'));print(out,'expected',n,'got',len(rows));assert n==len(rows)
J=[('Environment_Energy_WebMercator/MapServer/45','bench_2018_2024.json',"REPORTINGYEAR>=2018 AND REPORTINGYEAR<=2024",ID+EN),
('Environment_Energy_WebMercator/MapServer/45','bench_2025_no_energy.json',"REPORTINGYEAR=2025",ID),
('Property_and_Land_WebMercator/MapServer/23','cama_com.json','1=1',['SSL','BLDG_NUM','SECT_NUM','STRUCT_CL','STRUCT_CL_D','NUM_UNITS','AYB','EYB','LIVING_GBA','USECODE','LANDAREA','OBJECTID']),
('Property_and_Land_WebMercator/MapServer/24','cama_condo.json','1=1',['SSL','BLDG_NUM','CMPLX_NUM','AYB','HEAT_D','LIVING_GBA','USECODE','OBJECTID']),
('Property_and_Land_WebMercator/MapServer/53','itspe.json',"NEWIMPR>0 OR USECODE<'999'",['SSL','PROPTYPE','USECODE','OWNERNAME','NEWIMPR','NEWLAND','CLASSTYPE','PCHILDCODE','ABTLOTCODE','COOPUNITS','PIPARENTLOT','OBJECTID']),
('Facility_and_Structure_WebMercator/MapServer/12','gsa.json','1=1',['OWNED_OR_LEASED','BUILDING_RENTABLE_SQUARE_FEET','BUILDING_STATUS','REAL_PROPERTY_ASSET_TYPE','OBJECTID']),
]
def go(j):
    try:get(*j)
    except BaseException as e:print('ERR',j[1],repr(e))
with cf.ThreadPoolExecutor(5) as ex:list(ex.map(go,J))
