# Генерирует блоки-галереи T1148 -> _tools/blocks/<rec>.html
import os, re, html
SRC = r'd:\anara-deploy\index.html'
TOOLS = os.path.dirname(os.path.abspath(__file__))
RECS = ['rec2369235523', 'rec1740144571', 'rec1740224491', 'rec2389929953']

src = open(SRC, encoding='utf-8').read()
build = open(os.path.join(TOOLS, 'build.py'), encoding='utf-8').read()
NAMES = dict(re.findall(r"'(rec\d+)':\s*'([^']+)'", build))

def block(rid):
    i = src.index('id="%s"' % rid)
    j = src.find('<div id="rec', i + 10)
    return src[i:j if j > 0 else len(src)]

for n, rid in enumerate(RECS, 1):
    b = block(rid)
    head = b[:b.index('>')]
    pt = re.search(r't-rec_pt_(\d+)', head); pb = re.search(r't-rec_pb_(\d+)', head)
    pt_m = re.search(r't-rec_pt-res-480_(\d+)', head); pb_m = re.search(r't-rec_pb-res-480_(\d+)', head)
    pt = pt.group(1) if pt else '0'; pb = pb.group(1) if pb else '0'
    pt_m = pt_m.group(1) if pt_m else pt; pb_m = pb_m.group(1) if pb_m else pb
    sid = NAMES.get(rid, 'gallery-%d' % n)
    items = b.split('class="t1148__item"')[1:]
    if not items: print('  нет элементов, начало блока:', b[:300])
    out = []
    for k, it in enumerate(items, 1):
        img = re.search(r'data-original="([^"]+)"', it)
        if not img:
            print('  нет data-original:', it[:200]); continue
        cap = re.search(r'field="gi_title__\d+"[^>]*>([^<]*)<', it)
        cap = html.unescape(cap.group(1)).strip() if cap else ''
        alt = '%s — AnArA Couture Atelier' % cap if cap else 'AnArA Couture Atelier — модель %d' % k
        fig = ['      <figure class="gal__item">',
               '        <img class="gal__img" src="%s" alt="%s" loading="lazy" decoding="async" draggable="false">' % (img.group(1), html.escape(alt))]
        if cap: fig.append('        <figcaption class="gal__cap">%s</figcaption>' % html.escape(cap))
        fig.append('      </figure>')
        out.append('\n'.join(fig))
    sec = ('<section class="gal" id="%s" style="--pt:%spx;--pb:%spx;--pt-m:%spx;--pb-m:%spx">\n'
           '  <div class="gal__track" tabindex="0" aria-label="Галерея">\n%s\n  </div>\n</section>') % (sid, pt, pb, pt_m, pb_m, '\n'.join(out))
    open(os.path.join(TOOLS, 'blocks', rid + '.html'), 'w', encoding='utf-8').write(sec)
    print(rid, '->', sid, '| слайдов:', len(out), '| pt/pb', pt, pb, '| 480:', pt_m, pb_m)
