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
 entry(7, 'トレードの罠にはまるわけと、抜け出し方（AIと話して整理したこと）', [
   'AIと話しながら、自分の考えを整理したまとめです。はじめに「嫉妬の仕組み」という大きな問いを投げかけたところから、問題の根っこは感情そのものより、その下にある不安や足りなさの感覚にあると気づきました。自分のモヤモヤを言葉にすることが大切だと思っています。',
   '<b>取り返そうとする罠</b>：負けが続くと、負けた金額にとらわれて「取り返さないと」とあせります。でも、相場は過去に負けた分を考えてはくれません。過去の損は切り離して、今ある資産から考え直すことが必要だと思います。形を変えて取り返そうとしても、こだわる先が変わるだけで、同じ輪に戻ってしまいます。',
   '<b>仕組みの罠</b>：取引のたびに手数料やスプレッドがかかるので、続けるほど少しずつ減っていく作りだと思います。負けたお金はもう相場のどこにも残っていないので、「取り返す」という考え方そのものに無理がある、と私は考えています。一回の負担は小さくても、回数を重ねれば大きくなります。勝ちたい一心で一回の額を上げると、資金はなくなりやすくなります。',
   '<b>頭のくせ</b>：仕組みを分かっていても、人の頭のくせが判断をずらします。失う痛みを強く感じるので、利益は早く確定し、損は放っておいてしまう。勝った瞬間より、取引に入る前のドキドキに引かれて、意味のない取引をくり返す。悔しさから一回の額を上げる。失敗している自分を認めたくなくて「必要な経費だ」と思いこみ、やめるという選択肢が消えていく。私はそう感じています。',
   '<b>業界の仕組み</b>：利用者が勝っても負けても、取引の回数が会社の収入になる仕組みがあると思います。時間とお金のある退職した人ほど、一日中動く相場に引きこまれやすいと感じています。',
   '<b>土俵を降りるのが、いちばんの勝ち</b>：損は過去のものとして切り離す。結果の金額ではなく、決めたことを守れたかで自分を評価する。「自分が勝つ」という力を、相場ではなく、手の届くものづくりや仕事に向ける。私は、この取引はお金を増やすものではなく、人の頭のくせと手数料からお金が集まる、カジノのような場所だと考えています。この仕組みに気づけば、取り返そうとするあせりから離れて、自分の暮らしを自分で決める一歩を踏み出せると思います。つらいときは、ひとりで抱えずに6の相談先に話してください。'],
   'ここに書いた仕組みのいくつかは、出典つきで別のところにまとめています。<ul style="margin:4px 0 0;padding-left:1.3em"><li>業者が取引の相手になる相対取引と、手数料の仕組み：<a href="nagare.html#shikumi">お金の流れ</a>の5</li><li>売り買いが多いほど成績が下がる研究：<a href="nagare.html#shikumi">お金の流れ</a>の3</li><li>失う痛みを強く感じる心のくせ、損を持ち続ける傾向、一回の額を上げると資金がなくなりやすい計算、都合のよい考え方への書きかえ、結果が分からない場面ほど高まる脳の反応の実験：<a href="nagare.html#shikumi">お金の流れ</a>の8</li><li>回数を重ねると減っていく様子：<a href="nagare.html#keisan">損の計算機</a></li><li>大きなお金が入ったときの守り方：<a href="annai.html#mamoru">お金を守る</a>の7</li></ul>'),
 entry(8, '何もしない時間も、大事だと思う', [
   'スマホがいつも手元にある今は、「何かをしていないといけない」という気持ちが働いて、ついスマホをさわり続けてしまうと思います。私はこれを、ドーパミンを求める気持ちが動かしているのだと考えています。',
   'でも、人は本当は、何もしなくてもいいはずです。散歩をしてもいいし、家でぼーっとして、何も考えない時間があってもいい。頭の中では「何かしろ」という気持ちがわいてきますが、ただ歩いていても、休んでいてもかまいません。',
   '物を買う、遊びに行く、アニメを見る。そういう欲求に、わざわざ全部こたえなくてもいいのに、「こたえないといけない」という気持ちが生まれてしまう。その仕組み自体が、どこかおかしいと私は思っています。世の中は、「何かしなければ」という気持ちに動かされているところがあり、何もしないことが正しいときもあると考えています。'],
   f'アメリカの大学の研究（2014年、科学誌サイエンス）では、ひとりで何もせず、考えるだけで過ごす時間を、多くの参加者は楽しめませんでした。何もしないよりはと、自分で弱い電気ショックを選ぶ人もいました。研究者は、人は何もしないより、何かをしているほうを好みやすいとしています。スマホへのお知らせで取引の回数が増えた実験は、<a href="nagare.html#shikumi">お金の流れ</a>の9にあります（出典つき）。<br>出典：{a("https://pubmed.ncbi.nlm.nih.gov/24994650/", "Wilson ほか「Just think: The challenges of the disengaged mind」Science 2014年")}'),
 entry(9, 'ペットと暮らす人の困りごとは、もっと知られていいと思う', [
   'ペットが年を取ると、世話や介護が必要になります。仕事の間、ペットがひとりで留守番する時間が長いことも気になります。',
   'ペットを預けるのも、簡単ではありません。旅行に行きたくても、安心して預けられる先が見つからない人は多いと感じています。',
   '私の夢は、ペットと一緒に出勤できる会社です。ペットがもっと暮らしやすい社会になってほしいと思っています。'],
   f'ペットホテルやペットシッターは、お金をもらって動物を預かる仕事として、営業を始める前に登録が必要です（環境省）。登録した業者は、店の入口から見やすい所に標識か登録証を掲げます。家に来るペットシッターなどは、見やすい所に識別章をつけます（名古屋市）。預け先を選ぶときは、これがあるかを確かめられます。<br>出典：{a("https://www.env.go.jp/nature/dobutsu/aigo/1_law/trader.html", "環境省「動物取扱業の適正化」")}、{a("https://www.city.nagoya.jp/kurashi/pet/1015199/1034043/1011611/1011613.html", "名古屋市「動物取扱業者が掲示する標識」")}'),
 entry(10, 'AIにお金を払っても、使わなくなる人が多いと思う', [
   'AIにお金を払って使い始めても、少し使っただけでやめてしまい、「お金がもったいなかった」と感じる人が多いと思います。',
   'その大きな理由は、AIに何を聞けばいいか分からないことだと考えています。聞き方が分かれば、AIはもっと役に立つはずです。'],
   '最初に聞く質問の例は、<a href="annai.html#kikikata">「AIに何を聞けばいいか分からないとき」</a>にまとめています。AIと話したあとに何をするかは、<a href="annai.html#ippo">「話しただけで終わらせない：今日の一歩」</a>にあります。'),
 entry(11, '年を取ってからの健康管理は、ひとりでは抱えきれないと思う', [
   '年を取ると、体の問題が出てきて、ふだんの健康管理でやることが増えていくと思います。',
   'それを全部ひとりでやるのは、なかなか難しいはずです。だから、日々の健康管理の工夫や困りごとを、みんなで分け合える場所にしたいと考えています。'],
   f'高齢の人やその家族は、市区町村が置いている「地域包括支援センター」で、健康づくりや医療、介護など、暮らし全体の相談ができます。介護の認定を受けていなくても使え、相談は無料です（埼玉県の案内）。自分の体や薬のことは、かかりつけの医師や薬剤師に相談してください。このページは、医療のアドバイスではありません。<br>出典：{a("https://www.pref.saitama.lg.jp/a0609/houkatsu.html", "埼玉県「地域包括支援センター」")}'),
 entry(12, '会社の人間関係でも、自分の得意なことで生きていくのがいいと思う', [
   '会社の人間関係でも、基本は、自分の得意なことを軸にして生きていくのが正しいと私は思っています。',
   '苦手なことで人に合わせ続けるより、自分の得意な分野で力を出すほうが、自分にもまわりにもいいと考えています。']),
 entry(13, 'AIでパソコンの仕事が減るぶん、人の手がいる衣食住の仕事が求められると思う', [
   'AIが、パソコンでする仕事の多くを手伝ってくれるようになると、パソコンの仕事の量は減っていくと私は思います。',
   'そのぶん、農業のような第一次産業や、介護、建設など、食べ物・住まい・暮らしにかかわる、人の手がいる仕事の需要が増えてくると考えています。',
   'これは私の見方です。下の「確かめた事実」には、この見方に合う数字と、合わない数字の両方を、出典つきで並べています。'],
   f'''<ul style="margin:4px 0 0;padding-left:1.3em">
<li><b>人手が足りない仕事</b>：2025年度の有効求人倍率（仕事を探す人1人あたりの求人の数。パートを含む）は、全体で1.10倍でした。建設・採掘の仕事は5.02倍、保安は6.41倍、サービスは2.73倍、輸送・機械運転は2.15倍です。建設・採掘は10年前の2015年度より2.07ポイント上がりました。細かく見ると、建物の骨組みをつくる工事は7.72倍、土木の作業は6.21倍です。一方、事務の仕事は1倍を下回っています（グラフから読める範囲）。出典：{a("https://www.jil.go.jp/kokunai/blt/backnumber/2026/07/toukei_01.html", "労働政策研究・研修機構「職業別にみた有効求人倍率」（厚生労働省「一般職業紹介状況」令和7年度分、2026年4月28日公表から）")}</li>
<li><b>農業</b>：ふだん主に農業をしている人は、2025年に103万6千人で、2020年の136万3千人、2005年の224万1千人から減っています。平均年齢は67.7歳で、65歳以上が69.6%、49歳以下は12.6%です。新しく農業を始めた人は2023年に4万3,460人（そのうち49歳以下は1万5,890人）でした。農業経営体の数は、5年で23.0%減りました。ただし、農林漁業の求人倍率は1倍前後で、10年前とほぼ変わらないか少し下がっています（上の「人手が足りない仕事」の出典のグラフ）。担い手は減って年を取っていますが、それが求人の数にはまだはっきり出ていません。出典：{a("https://www.maff.go.jp/j/wpaper/w_maff/r7/pdf/1-2-02.pdf", "農林水産省「食料・農業・農村白書」（2025年農林業センサスほか）")}、{a("https://www.maff.go.jp/j/press/tokei/census/251128.html", "農林水産省「2025年農林業センサス結果の概要（概数値）」2025年11月28日")}</li>
<li><b>介護</b>：介護職員は2022年度に215万人でした。必要な数は、2026年度に約240万人、2040年度に約272万人とされています。2040年度までに約57万人、1年あたり約3.2万人ずつ増やす必要があります。出典：{a("https://www.mhlw.go.jp/stf/newpage_41379.html", "厚生労働省「第9期介護保険事業計画に基づく介護職員の必要数」2024年7月12日")}</li>
<li><b>建設</b>：建設業で働く人は、1997年の685万人から、2025年は478万人に減りました。55歳以上が36.6%、29歳以下は11.9%です。働き始めるのをためらう理由で多いのは「体力が必要（きつい）」で58.4%でした。出典：{a("https://www5.cao.go.jp/keizai-shimon/kaigi/special/reform/wg6/2026/0422shiryou1-1.pdf", "国土交通省「インフラ整備を担う建設業の担い手確保・育成について」2026年4月22日")}</li>
<li><b>AIの影響</b>：国際労働機関（ILO）は、生成AIの影響をいちばん受けやすいのは事務の仕事だとしています。ただし、多くの仕事はなくなるのではなく、中身が変わるとも書いています。出典：{a("https://www.ilo.org/publications/generative-ai-and-jobs-refined-global-index-occupational-exposure", "ILO Working Paper 140（2025年5月20日）")}、{a("https://www.ilo.org/publications/generative-ai-and-jobs-2025-update", "ILO「Generative AI and jobs: A 2025 update」2025年5月20日")}</li>
<li><b>見方に合わない数字</b>：民間の研究所と大学の推計では、2035年に1日あたり1,775万時間（働き手384万人ぶん）が足りなくなり、職種別でいちばん足りなくなるのは事務の仕事（1日365万時間）だとしています。AIで事務の仕事が減るのか、それとも人が足りなくなるのかは、まだ見方が分かれています。出典：{a("https://rc.persol-group.co.jp/assets/files/202410170001.pdf", "パーソル総合研究所・中央大学「労働市場の未来推計2035」2024年10月17日")}</li>
<li><b>服の仕事</b>：衣（服をつくる、直す、洗うなど）の仕事の需要をまとめた公的な数字は、今回は見つけられませんでした。</li>
</ul>
<p style="margin:8px 0 0">数字は、それぞれの出典を{CHECKED}に読んで確かめたものです。仕事を選ぶときは、住んでいる地域のハローワークなどで、今の求人を確かめてください。</p>'''),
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
