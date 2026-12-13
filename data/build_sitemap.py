"""Build sitemap.xml from every page. lastmod is the page's own update date
(footer "YYYY年M月D日更新" or JSON-LD dateModified, whichever is later).
Run: python3 -I data/build_sitemap.py ."""
import glob, os, re, sys, runpy
site = sys.argv[1] if len(sys.argv) > 1 else '.'
page_date = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'simple.py'))['page_date']
BASE = 'https://hatyu21-png.github.io/'
rows = []
for f in sorted(glob.glob(os.path.join(site, '*.html'))):
    name = os.path.basename(f)
    s = open(f, encoding='utf-8').read()
    if 'name="robots" content="noindex' in s:
        continue
    loc = BASE if name == 'index.html' else BASE + name
    d = page_date(s)
    rows.append((0 if name == 'index.html' else 1, loc, d))
# language versions of the top page (built by data/build_i18n.py)
LANG_DIRS = [('en', 'en'), ('zh', 'zh-Hans'), ('ko', 'ko'), ('es', 'es'), ('pt', 'pt'), ('fr', 'fr'), ('hi', 'hi')]
ALT = [('ja', BASE)] + [(tag, BASE + d + '/') for d, tag in LANG_DIRS if os.path.exists(os.path.join(site, d, 'index.html'))]
for d, tag in LANG_DIRS:
    f = os.path.join(site, d, 'index.html')
    if os.path.exists(f):
        rows.append((0, BASE + d + '/', page_date(open(f, encoding='utf-8').read())))
rows.sort()
out = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
for _, loc, d in rows:
    alt = ''
    if len(ALT) > 1 and loc in [u for _, u in ALT]:
        alt = ''.join(f'<xhtml:link rel="alternate" hreflang="{t}" href="{u}"/>' for t, u in ALT) + f'<xhtml:link rel="alternate" hreflang="x-default" href="{BASE}"/>'
    out.append(f'  <url><loc>{loc}</loc>' + (f'<lastmod>{d}</lastmod>' if d else '') + alt + '</url>')
out.append('</urlset>')
open(os.path.join(site, 'sitemap.xml'), 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print(len(rows), 'pages')
