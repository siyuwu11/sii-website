"""Builds a one-document copy of the site for hosts that serve a single page (such as the claude.ai preview).
All five pages go into one index.html as <div class="view"> blocks; site.js shows one per hash
(#index, #challenges, #research, #about; no hash = home). Assets are copied unchanged.
Run: python3 tools/build_spa.py <output folder>
"""
import re
import shutil
import sys
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent / 'site'
OUT = Path(sys.argv[1]).resolve()
PAGES = [('home', 'index.html'), ('index', 'the-index.html'), ('challenges', 'challenges.html'),
         ('research', 'research.html'), ('about', 'about.html')]
ROUTE = {f: k for k, f in PAGES}


def main_of(html):
    i = html.index('<main id="main">') + len('<main id="main">')
    return html[i:html.index('</main>', i)]


def relink(s):
    return re.sub(r'href="(index|the-index|challenges|research|about)\.html"',
                  lambda m: f'href="#{ROUTE[m.group(1) + ".html"]}"', s)


home = (SITE / 'index.html').read_text()
head = home[:home.index('<main id="main">')]
views = ''.join(f'\n<div class="view" data-view="{k}">{relink(main_of((SITE / f).read_text()))}</div>\n' for k, f in PAGES)
doc = head + '<main id="main">' + views + '</main>\n<script src="assets/js/site.js"></script>\n</body>\n</html>\n'

if OUT.exists():
    shutil.rmtree(OUT)
shutil.copytree(SITE / 'assets', OUT / 'assets', ignore=shutil.ignore_patterns('.DS_Store'))
(OUT / 'index.html').write_text(doc)
print('wrote', OUT / 'index.html', len(doc))
