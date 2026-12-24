import pandas as pd,sys
for f in sys.argv[1:]:
    for n,d in pd.read_excel(f,sheet_name=None,header=None).items():
        m=d.apply(lambda r:r.astype(str).str.contains('PEPCO|SMECO|PEP',regex=True).any(),axis=1)
        print('##',f,'|',n,d.shape,'pepco rows',int(m.sum()))
        if m.sum(): print(d.head(4).iloc[:,:14].to_string(max_colwidth=22)); print(d[m].head(3).iloc[:,:16].to_string(max_colwidth=22))
