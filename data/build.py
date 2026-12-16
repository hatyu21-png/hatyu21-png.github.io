#!/usr/bin/env python3
"""Build komarigoto.html from data/reports.json.
Usage: python3 -I data/build.py SITE_DIR
Daily update: add a new report (newest first) to data/reports.json, run this, commit.
Each report: {date, summary[], stats[] (optional: {n, l, who, url}, 2 to 4 key figures), items[{cat,text,who,date,url}]}.
Ad slots: an <aside class="ad"> with <!-- AD:name --> stays hidden until ad code replaces the comment.
AD_PREVIEW=1 shows the empty slots for a preview.
"""
import json, sys, html, re, os
site = sys.argv[1]
d = json.load(open(os.path.join(site, 'data', 'reports.json'), encoding='utf-8'))
cats = {c['id']: c['name'] for c in d['categories']}
ICON = {'money':'yen','time':'clock','work':'bag','company':'building','tax':'receipt','scam':'alert','ai':'chip','anxiety':'cloud'}
idx = open(os.path.join(site, 'index.html'), encoding='utf-8').read()
sprite = re.search(r'<svg width="0" height="0"[\s\S]*?</svg>', idx).group(0)
def ic(cat):
    return f'<svg class="ic" aria-hidden="true"><use href="#i-{ICON.get(cat, "alert")}"/></svg>'
def dot(cat):
    return f'<span class="dot{" r" if cat == "scam" else ""}">{ic(cat)}</span>'
reports = sorted(d['reports'], key=lambda r: r['date'], reverse=True)
AD_PREVIEW = os.environ.get('AD_PREVIEW') == '1'
def ADSLOT(name):
    inner = '<div class="ad-ph">広告の枠（公開サイトでは、広告を入れるまで表示されません）</div>' if AD_PREVIEW else f'<!-- AD:{name} -->'
    return f'<aside class="ad" aria-label="広告"><span class="adl">広告</span><div class="ad-in">{inner}</div></aside>'
e = html.escape
def jdate(s):
    if not s: return '日付記載なし'
    p = s.split('-')
    out = f'{int(p[0])}年'
    if len(p) > 1: out += f'{int(p[1])}月'
    if len(p) > 2: out += f'{int(p[2])}日'
    return out
style = re.search(r'<style>([\s\S]*?)</style>', idx).group(1)
style = re.sub(r'/\*[\s\S]*?\*/', '', style, count=1)
style += '''
.rows{display:grid;gap:10px;margin-top:12px}
.row{display:grid;grid-template-columns:minmax(0,15em) minmax(0,1fr) 3.5em;gap:12px;align-items:center}
.row .nm{display:flex;gap:8px;align-items:center}
.row .nm .ic{color:var(--slate)}
.row.today .bar2 i{background:var(--red)}
.stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(13em,1fr));gap:12px;margin:14px 0 18px}
.stat{background:var(--paper);padding:14px 16px}
.stat .n{font-family:"Noto Serif JP",serif;font-size:clamp(30px,4vw,40px);font-weight:700;line-height:1.1;white-space:nowrap}
.stat .pb{height:8px;background:var(--panel);margin:8px 0}
.stat .pb i{display:block;height:100%;background:var(--slate)}
.stat .l{font-size:15px}
.tiles{display:flex;flex-wrap:wrap;gap:8px;margin:8px 0 18px}
.tiles span{display:inline-flex;gap:6px;align-items:center;background:var(--paper);padding:6px 10px;font-size:14px;font-weight:500}
.tiles .ic{width:20px;height:20px;color:var(--slate)}
.tiles .s .ic{color:var(--red)}
.items li{display:grid;grid-template-columns:44px minmax(0,1fr);gap:14px}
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
    f'<div class="row{" today" if c in latest_cats else ""}"><div class="nm">{ic(c)}{e(cats[c])}{"<span class=\"new\">今日も</span>" if c in latest_cats else ""}</div>'
    f'<div class="bar2"><i style="width:{n/mx*100:.0f}%"></i></div><div class="num">{n}件</div></div>'
    for c, n in sorted(total.items(), key=lambda x: -x[1]))
def items_html(r):
    return ''.join(
        f'<li>{dot(it["cat"])}<div><span class="tag{" r" if it["cat"] == "scam" else ""}">{e(cats[it["cat"]])}</span><p>{e(it["text"])}</p>'
        f'<p class="src">出典：<a href="{e(it["url"])}" target="_blank" rel="noopener">{e(it["who"])}</a>（{e(jdate(it["date"]))}）</p></div></li>'
        for it in r['items'])
def stats_html(r):
    out = ''
    for st in r.get('stats', []):
        n = st['n']
        pb = ''
        if n.endswith('%'):
            try: pb = f'<div class="pb"><i style="width:{float(n[:-1]):.1f}%"></i></div>'
            except ValueError: pb = ''
        out += (f'<div class="stat"><div class="n">{e(n)}</div>{pb}<div class="l">{e(st["l"])}</div>'
                f'<p class="src"><a href="{e(st["url"])}" target="_blank" rel="noopener">{e(st["who"])}</a></p></div>')
    return f'<div class="stats">{out}</div>' if out else ''
def tiles_html(r):
    return '<div class="tiles" aria-label="見つけた困り事の分類">' + ''.join(
        f'<span class="{"s" if it["cat"] == "scam" else ""}">{ic(it["cat"])}{e(cats[it["cat"]])}</span>' for it in r['items']) + '</div>'
arts = ''.join(
    f'<article id="d-{e(r["date"])}"><h2>{e(jdate(r["date"]))}の困り事</h2>{stats_html(r) if r is not latest else ""}'
    f'<h3>分析</h3><ul class="sum">{"".join(f"<li>{e(s)}</li>" for s in r["summary"])}</ul>'
    f'<h3>見つけた困り事（{len(r["items"])}件）</h3><ul class="items">{items_html(r)}</ul></article>'
    for r in reports)
day_links = ''.join(f'<a href="#d-{e(r["date"])}">{e(jdate(r["date"]))}</a>' for r in reports)
ld = json.dumps({"@context":"https://schema.org","@type":"WebPage","name":"副業とAIの困り事レポート",
    "url":"https://hatyu21-png.github.io/komarigoto.html","inLanguage":"ja","dateModified":latest['date'],
    "isPartOf":{"@type":"WebSite","name":"はじめて福業ナビ","url":"https://hatyu21-png.github.io/"},
    "description":"副業とAIまわりの世の中の困り事を、公開されている調査や公的機関の発表から毎日集め、分析して日付ごとに載せるページ。"},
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
<title>副業とAIの困り事レポート｜はじめて福業ナビ</title>
<meta name="description" content="副業とAIまわりの困り事を、公開されている調査や公的機関の発表から毎日集め、分析して日付ごとに載せています。最新は{e(jdate(latest['date']))}。すべて出典つきです。">
<meta name="robots" content="index,follow">
<link rel="canonical" href="https://hatyu21-png.github.io/komarigoto.html">
<meta property="og:type" content="article">
<meta property="og:locale" content="ja_JP">
<meta property="og:site_name" content="はじめて福業ナビ">
<meta property="og:title" content="副業とAIの困り事レポート">
<meta property="og:url" content="https://hatyu21-png.github.io/komarigoto.html">
<meta name="theme-color" content="#ffffff">
<script type="application/ld+json">{ld}</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=M+PLUS+Rounded+1c:wght@400;500;700;800;900&family=Kaisei+Decol:wght@700&family=BIZ+UDPGothic:wght@400;700&family=Noto+Sans+JP:wght@400;500;700&display=swap" rel="stylesheet">
<style>{style}</style>
</head>
<body>
{sprite}
<header class="band" style="padding-bottom:0"><div class="wrap">
<a class="tab" href="./" style="text-decoration:none">はじめて福業ナビ</a>
<h1>副業とAIの困り事レポート</h1>
<p class="lede">副業とAIまわりで、世の中の人が困っていることを毎日集めて、分析して載せています。集めるのは公開されている調査、公的機関の発表、相談サイトで、どれも出典つきです。</p>
<p class="meta">最終更新 {e(jdate(latest['date']))}</p>
</div></header>
<nav aria-label="ページ内の目次"><div class="in"><a href="./">トップへ</a><a href="#latest">最新の分析</a><a href="#age">40代・50代</a><a href="#trend">これまでの傾向</a>{day_links}<a href="#how">集め方</a></div></nav>
<main>
<section class="band" id="latest"><div class="wrap">
<div class="hero" style="grid-template-columns:minmax(0,1fr)">
<div><h2>{e(jdate(latest['date']))}の分析</h2>{stats_html(latest)}<h3>今日見つけた困り事（{len(latest['items'])}件）</h3>{tiles_html(latest)}<h3>読み取れること</h3><ul class="sum">{"".join(f"<li>{e(s)}</li>" for s in latest["summary"])}</ul></div>
</div></div></section>
<section class="band sec" id="age"><div class="wrap">
<h2>40代・50代の困りごと</h2>
<p class="intro">40代・50代が困っていることを、公開された調査から集めています。人の名前やひとりの体験はのせず、調査の傾向だけを書きます。数字は各調査の発表どおりで、調べた人の範囲はそれぞれ違います。</p>
<h3>体の変化</h3><ul class="sum"><li>40代・50代は、疲れとストレスの度合いがどちらも強い年代という結果でした。全体でも、イライラやストレスを感じる人は60%でした（クロス・マーケティング、全国18〜79歳3,000人、2026年11月）。<a href="https://www.cross-m.co.jp/news/release/20261127" rel="noopener">出典</a></li><li>50歳の85.8%が、30〜40代のころより体や頭の衰えを感じていて、49.4%が記憶力の低下を感じています（ピクシーダストテクノロジーズ、50歳1,000人、2026年）。<a href="https://www.daily.co.jp/society/life/2026/07/13/0020584678.shtml" rel="noopener">出典</a></li><li>老眼で手元やスマホの文字が見えにくいと感じていても、老眼鏡を使っている人は半分ほど（53.81%）です（介護ポストセブン、2025年）。<a href="https://www.nippon.com/ja/japan-data/h02583/" rel="noopener">出典</a></li></ul><h3>仕事と収入</h3><ul class="sum"><li>50歳の64.9%が、AIやデジタルの変化についていくために学び続ける自信がないと答えています（上と同じ50歳の調査）。<a href="https://www.daily.co.jp/society/life/2026/07/13/0020584678.shtml" rel="noopener">出典</a></li><li>40代・50代の正社員の26.9%は直属の上司が年下で、そのうち53.5%が世代の差を感じています（マイナビ、2026年）。<a href="https://career-research.mynavi.jp/reserch/20260828_114482/" rel="noopener">出典</a></li><li>上場企業の早期・希望退職の募集は、2025年度に46社・20,781人で、前の年度の約2.5倍でした。募集した会社の69.6%は黒字でした（東京商工リサーチ）。対象の年齢は記事に書かれていません。<a href="https://webtan.impress.co.jp/n/2026/05/12/52595" rel="noopener">出典</a></li></ul><h3>親の介護</h3><ul class="sum"><li>親の介護でいちばん不安なのは費用（28.1%）、次が「何から始めればいいか分からない」（19.2%）です。仕事との両立が不安な人は59.6%でした（NEXER Groupほか、631人、2026年。年代別の数字はありません）。<a href="https://dime.jp/genre/2175244/" rel="noopener">出典</a></li><li>介護で仕事を辞めた人の60.3%は、介護休業やテレワークなどの制度を使ったうえで辞めていました（NPO法人となりのかいご「介護離職白書2026」）。<a href="https://newscast.jp/smart/news/4442288" rel="noopener">出典</a></li><li>仕事をしながら家族の介護をする人は、2030年に約318万人、経済の損失は約9兆円になると、国は見積もっています（経済産業省）。<a href="https://www.meti.go.jp/press/2023/03/20240326003/20240326003.html" rel="noopener">出典</a></li></ul><h3>親世代のこと</h3><ul class="sum"><li>60〜79歳の79.3%が冬に何らかの体の不調を感じていて、いちばん多いのは手足の冷え（42.8%）でした。不調を感じる人の30.6%が外出や旅行を控えたりあきらめたりし、37.9%は特に何もせず我慢や様子見、33.1%は誰にも話していませんでした（白寿生科学研究所、全国60〜79歳400人のネット調査、2026年11月、本人の申告）。<a href="https://prtimes.jp/main/html/rd/p/000000120.000078951.html" rel="noopener">出典</a></li><li>親世代（65〜79歳）の90.4%が「子どもに相続や遺品整理の負担をかけたくない」と答える一方、64.7%は「自分の物の片付けに子どもから口出しされたくない」と答えています。子世代（35〜59歳）では67.1%が「親が大切にしている物が何か知りたい」と答えました。親と子は別々の回答者です（バイセル総研、親世代・子世代それぞれ550人のネット調査、2026年11月。買取の会社が運営する調査です）。<a href="https://prtimes.jp/main/html/rd/p/000000259.000018121.html" rel="noopener">出典</a></li></ul><h3>老後のお金</h3><ul class="sum"><li>50代の78%が老後のお金に不安を感じています。必要だと思う額は2,000万〜3,000万円がいちばん多く、貯められると思う額は1,000万円未満がいちばん多い結果でした（NEXER Groupほか、20代〜50代以上の300人、2026年）。<a href="https://www.daily.co.jp/gossip/subculture/2026/07/16/0020596183.shtml" rel="noopener">出典</a></li></ul><h3>スマホとパスワード</h3><ul class="sum"><li>パスワードを使い回している人は84.3%で、50代と60代は紙のメモやノートで管理している人がいちばん多い結果でした（トレンドマイクロ、2026年）。<a href="https://atmarkit.itmedia.co.jp/ait/articles/2604/30/news045.html" rel="noopener">出典</a></li><li>携帯電話を一定期間持てなかった経験のある人の62.3%が、支払いが難しくなって解約しようとしたとき、Web手続きが分かりにくくて解約できず、請求が増えたと答えています。誰にも相談しなかった理由でいちばん多いのは「恥ずかしくて言えなかった」でした。回答者の年代は50代がいちばん多い調査です（誰でもスマホ リサーチセンター、604人、2026年）。<a href="https://www.daily.co.jp/society/life/2026/06/03/0020430857.shtml" rel="noopener">出典</a></li></ul><h3>物価と買い物</h3><ul class="sum"><li>物価高で暮らしが苦しくなったと感じる人は8割を超えています。50代以上は食品の買い物が「週3〜4回」の人がいちばん多く、味よりも新鮮さや国産を重視する傾向でした（日本生協連「家計・くらしの調査」、生協の組合員が対象、2026年7月発行）。<a href="https://jccu.coop/info/up_item/release_20260806_01_02.pdf" rel="noopener">出典</a></li><li>50代以上の42.9%が、商品の情報や値段の文字が小さくて読めない、見づらいと答えています。店内の案内表示が分かりにくい（49.6%）、パッケージだけでは詳しい商品情報が分からない（45.7%）という声も多い結果でした（STYZ・QO、週1回以上買い物をする全国20〜84歳1,133人、2026年8月）。<a href="https://resemom.jp/release/prtimes/20261207/237476.html" rel="noopener">出典</a></li></ul><h3>住まいのお金</h3><ul class="sum"><li>持ち家に住む40代以上302人のうち、83.4%が1年前より生活費が増えたと答え、92.7%が物価高が続くと将来の生活資金が不安だと答えています。家の維持で負担に感じる費用は、固定資産税・都市計画税（54.3%）、住宅設備の交換費（48.7%）、外壁・屋根などの修繕費（44.0%）の順でした（ヤマトハウステック、2026年12月4日のネット調査）。<a href="https://limo.media/articles/-/152251" rel="noopener">出典</a></li></ul>
<p class="note">買い物や家事など、毎日の暮らしの困りごとは、出典つきで集まりしだい足します。</p>
</div></section>
<section class="band sec" id="trend"><div class="wrap">
<h2>これまでの傾向</h2>
<p class="intro">分類ごとに、これまで見つけた記事や調査の数です。世の中での多さそのものではなく、このページで集めた数です。「今日も」は最新の日にも見つかった分類です。</p>
<div class="rows">{rows}</div>
</div></section>
{ADSLOT("report-1")}
<section class="band sec" id="log"><div class="wrap">
<h2 style="margin-bottom:0">日付ごとの記録</h2>
{arts}
</div></section>
<section class="band sec" id="how"><div class="wrap">
<h2>集め方</h2>
<p class="note">毎日、公的機関の発表、調査会社の発表、Q&amp;Aや相談のサイトなど公開されているページから、副業とAIまわりの困り事を探します。前の日までに載せたページは数えず、新しく見つけたものだけを足します。数字は各調査元の発表どおりで、調査ごとに対象や人数が違います。X、TikTok、Instagramの投稿は、ログインが必要なため見ていません。分析はこのサイトの読み方で、断定ではありません。</p>
</div></section>
</main>
<footer class="band"><div class="wrap"><p class="meta" style="margin:0"><a href="./">はじめて福業ナビ</a> ・ {e(jdate(latest['date']))}更新</p></div></footer>
</body>
</html>
'''
open(os.path.join(site, 'komarigoto.html'), 'w', encoding='utf-8').write(page)
print('built komarigoto.html:', len(reports), 'reports, latest', latest['date'])
# simple look (see data/simple.py)
import runpy as _rp
_rp.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'simple.py'))['apply'](os.path.join(site, 'komarigoto.html'))
