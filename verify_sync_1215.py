import re, json
t = open('sync_sql_1215.txt', encoding='utf-8').read()
parts = [p.strip() for p in t.split('===SQL===') if p.strip()]
allrepos = []
for p in parts[1:]:
    m = re.search(r'\$json\$(.*?)\$json\$::jsonb', p)
    if not m:
        m = re.search(r'\$json\$(.*?)\$json\$', p)
    chunk = json.loads(m.group(1))
    allrepos += chunk
print('total repos:', len(allrepos))
print('ranks:', [r['rank'] for r in allrepos])
gains = [r['today_stars'] for r in allrepos]
print('gains:', gains)
print('descending:', all(gains[i] >= gains[i+1] for i in range(len(gains)-1)))
print('gain sum:', sum(gains))
print('desc len range:', min(len(r['desc']) for r in allrepos), '-', max(len(r['desc']) for r in allrepos))
print('all have desc:', all(r['desc'] for r in allrepos))
print('top1:', allrepos[0]['name'], allrepos[0]['today_stars'])
print('last:', allrepos[-1]['name'], allrepos[-1]['today_stars'])
