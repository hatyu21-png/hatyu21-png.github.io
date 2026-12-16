#!/usr/bin/env python3
"""Build yokkyu.html (人の欲求のまとめ). Desires most people share, each with its source and a short business hint.
Usage: python3 -I data/build_yokkyu.py SITE_DIR
Every figure comes from a named source that was read. Theories that are disputed say so.
No ads, no product or service recommendations. The site author's view is in a separate box, labelled as one person's view.
"""
import sys, re, os, json
site = sys.argv[1]
idx = open(os.path.join(site, 'index.html'), encoding='utf-8').read()
style = re.search(r'<style>([\s\S]*?)</style>', idx).group(1)
sprite = re.search(r'<svg width="0" height="0"[\s\S]*?</svg>', idx).group(0)
GA = re.search(r'<!-- Google tag \(gtag\.js\) -->[\s\S]*?</script>\s*<script>[\s\S]*?</script>\n', idx)
GA = GA.group(0) if GA else ''
CHECKED = '2026年12月13日'
def a(u, t): return f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'

S = {
 'seron': ('https://survey.gov-online.go.jp/living/202509/r07/r07-life/', '内閣府「国民生活に関する世論調査」（令和7年8月調査、18歳以上5,000人、有効回答2,938人）'),
 'kodoku': ('https://www.cao.go.jp/kodoku_koritsu/torikumi/zenkokuchousa/r6/pdf/tyosakekka_point.pdf', '内閣府「孤独・孤立の実態把握に関する全国調査（令和6年）」結果のポイント（16歳以上2万人、有効回答10,876人）'),
 'anzen': ('https://www.mhlw.go.jp/toukei/list/dl/r06-46-50_gaikyo.pdf', '厚生労働省「令和6年 労働安全衛生調査（実態調査）の概況」（2025年8月7日公表）'),
 'free': ('https://www.cas.go.jp/jp/seisaku/atarashii_sihonsyugi/freelance/dai1/siryou7.pdf', '内閣官房「フリーランス実態調査結果」（令和2年5月）'),
 'maslow': ('https://www.yorku.ca/pclassic/Maslow/motivation.htm', 'A. H. Maslow「A Theory of Human Motivation」Psychological Review（1943年）'),
 'tay': ('https://news.illinois.edu/researchers-look-for-ingredients-of-happiness-around-the-world/', 'イリノイ大学ニュース：Tay & Diener（2011年）「Needs and Subjective Well-Being Around the World」の紹介'),
 'kenrick': ('https://news.asu.edu/content/maslows-pyramid-gets-much-needed-renovation', 'アリゾナ州立大学ニュース：Kenrick ほか（2010年）「ピラミッドの作り直し」の紹介'),
 'sdt': ('https://pubmed.ncbi.nlm.nih.gov/11392867/', 'Ryan & Deci（2000年）自己決定理論の論文（American Psychologist）'),
 'apa': ('https://apa.org/research-practice/conduct-research/self-determination-theory', 'アメリカ心理学会（APA）自己決定理論の解説（2025年3月2日）'),
 'okane': ('https://pmc.ncbi.nlm.nih.gov/articles/PMC10068796/', 'Buttrick & Oishi（2023年）収入と幸せの研究の解説（PNAS）'),
 'lottery': ('https://www.cmu.edu/homepage/health/2008/summer/a-losing-game.shtml', 'カーネギーメロン大学：Haisley・Mostafa・Loewenstein（2008年）宝くじを買う理由の研究の紹介'),
 'cash': ('https://www.repository.cam.ac.uk/handle/1810/255023', 'Ruberton・Gladstone・Lyubomirsky（2016年）手元のお金と生活の満足度の研究（Emotion、ケンブリッジ大学の公開ページ）'),
 'time': ('https://pmc.ncbi.nlm.nih.gov/articles/PMC5559044', 'Whillans ほか（2017年）「Buying time promotes happiness」（PNAS）'),
 'status': ('https://pubmed.ncbi.nlm.nih.gov/25774679/', 'Anderson・Hildreth・Howland（2015年）「地位を求める気持ちは人の基本的な動機か」（Psychological Bulletin）'),
 'doubt': ('https://news.osu.edu/chronic-self-doubters-tend-to-be-more-materialistic-study-shows/', 'オハイオ州立大学ニュース：Chang & Arkin（2002年、Psychology & Marketing）自信のなさと物を求める気持ちの研究の紹介'),
 'kasser': ('https://pure.ewha.ac.kr/en/publications/a-dark-side-of-the-american-dream-correlates-of-financial-success/', 'Kasser & Ryan（1993年）「A Dark Side of the American Dream」（Journal of Personality and Social Psychology）'),
 'job': ('https://www.library.hbs.edu/working-knowledge/clay-christensens-milkshake-marketing', 'ハーバード・ビジネス・スクール「Clay Christensen\'s Milkshake Marketing」（2011年2月14日）'),
}
def src(*keys): return '<p class="src">出典：' + '、'.join(a(*S[k]) for k in keys) + '</p>'

style += '''
/* YOKKYU: */
.hint{margin:10px 0 12px;padding:10px 12px;border-left:4px solid var(--slate);background:var(--panel)}
.hint b{display:block;margin-bottom:4px}
.src{font-size:15px;margin:6px 0 14px}
.kangae-note{border:3px solid var(--ink);background:#fff8e1;padding:12px 14px;margin:12px 0}
.title-row{display:flex;align-items:center;gap:16px}
.title-row h1{margin:0}
.title-art{flex:none;width:72px;height:72px}
@media(max-width:600px){.title-row{gap:12px}.title-art{width:52px;height:52px}}
'''
_K = 'stroke="var(--ink)" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round"'
ART = (f'<svg class="title-art" viewBox="0 0 64 64" aria-hidden="true" focusable="false"><circle cx="32" cy="32" r="31" fill="var(--sunsoft)"/>'
       f'<path d="M32 47 L17 32 A8 8 0 0 1 32 21 A8 8 0 0 1 47 32 Z" fill="var(--sun)" {_K}/>'
       f'<path d="M24 29 A3 3 0 0 1 28 26" fill="none" stroke="#fff" stroke-width="2.5" stroke-linecap="round"/></svg>')

def sec(sid, title, body):
    return f'<section class="band sec" id="{sid}"><div class="wrap">\n<h2>{title}</h2>\n{body}\n</div></section>\n'
def hint(t): return f'<div class="hint"><b>商売のヒント（どんな困りごとにつながるか）</b>{t}</div>'

SECS = [
 sec('ichigen', 'ひとことで：人がみんな持っている欲求', '<p class="point">人の欲求は、昔から心理学で調べられてきました。大きく分けると、次のようなものがあります。</p>'
  '<ul><li><b>安心して暮らしたい</b>：生活が安定してほしい。</li><li><b>自分で決めたい</b>：時間や働き方を、人に決められたくない。</li>'
  '<li><b>人とつながりたい</b>：でも、しがらみは少なくしたい。</li><li><b>できるようになりたい</b>：うまくやれている手ごたえがほしい。</li>'
  '<li><b>認められたい</b>：ちゃんと見てもらいたい。</li><li><b>ゆっくりしたい</b>：心の豊かさや、休む時間がほしい。</li></ul>'
  '<p>商売は、だれかの欲求や困りごとを満たして、その代わりにお金を受け取るものです。下の題目を押すと、それぞれの欲求について、調べた数字と出典、それに「どんな困りごとにつながるか」という商売のヒントが開きます。</p>'
  '<p>ヒントは考えるきっかけです。特定の商品やサービスをすすめるものではなく、収入を約束するものでもありません。</p>'),
 sec('anshin', '安心して暮らしたい（安全・安定）', '<p class="point">日本では、ふだんの生活に悩みや不安を感じている人が78.1%います。いちばん多いのは老後のことです。</p>'
  '<ul><li>悩みや不安の中身（いくつでも）：<b>老後の生活設計</b> 63.9%、<b>自分の健康</b> 62.7%、<b>今後の収入や資産の見通し</b> 60.5%。</li>'
  '<li>理想の仕事として一番多かったのは「<b>収入が安定している仕事</b>」で61.8%でした。</li></ul>'
  '<p>心理学者のマズローも、1943年の論文で、体の欲求の次に「安全の欲求」を挙げています。</p>'
  + hint('老後、健康、収入の見通し。この3つの不安を、正しい情報と公的な相談先で小さくする手伝いは、多くの人の困りごとにつながります。逆に、不安をあおって高いものを売るやり方は、このサイトが<a href="nagare.html#shikumi">「多くの人がもうからない仕組みと、心のくせ」</a>で注意している側です。')
  + src('seron', 'maslow')),
 sec('jiyu', '自分で決めたい（自由・しばられない）', '<p class="point">「人に決められず、自分で選んでいる」と感じられることは、心理学で人の基本的な欲求のひとつとされています。</p>'
  '<p>自己決定理論という考え方では、人には「自律（自分で決めたい）」「有能感（できるようになりたい）」「関係性（人とつながりたい）」の3つの欲求があり、満たされるとやる気と心の健康が高まり、さまたげられると下がるとしています。</p>'
  '<ul><li>フリーランスを選んだ理由は、「<b>自分の仕事のスタイルで働きたい</b>」が約6割、「<b>働く時間や場所を自由にしたい</b>」が約4割でした。</li>'
  '<li>一方で、働くうえでの壁は「<b>収入が少ない・安定しない</b>」が約6割でした。自由と安定は、両方ほしいけれどぶつかりやすい欲求です。</li></ul>'
  + hint('時間や場所にしばられない働き方を、収入の安定とセットで考える手伝い。自由になりたい人ほど、安定のつくり方で困っています。')
  + src('sdt', 'apa', 'free')),
 sec('tsunagari', '人とつながりたい、でもしがらみは減らしたい', '<p class="point">人とのつながりは基本的な欲求ですが、人間関係は大きなストレスのもとにもなります。</p>'
  '<ul><li>孤独を感じることが「しばしば・常にある」人は4.3%、「時々ある」が15.4%、「たまにある」が19.6%でした。「しばしば・常にある」は20代が7.4%で最も高い結果でした。</li>'
  '<li>仕事で強い不安やストレスを感じる事がらがある働く人は68.3%。その中身で多いのは「仕事の量」43.2%、「仕事の失敗、責任の発生等」36.2%、「仕事の質」26.4%、「対人関係（セクハラ・パワハラを含む）」26.1%でした。</li></ul>'
  '<p>マズローは「愛と所属の欲求」、自己決定理論は「関係性」と呼んでいます。</p>'
  + hint('気の合う人とだけ、ほどよい距離でつながれる場や仕組み。ひとりの時間は守りつつ、さびしくならない工夫は、つながりとしがらみの両方の困りごとに届きます。しがらみが生まれる心のしくみは<a href="shigarami.html">「人間関係のしがらみの心理学」</a>にまとめています。')
  + src('kodoku', 'anzen', 'maslow', 'sdt')),
 sec('dekiru', 'できるようになりたい（成長・手ごたえ）', '<p class="point">「うまくやれている」と感じられることも、人の基本的な欲求とされています。</p>'
  '<p>自己決定理論では「有能感」と呼び、アメリカ心理学会は「その活動でうまくやれると感じられること」と説明しています。123か国の調査を分析した研究（Tay & Diener、2011年）でも、「熟達（上達すること）」は幸せと関係する欲求のひとつに入っていました。</p>'
  '<p>日本の世論調査では、理想の仕事に「自分にとって楽しい仕事」を挙げた人が52.0%いました。</p>'
  + hint('小さな「できた」を積み重ねられる学びや道具。むずかしすぎず、上達が目に見えると、続けやすくなります。')
  + src('apa', 'tay', 'seron')),
 sec('mitomete', '認められたい（尊重・承認）', '<p class="point">人に認められたい、大切に扱われたいという気持ちも、多くの国で幸せと関係していました。</p>'
  '<p>マズローは「承認の欲求」として、自分を高く評価したい、人から認められたいという欲求を挙げています。123か国の研究でも「尊重」が幸せと関係する欲求に入っていました。</p>'
  '<p>日本でこの気持ちを直接数えた公的な数字は、このページでは見つけられませんでした。</p>'
  + hint('がんばりや得意なことが、ちゃんと見えて伝わる仕組み。評価されずに困っている人は、職場にも家庭にもいます。')
  + src('maslow', 'tay')),
 sec('yukkuri', 'ゆっくりしたい（心の豊かさ・休む時間）', '<p class="point">これからは「心の豊かさ」を大事にしたい人が52.2%で、「物の豊かさ」の46.6%を上回りました。</p>'
  '<ul><li>充実感を感じる時（いくつでも）は、「<b>ゆったりと休養している時</b>」57.9%、「<b>趣味やスポーツに熱中している時</b>」49.3%、「<b>家族団らんの時</b>」48.1%の順でした。</li>'
  '<li>ただ、「収入をもっと増やしたい」が53.8%で、「自由な時間をもっと増やしたい」の42.4%より多くなっています。休みたい気持ちと、お金の不安の両方があります。</li></ul>'
  + hint('休む時間をつくる手伝い。家事や手続きの手間を減らすことは、心の豊かさと時間の両方の欲求につながります。')
  + src('seron')),
 sec('okane', 'お金は道具：本当にほしいのは何か', '<p class="point">お金そのものより、お金で手に入る「安心」「自由」「時間」をほしがっている人が多いと考えられます。</p>'
  '<ul><li>何のために働くかでは「お金を得るために働く」が63.5%で最も多く、「生きがいをみつけるために」は13.1%、「社会の一員として、務めを果たすために」は10.7%でした。</li>'
  '<li>アメリカの研究では、多くの人は収入が増えるほど幸せを感じやすい一方、いちばんつらい気持ちでいる人たちは、ある収入から先はお金が増えてもつらさが減らないという結果でした（日本の調査ではありません）。</li></ul>'
  + hint('「もっとお金を」と言う人に、そのお金で何を手に入れたいのかを聞くと、本当の困りごとが見えてきます。安心がほしいのか、自由がほしいのか、時間がほしいのかで、役に立てることは変わります。')
  + src('seron', 'okane')),
 sec('nekko', '「お金持ちになりたい」の根っこ（研究から）', '<p class="point">研究を見ると、お金持ちになりたい気持ちの下には、安心したい、自由な時間がほしい、認められたい、自信を持ちたい、という気持ちがあると考えられます。</p>'
  '<ul><li><b>安心したい</b>：イギリスの銀行の利用者585人を調べた研究（2016年）では、すぐに使える預金が多い人ほど、お金の面で安心だと感じ、生活の満足度も高い結果でした。投資や借金、使ったお金の多さを考えに入れても、この関係は残りました。研究者は、収入を増やすことだけでなく、すぐ使えるお金を持てるようにすることも大切だと述べています。</li>'
  '<li><b>自由な時間がほしい</b>：アメリカ、カナダ、デンマーク、オランダの6,271人を調べた研究（2017年）では、いやな家事などを人に頼んで時間を買う人ほど、生活の満足度が高い結果でした。働く大人60人の実験では、物を買うより時間を節約する買い物をした日のほうが、気分がよく、時間に追われる感じも少なくなりました。</li>'
  '<li><b>認められたい</b>：たくさんの研究をまとめた論文（2015年）は、人から尊敬され、一目置かれたいという気持ちは、文化や性別、年齢をこえて見られる基本的な動機だと結論づけています。この論文では、地位はお金の成功とは別のものとして扱われています。お金は、尊敬の代わりとして求められやすいのかもしれません（ここはこのサイトの考えです）。</li>'
  '<li><b>自信を持ちたい</b>：アメリカの大学生を調べた研究（2002年、416人と95人）では、自分に自信が持てない人ほど、持ち物で成功を示そうとする傾向がありました。研究者は、物を求めることは不安への対処の方法になっているが、長く続けると疲れてしまう、と述べています。</li></ul>'
  '<p><b>気をつけたいこと</b>：お金の成功を、自分を受け入れることや人とのつながりなど、ほかの目標より大事にしている人ほど、心の健康や暮らしへの適応が低い傾向があるという研究があります（1993年）。これは関係を見た研究で、どちらが原因かまでは分かりません。</p>'
  '<p>収入と幸せの関係は、上の<a href="#okane">「お金は道具」</a>に、「億万長者」の夢に人が引かれるわけについての運営者の考えは、下の<a href="#iken">「運営者の考え」</a>にあります。成功した人が何をしてきたかと、うまくいかなかった人の実情は<a href="seikou.html">「成功した人と、うまくいかなかった人」</a>にまとめています。</p>'
  + hint('お金そのものより、その下にある気持ちに目を向けると、役に立てることが見えてきます。すぐ使えるお金を少しずつ持てるようにする手伝い、時間を生む手伝い、がんばりがきちんと認められる仕組み。どれも「一気にお金持ち」をうたわずに届けられます。')
  + src('cash', 'time', 'status', 'doubt', 'kasser')),
 sec('riron', '有名な理論と、その注意点', '<p class="point">「マズローの欲求5段階」は有名ですが、そのとおりに段を上ると決まったわけではありません。</p>'
  '<ul><li><b>マズロー（1943年）</b>：体、安全、愛と所属、承認、自己実現の5つ。ただし本人が論文の中で「この順番は、思われているほど固いものではない」と書き、多くの人はどの欲求も一部は満たされ、一部は満たされていないと述べています。</li>'
  '<li><b>研究で確かめると</b>：123か国の調査を分析した研究では、さまざまな欲求が幸せと関係していた一方、満たす順番はあまり関係しませんでした。基本的な生活が満たされていなくても、人とのつながりや自分らしさを感じることはできる、という結果です（Tay & Diener、2011年）。</li>'
  '<li><b>作り直す案</b>：進化の考え方からピラミッドを作り直した研究者たちは、元のピラミッドは研究で必ずしも支えられてこなかったと述べ、自己実現をはずし、パートナー探しや子育てを入れました。この案にも、ほかの研究者から異論が出ています（Kenrick ほか、2010年）。</li>'
  '<li><b>自己決定理論（2000年〜）</b>：自律、有能感、関係性の3つ。多くの研究で使われている考え方です。</li></ul>'
  '<p>どの理論も、人の欲求を考えるための地図です。正解の一覧ではありません。</p>'
  + src('maslow', 'tay', 'kenrick', 'sdt', 'apa')),
 sec('hint', '欲求を商売のヒントにするには', '<p class="point">人は商品そのものではなく、「片づけたい用事」のために商品を選んでいる、という考え方があります。</p>'
  '<p>ハーバード・ビジネス・スクールのクリステンセン教授は、朝にミルクシェイクを買う人の多くが、車での長くたいくつな通勤を楽しくし、昼までおなかをもたせるために買っていたことを見つけました。人は、その用事を片づけるために商品を「やとう」、という考え方です。</p>'
  '<ol><li><b>自分の欲求から始める</b>：自分が本気でほしいものは、ほかの人もほしいことが多い。</li>'
  '<li><b>同じ困りごとの声を探す</b>：このサイトの<a href="komarigoto.html">「困り事レポート」</a>や<a href="ideas.html">「アプリのアイデア」</a>に、集めた声があります。</li>'
  '<li><b>何を片づけたいのかを考える</b>：その人は、何の用事のために、お金や時間を使おうとしているのか。</li></ol>'
  '<p>例として、犬や猫を家族と感じる人の気持ちと困りごとを<a href="pet.html">「ペットは家族」</a>にまとめています。</p>'
  '<p>欲求を満たすことと、欲求の弱さにつけこむことは別です。「今だけ」「残りわずか」のように心のくせを使う売り方は、<a href="nagare.html#shikumi">「多くの人がもうからない仕組みと、心のくせ」</a>や<a href="katayori.html">「情報のかたより」</a>にまとめています。</p>'
  + src('job')),
 sec('iken', '運営者の考え（ひとりの意見）', '<div class="kangae-note"><b>ここからは、運営者ひとりの考えです</b><br>上の数字とはちがい、確かめた事実ではありません。</div>'
  '<p>お金は、結局は道具だと思います。お金がほしい理由をつきつめると、生活を安定させたい、会社にしばられる働き方から抜け出したい、自由に生きたい、人間関係のしがらみから自由になりたい、というところに行き着きます。</p>'
  '<p>今は自分の欲から出発しています。でも、この欲は自分だけのものではなく、みんなが持っているものだと思います。だから、みんなが持っている欲求をこのサイトに集めて、人の困りごとを解決するひとりの商売のヒントを、まず見つけ出したいと思っています。</p>'
  '<p>「億万長者になりたい」という夢に人が引きつけられるのも、根っこは同じだと思います。生活を安定させたいという気持ちは、ほぼ全員が持っています。億万長者という言葉は、その「安定したい」を一気にかなえてくれそうに見えるから、人を引きつけるのではないでしょうか。</p>'
  '<div class="hint"><b>確かめた事実（アメリカの研究）</b>バスターミナルで集めた人たちに、自分の収入を答えてもらう実験がありました。自分が「収入の少ないほうだ」と感じるように質問を工夫したグループは、そうでないグループより、宝くじを2倍近く買いました（平均1.27枚と0.67枚）。研究者は、収入の少ない人の中には、宝くじを暮らしを良くするいちばんの機会と見る人がいて、買うことでかえって苦しくなることがあると述べています。</div>'
  + src('lottery') +
  '<p>一気に安定を手に入れようとすると、そこにつけこむ話に引き寄せられやすくなります。だからこのサイトは、増やす話より先に、<a href="annai.html#mamoru">お金を守る知識</a>に目を向けます。</p>'
  '<p>ほかの考えは<a href="kangae.html">「運営者の考え」</a>のページにまとめています。</p>'),
 sec('shutten', '出典', '<p class="point">このページの数字と説明は、次のページを読んで書きました（' + CHECKED + '確認）。</p><ul>' + ''.join(f'<li>{a(u, t)}</li>' for u, t in S.values()) + '</ul>'
  '<p>マズローの論文にある満たされている割合の数字は、本人が「説明のための仮の数字」と書いているので、このページでは使っていません。</p>'),
]

FAQ = [
 ('人がみんな持っている欲求には何がありますか？', '心理学では、安心して暮らしたい、自分で決めたい、人とつながりたい、できるようになりたい、認められたい、などが挙げられています。自己決定理論は、自律・有能感・関係性の3つを人の基本的な欲求としています。'),
 ('マズローの欲求5段階は正しいのですか？', '欲求の種類はおおむね支持されていますが、順番どおりに満たされるとは限りません。123か国の調査を分析した研究では、満たす順番はあまり関係しませんでした（Tay & Diener、2011年）。マズロー本人も、順番は固いものではないと書いています。'),
 ('日本の人はどんなことに不安を感じていますか？', '内閣府の令和7年の世論調査では、悩みや不安を感じている人が78.1%で、中身は老後の生活設計63.9%、自分の健康62.7%、今後の収入や資産の見通し60.5%の順でした。'),
 ('お金持ちになりたい気持ちの根っこには何がありますか？', '研究からは、安心したい（すぐ使えるお金が多い人ほど生活の満足度が高い、2016年）、自由な時間がほしい（時間を買う人ほど満足度が高い、2017年）、人から尊敬されたい（2015年）、自信を持ちたい（2002年）といった気持ちが見えてきます。お金の成功をほかの目標より大事にする人ほど心の健康が低い傾向も報告されています（1993年）。'),
 ('欲求を商売に生かすにはどうしますか？', '人は「片づけたい用事」のために商品を選ぶ、という考え方があります。自分や身近な人の欲求から始め、同じ困りごとの声を探し、その人が何を片づけたいのかを考えるのがひとつの方法です。'),
]
LD = json.dumps([
 {"@context": "https://schema.org", "@type": "WebPage", "name": "人の欲求のまとめ", "url": "https://hatyu21-png.github.io/yokkyu.html", "inLanguage": "ja",
  "description": "人がみんな持っている欲求を、心理学の理論と日本の公的な調査から出典つきでまとめ、どんな困りごとにつながるかを商売のヒントとして書いたページ。",
  "isPartOf": {"@type": "WebSite", "name": "はじめて福業ナビ", "url": "https://hatyu21-png.github.io/"}, "dateModified": "2026-12-13",
  "citation": [u for u, _ in S.values()]},
 {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": t}} for q, t in FAQ]},
], ensure_ascii=False)
FAQ_HTML = sec('faq', 'よくある質問', '<p class="point">よく聞かれることを、短くまとめました。</p>' + ''.join(f'<h3>{q}</h3><p>{t}</p>' for q, t in FAQ))

page = f'''<!DOCTYPE html>
<html lang="ja">
<head>
{GA}<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>人の欲求のまとめ｜はじめて福業ナビ</title>
<meta name="description" content="安心したい、自分で決めたい、人とつながりたい。人がみんな持っている欲求を、心理学の理論と日本の公的な調査から出典つきでまとめ、どんな困りごとにつながるかを商売のヒントとして書きました。">
<meta name="robots" content="index,follow">
<link rel="canonical" href="https://hatyu21-png.github.io/yokkyu.html">
<meta property="og:type" content="article">
<meta property="og:locale" content="ja_JP">
<meta property="og:site_name" content="はじめて福業ナビ">
<meta property="og:title" content="人の欲求のまとめ">
<meta property="og:url" content="https://hatyu21-png.github.io/yokkyu.html">
<meta property="og:description" content="人がみんな持っている欲求を、出典つきで。どんな困りごとにつながるかのヒントも。">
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
<div class="title-row">{ART}<h1>人の欲求のまとめ</h1></div>
<p class="lede">人がみんな持っている欲求を、心理学の理論と日本の公的な調査から集めました。それぞれに、どんな困りごとにつながるかという商売のヒントをつけています。</p>
<p class="meta">最終確認 {CHECKED} ・ 数字はすべて出典つき</p>
</div></header>
<nav aria-label="ページ内の目次"><div class="in"><a href="./">トップへ</a><a href="ideas.html">アプリのアイデア</a><a href="kangae.html">運営者の考え</a></div></nav>
<main>
{''.join(SECS)}{FAQ_HTML}</main>
<footer class="band"><div class="wrap"><p class="meta" style="margin:0"><a href="./">はじめて福業ナビ</a> ・ {CHECKED}更新</p></div></footer>
</body>
</html>
'''
open(os.path.join(site, 'yokkyu.html'), 'w', encoding='utf-8').write(page)
print('built yokkyu.html')
import runpy as _rp
_rp.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'simple.py'))['apply'](os.path.join(site, 'yokkyu.html'))
