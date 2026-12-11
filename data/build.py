#!/usr/bin/env python3
"""Build komarigoto.html from data/reports.json.
Usage: python3 -I data/build.py SITE_DIR
Daily update: add a new report (newest first) to data/reports.json, run this, commit.
"""
import json, sys, html, re, os
site = sys.argv[1]
d = json.load(open(os.path.join(site, 'data', 'reports.json'), encoding='utf-8'))
cats = {c['id']: c['name'] for c in d['categories']}
reports = sorted(d['reports'], key=lambda r: r['date'], reverse=True)
e = html.escape
def jdate(s):
    if not s: return '日付記載なし'
    p = s.split('-')
    out = f'{int(p[0])}年'
    if len(p) > 1: out += f'{int(p[1])}月'
    if len(p) > 2: out += f'{int(p[2])}日'
    return out
style = re.search(r'<style>([\s\S]*?)</style>', open(os.path.join(site, 'index.html'), encoding='utf-8').read()).group(1)
style = re.sub(r'/\*[\s\S]*?\*/', '', style, count=1)
style += '''
.rows{display:grid;gap:10px;margin-top:12px}
.row{display:grid;grid-template-columns:minmax(0,13em) minmax(0,1fr) 3.5em;gap:12px;align-items:center}
.row .bar2{height:18px;background:var(--panel)}
.row .bar2 i{display:block;height:100%;background:var(--slate)}
.row .num{text-align:right;font-weight:700;white-space:nowrap;font-variant-numeric:tabular-nums}
.new{display:inline-block;font-size:12px;font-weight:700;color:#fff;background:var(--red);padding:0 6px;margin-left:6px}
article{border-top:2px solid var(--ink);padding-top:16px;margin-top:28px}
.sum li{margin-bottom:8px}
.items{list-style:none;padding:0;margin:12px 0 0}
.items li{padding:12px 0;border-bottom:1px solid var(--rule)}
@media(max-width:600px){.row{grid-template-columns:minmax(0,1fr) 3em}.row .bar2{grid-column:1/-1;grid-row:2}}
'''
latest = reports[0]
total = {}
for r in reports:
    for it in r['items']:
        total[it['cat']] = total.get(it['cat'], 0) + 1
latest_cats = {it['cat'] for it in latest['items']}
mx = max(total.values()) if total else 1
rows = ''.join(
    f'<div class="row"><div>{e(cats[c])}{"<span class=\"new\">今日も</span>" if c in latest_cats else ""}</div>'
    f'<div class="bar2"><i style="width:{n/mx*100:.0f}%"></i></div><div class="num">{n}件</div></div>'
    for c, n in sorted(total.items(), key=lambda x: -x[1]))
def items_html(r):
    return ''.join(
        f'<li><span class="tag">{e(cats[it["cat"]])}</span><p>{e(it["text"])}</p>'
        f'<p class="src">出典：<a href="{e(it["url"])}" target="_blank" rel="noopener">{e(it["who"])}</a>（{e(jdate(it["date"]))}）</p></li>'
        for it in r['items'])
arts = ''.join(
    f'<article id="d-{e(r["date"])}"><h2>{e(jdate(r["date"]))}の困り事</h2>'
    f'<h3>分析</h3><ul class="sum">{"".join(f"<li>{e(s)}</li>" for s in r["summary"])}</ul>'
    f'<h3>見つけた困り事（{len(r["items"])}件）</h3><ul class="items">{items_html(r)}</ul></article>'
    for r in reports)
day_links = ''.join(f'<a href="#d-{e(r["date"])}">{e(jdate(r["date"]))}</a>' for r in reports)
ld = json.dumps({"@context":"https://schema.org","@type":"WebPage","name":"副業とAIの困り事レポート",
    "url":"https://hatyu21-png.github.io/komarigoto.html","inLanguage":"ja","dateModified":latest['date'],
    "isPartOf":{"@type":"WebSite","name":"AIと副業のあつまるば","url":"https://hatyu21-png.github.io/"},
    "description":"副業とAIまわりの世の中の困り事を、公開されている調査や公的機関の発表から毎日集め、分析して日付ごとに載せるページ。"},
    ensure_ascii=False).replace('</','<\\/')
page = f'''<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>副業とAIの困り事レポート｜AIと副業のあつまるば</title>
<meta name="description" content="副業とAIまわりの困り事を、公開されている調査や公的機関の発表から毎日集め、分析して日付ごとに載せています。最新は{e(jdate(latest['date']))}。すべて出典つきです。">
<meta name="robots" content="index,follow">
<link rel="canonical" href="https://hatyu21-png.github.io/komarigoto.html">
<meta property="og:type" content="article">
<meta property="og:locale" content="ja_JP">
<meta property="og:site_name" content="AIと副業のあつまるば">
<meta property="og:title" content="副業とAIの困り事レポート">
<meta property="og:url" content="https://hatyu21-png.github.io/komarigoto.html">
<meta name="theme-color" content="#e3120b">
<script type="application/ld+json">{ld}</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700&family=Noto+Serif+JP:wght@600;700&display=swap" rel="stylesheet">
<style>{style}</style>
</head>
<body>
<header class="band" style="padding-bottom:0"><div class="wrap">
<a class="tab" href="./" style="text-decoration:none">AIと副業のあつまるば</a>
<h1>副業とAIの困り事レポート</h1>
<p class="lede">副業とAIまわりで、世の中の人が困っていることを毎日集めて、分析して載せています。集めるのは公開されている調査、公的機関の発表、相談サイトで、どれも出典つきです。</p>
<p class="meta">最終更新 {e(jdate(latest['date']))}</p>
</div></header>
<nav aria-label="ページ内の目次"><div class="in"><a href="./">トップへ</a><a href="#latest">最新の分析</a><a href="#trend">これまでの傾向</a>{day_links}<a href="#how">集め方</a></div></nav>
<main>
<section class="band" id="latest"><div class="wrap">
<div class="hero" style="grid-template-columns:minmax(0,1fr)">
<div><h2>{e(jdate(latest['date']))}の分析</h2><ul class="sum">{"".join(f"<li>{e(s)}</li>" for s in latest["summary"])}</ul></div>
</div></div></section>
<section class="band sec" id="trend"><div class="wrap">
<h2>これまでの傾向</h2>
<p class="intro">分類ごとに、これまで見つけた記事や調査の数です。世の中での多さそのものではなく、このページで集めた数です。「今日も」は最新の日にも見つかった分類です。</p>
<div class="rows">{rows}</div>
</div></section>
<section class="band sec" id="log"><div class="wrap">
<h2 style="margin-bottom:0">日付ごとの記録</h2>
{arts}
</div></section>
<section class="band sec" id="how"><div class="wrap">
<h2>集め方</h2>
<p class="note">毎日、公的機関の発表、調査会社の発表、Q&amp;Aや相談のサイトなど公開されているページから、副業とAIまわりの困り事を探します。前の日までに載せたページは数えず、新しく見つけたものだけを足します。数字は各調査元の発表どおりで、調査ごとに対象や人数が違います。X、TikTok、Instagramの投稿は、ログインが必要なため見ていません。分析はこのサイトの読み方で、断定ではありません。</p>
</div></section>
</main>
<footer class="band"><div class="wrap"><p class="meta" style="margin:0"><a href="./">AIと副業のあつまるば</a> ・ {e(jdate(latest['date']))}更新</p></div></footer>
</body>
</html>
'''
open(os.path.join(site, 'komarigoto.html'), 'w', encoding='utf-8').write(page)
print('built komarigoto.html:', len(reports), 'reports, latest', latest['date'])
