#!/usr/bin/env python3
"""Build kiki.html (お金と詐欺の危機管理) from data/alerts.json.
Usage: python3 -I data/build_kiki.py SITE_DIR
Regular update: add new official warnings (newest first) to data/alerts.json, set "checked", run this.
This page has no ad slots on purpose.
"""
import json, sys, html, re, os
site = sys.argv[1]
d = json.load(open(os.path.join(site, 'data', 'alerts.json'), encoding='utf-8'))
idx = open(os.path.join(site, 'index.html'), encoding='utf-8').read()
style = re.search(r'<style>([\s\S]*?)</style>', idx).group(1)
style = re.sub(r'/\*[\s\S]*?\*/', '', style, count=1)
sprite = re.search(r'<svg width="0" height="0"[\s\S]*?</svg>', idx).group(0)
e = html.escape
def ic(n): return f'<svg class="ic" aria-hidden="true"><use href="#i-{e(n)}"/></svg>'
def jd(s):
    y, m, dd = s.split('-'); return f'{int(y)}年{int(m)}月{int(dd)}日'
style += '''
.alerts{list-style:none;margin:12px 0 0;padding:0;display:grid;gap:12px}
.alerts li{display:grid;grid-template-columns:auto minmax(0,1fr);gap:6px 16px;background:var(--paper);border:2px solid var(--coralsoft);border-radius:20px;padding:14px 16px}
.alerts time{font-weight:800;font-family:"M PLUS Rounded 1c",sans-serif;white-space:nowrap;color:var(--red)}
.alerts .w{font-size:14px;color:var(--sub)}
.alerts p{grid-column:2;margin:0}
.stop{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;margin-top:12px}
.stop div{background:var(--coralsoft);border-radius:20px;padding:16px}
.stop b{display:block;font-family:"M PLUS Rounded 1c",sans-serif;font-size:18px;margin:8px 0 4px}
.stop .dot{background:var(--paper)}
.lev{background:var(--panel);border-radius:20px;padding:18px;margin-top:16px}
.lr{display:grid;grid-template-columns:minmax(0,8em) minmax(0,1fr) auto;gap:10px;align-items:center;margin-bottom:8px}
.lr .t{height:24px;background:var(--paper);border-radius:999px;overflow:hidden}
.lr .t i{display:block;height:100%;background:var(--slate)}
.lr.hot .t i{background:var(--red)}
.lr .v{font-weight:700;white-space:nowrap}
@media(max-width:720px){.stop{grid-template-columns:minmax(0,1fr)}.alerts li{grid-template-columns:minmax(0,1fr)}.alerts p{grid-column:1}}
'''
alerts = ''.join(f'<li><time datetime="{e(a["date"])}">{e(jd(a["date"]))}</time><span class="w">{e(a["who"])}</span><p>{e(a["text"])} <a href="{e(a["url"])}" target="_blank" rel="noopener">発表を読む</a></p></li>' for a in d['alerts'])
checked = jd(d['checked'])
FSA_SNS = 'https://www.fsa.go.jp/receipt/toushisagi_koukoku/shuhou.html'
FSA_FX = 'https://www.fsa.go.jp/ordinary/iwagai/index.html'
FSA_MU = 'https://www.fsa.go.jp/ordinary/chuui/mutouroku.html'
ld = json.dumps({"@context":"https://schema.org","@type":"WebPage","name":"お金と詐欺の危機管理",
    "url":"https://hatyu21-png.github.io/kiki.html","inLanguage":"ja","dateModified":d['checked'],
    "isPartOf":{"@type":"WebSite","name":"はじめて福業ナビ","url":"https://hatyu21-png.github.io/"},
    "description":"金融庁、警察庁、国民生活センターの発表をもとに、SNS型投資詐欺の手口と見分け方、レバレッジ取引など合法な取引にもある損失のリスク、相談先をまとめたページ。最近の注意情報を日付つきで載せています。"},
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
<title>お金と詐欺の危機管理｜はじめて福業ナビ</title>
<meta name="description" content="SNS型投資詐欺の手口と見分け方、レバレッジ取引など合法な取引にもある損失のリスク、困ったときの相談先を、金融庁、警察庁、国民生活センターの発表をもとにまとめました。最近の注意情報も日付つきで載せています。">
<meta name="robots" content="index,follow">
<link rel="canonical" href="https://hatyu21-png.github.io/kiki.html">
<meta property="og:type" content="article">
<meta property="og:locale" content="ja_JP">
<meta property="og:site_name" content="はじめて福業ナビ">
<meta property="og:title" content="お金と詐欺の危機管理">
<meta property="og:url" content="https://hatyu21-png.github.io/kiki.html">
<meta name="theme-color" content="#ffffff">
<script type="application/ld+json">{ld}</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=M+PLUS+Rounded+1c:wght@400;500;700;800;900&family=Kaisei+Decol:wght@700&family=BIZ+UDPGothic:wght@400;700&family=Noto+Sans+JP:wght@400;500;700&display=swap" rel="stylesheet">
<style>{style}</style>
</head>
<body>
{sprite}
<header class="band"><div class="wrap">
<a class="tab" href="./" style="text-decoration:none">はじめて福業ナビ</a>
<h1>お金と詐欺の危機管理</h1>
<p class="lede">「必ずもうかる」「AIが自動で増やす」という話の多くは、お金をだまし取る入口です。法律で認められた取引でも、お金が減ることはあります。公的な発表をもとに、守り方をまとめました。このページに広告は置いていません。</p>
<p class="meta">最終確認 {e(checked)}</p>
</div></header>
<nav aria-label="ページ内の目次"><div class="in"><a href="./">トップへ</a><a href="#news">最近の注意情報</a><a href="#stop">ここで止まる3つ</a><a href="#sns">SNSの投資詐欺</a><a href="#fx">レバレッジ取引のリスク</a><a href="#ask">相談先</a></div></nav>
<main>
<section class="band" id="news"><div class="wrap">
<h2>最近の注意情報</h2>
<p class="intro">国や公的機関が出した注意を、新しい順に載せています。</p>
<ul class="alerts">{alerts}</ul>
</div></section>
<section class="band sec" id="stop"><div class="wrap">
<h2>この3つが出たら、お金を払う前に止まる</h2>
<p class="intro">金融庁の注意喚起のページから、見分けるときの手がかりを3つ選びました。</p>
<div class="stop">
<div><span class="dot r">{ic("building")}</span><b>登録がない業者</b>金融庁の「金融事業者一括検索機能」で、名前や電話番号から、金融庁の登録などを受けた業者かどうかを調べられます。</div>
<div><span class="dot r">{ic("card")}</span><b>個人名義の口座への入金</b>入金の際に、証券会社が個人名義の銀行口座を指定することはありません。</div>
<div><span class="dot r">{ic("ban")}</span><b>まとまった額が出金できない</b>最初は出金できても、まとまった金額を出金しようとすると理由をつけて断られ、その後出金できなくなる手口があります。</div>
</div>
<p class="src">出典：<a href="{FSA_SNS}" target="_blank" rel="noopener">金融庁「それ詐欺です！SNS上の投資勧誘にご注意ください！」（2026年3月5日更新）</a></p>
</div></section>
<section class="band sec" id="sns"><div class="wrap">
<h2>SNSの投資詐欺：金融庁が挙げる手口</h2>
<div class="grid2">
<div class="item"><div class="ih"><span class="dot r">{ic("chat")}</span><h3>非公開のグループチャットに誘う</h3></div><p>投資の投稿をフォローするとメッセージが届き、非公開のグループに誘われます。「講師」役や、もうかっているふりをする「サクラ」がいます。</p></div>
<div class="item"><div class="ih"><span class="dot r">{ic("chip")}</span><h3>AI診断を装う</h3></div><p>AI診断の分析レポートを名目にサイトへ誘い、そこからSNSに移して投資の話を持ちかけます。</p></div>
<div class="item"><div class="ih"><span class="dot r">{ic("star")}</span><h3>本物の会社や「政府公認」を名乗る</h3></div><p>実在する会社の名前や偽の登録番号、要人の画像を使った偽ニュース、「金融庁の免許あり」といった偽の表示で信用させます。</p></div>
<div class="item"><div class="ih"><span class="dot r">{ic("trend")}</span><h3>もうかって見える偽のアプリ</h3></div><p>偽のアプリで、振り込んだお金や利益が残高にあるように見せます。最初は出金できても、まとまった額は理由をつけて断られます。</p></div>
</div>
<p class="src">出典：<a href="{FSA_SNS}" target="_blank" rel="noopener">金融庁「それ詐欺です！SNS上の投資勧誘にご注意ください！」</a>。金融庁は、ここに挙げた手口がすべてではないとしています。無登録で営業しているとして警告を受けた業者の名前は<a href="{FSA_MU}" target="_blank" rel="noopener">金融庁の一覧</a>で確かめられます。</p>
</div></section>
<section class="band sec" id="fx"><div class="wrap">
<h2>合法な取引でも、お金は減ることがある：為替の証拠金取引の例</h2>
<p class="intro">外国為替証拠金取引は、登録を受けた業者となら法律で認められた取引です。それでも金融庁は、外国為替証拠金取引を「証拠金以上の多額の損失が生じるおそれのある非常にリスクの高い商品」と説明しています。</p>
<div class="lev">
<h3>預けたお金の最大25倍の額を取引できる</h3>
<p>個人の為替の証拠金取引では、取引額の4%以上を証拠金として預ける決まりです。レバレッジにすると25倍までです。下は、10万円を預けて上限まで取引したときの計算例です。</p>
<div class="lr"><span>預けたお金</span><div class="t"><i style="width:4%"></i></div><span class="v">10万円</span></div>
<div class="lr hot"><span>取引できる額</span><div class="t"><i style="width:100%"></i></div><span class="v">250万円</span></div>
<p style="margin:8px 0 0">この場合、相場が4%不利に動くだけで、損は10万円になり、預けたお金と同じ額です。相場が急に動くと、預けた額を上回る損が出ることもあると金融庁は説明しています。</p>
</div>
<div class="notice" style="margin-top:16px">{ic("eye")}<p style="margin:0">為替の証拠金取引で損をする人の割合について、国や公的機関が出した信頼できる数字は、このページを作った時点では見つけられませんでした。数字がない分、「損をすることがある」「預けた額以上に損することもある」という公式の説明だけを載せています。</p></div>
<p class="src">商品ごとの損をした人の割合は<a href="nagare.html">稼げる話のお金の流れ</a>にまとめています。出典：<a href="{FSA_FX}" target="_blank" rel="noopener">金融庁「外国為替証拠金取引について」</a>。計算例はこのサイトによるものです。このページは投資を勧めるものでも、避けるよう指示するものでもありません。</p>
</div></section>
<section class="band sec" id="ask"><div class="wrap">
<h2>困ったときの相談先</h2>
<div class="grid2">
<div class="item"><div class="ih"><span class="dot">{ic("phone")}</span><h3>金融庁 金融サービス利用者相談室</h3></div><p>電話 0570-016811。平日の10時から17時です。詐欺的な投資の相談ができます。</p><p class="src"><a href="{FSA_SNS}" target="_blank" rel="noopener">金融庁</a></p></div>
<div class="item"><div class="ih"><span class="dot r">{ic("phone")}</span><h3>警察相談専用電話 #9110</h3></div><p>詐欺の疑いが強いときや、すでにお金を払ってしまったときに。受付は原則として平日8時30分から17時15分です。</p><p class="src"><a href="{FSA_SNS}" target="_blank" rel="noopener">金融庁</a></p></div>
<div class="item"><div class="ih"><span class="dot">{ic("phone")}</span><h3>消費者ホットライン 188</h3></div><p>講座や副業の契約で困ったときに、近くの消費生活センターにつながります。</p><p class="src"><a href="https://www.kokusen.go.jp/news/data/n-20260519_1.html" target="_blank" rel="noopener">国民生活センター</a></p></div>
<div class="item"><div class="ih"><span class="dot">{ic("phone")}</span><h3>金融庁 詐欺的な投資に関する相談ダイヤル</h3></div><p>電話 0570-050588。平日の10時から17時です。あやしい投資の誘いを相談できます。</p><p class="src"><a href="https://www.fsa.go.jp/news/r5/sonota/20240619/toshisagi.html" target="_blank" rel="noopener">金融庁、2024年6月19日</a></p></div>
<div class="item"><div class="ih"><span class="dot">{ic("phone")}</span><h3>日本貸金業協会 貸金業相談・紛争解決センター</h3></div><p>電話 0570-051-051。平日の9時から17時です。借金、返済、貸付自粛の相談ができます。</p><p class="src"><a href="https://www.j-fsa.or.jp/personal/" target="_blank" rel="noopener">日本貸金業協会</a></p></div>
<div class="item"><div class="ih"><span class="dot">{ic("phone")}</span><h3>法テラス・サポートダイヤル</h3></div><p>電話 0570-078374。平日の9時から21時、土曜の9時から17時です。法律のもめごとの相談先を案内しています。</p><p class="src"><a href="https://www.houterasu.or.jp/site/soudanmadoguchi-houseido/support-dial.html" target="_blank" rel="noopener">法テラス</a></p></div>
</div>
<p class="intro" style="margin-top:16px">もう払ってしまったときの手順は<a href="annai.html#paid">はじめての副業ガイド</a>に、「お金を取り戻します」という業者への注意は上の<a href="#news">最近の注意情報</a>にあります。つらい気持ちのときの相談先は<a href="furimawasarenai.html#soudan">振り回されない・ためこまないしくみ</a>にまとめています。</p>
</div></section>
</main>
<footer class="band"><div class="wrap"><p class="meta" style="margin:0"><a href="./">はじめて福業ナビ</a> ・ {e(checked)}更新</p></div></footer>
</body>
</html>
'''
open(os.path.join(site, 'kiki.html'), 'w', encoding='utf-8').write(page)
print('built kiki.html:', len(d['alerts']), 'alerts')
# simple look (see data/simple.py)
import runpy as _rp
_rp.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'simple.py'))['apply'](os.path.join(site, 'kiki.html'))
