#!/usr/bin/env python3
"""Build majime.html (まじめな人・いい人が損をしやすいしくみ). Mechanisms behind "honest, kind people lose out", each from a named study or public explainer that was read.
Usage: python3 -I data/build_majime.py SITE_DIR
Every "why" carries a named public source that was read. No figures unless a named source gives them.
No ads, no product or service recommendations. Opinions go in kangae.html, not here.
"""
import sys, re, os, json
site = sys.argv[1]
idx = open(os.path.join(site, 'index.html'), encoding='utf-8').read()
style = re.search(r'<style>([\s\S]*?)</style>', idx).group(1)
sprite = re.search(r'<svg width="0" height="0"[\s\S]*?</svg>', idx).group(0)
GA = re.search(r'<!-- Google tag \(gtag\.js\) -->[\s\S]*?</script>\s*<script>[\s\S]*?</script>\n', idx)
GA = GA.group(0) if GA else ''
CHECKED = '2026年12月16日'
def a(u, t): return f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'


S = {
 'fehr': ('https://www.nature.com/articles/415137a.pdf', 'Fehr・Gächter「Altruistic punishment in humans」Nature 415号（2002年）'),
 'nobel': ('https://www.nobelprize.org/prizes/economic-sciences/2001/popular-information/', 'ノーベル財団「2001年ノーベル経済学賞の一般向け解説（情報の差がある市場）」'),
 'koval': ('https://pubmed.ncbi.nlm.nih.gov/25915137/', 'Koval ほか「The burden of responsibility」Journal of Personality and Social Psychology（2015年）'),
 'aea': ('https://www.aeaweb.org/research/women-men-promotable-task-differences', '米国経済学会 Research Highlight（2017年3月15日。Babcock・Recalde・Vesterlund・Weingart の研究、American Economic Review 2017年の紹介）'),
 'judge': ('https://pubmed.ncbi.nlm.nih.gov/22121889/', 'Judge・Livingston・Hurst「Do nice guys—and gals—really finish last?」Journal of Personality and Social Psychology（2012年）'),
 'grant': ('https://knowledge.wharton.upenn.edu/podcast/knowledge-at-wharton-podcast/givers-vs-takers-the-surprising-truth-about-who-gets-ahead/', 'Knowledge at Wharton「Givers vs. Takers」（2013年4月10日、組織心理学者アダム・グラントへのインタビュー）'),
}
def src(*keys): return '出典：' + '、'.join(a(*S[k]) for k in keys)

style += '''
/* MAJIME: */
.why{margin:0 0 12px;padding:10px 12px;border-left:4px solid var(--slate);background:var(--panel)}
.why b{display:block;margin-bottom:4px}
.mamoru{margin:0 0 12px;padding:10px 12px;border-left:4px solid var(--grass);background:var(--paper)}
.mamoru b{display:block;margin-bottom:4px}
.yomi{font-size:15px;color:var(--slate)}
.src{font-size:15px;margin:6px 0 14px}
.title-row{display:flex;align-items:center;gap:16px}
.title-row h1{margin:0}
.title-art{flex:none;width:72px;height:72px}
@media(max-width:600px){.title-row{gap:12px}.title-art{width:52px;height:52px}}
'''
_K = 'stroke="var(--ink)" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round"'
ART = (f'<svg class="title-art" viewBox="0 0 64 64" aria-hidden="true" focusable="false"><circle cx="32" cy="32" r="31" fill="var(--sunsoft)"/>'
       f'<path d="M32 14 V50 M22 50 H42" fill="none" {_K}/><path d="M14 26 L50 20" fill="none" {_K}/>'
       f'<path d="M14 26 L8 38 H20 Z" fill="var(--paper)" {_K}/><path d="M50 20 L44 32 H56 Z" fill="var(--paper)" {_K}/>'
       f'<circle cx="14" cy="34" r="3" fill="var(--sun)" {_K}/></svg>')

def sec(sid, title, body):
    return f'<section class="band sec" id="{sid}"><div class="wrap">\n<h2>{title}</h2>\n{body}\n</div></section>\n'
def why(t): return f'<div class="why"><b>なぜそうなるの？</b>{t}</div>'
def mamoru(t): return f'<div class="mamoru"><b>守る目で見ると</b>{t}</div>'
YOMI = '<span class="yomi">（ここはこのサイトの読み取りです）</span>'

SECS = [
 sec('ichigen', 'ひとことで：損は、よさにまわりがよりかかるところで生まれやすい',
  '<p class="point">研究を見ると、まじめさや優しさが損につながりやすいのは、そのよさに、まわりやしくみがよりかかるときです。</p>'
  '<ul><li><b>ただ乗り</b>：みんなで出し合うしくみでは、出さない人も同じように得をする。</li>'
  '<li><b>情報の差</b>：買う人が品質を見分けられないと、正直な売り手ほど割に合わない。</li>'
  '<li><b>期待の重さ</b>：まじめな人ほど多くを任され、その努力は小さく見られやすい。</li>'
  '<li><b>断らない人</b>：評価されにくい仕事が、引き受ける人に集まる。</li>'
  '<li><b>やさしさと収入</b>：人に合わせる性格の人ほど、収入が低めに出る傾向がある。</li>'
  '<li><b>与える人</b>：下のほうにも多いが、いちばん上にも多い。</li></ul>'
  '<p>下の題目を押すと、それぞれのしくみ、「なぜそうなるのか」、同じ研究からいえる「守る目」が、出典つきで開きます。</p>'
  '<p>ここにのせた研究の多くは、アメリカやヨーロッパで行われたものです。研究が示すのは傾向で、全員にあてはまるわけではありません。日本やほかの国、職場や地域によって、ちがう結果になることもあります。</p>'),
 sec('tadanori', 'ただ乗り：出す人が、出さない人の分まで背負う',
  '<p class="point">みんなで出し合うしくみでは、出さない人も同じように得をするので、まじめに出す人ほど損をしやすくなります。</p>'
  '<p>経済学の実験「公共財ゲーム」では、何人かが自分のお金を出し合い、集まったお金が増やされて、全員に同じだけ分けられます。全員が出せば全員が得をしますが、自分だけ出さなければ、出さずに分け前だけを受け取れます。</p>'
  + why('フェールとゲヒターの実験（2002年）では、自分のお金を使ってでも、出さない人に罰を与えられる条件では協力が続きました。罰を与えられない条件では、協力がくずれていきました。') +
  '<p>職場の片づけ、グループの課題、地域の当番など、やる人とやらない人が分かれやすいことがらに、同じ形が見られます。' + YOMI + '</p>'
  + mamoru('研究からいえるのは、出さない人に何らかの形で不利益が返るしくみがあると、協力が続きやすいということです。だれが何をするかを見える形で決めておくことは、そのしくみの一つです。' + YOMI) +
  f'<p class="src">{src("fehr")}</p>'),
 sec('joho', '情報の差：正直な売り手ほど、割に合わなくなる',
  '<p class="point">買う人が品質を見分けられないと、良い物を正直に売る人ほど損をして、質の悪い物が残りやすくなります。</p>'
  '<p>経済学者アカロフが1970年に示した「レモン市場」の考え方です。英語では、欠陥のある中古車を「レモン」と呼びます。情報の差がある市場の研究には、2001年にノーベル経済学賞が贈られました。</p>'
  + why('売る人は品質を知っていて、買う人は知りません。買う人は「平均ぐらいの品質だろう」と考えて、その分の値段しか払いません。すると、良い物を持つ売り手は割に合わずに市場から引き上げ、質の悪い物が多く残ります（ノーベル財団の解説）。') +
  mamoru('この差をうめるために、保証、ブランド、チェーン店やフランチャイズ、契約といった、品質を伝えるしくみが使われてきました（同じ解説）。副業で物やサービスを売るときも、何を約束し、うまくいかなかったときにどうするかを言葉にして示すことが、この差をうめる方法の一つになります。' + YOMI) +
  f'<p class="src">{src("nobel")}</p>'),
 sec('kitai', '期待の重さ：まじめな人に仕事が集まる',
  '<p class="point">自制心が強い、まじめな人ほど、まわりから多くを期待され、多くの仕事を任されやすいことが、研究で分かっています。</p>'
  + why('コヴァルらの6つの研究（2015年）では、まわりの人は、自制心の強い人により多くを期待し、より多くの仕事を割り振りました。しかも、その人の努力を、自制心の弱い人より小さく見積もりました。本人はそうは感じておらず、同僚やパートナーに頼られる重さを感じていました。パートナーを調べた研究では、その重さが、関係への満足度を下げていました。') +
  mamoru('研究が示すのは、まわりは「できる人」の努力を小さく見やすい、ということです。引き受ける前に、今どれだけ抱えているかを言葉にして伝えることは、この見えにくさをうめる一つの方法です。' + YOMI) +
  f'<p class="src">{src("koval")}</p>'),
 sec('kotowaranai', '断らない人に、評価されにくい仕事が集まる',
  '<p class="point">みんなのためになるのに、評価や昇進につながりにくい仕事は、頼まれると断らない人に集まりやすいことが分かっています。</p>'
  '<p>研究者は、休憩室の冷蔵庫の片づけ、職場の集まりの準備、委員会で報告書を書く係などを例に挙げています。</p>'
  + why('バブコックらの研究（2017年）の実験では、だれかが引き受けなければならない作業に、女性は約34%、男性は約23%の割合で手を挙げました。研究者は、能力の差ではなく、女性のほうが「引き受けるはず」と期待され、頼まれやすいことを挙げています。研究者の一人は、引き受けてくれると分かっていたから女性に頼みがちだった、とも話しています。これはアメリカで男女の差を調べた研究で、性別の役割への期待は、国や時代によってちがいます。') +
  mamoru('研究者がすすめているのは、上に立つ人が公平に割り振ること、くじなどで決めること、そして新しく引き受けるときに「代わりに何を断るか」を考えることです。一方で、本人に「ただ断ればいい」と言うだけでは、断った人が悪く見られることがあり、よい助言ではないかもしれない、とも話しています。') +
  f'<p class="src">{src("aea")}</p>'),
 sec('yasashisa', 'やさしさと収入：人に合わせる人は、収入が低めに出る傾向',
  '<p class="point">人に合わせる、やさしい性格（協調性）の人ほど、収入が低めに出る傾向が、アメリカの研究で見られました。</p>'
  + why('ジャッジらの4つの研究（2012年）では、協調性が高い人ほど収入が低い関係が見られ、その差は男性でより大きく出ました。研究者は、やさしい男性は「男性はこうあるべき」という期待とずれるため、反発を受けて不利になる、と考えました。最後の実験は、その考えを支える結果でした。') +
  '<p>性別の役割への期待は、国や時代によってちがいます。この結果は、アメリカのデータによるものです。</p>'
  + mamoru('給料や仕事の条件を話し合うときは、相手にやさしくすることと、自分の取り分をはっきり伝えることを、別のこととして考えると、この傾向に気づきやすくなります。' + YOMI) +
  f'<p class="src">{src("judge")}</p>'),
 sec('ataeru', '与える人は、いちばん下にも、いちばん上にもいる',
  '<p class="point">人に与える人は、成功の物差しで下のほうに多い一方、いちばん上にも多い、と組織心理学者のアダム・グラントは話しています。</p>'
  + why('グラントは、自分を守らずに与え続ける人は燃え尽きやすく、下のほうに集まると説明しています。上にいる与える人は、人のためを思いながら、自分の目標も大切にしていました。') +
  mamoru('グラントが挙げていることは三つです。<ul><li><b>線を引く</b>：いつ、どれだけ手を貸すかを決めておく。</li><li><b>5分でできる手助け</b>：自分の負担は小さく、相手には大きく役立つことをする。</li><li><b>相手を見る</b>：受け取るだけの相手かどうかを見て、手の貸し方を変える。</li></ul>') +
  f'<p class="src">{src("grant")}</p>'),
 sec('matome', 'いい人のままで、損を減らすには',
  '<p class="point">どの研究も、よさをやめることではなく、よさによりかかるしくみに気づくことを手がかりにしています。' + YOMI + '</p>'
  '<ul><li><b>見える形にする</b>：だれが何をするか、何を引き受けているかを、言葉や当番表にする（ただ乗り、期待の重さ）。</li>'
  '<li><b>公平に割り振る</b>：くじや順番で決め、引き受けるときは代わりに何を断るかを考える（断らない人）。</li>'
  '<li><b>品質を伝える</b>：正直に売るなら、約束を言葉にして示す（情報の差）。</li>'
  '<li><b>線を引いて与える</b>：自分の目標も大切にしながら、手を貸す（与える人）。</li></ul>'
  '<p>与える人がいちばん上にも多いというグラントの話は、いい人であることと、うまくいくことが両立しうることを示しています。</p>'
  '<p>運営者の考えは、<a href="kangae.html">「運営者の考え」</a>の18「『いい人』は、心とお金に余裕があるときに力になると思う」にあります（ひとりの意見です）。</p>'),
 sec('kanren', 'あわせて読みたい',
  '<p class="point">人の心のくせや、売る側のしくみは、ほかのページにもまとめています。</p>'
  '<ul><li><a href="shigarami.html#henpo">借りを返したくなる（返報性）</a></li>'
  '<li><a href="shigarami.html#douchou">まわりに合わせてしまう（同調圧力）</a></li>'
  '<li><a href="shigarami.html#sunk">ここまで続けたから、やめられない（サンクコスト）</a></li>'
  '<li><a href="shinri.html">売れる仕組みと心理</a></li>'
  '<li><a href="shigarami.html#soudan">ひとりで抱えきれないときの相談先</a></li></ul>'),
 sec('shutten', '出典', '<p class="point">このページの説明は、次のページを読んで書きました（2026年12月16日確認）。</p><ul>' + ''.join(f'<li>{a(*S[k])}</li>' for k in S) + '</ul>'
  '<p>研究者の名前は、出典を示すためにのせています。このページは、しくみの説明です。特定の商品やサービスをすすめるものではありません。</p>'),
]

FAQ = [
 ('まじめな人が損をしやすいのはなぜですか？', 'まわりがまじめな人により多くを期待し、多くの仕事を任せ、その努力を小さく見積もりやすいことが、研究で分かっています（Koval ほか 2015年）。評価されにくい仕事が、断らない人に集まりやすいことも分かっています（Babcock ほか 2017年）。'),
 ('いい人は成功できないのですか？', '組織心理学者のアダム・グラントによると、人に与える人は、成功の物差しで下のほうにも、いちばん上にも多くいます。上にいる人は、自分の目標も大切にし、線を引いて手を貸していました。'),
 ('正直な売り手が損をするしくみとは何ですか？', '買う人が品質を見分けられないと、平均ぐらいの値段しか払われず、良い物を持つ売り手が割に合わずに引き上げるしくみです。「レモン市場」と呼ばれ、保証やブランド、契約などがこの差をうめるのに使われます。'),
 ('ただ乗りとは何ですか？', 'みんなで出し合うしくみで、出さずに分け前だけを受け取ることです。実験では、出さない人に罰を与えられる条件では協力が続き、そうでない条件では協力がくずれました（Fehr・Gächter 2002年）。'),
 ('この研究は日本にもあてはまりますか？', 'ここにのせた研究の多くはアメリカやヨーロッパのもので、傾向を示すものです。国や文化、職場によって、ちがう結果になることもあります。'),
]
LD = json.dumps([
 {"@context": "https://schema.org", "@type": "WebPage", "name": "まじめな人・いい人が損をしやすいしくみ", "url": "https://hatyu21-png.github.io/majime.html", "inLanguage": "ja",
  "description": "世の中の不条理に見える「まじめな人・いい人が損をする」しくみを、ただ乗り、情報の差、期待の重さ、評価されにくい仕事、協調性と収入、与える人の6つに分け、研究の出典つきで説明するページ。",
  "isPartOf": {"@type": "WebSite", "name": "はじめて福業ナビ", "url": "https://hatyu21-png.github.io/"}, "dateModified": "2026-12-16",
  "citation": [u for u, _ in S.values()]},
 {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": t}} for q, t in FAQ]},
], ensure_ascii=False)
FAQ_HTML = sec('faq', 'よくある質問', '<p class="point">よく聞かれることを、短くまとめました。</p>' + ''.join(f'<h3>{q}</h3><p>{t}</p>' for q, t in FAQ))

page = f'''<!DOCTYPE html>
<html lang="ja">
<head>
{GA}<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>世の中の不条理：まじめな人・いい人が損をしやすいしくみ｜はじめて福業ナビ</title>
<meta name="description" content="まじめな人やいい人が損をしやすいのはなぜか。ただ乗り、情報の差、期待の重さ、評価されにくい仕事、やさしさと収入、与える人の6つのしくみを、研究の出典つきで説明し、守る目も紹介します。">
<meta name="robots" content="index,follow">
<link rel="canonical" href="https://hatyu21-png.github.io/majime.html">
<meta property="og:type" content="article">
<meta property="og:locale" content="ja_JP">
<meta property="og:site_name" content="はじめて福業ナビ">
<meta property="og:title" content="まじめな人・いい人が損をしやすいしくみ">
<meta property="og:url" content="https://hatyu21-png.github.io/majime.html">
<meta property="og:description" content="世の中の不条理を、6つのしくみに分けて、研究の出典つきで。">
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
<div class="title-row">{ART}<h1>まじめな人・いい人が損をしやすいしくみ</h1></div>
<p class="lede">世の中の不条理に見えることを、しくみごとに分けて、研究の出典つきで説明します。よさをやめずに損を減らす手がかりも、同じ研究から紹介します。</p>
<p class="meta">最終確認 {CHECKED} ・ 研究論文と、研究機関や学会の公式ページをもとにしています</p>
</div></header>
<nav aria-label="ページ内の目次"><div class="in"><a href="./">トップへ</a><a href="shigarami.html">人間関係のしがらみ</a><a href="kangae.html">運営者の考え</a></div></nav>
<main>
{''.join(SECS)}{FAQ_HTML}</main>
<footer class="band"><div class="wrap"><p class="meta" style="margin:0"><a href="./">はじめて福業ナビ</a> ・ {CHECKED}更新</p></div></footer>
</body>
</html>
'''
open(os.path.join(site, 'majime.html'), 'w', encoding='utf-8').write(page)
print('built majime.html')
import runpy as _rp
_rp.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'simple.py'))['apply'](os.path.join(site, 'majime.html'))
