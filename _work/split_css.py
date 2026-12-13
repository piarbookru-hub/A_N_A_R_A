import re, json
from pathlib import Path
root = Path(r'd:\anara-deploy')
css = (root/'css'/'tilda-blocks-page106246926.min.css').read_text(encoding='utf-8')
recs = json.loads((root/'_work'/'extract.json').read_text(encoding='utf-8'))
# разбор css на верхнеуровневые правила (с учётом @media)
rules, depth, start = [], 0, 0
for i, ch in enumerate(css):
    if ch == '{': depth += 1
    elif ch == '}':
        depth -= 1
        if depth == 0:
            rules.append(css[start:i+1]); start = i+1
print('top-level rules:', len(rules))
by = {}
global_rules = []
for r in rules:
    ids = set(re.findall(r'#rec(\d+)', r))
    if ids:
        for i in ids: by.setdefault(i, []).append(r)
    else:
        global_rules.append(r)
for rec in recs:
    rid = rec['id']
    n = by.get(rid, [])
    print(rid, 'T'+str(rec['type']), 'rules=%d chars=%d' % (len(n), sum(map(len, n))))
print('global rules:', len(global_rules), 'chars:', sum(map(len, global_rules)))
print('--- fonts/global heads ---')
for g in global_rules[:12]: print(g[:160])
json.dump({'by': by, 'global': global_rules}, open(root/'_work'/'css_by_rec.json', 'w', encoding='utf-8'), ensure_ascii=False)
