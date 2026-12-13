#!/usr/bin/env python3
"""Build kangae.html (ゆうの考え). Opinions and experience of the site's maker, kept apart from sourced facts.
Usage: python3 -I data/build_kangae.py SITE_DIR
Each entry is the maker's own view, labeled as such. Facts that sit beside a view carry their source.
No ads or affiliate links on this page, ever. Name no individual people, channels or companies.
"""
import sys, re, os
site = sys.argv[1]
idx = open(os.path.join(site, 'index.html'), encoding='utf-8').read()
style = re.search(r'<style>([\s\S]*?)</style>', idx).group(1)
sprite = re.search(r'<svg width="0" height="0"[\s\S]*?</svg>', idx).group(0)
GA = re.search(r'<!-- Google tag \(gtag\.js\) -->[\s\S]*?</script>\s*<script>[\s\S]*?</script>\n', idx)
GA = GA.group(0) if GA else ''
CHECKED = '2026年12月13日'
def a(u, t): return f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'
FSA_2019 = 'https://www.fsa.go.jp/singi/singi_kinyu/tosin/20190603/01.pdf'
FSA_2022 = 'https://www.fsa.go.jp/singi/singi_kinyu/soukai/siryou/2022_0930/1.pdf'
FSA_FX = 'https://www.fsa.go.jp/ordinary/iwagai/index.html'
MHLW_IZON = 'https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/0000070789.html'
style += '''
.kangae-note{border:3px solid var(--ink);background:#fff8e1;padding:12px 14px;margin:12px 0}
.fact{margin:0 14px 12px;padding:10px 12px;border-left:4px solid var(--slate);background:var(--panel);font-size:.95em}
.fact b{display:block;margin-bottom:4px}
'''
HELP = f'''<div class="askwin" style="margin-bottom:10px"><p class="asklabel">▶ つらいときの相談先</p><ul style="margin:0;padding-left:1.3em"><li>こころの健康相談統一ダイヤル：0570-064-556（受付の曜日と時間は都道府県によってちがいます）</li><li>いのちの電話：0120-783-556（無料、毎日16時から21時）</li><li>借金の相談：法テラス・サポートダイヤル 0570-078374（平日9時から21時、土曜9時から17時）</li><li>お金の契約のトラブル：消費者ホットライン 188</li><li>依存症の相談先：{a(MHLW_IZON, "厚生労働省の依存症対策のページ")}</li></ul></div>'''
def entry(n, title, views, fact=None, extra=''):
    body = ''.join(f'<p class="asknote"{" style=\"margin-top:0\"" if i == 0 else ""}>{v}</p>' for i, v in enumerate(views))
    f = f'<div class="fact"><b>確かめた事実</b>{fact}</div>' if fact else ''
    return f'<details class="ask"><summary>{n}. {title}</summary>{body}{f}{extra}</details>\n'
E = [
 entry(1, '「2000万円足りない」とNISAは、投資へ向かわせる仕組みだと思う', [
   '「老後に2000万円足りない」と言われると、だれでも不安になります。そこに「NISAがある」と聞くと、「足りない分を増やさないといけない」という気持ちと、「税金がかからないならお得だ」という気持ちが、同時に動きます。この二つが重なって、お金が投資に向かう仕組みになっていると、私は考えています。'],
   f'「2000万円」は、金融庁の審議会の報告書（2019年6月3日）にある単純計算です。夫65歳以上・妻60歳以上の無職の夫婦の世帯で、毎月の不足額の平均が約5万円、あと20〜30年あるとすると、不足額の総額は1,300万円〜2,000万円になる、という計算です。国は2022年に「貯蓄から投資へのシフトを大胆・抜本的に進める」とし、「資産所得倍増プラン」を作るとしています。なお、NISAで国がすすめる長期・積立・分散と、少ない元手で大きく取引するやり方は、性質がちがいます（<a href="nagare.html#shikumi">お金の流れ</a>の4）。<br>出典：{a(FSA_2019, "金融審議会 市場ワーキング・グループ報告書（2019年6月3日）")}、{a(FSA_2022, "金融庁 金融審議会総会の説明資料（2022年9月30日）")}'),
 entry(2, '「1〜2倍くらいまで」という目安は、守りにくいと思う', [
   '解説などで「1〜2倍くらいまでにおさえる」という目安を見かけることがあります。でも、上限の25倍まで使える仕組みなら、損を取り返したいときや欲が出たときに、25倍まで使ってしまうと私は思います。守れない目安は、守りになりません。'],
   f'個人の為替の証拠金取引では、取引額の4%以上の証拠金が必要で、取引は最大25倍までです。「1〜2倍」という目安を示す公的な資料は、このサイトでは見つけられませんでした。くわしくは<a href="annai.html#mamoru">お金を守る</a>の8。<br>出典：{a(FSA_FX, "金融庁「外国為替証拠金取引について」")}'),
 entry(3, 'お金を持っている人ほど、すすめられやすいと思う', [
   '退職金のように、まとまったお金が入った人ほど、売る側から声をかけられやすいと感じています。銀行の窓口のように、ふだん信頼している相手からすすめられると、断りにくいものです。',
   '「だれが、どれくらい、どんな取引をすすめているか」は、このサイトでは数字で確かめられていません。私の見方として書いています。'],
   '大きなお金が入ったときの守り方は、<a href="annai.html#mamoru">お金を守る</a>の7にまとめています（出典つき）。'),
 entry(4, '負けたお金が、広告になって戻ってくるように見える', [
   '利用者が負けて会社に入ったお金が広告になり、その広告を見た新しい人が始める。私には、そういう輪に見えます。広告がたくさん出ているのは、それだけ利用者のお金が入っているからではないか、と考えています。'],
   '会社に手数料などが入る仕組みは、<a href="nagare.html#shikumi">お金の流れ</a>の5にあります（出典つき）。広告の輪の図は、このサイトの考え方を図にしたものです。'),
 entry(5, '取引のほかが、楽しく感じられなくなった', [
   '続けているうちに、テレビもアニメもゲームも、前ほど楽しく感じなくなりました。頭が「取引だけが楽しい」と思いこんでいるような感じでした。ふつうならゲームがつまらなくなったら、別の楽しみ方を探します。でもそのときは、気持ちがまた取引に向かっていき、頭ではそれを止められませんでした。',
   '私はこれを、ドーパミンの感じ方が変わってしまったのだと受け止めています。これは私の体験と考えで、医学的に確かめたものではありません。'],
   '依存が進むと、ほかのことへの関心が薄くなることがあると、公的な資料は説明しています。くわしくは<a href="nagare.html#keisan">損の計算機</a>の下の「一度あの気持ちよさを知ると、やめにくくなるわけ」（出典つき）。'),
 entry(6, 'この取引の作りには、抜け出す仕組みがほぼない', [
   '始めるための入口はたくさん用意されているのに、やめるための出口はほとんど用意されていない、と私は思います。自分も、やめたくてもやめられない時期がありました（<a href="nagare.html#shikumi">お金の流れ</a>の13）。',
   'だから、いちばんの守りは、始める前に立ち止まることです。すでに始めている人は、ひとりで抱えずに、だれかに話してください。依存症も、治療と支援で回復できると厚生労働省はしています。'],
   None, HELP),
]
items = ''.join(E)
page = f'''<!DOCTYPE html>
<html lang="ja">
<head>
{GA}<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>ゆうの考え｜はじめて副業ナビ</title>
<meta name="description" content="はじめて副業ナビの作り手「ゆう」の考えと体験。ひとりの意見で、確かめた事実ではありません。事実と出典は、意見とは分けて書いています。">
<meta name="robots" content="index,follow">
<link rel="canonical" href="https://hatyu21-png.github.io/kangae.html">
<meta property="og:type" content="article">
<meta property="og:locale" content="ja_JP">
<meta property="og:site_name" content="はじめて副業ナビ">
<meta property="og:title" content="ゆうの考え">
<meta property="og:url" content="https://hatyu21-png.github.io/kangae.html">
<meta property="og:description" content="作り手の考えと体験。ひとりの意見で、確かめた事実ではありません。">
<meta name="theme-color" content="#ffffff">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=DotGothic16&display=swap" rel="stylesheet">
<link href="https://fonts.googleapis.com/css2?family=M+PLUS+Rounded+1c:wght@400;500;700;800;900&family=Kaisei+Decol:wght@700&family=BIZ+UDPGothic:wght@400;700&family=Noto+Sans+JP:wght@400;500;700&display=swap" rel="stylesheet">
<style>{style}</style>
</head>
<body>
{sprite}
<header class="band"><div class="wrap">
<a class="tab" href="./" style="text-decoration:none">はじめて副業ナビ</a>
<h1>ゆうの考え</h1>
<p class="lede">このサイトの作り手「ゆう」が、思っていることをそのまま書くページです。</p>
<p class="meta">最終確認 {CHECKED} ・ 特定の人や会社を指すものではありません</p>
</div></header>
<nav aria-label="ページ内の目次"><div class="in"><a href="./">トップへ</a><a href="annai.html#mamoru">お金を守る</a><a href="nagare.html">お金の流れ</a></div></nav>
<main>
<section class="band sec" id="kangae"><div class="wrap">
<h2>作り手の考えと体験</h2>
<div class="kangae-note"><b>このページについて</b><br>ここに書くのは、ひとりの考えと体験です。確かめた事実ではありません。事実として確かめたことは「確かめた事実」の箱に出典つきで分けて書き、くわしくは<a href="nagare.html">お金の流れ</a>と<a href="annai.html#mamoru">お金を守る</a>にあります。特定の商品をすすめたり、投資を否定したりするものではありません。</div>
<p class="intro">下の題目を押すと、中身が開きます。</p>
<div class="asks">
{items}</div>
</div></section>
</main>
<footer class="band"><div class="wrap"><p class="meta" style="margin:0"><a href="./">はじめて副業ナビ</a> ・ {CHECKED}更新</p></div></footer>
</body>
</html>
'''
open(os.path.join(site, 'kangae.html'), 'w', encoding='utf-8').write(page)
print('built kangae.html')
import runpy as _rp
_rp.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'simple.py'))['apply'](os.path.join(site, 'kangae.html'))
