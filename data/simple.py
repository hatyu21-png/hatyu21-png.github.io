#!/usr/bin/env python3
"""Make a built page simple to look at: one-line point per page and section, details folded behind 「くわしく見る」.
All text stays in the HTML (inside <details>), so search engines and AI can still read it.
Usage: python3 -I data/simple.py SITE_DIR [page.html ...]   (builders call apply() themselves)
"""
import os, re, sys
LEDE = {
 'index.html': 'まじめにコツコツやりたい人が、だまされずに一歩ずつ進むための場所です。',
 'komarigoto.html': '副業とAIまわりの困り事を毎日集めて、分析しています。',
 'shikaku.html': '資格や得意なことから、向いている副業サイトを選べます。',
 'kiki.html': '「必ずもうかる」という話の多くは、お金をだまし取る入口です。',
 'horidashi.html': '検索の上に出にくい、信頼できるページを紹介します。',
 'nagare.html': '「稼げる」と発信する人は、読む人がもうからなくても報酬を得られることがあります。',
 'ideas.html': 'アプリを作れるけれど、何を作るか思いつかない人のためのアイデア帳です。',
 'annai.html': '副業を始める前に知っておきたいことと、困ったときの相談先をまとめました。',
}
OUTER_TITLE = {('index.html', 'now'): '今月の数字'}
KEEP = object()  # section stays open
POINT = {
 'index.html': {
  'now': 'AI講座を含むビジネス講座の相談は5年で約3倍になり、SNS型投資詐欺の被害額は2026年上半期で797.9億円（暫定値）です。',
  'real': '始める前の不安は「安定して稼げるか」が1位で、やめた理由の1位は「本業が忙しい」です。',
  'choose': '資格や得意なことから、向いている副業サイトを選べます。',
  'report': '副業とAIまわりの困り事を毎日集めて、分析しています。',
  'scam': '「AIで簡単に稼げる」は、多くの場合、高額な契約や入金への入口です。',
  'kiki': '投資詐欺の見分け方と、合法な取引にもある損失のリスクをまとめています。',
  'start': '会社のルール、税金（年20万円）、働く時間の3つを先に確かめます。',
  'ai': 'AIは時間を少し生み出せますが、収入を約束するものではありません。',
  'send': '広告だと分かるように書き、根拠のない「稼げる」は書かないことです。',
  'connect': '相談先は、公的な窓口だけを紹介しています。',
  'about': '「必ず稼げる」とは書かず、数字には出典と日付をつけています。',
  'faq': 'よく聞かれる質問に、出典つきで答えます。',
  'help': KEEP,
  'log': 'サイトの更新の記録です。',
  'sources': 'このページの数字の出典です。',
 },
 'komarigoto.html': {'latest': KEEP, 'age': KEEP, 'trend': '分類ごとの件数の移り変わりです。', 'log': 'これまでの日ごとの記録です。', 'how': '集め方の説明です。'},
 'shikaku.html': {'type': KEEP, 'keep': '1万円の売上で手元に残る額は、サイトの手数料しだいで変わります。', 'qual': '資格ごとの使い方の例です。資格があれば必ず仕事が取れるわけではありません。', 'svc': 'サイトごとの手数料と、気をつけることです。', 'how': 'このページの作り方です。'},
 'kiki.html': {'news': '国や公的機関が出した最近の注意です。', 'stop': KEEP, 'sns': '金融庁は、非公開のチャットや偽のアプリに誘う手口を挙げています。', 'fx': 'レバレッジ取引は合法な取引でも、預けた額以上の損が出ることがあります。', 'ask': KEEP},
 'horidashi.html': {'list': KEEP, 'policy': 'お金をもらって載せることはせず、広告や紹介リンクも入れません。'},
 'ideas.html': {'list': KEEP, 'before': KEEP, 'how': 'だれでも読めるページから集め、投稿した人の名前は載せていません。', 'faq': 'よく聞かれる質問への答えです。'},
 'nagare.html': {
  'flow': '紹介する人は、読む人がもうかったかどうかに関係なく報酬を受け取れることがあります。',
  'loss': '欧州では、CFD（為替の証拠金取引を含む）で個人口座の74〜89%が損をしていました（2018年）。',
  'product': '損をした人が多い商品がある一方、日本では公表されていない数字も多くあります。',
  'method': '短い期間の売り買いと、分散した長期の積立では、結果が大きく違います。',
  'creator': 'アフィリエイトをしている人の30.3%は、収入がありません。',
  'stema': '広告を隠した表示は、2023年10月から景品表示法違反です。',
  'check': KEEP, 'faq': 'よく聞かれる質問への答えです。'},
}
DOORS = [('<b>だまされないために</b>', '<b>詐欺に注意</b>'), ('<b>相談先とつながる</b>', '<b>相談先</b>')]
CSS = '''
/* SIMPLE: fewer colors and decorations, more space */
header.band{background:var(--bg)!important;color:var(--ink)!important}
header.band h1,header.band .lede{color:var(--ink)!important}
.band.sec{background:transparent!important;border-top:1px solid var(--rule)}
.band{padding-top:36px;padding-bottom:36px}
.item,.card,.pick,.mnode,.stop div,.type,.stat,.hero,.notice,.ck li,.alerts li,.lev,.marr,.teaser div,.check,.pair,.pct .box{background:var(--paper)!important;border:1px solid var(--rule)!important;box-shadow:none!important;border-radius:12px!important}
.dot{background:transparent!important;color:var(--slate)!important}
.dot.r,.door.warn .dot{color:var(--red)!important}
.tag{background:transparent!important;border:1px solid var(--rule);color:var(--sub)!important}
.sign{transform:translate(-50%,-50%)!important;box-shadow:none!important;border-width:2px!important}
.door{border-width:2px!important}
.door small{display:none}
.ck .n{background:var(--panel)!important}
p.point{font-size:18px;font-weight:700;line-height:1.6;margin:6px 0 0;max-width:40em}
header .lede{font-size:20px;font-weight:700}
details.more{margin-top:14px}
details.more>summary{display:inline-flex;align-items:center;gap:6px;cursor:pointer;color:var(--slate);font-weight:700;padding:8px 14px;border:1px solid var(--rule);border-radius:999px;list-style:none}
details.more>summary::-webkit-details-marker{display:none}
details.more>summary::after{content:"＋"}
details.more[open]>summary::after{content:"－"}
details.more[open]>summary{margin-bottom:14px}
details.more .wrap.inner{padding:0;max-width:none}
details.about-page{margin-top:10px}
details.about-page>summary{cursor:pointer;color:var(--sub);font-size:15px}
'''
VISITS = '<p class="visits" data-visits hidden>今日 <b class="vt">―</b>人 ・ 12月12日からの合計 <b class="va">―</b>人</p>'
# Counts once per browser per day (Japan time) with the free Abacus counter (abacus.jasoncameron.dev).
# Only the page's request reaches it; no name, address or cookie. Shows nothing if the counter can't be reached.
VISITS_JS = '''<script>
(function(){
var els=document.querySelectorAll('[data-visits]');if(!els.length||!window.fetch)return;
var B='https://abacus.jasoncameron.dev/',NS='hatyu21-png-github-io';
var d=new Intl.DateTimeFormat('en-CA',{timeZone:'Asia/Tokyo'}).format(new Date()).replace(/-/g,'');
var seen=false;try{seen=localStorage.getItem('hfn-visit')===d}catch(e){}
var how=seen?'get':'hit';
function one(k){return fetch(B+how+'/'+NS+'/'+k).then(function(r){return r.ok?r.json():null}).then(function(j){return j&&typeof j.value==='number'?j.value:null}).catch(function(){return null})}
Promise.all([one('d'+d),one('total')]).then(function(v){
if(!seen&&v[0]!==null){try{localStorage.setItem('hfn-visit',d)}catch(e){}}
if(v[0]===null||v[1]===null)return;
els.forEach(function(x){x.querySelector('.vt').textContent=v[0].toLocaleString('ja-JP');x.querySelector('.va').textContent=v[1].toLocaleString('ja-JP');x.hidden=false});
});
})();
</script>'''
VISITS_CSS = '''
/* VISITS */
.visits{margin:8px 0 0;font-size:15px;color:var(--sub)}
.visits b{color:var(--ink);font-size:17px}
.map+.visits{text-align:center;margin:10px auto 0}
'''

# TITLE ART: a small hand-drawn picture beside each page's h1 (2026-12-12 「見本を作って」)
_K = 'stroke="var(--ink)" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round"'
TITLE_ART = {
 'index.html': f'<circle cx="32" cy="32" r="31" fill="var(--sky1)"/><rect x="28" y="34" width="8" height="18" rx="2" fill="var(--bark)" {_K}/><circle cx="32" cy="24" r="13" fill="var(--leaf1)" {_K}/><circle cx="21" cy="32" r="8" fill="var(--leaf2)" {_K}/><circle cx="43" cy="32" r="8" fill="var(--leaf2)" {_K}/><circle cx="36" cy="20" r="2.5" fill="var(--sun)"/>',
 'kiki.html': f'<circle cx="32" cy="32" r="31" fill="var(--coralsoft)"/><path d="M32 11 L49 17 V31 C49 42 41 50 32 54 C23 50 15 42 15 31 V17 Z" fill="var(--paper)" {_K}/><path d="M32 22 V35" stroke="var(--red)" stroke-width="5" stroke-linecap="round"/><circle cx="32" cy="43" r="3" fill="var(--red)"/>',
 'horidashi.html': f'<circle cx="32" cy="32" r="31" fill="var(--sunsoft)"/><path d="M20 26 L26 18 H38 L44 26 L32 48 Z" fill="var(--sky1)" {_K}/><path d="M20 26 H44 M26 18 L32 26 L38 18 M32 26 V48" fill="none" {_K}/><path d="M50 12 V20 M46 16 H54" stroke="var(--sun)" stroke-width="3" stroke-linecap="round"/><path d="M13 40 V46 M10 43 H16" stroke="var(--slate)" stroke-width="2.5" stroke-linecap="round"/>',
 'nagare.html': f'<circle cx="32" cy="32" r="31" fill="var(--panel)"/><circle cx="21" cy="40" r="9" fill="var(--sun)" {_K}/><circle cx="43" cy="24" r="9" fill="var(--sun)" {_K}/><path d="M24 22 C27 15 33 13 36 15" fill="none" {_K}/><path d="M33 12 L36 15 L32 18" fill="none" {_K}/><path d="M40 42 C37 49 31 51 28 49" fill="none" {_K}/><path d="M31 52 L28 49 L32 46" fill="none" {_K}/>',
 'komarigoto.html': f'<circle cx="32" cy="32" r="31" fill="var(--sky1)"/><path d="M12 16 H44 a4 4 0 0 1 4 4 V36 a4 4 0 0 1 -4 4 H26 L18 47 V40 H12 a4 4 0 0 1 -4 -4 V20 a4 4 0 0 1 4 -4 Z" fill="var(--paper)" {_K}/><text x="28" y="35" text-anchor="middle" font-size="20" font-weight="700" fill="var(--slate)">?</text><circle cx="46" cy="42" r="7" fill="var(--sunsoft)" {_K}/><path d="M51 47 L56 52" {_K}/>',
 'shikaku.html': f'<circle cx="32" cy="32" r="31" fill="var(--grass)"/><rect x="12" y="14" width="34" height="28" rx="3" fill="var(--paper)" {_K}/><path d="M18 22 H40 M18 28 H34 M18 34 H30" {_K}/><path d="M40 40 L37 53 L43 50 L49 53 L46 40" fill="var(--red)" {_K}/><circle cx="43" cy="38" r="7" fill="var(--sun)" {_K}/>',
 'ideas.html': f'<circle cx="32" cy="32" r="31" fill="var(--sunsoft)"/><path d="M32 13 C22 13 17 21 17 28 C17 34 21 37 24 41 V45 H40 V41 C43 37 47 34 47 28 C47 21 42 13 32 13 Z" fill="var(--sun)" {_K}/><rect x="25" y="45" width="14" height="7" rx="2" fill="var(--paper)" {_K}/><path d="M28 30 L32 35 L36 30" fill="none" {_K}/><path d="M8 26 H12 M52 26 H56 M13 10 L16 13 M51 10 L48 13" stroke="var(--slate)" stroke-width="2.5" stroke-linecap="round"/>',
 'annai.html': f'<circle cx="32" cy="32" r="31" fill="var(--sky1)"/><rect x="29" y="12" width="6" height="42" rx="2" fill="var(--bark)" {_K}/><path d="M14 17 H44 L51 23 L44 29 H14 Z" fill="var(--sun)" {_K}/><path d="M50 33 H20 L13 39 L20 45 H50 Z" fill="var(--paper)" {_K}/>',
}
TITLE_ART_CSS = """
/* TITLEART */
.title-row{display:flex;align-items:center;gap:16px}
.title-row h1{margin:0}
.title-art{flex:none;width:72px;height:72px}
@media(max-width:600px){.title-row{gap:12px}.title-art{width:52px;height:52px}}
"""
def add_title_art(s, name):
    if name not in TITLE_ART or 'class="title-art"' in s:
        return s
    m = re.search(r'<h1>[\s\S]*?</h1>', s)
    if not m:
        return s
    if '/* TITLEART */' not in s:
        s = s.replace('</style>', TITLE_ART_CSS + '</style>', 1)
        m = re.search(r'<h1>[\s\S]*?</h1>', s)
    svg = f'<svg class="title-art" viewBox="0 0 64 64" aria-hidden="true" focusable="false">{TITLE_ART[name]}</svg>'
    return s[:m.start()] + f'<div class="title-row">{svg}{m.group(0)}</div>' + s[m.end():]
def add_visits(s, name):
    if 'data-visits' in s:
        return s
    if '/* VISITS */' not in s:
        s = s.replace('</style>', VISITS_CSS + '</style>', 1)
    s = re.sub(r'(<footer class="band"><div class="wrap"><p class="meta" style="margin:0">[\s\S]*?</p>)', lambda m: m.group(1) + VISITS, s, count=1)
    if name == 'index.html':
        s = s.replace('</svg></div>\n<nav class="entries"', '</svg></div>\n' + VISITS + '\n<nav class="entries"', 1)
    return s.replace('</body>', VISITS_JS + '\n</body>', 1)

# FOLD: every section shows only its title; tap the title to open it (2026-12-13 「題目だけ押して、詳細がわかる」)
FOLD_CSS = """
/* FOLD: titles only, tap to open */
nav[aria-label="ページ内の目次"]{display:none}
main>section.band{padding-top:0;padding-bottom:0;border-top:1px solid var(--rule)}
main>section.band:first-child{border-top:0}
details.fold>summary{list-style:none;cursor:pointer;display:flex;align-items:center;justify-content:space-between;gap:14px;padding:20px 0;min-height:44px}
details.fold>summary::-webkit-details-marker{display:none}
details.fold>summary h2{margin:0;font-size:clamp(20px,2.6vw,24px)}
details.fold>summary::after{content:"＋";flex:none;font-size:26px;line-height:1;color:var(--slate);font-weight:700}
details.fold[open]>summary::after{content:"－"}
details.fold>summary:hover h2{color:var(--slate)}
.fold-body{padding:0 0 28px}
.fold-body>p.point{margin-top:0}
"""
FOLD_JS = """<script>
(function(){function o(){var h=decodeURIComponent(location.hash.slice(1));if(!h)return;var e=document.getElementById(h);if(!e)return;var d=e.matches&&e.matches('details.fold')?e:e.querySelector&&e.querySelector('details.fold');if(d)d.open=true;var p=e.parentElement;while(p){if(p.tagName==='DETAILS')p.open=true;p=p.parentElement}e.scrollIntoView()}window.addEventListener('hashchange',o);o()})();
</script>"""
def add_fold(s):
    if 'class="fold"' in s:
        return s
    out = []; pos = 0; changed = False
    for m in re.finditer(r'(<section class="[^"]*" id="[^"]+"[^>]*>)([\s\S]*?)(</section>)', s):
        inner = m.group(2)
        w = re.match(r'\s*<div class="wrap[^"]*">', inner)
        h = re.search(r'<h2[^>]*>[\s\S]*?</h2>', inner)
        close = inner.rfind('</div>')
        if not w or not h or close < h.end():
            continue
        if inner[w.end():h.start()].strip() == '':
            body = inner[h.end():close]
            head = h.group(0)
        else:
            body = inner[w.end():h.start()] + inner[h.end():close]
            head = '<h2>' + re.sub(r'<[^>]+>', '', re.search(r'<h2[^>]*>([\s\S]*?)</h2>', h.group(0)).group(1)) + '</h2>'
        more = '<details class="more"><summary>くわしく見る</summary>'
        if more in body:
            i = body.index(more); j = body.rindex('</details>')
            body = body[:i] + body[i + len(more):j] + body[j + len('</details>'):]
        new_inner = inner[:w.end()] + f'\n<details class="fold"><summary>{head}</summary><div class="fold-body">' + body + '</div></details>\n' + inner[close:]
        out.append(s[pos:m.start(2)]); out.append(new_inner); pos = m.end(2); changed = True
    if not changed:
        return s
    out.append(s[pos:]); s = ''.join(out)
    if '/* FOLD:' not in s:
        s = s.replace('</style>', FOLD_CSS + '</style>', 1)
    return s.replace('</body>', FOLD_JS + '\n</body>', 1)
PHRASE = '/* PHRASE: break Japanese headings between phrases */h1,h2,h3,summary{word-break:auto-phrase}'
def add_phrase(s):
    if '/* PHRASE:' in s:
        return s
    return s.replace('</style>', PHRASE + '</style>', 1)

# SEO/AI: breadcrumb and page data for search engines and AI answer engines (no personal info)
SITE_URL = 'https://hatyu21-png.github.io/'
def page_date(s):
    ds = []
    f = re.search(r'<footer[\s\S]*?</footer>', s)
    for y, m, d in re.findall(r'(\d{4})年(\d{1,2})月(\d{1,2})日更新', f.group(0) if f else ''):
        ds.append('%s-%02d-%02d' % (y, int(m), int(d)))
    ds += re.findall(r'"dateModified":\s*"(\d{4}-\d{2}-\d{2})"', s)
    return max(ds) if ds else None
def add_seo(s, name):
    import json
    if 'name="twitter:card"' not in s:
        s = s.replace('</head>', '<meta name="twitter:card" content="summary">\n</head>', 1)
    if name == 'index.html' or 'data-seo' in s:
        return s
    h1 = re.search(r'<h1[^>]*>([\s\S]*?)</h1>', s)
    title = re.sub(r'<[^>]+>', '', h1.group(1)).strip() if h1 else name
    url = SITE_URL + name
    blocks = [{"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "はじめて福業ナビ", "item": SITE_URL},
        {"@type": "ListItem", "position": 2, "name": title, "item": url}]}]
    if not re.search(r'"@type":\s*"(WebPage|CollectionPage|Article)"', s):
        t = re.search(r'<title>([\s\S]*?)</title>', s)
        d = re.search(r'<meta name="description" content="([^"]*)"', s)
        wp = {"@context": "https://schema.org", "@type": "WebPage", "name": t.group(1) if t else title,
              "url": url, "inLanguage": "ja",
              "isPartOf": {"@type": "WebSite", "name": "はじめて福業ナビ", "url": SITE_URL}}
        if d: wp["description"] = d.group(1)
        dm = page_date(s)
        if dm: wp["dateModified"] = dm
        blocks.append(wp)
    j = json.dumps(blocks, ensure_ascii=False).replace('</', '<\\/')
    return s.replace('</head>', f'<script type="application/ld+json" data-seo>{j}</script>\n</head>', 1)

POLICY_LINKS = ' ・ <a href="privacy.html">プライバシー</a> ・ <a href="menseki.html">注意書き</a>'
def add_policy_links(s):
    """Put links to privacy.html and menseki.html in the footer's first meta line (once)."""
    m = re.search(r'<footer[\s\S]*?</footer>', s)
    if not m or 'href="privacy.html"' in m.group(0):
        return s
    f = m.group(0)
    pm = re.search(r'(<p class="meta"[^>]*>[\s\S]*?)(</p>)', f)
    if not pm:
        return s
    f2 = f[:pm.start()] + pm.group(1) + POLICY_LINKS + pm.group(2) + f[pm.end():]
    return s[:m.start()] + f2 + s[m.end():]

def apply(path):
    name = os.path.basename(path)
    s = open(path, encoding='utf-8').read()
    if '<!-- simple -->' in s:
        t = add_policy_links(add_seo(add_phrase(add_fold(add_title_art(add_visits(s, name), name))), name))
        if t != s:
            open(path, 'w', encoding='utf-8').write(t)
        return False
    if '/* SIMPLE:' not in s:
        s = s.replace('</style>', CSS + '</style>', 1)
    m = re.search(r'<p class="lede">([\s\S]*?)</p>', s)
    if m and name in LEDE:
        s = s[:m.start()] + f'<p class="lede">{LEDE[name]}</p>\n<details class="about-page"><summary>このページについて</summary><p>{m.group(1)}</p></details>' + s[m.end():]
    for sid, point in POINT.get(name, {}).items():
        sm = re.search(r'<section class="[^"]*" id="%s"[^>]*>' % re.escape(sid), s)
        if not sm or point is KEEP:
            continue
        start = sm.end()
        end = s.index('</section>', start)
        inner = s[start:end]
        h = re.search(r'</h2>', inner)
        close = inner.rfind('</div>')
        if not h or close < h.end():
            continue
        wm = re.match(r'\s*<div class="([^"]*)">', inner)
        if wm and inner[wm.end():h.start()].strip().startswith('<h2'):
            body = inner[h.end():close]
            new_inner = inner[:h.end()] + f'\n<p class="point">{point}</p>\n<details class="more"><summary>くわしく見る</summary>{body}</details>\n' + inner[close:]
        elif wm:
            # heading sits deeper (a grid or a hero): put a plain heading on top and fold the whole block
            title = OUTER_TITLE.get((name, sid), re.sub(r'<[^>]+>', '', re.search(r'<h2[^>]*>([\s\S]*?)</h2>', inner).group(1)))
            body = inner[wm.end():close]
            new_inner = (inner[:wm.start()] + '\n<div class="wrap">' + f'<h2>{title}</h2>\n<p class="point">{point}</p>\n'
                         + f'<details class="more"><summary>くわしく見る</summary><div class="{wm.group(1)} inner">{body}</div></details>\n' + inner[close:])
        else:
            continue
        s = s[:start] + new_inner + s[end:]
    if name == 'index.html':
        for a, b in DOORS:
            s = s.replace(a, b)
    s = add_phrase(s)
    s = s.replace('</body>', '<!-- simple -->\n</body>', 1)
    s = add_policy_links(add_seo(add_fold(add_title_art(add_visits(s, name), name)), name))
    open(path, 'w', encoding='utf-8').write(s)
    return True
if __name__ == '__main__':
    site = sys.argv[1]
    for f in (sys.argv[2:] or list(LEDE)):
        print(f, apply(os.path.join(site, f)))
