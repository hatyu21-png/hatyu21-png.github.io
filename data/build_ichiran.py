"""Build ichiran.html: a list of every page (h1 + description), so pages
without an entrance on the top tree can still be reached.
Uses kangae.html as the look template. Run: python3 -I data/build_ichiran.py ."""
import glob, html, os, re, sys, runpy
site = sys.argv[1] if len(sys.argv) > 1 else '.'
here = os.path.dirname(os.path.abspath(__file__))
TODAY = '2026年12月13日'
BASE = 'https://hatyu21-png.github.io/'
# order: tree order first, then the rest
ORDER = ['shindan.html', 'annai.html', 'shikaku.html', 'horidashi.html', 'komarigoto.html', 'kiki.html',
         'ideas.html', 'nagare.html', 'mawaru.html', 'kangae.html', 'yokkyu.html', 'seikou.html']
tpl = open(os.path.join(site, 'kangae.html'), encoding='utf-8').read()
pages = []
for f in sorted(glob.glob(os.path.join(site, '*.html'))):
    n = os.path.basename(f)
    if n in ('index.html', 'ichiran.html'):
        continue
    s = open(f, encoding='utf-8').read()
    h1 = re.search(r'<h1[^>]*>([\s\S]*?)</h1>', s)
    d = re.search(r'<meta name="description" content="([^"]*)"', s)
    title = re.sub(r'<[^>]+>', '', h1.group(1)).strip() if h1 else n
    desc = html.unescape(d.group(1)) if d else ''
    desc = re.split(r'(?<=。)', desc)[0]
    pages.append((ORDER.index(n) if n in ORDER else 100, title, n, desc))
pages.sort(key=lambda x: (x[0], x[1]))
items = ''.join(f'<li><a href="{n}"><b>{html.escape(t)}</b></a><br><span>{html.escape(d)}</span></li>\n' for _, t, n, d in pages)
TITLE = 'ページの一覧'
DESC = 'はじめて福業ナビのすべてのページを、ひとことの説明つきで並べた一覧です。'
head = tpl[:tpl.index('</head>')]
head = re.sub(r'<script type="application/ld\+json"[\s\S]*?</script>\n?', '', head)
head = re.sub(r'<title>[\s\S]*?</title>', f'<title>{TITLE}｜はじめて福業ナビ</title>', head)
head = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{DESC}">', head)
head = re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{BASE}ichiran.html">', head)
head = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{TITLE}">', head)
head = re.sub(r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{BASE}ichiran.html">', head)
head = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{DESC}">', head)
head = head.replace('<meta property="og:type" content="article">', '<meta property="og:type" content="website">')
CSS = '/* ICHIRAN */.ichiran{list-style:none;padding:0;margin:0}.ichiran li{padding:14px 0;border-bottom:1px solid var(--line,#d8e2f0)}.ichiran a{font-size:18px}.ichiran span{color:var(--sub);font-size:15px}'
head = head.replace('</style>', CSS + '</style>', 1)
body_start = tpl[tpl.index('</head>'):tpl.index('<header class="band">')]
header = (f'<header class="band"><div class="wrap">\n<a class="tab" href="./" style="text-decoration:none">はじめて福業ナビ</a>\n'
          f'<h1>{TITLE}</h1>\n<p class="lede">このサイトのすべてのページです。トップの木に入口がないページも、ここから行けます。</p>\n'
          f'<p class="meta">最終確認 {TODAY} ・ {len(pages)}ページ</p>\n</div></header>\n')
main = f'<main>\n<section class="band sec" id="all"><div class="wrap">\n<ul class="ichiran">\n{items}</ul>\n<p style="margin-top:18px"><a href="./">トップの木へもどる</a></p>\n</div></section>\n</main>'
tail = tpl[tpl.index('</main>') + len('</main>'):]
tail = re.sub(r'\d{4}年\d{1,2}月\d{1,2}日更新', f'{TODAY}更新', tail, count=1)
out = head + body_start + header + main + tail
path = os.path.join(site, 'ichiran.html')
open(path, 'w', encoding='utf-8').write(out)
runpy.run_path(os.path.join(here, 'simple.py'))['apply'](path)
print(len(pages), 'pages listed')
