#!/usr/bin/env python3
"""Build horidashi.html (掘り出しサイト) from data/picks.json.
Usage: python3 -I data/build_horidashi.py SITE_DIR
Add a site only after opening it and checking it against "policy". Never put ads or affiliate links in this list.
"""
import json, sys, html, re, os
site = sys.argv[1]
d = json.load(open(os.path.join(site, 'data', 'picks.json'), encoding='utf-8'))
idx = open(os.path.join(site, 'index.html'), encoding='utf-8').read()
style = re.search(r'<style>([\s\S]*?)</style>', idx).group(1)
sprite = re.search(r'<svg width="0" height="0"[\s\S]*?</svg>', idx).group(0)
e = html.escape
def ic(n): return f'<svg class="ic" aria-hidden="true"><use href="#i-{e(n)}"/></svg>'
def jd(s):
    y, m, dd = s.split('-'); return f'{int(y)}年{int(m)}月{int(dd)}日'
checked = jd(d['checked'])
style += '''
.picks{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px;margin-top:12px}
.pick{background:var(--paper);border:2px solid var(--panel);border-radius:20px;padding:16px;display:flex;flex-direction:column;gap:6px}
.pick .tag{align-self:flex-start}
.pick h3{margin:0;font-size:19px}
.pick .w{font-size:14px;color:var(--sub)}
.pick .y{background:var(--panel);border-radius:14px;padding:10px 12px;margin:4px 0}
.pick .y b{display:block;font-size:14px;color:var(--slate)}
.pol{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:16px}
.pol ul{margin:8px 0 0;padding-left:1.2em}
@media(max-width:720px){.picks,.pol{grid-template-columns:minmax(0,1fr)}}
'''
cards = ''.join(f'''<article class="pick"><span class="tag">{e(p["cat"])}</span><div class="ih"><span class="dot">{ic(p["icon"])}</span><div><h3>{e(p["name"])}</h3><span class="w">{e(p["who"])}</span></div></div><div class="y"><b>なぜ信頼できるか</b>{e(p["why"])}</div><p class="src" style="margin:0"><a href="{e(p["url"])}" target="_blank" rel="noopener">ページを開く</a> ・ 確認 {e(checked)}</p></article>''' for p in d['picks'])
ld = json.dumps({"@context":"https://schema.org","@type":"CollectionPage","name":"掘り出しサイト",
    "url":"https://hatyu21-png.github.io/horidashi.html","inLanguage":"ja","dateModified":d['checked'],
    "isPartOf":{"@type":"WebSite","name":"はじめて副業ナビ","url":"https://hatyu21-png.github.io/"},
    "description":"検索結果の上のほうに出にくいが信頼できる、副業とお金に関する公的なページを、選んだ理由と確かめた日つきで紹介する一覧。お金をもらって載せることはなく、広告や紹介リンクも入れません。",
    "mainEntity":{"@type":"ItemList","itemListElement":[{"@type":"ListItem","position":i+1,"name":p["name"],"url":p["url"],"description":p["why"]} for i,p in enumerate(d['picks'])]}},
    ensure_ascii=False).replace('</','<\\/')
pol = ''.join(f'<li>{e(x)}</li>' for x in d['policy'])
rules = ''.join(f'<li>{e(x)}</li>' for x in d['rules'])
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
<title>掘り出しサイト：検索の上に出にくい、信頼できるページ｜はじめて副業ナビ</title>
<meta name="description" content="検索結果の上のほうに出にくいが信頼できる、副業とお金に関する公的なページを、選んだ理由と確かめた日つきで紹介します。お金をもらって載せることはなく、広告や紹介リンクも入れません。">
<meta name="robots" content="index,follow">
<link rel="canonical" href="https://hatyu21-png.github.io/horidashi.html">
<meta property="og:type" content="article">
<meta property="og:locale" content="ja_JP">
<meta property="og:site_name" content="はじめて副業ナビ">
<meta property="og:title" content="掘り出しサイト">
<meta property="og:url" content="https://hatyu21-png.github.io/horidashi.html">
<meta name="theme-color" content="#ffffff">
<script type="application/ld+json">{ld}</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=M+PLUS+Rounded+1c:wght@400;500;700;800;900&family=Kaisei+Decol:wght@700&family=BIZ+UDPGothic:wght@400;700&family=Noto+Sans+JP:wght@400;500;700&display=swap" rel="stylesheet">
<style>{style}</style>
</head>
<body>
{sprite}
<header class="band"><div class="wrap">
<a class="tab" href="./" style="text-decoration:none">はじめて副業ナビ</a>
<h1>掘り出しサイト</h1>
<p class="lede">検索結果の上のほうには、広告や売り込みのためのページが多く並びがちです。ここでは、目立たなくても信頼できるページを、選んだ理由と確かめた日つきで紹介します。</p>
<p class="meta">最終確認 {e(checked)} ・ {len(d["picks"])}件</p>
</div></header>
<nav aria-label="ページ内の目次"><div class="in"><a href="./">トップへ</a><a href="#list">一覧</a><a href="#policy">選び方のきまり</a></div></nav>
<main>
<section class="band" id="list"><div class="wrap">
<h2>いま紹介しているページ</h2>
<p class="intro">今は国や公的機関のページだけです。実際に副業をしている人の記録や、NPOや地域の団体のページも、確かめられたものから足していきます。</p>
<div class="picks">{cards}</div>
</div></section>
<section class="band sec" id="policy"><div class="wrap">
<h2>選び方のきまり</h2>
<div class="pol">
<div class="item"><div class="ih"><span class="dot">{ic("check")}</span><h3>載せる基準</h3></div><ul>{pol}</ul></div>
<div class="item"><div class="ih"><span class="dot r">{ic("ban")}</span><h3>しないこと</h3></div><ul>{rules}</ul></div>
</div>
</div></section>
</main>
<footer class="band"><div class="wrap"><p class="meta" style="margin:0"><a href="./">はじめて副業ナビ</a> ・ {e(checked)}更新</p></div></footer>
</body>
</html>
'''
open(os.path.join(site, 'horidashi.html'), 'w', encoding='utf-8').write(page)
print('built horidashi.html:', len(d['picks']), 'picks')
# simple look (see data/simple.py)
import runpy as _rp
_rp.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'simple.py'))['apply'](os.path.join(site, 'horidashi.html'))
