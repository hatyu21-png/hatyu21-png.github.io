#!/usr/bin/env python3
"""Build katayori.html (情報のかたより). Graphs that show how lopsided online money information and online design are.
Usage: python3 -I data/build_katayori.py SITE_DIR
Every number is copied from its original publication, with source and date. Shares this site worked out are marked as such.
No estimates, no invented numbers, no product recommendations, no ads. Name no individual companies.
The maker's own view sits in its own box, labeled as one person's view, apart from the data.
"""
import sys, re, os, json, html
site = sys.argv[1]
idx = open(os.path.join(site, 'index.html'), encoding='utf-8').read()
style = re.search(r'<style>([\s\S]*?)</style>', idx).group(1)
sprite = re.search(r'<svg width="0" height="0"[\s\S]*?</svg>', idx).group(0)
GA = re.search(r'<!-- Google tag \(gtag\.js\) -->[\s\S]*?</script>\s*<script>[\s\S]*?</script>\n', idx)
GA = GA.group(0) if GA else ''
e = html.escape
CHECKED = '2026年12月13日'
CHECKED_ISO = '2026-12-13'
def a(u, t): return f'<a href="{e(u)}" target="_blank" rel="noopener">{t}</a>'

SRC = {
 'nisa': ('金融庁「NISAの利用状況（令和7年12月末時点）」2026年7月3日公表', 'https://www.fsa.go.jp/policy/nisa/20260703/2512nisa-graph.pdf'),
 'lit': ('金融経済教育推進機構「金融リテラシー調査（2025年）」18〜79歳の3万人', 'https://www.j-flec.go.jp/wpimages/uploads/25literacy.pdf'),
 'icpen': ('米連邦取引委員会（FTC）の発表「ICPEN・GPENによるダークパターンの調査」2024年7月10日（27の機関、26か国）', 'https://ftc.gov/news-events/news/press-releases/2024/07/ftc-icpen-gpen-announce-results-review-use-dark-patterns-affecting-subscription-services-privacy'),
 'eu': ('欧州委員会の発表（各国の消費者保護当局と通販サイトを一斉調査）2023年1月30日', 'https://ec.europa.eu/commission/presscorner/api/files/document/print/en/ip_23_418/IP_23_418_EN.pdf'),
 'ad24': ('電通「2024年 日本の広告費」（記事で確認）', 'https://webtan.impress.co.jp/n/2025/02/28/48732'),
 'ad19': ('電通「2019年 日本の広告費」（記事で確認）', 'https://netshop.impress.co.jp/node/7384'),
 'adm': ('電通グループ4社「2024年 日本の広告費 インターネット広告媒体費 詳細分析」（記事で確認）', 'https://netshop.impress.co.jp/node/13664'),
}
def src(*keys, calc=False):
    s = '<br>'.join(a(SRC[k][1], e(SRC[k][0])) for k in keys)
    c = '<br>割合の一部は、発表された数字からこのサイトで計算しました。' if calc else ''
    return f'<p class="kb-src">出典：{s}{c}<br>確認 {CHECKED}</p>'

def bars(title, rows, mx, unit='', note=''):
    """rows: (label, value, shown_text, kind)  kind: '' (blue) or 'w' (warm) or 'g' (gray)"""
    out = []
    for lb, v, shown, kind in rows:
        w = max(1.5, 100 * v / mx)
        out.append(f'<div class="kb"><span class="lb">{lb}</span><span class="tr"><i class="{kind}" style="width:{w:.1f}%"></i></span><b class="v">{shown}</b></div>')
    n = f'<p class="kb-note">{note}</p>' if note else ''
    return f'<figure class="kbox"><figcaption>{title}</figcaption>{"".join(out)}{n}</figure>'

style += '''
/* KATAYORI: bar graphs (CSS only, no scripts) */
.kbox{margin:12px 14px;padding:12px 12px 8px;border:1px solid var(--rule);border-radius:12px;background:var(--paper)}
.kbox figcaption{font-weight:700;margin:0 0 8px;font-size:16px}
.kb{display:grid;grid-template-columns:minmax(5.5em,8.5em) minmax(0,1fr) 5.2em;gap:8px;align-items:center;margin:8px 0}
.kb .lb{font-size:15px;line-height:1.35}
.kb .tr{display:block;background:var(--panel);height:24px;border-radius:4px;overflow:hidden}
.kb .tr i{display:block;height:100%;background:var(--slate);border-radius:4px}
.kb .tr i.w{background:#c2571a}
.kb .tr i.g{background:#8a97a0}
.kb .v{font-size:15px;text-align:right;white-space:nowrap}
.kb-note{font-size:14px;color:var(--sub);margin:6px 0 4px}
.kb-src{font-size:15px;color:var(--sub);margin:4px 14px 14px;line-height:1.6}
.kpoint{margin:0 14px 6px;font-weight:700}
.kangae-note{border:3px solid var(--ink);background:#fff8e1;padding:12px 14px;margin:12px 0}
@media(max-width:420px){.kb{grid-template-columns:minmax(4.8em,6.5em) minmax(0,1fr) 4.8em;gap:6px}.kbox{margin:10px 6px}}
'''

def item(n, title, point, body):
    return f'<details class="ask"><summary>{n}. {title}</summary><p class="asknote kpoint" style="margin-top:0">{point}</p>{body}</details>\n'

NISA = [(2019, 1364), (2020, 1523), (2021, 1765), (2022, 1801), (2023, 2125), (2024, 2559), (2025, 2821)]
G = []
G.append(item(1, '「増やす」制度は広がったのに、学ぶ機会は少ないまま',
  'NISAの口座は、6年で約2倍（1,364万→2,821万）になりました。一方で、お金の教育を受けたと思う人は8.7%です。',
  bars('NISAの口座の数（各年12月末）', [(f'{y}年', v, f'{v:,}万', '') for y, v in NISA], 2821,
       note='2023年末までは、一般NISAとつみたてNISAの合計です。NISAのよしあしを言うものではありません。')
  + bars('お金の教育について（18〜79歳）', [('学校で教えるべきと思う', 67.5, '67.5%', 'g'), ('教育を受けたと思う', 8.7, '8.7%', 'w')], 100,
       note='前回（2022年）は、教えるべき71.8%、受けた7.1%でした。')
  + src('nisa', 'lit')))
G.append(item(2, '中身が分からないまま買った人',
  '投資信託を買った人の29.3%が、商品の中身を分からないまま買っていました。',
  bars('買った人のうち、中身を理解せずに買った人の割合（2025年）', [('株式', 25.7, '25.7%', 'w'), ('投資信託', 29.3, '29.3%', 'w'), ('外貨預金・外貨MMF', 32.3, '32.3%', 'w')], 100,
       note='前回（2022年）は、株式24.7%、投資信託29.7%、外貨預金・外貨MMF28.7%でした。お金の問題に答えるテストの正答率は、全体で53.8%でした。')
  + src('lit')))
G.append(item(3, 'ネットの店やアプリの多くに、迷わせる作りがある',
  '26か国の当局が調べた642のサイトとアプリのうち、約76%に「ダークパターン」の疑いがありました（2024年）。',
  '<p class="asknote">ダークパターンとは、画面の作りや言葉で、人の判断のくせを使って、本当は選ばないかもしれない方へ動かす作りのことです。たとえば、ずっと動く「残りわずか」の表示や、解約の入口を見つけにくくする作りです。</p>'
  + bars('調べた642のサイトとアプリ（2024年）', [('1つ以上の疑い', 76, '約76%', 'w'), ('2つ以上の疑い', 67, '約67%', 'w')], 100,
         note='多かったのは、大事なことをこっそり入れる作りと、画面で特定の選び方へ誘う作りでした。')
  + bars('欧州の通販サイト399店（2023年）', [('1つ以上の疑い', 148, '148店', 'w'), ('大事な情報を隠す', 70, '70店', 'w'), ('画面や言葉で誘導', 54, '54店', 'w'), ('うその残り時間', 42, '42店', 'w')], 399,
         note='399店のうち148店は約37%です。大事な情報を隠していた70店のうち23店は、定期購入へ誘うものでした。')
  + '<p class="asknote">日本で同じように数えた公的な数字は、このサイトでは見つけられませんでした。</p>'
  + src('icpen', 'eu', calc=True)))
G.append(item(4, 'ネットの情報は、広告で支えられている',
  '日本の広告費のうちネットの割合は、2019年の約30%から、2024年には47.6%になりました。',
  bars('日本の広告費のうち、ネットの割合', [('2019年', 30.3, '約30.3%', ''), ('2024年', 47.6, '47.6%', '')], 100,
       note='2024年は総額7兆6,730億円のうち、ネットが3兆6,517億円です。2019年は総額6兆9,381億円のうち2兆1,048億円で、割合はこのサイトで計算しました。')
  + bars('2024年のネット広告（媒体費2兆9,611億円）の中身', [('検索の広告', 40.3, '40.3%', ''), ('SNSの広告', 37.2, '37.2%', '')], 100,
       note='検索結果の上のほうやSNSには、広告が多く並びます。2つは数え方の区分がちがうので、足し合わせていません。')
  + src('ad24', 'ad19', 'adm', calc=True)))
G.append(item(5, '数えられなかったこと',
  'ネットの記事が「増やす」と「守る」のどちらに多いかを数えた、確かな数字は見つけられませんでした。',
  '<p class="asknote">検索の「約◯件」という数は推計なので、このページでは使っていません。図書館の目録で本の題名を数えることも試しましたが、今回はできませんでした。確かな数え方が見つかったら、方法と日付をつけて足します。</p>'))

YUU = '''<div class="kangae-note"><b>ここからは、運営者ひとりの考えです</b><br>上の数字とはちがい、確かめた事実ではありません。特定の人や会社を指すものではありません。</div>
<p class="asknote" style="margin-top:0">今のネットは、人の心の弱さにつけこむ情報が多いと思います。お金の話は「増やす」ばかりが目立って、「守る」知識は見つけにくい。そういうネットの情報のあり方を、なくしていきたいと思っています。</p>
<p class="asknote">だからこのサイトは、増やす話より先に、お金を守る知識に目を向けます。ほかの考えは<a href="kangae.html">運営者の考え</a>にまとめています。</p>'''

LINKS = '''<ul class="kb-links">
<li><a href="annai.html#mamoru">お金を守る知識</a>：公的な出典つきの7つの題目</li>
<li><a href="annai.html#kokoro">人の判断のくせ</a>：感情と理性のちがい</li>
<li><a href="nagare.html#shikumi">多くの人がもうからない仕組みと、心のくせ</a></li>
<li><a href="shinri.html">売れる仕組みと心理</a>：ガチャ、セール、サブスクなど35の仕組み</li>
<li><a href="kiki.html">詐欺に注意</a>：国や公的機関の最近の注意</li>
<li><a href="annai.html#about">このサイトの情報の選び方</a></li>
</ul>'''

HOW = f'''<ul>
<li>国の機関、公的な調査、各国の当局の発表など、元の資料で数字を確かめたものだけを載せています。</li>
<li>検索の順位や広告の有無で、載せる数字を選んでいません。</li>
<li>発表された数字からこのサイトで計算した割合は、そう書いています。推計や、出典のない数字は載せていません。</li>
<li>グラフの棒は、文字でも同じ数字を書いています。最終確認は{CHECKED}です。</li>
</ul>'''

FAQ = [
 ('ネットのお金の情報は、本当に「増やす」にかたよっていますか？', 'ネットの記事の数を比べた確かな数字は見つかっていません。ただ、NISAの口座は2019年末の1,364万から2025年末の2,821万に増えた一方、お金の教育を受けたと思う人は8.7%で、学校で教えるべきと思う人の67.5%を大きく下回っています（金融庁、金融経済教育推進機構）。'),
 ('ダークパターンはどれくらいありますか？', '26か国の当局が2024年に調べた642のサイトとアプリのうち、約76%に1つ以上、約67%に2つ以上のダークパターンの疑いがありました（ICPEN・GPEN、FTCの発表）。'),
]
ld = json.dumps([
 {"@context": "https://schema.org", "@type": "WebPage", "name": "情報のかたより", "url": "https://hatyu21-png.github.io/katayori.html",
  "inLanguage": "ja", "dateModified": CHECKED_ISO,
  "isPartOf": {"@type": "WebSite", "name": "はじめて福業ナビ", "url": "https://hatyu21-png.github.io/"},
  "description": "ネットのお金の情報や画面の作りが、どれくらいかたよっているかを、公的な数字と出典つきのグラフで見せるページ。運営者の考えは、事実と分けて書いています。"},
 {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
   {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": t}} for q, t in FAQ]}],
 ensure_ascii=False).replace('</', '<\\/')
faq_html = ''.join(f'<details class="ask"><summary>{e(q)}</summary><p class="asknote" style="margin-top:0">{e(t)}</p></details>\n' for q, t in FAQ)

page = f'''<!DOCTYPE html>
<html lang="ja">
<head>
{GA}<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>情報のかたより：数字とグラフで見る｜はじめて福業ナビ</title>
<meta name="description" content="ネットのお金の情報や画面の作りが、どれくらいかたよっているかを、公的な数字と出典つきのグラフで見せます。運営者の考えは、事実と分けて書いています。">
<meta name="robots" content="index,follow">
<link rel="canonical" href="https://hatyu21-png.github.io/katayori.html">
<meta property="og:type" content="article">
<meta property="og:locale" content="ja_JP">
<meta property="og:site_name" content="はじめて福業ナビ">
<meta property="og:title" content="情報のかたより">
<meta property="og:url" content="https://hatyu21-png.github.io/katayori.html">
<meta property="og:description" content="ネットのお金の情報と画面の作りのかたよりを、出典つきのグラフで。">
<meta name="theme-color" content="#ffffff">
<script type="application/ld+json">{ld}</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=DotGothic16&display=swap" rel="stylesheet">
<link href="https://fonts.googleapis.com/css2?family=M+PLUS+Rounded+1c:wght@400;500;700;800;900&family=Kaisei+Decol:wght@700&family=BIZ+UDPGothic:wght@400;700&family=Noto+Sans+JP:wght@400;500;700&display=swap" rel="stylesheet">
<style>{style}</style>
</head>
<body>
{sprite}
<header class="band"><div class="wrap">
<a class="tab" href="./" style="text-decoration:none">はじめて福業ナビ</a>
<h1>情報のかたより</h1>
<p class="lede">お金の話は「増やす」に、ネットの画面は「買わせる」にかたよりがちです。出どころのある数字で、目で見えるようにしました。</p>
<p class="meta">最終確認 {CHECKED} ・ 数字はすべて出典つき</p>
</div></header>
<nav aria-label="ページ内の目次"><div class="in"><a href="./">トップへ</a><a href="#graph">グラフ</a><a href="#iken">運営者の考え</a><a href="annai.html#mamoru">お金を守る</a></div></nav>
<main>
<section class="band sec" id="graph"><div class="wrap">
<h2>グラフで見るかたより</h2>
<p class="intro">題目を押すと、グラフと出典が開きます。</p>
<div class="asks">
{"".join(G)}</div>
</div></section>
<section class="band sec" id="iken"><div class="wrap">
<h2>運営者の考え（ひとりの意見）</h2>
{YUU}
</div></section>
<section class="band sec" id="links"><div class="wrap">
<h2>あわせて読みたいページ</h2>
{LINKS}
</div></section>
<section class="band sec" id="faq"><div class="wrap">
<h2>よくある質問</h2>
<div class="asks">
{faq_html}</div>
</div></section>
<section class="band sec" id="how"><div class="wrap">
<h2>数字の選び方</h2>
{HOW}
</div></section>
</main>
<footer class="band"><div class="wrap"><p class="meta" style="margin:0"><a href="./">はじめて福業ナビ</a> ・ {CHECKED}更新</p></div></footer>
</body>
</html>
'''
open(os.path.join(site, 'katayori.html'), 'w', encoding='utf-8').write(page)
print('built katayori.html')
import runpy as _rp
_rp.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'simple.py'))['apply'](os.path.join(site, 'katayori.html'))
