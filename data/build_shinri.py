#!/usr/bin/env python3
"""Build shinri.html (売れるしくみと心理). Ways businesses use human psychology to sell (games, shopping, subscriptions, payments and investing, ads and social media), each with its source.
Usage: python3 -I data/build_shinri.py SITE_DIR
Every claim and figure comes from a named source that was read (2026-12-13). Everyday examples are general, not about a specific company or product.
No ads, no product or service recommendations, no investment advice. No personal names of private people. The site author's opinions live on kangae.html only (linked).
Research notes: /mnt/project-files/shinri-shikumi/ (not in this repo).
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

CAA_DP = 'https://www.caa.go.jp/policies/future/icprc/research_002/assets/caa_futurer_cms201_260618_01.pdf'
S = {
 'pt': ('https://www.econometricsociety.org/publications/econometrica/1979/03/01/prospect-theory-analysis-decision-under-risk', 'Kahneman & Tversky（1979年）「Prospect Theory」Econometrica 47巻2号'),
 'anchor': ('https://pubmed.ncbi.nlm.nih.gov/17835457/', 'Tversky & Kahneman（1974年）「Judgment under Uncertainty: Heuristics and Biases」Science 185巻'),
 'endow': ('https://ideas.repec.org/a/ucp/jpolec/v98y1990i6p1325-48.html', 'Kahneman・Knetsch・Thaler（1990年）保有効果の実験、Journal of Political Economy 98巻6号'),
 'sunk': ('https://cognition.aau.at/bg/BA/Arkes%20%26%20Blumer%201985.pdf', 'Arkes & Blumer（1985年）「The psychology of sunk cost」Organizational Behavior and Human Decision Processes 35巻'),
 'mental': ('https://people.bath.ac.uk/mnsrf/Teaching%202011/Thaler-99.pdf', 'Thaler（1999年）「Mental Accounting Matters」Journal of Behavioral Decision Making 12巻'),
 'mental2': ('https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12445221/', '心の会計の古典的な問題を確かめ直した再現研究（PMC掲載）'),
 'towel': ('https://ideas.repec.org/a/oup/jconrs/v35y2008i3p472-482.html', 'Goldstein・Cialdini・Griskevicius（2008年）ホテルのタオルの実験、Journal of Consumer Research 35巻3号'),
 'cookie': ('https://uni-muenster.de/imperia/md/content/psyifp/aeechterhoff/vorlesungkommunikation/worchelleeeta_suppdemanobjval_jpsp1975.pdf', 'Worchel・Lee・Adewole（1975年）クッキーの瓶の実験、Journal of Personality and Social Psychology 32巻5号'),
 'foot': ('https://pubmed.ncbi.nlm.nih.gov/5969145/', 'Freedman & Fraser（1966年）「Compliance without pressure: The foot-in-the-door technique」'),
 'default': ('https://business.columbia.edu/press-release/cbs-press-releases/opt-out-best-plan-donors', 'Johnson & Goldstein（2003年）「Do Defaults Save Lives?」Science 302巻 の紹介（コロンビア大学）'),
 'zero': ('https://ideas.repec.org/a/inm/ormksc/v26y2007i6p742-757.html', 'Shampanier・Mazar・Ariely（2007年）「Zero as a Special Price」Marketing Science 26巻6号'),
 'aus': ('https://aph.gov.au/Parliamentary_Business/Committees/Senate/Environment_and_Communications/Gamingmicro-transactions/Report/c03', 'オーストラリア上院 環境・通信委員会 報告書「Psychology and loot boxes」（2018年）'),
 'nearmiss': ('https://pmc.ncbi.nlm.nih.gov/articles/PMC2658737', 'Clark ほか（2009年）「Gambling near-misses enhance motivation to gamble」Neuron 61巻3号'),
 'caa_dp': (CAA_DP, '消費者庁 委託調査「Webページ等におけるいわゆるダークパターンに対する消費者意識調査業務 報告書」（2026年2月、NTTデータ経営研究所）'),
 'compgacha': ('https://game.watch.impress.co.jp/docs/news/533875.html', 'GAME Watch（2012年5月18日）消費者庁が示したコンプガチャについての景品表示法の考え方'),
 'cesa': ('https://www.inside-games.jp/article/2016/04/27/98195.html', 'インサイド（2016年4月27日）CESA「ネットワークゲームにおけるランダム型アイテム提供方式運営ガイドライン」制定'),
 'double': ('https://www.caa.go.jp/policies/policy/representation/fair_labeling/representation_regulation/double_price', '消費者庁「二重価格表示」'),
 'decoy': ('https://apps.dtic.mil/sti/tr/pdf/ADA111658.pdf', 'Huber・Payne・Puto（1982年）おとりの選択肢の研究、Journal of Consumer Research 9巻1号'),
 'leftdigit': ('https://ideas.repec.org/a/oup/jconrs/v32y2005i1p54-64.html', 'Thomas & Morwitz（2005年）「Penny Wise and Pound Foolish: The Left-Digit Effect in Price Cognition」Journal of Consumer Research 32巻1号'),
 'partition': ('https://business.columbia.edu/faculty/research/divide-and-prosper-consumers-reactions-partitioned-prices', 'Morwitz・Greenleaf・Johnson（1998年）「Divide and Prosper」Journal of Marketing Research 35巻4号'),
 'ftc': ('https://www.ftc.gov/news-events/news/press-releases/2022/09/ftc-report-shows-rise-sophisticated-dark-patterns-designed-trick-trap-consumers', '米国連邦取引委員会（FTC）報告書「Bringing Dark Patterns to Light」の発表（2022年9月15日）'),
 'mathur': ('https://arxiv.org/abs/1907.07032v2', 'Mathur ほか（2019年）「Dark Patterns at Scale: Findings from a Crawl of 11K Shopping Websites」'),
 'teiki': ('https://www.kokusen.go.jp/soudan_topics/data/subscription_traps.html', '国民生活センター「通信販売での定期購入」'),
 'endowed': ('https://ideas.repec.org/a/oup/jconrs/v32y2006i4p504-512.html', 'Nunes & Drèze（2006年）「The Endowed Progress Effect」Journal of Consumer Research 32巻4号'),
 'card': ('https://www.canr.msu.edu/news/beware_the_credit_card_premium', 'ミシガン州立大学の記事：Prelec & Simester（2001年）カード払いと現金払いの入札の実験の紹介'),
 'bnpl': ('https://www.consumerfinance.gov/about-us/newsroom/cfpb-study-details-the-rapid-growth-of-buy-now-pay-later-lending/', '米国消費者金融保護局（CFPB）後払いサービスの報告の発表（2022年9月15日）'),
 'sec': ('https://www.sec.gov/news/press-release/2021-167', '米国証券取引委員会（SEC）デジタル・エンゲージメント・プラクティスについての意見募集の発表（2021年8月27日）'),
 'odean': ('https://ideas.repec.org/a/bla/jfinan/v55y2000i2p773-806.html', 'Barber & Odean（2000年）「Trading Is Hazardous to Your Wealth」Journal of Finance 55巻2号'),
 'likes': ('https://pmc.ncbi.nlm.nih.gov/articles/PMC7910435', 'Lindström ほか（2021年）「A computational reward learning account of social media engagement」Nature Communications 12巻'),
 'oecd': ('https://www.oecd.org/en/publications/2022/10/dark-commercial-patterns_9f6169cd.html', 'OECD「Dark commercial patterns」（2022年10月）'),
}
def src(*keys): return '<p class="src">出典：' + '、'.join(a(*S[k]) for k in keys) + '</p>'

style += '''
/* SHINRI: */
.mk{margin:14px 0 4px;padding:10px 12px;border-left:4px solid var(--slate);background:var(--panel)}
.mk h3{margin:0 0 6px}
.mk p{margin:4px 0}
.mk .rei{color:var(--sub)}
.src{font-size:15px;margin:6px 0 14px}
.title-row{display:flex;align-items:center;gap:16px}
.title-row h1{margin:0}
.title-art{flex:none;width:72px;height:72px}
@media(max-width:600px){.title-row{gap:12px}.title-art{width:52px;height:52px}}
'''
_K = 'stroke="var(--ink)" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round"'
# a capsule toy (gacha) and a price tag
ART = (f'<svg class="title-art" viewBox="0 0 64 64" aria-hidden="true" focusable="false"><circle cx="32" cy="32" r="31" fill="var(--sunsoft)"/>'
       f'<path d="M10 30 a12 12 0 0 1 24 0 Z" fill="var(--red)" {_K}/><path d="M10 30 a12 12 0 0 0 24 0 Z" fill="var(--paper)" {_K}/>'
       f'<path d="M36 34 L48 22 H56 V30 L44 42 Z" fill="var(--sun)" {_K}/><circle cx="51.5" cy="26.5" r="2" fill="var(--ink)"/>'
       f'<path d="M14 48 H30 M18 53 H26" stroke="var(--slate)" stroke-width="2.5" stroke-linecap="round"/></svg>')

def sec(sid, title, body):
    return f'<section class="band sec" id="{sid}"><div class="wrap">\n<h2>{title}</h2>\n{body}\n</div></section>\n'
def mk(name, how, rei, *keys):
    return f'<div class="mk"><h3>{name}</h3><p>{how}</p><p class="rei">身近な例：{rei}</p></div>' + src(*keys)

KUSE = [
 mk('損をいやがる気持ち（損失回避）', '同じ金額でも、得をする喜びより、損をする痛みのほうを大きく感じます。', '「今買わないと損」「ポイントが失効します」という言い方。', 'pt'),
 mk('最初に見た数字に引っぱられる（アンカリング）', '最初に見た数字が基準になり、そのあとの判断がその数字に寄っていきます。実験では、ルーレットで出た関係のない数字でも、答えが引っぱられました。', '「通常価格30,000円」のあとに見る「今だけ9,800円」。', 'anchor'),
 mk('一度手にした物を手放したくない（保有効果）', '自分の物になったとたん、その物を高く感じます。実験では、マグカップをもらった人は、もらっていない人が払ってもいいと思う額よりずっと高くないと売りませんでした。', '「30日間お試し」「まずは試着してみてください」。', 'endow'),
 mk('もう払ったから続けてしまう（サンクコスト）', 'もう戻らないお金や時間を惜しく感じて、やめたほうがいいことを続けてしまいます。', 'ここまでつぎ込んだからと、ガチャを引き続ける。使っていない会員を続ける。', 'sunk'),
 mk('お金に色をつけて考える（心の会計）', '同じお金でも、「ポイント」「臨時収入」「生活費」のように頭の中で別の財布に分け、財布ごとに使い方が変わります。', '「ポイントだから」と気軽に使う。', 'mental', 'mental2'),
 mk('みんながやっているなら（社会的証明）', 'ほかの人の行動を、正しさの目安にします。ホテルの実験では、「この部屋に泊まった人の多くがタオルを使い回しています」という掲示のほうが、環境に訴える掲示よりも効きました。', '「売上No.1」「〇人が購入しました」。', 'towel'),
 mk('少ない物ほど欲しくなる（希少性）', '数が少ないだけで、価値が高く見えます。実験では、同じクッキーでも、瓶に2枚しかないほうが10枚あるより高く評価されました。', '「残りわずか」「限定〇個」。', 'cookie'),
 mk('小さな「はい」から大きな「はい」へ', '先に小さなお願いを受けた人は、あとの大きなお願いも受けやすくなります。', '「まずは無料登録だけ」から「次は有料プランへ」。', 'foot'),
 mk('最初の設定のまま進んでしまう（初期設定の力）', '人は、最初から選ばれている選択肢をそのまま受け入れやすいです。臓器提供の意思表示でも、最初の設定がどちらかで、国ごとの割合が大きく分かれました。', '最初からチェックが入っている「お知らせメールを受け取る」「有料オプションをつける」。', 'default'),
 mk('「無料」は特別に強い', '少し安くなるのと、0円になるのとでは、人の反応がまったくちがいます。', '「初回無料」「送料無料まであと〇円」。', 'zero'),
]
GAME = [
 mk('何が出るか分からないから続ける', '当たりがいつ来るか分からない形でごほうびを出すと、行動がやめにくくなります。オーストラリア議会の報告書は、ガチャ（ルートボックス）のこの仕組みを、スロットマシンと同じ型だと説明しています。', 'ガチャ、くじ、カードのパック。', 'aus'),
 mk('「惜しい！」がもう一回を呼ぶ', 'あと少しで当たりだった結果は、はずれより気分は悪いのに、「もう一回」の気持ちを強めました。脳では、本当に当たったときと似た部分が反応しました。', '最高の演出が途中まで出て変わる。あと1つでそろう表示。', 'nearmiss'),
 mk('光と音の演出、すぐ買えるボタン、通知', '開けるときの光や音、ワンタップの購入、期間限定のお知らせが、使った金額を意識させないまま購入をくり返させる、と同じ報告書がまとめています。', '派手な演出、「今だけ」のお知らせ。', 'aus'),
 mk('お金に見えないお金（ゲーム内通貨）', '現金を「石」や「コイン」に替えると、いくら使ったか感じにくくなります。半端に残った分が、次の購入を誘います。消費者庁の調査でも「中間通貨」として、ダークパターンの一つに数えられています。', '1回分にちょうど足りない数のセット販売。', 'aus', 'caa_dp'),
 mk('全部そろえると特別な物（コンプガチャ）：日本では禁止', 'ガチャで決まった種類を全部そろえると別のアイテムがもらえる形です。消費者庁は2012年5月、景品表示法が禁じる「カード合わせ」にあたると示しました。', 'かつてのソーシャルゲームのコンプリート報酬。', 'compgacha'),
 mk('確率が見えないと、引きすぎる', '当たる確率が分からないと、いくら使えば出るのか見当がつきません。業界団体のCESAは2016年、すべてのアイテムの提供割合を見せることを原則とするガイドラインを作りました。', 'ガチャ画面の「提供割合」。', 'cesa'),
]
KAIMONO = [
 mk('根拠のない「元の値段」（二重価格）', '実際には売っていなかった「通常価格」と並べて、大きく値引きしたように見せます。消費者庁は、根拠のない比べる価格は景品表示法の問題になると説明しています。', '「メーカー希望価格の半額」なのに、その希望価格がもともとない。', 'double'),
 mk('わざと見劣りする選択肢を置く（おとり）', '明らかに損な3つ目の選択肢を加えると、売りたい選択肢が急によく見えます。', 'S 300円、M 480円、L 500円。Mがおとりで、Lが選ばれやすくなる。', 'decoy'),
 mk('端数の値段', '人は値段を左の数字から読むので、2,000円と1,980円の差を、実際の20円より大きく感じます。', '「〇,980円」。', 'leftdigit'),
 mk('値段を分けて見せる、あとから手数料', '本体と送料や手数料を分けて見せると、合計を低く覚えやすくなります。最後の画面で費用が増える形は、米国FTCや消費者庁の調査でも問題とされています。', '「本体1,000円（送料・手数料は別）」、払う直前に出てくるサービス料。', 'partition', 'ftc', 'caa_dp'),
 mk('「残りわずか」「あと〇分」で急がせる', '残りの数や締め切りを見せて、考える時間をうばいます。1万1千のネットショップを調べた研究でも、こうした表示が見つかりました。', 'カウントダウンの時計、「残り3点」。', 'mathur', 'caa_dp'),
 mk('口コミ、「No.1」、「〇人が見ています」', 'ほかの人の行動や評価を見せて安心させます。誤解を招く表示や、うその表示は、消費者庁の調査でダークパターンに数えられています。', '小さな字の条件つきの「満足度No.1」。', 'caa_dp'),
 mk('いつのまにかカートに追加', '選んでいない商品やオプションが、買い物かごに入っています。', '保証や寄付が最初から入っている。', 'caa_dp', 'mathur'),
 mk('気持ちをゆさぶる断り方', '断るボタンを「いいえ、得はしたくありません」のような言葉にして、断りにくくします。消費者庁の調査では、見た人が「怪しい」と感じた割合がいちばん高い種類でした（59.7%）。', '「割引はいりません」ボタン。', 'caa_dp'),
]
SUB = [
 mk('「初回無料」「お試し」が、実は定期購入', '最初の安さを大きく見せ、定期購入が条件だということを目立たなくします。国民生活センターに寄せられた通信販売の定期購入の相談は、2023年度80,315件、2024年度89,401件、2025年度93,065件と増えています。', '「初回90%OFF」「実質0円（送料のみ）」で、2回目から高い。', 'teiki'),
 mk('入るのは簡単、やめるのはむずかしい', '入るときは数回のタップ、やめるときは電話だけ、などにします。消費者庁の調査の実験では、やめる手間を増やすほど、やめない人が増えました（何もしない場合61.5%、いちばん手間が多い場合73.5%）。', 'やめるボタンが奥にある。引き止めの画面が何度も出る。', 'caa_dp', 'ftc'),
 mk('自動更新が、最初から「オン」', '最初の設定の力を使い、更新や有料オプションを最初から選ばれた状態にしておきます。', '無料期間が終わると、自動で有料に切り替わる。', 'caa_dp'),
 mk('スタンプが最初から押してある', '同じ回数でも、「8個中0個」より「10個中2個押し済み」のほうが、最後まで集める人が多くなりました。進んでいる気分が、続ける力になります。', '最初からスタンプが押されたカード、「あと少しでランクアップ」。', 'endowed'),
]
OKANE = [
 mk('カードだと、払う痛みが小さくなる', '現金よりカードのほうが、「払った」感じが小さくなります。実験では、カードで払う人の入札額が、現金の人のほぼ2倍になりました。', 'キャッシュレス払い、登録ずみのカードでワンタップ購入。', 'card'),
 mk('後払い、分割払い', '払うのを先にのばすと、買う判断が軽くなります。米国の消費者金融保護局は2022年、後払いサービスは多く買い、多く借りるように作られていて、いくつも重なる危険があると報告しました。', '「月々〇円」「後払い手数料0円」。', 'bnpl'),
 mk('投資アプリのゲーム化', '売り買いの画面にゲームのような演出やお知らせを入れて、売り買いの回数を増やします。米国証券取引委員会は2021年8月、こうした仕組みについて意見を集め始めました。', '売り買いのたびの紙吹雪、ランキング。', 'sec'),
 mk('売り買いのしすぎ', '自分の判断に自信を持ちすぎて売り買いをくり返し、手数料などで成績が下がります。個人の口座を調べた研究では、売り買いの回数が多い人ほど成績が悪くなっていました。', '短い期間での売り買いをすすめる発信。', 'odean'),
]
SNS = [
 mk('「いいね」がごほうびになる', 'SNSに投稿するタイミングや回数は、動物がエサで行動を覚えるのと同じ「ごほうびの学習」で説明できました。いいねがもらえるほど、投稿が増えます。', '通知の赤い丸、いいねの数。', 'likes'),
 mk('広告と分からない広告', '記事や個人の感想のふりをして広告を出します。日本の決まりは「<a href="nagare.html">稼げる話のお金の流れ</a>」のページにまとめています。', '記事のような広告、広告と書いていない紹介投稿。', 'ftc', 'caa_dp'),
 mk('個人情報を多く出させる初期設定', 'プライバシーの選ぶ画面を、多くの情報を出すほうへ誘うように作ります。', '「すべて許可」だけが大きいボタン。', 'ftc'),
]
def group(items): return ''.join(items)

SECS = [
 sec('ichigen', 'ひとことで：売れる仕組みの多くは、だれにでもある心のくせを使っている',
  '<p class="point">ガチャを何回も引いてしまうのも、セールで急いで買ってしまうのも、その人が弱いからではありません。だれにでもある心のくせを使って、売れるように作られているからです。</p>'
  '<p>このページでは、論文と国の機関の資料から、35の仕組みを6つの分野に分けて集めました。</p>'
  '<ul><li><b>心のくせ</b>（10）：ほかの全部の土台</li><li><b>ゲーム</b>（6）</li><li><b>買い物・値段</b>（8）</li><li><b>サブスク・定期購入</b>（4）</li><li><b>お金・支払い・投資</b>（4）</li><li><b>広告・SNS</b>（3）</li></ul>'
  '<p>消費者庁の委託調査（2026年）では、回答者の76.2%が、何らかのダークパターン（だますような画面の作り）を見たことがありました。</p>'
  '<p>「身近な例」は分かりやすくするための一般的な例で、特定の会社や商品のことではありません。研究は人の傾向を調べたもので、全員にあてはまるわけではありません。</p>'
  + src('caa_dp')),
 sec('kuse', '心のくせ：ほかの全部の土台（10）', '<p class="point">売れる仕組みのほとんどは、この10の心のくせの組み合わせです。</p>' + group(KUSE)),
 sec('game', 'ゲーム：ガチャがやめにくいわけ（6）', '<p class="point">ガチャは、何が出るか分からない楽しさと、惜しい気持ちと、お金に見えないお金が重なっています。</p>' + group(GAME)),
 sec('kaimono', '買い物・値段の見せ方（8）', '<p class="point">値段は、見せ方ひとつで高くも安くも感じます。</p>' + group(KAIMONO)),
 sec('sabusuku', 'サブスク・定期購入（4）', '<p class="point">入りやすく、やめにくく作ると、続ける人が増えます。</p>' + group(SUB)),
 sec('okane', 'お金・支払い・投資（4）', '<p class="point">払う痛みが小さいほど、お金は出ていきやすくなります。</p>' + group(OKANE)),
 sec('sns', '広告・SNS（3）', '<p class="point">見ている時間や出す情報も、ごほうびと画面の作りで増やされます。</p>' + group(SNS)),
 sec('kizuku', '気づくための合図（このページの考え）',
  '<p class="point">次のどれかを感じたら、いったん画面を閉じて、時間をおくのがひとつの方法です（このページの考えで、研究で確かめたことではありません）。</p>'
  '<ul><li>「今だけ」「残りわずか」で急いでいる</li><li>最初の値段がやけに高く書いてある</li><li>「無料」「お試し」のあとの値段と、やめ方が書いていない</li>'
  '<li>「ここまで使ったから」と思っている</li><li>石やポイントで、いくら使ったか分からない</li><li>断るボタンの言葉で、いやな気持ちになった</li></ul>'
  '<p>困ったときは、消費者ホットライン「188」（いやや！）で、近くの消費生活センターにつながります。</p>'),
 sec('uru', '売る側になったら：越えてはいけない線',
  '<p class="point">副業で物やサービスを売るときも、同じ心のくせが働きます。ただ、次のような売り方は、法律の問題になったり、国の機関が注意をよびかけたりしています。</p>'
  '<ul><li><b>根拠のない「元の値段」</b>：景品表示法の問題になります（消費者庁）。</li>'
  '<li><b>全部そろえると特別な物（コンプガチャ）</b>：景品表示法が禁じる「カード合わせ」にあたります（消費者庁、2012年）。</li>'
  '<li><b>広告と分からない広告</b>：日本でも規制があります（<a href="nagare.html">稼げる話のお金の流れ</a>のページ）。</li>'
  '<li><b>定期購入だと分かりにくい「お試し」</b>：国民生活センターが注意をよびかけています。</li></ul>'
  '<p>どんな売り方がいいかについての運営者の意見は、<a href="kangae.html">運営者の考え</a>にあります。</p>'
  + src('double', 'compgacha', 'teiki')),
 sec('kanren', 'あわせて読みたいページ',
  '<p class="point">売れる仕組みの話は、このサイトのほかのページともつながっています。</p>'
  '<ul><li><a href="katayori.html">情報のかたより</a>：ダークパターンがどれくらいあるかを、グラフで。</li>'
  '<li><a href="nagare.html">稼げる話のお金の流れ</a>：多くの人がもうからない仕組みと、心のくせ。</li>'
  '<li><a href="yokkyu.html">人の欲求のまとめ</a>：人が何を求めているかと、商売のヒント。</li>'
  '<li><a href="shigarami.html">人間関係のしがらみの心理学</a>：借りを返したくなる気持ち、小さな「はい」など。</li></ul>'),
 sec('shutten', '出典', '<p class="point">このページの研究と数字は、次のページを読んで書きました（' + CHECKED + '確認）。</p><ul>' + ''.join(f'<li>{a(u, t)}</li>' for u, t in S.values()) + '</ul>'
  '<p>英語の研究は、論文か、大学や公的機関の紹介を読んで、やさしい日本語にしています。「選ぶ物が多いと買わなくなる（ジャムの実験）」などは、再現の結果が分かれていたり、元の論文を確かめられなかったりしたため、のせていません。</p>'),
]

FAQ = [
 ('ガチャをやめにくいのはなぜですか？', '何が出るか分からない形でごほうびが出ると、行動がやめにくくなります。オーストラリア議会の報告書（2018年）は、ガチャのこの仕組みをスロットマシンと同じ型だと説明しています。あと少しで当たりだった「惜しい」結果が、もう一回の気持ちを強めるという研究もあります（Clark ほか、2009年）。'),
 ('セールの「今だけ」「残りわずか」はなぜ効くのですか？', '人は、得をする喜びより損をする痛みを大きく感じ（損失回避）、少ない物ほど価値が高く見えます（希少性）。消費者庁の委託調査（2026年）では、「在庫わずか」や「カウントダウンタイマー」の誤解を招く表示も、ダークパターンに数えられています。'),
 ('ダークパターンとは何ですか？', 'だますような、または誘導するような画面の作りのことです。消費者庁の委託調査（2026年）では33種類に分けられ、回答者の76.2%が何らかのダークパターンを見たことがありました。'),
 ('売る側として、心理を使うのはだめなことですか？', '心のくせは、どんな売り方にも働きます。ただ、根拠のない「元の値段」やコンプガチャのように、景品表示法の問題になる売り方があります。定期購入だと分かりにくい「お試し」は、国民生活センターが注意をよびかけています。'),
]
LD = json.dumps([
 {"@context": "https://schema.org", "@type": "WebPage", "name": "売れる仕組みと心理", "url": "https://hatyu21-png.github.io/shinri.html", "inLanguage": "ja",
  "description": "ガチャ、セール、サブスク、後払い、SNSなど、人の心理を使って売上を上げる35の仕組みを、論文と国の機関の資料から出典つきで6つの分野にまとめたページ。売る側として越えてはいけない線も書いています。",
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
<title>売れる仕組みと心理｜はじめて副業ナビ</title>
<meta name="description" content="ガチャ、セールの「今だけ」、初回無料のサブスク、後払い、SNSのいいね。人の心理を使って売上を上げる35の仕組みを、論文と国の機関の資料から出典つきでまとめました。売る側として越えてはいけない線も書いています。">
<meta name="robots" content="index,follow">
<link rel="canonical" href="https://hatyu21-png.github.io/shinri.html">
<meta property="og:type" content="article">
<meta property="og:locale" content="ja_JP">
<meta property="og:site_name" content="はじめて副業ナビ">
<meta property="og:title" content="売れる仕組みと心理">
<meta property="og:url" content="https://hatyu21-png.github.io/shinri.html">
<meta property="og:description" content="人の心理を使って売上を上げる35の仕組みを、出典つきで。気づくための合図と、売る側の線も。">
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
<div class="title-row">{ART}<h1>売れる仕組みと心理</h1></div>
<p class="lede">ガチャ、セール、サブスク、後払い、SNS。人の心理を使って売上を上げる35の仕組みを、出典つきで集めました。</p>
<p class="meta">最終確認 {CHECKED} ・ 研究と数字はすべて出典つき</p>
</div></header>
<nav aria-label="ページ内の目次"><div class="in"><a href="./">トップへ</a><a href="katayori.html">情報のかたより</a><a href="kangae.html">運営者の考え</a></div></nav>
<main>
{''.join(SECS)}{FAQ_HTML}</main>
<footer class="band"><div class="wrap"><p class="meta" style="margin:0"><a href="./">はじめて副業ナビ</a> ・ {CHECKED}更新</p></div></footer>
</body>
</html>
'''
open(os.path.join(site, 'shinri.html'), 'w', encoding='utf-8').write(page)
print('built shinri.html')
import runpy as _rp
_rp.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'simple.py'))['apply'](os.path.join(site, 'shinri.html'))
