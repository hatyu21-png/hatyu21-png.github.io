#!/usr/bin/env python3
"""Build ningen.html (人間ってどんな生き物？). Why people overrate themselves, why humans feel smartest, how little we know,
why people make foolish-looking choices, whether humanity is needed by the Earth (views only, no verdict), and why people have children (no judgment).
Usage: python3 -I data/build_ningen.py SITE_DIR
Every claim carries a named public source that was read. No figures unless a named source gives them.
Explains how every brain works, never contempt for people. No ads. Opinions go in kangae.html, not here.
"""
import sys, re, os, json
site = sys.argv[1]
idx = open(os.path.join(site, 'index.html'), encoding='utf-8').read()
style = re.search(r'<style>([\s\S]*?)</style>', idx).group(1)
sprite = re.search(r'<svg width="0" height="0"[\s\S]*?</svg>', idx).group(0)
GA = re.search(r'<!-- Google tag \(gtag\.js\) -->[\s\S]*?</script>\s*<script>[\s\S]*?</script>\n', idx)
GA = GA.group(0) if GA else ''
CHECKED = '2026年12月17日'
def a(u, t): return f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'

S = {
 'koppel': ('https://open.lnu.se/index.php/metapsychology/article/view/2932', 'Koppel ほか「Svenson（1981）の運転の自己評価研究の追試」Meta-Psychology 7巻（2023年）'),
 'pronin': ('https://collaborate.princeton.edu/en/publications/the-bias-blind-spot-perceptions-of-bias-in-self-versus-others/', 'Pronin・Lin・Ross「The bias blind spot」Personality and Social Psychology Bulletin 28巻（2002年）'),
 'dk': ('https://ideas.repec.org/a/eee/intell/v96y2023ics0160289622000988.html', 'Dunkel・Nedelec・van der Linden「ダニング＝クルーガー効果の再検討」Intelligence 96巻（2023年）'),
 'chimp': ('https://www.sciencedaily.com/releases/2007/12/071203094823.htm', 'ScienceDaily「Chimps Outperform Humans At Memory Task」（2007年12月3日。京都大学 Inoue・Matsuzawa、Current Biology の紹介）'),
 'nyd': ('https://sites.google.com/nyu.edu/nydeclaration/background', '「動物の意識に関するニューヨーク宣言」（2024年4月19日、ニューヨーク大学）'),
 'ied': ('https://pmc.ncbi.nlm.nih.gov/articles/PMC3062901/', 'Rozenblit・Keil「The misunderstood limits of folk science: an illusion of explanatory depth」Cognitive Science 26巻（2002年）'),
 'mora': ('https://journals.plos.org/plosbiology/article/info:doi/10.1371/journal.pbio.1001127', 'Mora ほか「How many species are there on Earth and in the ocean?」PLoS Biology 9巻（2011年）'),
 'noaa': ('https://oceanexplorer.noaa.gov/facts/explored.html', '米国海洋大気庁（NOAA）Ocean Exploration「How much of the ocean have we explored?」（2026年4月20日更新）'),
 'kahneman': ('https://nobelprize.org/prizes/economic-sciences/2002/popular-information', 'ノーベル財団「2002年ノーベル経済学賞の一般向け解説（カーネマン、不確かなときの判断）」'),
 'thaler': ('https://www.nobelprize.org/prizes/economic-sciences/2017/popular-information/', 'ノーベル財団「2017年ノーベル経済学賞の一般向け解説（セイラー、経済学と心理学）」'),
 'groupthink': ('https://pressbooks.montgomerycollege.edu/commtheory/chapter/chapter-11-groupthink/', 'モンゴメリー大学のオープン教科書「Groupthink」の章（Janis 1972年・1982年の紹介）'),
 'ipbes': ('https://www.unep.org/news-and-stories/press-release/natures-dangerous-decline-unprecedented-species-extinction-rates', '国連環境計画「IPBES 地球規模評価報告書」の発表（2019年5月6日）'),
 'satoyama': ('https://www.env.go.jp/nature/satoyama/initiative.html', '環境省「SATOYAMAイニシアティブ」'),
 'sep': ('https://plato.stanford.edu/archives/sum2025/entries/ethics-environmental/', 'スタンフォード哲学百科事典「Environmental Ethics」（2025年夏版）'),
 'fitness': ('https://evolution.berkeley.edu/teach-resources/fitness', 'カリフォルニア大学バークレー校 Understanding Evolution「Fitness」'),
 'jinkou': ('https://www.mhlw.go.jp/toukei/saikin/hw/jinkou/kakutei25/dl/04_houdouR07.pdf', '厚生労働省「令和7（2025）年人口動態統計（確定数）」（2026年9月30日公表）'),
 'un': ('https://www.un.org/development/desa/pd/node/4354', '国連経済社会局 人口部「World Population Prospects 2024」'),
 'shussei': ('https://www.jili.or.jp/lifeplan/lifeevent/801.html', '生命保険文化センター（国立社会保障・人口問題研究所「第17回出生動向基本調査」の紹介）'),
 'pew': ('https://www.pewresearch.org/social-trends/2024/07/25/the-experiences-of-u-s-adults-who-dont-have-children/', 'ピュー・リサーチ・センター「子どもを持たないアメリカの大人」（2024年7月25日）'),
 'todd': ('https://abcwest.cogs.indiana.edu/pmwiki/pdf/todd.currentdirections.2007.pdf', 'Todd・Gigerenzer「Environments that make us smart: ecological rationality」Current Directions in Psychological Science 16巻（2007年）'),
 'woolley': ('https://www.cmu.edu/homepage/society/2010/fall/group-think.shtml', 'カーネギーメロン大学「Group Think」（2010年秋。Woolley ほか、Science 2010年の紹介）'),
 'caviola': ('https://pubmed.ncbi.nlm.nih.gov/29517258/', 'Caviola・Everett・Faber「The moral standing of animals: Towards a psychology of speciesism」Journal of Personality and Social Psychology 116巻（2019年）'),
 'bastian': ('https://www.psy.uq.edu.au/~uqbbast1/Bastian%20et%20al%20PSPB%202012.pdf', 'Bastian ほか「Don’t mind meat?」Personality and Social Psychology Bulletin 38巻（2012年）'),
 'tmt': ('https://eprints.soton.ac.uk/383507/1/Vail%2520%2526%2520Juhl%252C%25202015.pdf', 'Vail・Juhl「An appreciative view of the brighter side of terror management processes」Social Sciences 4巻（2015年）'),
 'meaning': ('https://www.its.caltech.edu/~squartz/HKLifeisPrettyMeaningful.pdf', 'Heintzelman・King「Life is pretty meaningful」American Psychologist（2014年）'),
 'holt': ('https://journals.plos.org/plosmedicine/article/info:doi/10.1371/journal.pmed.1000316', 'Holt-Lunstad・Smith・Layton「Social relationships and mortality risk」PLoS Medicine 7巻（2010年）'),
 'inochi': ('https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/hukushi_kaigo/seikatsuhogo/jisatsu/soudan_tel.html', '厚生労働省「電話相談」（いのちの電話、よりそいホットラインなど）'),
 'false': ('https://news.mit.edu/2018/study-twitter-false-news-travels-faster-true-stories-0308', 'MIT News「Study: On Twitter, false news travels faster than true stories」（2018年3月8日。Vosoughi・Roy・Aral、Science 2018年の紹介）'),
 'ostrom': ('https://nobelprize.org/prizes/economic-sciences/2009/popular-information', 'ノーベル財団「2009年ノーベル経済学賞の一般向け解説（オストロム、共有の資源の管理）」'),
}
def src(*keys): return '出典：' + '、'.join(a(*S[k]) for k in keys)

style += '''
/* NINGEN: */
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
       f'<circle cx="32" cy="34" r="16" fill="var(--paper)" {_K}/><path d="M18 30 Q32 22 46 30 M24 42 Q32 48 40 42" fill="none" {_K}/>'
       f'<circle cx="26" cy="34" r="2" fill="var(--ink)"/><circle cx="38" cy="34" r="2" fill="var(--ink)"/>'
       f'<path d="M32 18 V10 M26 12 L32 8 L38 12" fill="none" {_K}/><circle cx="50" cy="14" r="3" fill="var(--sun)" {_K}/></svg>')

def sec(sid, title, body):
    return f'<section class="band sec" id="{sid}"><div class="wrap">\n<h2>{title}</h2>\n{body}\n</div></section>\n'
def why(t): return f'<div class="why"><b>なぜそうなるの？</b>{t}</div>'
def mamoru(t): return f'<div class="mamoru"><b>守る目で見ると</b>{t}</div>'
def views(t): return f'<div class="why"><b>いろいろな見方</b>{t}</div>'
YOMI = '<span class="yomi">（ここはこのサイトの読み取りです）</span>'

SECS = [
 sec('ichigen', 'ひとことで：人間は、思っているより知らず、思っているより自分を高く見る',
  '<p class="point">研究を見ると、人間は、自分を実際より高く見やすく、知っているつもりのことも、説明しようとすると分かっていないことが多い生き物です。</p>'
  '<ul><li><b>自分は平均より上</b>：多くの人が、自分の運転を「平均より上手」と答える。</li>'
  '<li><b>人間だけが賢いわけではない</b>：数字をすばやく覚えるテストで、若いチンパンジーが大学生を上回った。</li>'
  '<li><b>知った気になる</b>：身近な道具のしくみも、説明しようとすると、分かっていないことに気づく。地球の生き物の多くは、まだ名前もついていない。</li>'
  '<li><b>見下すしくみ</b>：人は、都合に合わせて、動物の心を小さく見積もることがある。</li>'
  '<li><b>まちがえやすい近道</b>：人はだれでも、近道の判断や目先の得、集団の空気にひっぱられる。</li>'
  '<li><b>愚かではない力</b>：場面に合った近道や、みんなで知恵を出し合う力もある。</li>'
  '<li><b>世の中のわけわからなさ</b>：うそが速く広がる、みんなのものが使いすぎになる、などのしくみがある。</li>'
  '<li><b>地球と人類</b>：人類が地球に必要かどうかには、いくつもの考え方がある。</li>'
  '<li><b>子孫を残す</b>：生き物としてのしくみと、一人ひとりの事情の両方がある。</li>'
  '<li><b>生きたい</b>：受けついだしくみに加え、人とのつながりや、生きる意味を感じる心が支えている。</li></ul>'
  '<p>ここで紹介するのは、だれか特定の人をばかにする話ではなく、だれの脳にもあるしくみの話です。自分にもあてはまると知ることが、振り回されないための手がかりになります。' + YOMI + '</p>'
  '<p>ここにのせた研究の多くは、アメリカやヨーロッパで行われたものです。研究が示すのは傾向で、全員にあてはまるわけではありません。</p>'),

 sec('kashikoi', '自分を「いちばん賢い」と思ってしまうしくみ',
  '<p class="point">多くの人は、自分を平均より上だと考え、自分のかたよりには気づきにくいことが分かっています。</p>'
  + why('<ul><li><b>平均より上</b>：スベンソンの研究（1981年）では、多くの人が自分の運転を平均より上手だと答えました。2023年に1,203人で行われた追試でも、同じ傾向が確かめられています。全員が平均より上ということはありえないので、多くの人が自分を高く見ていることになります。</li>'
        '<li><b>かたよりは他人に見える</b>：プロニンらの研究（2002年）では、人は、かたよりを自分より他人に多く見つけました（「バイアスの盲点」）。</li>'
        '<li><b>できない人ほど自信がある？</b>：よく知られる「ダニング＝クルーガー効果」は、あとの研究で、その多くが数字のまとめ方のくせによるものではないかと指摘されました。2023年の研究では、効果はあるものの小さい、とされています。</li></ul>') +
  mamoru('自分を少し高く見るのは、多くの人に共通するくせです。大事な決めごとの前に、自分の考えを、ちがう立場の人や数字で確かめることは、このくせを補う方法です。' + YOMI + '<br>押しつけてくる人のしくみは、<a href="furimawasarenai.html#oshitsuke">「人に振り回されないしくみ」</a>にまとめています。') +
  f'<p class="src">{src("koppel", "pronin", "dk")}</p>'),

 sec('doubutsu', '人間だけが賢いわけではない',
  '<p class="point">人間は自分たちをいちばん賢い生き物だと考えがちですが、ほかの動物が人間を上回る力や、動物の意識についての研究が増えています。</p>'
  + why('<ul><li><b>チンパンジーの記憶</b>：京都大学の研究（2007年）では、画面に一瞬だけ出る数字の位置を覚えるテストで、若いチンパンジーが大学生を上回りました。</li>'
        '<li><b>動物の意識</b>：2024年に研究者たちが出した「動物の意識に関するニューヨーク宣言」は、哺乳類と鳥に意識があることは強く支持されていて、ほかの脊椎動物や、タコ、カニ、ハチなど多くの無脊椎動物にも、意識がある現実的な可能性がある、としています。</li></ul>'
        '「賢さ」は一つの物差しでは測れず、人間が得意な物差しで測れば、人間がいちばんに見えやすくなります。' + YOMI) +
  f'<p class="src">{src("chimp", "nyd")}</p>'),

 sec('mikudasu', '人間も動物なのに、動物を見下してしまうしくみ',
  '<p class="point">人は、生き物の種類によって、心の重さや扱いを大きく変えます。その背景には、だれの心にもあるしくみがあると、研究で分かってきました。</p>'
  + why('<ul><li><b>種で差をつける</b>：カヴィオラらの5つの研究（2019年）は、生き物の種類だけを理由に、命の重さに差をつける考え方（種差別、スピーシズム）の強さを測る物差しをつくりました。この考え方が強い人ほど、人種や性別への偏見、人の上下を当然と考える傾向も強いことが分かりました。似たしくみが働いているのではないか、と研究者は考えています。</li>'
        '<li><b>食べる動物ほど「心がない」と思う</b>：バスティアンらの研究（2012年）では、食べてよいと思われている動物ほど、心のはたらきが少ないと見られていました。肉を食べる人に「この牛は食肉になる」と伝えると、「農場で暮らしている」と伝えたときより、その牛の心を低く見ました。菜食の人には、この差は出ませんでした。動物の心を低く見るほど、食べることへのいやな気持ちが小さくなっていました。研究者は、動物を大切に思う気持ちと、肉を食べることのくいちがい（「肉のパラドックス」）を、心を低く見ることでやわらげているのではないか、と考えています。</li></ul>') +
  '<p>何をどう食べるかは、国や地域、信仰、暮らしによってちがいます。ここで扱うのは、食べ方の良し悪しではなく、心のしくみです。同じ研究者も、この傾向は動物の種類や文化によってちがうとしています。</p>'
  + mamoru('人は、自分たちに都合のよいように、相手の心を小さく見積もることがあります。それは動物にかぎらず、人と人のあいだでも起きうることです。「相手には心がない」と感じたときは、その感じ方がどこから来ているのかを考えてみる手がかりになります。' + YOMI + '<br>動物にも意識があるとする研究者の宣言は、上の「人間だけが賢いわけではない」に、ペットを家族と感じる人の気持ちは<a href="pet.html">「ペットは家族」</a>にまとめています。') +
  f'<p class="src">{src("caviola", "bastian")}</p>'),

 sec('shittaki', '人間は、未知なのに知った気になる',
  '<p class="point">人は、身近なもののしくみを「分かっている」と感じていても、説明しようとすると分かっていないことに気づきます。そして、地球や人間自身にも、まだ分からないことがたくさんあります。</p>'
  + why('<ul><li><b>説明の深さの錯覚</b>：ロゼンブリットとケイルの研究（2002年）では、ファスナーや水洗トイレなどのしくみを「どれくらい分かっているか」を答えてもらったあと、実際に説明してもらうと、多くの人の自己評価が下がりました。ものごとのしくみについては、この錯覚が強く出ました。</li>'
        '<li><b>名前のない生き物</b>：2011年の推計では、地球の生き物は約870万種で、陸の生き物の約86%、海の生き物の約91%は、まだ記録されていないとされています。</li>'
        '<li><b>見ていない海の底</b>：米国海洋大気庁によると、2026年4月の時点で、今の音波の装置で地図がつくられた海底は28.7%で、深い海の底を目で見た範囲は0.001%に足りません。</li></ul>') +
  mamoru('「知っている」と感じたら、一度、人に説明できるかを試してみると、分かっていないところが見えます。' + YOMI + '<br>運営者の考えは、<a href="kangae.html">「運営者の考え」</a>の21にあります（ひとりの意見です）。') +
  f'<p class="src">{src("ied", "mora", "noaa")}</p>'),

 sec('oroka', '人が愚かに見えることをしてしまうしくみ（だれの脳にもある）',
  '<p class="point">人がおかしな判断をしてしまうのは、頭が悪いからではなく、だれの脳にもある「近道」や「目先を優先するくせ」、集団の空気によるものだと、研究で分かってきました。</p>'
  + why('<ul><li><b>近道の判断</b>：2002年にノーベル経済学賞を受けたカーネマンと、共同研究者のトヴェルスキーは、人は先が分からないとき、きちんと計算する代わりに「近道」で判断し、それが確率の考え方とくいちがうことを示しました。たとえば、小さな病院でも大きな病院でも「生まれる子の6割以上が男の子になる日」は同じくらいあると答えがちです（実際は、人数の少ない小さな病院のほうが、かたよった日が多くなります）。政治に関心がある人の説明を読むと、実際には人数がずっと多い営業の仕事より、議員だと考えがちでした。</li>'
        '<li><b>目先を優先する</b>：2017年にノーベル経済学賞を受けたセイラーは、人は近いうちの得や損を、遠い先のものより大きく感じることを示しました。先のことを考える「計画する自分」と、目の前で動く「行動する自分」がいる、という見方も紹介されています。食べ物、たばこ、お金の使い方、貯金などで、あとから「なんであんなことを」と思うのは、このためです。</li>'
        '<li><b>集団で愚かになる</b>：心理学者ジャニスは、仲のよいまとまった集団では、「みんなと同じでいたい」気持ちが、現実をよく見ることに勝ってしまうことがあると考え、「集団浅慮（グループシンク）」と呼びました。自分たちは失敗しないと思いこむ、警告を軽く見る、反対意見を自分で飲みこむ、だまっている人を賛成とみなす、などのしるしがあるとしています。1961年のアメリカのキューバ侵攻の失敗が、代表的な例として挙げられています。</li></ul>') +
  mamoru('<ul><li><b>先に手を打つ</b>：ノーベル財団の解説は、セイレーンの歌を聞いても船を向けないよう、自分を帆柱にしばらせたオデュッセウスの話を例にしています。目先の誘いに負けそうなことは、前もって選べないようにしておく。貯金を先に別にしておくのも、その一つです。</li>'
           '<li><b>はじめの設定を味方にする</b>：同じ解説は、何もしなければそうなる「はじめの設定」が、人の選択を大きく左右すると紹介しています。</li>'
           '<li><b>あえて反対する役をつくる</b>：ジャニスは、集団で決めるときに、わざと反対意見を言う役を決めること、上に立つ人が先に意見を言わないこと、外の人の意見を聞くことを、すすめています。</li>'
           '<li><b>比べる前の数を見る</b>：「いかにもそれらしい」と感じたら、そもそもどちらがどれだけ多いのかを確かめる。' + YOMI + '</li></ul>'
           '損を強く感じるくせや、はじめの数字にひっぱられるくせは、<a href="shinri.html">「売れる仕組みと心理」</a>にまとめています。') +
  f'<p class="src">{src("kahneman", "thaler", "groupthink")}</p>'),

 sec('orokadenai', '人が愚かではないしくみ（だれの脳にもある力）',
  '<p class="point">人の判断にはくせがありますが、同時に、少ない手がかりでうまく決める力や、みんなで知恵を出し合う力も、研究で分かっています。</p>'
  + why('<ul><li><b>近道も、場面に合えば強い</b>：トッドとギーゲレンツァーのまとめ（2007年）によると、単純な決め方（ヒューリスティクス）は、まわりの環境のしくみに合っているときによく当たります。2003年のウィンブルドン男子の試合結果を予想したとき、テニスにくわしくない人が「名前を知っている選手が勝つ」と選んだ当たりの割合は72%で、専門家の69%を上回りました。たった一つの決め手で選ぶ方法が、先の読みにくい場面では、複雑な計算と同じくらいか、それ以上に当たることもあるとされています。</li>'
        '<li><b>みんなの知恵</b>：ウーリーらの研究（2010年、699人を2〜5人のグループに分けたもの）では、グループには、いろいろな課題に共通する「集団の知能」があり、成績のちがいの約40%を説明しました。それは、一人ひとりの頭のよさだけでは決まらず、相手の気持ちを読みとる力が高いグループ、話す順番をみんなで分け合うグループで高くなりました。一人が話しつづけるグループでは低くなりました。</li>'
        '<li><b>みんなで決めたルールで守る</b>：2009年にノーベル経済学賞を受けたオストロムは、漁場や牧草地、水路など、みんなで使う資源を、使う人たちが自分たちでルールをつくって、長くうまく守ってきた例が多いことを示しました（下の「世の中がわけわからんことになるしくみ」にくわしく）。</li></ul>') +
  mamoru('<ul><li><b>話す順番を分け合う</b>：一人が話しつづけないようにするだけで、グループの知恵は出やすくなります。</li>'
           '<li><b>近道を使う場所を選ぶ</b>：近道の判断は、場面に合えば強い道具です。合っているかどうかを考えることが、愚かさとかしこさの分かれ目になります。' + YOMI + '</li></ul>') +
  f'<p class="src">{src("todd", "woolley", "ostrom")}</p>'),

 sec('wakewakaran', '世の中が「わけわからん」ことになるしくみ',
  '<p class="point">一人ひとりはそれなりに考えて動いていても、たくさんの人が集まると、だれも望んでいない、わけの分からない結果になることがあります。いくつかのしくみが分かっています。</p>'
  + why('<ul><li><b>うそは本当より速く広がる</b>：MITの研究（2018年）は、2006年から2017年までのツイッター上の約12万6,000件の話の広がりを調べました。うその話は、本当の話より約70%多く転送され、本当の話が1,500人に届くまでには、うその話の約6倍の時間がかかりました。うその話への返事には、驚きや嫌悪が多く見られました。自動で投稿するプログラム（ボット）を除いても差は消えず、広げていたのは主に人間でした。研究者は、うその話のほうが「新しく」感じられ、人は新しいことを伝えたくなるからではないか、と考えています。</li>'
        '<li><b>みんなのものは使いすぎになりやすい</b>：みんなで使う資源は、一人ひとりが自分の得だけを考えると、使いすぎになりやすい、と長く考えられてきました。オストロムは、使う人たちが自分たちでルールをつくり、見まわりも自分たちでするときに、うまく守られやすいことを示しました。外から押しつけたルールは守られにくく、ネパールでは、政府などが建てた頑丈なダムより、地元で管理する昔ながらの水路のほうが、水を公平に分けられていた例が紹介されています。</li>'
        '<li><b>みんなが「自分が正しい」と思う</b>：人は、自分は物事をそのまま見ていると感じやすく、ちがう意見の人を「おかしい」と受け取りやすいことが分かっています。くわしくは<a href="furimawasarenai.html#oshitsuke">「自分が正しいと押しつける人のしくみ」</a>に。</li>'
        '<li><b>集団の空気と目先の得</b>：上の「人が愚かに見えることをしてしまうしくみ」の、集団浅慮や目先を優先するくせも、世の中をわけの分からない方向へ動かします。</li></ul>') +
  mamoru('<ul><li><b>驚きや怒りを感じたら、広める前に一呼吸</b>：うその話は、驚きや嫌悪をさそいやすいことが分かっています。だれが言っているのか、もとの出どころはどこかを確かめてから広めても、遅くはありません。' + YOMI + '</li>'
           '<li><b>近くのことは、近くの人で決める</b>：オストロムの研究は、使う人が自分たちでルールづくりにかかわると、守られやすいことを示しています。</li></ul>'
           'ここでは、どの国や立場が正しいかの答えは出しません。しくみを知ることで、振り回されにくくなることをめざしています。') +
  f'<p class="src">{src("false", "ostrom")}</p>'),

 sec('chikyuu', '人類は、地球にとって必要なのか',
  '<p class="point">この問いには、決まった答えはありません。ここでは、事実と、いくつかの考え方を並べます。このページとしての答えは出しません。</p>'
  '<p>2019年の国連の報告（IPBES）によると、約100万種の生き物が絶滅のおそれにあり、陸の約75%、海の約66%が、人間の活動で大きく変えられています。一方で、先住民や地域の人々が守ってきた土地では、自然の減り方がゆるやかだったとも報告されています。</p>'
  + views('<ul><li><b>人間がいて保たれる自然もある</b>：環境省の「SATOYAMAイニシアティブ」は、田んぼや雑木林など、人が長く手を入れてきたことで保たれてきた自然があり、人を遠ざけて守るだけでは足りない、としています。</li>'
          '<li><b>人間を中心に考える見方</b>：自然は人間にとって役立つから大切だ、という考え方です。弱い形では、将来の人のためにも自然を大切にする、と考えます。</li>'
          '<li><b>生き物すべてに価値がある見方</b>：哲学者テイラーのように、人間の役に立つかどうかとは別に、一つひとつの生き物に価値がある、とする考え方です。</li>'
          '<li><b>地球をひとつの共同体と見る見方</b>：レオポルドの「土地の倫理」のように、人間を、土や水や動植物と同じ共同体の一員と考える見方です。</li></ul>'
          '（これらの考え方は、スタンフォード哲学百科事典の「環境倫理」の項目にもとづいています。）') +
  '<p>報告書は、これからのために、社会のしくみを根本から変える必要がある、とまとめています。人類が「必要かどうか」より、「どうかかわるか」を問う声もある、と読めます。' + YOMI + '</p>'
  f'<p class="src">{src("ipbes", "satoyama", "sep")}</p>'),

 sec('shison', '人は、なぜ子孫を残すのか',
  '<p class="point">生き物としてのしくみと、一人ひとりの事情の両方から見ることができます。子どもを持つことも、持たないことも、その人の選択や事情によるもので、ここでは良い悪いを言いません。</p>'
  + why('<ul><li><b>生き物のしくみ</b>：進化の考え方では、次の世代に、ほかよりどれだけ多く子孫を残せたかを「適応度」と呼びます（カリフォルニア大学バークレー校）。子孫を残しやすい性質ほど、世代を重ねて広がっていくため、今の生き物には、子孫を残そうとするしくみが受けつがれています。</li>'
        '<li><b>人の場合は事情が大きい</b>：人は、生き物のしくみだけで子どもを持つかどうかを決めているわけではありません。お金、年齢、仕事、相手の有無、社会の状況など、さまざまな事情がかかわっています。</li></ul>') +
  '<p><b>数字で見ると</b></p>'
  '<ul><li>日本で2025年に生まれた子どもは671,270人で、10年続けて減り、これまででいちばん少なくなりました。合計特殊出生率は1.14で、これもいちばん低い数字です（厚生労働省）。</li>'
  '<li>世界全体の出生率は2.25で、1990年の3.31から下がっています（国連）。</li>'
  '<li>日本で、理想の数だけ子どもを持たない理由は、「お金がかかりすぎる」52.9%、「高年齢で生むのはいや」35.0%、「育児の負担に耐えられない」27.8%、「ほしいけれどもできない」24.2%などでした（第17回出生動向基本調査）。</li>'
  '<li>アメリカの50歳未満で、子どもを持つ見込みが低いと答えた人の理由は、「とにかくほしくない」57%、「ほかのことに集中したい」44%、「世の中の状況」38%、「お金の余裕がない」36%などでした（ピュー・リサーチ・センター、2024年）。</li></ul>'
  '<p>国によって、理由の並び方がちがいます。お金や体のこと、ほしくてもできないことなど、本人だけでは決められない事情も多くあります。' + YOMI + '</p>'
  f'<p class="src">{src("fitness", "jinkou", "un", "shussei", "pew")}</p>'),

 sec('ikitai', '人が「生きたい」と思うしくみ',
  '<p class="point">人が生きたいと思う気持ちには、生き物として受けついだしくみと、人とのつながりや、生きる意味を感じる心のしくみがかかわっています。</p>'
  + why('<ul><li><b>生き物として受けついだしくみ</b>：進化の考え方では、生きのびて次の世代を残しやすい性質ほど、世代を重ねて広がります（上の「人は、なぜ子孫を残すのか」）。生きようとする力は、長い時間をかけて受けつがれてきたものだといえます。' + YOMI + '</li>'
        '<li><b>いつか終わると知っている</b>：心理学の「存在脅威管理理論」は、人は自分がいつか死ぬことを知っている生き物で、その不安を、自分が大切にしている考え方や、自分には価値があるという感覚、身近な人とのつながりで支えている、と考えます。2015年の研究のまとめでは、時間にかぎりがあると感じることが、健康に気をつけたり、人を思いやったりする行動につながる場合もあると紹介されています（まだ初期の研究もあります）。</li>'
        '<li><b>多くの人が、人生に意味を感じている</b>：132か国の調査（2007年）では、平均で約91%の人が「自分の人生には大切な目的や意味がある」と答え、いちばん低い国でも60%を超えていました。人とのつながりを感じると意味を感じやすくなり、仲間はずれにされると下がりました。ちょっとしたよい気分や、毎日の決まった習慣も、意味を感じる手がかりになるとされています。</li>'
        '<li><b>つながりは、生きる力と結びついている</b>：148の研究（約31万人、平均7.5年）をまとめた研究（2010年）では、人とのつながりが強い人は、生きのびる見込みが約50%高い結果でした。原因と結果を示すものではないこと、北米と西ヨーロッパの研究が多いことは、研究者自身が注意として挙げています。</li></ul>') +
  mamoru('生きたいと思う気持ちは、大きな夢がなくても、だれかとのつながりや、毎日のちいさな習慣からも育つといえます。' + YOMI) +
  '<p><b>生きるのがつらいと感じたら</b>：ひとりで抱えないでください。日本では、次の窓口で話を聞いてもらえます（厚生労働省の案内による）。</p>'
  '<ul><li><b>いのちの電話</b>：0120-783-556（毎日16時〜21時、毎月10日は朝8時から翌朝8時まで）、0570-783-556（10時〜22時）</li>'
  '<li><b>よりそいホットライン</b>：0120-279-338（24時間）</li>'
  '<li><b>こころの健康相談統一ダイヤル</b>：0570-064-556（受付時間は都道府県によってちがいます）</li></ul>'
  '<p>ほかの国にお住まいの方は、お住まいの地域の相談窓口を使ってください。いのちに危険があるときは、すぐに救急（日本では119番）に連絡してください。</p>'
  f'<p class="src">{src("tmt", "meaning", "holt", "inochi")}</p>'),

 sec('matome', '人間を知ると、振り回されにくくなる',
  '<p class="point">自分を高く見るくせ、知った気になるくせ、近道や目先や空気にひっぱられるくせは、だれにでもあります。知っていれば、立ち止まることができます。' + YOMI + '</p>'
  '<ul><li><b>確かめる</b>：大事なことは、ちがう立場の人や数字で確かめる（自分を高く見る）。</li>'
  '<li><b>説明してみる</b>：分かったつもりのことを、人に説明できるか試す（知った気になる）。</li>'
  '<li><b>先に手を打つ</b>：目先の誘いに負けそうなことは、前もって選べないようにしておく（目先を優先する）。</li>'
  '<li><b>反対意見の席をつくる</b>：みんなで決めるときは、あえて反対する役を置く（集団浅慮）。</li>'
  '<li><b>話す順番を分け合う</b>：みんなの知恵が出やすくなる（愚かではないしくみ）。</li>'
  '<li><b>広める前に一呼吸</b>：驚きや怒りをさそう話ほど、出どころを確かめる（世の中のわけわからなさ）。</li>'
  '<li><b>つながりを大事にする</b>：生きる意味や力は、人とのつながりと結びついている（生きたい）。</li>'
  '<li><b>ほかの生き物も見る</b>：人間の物差しだけで、賢さや価値を決めない（動物、地球）。</li></ul>'),

 sec('kanren', 'あわせて読みたい',
  '<p class="point">人の心のくせは、ほかのページにもまとめています。</p>'
  '<ul><li><a href="furimawasarenai.html">人に振り回されない・ためこまない・ぐるぐるしないしくみ</a></li>'
  '<li><a href="shinri.html">売れる仕組みと心理</a></li>'
  '<li><a href="katayori.html">情報のかたより：数字とグラフで見る</a></li>'
  '<li><a href="yokkyu.html">人の欲求のまとめ</a></li>'
  '<li><a href="shiawase.html">幸せと脳のしくみ</a></li></ul>'),

 sec('shutten', '出典', '<p class="point">このページの説明は、次のページを読んで書きました（2026年12月17日確認）。</p><ul>' + ''.join(f'<li>{a(*S[k])}</li>' for k in S) + '</ul>'
  '<p>研究者の名前は、出典を示すためにのせています。このページは、しくみと考え方の紹介です。特定の生き方や考え方をすすめたり否定したりするものではありません。</p>'),
]

FAQ = [
 ('人はなぜ自分を賢いと思ってしまうのですか？', '多くの人は自分を平均より上だと考え（Svenson 1981年、Koppel ほか 2023年の追試）、かたよりを自分より他人に見つけやすいことが分かっています（Pronin ほか 2002年）。'),
 ('人間は本当にいちばん賢い生き物ですか？', '賢さは一つの物差しでは測れません。数字の位置をすばやく覚えるテストでは、若いチンパンジーが大学生を上回りました（京都大学 2007年）。2024年のニューヨーク宣言は、哺乳類と鳥に意識があることを強く支持するとしています。'),
 ('人が愚かな判断をしてしまうのはなぜですか？', '頭の良し悪しではなく、だれの脳にもある「近道の判断」（カーネマン）、近い得や損を大きく感じる「目先を優先するくせ」（セイラー）、まとまった集団で反対しにくくなる「集団浅慮」（ジャニス）などによるものだと考えられています。'),
 ('人類は地球にとって必要ですか？', '決まった答えはありません。人が手を入れて保たれてきた自然もある一方、人間の活動で約100万種が絶滅のおそれにあると報告されています。人間中心の見方、生き物すべてに価値があるとする見方など、いくつもの考え方があります。'),
 ('人が愚かでないのはどんなところですか？', '単純な決め方も、場面に合えばよく当たります（Todd・Gigerenzer 2007年）。グループには「集団の知能」があり、相手の気持ちを読みとる力が高く、話す順番を分け合うグループで高くなりました（Woolley ほか 2010年）。'),
 ('人間も動物なのに、なぜ動物を見下すのですか？', '生き物の種類だけで命の重さに差をつける考え方（種差別）は、人への偏見と似たしくみと結びついていることが分かっています（Caviola ほか 2019年）。食べる動物ほど心を低く見る傾向もあり、動物を大切に思う気持ちと食べることのくいちがいをやわらげているのではないかと考えられています（Bastian ほか 2012年）。'),
 ('世の中がわけの分からないことになるのはなぜですか？', 'うその話は本当の話より速く広く伝わること（Vosoughi ほか 2018年）、みんなで使う資源は使いすぎになりやすいこと、みんなが「自分が正しい」と感じやすいことなど、いくつものしくみが重なっています。使う人たちが自分たちでルールをつくると、資源がうまく守られやすいこともわかっています（オストロム）。'),
 ('人はなぜ生きたいと思うのですか？', '生きのびる性質が受けつがれてきたことに加え、人とのつながりや、生きる意味を感じる心が支えていると考えられています。132か国の調査では、平均で約91%の人が人生に大切な目的や意味があると答えました。つらいときは、いのちの電話などに相談できます。'),
 ('人はなぜ子孫を残すのですか？', '進化の考え方では、子孫を残しやすい性質が世代を重ねて広がるため、生き物には子孫を残そうとするしくみが受けつがれています。人の場合は、お金や年齢、仕事、相手の有無など、一人ひとりの事情も大きくかかわっています。'),
]
LD = json.dumps([
 {"@context": "https://schema.org", "@type": "WebPage", "name": "人間ってどんな生き物？", "url": "https://hatyu21-png.github.io/ningen.html", "inLanguage": "ja",
  "description": "人が自分を賢いと思ってしまうしくみ、動物の賢さと意識、知った気になるしくみ、人が愚かに見える判断をしてしまうしくみ（近道の判断・目先の優先・集団浅慮）、人が愚かではないしくみ、動物を見下すしくみ、世の中がわけの分からないことになるしくみ、人類と地球のかかわりについての見方、子孫を残す理由、生きたいと思うしくみを、研究と公的機関の出典つきで紹介するページ。",
  "isPartOf": {"@type": "WebSite", "name": "はじめて福業ナビ", "url": "https://hatyu21-png.github.io/"}, "dateModified": "2026-12-17",
  "citation": [u for u, _ in S.values()]},
 {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": t}} for q, t in FAQ]},
], ensure_ascii=False)
FAQ_HTML = sec('faq', 'よくある質問', '<p class="point">よく聞かれることを、短くまとめました。</p>' + ''.join(f'<h3>{q}</h3><p>{t}</p>' for q, t in FAQ))

page = f'''<!DOCTYPE html>
<html lang="ja">
<head>
{GA}<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>人間ってどんな生き物？ 自分を賢いと思うわけ、知った気になるわけ、愚かに見える判断のしくみ｜はじめて福業ナビ</title>
<meta name="description" content="人が自分をいちばん賢いと思ってしまうしくみ、知った気になるしくみ、愚かに見える判断をしてしまうしくみ、人類と地球のかかわり、子孫を残す理由を、研究と公的機関の出典つきで紹介します。">
<meta name="robots" content="index,follow">
<link rel="canonical" href="https://hatyu21-png.github.io/ningen.html">
<meta property="og:type" content="article">
<meta property="og:locale" content="ja_JP">
<meta property="og:site_name" content="はじめて福業ナビ">
<meta property="og:title" content="人間ってどんな生き物？">
<meta property="og:url" content="https://hatyu21-png.github.io/ningen.html">
<meta property="og:description" content="自分を高く見るくせ、知った気になるくせ、まちがえやすい近道を、出典つきで。">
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
<div class="title-row">{ART}<h1>人間ってどんな生き物？</h1></div>
<p class="lede">人が自分を賢いと思ってしまうわけ、動物を見下すわけ、知った気になるわけ、愚かに見える判断と愚かではない力、世の中がわけの分からないことになるわけを、研究の出典つきで紹介します。人類と地球、子孫を残すこと、生きたいと思う気持ちについても、いくつもの見方を並べます。</p>
<p class="meta">最終確認 {CHECKED} ・ 研究論文と、研究機関や公的機関の公式ページをもとにしています</p>
</div></header>
<nav aria-label="ページ内の目次"><div class="in"><a href="./">トップへ</a><a href="furimawasarenai.html">振り回されないしくみ</a><a href="kangae.html">運営者の考え</a></div></nav>
<main>
{''.join(SECS)}{FAQ_HTML}</main>
<footer class="band"><div class="wrap"><p class="meta" style="margin:0"><a href="./">はじめて福業ナビ</a> ・ {CHECKED}更新</p></div></footer>
</body>
</html>
'''
open(os.path.join(site, 'ningen.html'), 'w', encoding='utf-8').write(page)
print('built ningen.html')
import runpy as _rp
_rp.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'simple.py'))['apply'](os.path.join(site, 'ningen.html'))
