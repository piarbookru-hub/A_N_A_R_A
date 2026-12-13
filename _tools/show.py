# python show.py rec1764144021 [maxchars]
import re, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
sys.path.insert(0, r'd:\anara-deploy\АРИНА_2\_tools')
src = open(r'd:\anara-deploy\index.html', encoding='utf-8').read()
def match_div(s, start):
    depth = 0
    for m in re.finditer(r'<div\b|</div>', s[start:]):
        depth += 1 if m.group(0) == '<div' else -1
        if depth == 0: return start + m.end()
rid = sys.argv[1]; mx = int(sys.argv[2]) if len(sys.argv) > 2 else 20000
a = src.index('<div id="%s"' % rid); blk = src[a:match_div(src, a)]
styles = re.findall(r'(?s)<style[^>]*>(.*?)</style>', blk)
h = re.sub(r'(?s)<script.*?</script>|<style.*?</style>', '', blk)
h = re.sub(r'<svg.*?</svg>', '<svg/>', h, flags=re.S)
h = re.sub(r'\s+', ' ', h)
print('=== HTML ===\n' + h[:mx])
print('=== INLINE CSS ===\n' + '\n'.join(styles)[:mx])
