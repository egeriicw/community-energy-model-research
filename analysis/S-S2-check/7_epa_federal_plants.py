"""Checker: fuel by unit at three federal DC sites, EPA greenhouse gas data. Needs pyxlsb and gas/epa/ in the working folder."""
from pyxlsb import open_workbook
wb=open_workbook('gas/epa/emissions_by_unit_and_fuel_type_c_d_aa.xlsb');print(wb.sheets)
for sh in wb.sheets:
    hd=None
    with wb.get_sheet(sh) as s:
        for r in s.rows():
            v=[c.v for c in r]
            if hd is None:
                if v and 'Facility Id' in str(v[0]):hd=v;print(sh,hd)
                continue
            if v[0] in(1000088.0,1006733.0,1005679.0) and 2023.0 in v: print(v)
