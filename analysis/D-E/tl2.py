import json,re,glob
for f in ['FC1156','FC1176','FC1139','FC1150','FC1151','FC1103','FC1087','FC1076','FC1053']:
    try:d=json.load(open(f+'.json'))
    except: continue
    print('##',f,len(d))
    for r in sorted(d,key=lambda r:r['rDate']):
        t=r['description'] or ''
        if re.search('pepco|potomac',(r['companyOrIndividual'] or ''),re.I) and re.search(r'tariff|rate schedule|compliance filing',t,re.I):
            print(r['rDate'][:10],r['attachmentId'],r['attachment'],'|',re.sub(r'\s+',' ',t)[:230])
