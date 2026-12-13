#!/usr/bin/env python3
"""Build pet.html (ペットは家族：飼い主の気持ちと困りごと). Owners who see dogs and cats as family: sourced facts and labelled business hints.
Usage: python3 -I data/build_pet.py SITE_DIR
Every figure comes from a named source that was read. Hints name areas of trouble or demand only; they are not promises. No veterinary advice.
No ads, no product or service recommendations. No personal names of private people, no personal info. The site author's opinions live on kangae.html only (linked).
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

PF = 'https://petfood.or.jp/pdf/data/2025/'
PFN = '一般社団法人ペットフード協会「令和7年（2025年）全国犬猫飼育実態調査」'
S = {
 'pf2': (PF + '2.pdf', PFN + '（まとめ、18ページ）'),
 'pf3': (PF + '3.pdf', PFN + '（39〜43ページ）'),
 'pf11': (PF + '11.pdf', PFN + '（107〜110ページ）'),
 'pf12': (PF + '12.pdf', PFN + '（112ページ）'),
 'pf14': (PF + '14.pdf', PFN + '（123・127・128ページ）'),
 'yano': ('https://www.yano.co.jp/press-release/show/press_id/4169', '矢野経済研究所 ペットビジネス市場の調査の発表（2026年9月1日）'),
 'food': ('https://www.maff.go.jp/j/chikusan/sinko/lin/l_siryo/attach/pdf/index-1606.pdf', 'ペットフード協会「2025年度ペットフード産業実態調査」（2026年9月、農林水産省の資料に掲載）'),
 'deloitte': ('https://www2.deloitte.com/content/dam/Deloitte/jp/Documents/financial-services/ins/jp-ins-pet-insurance-report.pdf', 'デロイト トーマツ「拡大を続けるペット保険市場の動向」（2023年9月）'),
 'saigai': ('https://www.env.go.jp/nature/dobutsu/aigo/2_data/pamph/h3002/2-sousetsu.pdf', '環境省「人とペットの災害対策ガイドライン」（総説）'),
 'oi': ('https://www.env.go.jp/nature/dobutsu/aigo/2_data/pamph/h2708a/pdf/08.pdf', '環境省「ペットと飼い主の老いのこと」（2015年8月）'),
 'chip': ('https://www.env.go.jp/nature/dobutsu/aigo/pickup/chip.html', '環境省「犬と猫のマイクロチップ情報登録」'),
 'loss': ('https://www.jstage.jst.go.jp/article/jve/21/1/21_16/_article/-char/ja', '木村祐哉（2017年）「ペットロスの疫学」獣医疫学雑誌 21巻1号'),
 'appa': ('https://americanpetproducts.org/news/the-american-pet-products-association-appa-releases-2025-state-of-the-industry-report', 'アメリカペット製品協会（APPA）2025年の業界報告の発表（2026年3月26日）'),
 'trader': ('https://www.env.go.jp/nature/dobutsu/aigo/1_law/trader.html', '環境省「動物取扱業の適正化」'),
}
def src(*keys): return '<p class="src">出典：' + '、'.join(a(*S[k]) for k in keys) + '</p>'

style += '''
/* PET: */
.hint{margin:10px 0 12px;padding:10px 12px;border-left:4px solid var(--slate);background:var(--panel)}
.hint b{display:block;margin-bottom:4px}
.src{font-size:15px;margin:6px 0 14px}
.title-row{display:flex;align-items:center;gap:16px}
.title-row h1{margin:0}
.title-art{flex:none;width:72px;height:72px}
@media(max-width:600px){.title-row{gap:12px}.title-art{width:52px;height:52px}}
'''
_K = 'stroke="var(--ink)" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round"'
ART = (f'<svg class="title-art" viewBox="0 0 64 64" aria-hidden="true" focusable="false"><circle cx="32" cy="32" r="31" fill="var(--sky1)"/>'
       f'<path d="M14 50 L14 30 L32 16 L50 30 L50 50 Z" fill="var(--paper)" {_K}/>'
       f'<path d="M20 50 C20 40 30 38 30 44 L30 50 Z" fill="var(--sun)" {_K}/><path d="M21 38 L22 33 L25 37" fill="var(--sun)" {_K}/>'
       f'<path d="M35 50 C35 42 45 41 45 46 L45 50 Z" fill="var(--sunsoft)" {_K}/><path d="M37 42 L37 37 L40 41 L43 37 L43 42" fill="var(--sunsoft)" {_K}/>'
       f'<path d="M32 30 C29 26 25 29 32 34 C39 29 35 26 32 30 Z" fill="var(--red)" stroke="var(--red)" stroke-width="1.5" stroke-linejoin="round"/></svg>')

def sec(sid, title, body):
    return f'<section class="band sec" id="{sid}"><div class="wrap">\n<h2>{title}</h2>\n{body}\n</div></section>\n'
def hint(t): return f'<div class="hint"><b>商売のヒント（もうかる約束ではありません）</b>{t}</div>'
NOTE = '（このページの見方で、調査で確かめたことではありません）'
DC = '（犬／猫）'

SECS = [
 sec('ichigen', 'ひとことで：ペットを「家族」と感じる人は多く、そこに困りごとも生まれる',
  '<p class="point">犬や猫を家族と感じる飼い主は多く、市場の調査会社も「ペットの家族化」をペットの市場が伸びる理由に挙げています（矢野経済研究所、2026年）。</p>'
  '<p>家族だからこそ、留守にするとき、年をとったとき、災害のとき、別れのときに、人と同じような困りごとが生まれます。困りごとがあるところには、助けを求める人がいます。</p>'
  '<p>なお、「ペットを家族だと思うか」をそのまま聞いた新しい公的な調査は、このページでは見つけられませんでした。いちばん近いのは、飼い主の4人に1人ほどが答えた「家族の絆が強まった」です（下の「家族としての良さ」）。</p>'
  '<p>下の題目を押すと、それぞれの数字と出典、それに「商売のヒント」が開きます。ヒントは困りごとや需要がありそうな分野を書いたもので、もうかる約束ではありません。ペットの病気や健康の判断は、かかりつけの獣医師に相談してください。</p>'
  + src('yano')),
 sec('kazu', '日本で飼われている犬と猫の数',
  '<p class="point">2025年、日本で飼われている犬は約682万頭、猫は約885万頭です（ペットフード協会の推計）。</p>'
  '<ul><li>犬を飼う世帯の割合は下がり続けていますが、1世帯で飼う頭数が増えたため、頭数の減少は止まりました。猫はほぼ横ばいです。</li>'
  '<li>5万人に聞くと、犬を飼っている人は9.7%、猫は9.3%、何も飼っていない人は75.4%でした。</li>'
  '<li>20〜30代のひとり暮らしでは、犬を飼い始めたきっかけに「交友関係を拡げるため」が多く、猫では「寂しさを解消したい」「愛情をかける対象が欲しい」が多く挙がっていました。</li></ul>'
  + hint('ひとり暮らしの若い人にとって、ペットはさびしさを減らし、人とつながるきっかけにもなっています。ひとり暮らしでも無理なく飼える手助けや、飼い主どうしがつながれる場には、需要があるかもしれません。' + NOTE)
  + src('pf2', 'pf3')),
 sec('yosa', '家族としての良さ（飼い主が感じていること）',
  '<p class="point">今飼っている人に、飼ってよかったことを聞くと、「毎日が楽しい」「心が穏やか」が上位でした。</p>'
  '<p>数字は犬を飼う人1,260人／猫を飼う人967人の答えです（いくつでも選べる質問）。</p>'
  '<ul><li><b>毎日の生活が楽しくなった</b>：40.3%／42.1%</li>'
  '<li><b>心穏やかに過ごせる日が増えた</b>：37.9%／40.1%</li>'
  '<li><b>気持ちが明るくなった</b>：33.8%／32.2%</li>'
  '<li><b>運動量が増えた</b>：31.7%／8.7%</li>'
  '<li><b>家族の絆が強まった</b>：25.6%／22.3%</li>'
  '<li><b>寂しさを感じることが減った</b>：24.0%／27.0%</li>'
  '<li><b>健康になった</b>：14.4%／8.6%</li>'
  '<li><b>特にない</b>：8.1%／12.0%</li></ul>'
  + hint('飼い主がほしいのは、ペットそのものより「楽しい毎日」「落ち着く時間」「家族のつながり」です。散歩や遊び、思い出の写真のように、ペットと過ごす時間を豊かにすることには、需要があるかもしれません。' + NOTE)
  + src('pf12')),
 sec('kaenai', '飼いたいのに飼えない理由',
  '<p class="point">犬や猫を飼いたいのに飼っていない人の理由は、住まい、お金、別れのつらさ、外出のしにくさが上位でした。</p>'
  '<p>犬を飼いたい人（692人）の答え：</p>'
  '<ul><li><b>お金がかかる</b>：27.0%</li><li><b>別れがつらい</b>：26.4%</li><li><b>集合住宅で禁止されている</b>：26.0%（いちばん大きな理由として選んだ人は22.4%で、最も多い）</li>'
  '<li><b>旅行など外出しづらい</b>：23.8%</li><li><b>十分に世話ができない</b>：20.2%</li><li><b>自分の年齢的に難しい</b>：14.5%</li></ul>'
  '<p>猫を飼いたい人（737人）では、「集合住宅で禁止」が31.3%（いちばん大きな理由は26.9%）、「お金がかかる」26.1%（2021年の16.7%から増えた）、「別れがつらい」22.4%、「旅行など外出しづらい」20.9%でした。</p>'
  '<p>年代でもちがいます。犬では、70代（143人）の46.2%が「自分の年齢的に難しい」、25.2%が「最後まで世話をする自信がない」と答えました。20代では「お金がかかる」が41.5%でした。</p>'
  '<p>飼いたい人が望む迎え方は、「無償で譲ってもらう」が犬で53.6%、猫で76.9%でした。</p>'
  + hint('「飼いたい気持ちはあるのに、できない」人が多くいます。ペットと住める住まい、留守中や旅行中の世話、年をとった人が無理なく動物と関われる形、譲りたい人と飼いたい人をつなぐしくみは、困りごとに直接こたえる分野です。' + NOTE)
  + src('pf14')),
 sec('koureki', '年をとるペットと、年をとる飼い主',
  '<p class="point">飼われている犬の53.9%（約368万頭）、猫の45.2%（約400万頭）が7歳以上です（2025年）。</p>'
  '<p>環境省は、子犬や子猫に介護が必要になる10〜15年後には、飼い主も同じだけ年をとると呼びかけています。そのうえで、次のことを挙げています。</p>'
  '<ul><li>寿命まで責任をもって飼えるかを、迎える前に考える。飼わないと決めることも、動物への愛情のひとつ。</li>'
  '<li>自分のけがや急な病気のときに、世話を頼める人を決めておく。</li>'
  '<li>ひとりで抱えず、家族や友人、獣医師、飼い主仲間に相談する。</li>'
  '<li>治療や介護にかかるお金を、ためておく。</li></ul>'
  '<p>ペットの介護や病気の判断は、このページでは扱いません。かかりつけの獣医師に相談してください。</p>'
  + hint('年をとったペットの世話の手伝い、飼い主が入院したときなどの預け先、飼い主が飼えなくなったときの引き継ぎは、これから困る人が増えそうな分野です。' + NOTE)
  + src('pf3', 'oi')),
 sec('saigai', '災害と、ペットとの避難',
  '<p class="point">ペットと一緒に逃げられる避難所を知っている飼い主は、2割に届きません。</p>'
  '<p>環境省のガイドラインは、言葉を次のように分けています。</p>'
  '<ul><li><b>同行避難</b>：ペットと一緒に、避難場所まで逃げること。</li>'
  '<li><b>同伴避難</b>：避難所で、ペットを飼っていられること。同じ部屋で過ごせるとは限りません。</li></ul>'
  '<p>同じガイドラインは、飼い主が自分で備えること（自助）が基本だとし、迷子札やマイクロチップ、フードなどの備え、避難所と道の確認、預け先の確保を挙げています。東日本大震災（2011年）や熊本地震（2016年）では、置き去りや迷子、避難所での受け入れなどが問題になりました。</p>'
  '<p>飼い主の調査（2025年）では、数字は犬／猫です。</p>'
  '<ul><li><b>一緒に避難できる最寄りの避難所を知っている</b>：17.9%／13.2%</li>'
  '<li><b>同行避難でも同伴避難とは限らないと知っている</b>：61.4%／61.9%</li>'
  '<li><b>災害のときに預けられる人がいる</b>：22.1%／17.9%</li>'
  '<li><b>一緒に泊まれるホテルを知っている</b>：17.6%／11.9%</li>'
  '<li><b>預け先を把握している（備えとして）</b>：9.3%／6.7%</li></ul>'
  + hint('避難所や預け先の情報を探しやすくすること、ペットと一緒に泊まれる場所、備えの準備を手伝うことには、まだすき間がありそうです。' + NOTE)
  + src('saigai', 'pf11')),
 sec('wakare', 'ペットとの別れ（ペットロス）',
  '<p class="point">ペットをなくした飼い主の約半数に、なくして2か月後と4か月後の時点で、心の不調が見られたという研究があります（木村、2017年）。</p>'
  '<p>「別れがつらい」は、飼いたいのに飼わない理由でも、犬で26.4%、猫で22.4%ありました（ペットフード協会、2025年）。</p>'
  '<p>つらさが続くときは、ひとりで抱えずに、まわりの人や相談窓口に話してください。</p>'
  + hint('別れのあとに気持ちを話せる場や、思い出を残す手伝いには、求める人がいます。心の不調そのものの手当ては、専門の人の役目です。' + NOTE)
  + src('loss', 'pf14')),
 sec('okane', 'お金と市場',
  '<p class="point">ペットの数はほぼ横ばいでも、ペットの市場は伸びています。1匹にかけるお金が増えているためだと説明されています。</p>'
  '<ul><li>ペットビジネスの市場（小売の金額）は、2025年度に1兆9,504億円で、前の年より2.1%増えました。2026年度は1兆9,835億円の見込みです。調査会社は、ペットの家族化と、1匹あたりにかけるお金の増加を理由に挙げ、良いフードや歯の手入れ、おむつ、保険や医療、レジャーのサービスが広がるとみています（矢野経済研究所、2026年9月）。</li>'
  '<li>ペットフードの出荷は、2025年度に金額が4,620億円で0.6%増え、量は0.2%減りました（ペットフード協会、2026年9月）。量は横ばいで、1つあたりの値段が上がっています。</li>'
  '<li>ペット保険に入っている割合は、2021年で16.5%と推計されています（デロイト トーマツ、2023年。保険会社のデータとペットの頭数から計算した同社の推計）。</li></ul>'
  + hint('「家族だからいいものを」という気持ちが、市場を支えています。ただ、その気持ちにつけこむ売り方は、このサイトがすすめるものではありません。' + NOTE)
  + src('yano', 'food', 'deloitte')),
 sec('chip', '迎えるとき・手放すとき（マイクロチップ）',
  '<p class="point">2022年6月1日から、ブリーダーやペットショップで売られる犬と猫には、マイクロチップの装着と登録が義務になりました。</p>'
  '<ul><li>マイクロチップが入った犬や猫を迎えたら、飼い主は変更の登録をします。</li>'
  '<li>人に譲るときは、登録証明書も一緒に渡します。</li></ul>'
  + hint('迎えるときや譲るときの手続きはわかりにくく、やさしく説明すること自体に需要がありそうです。' + NOTE)
  + src('chip')),
 sec('kaigai', '海外では（アメリカ）',
  '<p class="point">アメリカでは、2025年にペット業界で使われたお金が1,580億ドルで、前の年より3.7%増えました。</p>'
  '<ul><li>ペットのいる世帯は9,500万世帯。犬は53%（7,100万世帯）、猫は39%（5,300万世帯）の世帯にいます。</li>'
  '<li>アメリカペット製品協会は、「ペットは今も家庭に欠かせない一員」だとし、若い世代（Z世代とミレニアル世代）が猫を飼う人の伸びを引っぱっていると説明しています。</li></ul>'
  + src('appa')),
 sec('hint', '商売のヒントのまとめ',
  '<p class="point">ペットを家族と感じる人の困りごとは、人の家族の困りごととよく似ています。上の数字から見える分野をまとめます。' + NOTE + '</p>'
  '<ol><li><b>住まい</b>：集合住宅で飼えないことが、飼えない理由のいちばん（犬22.4%、猫26.9%）。</li>'
  '<li><b>留守と旅行</b>：外出しづらいが2割台。預け先の困りごとは<a href="kangae.html">運営者の考え</a>の9にあります。</li>'
  '<li><b>年をとるペットと飼い主</b>：7歳以上が約半分。70代の飼いたい人の46.2%が年齢を理由にあきらめている。</li>'
  '<li><b>災害の備え</b>：一緒に避難できる避難所を知っている人は2割未満。</li>'
  '<li><b>別れのあと</b>：約半数に心の不調が見られた研究がある。</li>'
  '<li><b>迎え方</b>：飼いたい人の多くが、無償で譲ってもらうことを望んでいる。</li>'
  '<li><b>ひとり暮らしの若い人</b>：さびしさや人とのつながりが、飼うきっかけになっている。</li></ol>'
  '<p>どれも、もうかるという約束ではありません。動物を預かる、売る、譲る手伝いをするなど、お金をもらって動物を扱う仕事には、始める前に動物取扱業の登録が必要なものがあります（環境省）。</p>'
  '<p>欲求から商売を考える方法は<a href="yokkyu.html#hint">「人の欲求のまとめ」</a>にあります。</p>'
  + src('trader')),
 sec('kanren', 'あわせて読みたいページ',
  '<p class="point">ペットの話は、このサイトのほかのページともつながっています。</p>'
  '<ul><li><a href="kangae.html">運営者の考え</a>：運営者ひとりの意見。「9. ペットと暮らす人の困りごとは、もっと知られていいと思う」に、預け先の困りごとと、預け先を選ぶときに確かめられること。</li>'
  '<li><a href="yokkyu.html">人の欲求のまとめ</a>：つながりたい、安心したいなどの欲求と、商売のヒント。</li>'
  '<li><a href="komarigoto.html">困り事レポート</a>：集めた困りごとの声。</li></ul>'),
 sec('shutten', '出典', '<p class="point">このページの数字と説明は、次の資料を読んで書きました（' + CHECKED + '確認）。</p><ul>' + ''.join(f'<li>{a(u, t)}</li>' for u, t in S.values()) + '</ul>'
  '<p>英語の資料と研究の要旨は、やさしい日本語にしています。月にかかるお金や、平均の寿命の数字は、元の資料で確かめられなかったので載せていません。</p>'),
]

FAQ = [
 ('日本では、犬と猫はどれくらい飼われていますか？', 'ペットフード協会の2025年の推計では、犬が約682万頭、猫が約885万頭です。5万人に聞くと、犬を飼っている人は9.7%、猫は9.3%でした。'),
 ('ペットを飼ってよかったことは何ですか？', '今飼っている人の答えでは、「毎日の生活が楽しくなった」（犬40.3%、猫42.1%）、「心穏やかに過ごせる日が増えた」（犬37.9%、猫40.1%）が上位で、「家族の絆が強まった」も犬25.6%、猫22.3%ありました（ペットフード協会、2025年）。'),
 ('飼いたいのに飼えない理由は何ですか？', '犬では「お金がかかる」27.0%、「別れがつらい」26.4%、「集合住宅で禁止」26.0%が上位で、いちばん大きな理由では「集合住宅で禁止」が最も多くなっています。猫でも「集合住宅で禁止」が31.3%で最も多くなっています（ペットフード協会、2025年）。'),
 ('同行避難と同伴避難のちがいは何ですか？', '環境省のガイドラインでは、同行避難はペットと一緒に避難場所まで逃げること、同伴避難は避難所でペットを飼っていられることです。同じ部屋で過ごせるとは限りません。'),
 ('ペットの市場は伸びていますか？', '矢野経済研究所によると、2025年度のペットビジネス市場は1兆9,504億円で、前の年より2.1%増えました。ペットの家族化と、1匹にかけるお金の増加が理由とされています。'),
]
LD = json.dumps([
 {"@context": "https://schema.org", "@type": "WebPage", "name": "ペットは家族：飼い主の気持ちと困りごと", "url": "https://hatyu21-png.github.io/pet.html", "inLanguage": "ja",
  "description": "犬や猫を家族と感じる飼い主の気持ちと困りごと（飼われている数、飼ってよかったこと、飼えない理由、高齢のペット、災害と同行避難、ペットロス、市場、マイクロチップ、アメリカ）を、公的な調査と研究から出典と年つきでまとめ、困りごとから見える商売のヒントを書いたページ。",
  "isPartOf": {"@type": "WebSite", "name": "はじめて副業ナビ", "url": "https://hatyu21-png.github.io/"}, "dateModified": "2026-12-13",
  "citation": [u for u, _ in S.values()]},
 {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": t}} for q, t in FAQ]},
], ensure_ascii=False)
FAQ_HTML = sec('faq', 'よくある質問', '<p class="point">よく聞かれることを、短くまとめました。</p>' + ''.join(f'<h3>{q}</h3><p>{t}</p>' for q, t in FAQ))

page = f'''<!DOCTYPE html>
<html lang="ja">
<head>
{GA}<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>ペットは家族：飼い主の気持ちと困りごと｜はじめて副業ナビ</title>
<meta name="description" content="犬や猫を家族と感じる飼い主の気持ちと困りごとを、公的な調査と研究から出典と年つきでまとめました。飼えない理由、年をとるペット、災害、別れ、市場の数字と、困りごとから見える商売のヒントも。">
<meta name="robots" content="index,follow">
<link rel="canonical" href="https://hatyu21-png.github.io/pet.html">
<meta property="og:type" content="article">
<meta property="og:locale" content="ja_JP">
<meta property="og:site_name" content="はじめて副業ナビ">
<meta property="og:title" content="ペットは家族：飼い主の気持ちと困りごと">
<meta property="og:url" content="https://hatyu21-png.github.io/pet.html">
<meta property="og:description" content="犬と猫を家族と感じる人の気持ちと困りごとを、出典つきで。商売のヒントも。">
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
<a class="tab" href="./" style="text-decoration:none">はじめて副業ナビ</a>
<div class="title-row">{ART}<h1>ペットは家族：飼い主の気持ちと困りごと</h1></div>
<p class="lede">犬や猫を家族と感じる人の気持ちと、そこから生まれる困りごとを、公的な調査と研究から出典と年つきで集めました。</p>
<p class="meta">最終確認 {CHECKED} ・ 数字はすべて出典と年つき</p>
</div></header>
<nav aria-label="ページ内の目次"><div class="in"><a href="./">トップへ</a><a href="yokkyu.html">人の欲求のまとめ</a><a href="kangae.html">運営者の考え</a></div></nav>
<main>
{''.join(SECS)}{FAQ_HTML}</main>
<footer class="band"><div class="wrap"><p class="meta" style="margin:0"><a href="./">はじめて副業ナビ</a> ・ {CHECKED}更新</p></div></footer>
</body>
</html>
'''
open(os.path.join(site, 'pet.html'), 'w', encoding='utf-8').write(page)
print('built pet.html')
import runpy as _rp
_rp.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'simple.py'))['apply'](os.path.join(site, 'pet.html'))
