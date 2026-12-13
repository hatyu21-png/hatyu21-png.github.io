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
rows.sort()
out = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for _, loc, d in rows:
    out.append(f'  <url><loc>{loc}</loc>' + (f'<lastmod>{d}</lastmod>' if d else '') + '</url>')
out.append('</urlset>')
open(os.path.join(site, 'sitemap.xml'), 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print(len(rows), 'pages')
