# -*- coding: utf-8 -*-
"""Сборка АРИНА_2 из оригинального экспорта Tilda.
Zero-блоки (T396) конвертируются автоматически, остальные берутся из _tools/blocks/<rec>.html
Запуск: python _tools/build.py
"""
import re, os, sys, io, html
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

# ВЫВЕДЕН ИЗ РАБОТЫ (декабрь 2026): исходный экспорт Tilda утрачен.
# Источник истины — index.html, css/style.css и js/main.js в D:\MCP\SITE.
# Скрипт оставлен как исторический. Чтобы снова им пользоваться, нужно:
#   1) вернуть экспорт Tilda (SRC с блоками id="rec…" и PAGECSS);
#   2) синхронизировать head.html, body.html и CSS-исходники с текущим сайтом;
#   3) поставить RETIRED = False.
RETIRED = True
if RETIRED:
    sys.exit('build.py выведен из работы: сайт собирается напрямую из index.html, css/style.css и js/main.js.')

SRC = r'd:\anara-deploy\index.html'
PAGECSS = r'd:\anara-deploy\css\tilda-blocks-page106246926.min.css'
OUT = r'D:\MCP\SITE'
TOOLS = os.path.join(OUT, '_tools')

for _p in (SRC, PAGECSS):
    if not os.path.exists(_p):
        sys.exit('Не найден исходник: %s' % _p)
FONT = "'ManropePlayfairDisplay',Arial,sans-serif"

# rec -> id секции (якоря меню)
NAMES = {
 'rec2354315463': 'hero', 'rec1727374961': 'about', 'rec1727647741': 'quote',
 'rec2369261043': 'collections', 'rec1727892861': 'story', 'rec1739814111': 'cta-adv',
 'rec1739814401': 'unique', 'rec1739978731': 'cta-serv', 'rec1740095591': 'fabrics',
 'rec1740164461': 'partners', 'rec1740229201': 'showroom', 'rec1740242151': 'cta-fab',
 'rec1740272141': 'character', 'rec1740538591': 'cta-proc', 'rec1740461711': 'clients',
 'rec1728040061': 'advantages', 'rec1764661751': 'services', 'rec1740348351': 'process',
 'rec1740411601': 'faq', 'rec1740985111': 'media', 'rec1764064141': 'contacts',
 'rec1764105191': 'footer', 'rec2369235523': 'slider-summer', 'rec1740144571': 'slider-fab1',
 'rec1740224491': 'slider-fab2', 'rec2389929953': 'slider-clients',
}

src = open(SRC, encoding='utf-8').read()
if '<div id="rec' not in src:
    sys.exit('В SRC нет блоков Tilda (id="rec…") — это не экспорт: %s' % SRC)

def match_div(s, start):
    """Индекс конца div, открытого в позиции start (с учётом вложенности)."""
    depth = 0
    for m in re.finditer(r'<div\b|</div>', s[start:]):
        depth += 1 if m.group(0) == '<div' else -1
        if depth == 0:
            return start + m.end()
    raise ValueError('unclosed div')

def blocks():
    for m in re.finditer(r'<div id="(rec\d+)" class="r t-rec', src):
        end = match_div(src, m.start())
        blk = src[m.start():end]
        typ = re.search(r'data-record-type="(\d+)"', blk).group(1)
        yield m.group(1), typ, blk

def link_href(h):
    m = re.match(r'#(rec\d+)$', h)
    if m and m.group(1) in NAMES:
        return '#' + NAMES[m.group(1)]
    return h

# ---------- CSS-трансформация ----------
def strip_vars(css):
    # объявления с тенями на переменных Tilda удаляем целиком
    css = re.sub(r'[a-z-]*:[^;{}]*var\(--t396-shadow[^;{}]*;?', '', css)
    css = re.sub(r'--t396-[a-z-]+:[^;{}]*;?', '', css)
    css = css.replace('var(--t-text-font,Arial)', FONT).replace('var(--t-headline-font,Arial)', FONT)
    prev = None
    while prev != css:
        prev = css
        css = re.sub(r'var\(--t396-[a-z-]+,([^()]*(?:\([^()]*\))?[^()]*)\)', r'\1', css)
    return css

def conv_css(css, rid, emap):
    sel = '#' + NAMES[rid]
    css = css.replace('#' + rid, sel)
    for eid, cls in emap.items():
        css = css.replace('.tn-elem[data-elem-id="%s"]' % eid, '.' + cls)
    css = (css.replace('.t396__artboard', '.ab').replace('.t396__carrier', '.ab__bg')
              .replace('.t396__filter', '.ab__flt')
              .replace('.tn-atom__button-content', '.btn__c').replace('.tn-atom__button-text', '.btn__t')
              .replace('.tn-atom__button-border', '.btn__b').replace('.tn-atom__button-icon', '.btn__i')
              .replace('.tn-atom__img', '.atom__img').replace('.tn-atom', '.atom').replace('.t-bgimg', '.bgimg'))
    css = re.sub(r'calc\(50% - (?:600|180)px \+ (-?[\d.]+px)\)', r'\1', css)
    css = re.sub(r'calc\(50vh - ', 'calc(50% - ', css)
    css = strip_vars(css)
    css = re.sub(r';{2,}', ';', css).replace('{;', '{')
    css = re.sub(r'[^{}]+\{\s*\}', '', css)  # пустые правила
    return css

# ---------- HTML Zero-блока ----------
def clean_text(h):
    h = re.sub(r"\s(?:field|data-[a-z-]+)=(['\"]).*?\1", '', h)
    return h.strip()

def conv_zero(rid, blk):
    name = NAMES[rid]
    elems, emap, i = [], {}, 0
    for m in re.finditer(r"<div class='t396__elem[^']*'([^>]*)>", blk):
        attrs = m.group(1)
        end = match_div(blk, m.start())
        inner = blk[m.end():end - 6]
        eid = re.search(r"data-elem-id='(\d+)'", attrs).group(1)
        etype = re.search(r"data-elem-type='([a-z]+)'", attrs).group(1)
        i += 1
        cls = 'e%d' % i
        emap[eid] = cls
        extra = ''
        a = re.search(r'data-animate-style="([^"]+)"', attrs)
        if a: extra += ' data-anim="%s"' % a.group(1)
        p = re.search(r'data-animate-prx-s="(\d+)"', attrs)
        if p and 'data-animate-prx="scroll"' in attrs: extra += ' data-prx="%s"' % p.group(1)
        if etype == 'text':
            t = re.search(r"(?s)<(\w+)[^>]*class=['\"]tn-atom['\"][^>]*>(.*)</\1>", inner)
            if not t:
                print('WARN text atom not parsed in', rid, eid, inner[:200]); body = '<div class="atom"></div>'
            else:
                tag = t.group(1)
                body = '<%s class="atom">%s</%s>' % (tag, clean_text(t.group(2)), tag)
        elif etype == 'image':
            s = re.search(r"data-original='([^']+)'", inner).group(1)
            body = '<div class="atom"><img class="atom__img" src="%s" alt="" loading="lazy"></div>' % s
        elif etype == 'shape':
            s = re.search(r'data-original="([^"]+)"', inner)
            if s:
                body = '<div class="atom bgimg" role="img" style="background-image:url(\'%s\')"></div>' % s.group(1)
            else:
                body = '<div class="atom"></div>'
        elif etype == 'button':
            href = re.search(r'href="([^"]*)"', inner).group(1)
            tgt = re.search(r'target="([^"]*)"', inner)
            txt = re.search(r'(?s)tn-atom__button-text">(.*?)</span>', inner).group(1).strip()
            ext = ' target="_blank" rel="noopener"' if (tgt and tgt.group(1) == '_blank') else ''
            body = '<a class="atom" href="%s"%s><span class="btn__c"><span class="btn__t">%s</span></span><span class="btn__b"></span></a>' % (link_href(href), ext, txt)
        else:
            body = '<!-- unknown %s -->' % etype
        elems.append('    <div class="el %s" data-type="%s"%s>%s</div>' % (cls, etype, extra, body))
    ab = re.search(r'<div class="t396__artboard"([^>]*)>', blk).group(1)
    h1200 = re.search(r'data-artboard-height="([\d.]+)"', ab).group(1)
    h360 = re.search(r'data-artboard-height-res-360="([\d.]+)"', ab).group(1)
    vh = ' data-vh="1"' if 'height_vh="100"' in ab else ''
    out = ('<section class="zb" id="%s" data-h="%s" data-h-m="%s"%s>\n  <div class="ab">\n    <div class="ab__bg"></div>\n%s\n  </div>\n</section>'
           % (name, h1200, h360, vh, '\n'.join(elems)))
    css = conv_css(''.join(re.findall(r'(?s)<style[^>]*>(.*?)</style>', blk)), rid, emap)
    if vh:
        css = css.replace('100vh', 'var(--vh-h,100vh)')
    return out, css

# ---------- сборка ----------
parts, zcss, missing = [], [], []
for rid, typ, blk in blocks():
    if typ == '396':
        h, c = conv_zero(rid, blk)
        parts.append(h); zcss.append('/* %s */\n%s' % (NAMES[rid], c))
    else:
        f = os.path.join(TOOLS, 'blocks', rid + '.html')
        if os.path.exists(f):
            parts.append(open(f, encoding='utf-8').read().strip())
        else:
            parts.append('<!-- TODO %s T%s -->' % (rid, typ)); missing.append('%s T%s' % (rid, typ))

os.makedirs(os.path.join(TOOLS, 'out'), exist_ok=True)
open(os.path.join(TOOLS, 'out', 'zero.css'), 'w', encoding='utf-8').write('\n'.join(zcss))
open(os.path.join(TOOLS, 'out', 'body.html'), 'w', encoding='utf-8').write('\n\n'.join(parts))

# базовые правила Zero из CSS страницы — для ревизии
pc = open(PAGECSS, encoding='utf-8').read()
base = [r for r in re.findall(r'[^{}]+\{[^{}]*\}', pc) if re.search(r'\.t396|\.tn-elem|\.tn-atom', r)]
open(os.path.join(TOOLS, 'out', 'tilda_zero_base.css'), 'w', encoding='utf-8').write('\n'.join(base))
head = open(os.path.join(TOOLS, 'head.html'), encoding='utf-8').read()
extra_js = '<script src="js/main.js" defer></script>\n' if os.path.exists(os.path.join(OUT, 'js', 'main.js')) else ''
open(os.path.join(OUT, 'index.html'), 'w', encoding='utf-8').write(head + '\n\n'.join(parts) + '\n' + extra_js + '</body>\n</html>\n')
blocks_css = os.path.join(TOOLS, 'blocks.css')
bcss = open(blocks_css, encoding='utf-8').read() if os.path.exists(blocks_css) else ''
base_css = open(os.path.join(TOOLS, 'base.css'), encoding='utf-8').read()
open(os.path.join(OUT, 'css', 'style.css'), 'w', encoding='utf-8').write(base_css + '\n' + bcss + '\n/* ===== Zero-блоки (сгенерировано) ===== */\n' + '\n'.join(zcss) + '\n')
print('zero blocks:', len(zcss), '| zero.css chars:', sum(map(len, zcss)), '| base rules:', len(base))
print('TODO blocks:', missing)
