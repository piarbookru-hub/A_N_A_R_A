import re, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
src = open(r'd:\anara-deploy\index.html', encoding='utf-8').read()
seen = {}
for m in re.finditer(r"<div class='t396__elem[^>]*data-elem-type='([a-z]+)'[^>]*>(.*?)</div>\s*(?=<div class='t396__elem|</div>\s*</div>)", src, re.S):
    t = m.group(1)
    seen.setdefault(t, [])
    if len(seen[t]) < 2:
        inner = re.sub(r'\s+', ' ', m.group(2))
        seen[t].append(inner[:700])
for t, v in seen.items():
    print('=====', t)
    for x in v: print(x); print('--')
print('===== carrier/filter samples')
for x in re.findall(r"<div class=\"t396__(?:carrier|filter)\"[^>]*>", src)[:4]: print(x)
print('===== data-animate-style values:', sorted(set(re.findall(r'data-animate-style="([^"]+)"', src))))
print('===== calc(N+N+N) contexts:')
for s in re.findall(r'(?s)<style[^>]*>(.*?)</style>', src):
    for x in re.findall(r'[^;{}]*calc\(-?\d+(?:\.\d+)?px \+[^;]+;', s)[:3]: print(x)
