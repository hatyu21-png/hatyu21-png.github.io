#!/usr/bin/env python3
"""Build shikaku.html (資格・タイプ別 副業サイトの選び方) from data/sites.json.
Usage: python3 -I data/build_sites.py SITE_DIR
Ads: set "ad": true on a service only when its link becomes an affiliate link.
The page then shows a 広告 label next to that link, adds rel="sponsored",
and the notice at the top changes to say the page has ad links.
Ad slots: an <aside class="ad"> with <!-- AD:name --> stays hidden until ad code replaces the comment.
AD_PREVIEW=1 shows the empty slots for a preview.
"""
import json, sys, html, re, os
site = sys.argv[1]
d = json.load(open(os.path.join(site, 'data', 'sites.json'), encoding='utf-8'))
idx = open(os.path.join(site, 'index.html'), encoding='utf-8').read()
style = re.search(r'<style>([\s\S]*?)</style>', idx).group(1)
style = re.sub(r'/\*[\s\S]*?\*/', '', style, count=1)
sprite = re.search(r'<svg width="0" height="0"[\s\S]*?</svg>', idx).group(0)
AD_PREVIEW = os.environ.get('AD_PREVIEW') == '1'
def ADSLOT(name):
    inner = '<div class="ad-ph">広告の枠（公開サイトでは、広告を入れるまで表示されません）</div>' if AD_PREVIEW else f'<!-- AD:{name} -->'
    return f'<aside class="ad" aria-label="広告"><span class="adl">広告</span><div class="ad-in">{inner}</div></aside>'
e = html.escape
S = {s['id']: s for s in d['services']}
def ic(n): return f'<svg class="ic" aria-hidden="true"><use href="#i-{e(n)}"/></svg>'
def jd(s):
    y, m, dd = s.split('-'); return f'{int(y)}年{int(m)}月{int(dd)}日'
any_ad = any(s.get('ad') for s in d['services'])
def link(s):
    rel = 'sponsored noopener' if s.get('ad') else 'noopener'
    badge = '<span class="adb">広告</span>' if s.get('ad') else ''
    return f'<a class="go2" href="{e(s["link"])}" target="_blank" rel="{rel}">{e(s["linkText"])}</a>{badge}'
def chips(ids):
    return ''.join(f'<a class="chip" href="#s-{e(i)}">{ic(S[i]["icon"])}{e(S[i]["name"])}</a>' for i in ids)
style += '''
.notice{display:flex;gap:10px;align-items:flex-start;background:var(--panel);padding:12px 14px;font-size:15px;margin-top:16px;max-width:46em}
.notice .ic{color:var(--slate);margin-top:2px}
.types{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px;margin-top:8px}
.type{background:var(--panel);padding:18px;display:grid;gap:10px;align-content:start}
.type .ih{margin:0}
.type p{margin:0}
.chips{display:flex;flex-wrap:wrap;gap:8px}
.chip{display:inline-flex;align-items:center;gap:6px;min-height:40px;padding:6px 12px;background:var(--paper);color:var(--ink);text-decoration:none;font-weight:700;font-size:15px;border:1px solid var(--rule)}
.chip .ic{width:20px;height:20px;color:var(--slate)}
.chip:focus-visible,.go2:focus-visible{outline:2px solid var(--slate);outline-offset:2px}
.keep{display:grid;gap:10px;margin-top:12px;max-width:760px}
.kr{display:grid;grid-template-columns:minmax(0,9em) minmax(0,1fr) auto;gap:12px;align-items:center}
.kr .t{height:26px;background:var(--panel);position:relative}
.kr .t i{display:block;height:100%;background:var(--slate)}
.kr .t b{position:absolute;right:0;top:0;height:100%;background:var(--red)}
.kr .v{font-weight:700;white-space:nowrap;font-variant-numeric:tabular-nums}
.legend{display:flex;gap:16px;flex-wrap:wrap;font-size:14px;color:var(--sub);margin-top:8px}
.legend span{display:inline-flex;gap:6px;align-items:center}
.legend i{width:14px;height:14px;display:inline-block;background:var(--slate)}
.legend i.r{background:var(--red)}
.svc{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:20px}
.sv{border-top:3px solid var(--ink);padding-top:14px;display:grid;gap:8px;align-content:start;scroll-margin-top:64px}
.sv .kind{font-size:14px;color:var(--sub)}
.sv dl{margin:0;display:grid;gap:6px}
.sv dt{font-weight:700;font-size:14px;color:var(--slate)}
.sv dt.r{color:var(--red)}
.sv dd{margin:0}
.go2{font-weight:700}
.adb{display:inline-block;margin-left:8px;font-size:12px;font-weight:700;padding:0 6px;border:1px solid var(--red);color:var(--red)}
.qt td:first-child{font-weight:700}
.qt td .chips{gap:6px}
.qt .chip{min-height:32px;padding:2px 8px;font-size:14px}
@media(max-width:860px){.types,.svc{grid-template-columns:minmax(0,1fr)}}
@media(max-width:600px){.kr{grid-template-columns:minmax(0,1fr) auto}.kr .t{grid-column:1/-1;grid-row:2}}
'''
types = ''.join(f'<div class="type"><div class="ih"><span class="dot big">{ic(t["icon"])}</span><h3>{e(t["name"])}</h3></div><p>{e(t["why"])}</p><div class="chips">{chips(t["go"])}</div></div>' for t in d['types'])
keep_rows = ''
for s in d['services']:
    if s.get('feeNum') is None: continue
    left = 10000 * (100 - s['feeNum']) // 100
    keep_rows += f'<div class="kr"><span>{e(s["name"])}</span><div class="t"><i style="width:{left/100:.0f}%"></i><b style="width:{s["feeNum"]}%"></b></div><span class="v">{left:,}円</span></div>'
quals = ''.join(f'<tr><td>{e(q)}</td><td>{e(u)}{"<br><span class=\"note\">"+e(n)+"</span>" if n else ""}</td><td><div class="chips">{chips(g.split(","))}</div></td></tr>' for q,u,g,n in d['quals'])
def svc(s):
    src = '、'.join(f'<a href="{e(u)}" target="_blank" rel="noopener">{e(t)}</a>' for t,u in s['src'])
    return (f'<article class="sv" id="s-{e(s["id"])}"><div class="ih"><span class="dot">{ic(s["icon"])}</span><div><h3>{e(s["name"])}</h3><div class="kind">{e(s["kind"])}</div></div></div>'
            f'<p>{e(s["what"])}</p><dl><dt>手数料など</dt><dd>{e(s["fee"])}</dd><dt class="r">気をつけること</dt><dd>{e(s["care"])}</dd></dl>'
            f'<p>{link(s)}</p><p class="src">出典：{src}</p></article>')
services = ''.join(svc(s) for s in d['services'])
notice = ('このページには広告のリンクがあります。「広告」と書いたリンクから申し込むと、このサイトに報酬が入ることがあります。紹介の中身は報酬で変えていません。'
          if any_ad else 'このページのリンクに広告はありません。将来、広告のリンクを入れるときは、そのリンクの横に「広告」と書きます。')
checked = jd(d['checked'])
ld = json.dumps({"@context":"https://schema.org","@type":"WebPage","name":"資格・タイプ別 副業サイトの選び方",
    "url":"https://hatyu21-png.github.io/shikaku.html","inLanguage":"ja","dateModified":d['checked'],
    "isPartOf":{"@type":"WebSite","name":"はじめて副業ナビ","url":"https://hatyu21-png.github.io/"},
    "description":"持っている資格や得意なことから、向いている副業サイトを選べるページ。タイミー、ジモティー、クラウドワークス、ランサーズ、ココナラ、教育訓練給付の特徴と手数料を、公式ページで確かめて出典つきでまとめています。"},
    ensure_ascii=False).replace('</','<\\/')
page = f'''<!DOCTYPE html>
<html lang="ja">
<head>
<!-- Google tag (gtag.js) -->
<script async src="https://www.googletagmanager.com/gtag/js?id=G-RQ995YD4LJ"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());
  gtag('config', 'G-RQ995YD4LJ');
</script>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>資格・タイプ別 副業サイトの選び方｜はじめて副業ナビ</title>
<meta name="description" content="持っている資格や得意なことから、向いている副業サイトを選べます。タイミー、ジモティー、クラウドワークス、ランサーズ、ココナラ、教育訓練給付の特徴、手数料、注意点を公式ページで確かめ、出典つきでまとめました。">
<meta name="robots" content="index,follow">
<link rel="canonical" href="https://hatyu21-png.github.io/shikaku.html">
<meta property="og:type" content="article">
<meta property="og:locale" content="ja_JP">
<meta property="og:site_name" content="はじめて副業ナビ">
<meta property="og:title" content="資格・タイプ別 副業サイトの選び方">
<meta property="og:url" content="https://hatyu21-png.github.io/shikaku.html">
<meta name="theme-color" content="#ffffff">
<script type="application/ld+json">{ld}</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=M+PLUS+Rounded+1c:wght@400;500;700;800;900&family=Kaisei+Decol:wght@700&family=BIZ+UDPGothic:wght@400;700&family=Noto+Sans+JP:wght@400;500;700&display=swap" rel="stylesheet">
<style>{style}</style>
</head>
<body>
{sprite}
<header class="band" style="padding-bottom:0"><div class="wrap">
<a class="tab" href="./" style="text-decoration:none">はじめて副業ナビ</a>
<h1>資格・タイプ別 副業サイトの選び方</h1>
<p class="lede">副業のサイトは数が多く、どれが自分に合うのか迷いがちです。持っている資格や得意なことから、向いているサイトを選べるようにまとめました。手数料は{e(checked)}に各サービスの公式ページで確かめた内容です。</p>
<div class="notice">{ic("eye")}<p style="margin:0">{e(notice)}</p></div>
</div></header>
<nav aria-label="ページ内の目次"><div class="in"><a href="./">トップへ</a><a href="#type">タイプで選ぶ</a><a href="#keep">手元に残る額</a><a href="#qual">資格で選ぶ</a><a href="#svc">サイトごとの説明</a><a href="#how">このページについて</a></div></nav>
<main>
<section class="band" id="type"><div class="wrap">
<h2>あなたはどのタイプ？</h2>
<p class="intro">当てはまるタイプの下にあるサイトを押すと、そのサイトの説明に移ります。どのタイプにどのサイトが向くかは、このサイトの考えです。</p>
<div class="types">{types}</div>
</div></section>
{ADSLOT("guide-1")}
<section class="band sec" id="keep"><div class="wrap">
<h2>1万円の売上で、手元に残る額の目安</h2>
<p class="intro">手数料の率がわかっているサイトで、1万円分の仕事や売上から手数料を引いた額です。振込手数料などは含めていません。クラウドワークスは10万円以下の部分の率（20%）に消費税を足して計算しました。</p>
<div class="keep" role="img" aria-label="1万円の売上で手元に残る目安。ジモティーのオンライン決済は9,500円、クラウドワークスは7,800円、ココナラは7,800円。">{keep_rows}</div>
<div class="legend"><span><i></i>手元に残る額</span><span><i class="r"></i>手数料</span></div>
<p class="src">各サービスの公式ページ（{e(checked)}確認）。ジモティーは現金の手渡しなら手数料の記載はなく、5%はオンライン決済のときです。</p>
</div></section>
<section class="band sec" id="qual"><div class="wrap">
<h2>資格や得意なことで選ぶ</h2>
<p class="intro">資格ごとの使い方の例です。資格があれば必ず仕事が取れる、という意味ではありません。</p>
<div class="scroll"><table class="qt"><thead><tr><th>資格・得意なこと</th><th>使い方の例</th><th>向くサイト</th></tr></thead><tbody>{quals}</tbody></table></div>
</div></section>
<section class="band sec" id="svc"><div class="wrap">
<h2>サイトごとの説明</h2>
<p class="intro">何ができるか、手数料、気をつけることをまとめました。申し込む前に、必ず公式ページの最新の内容も見てください。</p>
<div class="svc">{services}</div>
</div></section>
{ADSLOT("guide-2")}
<section class="band sec" id="how"><div class="wrap">
<h2>このページについて</h2>
<p class="note">紹介しているのは、運営会社や国がはっきりしているサービスだけです。「誰でも月○万円」のような、稼げる額を約束する話は載せていません。手数料や条件は変わることがあるので、使う前に公式ページで確かめてください。お金を先に払わせる副業の誘いは、トップページの「詐欺の見分け方」も見てください。</p>
<p><a class="go" href="annai.html#scam">詐欺の見分け方を見る</a></p>
</div></section>
</main>
<footer class="band"><div class="wrap"><p class="meta" style="margin:0"><a href="./">はじめて副業ナビ</a> ・ {e(checked)}更新</p></div></footer>
</body>
</html>
'''
open(os.path.join(site, 'shikaku.html'), 'w', encoding='utf-8').write(page)
print('built shikaku.html:', len(d['services']), 'services, ads:', any_ad)
# simple look (see data/simple.py)
import runpy as _rp
_rp.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'simple.py'))['apply'](os.path.join(site, 'shikaku.html'))
