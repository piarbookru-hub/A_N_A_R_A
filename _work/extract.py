import re, json
from pathlib import Path
root = Path(r'd:\anara-deploy')
src = (root/'index.html').read_text(encoding='utf-8')
work = root/'_work'; work.mkdir(exist_ok=True)

def attrs(tag):
    return dict(re.findall(r'([\w:-]+)=["\']([^"\']*)["\']', tag))

def text(s):
    s = re.sub(r'(?s)<(script|style)[^>]*>.*?</\1>', '', s)
    s = re.sub(r'<br\s*/?>', '\n', s)
    s = re.sub(r'<[^>]+>', '', s)
    s = s.replace('&nbsp;', ' ')
    return re.sub(r'[ \t]+', ' ', s).strip()

parts = re.split(r'(?=<div id="rec\d+" class="r t-rec)', src)
out = []
for p in parts:
    m = re.match(r'<div id="rec(\d+)"([^>]*)>', p)
    if not m:
        continue
    a = attrs(m.group(2))
    rec = {'id': m.group(1), 'type': a.get('data-record-type'),
           'screen': {k: v for k, v in a.items() if 'screen' in k},
           'styles': re.findall(r'(?s)<style[^>]*>(.*?)</style>', p)}
    ab = re.search(r'<div class="t396__artboard"([^>]*)>', p)
    if ab:
        rec['artboard'] = attrs(ab.group(1))
        els = []
        for ch in re.split(r"(?=<div class='t396__elem)", p)[1:]:
            tm = re.match(r"<div class='t396__elem([^>]*)>", ch)
            body = ch[tm.end():]
            els.append({'attrs': attrs(tm.group(1)),
                        'text': text(body)[:2000],
                        'html': body[:3000],
                        'images': re.findall(r'(?:data-original|src)="(images/[^"]+)"', body[:3000]),
                        'links': re.findall(r'href="([^"]+)"', body[:3000])})
        rec['elems'] = els
    else:
        rec['text'] = text(p)[:5000]
        rec['images'] = sorted(set(re.findall(r'images/[^"\'\s)<>]+', p)))
        rec['html'] = p
    out.append(rec)

(work/'extract.json').write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding='utf-8')
for r in out:
    ab = r.get('artboard', {})
    types = {}
    for e in r.get('elems', []):
        t = e['attrs'].get('data-elem-type'); types[t] = types.get(t, 0) + 1
    print(r['id'], 'T' + str(r['type']), ab.get('data-artboard-screens', ''),
          ab.get('data-artboard-height', ''), ab.get('data-artboard-height-res-360', ''),
          types or r.get('text', '')[:60].replace('\n', ' '))
