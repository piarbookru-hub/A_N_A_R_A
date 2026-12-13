import json
d = json.load(open(r'd:\anara-deploy\_work\extract.json', encoding='utf-8'))
r = [x for x in d if x['id']=='1727374961'][0]
print('ARTBOARD', r['artboard'])
for e in r['elems'][:4]:
    print('--- ELEM', {k:v for k,v in e['attrs'].items() if k.startswith('data-')})
    print('TEXT', e['text'][:200])
    print('HTML', e['html'][:600])
print('=== STYLES (first 3000 chars) ===')
print('\n'.join(r['styles'])[:3000])
