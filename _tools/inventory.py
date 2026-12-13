import re, json, sys, io, importlib.util
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
print('python', sys.version.split()[0], '| lxml:', bool(importlib.util.find_spec('lxml')), '| bs4:', bool(importlib.util.find_spec('bs4')))
src = open(r'd:\anara-deploy\index.html', encoding='utf-8').read()
starts = [m.start() for m in re.finditer(r'<div id="rec\d+" class="r t-rec', src)]
starts.append(src.find('<!--/allrecords-->') if '<!--/allrecords-->' in src else len(src))
for a, b in zip(starts, starts[1:]):
    blk = src[a:b]
    rid = re.search(r'id="(rec\d+)"', blk).group(1)
    typ = re.search(r'data-record-type="(\d+)"', blk).group(1)
    types = re.findall(r"data-elem-type='([a-z]+)'", blk)
    cnt = {t: types.count(t) for t in sorted(set(types))}
    styles = sum(len(s) for s in re.findall(r'(?s)<style[^>]*>(.*?)</style>', blk))
    text = re.sub(r'(?s)<(script|style).*?</\1>', ' ', blk)
    text = re.sub(r'<[^>]+>', ' ', text)
    text = re.sub(r'\s+', ' ', text).strip()[:90]
    print(f'{rid:15} T{typ:5} len={len(blk):6} css={styles:6} elems={cnt} | {text}')
