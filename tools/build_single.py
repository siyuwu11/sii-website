"""Packs the one-document site into ONE self-contained .html file (CSS, JS, fonts, images and videos inlined).
Use it to send the site as a single file that opens offline.
Run: python3 tools/build_single.py <spa folder from build_spa.py> <output .html>
"""
import base64
import re
import sys
from pathlib import Path

SRC = Path(sys.argv[1]).resolve()
OUT = Path(sys.argv[2]).resolve()
MIME = {'.jpg': 'image/jpeg', '.png': 'image/png', '.svg': 'image/svg+xml', '.mp4': 'video/mp4',
        '.woff2': 'font/woff2', '.ttf': 'font/ttf'}
cache = {}


def data_uri(rel):
    if rel not in cache:
        f = SRC / rel
        cache[rel] = f'data:{MIME[f.suffix]};base64,' + base64.b64encode(f.read_bytes()).decode()
    return cache[rel]


ASSET = re.compile(r'assets/[\w./-]+\.(?:jpg|png|svg|mp4|woff2|ttf)')


def inline_assets(text):
    return ASSET.sub(lambda m: data_uri(m.group(0)), text)


html = (SRC / 'index.html').read_text()
css = (SRC / 'assets/css/site.css').read_text()
css = re.sub(r"url\(['\"]?\.\./([\w./-]+)['\"]?\)", lambda m: f"url('{data_uri('assets/' + m.group(1))}')", css)
js = inline_assets((SRC / 'assets/js/site.js').read_text())

html = re.sub(r'<link rel="preload"[^>]*>\n?', '', html)
html = re.sub(r'<link rel="stylesheet" href="assets/css/site.css">', lambda m: '<style>\n' + css + '\n</style>', html)
# Phones (iOS Safari, WeChat) will not play a video from a data: URI, so turn each one into a blob: URL before site.js reads it
BLOB = """<script>
document.querySelectorAll('[data-src^="data:video"],[data-src-m^="data:video"]').forEach(v => {
  for (const k of ['src', 'srcM']) {
    const d = v.dataset[k]; if (!d || !d.startsWith('data:video')) continue
    const bin = atob(d.slice(d.indexOf(',') + 1)), u = new Uint8Array(bin.length)
    for (let i = 0; i < bin.length; i++) u[i] = bin.charCodeAt(i)
    v.dataset[k] = URL.createObjectURL(new Blob([u], { type: 'video/mp4' }))
  }
})
</script>
"""
html = html.replace('<script src="assets/js/site.js"></script>', BLOB + '<script>\n' + js.replace('</script', '<\\/script') + '\n</script>')
html = inline_assets(html)
assert 'assets/' not in html.replace('data:', ''), [m for m in re.findall(r'assets/[^"\')\s]+', html)][:5]
OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(html)
print('wrote', OUT, round(len(html) / 1e6, 1), 'MB')
