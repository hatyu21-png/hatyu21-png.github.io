#!/usr/bin/env python3
"""Build shiawase.html (幸せと脳のしくみ). How wanting/liking, adaptation, mind-wandering, frustration and regret work, each from a named study or public page that was read.
Usage: python3 -I data/build_shiawase.py SITE_DIR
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
 'berridge': ('https://sites.lsa.umich.edu/berridge-lab/research-overview/neuroscience-of-linking-and-wanting/', 'ミシガン大学 ベリッジ研究室「Neuroscience of Liking and Wanting」（研究の紹介ページ）'),
 'diener': ('https://core.ac.uk/download/13249191.pdf', 'Diener・Lucas・Scollon「Beyond the hedonic treadmill」American Psychologist 61巻（2006年）'),
 'mw': ('https://news.harvard.edu/gazette/story/2010/11/wandering-mind-not-a-happy-mind/', 'ハーバード・ガゼット（2010年11月11日）：Killingsworth・Gilbert（2010年、Science）心のさまよいと幸せの研究の紹介'),
 'medal': ('https://pubmed.ncbi.nlm.nih.gov/7473022/', 'Medvec・Madey・Gilovich「When less is more」Journal of Personality and Social Psychology 69巻（1995年）'),
 'regret': ('https://pmc.ncbi.nlm.nih.gov/articles/PMC10282588/', 'Richardson・Gilovich「A very public replication of the temporal pattern to people’s regrets」Royal Society Open Science（2023年。Gilovich・Medvec 1994年の研究のやり直し）'),
 'harvard': ('https://news.harvard.edu/gazette/story/2017/04/over-nearly-80-years-harvard-study-has-been-showing-how-to-live-a-healthy-and-happy-life/', 'ハーバード・ガゼット（2017年4月11日）：ハーバード成人発達研究の紹介'),
 'dunn': ('https://www.gsb.stanford.edu/insights/spending-happiness', 'スタンフォード大学経営大学院 Insights：Dunn・Aknin・Norton「Spending Money on Others Promotes Happiness」（Science、2008年）の紹介'),
 'emmons': ('https://greatergood.berkeley.edu/pdfs/GratitudePDFs/6Emmons-BlessingsBurdens.pdf', 'Emmons・McCullough「Counting blessings versus burdens」Journal of Personality and Social Psychology 84巻（2003年）'),
}
def src(*keys): return '出典：' + '、'.join(a(*S[k]) for k in keys)

style += """
/* SHIAWASE: */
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
"""
_K = 'stroke="var(--ink)" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round"'
ART = (f'<svg class="title-art" viewBox="0 0 64 64" aria-hidden="true" focusable="false"><circle cx="32" cy="32" r="31" fill="var(--sunsoft)"/>'
       f'<path d="M32 48 C14 36 12 24 20 19 C26 15 31 19 32 23 C33 19 38 15 44 19 C52 24 50 36 32 48 Z" fill="#ff9ec7" {_K}/>'
       f'<path d="M32 23 V14 M32 16 C28 12 24 13 23 15 C27 17 30 17 32 16 M32 15 C35 11 39 11 41 13 C38 16 35 16 32 15" fill="var(--grass)" {_K}/></svg>')

def sec(sid, title, body):
    return f'<section class="band sec" id="{sid}"><div class="wrap">\n<h2>{title}</h2>\n{body}\n</div></section>\n'
def why(t): return f'<div class="why"><b>なぜそうなるの？</b>{t}</div>'
def mamoru(t): return f'<div class="mamoru"><b>暮らしの目で見ると</b>{t}</div>'
YOMI = '<span class="yomi">（ここはこのサイトの読み取りです）</span>'

SECS = [
 sec('ichigen', 'ひとことで：幸せの感じ方には、脳と心のくせが関わっている',
  '<p class="point">研究を見ると、幸せの感じ方は、手に入れた物や結果だけでなく、脳と心のくせに大きく左右されています。</p>'
  '<ul><li><b>ほしいと好きは別</b>：脳の中で、ほしがる気持ちと、楽しむ気持ちは、別のしくみで動いている。</li>'
  '<li><b>慣れ</b>：良いことにも悪いことにも、人は慣れていくことが多い。ただし、慣れきれないこともある。</li>'
  '<li><b>心のさまよい</b>：今していることから心がはなれているとき、人は幸せを感じにくい。</li>'
  '<li><b>悔しさ</b>：「もう少しで」と考えるほど、悔しさは強くなりやすい。</li>'
  '<li><b>後悔</b>：すぐあとは「やったこと」を悔やみやすく、時間がたつと中身が変わるという研究がある。</li>'
  '<li><b>つながりと分け合うこと</b>：身近な人とのよいつながり、人のために使うお金、感謝を書き出すことは、幸せとつながっていた。</li></ul>'
  '<p>下の題目を押すと、それぞれのしくみ、「なぜそうなるのか」、暮らしの中での見方が、出典つきで開きます。</p>'
  '<p>ここにのせた研究の多くは、アメリカで行われたものです。研究が示すのは傾向で、全員にあてはまるわけではありません。国や文化、人によって、ちがう結果になることもあります。このページは、しくみの説明です。治療や医療のアドバイスではありません。</p>'),
 sec('hoshii', '「ほしい」と「好き」は、脳の中で別のしくみ',
  '<p class="point">何かをほしがる気持ち（wanting）と、それを楽しむ気持ち（liking）は、脳の中で別のしくみだと、ミシガン大学のベリッジの研究室は説明しています。</p>'
  + why('研究室によると、ドーパミンは「快楽の物質」ではなく、ほしがる気持ちを動かすものです。楽しむ気持ちは、脳の中のとても小さな場所（ラットでは1立方ミリほど）が生み出しています。研究室は、依存では、ほしがるしくみだけが強くなり、楽しくなくても強くほしがる状態が、何か月、何年と続くことがあると考えています。この考えは治療法ではない、とも書いています。') +
  mamoru('「ほしい」が強いからといって、手に入れたあとに楽しめるとはかぎりません。買う前に「これは本当に楽しめそうか」を分けて考えると、このずれに気づきやすくなります。' + YOMI + 'ほしい気持ちを動かす売り方は、<a href="shinri.html">売れる仕組みと心理</a>にまとめています。') +
  f'<p class="src">{src("berridge")}</p>'),
 sec('nare', '良いことにも悪いことにも、人は慣れていく。でも、慣れきれないこともある',
  '<p class="point">大きな出来事があっても、気持ちはもとの近くにもどっていくことが多い、という考え方があります。「快楽の踏み車（hedonic treadmill）」と呼ばれます。</p>'
  '<p>よく知られた1978年の研究は、宝くじに当たった人は、当たらなかった人より幸せだとはいえない、と結論づけました（下のディーナーらの論文の紹介から）。</p>'
  + why('ディーナーらの論文（2006年）は、この考え方を見直しています。慣れは何年もかけてゆっくり進むこともあり、最後まで進まないこともあります。変わり方の大きさや向きは、人によって大きくちがいます。論文は、慣れは「幸せを変えようとする努力が、どれもむだになるほど強いものではない」と述べています。') +
  mamoru('何かを手に入れれば幸せがずっと続く、とはかぎりません。一方で、つらいことがあっても、時間とともに気持ちが変わっていく人は多く、暮らしを良くしようとする工夫がむだになるわけでもありません。' + YOMI) +
  f'<p class="src">{src("diener")}</p>'),
 sec('samayoi', '心がさまようと、幸せを感じにくい',
  '<p class="point">ハーバード大学の研究（2010年）では、起きている時間の46.9%、人の心は今していることからはなれていました。</p>'
  '<p>キリングスワースとギルバートは、iPhoneのアプリで、18歳から88歳の2,250人に、ランダムな時間に「今の気分」「していること」「今していることを考えているか」をたずね、約25万件の答えを集めました。ほとんどすべての活動で、心は30%以上の時間、ほかのことに向いていました。</p>'
  + why('心がさまよっているかどうかは、その時の幸せの10.8%を説明し、何をしているか（4.6%）より大きく関わっていました。時間のずれを使った分析では、心がさまようことが、幸せを感じにくくする原因になっているようでした。研究者は「人の心はさまよう心で、さまよう心は幸せでない心だ」と述べています。') +
  mamoru('何をするかより、していることに気持ちがあるかのほうが、その時の気分に大きく関わっていた、という結果です。モヤモヤするときに、今していることに気持ちをもどしてみると、少し整理できることがあります。' + YOMI) +
  f'<p class="src">{src("mw")}</p>'),
 sec('kuyashisa', '悔しさは「もう少しで」から生まれやすい',
  '<p class="point">オリンピックの研究（1995年）では、銅メダルの人のほうが、銀メダルの人より幸せそうに見えました。</p>'
  '<p>1992年の夏のオリンピックで、競技が終わったときと表彰台の様子を調べた研究です。1994年の別の大会（エンパイア・ステート・ゲームズ）でも、同じ考えを支える結果が出ました。</p>'
  + why('研究者は、人が思いうかべる「もしも」のちがいで説明しています。銀メダルの人は「金メダルだったかもしれない」と考えやすく、銅メダルの人は「メダルなしだったかもしれない」と考えやすい。実際の結果より、何と比べるかで気持ちが変わる、ということです。こうした「もしも」の考え方は、反実仮想と呼ばれます。') +
  '<p>また、人は同じ大きさなら、得をするより損をするほうを重く感じやすいことが知られています（<a href="shinri.html#kuse">売れる仕組みと心理</a>の「損をいやがる気持ち」）。「あと少しで手に入ったのに」は、手に入れそこねた損として感じられやすいのかもしれません。' + YOMI + '</p>'
  + mamoru('悔しいときは、「何と比べているか」を言葉にしてみると、気持ちのもとが見えやすくなります。研究の銅メダルの人のように、別のものと比べる見方もできます。' + YOMI) +
  f'<p class="src">{src("medal")}</p>'),
 sec('koukai', '後悔は、時間がたつと形を変える',
  '<p class="point">ギロビッチとメドヴェックの研究（1994年）では、すぐあとの後悔は「やったこと」、人生をふり返った後悔は「やらなかったこと」が多い、という結果でした。</p>'
  '<p>ニューヨーク州イサカの32人を調べたところ、最近の後悔で「やったこと」を挙げた人は53%、「やらなかったこと」は47%でした。人生全体の後悔では、84%が「やらなかったこと」を挙げました。</p>'
  + why('2023年に、シカゴの科学館の来館者2,600人で、同じ調べ方をやり直した研究があります。すぐあとの後悔では「やったこと」が58%で多く、元の研究と同じ向きでした。一方、長い目で見た後悔は「やったこと」51%、「やらなかったこと」49%で、はっきりした差は出ませんでした。研究者は「一部が再現された」とし、来館者が若めだったことなどが理由かもしれない、と述べています。') +
  mamoru('どちらの研究でも、何を後悔するかは、どれだけ時間がたったかで変わっていました。今の後悔だけで、自分を決めつけなくていいのかもしれません。' + YOMI) +
  f'<p class="src">{src("regret")}</p>'),
 sec('tsunagari', '幸せと健康に強く関わっていたのは、身近な人とのつながり',
  '<p class="point">1938年から続くハーバード大学の研究では、お金や名声よりも、身近な人とのよいつながりが、人を幸せに保っていました。</p>'
  '<p>ハーバード大学の2年生268人から始まり、のちにボストンの市街地で育った456人と、その子ども世代約1,300人も加わった研究です（2017年の記事の時点）。</p>'
  + why('研究を率いるウォルディンガーは、「50歳のときに人間関係にいちばん満足していた人が、80歳でいちばん健康だった」と話しています。50歳での人間関係の満足度は、コレステロールの値よりも、のちの体の健康をよく予想していました。') +
  mamoru('見られているのは、知り合いの数ではなく、関係への満足度です。ほどよい距離のとり方は、<a href="shigarami.html#kyori">人間関係のしがらみ</a>にまとめています。') +
  f'<p class="src">{src("harvard")}</p>'),
 sec('wakeau', '人のために使うお金と、感謝を書き出すこと',
  '<p class="point">人のためにお金を使った人や、感謝したことを書き出した人は、幸せを感じやすかったという研究があります。</p>'
  '<p><b>人のために使う</b>：ダンらの研究（2008年）では、全国の調査、会社のボーナスの使い道の調査、実験の3つが行われました。ボーナスの調査では、ボーナスの額ではなく、人のために使った割合が、のちの幸せと関わっていました。実験では、5ドルを人のために使うだけでも、その日の幸せが高まりました。</p>'
  '<p><b>感謝を書き出す</b>：エモンズとマッカローの研究（2003年）では、感謝したことを週に1回、または毎日書き出した人は、いやなことを書き出した人などと比べて、いくつかの物差しで幸せの度合いが高くなりました。いちばんはっきりしていたのは、よい気分が増えたことです。すべての物差しで差が出たわけではありません。</p>'
  + mamoru('どちらも、大きなことをしなくても試せる形です。収入と幸せの関係は、<a href="yokkyu.html#okane">人の欲求のまとめ</a>の「お金は道具」にあります（出典つき）。') +
  f'<p class="src">{src("dunn", "emmons")}</p>'),
 sec('seiri', '少し整理するための手がかり',
  '<p class="point">上の研究から読み取れる手がかりを、短くまとめました。' + YOMI + '</p>'
  '<ul><li><b>分けて考える</b>：「ほしい」と「楽しめる」は別。手に入れる前に、楽しめそうかを考える。</li>'
  '<li><b>慣れを知る</b>：手に入れた喜びは慣れていく。つらさも、時間とともに変わっていくことが多い。</li>'
  '<li><b>気持ちをもどす</b>：モヤモヤしたら、今していることに気持ちをもどしてみる。</li>'
  '<li><b>比べる相手を言葉にする</b>：悔しいときは、何と比べているかを書き出す。</li>'
  '<li><b>後悔は変わる</b>：今の後悔だけで、自分を決めつけない。</li>'
  '<li><b>つながりと分け合い</b>：身近な人を大切にする。少しの額を人のために使う。感謝したことを書き出す。</li></ul>'
  '<p>これは研究から読み取れる手がかりで、治療や医療のアドバイスではありません。つらい気持ちが長く続くときは、ひとりで抱えずに、<a href="shigarami.html#soudan">相談先</a>や医療機関に相談してください。</p>'
  '<p>運営者の考えは、<a href="kangae.html">「運営者の考え」</a>の19「悔しさも後悔も、人間のバグのようなものだと思う」にあります（ひとりの意見です）。</p>'),
 sec('kanren', 'あわせて読みたい',
  '<p class="point">人の心のくせや気持ちのしくみは、ほかのページにもまとめています。</p>'
  '<ul><li><a href="yokkyu.html">人の欲求のまとめ</a></li>'
  '<li><a href="shinri.html">売れる仕組みと心理</a></li>'
  '<li><a href="majime.html">まじめな人・いい人が損をしやすいしくみ</a></li>'
  '<li><a href="shigarami.html">人間関係のしがらみ</a></li>'
  '<li><a href="shigarami.html#soudan">ひとりで抱えきれないときの相談先</a></li></ul>'),
 sec('shutten', '出典', '<p class="point">このページの説明は、次のページを読んで書きました（2026年12月16日確認）。</p><ul>' + ''.join(f'<li>{a(*S[k])}</li>' for k in S) + '</ul>'
  '<p>研究者の名前は、出典を示すためにのせています。このページは、しくみの説明です。特定の商品やサービスをすすめるものではありません。</p>'),
]

FAQ = [
 ('「ほしい」と「好き」はちがうのですか？', 'ミシガン大学のベリッジの研究室は、ほしがる気持ちと楽しむ気持ちは脳の中で別のしくみだと説明しています。ドーパミンは快楽の物質ではなく、ほしがる気持ちを動かすものだとしています。'),
 ('宝くじに当たると幸せになれますか？', 'よく知られた1978年の研究は、宝くじに当たった人は当たらなかった人より幸せだとはいえない、と結論づけました。のちの研究は、慣れ方は人によって大きくちがい、慣れきれないこともあると示しています（Diener ほか 2006年）。'),
 ('銅メダルの人が銀メダルの人より幸せそうなのはなぜですか？', '銀メダルの人は「金メダルだったかもしれない」と、銅メダルの人は「メダルなしだったかもしれない」と比べやすいからだと、研究者は説明しています（Medvec ほか 1995年）。'),
 ('人はどんなことを後悔しやすいですか？', '1994年の研究では、すぐあとは「やったこと」、人生をふり返ると「やらなかったこと」を悔やむ人が多い結果でした。2023年のやり直しでは、すぐあとの傾向は同じでしたが、長い目で見た後悔でははっきりした差が出ませんでした。'),
 ('幸せと強く関わっていることは何ですか？', 'ハーバード大学の長い研究では、身近な人とのよいつながりが、幸せと健康に強く関わっていました。別の研究では、今していることに心があるかどうかが、何をしているかよりその時の幸せに関わっていました。'),
]
LD = json.dumps([
 {"@context": "https://schema.org", "@type": "WebPage", "name": "幸せと脳のしくみ", "url": "https://hatyu21-png.github.io/shiawase.html", "inLanguage": "ja",
  "description": "「ほしい」と「好き」のちがい、慣れ、心のさまよい、悔しさと後悔、人とのつながりと幸せの関係を、研究の出典つきで説明するページ。",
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
<title>幸せと脳のしくみ：「ほしい」と「好き」、慣れ、悔しさと後悔｜はじめて福業ナビ</title>
<meta name="description" content="人はなぜ慣れるのか、悔しさや後悔はどう生まれるのか。「ほしい」と「好き」のちがい、心のさまよい、人とのつながりと幸せの関係を、研究の出典つきで説明します。">
<meta name="robots" content="index,follow">
<link rel="canonical" href="https://hatyu21-png.github.io/shiawase.html">
<meta property="og:type" content="article">
<meta property="og:locale" content="ja_JP">
<meta property="og:site_name" content="はじめて福業ナビ">
<meta property="og:title" content="幸せと脳のしくみ">
<meta property="og:url" content="https://hatyu21-png.github.io/shiawase.html">
<meta property="og:description" content="幸せの感じ方と、悔しさや後悔のしくみを、研究の出典つきで。">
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
<div class="title-row">{ART}<h1>幸せと脳のしくみ</h1></div>
<p class="lede">幸せの感じ方や、悔しさ、後悔がどう生まれるかを、脳と心のしくみから、研究の出典つきで説明します。気持ちを少し整理する手がかりも、同じ研究から紹介します。</p>
<p class="meta">最終確認 {CHECKED} ・ 研究論文と、研究機関や学会の公式ページをもとにしています</p>
</div></header>
<nav aria-label="ページ内の目次"><div class="in"><a href="./">トップへ</a><a href="yokkyu.html">人の欲求のまとめ</a><a href="kangae.html">運営者の考え</a></div></nav>
<main>
{''.join(SECS)}{FAQ_HTML}</main>
<footer class="band"><div class="wrap"><p class="meta" style="margin:0"><a href="./">はじめて福業ナビ</a> ・ {CHECKED}更新</p></div></footer>
</body>
</html>
'''
open(os.path.join(site, 'shiawase.html'), 'w', encoding='utf-8').write(page)
print('built shiawase.html')
import runpy as _rp
_rp.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'simple.py'))['apply'](os.path.join(site, 'shiawase.html'))
