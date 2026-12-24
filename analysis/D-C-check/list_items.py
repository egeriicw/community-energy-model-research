"""List public items in Pepco's ArcGIS organisation with any licence or description text. Usage: list_items.py search1.json ..."""
import json,sys,re
for p in sys.argv[1:]:
    for r in json.load(open(p))['results']:
        t=lambda k:re.sub(r'\s+',' ',re.sub('<[^>]+>|&nbsp;',' ',r.get(k) or '')).strip()
        print(r['id'],'|',r['owner'],'|',r['type'],'|',r['title'],'| LIC:',t('licenseInfo')[:1500],'| DESC:',t('description')[:500],'| ACC:',t('accessInformation')[:200],'|',r.get('url'))
