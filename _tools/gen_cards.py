# Генерирует блоки-карточки T983 -> _tools/blocks/<rec>.html
import os, re, html
SRC = r'd:\anara-deploy\index.html'
TOOLS = os.path.dirname(os.path.abspath(__file__))
RECS = ['rec1728040061', 'rec1764661751']

src = open(SRC, encoding='utf-8').read()
NAMES = dict(re.findall(r"'(rec\d+)':\s*'([^']+)'", open(os.path.join(TOOLS, 'build.py'), encoding='utf-8').read()))

def block(rid):
    i = src.index('id="%s"' % rid)
    j = src.find('<div id="rec', i + 10)
    return src[i:j if j > 0 else len(src)]

def clean(s):
    s = re.sub(r'\s+', ' ', s).strip()
    s = re.sub(r'<(?!br\s*/?>)[^>]+>', '', s)          # оставить только <br>
    return re.sub(r'<br\s*/?>', '<br>', s).strip()

for rid in RECS:
    b = block(rid)
    head = b[:b.index('>')]
    g = lambda p, d: (re.search(p, head).group(1) if re.search(p, head) else d)
    pt, pb = g(r't-rec_pt_(\d+)', '0'), g(r't-rec_pb_(\d+)', '0')
    ptm, pbm = g(r't-rec_pt-res-480_(\d+)', pt), g(r't-rec_pb-res-480_(\d+)', pb)
    title = clean(re.search(r'(?s)field="btitle">(.*?)</div>', b).group(1))
    cols = re.search(r't983__col [^"]*t-col_(\d+)', b).group(1)
    cards = []
    for part in b.split('class="t983__col ')[1:]:
        img = re.search(r't983__card-image[^>]*data-original="([^"]+)"', part).group(1)
        ct = clean(re.search(r'(?s)field="li_title__\d+">(.*?)</div>', part).group(1))
        alt = re.sub(r'<br>', ' ', ct)
        cards.append('    <article class="cards__item">\n'
                     '      <img class="cards__img" src="%s" alt="%s — AnArA Couture Atelier" loading="lazy" decoding="async">\n'
                     '      <h3 class="cards__title">%s</h3>\n    </article>' % (img, html.escape(alt), ct))
    sid = NAMES.get(rid, rid)
    out = ('<section class="cards cards_c%s" id="%s" style="--pt:%spx;--pb:%spx;--pt-m:%spx;--pb-m:%spx">\n'
           '  <h2 class="sec-title">%s</h2>\n  <div class="cards__grid">\n%s\n  </div>\n</section>'
           % (cols, sid, pt, pb, ptm, pbm, title, '\n'.join(cards)))
    open(os.path.join(TOOLS, 'blocks', rid + '.html'), 'w', encoding='utf-8').write(out)
    print(rid, '->', sid, '| колонка t-col_%s | карточек: %d | %s' % (cols, len(cards), title))
