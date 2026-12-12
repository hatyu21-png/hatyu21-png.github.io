#!/usr/bin/env python3
"""Build nagare.html (稼げる話のお金の流れ). Facts checked 2026-12-11; each has its source on the page.
Usage: python3 -I data/build_nagare.py SITE_DIR
No ads or affiliate links on this page, ever. Name no individual people or channels.
"""
import sys, re, os, json, html
site = sys.argv[1]
idx = open(os.path.join(site, 'index.html'), encoding='utf-8').read()
style = re.search(r'<style>([\s\S]*?)</style>', idx).group(1)
sprite = re.search(r'<svg width="0" height="0"[\s\S]*?</svg>', idx).group(0)
def ic(n): return f'<svg class="ic" aria-hidden="true"><use href="#i-{n}"/></svg>'
CHECKED = '2026年12月11日'
ESMA = 'https://www.esma.europa.eu/node/84933'
ESMA_PDF = 'https://www.esma.europa.eu/sites/default/files/library/esma35-43-1135_notice_of_pi_decisions_on_cfds_and_binary_options.pdf'
OANDA = 'https://oanda.com/uk-en/awards/'
AMA = 'https://affiliate-marketing.jp/release/202506.pdf'
CAA = 'https://www.caa.go.jp/policies/policy/representation/fair_labeling/stealth_marketing'
MIN = 'https://min-fx.jp/affiliate/'
GAI = 'https://www.gaitame.com/company/affiliate.html'
FSA_FX = 'https://www.fsa.go.jp/ordinary/iwagai/index.html'
FSA_SNS = 'https://www.fsa.go.jp/receipt/toushisagi_koukoku/shuhou.html'
KPI = 'https://www.fsa.go.jp/news/r8/kokyakuhoni/20260918/kpi_toushin_20260918.pdf'
BIS = 'https://www.bis.org/publ/bisbull69.htm'
DAY = 'https://ideas.repec.org/p/fgv/eesptd/525.html'
JVCEA = 'https://www.fsa.go.jp/singi/singi_kinyu/angoshisanseido_wg/gijishidai/05.pdf'
JPX = 'https://www.jpx.co.jp/corporate/research-study/working-paper/JPXWP_Vol49.pdf'
TSUMI = 'https://www.fsa.go.jp/policy/nisa/20170614-2/14.pdf'
NOMURA_SHIN = 'https://www.nomura.co.jp/onlineservice/help/rule/deal_inquiry/margintrading_risk.html'
NISA_BASIC = 'https://www.fsa.go.jp/policy/nisa2/knowledge/basic/'
NAM_COST = 'https://nomura-am.co.jp/basicknowledge/investment-trust-abc/cost.html'
BO = 'https://faculty.haas.berkeley.edu/odean/papers/returns/Returns.html'
HOSHINO = 'https://www.cao.go.jp/consumer/kabusoshiki/digital_technology/doc/001_240430_shiryou3.pdf'
HAKUSHO = 'https://www.caa.go.jp/policies/policy/consumer_research/white_paper/assets/consumer_research_cms201_260612_34.pdf'
IG_RES = 'https://pdf.dfcfw.com/pdf/H22_AN202507241714754487_1.pdf'
IG_UK = 'https://www.ig.com/uk'
SEC_DEP = "https://www.sec.gov/news/press-release/2021-167"
FCA_DEP = "https://www.fca.org.uk/news/press-releases/fca-keeps-trading-apps-under-review-over-gaming-concerns"
FSA_MU = 'https://www.fsa.go.jp/ordinary/chuui/mutouroku.html'
def a(u, t): return f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'
style += '''
.mflow{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px;margin-top:14px}
.mnode{background:var(--paper);border:3px solid var(--panel);border-radius:20px;padding:14px;text-align:center}
.mnode b{display:block;font-family:"M PLUS Rounded 1c",sans-serif;font-size:19px;margin:6px 0 2px}
.mnode .dot{margin:0 auto}
.mnode.you{border-color:var(--coralsoft)}
.marrows{display:grid;gap:10px;margin-top:14px}
.marr{display:grid;grid-template-columns:minmax(0,9em) auto minmax(0,9em) minmax(0,1fr);gap:10px;align-items:center;background:var(--panel);border-radius:16px;padding:10px 14px}
.marr .to{font-weight:800;color:var(--slate);font-size:20px}
.marr.loss{background:var(--coralsoft)}
.marr.loss .to{color:var(--red)}
.marr span:first-child,.marr span:nth-child(3){font-weight:700}
.lossbar{display:grid;grid-template-columns:minmax(0,10em) minmax(0,1fr) 4.5em;gap:10px;align-items:center;margin:10px 0}
.lossbar .t{height:26px;background:var(--panel);border-radius:999px;overflow:hidden;display:flex}
.lossbar .t i{display:block;height:100%;background:var(--red)}
.lossbar .t u{display:block;height:100%;background:var(--mint);text-decoration:none}
.lossbar .v{font-weight:800;white-space:nowrap}
.inc{display:grid;gap:6px;margin-top:10px}
.inc .r{display:grid;grid-template-columns:minmax(0,10em) minmax(0,1fr) 4em;gap:10px;align-items:center}
.inc .t{height:22px;background:var(--panel);border-radius:999px;overflow:hidden}
.inc .t i{display:block;height:100%;background:var(--slate)}
.ptab{width:100%;border-collapse:collapse;margin-top:12px;font-size:15px}
.ptab th,.ptab td{border-bottom:2px solid var(--panel);padding:10px 8px;text-align:left;vertical-align:top}
.ptab th{background:var(--panel)}
.ptab td b{font-size:18px;font-family:"M PLUS Rounded 1c",sans-serif}
.ptab .none{color:var(--sub)}
.tw{overflow-x:auto}
.ck{list-style:none;margin:12px 0 0;padding:0;display:grid;gap:10px}
.ck li{display:grid;grid-template-columns:auto minmax(0,1fr);gap:12px;align-items:start;background:var(--paper);border:2px solid var(--panel);border-radius:18px;padding:12px 14px}
.ck .n{display:grid;place-items:center;width:34px;height:34px;border-radius:50%;background:var(--sun);font-weight:800;font-family:"M PLUS Rounded 1c",sans-serif}
.ck b{display:block}
@media(max-width:720px){.mflow{grid-template-columns:minmax(0,1fr)}.marr{grid-template-columns:minmax(0,1fr) auto minmax(0,1fr)}.marr em{grid-column:1/-1}.lossbar,.inc .r{grid-template-columns:minmax(0,1fr) 4.5em}.lossbar>span:first-child,.inc .r>span:first-child{grid-column:1/-1}}
'''
def incrow(label, pct):
    return f'<div class="r"><span>{label}</span><div class="t"><i style="width:{pct}%"></i></div><b>{pct}%</b></div>'
# アフィリエイトマーケティング協会 2025: n=1,374
n = 1374
rows = [('収入はない', 417), ('1,000円未満', 177), ('1,000円〜1万円未満', 209), ('1万円〜10万円未満', 238), ('10万円〜100万円未満', 150), ('100万円以上', 183)]
assert sum(c for _, c in rows) == n
inc = ''.join(incrow(l, round(c * 100 / n, 1)) for l, c in rows)
under10k = round((417 + 177 + 209) * 100 / n, 1)
QA = [
 ("「レバレッジ取引で稼げる」と発信している人は、どうやって収入を得ているのですか？",
  f"人によって違いますが、レバレッジ取引の会社は口座開設などの成果に応じて、アフィリエイト会社を通じて紹介した人に報酬を払う仕組みを公式ページで案内しています。つまり、発信する人は読者や視聴者が取引でもうけたかどうかに関係なく、口座が開かれるなどの成果で収入を得られます。欧州の規制当局ESMAは2018年、CFD（為替の証拠金取引を含む差金決済取引）で個人の口座の74〜89%が損をしていたと発表しています。"),
 ("投資で損をしている人の割合は、商品ごとに分かりますか？",
  "一部は分かります。欧州ではCFD（為替の証拠金取引を含む）の個人口座の74〜89%が損をしていました（ESMA、2018年）。ブラジルで先物のデイトレードを300日以上続けた人の97%が損をしていました（2020年の研究）。BISは、ほぼすべての国で暗号資産アプリ利用者の過半数がビットコインで損をしたと推計しています（2023年）。日本の投資信託では、2026年3月末に運用損益がプラスの顧客が85.5%でした（金融庁 共通KPI）。日本の為替の証拠金取引、株、暗号資産で損をした人の割合を示す公的な数字は、このサイトでは見つけられませんでした。"),
 ("アフィリエイトで稼いでいる人は多いのですか？",
  f"アフィリエイトマーケティング協会の2025年の調査（回答1,374件）では、ひと月のアフィリエイト収入が「収入はない」人が30.3%、1万円未満の人を合わせると{under10k}%でした。月100万円以上の人は13.3%です。稼ぐ人もいますが、多くは少額です。"),
]
ld = json.dumps([
 {"@context":"https://schema.org","@type":"WebPage","name":"稼げる話のお金の流れ","url":"https://hatyu21-png.github.io/nagare.html","inLanguage":"ja","dateModified":"2026-12-11",
  "isPartOf":{"@type":"WebSite","name":"はじめて副業ナビ","url":"https://hatyu21-png.github.io/"},
  "description":"「レバレッジ取引で稼げる」「副業で稼げる」という発信の裏にあるお金の流れを、レバレッジ取引の会社の紹介報酬の仕組み、欧州で義務になっている損失口座の割合の表示、アフィリエイト収入の調査、ステルスマーケティング規制をもとに出典つきで説明するページ。"},
 {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":t}} for q, t in QA]}
], ensure_ascii=False).replace('</', '<\\/')
faq = ''.join(f'<div class="item faq"><h3>{html.escape(q)}</h3><p>{html.escape(t)}</p></div>' for q, t in QA)
GA = re.search(r'<!-- Google tag \(gtag\.js\) -->[\s\S]*?</script>\s*<script>[\s\S]*?</script>\n', idx)
GA = GA.group(0) if GA else ''
page = f'''<!DOCTYPE html>
<html lang="ja">
<head>
{GA}<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>稼げる話のお金の流れ｜はじめて副業ナビ</title>
<meta name="description" content="「レバレッジ取引で稼げる」「副業で稼げる」という発信の裏にあるお金の流れを、紹介報酬の仕組み、欧州で義務の「損をした口座の割合」の表示、アフィリエイト収入の調査、ステマ規制をもとに出典つきで説明します。広告や紹介リンクはありません。">
<meta name="robots" content="index,follow">
<link rel="canonical" href="https://hatyu21-png.github.io/nagare.html">
<meta property="og:type" content="article">
<meta property="og:locale" content="ja_JP">
<meta property="og:site_name" content="はじめて副業ナビ">
<meta property="og:title" content="稼げる話のお金の流れ">
<meta property="og:url" content="https://hatyu21-png.github.io/nagare.html">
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
<a class="tab" href="./" style="text-decoration:none">はじめて副業ナビ</a>
<h1>稼げる話のお金の流れ</h1>
<p class="lede">「レバレッジ取引で稼げる」「この副業で稼げる」という話を見たら、誰にお金が入る仕組みなのかを一度確かめてみてください。紹介する人は、読者がもうかったかどうかに関係なく報酬を受け取れることがあります。為替の証拠金取引、デイトレード、ビットコインなどで損をした人の割合も、確かめられた範囲で載せています。このページに広告や紹介リンクはありません。</p>
<p class="meta">最終確認 {CHECKED} ・ 特定の人やチャンネルを指すものではありません</p>
</div></header>
<nav aria-label="ページ内の目次"><div class="in"><a href="./">トップへ</a><a href="#flow">お金の流れ</a><a href="#loss">損をする口座の割合</a><a href="#product">商品別の数字</a><a href="#method">やり方で変わる</a><a href="#creator">発信する人の収入</a><a href="#stema">ステマ規制</a><a href="#check">見分け方</a><a href="#faq">よくある質問</a></div></nav>
<main>
<section class="band" id="flow"><div class="wrap">
<h2>お金の流れ：レバレッジ取引の紹介の例</h2>
<p class="intro">登場するのは3者です。</p>
<div class="mflow">
<div class="mnode you"><span class="dot r">{ic("heart")}</span><b>読む人・見る人</b>口座を開き、自分のお金で取引します</div>
<div class="mnode"><span class="dot">{ic("building")}</span><b>レバレッジ取引の会社</b>取引の手数料やスプレッドで収入を得ます</div>
<div class="mnode"><span class="dot">{ic("mega")}</span><b>紹介する人</b>記事や動画で口座開設をすすめます</div>
</div>
<div class="marrows">
<div class="marr"><span>レバレッジ取引の会社</span><span class="to">→</span><span>紹介する人</span><em>口座開設などの成果に応じた報酬。アフィリエイト会社を通して払われます</em></div>
<div class="marr loss"><span>読む人・見る人</span><span class="to">→</span><span>相場</span><em>取引の結果は自分のもの。預けた額以上の損が出ることもあります</em></div>
<div class="marr"><span>動画サイトなど</span><span class="to">→</span><span>紹介する人</span><em>見られた回数などに応じた広告収入を受け取ることもあります</em></div>
</div>
<p style="margin-top:14px">レバレッジ取引の会社の公式ページでは、掲載した広告から成果が出るとアフィリエイト会社を通して報酬を払うこと（トレイダーズ証券）や、アフィリエイトを代理店が運用していること（外為どっとコム）が案内されています。1件あたりの報酬額は、登録した人に見せる形で、公開されているページでは確かめられませんでした。</p>
<p class="src">出典：{a(MIN, "トレイダーズ証券「アフィリエイトプログラムについて」")}、{a(GAI, "外為どっとコム「アフィリエイトプログラム」")}。確認 {CHECKED}。動画サイトの広告収入は一般的な仕組みとして書いています。</p>
<div class="notice" style="margin-top:14px">{ic("check")}<p style="margin:0">紹介で報酬を受け取ること自体は違法ではなく、報酬があることを正直に示して紹介している人もいます。大切なのは、仕組みを知ったうえで自分で判断することです。</p></div>
</div></section>
<section class="band sec" id="loss"><div class="wrap">
<h2>損をした口座の割合：欧州では表示が義務</h2>
<p class="intro">欧州では、個人向けにCFD（為替の証拠金取引を含む差金決済取引）を扱う会社に、「個人の口座の何%が損をしたか」の表示が求められています。数字は直近12か月の取引で、3か月ごとに計算し直し、手数料も含めます。</p>
<div class="lossbar"><span>ESMAが調べた範囲（2018年）</span><div class="t"><i style="width:74%"></i><u style="width:26%;opacity:.35"></u></div><span class="v">74〜89%</span></div>
<div class="lossbar"><span>英国の大手の一例（表示を確認 {CHECKED}）</span><div class="t"><i style="width:73%"></i><u style="width:27%"></u></div><span class="v">73%</span></div>
<p>ESMA（欧州証券市場監督機構）は2018年3月27日、各国の分析で、個人の口座の74〜89%がふつう損をしており、平均の損失は1口座あたり1,600〜29,000ユーロだったと発表しました。英国の会社のページにも「個人投資家の口座の73%が、この会社でCFDを取引して損をしています」という表示があります。</p>
<p>これは欧州と英国の数字で、日本の数字ではありません。日本で同じような割合を公表する決まりは、このサイトでは見つけられませんでした。日本の金融庁は、外国為替証拠金取引を「証拠金以上の多額の損失が生じるおそれのある非常にリスクの高い商品」と説明しています。</p>
<p class="src">出典：{a(ESMA, "ESMA、2018年3月27日")}、{a(ESMA_PDF, "ESMA 表示の決まり（計算のしかた）")}、{a(OANDA, "OANDA Europe（英国FCAの監督）のページの表示")}、{a(FSA_FX, "金融庁「外国為替証拠金取引について」")}</p>
</div></section>
<section class="band sec" id="product"><div class="wrap">
<h2>商品別：損をした人の割合と、公表されていないもの</h2>
<p class="intro">売る側があまり大きく書かない数字を、確かめられた範囲で並べました。国や時期、数え方がそれぞれ違うので、数字どうしを直接くらべることはできません。</p>
<div class="tw"><table class="ptab">
<thead><tr><th>商品</th><th>数字</th><th>どこの、いつの数字か</th></tr></thead>
<tbody>
<tr><td>為替の証拠金取引・CFD</td><td><b>74〜89%</b>の個人口座が損</td><td>欧州各国の分析（ESMA、2018年発表）。{a(ESMA, "出典")}。日本：公表された数字は見つけられませんでした</td></tr>
<tr><td>先物のデイトレード</td><td><b>97%</b>が損</td><td>ブラジルで2013〜2015年に始め、300日以上続けた個人。銀行の窓口係より多く稼いだのは0.4%（Chague、De-Losso、Giovannetti、2020年の研究）。{a(DAY, "出典")}。日本：見つけられませんでした</td></tr>
<tr><td>ビットコイン</td><td><b>過半数</b>が損</td><td>ほぼすべての国で、暗号資産アプリの利用者の過半数がビットコインで損をしていたと推計（BIS、2023年2月20日。2015年8月〜2022年12月）。{a(BIS, "出典")}。日本：業界団体の資料にも損益の割合はありませんでした（{a(JVCEA, "日本暗号資産等取引業協会の資料")}）</td></tr>
<tr><td>投資信託</td><td>マイナスの人は<b>約14.5%</b></td><td>日本の販売会社244社の平均で、2026年3月末に運用損益がプラスの顧客は85.5%（金融庁「共通KPI」）。マイナスの割合はこのサイトの計算です。1年前の2025年3月末はプラスが71.5%で、相場によって大きく変わります。{a(KPI, "出典")}</td></tr>
<tr><td>個別の株</td><td class="none">数字なし</td><td>日本の個人で、損をした人の割合を示す公的な数字は見つけられませんでした。日本取引所グループの研究（2025年）も、利益を得やすい傾向は分析していますが、損をした人の割合は出していません。{a(JPX, "出典")}</td></tr>
</tbody></table></div>
</div></section>
<section class="band sec" id="method"><div class="wrap">
<h2>同じ「投資」でも、やり方で結果は大きく変わる</h2>
<p class="intro">上の表で損をした人が多いのは、借りたお金のように大きな額を動かす取引や、短い期間で売り買いをくり返すやり方です。投資のすべてが損をするわけではありません。</p>
<div class="grid2">
<div class="item"><div class="ih"><span class="dot r">{ic("clock")}</span><h3>短い期間でくり返す売り買い</h3></div><p>ブラジルの研究では、先物のデイトレードを300日以上続けた人の97%が損をしていました。欧州のCFDでも、個人口座の74〜89%が損をしていました。</p></div>
<div class="item"><div class="ih"><span class="dot">{ic("trend")}</span><h3>分散して、長く少しずつ積み立てる</h3></div><p>金融庁は、資産や地域を分散した積立投資を長期間続けると、元本割れする可能性が低くなる傾向があると説明しています。1995年から2015年に国内外の株式と債券へ同じ割合で積み立てた例では、年平均4.0%でした（同じ期間の定期預金は年平均0.1%）。</p></div>
</div>
<p>これは過去の実績で、将来の結果を約束するものではありません。金融庁も、投資信託には元本割れのリスクがあり、途中で売ったり積立をやめたりすると効果が弱まると書いています。このページは特定の商品や投資をすすめるものではありません。</p>
<p class="src">出典：{a(TSUMI, "金融庁「ちょっとずつ、資産形成を始めてみませんか？」")}、{a(DAY, "Chague ほか（2020）")}、{a(ESMA, "ESMA（2018）")}</p>
</div></section>
<section class="band sec" id="creator"><div class="wrap">
<h2>発信する人も、多くは少額</h2>
<p class="intro">紹介する側なら必ず稼げる、というわけでもありません。アフィリエイトをしている人への調査では、ひと月の収入は次のとおりでした。</p>
<div class="inc">{inc}</div>
<p style="margin-top:12px">「収入はない」人が30.3%で、1万円未満までを合わせると{under10k}%です。一方で、月100万円以上の人も13.3%います。一部の人に収入が集まる形です。</p>
<p class="src">出典：{a(AMA, "アフィリエイトマーケティング協会「アフィリエイト・プログラムに関する意識調査2025」")}（2025年4月、有効回答1,374件。アフィリエイトをしている人が自分で答えた調査です）。割合はこのサイトが件数から計算しました。</p>
</div></section>
<section class="band sec" id="stema"><div class="wrap">
<h2>広告なのに広告と分からない表示は、違反です</h2>
<div class="grid2">
<div class="item"><div class="ih"><span class="dot">{ic("doc")}</span><h3>2023年10月1日から</h3></div><p>広告であることを隠した表示（ステルスマーケティング）は、景品表示法の違反になりました。会社が頼んだインフルエンサーなどの投稿も、SNS、レビュー、テレビ、雑誌などが対象です。</p></div>
<div class="item"><div class="ih"><span class="dot">{ic("building")}</span><h3>処分されるのは広告主</h3></div><p>規制の対象は、商品やサービスを売る会社（広告主）です。頼まれて投稿したインフルエンサーなどは、規制の対象にはなりません。</p></div>
</div>
<p class="src">出典：{a(CAA, "消費者庁「令和5年10月1日からステルスマーケティングは景品表示法違反となります。」")}</p>
</div></section>
<section class="band sec" id="shikumi"><div class="wrap">
<h2>多くの人がもうからない仕組みと、心のくせ</h2>
<p class="point">「老後に備えて増やそう」という情報は多いですが、やり方によっては多くの人が損をする仕組みがあります。</p>
<p class="intro">国がすすめる長期・積立・分散と、レバレッジ取引や短い期間の売り買い、借りたお金での取引は、同じ「投資」でも性質がちがいます。ここでは分けて書きます。特定の商品をすすめたり、投資そのものを否定したりするものではありません。下の題目を押すと中身が開きます。</p>
<div class="asks">
<details class="ask"><summary>1. 少しの元手で大きく取引できるぶん、損も大きい</summary><p class="asknote" style="margin-top:0">個人の為替の証拠金取引では、取引額の4%以上の証拠金（最大25倍の取引）が必要です。金融庁は、証拠金以上の損失が出るおそれがあり、相場が急に動くと強制的な決済（ロスカット）があっても証拠金を超える損が出ることがあると説明しています。欧州では、為替の証拠金取引を含むCFDの個人口座の74〜89%が損をしていました。</p><div class="askwin" style="margin-bottom:10px"><p class="asklabel">▶ 気をつけること</p><p class="askq">「少しの元手で大きく増やせる」は、損も大きくなる仕組みの言いかえだと覚えておく。</p></div><p class="src" style="margin:0 14px 14px">出典：{a(FSA_FX, "金融庁「外国為替証拠金取引について」")}、{a(ESMA, "ESMA、2018年")}</p></details>
<details class="ask"><summary>2. 株でも危ないやり方がある</summary><p class="asknote" style="margin-top:0">株の信用取引は、少ない保証金で多くの取引ができるぶん、損が差し入れた保証金を上回るおそれがあります。保証金が売買代金の30%を下回ると、追加のお金を入れる必要があり、入れないと損を出したまま決済されることがあります。また、一つの銘柄だけに投資するより、値動きの違う資産に分けるほうが値動きをある程度おさえられるとされています。</p><div class="askwin" style="margin-bottom:10px"><p class="asklabel">▶ 気をつけること</p><p class="askq">「信用取引で何倍にも」「この一銘柄に全部」とすすめられたら、損が元手を超えたり、一度に大きく減ったりするやり方だと確かめる。</p></div><p class="src" style="margin:0 14px 14px">出典：{a(NOMURA_SHIN, "野村證券「オンライン信用取引のリスクに関する説明事項」")}、{a(NISA_BASIC, "金融庁 NISA特設ウェブサイト「資産形成の基本」")}</p></details>
<details class="ask"><summary>3. 売り買いが多いほど、手数料で差がつく</summary><p class="asknote" style="margin-top:0">アメリカの6万を超える世帯の取引記録（1991〜1996年）を調べた研究では、手数料を引く前の成績は市場の平均並み（年17.7%）でしたが、引いた後は年15.3%でした。いちばんよく売り買いした2割の世帯は年10.0%にとどまり、研究者は自分の判断を信じすぎる心のくせで説明しています。ブラジルで先物のデイトレードを300日以上続けた人の97%は損をしていました。</p><div class="askwin" style="margin-bottom:10px"><p class="asklabel">▶ 気をつけること</p><p class="askq">毎日のように売り買いするやり方をすすめられたら、手数料と、損をした人の割合を聞く。</p></div><p class="src" style="margin:0 14px 14px">出典：{a(BO, "Barber・Odean「The Common Stock Investment Performance of Individual Investors」")}、{a(DAY, "Chague ほか（2020）")}</p></details>
<details class="ask"><summary>4. 長期・積立・分散は、考え方がちがう</summary><p class="asknote" style="margin-top:0">金融庁は、長く続けると複利の効果が大きくなること、決まった額を続けて買う積立、値動きの違う資産に分ける分散を、資産づくりの基本として説明しています。そのうえで、株や投資信託には元本割れのおそれもあるとしています。日本の投資信託では、2026年3月末に運用損益がプラスの顧客が85.5%でした。レバレッジ取引や短期の売り買いとは、同じ「投資」でも性質がちがいます。</p><div class="askwin" style="margin-bottom:10px"><p class="asklabel">▶ 気をつけること</p><p class="askq">「増やせる」と言われたら、どのやり方の話か、元本割れのおそれがあるかを確かめる。</p></div><p class="src" style="margin:0 14px 14px">出典：{a(NISA_BASIC, "金融庁 NISA特設ウェブサイト「資産形成の基本」")}、{a(KPI, "金融庁 共通KPI（2026年9月18日）")}</p></details>
<details class="ask"><summary>5. 運営会社とすすめる側は、どこから収入を得ているか</summary><p class="asknote" style="margin-top:0">少ない元手で大きく取引できるしくみでは、利用者がもうかっても損をしても、取引のたびに手数料やスプレッド（買う値段と売る値段の差）が会社に入る形があります。取引の回数が増えるほど、会社の収入は増えやすくなります。金融庁は、店頭での為替の証拠金取引は業者と利用者の相対取引（業者が取引の相手になる）だと説明しています。業者は相場の動きによる損を減らすため、ほかの金融機関とも取引（カバー取引）をしますが、その割合は業者ごとに違います。紹介した人には、口座開設などの成果で報酬が払われる仕組みもあります（このページの「お金の流れ」）。</p><div class="loop" role="img" aria-label="考え方の図：運営会社に手数料が入り、そのお金で広告を出し、新しい利用者が集まり、取引が増えて、また運営会社に手数料が入る、という輪"><p class="loopt">▶ お金の輪（考え方の図）</p><ol><li>利用者が取引するたびに、運営会社に手数料などが入る</li><li>そのお金で、広告をたくさん出す</li><li>広告を見た人が、新しく始める</li><li>取引が増えて、また1にもどる</li></ol></div><p class="asknote">この輪はこのサイトの考え方を図にしたものです。国内には、個人の為替の証拠金取引は最大25倍まで、という決まりや、業者の登録の制度、広告だと隠した表示（ステルスマーケティング）の禁止があります。それでも広告やSNSで誘う手口は多いので、自分で見分けることが大切です。投資信託でも、買うときの手数料は販売会社に、持っている間の手数料（信託報酬）は運用会社・販売会社・信託銀行などに配られます。手数料がかからない投資信託もあります。</p><div class="askwin" style="margin-bottom:10px"><p class="asklabel">▶ 気をつけること</p><p class="askq">「少ない元手で大きな利益」とすすめられたら、利用者の勝ち負けに関係なく、だれにお金が入る仕組みかを考える。</p></div><p class="src" style="margin:0 14px 14px">出典：{a(FSA_FX, "金融庁「外国為替証拠金取引について」")}、{a(FSA_MU, "金融庁 無登録で金融商品取引業を行う者の名称等について")}、{a(CAA, "消費者庁 ステルスマーケティング規制")}、{a(MIN, "トレイダーズ証券「アフィリエイトプログラムについて」")}、{a(NAM_COST, "野村アセットマネジメント「投資信託のコスト」")}</p></details>
<details class="ask"><summary>6. 数字で見る：会社の利益と、損をした利用者の割合</summary><p class="asknote" style="margin-top:0">イギリスのレバレッジ取引の大手、IGグループの2025年5月期の決算では、売上が10億7,590万ポンド、税引前利益が4億9,920万ポンドでした。売上のおよそ46%が税引前の利益として残った計算です（このサイトが計算）。同じ会社は、自社のサイトで「個人の口座の70%が、この会社でのCFDなどの取引で損をしている」と表示しています。</p><div class="loop"><p class="loopt">▶ 損をした個人の割合（取引と期間はそれぞれ違います）</p><ol><li>欧州：CFD（為替の証拠金取引を含む）の個人口座の74〜89%（2018年発表）</li><li>イギリスのIGグループ：個人口座の70%（同社サイトの表示、2026年12月に確認）</li><li>ブラジル：先物のデイトレードを300日以上続けた人の97%（2020年の研究）</li><li>日本：レバレッジ取引で損をした個人の割合を示す公的な数字は、このサイトでは見つけられませんでした</li></ol></div><p class="asknote">これはレバレッジ取引や短期の売り買いの数字で、投資全体の数字ではありません。日本の投資信託では、2026年3月末に運用損益がプラスの顧客が85.5%でした。</p><p class="src" style="margin:0 14px 14px">出典：{a(IG_RES, "IG Group Holdings plc「Results for the financial year ended 31 May 2025」（2025年7月24日）")}、{a(IG_UK, "IG（英国）サイトの表示")}、{a(ESMA, "ESMA、2018年")}、{a(DAY, "Chague ほか（2020）")}、{a(KPI, "金融庁 共通KPI（2026年9月18日）")}</p></details>
<details class="ask"><summary>7. 損を取り返したくなる・信じすぎる・みんなに合わせる</summary><p class="asknote" style="margin-top:0">損をしたときの痛みは、同じだけ得をした喜びより大きく感じやすいとされています。使ったお金や時間をむだにしたくなくて、損だと分かっていてもやめられないことや、多くの人が支持しているものを良いと思ってしまうこともあるとされています。</p><div class="askwin" style="margin-bottom:10px"><p class="asklabel">▶ 気をつけること</p><p class="askq">「取り返したい」と思った日は、売り買いしない。くわしくは「はじめての副業ガイド」の「人の判断のくせ」へ。</p></div><p class="src" style="margin:0 14px 14px">出典：{a(HOSHINO, "星野崇宏「消費者被害と行動経済学」消費者委員会 専門調査会の資料（2024年）")}、{a(HAKUSHO, "消費者庁「消費者白書」特集")}</p></details>
<details class="ask"><summary>8. お金の流れに、脳が負けやすい作りが組みこまれている</summary><p class="asknote" style="margin-top:0">運営会社の収入は、取引の回数が増えるほど増えやすい形があります（5を参照）。そのため、アプリや広告には、人の心のくせに働きかけて売り買いを増やす作りが入ることがあります。アメリカの証券取引委員会（SEC）は2021年8月27日、ゲームのような機能や、行動をうながすしかけについて広く意見を募りました。委員長は、こうした機能が取引の回数を増やしたり、商品ややり方を変えさせたりするおそれがあると述べています。</p><p class="asknote">イギリスの金融行動監視機構（FCA）が9,000人を超える人で行った実験（2024年6月発表）では、スマホへのお知らせ（プッシュ通知）で取引の回数が11%、ポイントや抽選で12%増えました。値動きの大きい商品で取引する割合も、お知らせで8%、ポイントや抽選で6%増えています。お金の知識が少ない人や、18〜34歳の人で影響が大きく出やすい結果もありました。</p><div class="loop"><p class="loopt">▶ 実験で調べられた作り</p><ol><li>お知らせが届いて、つい開いて売り買いする</li><li>ポイントや抽選、利用者の順位表で、ゲームのように感じる</li><li>値段が点滅して、急がないといけない気持ちになる</li></ol></div><p class="asknote">日本で同じことを調べた公的な数字は、このサイトでは見つけられませんでした。</p><div class="askwin" style="margin-bottom:10px"><p class="asklabel">▶ 気をつけること</p><p class="askq">投資アプリのお知らせは切っておき、売り買いするかどうかは落ち着いた時間に決める。ポイントや順位は、取引を増やすための作りかもしれないと考える。</p></div><p class="src" style="margin:0 14px 14px">出典：{a(SEC_DEP, "米国証券取引委員会（SEC）発表 2021年8月27日")}、{a(FCA_DEP, "英国金融行動監視機構（FCA）発表 2024年6月20日")}</p></details>
<details class="ask"><summary>9. 広告やSNSが使う心の手口</summary><p class="asknote" style="margin-top:0">金融庁は、SNSの投資詐欺で、非公開のグループチャットに誘い、もうかっているふりをするサクラを置く、要人の画像を使った偽ニュースや「政府公認」のような偽の表示で信用させる、偽のアプリで利益があるように見せる、といった手口を挙げています。「本日限り」のような売り方はうそのことも少なくないとされています。</p><div class="askwin" style="margin-bottom:10px"><p class="asklabel">▶ 気をつけること</p><p class="askq">SNSで知り合った人から投資の話が来たら、お金を払う前に金融庁の警告一覧で業者名を確かめ、迷ったら188に相談する。</p></div><p class="src" style="margin:0 14px 14px">出典：{a(FSA_SNS, "金融庁「それ詐欺です！SNS上の投資勧誘にご注意ください！」")}、{a(FSA_MU, "金融庁 無登録で金融商品取引業を行う者の名称等について")}、{a(HAKUSHO, "消費者庁「消費者白書」特集")}</p></details>
<details class="ask"><summary>10. 動画や配信も、お金の仕組みで成り立っている</summary><p class="asknote" style="margin-top:0">発信する人の中には、会社から頼まれた紹介（案件）や、紹介リンク（アフィリエイト）で収入を得ている人がいます。役に立つ発信もたくさんありますが、話の中身と、その人の収入の仕組みは分けて考えます。広告であることを隠した表示は、2023年10月1日から景品表示法の違反です。</p><div class="askwin" style="margin-bottom:10px"><p class="asklabel">▶ 気をつけること</p><p class="askq">「PR」「広告」「提供」の表示があるか、紹介リンクで収入が入る話かを見る。表示がなくても、すすめられた商品は公式の情報で確かめる。</p></div><p class="src" style="margin:0 14px 14px">出典：{a(CAA, "消費者庁「令和5年10月1日からステルスマーケティングは景品表示法違反となります。」")}、{a(AMA, "アフィリエイトマーケティング協会「アフィリエイト・プログラムに関する意識調査2025」")}</p></details>
</div>
</div></section>
<section class="band sec" id="check"><div class="wrap">
<h2>「稼げる」と言われたときの見分け方</h2>
<ol class="ck">
<li><span class="n">1</span><div><b>その人に紹介の報酬が入るか</b>「広告」「PR」「アフィリエイト」などの表示を探します。表示がなくても、広告でないとは限りません。</div></li>
<li><span class="n">2</span><div><b>損をした話も書いてあるか</b>もうけた画面だけで、損をした期間や手数料が出てこない話は、一部だけを見せている可能性があります。</div></li>
<li><span class="n">3</span><div><b>損をする人の割合に触れているか</b>欧州の表示のように、多くの口座が損をすることがある商品です。リスクの説明がない話は疑ってかまいません。</div></li>
<li><span class="n">4</span><div><b>「誰でも」「必ず」「すぐに」と言っていないか</b>こうした言葉と、申し込みを急がせる話はセットで出てきやすいです。</div></li>
<li><span class="n">5</span><div><b>業者は登録を受けているか</b>金融庁の「金融事業者一括検索機能」で確かめられます。{a(FSA_SNS, "金融庁の注意喚起")}も参考になります。</div></li>
</ol>
<p class="src">見分け方は、上の出典をもとにこのサイトがまとめたものです。<a href="kiki.html">お金と詐欺の危機管理</a>もあわせてどうぞ。</p>
</div></section>
<section class="band sec" id="faq"><div class="wrap">
<h2>よくある質問</h2>
<div class="grid2">{faq}</div>
</div></section>
</main>
<footer class="band"><div class="wrap"><p class="meta" style="margin:0"><a href="./">はじめて副業ナビ</a> ・ {CHECKED}更新</p></div></footer>
</body>
</html>
'''
open(os.path.join(site, 'nagare.html'), 'w', encoding='utf-8').write(page)
print('built nagare.html', under10k)
# simple look (see data/simple.py)
import runpy as _rp
_rp.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'simple.py'))['apply'](os.path.join(site, 'nagare.html'))
