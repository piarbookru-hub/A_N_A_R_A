# python reccss.py rec1764144021  -> только правила, относящиеся к блоку (#recID ...)
import re, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
src = open(r'd:\anara-deploy\index.html', encoding='utf-8').read()
def match_div(s, start):
    depth = 0
    for m in re.finditer(r'<div\b|</div>', s[start:]):
        depth += 1 if m.group(0) == '<div' else -1
        if depth == 0: return start + m.end()
rid = sys.argv[1]
a = src.index('<div id="%s"' % rid); blk = src[a:match_div(src, a)]
css = '\n'.join(re.findall(r'(?s)<style[^>]*>(.*?)</style>', blk))
media = None; out = []
for m in re.finditer(r'(@media[^{]+)\{|([^{}]+)\{([^{}]*)\}|\}', css):
    if m.group(1): media = m.group(1).strip()
    elif m.group(2) is not None:
        s = m.group(2).strip()
        if '#' + rid in s:
            out.append(('%s { %s{%s} }' % (media, s, m.group(3))) if media else '%s{%s}' % (s, m.group(3)))
    else: media = None
print('\n'.join(out).replace('#' + rid, '#R'))
