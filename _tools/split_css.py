import re, os, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
D = r'd:\anara-deploy\css'
files = ['tilda-blocks-page106246926.min.css','tilda-grid-3.0.min.css','tilda-menusub-1.1.min.css','tilda-menu-burger-1.0.min.css','tilda-cards-1.0.min.css','tilda-slds-1.4.min.css','tilda-feed-1.1.min.css','tilda-cover-1.0.min.css','tilda-popup-1.1.min.css','tilda-zoom-2.0.min.css','tilda-animation-2.0.min.css']
css = ''
for f in files: css += '\n/*FILE ' + f + '*/\n' + open(os.path.join(D, f), encoding='utf-8').read()
# разбор на правила с учётом @media
tokens = []
i = 0; media = None
for m in re.finditer(r'(@media[^{]+)\{|([^{}]+)\{([^{}]*)\}|\}', css):
    if m.group(1): media = m.group(1).strip()
    elif m.group(2) is not None: tokens.append((media, m.group(2).strip(), m.group(3)))
    else: media = None
keys = {'t886':r'\.t886','t1272':r'\.t1272|\.t-menu-base|\.tmenu-mobile|\.t-menu__','t451':r'\.t451|\.t-menuburger|\.t-sociallinks','t1148':r'\.t1148','t983':r'\.t983','t547':r'\.t547','t550':r'\.t550','t688':r'\.t688','t561':r'\.t561','t457':r'\.t457','slds':r'\.t-slds','btn':r'\.t-btn|\.t-btnflex','text':r'\.t-(?:title|descr|text|name|heading|uptitle)','grid':r'\.t-container|\.t-col|\.t-row|\.t-width|\.t-prefix|\.t-align|\.t-section__','feed':r'\.t-feed','cards':r'\.t-card'}
out = os.path.join(r'd:\anara-deploy\АРИНА_2\_tools\out','tilda')
os.makedirs(out, exist_ok=True)
for k, rx in keys.items():
    rows = [(md, s, b) for md, s, b in tokens if re.search(rx, s)]
    with open(os.path.join(out, k + '.css'), 'w', encoding='utf-8') as fh:
        for md, s, b in rows: fh.write(('%s { %s{%s} }' % (md, s, b) if md else '%s{%s}' % (s, b)) + '\n')
    print(f'{k:6} rules={len(rows):4} chars={sum(len(s)+len(b) for _, s, b in rows)}')
