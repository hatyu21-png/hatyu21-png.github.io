#!/usr/bin/env python3
"""Build osusume.html (福業のおすすめ・PR). Referral (affiliate) links the site owner chose, clearly labelled as ads.
Usage: python3 -I data/build_osusume.py SITE_DIR      (OSUSUME_PREVIEW=1 shows sample cards)
Items come from data/osusume.json. The owner picks every item and signs up to the programs; Claude does neither.
Each card is labelled PR at its top and its link has rel="sponsored". No investment, FX, money-growing,
health supplement or "you can earn" course items. Order is never by referral fee.
"""
import sys, re, os, json, html
site = sys.argv[1]
PREVIEW = os.environ.get('OSUSUME_PREVIEW') == '1'
idx = open(os.path.join(site, 'index.html'), encoding='utf-8').read()
style = re.search(r'<style>([\s\S]*?)</style>', idx).group(1)
sprite = re.search(r'<svg width="0" height="0"[\s\S]*?</svg>', idx).group(0)
GA = re.search(r'<!-- Google tag \(gtag\.js\) -->[\s\S]*?</script>\s*<script>[\s\S]*?</script>\n', idx)
GA = GA.group(0) if GA else ''
CHECKED = '2026年12月16日'
e = html.escape
def a(u, t): return f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'
data = json.load(open(os.path.join(site, 'data', 'osusume.json'), encoding='utf-8'))
items = data['items']
if PREVIEW and not items:
    items = [
     {'pillar': 'mamoru', 'name': '（見本）詐欺の手口がわかる本', 'why': '（ここに、運営者がすすめる理由を書きます。実際に使った・読んだ物だけをのせます。）', 'care': '（ここに、合わない人や気をつけたい点を書きます。）', 'shop': '（お店の名前）', 'link': '#', 'checked': CHECKED},
     {'pillar': 'shiru', 'name': '（見本）自分を知るためのノート', 'why': '（すすめる理由）', 'care': '（気をつけたい点）', 'shop': '（お店の名前）', 'link': '#', 'checked': CHECKED},
     {'pillar': 'kurasu', 'name': '（見本）文字が大きく読める道具', 'why': '（すすめる理由）', 'care': '（気をつけたい点）', 'shop': '（お店の名前）', 'link': '#', 'checked': CHECKED},
    ]
BANNED = ('FX', '投資', '株', '暗号資産', '仮想通貨', 'サプリ', '稼げる')
for it in items:
    assert not any(b in it['name'] + it['why'] for b in BANNED), it['name']

S = {
 'caa_qa': ('https://www.caa.go.jp/policies/policy/representation/fair_labeling/faq/stealth_marketing/', '消費者庁「ステルスマーケティングに関するQ&A」'),
 'caa': ('https://www.caa.go.jp/policies/policy/representation/fair_labeling/stealth_marketing', '消費者庁「ステルスマーケティングは景品表示法違反となります。」'),
}
def src(*keys): return '出典：' + '、'.join(a(*S[k]) for k in keys)

style += '''
/* OSUSUME: */
.prbox{margin:0 0 14px;padding:12px 14px;border:3px solid var(--ink);background:var(--sunsoft);font-weight:700;line-height:1.7}
.prbox .prl,.card .prl{display:inline-block;margin-right:8px;padding:2px 8px;background:var(--ink);color:#fff;font-weight:700;font-size:14px;letter-spacing:.05em}
.cards{display:grid;gap:14px}
.card{border:3px solid var(--ink);background:var(--paper);padding:12px 14px}
.card h3{margin:6px 0 8px}
.card p{margin:0 0 8px}
.card .go{display:inline-block;min-height:44px;line-height:1.4;padding:10px 14px;border:2px solid var(--ink);background:#fff;color:var(--ink);font-weight:700;text-decoration:none}
.card .go:hover,.card .go:focus-visible{background:#ffe58a}
.card .meta2{font-size:14px;color:var(--slate)}
.rule li{margin-bottom:6px}
.src{font-size:15px;margin:6px 0 14px}
.title-row{display:flex;align-items:center;gap:16px}
.title-row h1{margin:0}
.title-art{flex:none;width:72px;height:72px}
@media(max-width:600px){.title-row{gap:12px}.title-art{width:52px;height:52px}}
'''
_K = 'stroke="var(--ink)" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round"'
ART = (f'<svg class="title-art" viewBox="0 0 64 64" aria-hidden="true" focusable="false"><circle cx="32" cy="32" r="31" fill="var(--sunsoft)"/>'
       f'<rect x="16" y="26" width="32" height="24" rx="3" fill="var(--paper)" {_K}/><path d="M16 34 H48 M32 26 V50" fill="none" {_K}/>'
       f'<path d="M32 26 C26 16 18 18 22 24 C24 26 30 26 32 26 C34 26 40 26 42 24 C46 18 38 16 32 26 Z" fill="#ff9ec7" {_K}/></svg>')

def sec(sid, title, body):
    return f'<section class="band sec" id="{sid}"><div class="wrap">\n<h2>{title}</h2>\n{body}\n</div></section>\n'
PR_NOTE = ('<div class="prbox"><span class="prl">PR</span>このページの紹介リンクは広告です。リンク先で買い物や申し込みをすると、'
           'このサイトに紹介料が入ることがあります。紹介料の高さで、のせる物や順番は決めていません。</div>')

def card(it):
    return (f'<div class="card"><span class="prl">PR</span><span class="meta2">{e(it["shop"])}の紹介リンク</span>'
            f'<h3>{e(it["name"])}</h3>'
            f'<p><b>すすめる理由：</b>{e(it["why"])}</p>'
            f'<p><b>気をつけたい点：</b>{e(it["care"])}</p>'
            f'<p><a class="go" href="{e(it["link"])}" target="_blank" rel="sponsored noopener">{e(it["shop"])}で見る（PR）</a></p>'
            f'<p class="meta2">運営者が確認した日：{e(it["checked"])}。値段や在庫は、お店のページで確かめてください。</p></div>')
PILLARS = [('mamoru', '自分を守る'), ('shiru', '自分を知る'), ('kurasu', '自分らしく暮らす')]
groups = ''
for pid, pname in PILLARS:
    g = [it for it in items if it['pillar'] == pid]
    if g:
        groups += f'<h3 class="ph">{pname}</h3><div class="cards">' + ''.join(card(it) for it in g) + '</div>'
if not groups:
    groups = '<p>紹介する物は、まだありません。運営者が選んだ物から、少しずつのせていきます。</p>'

SECS = [
 sec('ichigen', 'このページについて',
  '<p class="point">福業は、お金だけでなく、自分とまわりの人の幸せにつながる副業のことです。このページでは、その考え方に合うと運営者が思った物だけを、柱ごとに紹介します。</p>'),
 sec('list', '紹介している物', groups),
 sec('kimari', 'のせる物の決まり',
  '<ul class="rule">'
  '<li>運営者が実際に使った物、読んだ物、または中身を確かめて、すすめられると思った物だけをのせます。</li>'
  '<li>投資など、お金をふやす話の商品はのせません。健康食品や、「稼げる」とうたう講座ものせません。</li>'
  '<li>紹介料の高さで、のせる物や順番を決めません。</li>'
  '<li>良い点だけでなく、合わない人や気をつけたい点も書きます。</li>'
  '<li>どのカードにも、いちばん上に「PR」と書きます。リンクのボタンにも「PR」と書きます。</li>'
  '</ul>'),
 sec('shikumi', '紹介料のしくみと、広告の表示の決まり',
  '<p>紹介リンクから買い物や申し込みがあると、そのお店からサイトに紹介料が支払われるしくみです。アフィリエイト広告とも呼ばれます。</p>'
  '<p>日本では2023年10月1日から、広告なのに広告だと分かりにくい表示（ステルスマーケティング）は、景品表示法の違反になりました。規制の対象は、広告を出すお店や会社（広告主）です。</p>'
  f'<p class="src">{src("caa")}</p>'
  '<p>消費者庁のQ&Aでは、「広告」「宣伝」「プロモーション」「PR」などの言葉で書くと、広告だと分かりやすい表示の例としています。サイトの冒頭に「アフィリエイト広告を利用しています」と書くだけでは足りない場合があり、文字の大きさや色も見て判断されるとしています。</p>'
  f'<p class="src">{src("caa_qa")}</p>'
  '<p>このサイトでは、カードごとに目立つ「PR」の表示を入れています。</p>'),
]
FAQ = [
 ('このページのリンクから買うと、どうなりますか？', 'リンク先のお店で買い物や申し込みをすると、このサイトに紹介料が入ることがあります。紹介料はお店から支払われます。'),
 ('なぜ紹介料を受け取るのですか？', 'サイトを続けるためです。紹介料の高さで、のせる物や順番は決めていません。'),
 ('ほかのページの情報も、広告ですか？', 'ほかのページは広告ではありません。詐欺の注意、掘り出しサイト、お金の流れのページには、広告を入れません。'),
 ('お金をふやす商品は紹介しないのですか？', '投資など、お金をふやす話の商品はのせません。このサイトは、まずお金を守る知識を大切にしています。'),
]
LD = json.dumps([
 {"@context": "https://schema.org", "@type": "WebPage", "name": "福業のおすすめ（PR）", "url": "https://hatyu21-png.github.io/osusume.html", "inLanguage": "ja",
  "description": "運営者が選んだ物を、紹介リンク（広告）として柱ごとに紹介するページ。どのカードにもPRと表示し、のせる物の決まりと、日本の広告表示の決まりを出典つきで説明します。",
  "isPartOf": {"@type": "WebSite", "name": "はじめて福業ナビ", "url": "https://hatyu21-png.github.io/"}, "dateModified": "2026-12-16",
  "citation": [u for u, _ in S.values()]},
 {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": t}} for q, t in FAQ]},
], ensure_ascii=False)
FAQ_HTML = sec('faq', 'よくある質問', ''.join(f'<h3>{q}</h3><p>{t}</p>' for q, t in FAQ))

page = f'''<!DOCTYPE html>
<html lang="ja">
<head>
{GA}<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>福業のおすすめ（PR）：運営者が選んだ物と紹介リンク｜はじめて福業ナビ</title>
<meta name="description" content="福業（自分とまわりの人の幸せにつながる副業）の考え方に合うと運営者が選んだ物を、広告（PR）と明記して紹介します。のせる物の決まりと、日本のステマ規制の要点も出典つきで。">
<meta name="robots" content="index,follow">
<link rel="canonical" href="https://hatyu21-png.github.io/osusume.html">
<meta property="og:type" content="article">
<meta property="og:locale" content="ja_JP">
<meta property="og:site_name" content="はじめて福業ナビ">
<meta property="og:title" content="福業のおすすめ（PR）">
<meta property="og:url" content="https://hatyu21-png.github.io/osusume.html">
<meta property="og:description" content="運営者が選んだ物を、PRと明記して紹介します。">
<meta name="theme-color" content="#ffffff">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=DotGothic16&display=swap" rel="stylesheet">
<link href="https://fonts.googleapis.com/css2?family=M+PLUS+Rounded+1c:wght@400;500;700;800;900&family=Kaisei+Decol:wght@700&family=BIZ+UDPGothic:wght@400;700&family=Noto+Sans+JP:wght@400;500;700&display=swap" rel="stylesheet">
<style>{style}</style>
<script type="application/ld+json">{LD}</script>
</head>
<body>
{sprite}
<header class="band"><div class="wrap">
<a class="tab" href="./" style="text-decoration:none">はじめて福業ナビ</a>
<div class="title-row">{ART}<h1>福業のおすすめ（PR）</h1></div>
<p class="lede">自分とまわりの人の幸せにつながると運営者が思った物を、柱ごとに紹介します。</p>
{PR_NOTE}
<p class="meta">最終確認 {CHECKED}</p>
</div></header>
<nav aria-label="ページ内の目次"><div class="in"><a href="./">トップへ</a><a href="#list">紹介している物</a><a href="#kimari">のせる物の決まり</a><a href="privacy.html">プライバシー</a></div></nav>
<main>
{''.join(SECS)}{FAQ_HTML}</main>
<footer class="band"><div class="wrap"><p class="meta" style="margin:0"><a href="./">はじめて福業ナビ</a> ・ {CHECKED}更新</p></div></footer>
</body>
</html>
'''
open(os.path.join(site, 'osusume.html'), 'w', encoding='utf-8').write(page)
print('built osusume.html', len(items), 'items', 'PREVIEW' if PREVIEW else '')
import runpy as _rp
_rp.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'simple.py'))['apply'](os.path.join(site, 'osusume.html'))
