import re, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
src = open(r'd:\anara-deploy\index.html', encoding='utf-8').read()
for m in re.finditer(r'<div class="t396__artboard"([^>]*)>', src):
    print(m.group(1).strip())
print('--- container values:', sorted(set(re.findall(r'data-field-container(?:-res-\d+)?-value="([^"]+)"', src))))
print('--- axisx:', sorted(set(re.findall(r'data-field-axisx(?:-res-\d+)?-value="([^"]+)"', src))))
print('--- axisy:', sorted(set(re.findall(r'data-field-axisy(?:-res-\d+)?-value="([^"]+)"', src))))
print('--- units:', sorted(set(re.findall(r'data-field-(?:top|left|width|height)units(?:-res-\d+)?-value="([^"]+)"', src))))
print('--- animate attrs:', sorted(set(re.findall(r'(data-animate-[a-z-]+)=', src))))
lefts = set()
for s in re.findall(r'(?s)<style[^>]*>(.*?)</style>', src):
    for v in re.findall(r'(?:left|top):([^;]+);', s):
        lefts.add(re.sub(r'-?\d+(\.\d+)?px', 'Npx', v))
print('--- left/top patterns:', sorted(lefts))
print('--- --t-text-font defs:', set(re.findall(r'--t-(?:text|headline)-font:([^;}]+)', src + open(r'd:\anara-deploy\css\tilda-blocks-page106246926.min.css', encoding='utf-8').read())))
