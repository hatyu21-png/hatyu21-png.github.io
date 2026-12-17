#!/usr/bin/env python3
"""Build okane-shikumi.html (お金を集めるしくみと、守るしくみ、貧富の差のしくみ).
Usage: python3 -I data/build_okane.py SITE_DIR
Three parts: how money is collected from people, the public systems that protect it (Japan), and the
mechanisms behind the gap between rich and poor. Every figure carries a named public source and year.
The inequality part shows data and the main competing explanations side by side, with no verdict of the site's own.
No ads, no product recommendations, no investment advice. Opinions go in kangae.html, not here.
Overlaps are linked, not repeated: mawaru, shinri, kiki, nagare, annai#mamoru, zeikin, katayori, majime.
"""
import sys, re, os, json
site = sys.argv[1]
idx = open(os.path.join(site, 'index.html'), encoding='utf-8').read()
style = re.search(r'<style>([\s\S]*?)</style>', idx).group(1)
sprite = re.search(r'<svg width="0" height="0"[\s\S]*?</svg>', idx).group(0)
GA = re.search(r'<!-- Google tag \(gtag\.js\) -->[\s\S]*?</script>\s*<script>[\s\S]*?</script>\n', idx)
GA = GA.group(0) if GA else ''
if os.environ.get('NO_GA') == '1':
    GA = ''
CHECKED = '2026年12月18日'
def a(u, t): return f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'

S = {
 # 集める
 'jftc_card': ('https://www.jftc.go.jp/houdou/pressrelease/2022/apr/220408.html', '公正取引委員会「クレジットカードの取引に関する実態調査について」（2022年4月8日）'),
 'jsda_shintaku': ('https://www.j-flec.go.jp/links/jikan/word/072.html', '日本証券業協会「投資の時間」用語集「信託報酬」（2024年6月時点の内容）'),
 'fsa_kashikin': ('https://www.fsa.go.jp/policy/kashikin/kihon.html', '金融庁「貸金業法のキホン」'),
 'jflec_revo': ('https://www.j-flec.go.jp/public/learn/glossary/r_revo_barai/', '金融経済教育推進機構（J-FLEC）用語集「リボ払い」'),
 'kokusen_teiki': ('https://www.kokusen.go.jp/soudan_topics/data/subscription_traps.html', '国民生活センター「通信販売での定期購入」（2026年7月31日更新）'),
 'osaka_keiyaku': ('https://www.pref.osaka.lg.jp/o070120/shouhi/soudan/keiyakuhou.html', '大阪府 消費生活センター「消費者契約法」'),
 'mof_maebarai': ('https://lfb.mof.go.jp/kyusyu/content/list/015/maebarai.gaiyo_0804.pdf', '福岡財務支局（九州財務局）「前払式支払手段の概要」（2026年4月1日更新）'),
 'jili_hokenryo': ('https://www.jili.or.jp/consumer_adviser/pdf/chapter6.pdf', '生命保険文化センター「生命保険・相談マニュアル 第6章 保険料と配当金」'),
 'tokyo_kuji': ('https://www.zaimu.metro.tokyo.lg.jp/documents/d/zaimu/takarakuji_250902', '東京都 財務局「宝くじについて」（令和7年度）'),
 'jra_kojo': ('https://www.jra.go.jp/kouza/yougo/w174.html', 'JRA 競馬用語辞典「控除率」'),
 'jftc_ad': ('https://www.jftc.go.jp/houdou/pressrelease/2021/feb/digital/210217_pressrelease.pdf', '公正取引委員会「デジタル広告分野の取引実態に関する最終報告」（2021年2月17日）'),
 'caa_multi': ('https://www.no-trouble.caa.go.jp/what/multilevelmarketing/', '消費者庁 特定商取引法ガイド「連鎖販売取引」'),
 'kokusen_koza': ('https://www.kokusen.go.jp/', '国民生活センター「ビジネス講座のトラブルにご注意」（2026年9月16日。このサイトのガイドの「今月の数字」で紹介）'),
 'npa_r7': ('https://www.npa.go.jp/bureau/safetylife/sos47/new-topics/260605/01.html', '警察庁「令和7年における特殊詐欺及びSNS型投資・ロマンス詐欺の認知・検挙状況等について（確定値）」（2026年6月5日）'),
 # 守る
 'caa_coolingoff': ('https://www.no-trouble.caa.go.jp/what/', '消費者庁 特定商取引法ガイド「特定商取引法とは」'),
 'caa_teiki': ('https://www.no-trouble.caa.go.jp/what/mailorder/', '消費者庁 特定商取引法ガイド「通信販売」（2022年6月1日施行の改正）'),
 'suginami_kouben': ('https://www.city.suginami.tokyo.jp/s016/10128.html', '杉並区立消費者センター「クレジットの分割払い中に、販売会社とトラブルになった」'),
 'jfsa': ('https://www.j-fsa.or.jp/personal/', '日本貸金業協会「貸金業相談・紛争解決センター」'),
 'dic': ('https://www.fsa.go.jp/policy/payoff/03.pdf', '預金保険機構の資料「預金保険制度の解説」（金融庁サイト掲載）'),
 'fsa_jipf': ('https://www.fsa.go.jp/ordinary/tousi_hogo/hogokikin.pdf', '金融庁「証券会社に預けた資産は大丈夫ですか」'),
 'jili_hogo': ('https://www.jili.or.jp/knows_learns/q_a/life_insurance/162.html', '生命保険文化センター「生命保険会社が破綻したらどうなるの？」'),
 'fsa_kyusai': ('https://www.fsa.go.jp/policy/kyuusai/furikome/index.html', '金融庁「振り込め詐欺等の被害にあわれた方へ」'),
 'caa_stema': ('https://www.caa.go.jp/policies/policy/representation/fair_labeling/faq/stealth_marketing/', '消費者庁「ステルスマーケティングに関するQ&A」（2023年10月1日施行）'),
 'ppc': ('https://www.ppc.go.jp/files/pdf/r2kaiseihou.pdf', '個人情報保護委員会「令和2年改正個人情報保護法について」（2022年4月1日施行）'),
 'fsa_soudan': ('https://www.fsa.go.jp/receipt/soudansitu/index.html', '金融庁「金融サービス利用者相談室」'),
 'fsa_sagi': ('https://www.fsa.go.jp/news/r5/sonota/20240619/toshisagi.html', '金融庁「『詐欺的な投資に関する相談ダイヤル』の開設について」（2024年6月19日）'),
 'houterasu': ('https://www.houterasu.or.jp/site/soudanmadoguchi-houseido/support-dial.html', '法テラス「お電話でのお問合せ（法テラス・サポートダイヤル）」'),
 # 貧富の差
 'mhlw_saibunpai': ('https://www.mhlw.go.jp/content/12605000/R05hou.pdf', '厚生労働省「令和5年 所得再分配調査報告書」'),
 'mhlw_hinkon': ('https://www.mhlw.go.jp/toukei/saikin/hw/k-tyosa/k-tyosa22/dl/14.pdf', '厚生労働省「2022（令和4）年 国民生活基礎調査の概況」（2021年の所得）'),
 'mhlw_chingin': ('https://www.mhlw.go.jp/toukei/itiran/roudou/chingin/kouzou/z2025/dl/06.pdf', '厚生労働省「令和7（2025）年 賃金構造基本統計調査の概況」雇用形態別にみた賃金'),
 'wir': ('https://wir2026.wid.world/?p=183', 'World Inequality Lab「World Inequality Report 2026」要約'),
 'oecd_together': ('https://www.oecd.org/en/publications/2015/05/in-it-together-why-less-inequality-benefits-all_g1g554a1.html', 'OECD「In It Together: Why Less Inequality Benefits All」（2015年）'),
 'oecd_elevator': ('https://www.oecd.org/social-issues-migration-health/broken-elevator-how-to-promote-social-mobility_9789264301085-en', 'OECD「A Broken Social Elevator? How to Promote Social Mobility」（2018年）'),
 'autor': ('https://blueprintlabs.mit.edu/research/skills-education-and-the-rise-of-earnings-inequality-among-the-other-99-percent', 'Autor「Skills, education, and the rise of earnings inequality among the "other 99 percent"」Science（2014年）'),
 'adh': ('https://nber.org/papers/w21906', 'Autor・Dorn・Hanson「The China Shock」Annual Review of Economics（2016年）'),
 'piketty': ('https://www.hup.harvard.edu/books/9780674430006', 'Piketty『Capital in the Twenty-First Century』Harvard University Press（2014年。日本語訳『21世紀の資本』）'),
 'ar': ('https://nber.org/papers/w20766', 'Acemoglu・Robinson「The Rise and Decline of General Laws of Capitalism」Journal of Economic Perspectives（2015年）'),
 'mankiw': ('https://econpapers.repec.org/RePEc:aea:jecper:v:27:y:2013:i:3:p:21-34', 'Mankiw「Defending the One Percent」Journal of Economic Perspectives（2013年）'),
 # なぜお金が大事と思わされるのか
 'boj': ('https://www.boj.or.jp/paym/outline/kg22.htm', '日本銀行「決済の道具」（決済システムの解説ページ）'),
 'mani': ('https://princeton.edu/news/2013/08/29/poor-concentration-poverty-reduces-brainpower-needed-navigating-other-areas-life', 'プリンストン大学ニュース（2013年8月29日）：Mani・Mullainathan・Shafir・Zhao「Poverty impedes cognitive function」Science（2013年）の紹介'),
 'opree': ('https://pure.eur.nl/en/publications/childrens-advertising-exposure-advertised-product-desire-and-mate/', 'Opree ほか「Children\'s advertising exposure, advertised product desire, and materialism: A longitudinal study」Communication Research（2014年）'),
 'dittmar': ('https://pubmed.ncbi.nlm.nih.gov/25347131/', 'Dittmar・Bond・Hurst・Kasser「The relationship between materialism and personal well-being: A meta-analysis」Journal of Personality and Social Psychology（2014年）'),
 'luttmer': ('https://www.nber.org/papers/w10667', 'Luttmer「Neighbors as Negatives: Relative Earnings and Well-Being」Quarterly Journal of Economics（2005年）'),
}
def src(*keys): return '出典：' + '、'.join(a(*S[k]) for k in keys)

style += '''
/* OKANE: */
.why{margin:0 0 12px;padding:10px 12px;border-left:4px solid var(--slate);background:var(--panel)}
.why b{display:block;margin-bottom:4px}
.mamoru{margin:0 0 12px;padding:10px 12px;border-left:4px solid var(--grass);background:var(--paper)}
.mamoru b{display:block;margin-bottom:4px}
.yomi{font-size:15px;color:var(--slate)}
.src{font-size:15px;margin:6px 0 14px}
.part{font-size:15px;font-weight:700;color:var(--slate);letter-spacing:.05em;margin:0 0 4px}
table.ok{border-collapse:collapse;width:100%;margin:8px 0 12px;font-size:16px}
table.ok th,table.ok td{border:1px solid var(--line,#d8e2f0);padding:6px 8px;text-align:left;vertical-align:top}
table.ok th{background:var(--panel)}
.title-row{display:flex;align-items:center;gap:16px}
.title-row h1{margin:0}
.title-art{flex:none;width:72px;height:72px}
@media(max-width:600px){.title-row{gap:12px}.title-art{width:52px;height:52px}}
'''
_K = 'stroke="var(--ink)" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round"'
# a coin purse with a shield: money that comes in, and money you keep
ART = (f'<svg class="title-art" viewBox="0 0 64 64" aria-hidden="true" focusable="false"><circle cx="32" cy="32" r="31" fill="var(--sunsoft)"/>'
       f'<circle cx="24" cy="30" r="10" fill="var(--sun)" {_K}/><path d="M24 25 V35 M20 28 H28 M20 32 H28" fill="none" {_K}/>'
       f'<path d="M42 18 L52 22 V32 C52 40 47 45 42 47 C37 45 32 40 32 32 V22 Z" fill="var(--paper)" {_K}/>'
       f'<path d="M37 32 L41 36 L47 28" fill="none" {_K}/></svg>')

def sec(sid, title, body, part=''):
    p = f'<p class="part">{part}</p>\n' if part else ''
    return f'<section class="band sec" id="{sid}"><div class="wrap">\n{p}<h2>{title}</h2>\n{body}\n</div></section>\n'
def why(t): return f'<div class="why"><b>なぜお金が集まるの？</b>{t}</div>'
def mamoru(t): return f'<div class="mamoru"><b>守る一歩</b>{t}</div>'
YOMI = '<span class="yomi">（ここはこのサイトの読み取りです）</span>'
A, M, H = '集めるしくみ', '守るしくみ（日本の制度）', '貧富の差のしくみ'
D = 'なぜお金が大事と思わされるのか'

SECS = [
 sec('ichigen', 'ひとことで：お金は「小さく、続けて、気づきにくく」集まる',
  '<p class="point">世の中でお金が人から集まる形は、大きく分けると数えられるほどです。形を知ると、どこで守ればいいかも見えてきます。</p>'
  '<ul><li><b>集める</b>：手数料、利息、続けて払う契約、先に預かるお金、保険料の中の運営費、くじの確率の差、広告とデータ、人づての勧誘、詐欺。</li>'
  '<li><b>守る</b>：契約をやめる・取り消す法律、預けたお金を守る制度、借りすぎを止める上限、被害のあとに戻るしくみ、相談先。</li>'
  '<li><b>貧富の差</b>：日本と世界の数字と、なぜ差が広がるのかについての、研究者の主な説明（説明は一つではなく、意見が分かれています）。</li><li><b>なぜお金が大事と思わされるのか</b>：本当に大事な面と、広告や人とのくらべあいで大事に感じさせられる面を、研究から。</li></ul>'
  '<p>下の題目を押すと、それぞれのしくみ、「なぜお金が集まるのか」、「守る一歩」が、公的な出典つきで開きます。法律や制度は日本のものです。</p>'
  '<p>人の心のくせを使う売り方は<a href="shinri.html">売れる仕組みと心理</a>、ネットの場所代は<a href="mawaru.html">お金と世の中が回るしくみ</a>、詐欺の手口は<a href="kiki.html">お金と詐欺の危機管理</a>にくわしく書いています。ここでは、それらをまとめて見渡せるようにしています。</p>'),

 # ---------- 集める ----------
 sec('tesuryo', '手数料：お金が動くたびに、少しずつ', '<p class="point">払う、送る、預ける、運用してもらう。お金が動くたびに、間にいる会社に手数料が入ります。一回は小さくても、回数と金額が多いほど大きくなります。</p>'
  '<p>たとえばクレジットカードでは、お店がカード会社に「加盟店手数料」を払います。公正取引委員会は、その約7割が、カード会社どうしで受け渡す「インターチェンジフィー」だと紹介しています。</p>'
  '<p>投資信託では、運用や管理の費用（信託報酬）が、運用の成績にかかわらず、投資信託の財産の中から差し引かれます（日本証券業協会の用語集）。</p>'
  + why('手数料は、使う人が一回ごとに意識しにくい形で、毎回かかります。カードの手数料はお店が払うので、買う人の目には入りません。お店がその分を値段にふくめることもあると考えられます。' + YOMI) +
  mamoru('毎月の明細で、手数料と名のつくものを一度ぜんぶ書き出してみる。投資信託は、目論見書の「費用」の欄で、毎年かかる率を確かめる。') +
  f'<p class="src">{src("jftc_card", "jsda_shintaku")}</p>', A),
 sec('risoku', '利息：借りた時間に、お金を払う', '<p class="point">お金を借りると、借りている時間の長さに応じて利息を払います。貸す側にとっては、待つだけで入ってくるお金です。</p>'
  '<p>日本では、利息制限法で、上限は借りる金額に応じて年15％〜20％と決まっています。それより高い利息は民事上無効で、出資法の上限（年20％）をこえると刑事罰の対象です（金融庁、2010年6月18日から）。</p>'
  + why('利息は、返すのが遅いほど、残っている金額が多いほど増えます。返す側が「毎月いくら払えるか」だけを見ると、全部でいくら払うかが見えにくくなります。' + YOMI) +
  mamoru('借りる前に「全部でいくら返すか」を聞く。年20％をこえる利息を言われたら、それだけで違法の疑いがあります。') +
  f'<p class="src">{src("fsa_kashikin")}</p>', A),
 sec('ribo', 'リボ払い：毎月同じ額で、終わりが見えにくい', '<p class="point">リボ払いは、使った額や回数に関係なく、決めた一定額を毎月払う方法です。残高と手数料がなくなるまで払いが続きます。</p>'
  + why('金融経済教育推進機構（J-FLEC）は、毎月の返済額が少ないと残高がなかなか減らず、長く払い続けることで総支払額が多くなる可能性があると説明しています。毎月の額が変わらないので、残高が増えていても気づきにくくなります。') +
  mamoru('カードの設定で、知らないうちに「自動リボ」になっていないか確かめる。明細の「残高」と「手数料」の欄を毎月見る。') +
  f'<p class="src">{src("jflec_revo")}</p>', A),
 sec('teiki', '続けて払う契約：定期購入・サブスク・自動更新', '<p class="point">一回のつもりが定期購入だった、という相談が増えています。国民生活センターに寄せられた通信販売の定期購入の相談は、2023年度80,315件、2024年度89,401件、2025年度93,065件でした。</p>'
  '<p>相談の例として「SNS広告で1回限りと思って注文したら定期購入だった」「『まとめ買いの方がお得』の表示に従ったら7回しばりになっていた」などが挙げられています。</p>'
  + why('続けて払う契約は、一度申し込むと、次からは何もしなくてもお金が入ります。やめるには手間がかかり、その手間が「まあいいか」を生みます。' + YOMI) +
  mamoru('注文を確定する前の画面で、回数、2回目からの値段、やめ方を確かめる。消費者契約法では、「連絡がなければ続けて買ったものとみなす」のように消費者の利益を一方的に害する条項は無効になりえます（大阪府の解説）。') +
  f'<p class="src">{src("kokusen_teiki", "osaka_keiyaku")}</p>', A),
 sec('maebarai', '先に預かるお金：前払い・ポイント・チャージ', '<p class="point">プリペイドカードや電子マネー、商品券は、使う前にお金を払います。会社は、使われるまでのあいだ、そのお金を先に持つことになります。</p>'
  '<p>資金決済法では、使われていない残高が基準日に1,000万円をこえると、その半分以上を国に預ける（供託など）ことが決まっています。払い戻しは原則禁止で、会社が事業をやめるときなどに限って払い戻されます（財務局の資料）。</p>'
  + why('先に払ったお金は、使い切らないと戻りにくく、使われないまま残ることもあります。会社にとっては、先にお金が入るしくみです。' + YOMI) +
  mamoru('使い切れる額だけチャージする。有効期限があるものは、期限をメモしておく。') +
  f'<p class="src">{src("mof_maebarai")}</p>', A),
 sec('hoken', '保険料の中身：保障の分と、運営の分', '<p class="point">保険料は、保険金の支払いにあてる「純保険料」と、会社の運営費にあてる「付加保険料」でできています（生命保険文化センター）。</p>'
  '<p>保険料は、死亡する人の割合の見込み（予定死亡率）、運用で増える見込み（予定利率）、経費の見込み（予定事業費率）の3つから計算されます。</p>'
  + why('保険は、多くの人から少しずつ集めて、もしものときに出すしくみです。集めたお金は支払いまでのあいだ運用され、運営の費用も保険料にふくまれます。') +
  mamoru('入る前に、公的な保険（健康保険や年金など）で出るものを先に確かめ、足りない分だけを考える。同じ保障なら、いくつかの会社の保険料をくらべる。' + YOMI) +
  f'<p class="src">{src("jili_hokenryo")}</p>', A),
 sec('kuji', 'くじと公営競技：売上の一部が先に引かれる', '<p class="point">宝くじは、売上のうち当せん金が46.5％、収益金（自治体の公共事業などに使われる）が36.2％、経費・手数料が17.4％です（東京都、令和7年度）。</p>'
  '<p>中央競馬は、売上から約25％を引いた残りの約75％が、当たった人に分けられます。引かれた分のうち10％は国に納められ、残りはJRAの収入として賞金や運営に使われます（JRA）。</p>'
  + why('先に一定の割合が引かれるので、買う人全体で見ると、払ったお金より戻るお金が必ず少なくなります。') +
  mamoru('「楽しみに使うお金」と決めた額の中だけで遊ぶ。負けを取り返そうとしたら、それが止まる合図です。依存の心配があるときの相談先は、<a href="nagare.html">稼げる話のお金の流れ</a>にあります。') +
  f'<p class="src">{src("tokyo_kuji", "jra_kojo")}</p>', A),
 sec('koukoku', '広告とデータ：無料のかわりに、見る時間と情報', '<p class="point">無料のアプリやサイトの多くは、広告で成り立っています。公正取引委員会は、消費者から提供される個人情報などのデータを集めて使うデジタル広告が、大きな会社の大きな収益源になっていると書いています（2021年）。</p>'
  + why('使う人はお金を払わないかわりに、見る時間と、自分についての情報を出しています。そのデータで、よりお金を使いそうな人に広告が届けられます。' + YOMI) +
  mamoru('アプリの設定で、広告のための情報の使い方を確かめる。広告が多い情報ほど、広告主に都合のよい話にかたよりやすいことは、<a href="katayori.html">情報のかたより</a>にまとめています。') +
  f'<p class="src">{src("jftc_ad")}</p>', A),
 sec('basho', '場所代：人と人をつなぐ会社の取り分', '<p class="point">ネットのお店、アプリの販売所、出前、フリマなど、売る人と買う人をつなぐ会社は、取引のたびに取り分（仲介手数料）を受け取ります。</p>'
  '<p>どんな場所で、どれくらい取られるかは、<a href="mawaru.html">お金と世の中が回るしくみ</a>の「ネットの仲介手数料」に、出典つきで10種類まとめています。</p>', A),
 sec('shinri', '心のくせを使う売り方', '<p class="point">「今だけ」「残りわずか」「最初は無料」など、だれにでもある心のくせを使って、お金を払いやすくする作りがあります。</p>'
  '<p>35のしくみを6つの分野に分けて、<a href="shinri.html">売れる仕組みと心理</a>に出典つきでまとめています。</p>', A),
 sec('multi', '人づての勧誘：人を誘うと得をするしくみ', '<p class="point">「人を紹介すると利益が出る」と誘い、入会金や商品代などのお金を出させて、組織を広げていく取引を、法律では「連鎖販売取引」（マルチ商法）と呼びます（消費者庁）。</p>'
  + why('誘われた人がお金を出し、その人がまた別の人を誘うので、先に入った人や組織にお金が集まります。友だちや先輩からの誘いだと、断りにくくなります。' + YOMI) +
  mamoru('契約の書面を受け取った日から20日以内ならクーリング・オフができます。そのあとも、将来に向けて退会でき、条件を満たせば商品の契約もやめられます（入会から1年以内、受け取りから90日以内など）。') +
  f'<p class="src">{src("caa_multi")}</p>', A),
 sec('koza', '高額な講座・「稼げる」話', '<p class="point">「AIで稼げる」「副業で月収」とうたう講座や情報商材は、教える側が受講料で確実にお金を得るしくみです。</p>'
  '<p>国民生活センターによると、AI講座をふくむビジネス講座の相談は5年で約3倍になり、電話勧誘での平均契約額は2025年度に87万円でした。くわしくは<a href="annai.html">はじめての副業ガイド</a>の「今月の数字」と、<a href="nagare.html">稼げる話のお金の流れ</a>にあります。</p>'
  + mamoru('「受講生の何％が、いくら稼げたか」を数字で聞く。答えられないなら、その場で払わない。') +
  f'<p class="src">{src("kokusen_koza")}</p>', A),
 sec('sagi', 'だまし取る：詐欺', '<p class="point">2025年の特殊詐欺は27,832件、被害額は約1,423.1億円で、前の年のほぼ2倍でした（警察庁、確定値）。</p>'
  '<p>同じ年のSNS型投資詐欺は9,523件・1,288.0億円、SNS型ロマンス詐欺は5,645件・546.4億円でした。警察官などを名乗って「捜査」を口実にお金をだまし取る「ニセ警察詐欺」が11,014件・1,005.0億円と、大きく増えました。SNS型投資詐欺の最初の接触は、広告とダイレクトメッセージで約8割です。</p>'
  + mamoru('警察や役所が、電話やSNSでお金を送らせることはありません。手口と見分け方は<a href="kiki.html">お金と詐欺の危機管理</a>にあります。') +
  f'<p class="src">{src("npa_r7")}</p>', A),
 sec('kouteki', '公的に集めるお金：税金と社会保険', '<p class="point">税金と社会保険料も、国や自治体が人から集めるお金です。ただし、道路や学校、医療や年金などの形で、集めた人に戻るしくみでもあります。</p>'
  '<p>どう集めて、どう戻るのかは<a href="mawaru.html">お金と世の中が回るしくみ</a>に、副業の税金は<a href="zeikin.html">副業の税金</a>にまとめています。下の「貧富の差のしくみ」では、税と社会保険で差がどれくらい小さくなるかの数字も紹介しています。</p>', A),

 # ---------- 守る ----------
 sec('coolingoff', 'クーリング・オフ：決まった日数なら、理由なしでやめられる', '<p class="point">特定商取引法で決められた取引は、契約の書面を受け取った日から数えて、決まった日数のうちなら理由なしで契約をやめられます（消費者庁）。</p>'
  '<table class="ok"><tr><th>取引の種類</th><th>やめられる日数</th></tr>'
  '<tr><td>訪問販売</td><td>8日</td></tr><tr><td>電話勧誘販売</td><td>8日</td></tr><tr><td>特定継続的役務提供（エステ、語学教室、学習塾など）</td><td>8日</td></tr>'
  '<tr><td>訪問購入（家に来て物を買い取る）</td><td>8日</td></tr><tr><td>連鎖販売取引（マルチ商法）</td><td>20日</td></tr>'
  '<tr><td>業務提供誘引販売取引（仕事を紹介すると言って講座や商品を買わせる）</td><td>20日</td></tr><tr><td>通信販売（自分でネットや通販で申し込む）</td><td>なし</td></tr></table>'
  + mamoru('やめるときは、はがきやメールなど、記録が残る形で伝える。通信販売にはクーリング・オフがないので、返品のきまりを注文前に確かめる。迷ったら188へ。') +
  f'<p class="src">{src("caa_coolingoff")}</p>', M),
 sec('torikeshi', '消費者契約法：うそや強引な勧誘の契約は取り消せる', '<p class="point">事実とちがうことを言われた、確実でないことを「確実」と言われた、帰らせてもらえなかった、などで結んだ契約は、取り消せる場合があります。</p>'
  '<p>取り消せるのは、まちがいに気づいたときや困った状態から抜けたときから1年以内、契約から5年以内です（霊感商法などは3年と10年）。どんな理由でもキャンセルできないとする条項や、平均的な損害をこえるキャンセル料は無効になりえます。支払いが遅れたときの遅延損害金は、年14.6％をこえる部分が無効です（大阪府の解説）。</p>'
  + mamoru('勧誘のときに言われたことを、日付つきでメモに残す。広告の画面は写真に撮っておく。') +
  f'<p class="src">{src("osaka_keiyaku")}</p>', M),
 sec('kakunin', 'ネット注文の最終確認画面', '<p class="point">2022年6月1日から、ネット通販の申し込みの最後の画面には、分量、値段（送料をふくむ）、支払いの時期と方法、届く時期、やめ方などを表示することが義務になりました（特定商取引法）。</p>'
  '<p>この画面の表示が事実とちがったり、必要なことが書かれていなかったりして、まちがえて申し込んだときは、申し込みを取り消せる場合があります。</p>'
  + mamoru('注文を確定する前の画面を写真に撮っておく。定期購入だと気づいたら、すぐに188に相談する。') +
  f'<p class="src">{src("caa_teiki", "kokusen_teiki")}</p>', M),
 sec('kouben', 'クレジットの分割払い：支払いを止められることがある', '<p class="point">商品が届かない、サービスが受けられないなど、お店に払わなくてよい理由があるときは、その理由がなくなるまで、カード会社への支払いを止められる場合があります（支払停止の抗弁）。</p>'
  '<p>割賦販売法が使えるのは「2か月以上にわたり、かつ3回以上に分ける」分割払いです。カード会社から書面を取り寄せて出します。お店との話し合いは別に必要です（杉並区立消費者センター）。</p>'
  + mamoru('高い買い物を一括払いにするか分割にするかで、守られ方が変わることがあります。くわしい条件は、カード会社か188で確かめる。') +
  f'<p class="src">{src("suginami_kouben")}</p>', M),
 sec('karisugi', '借りすぎを止めるしくみ', '<p class="point">貸金業者（消費者金融など）からの借入れは、年収の3分の1までです（総量規制、2010年6月18日から）。銀行からの借入れや住宅ローンなどは対象外です（金融庁）。</p>'
  '<p>日本貸金業協会には、自分の意思で借入れを止める「貸付自粛制度」があり、借金の整理のしかたや、貸金業者とのもめごとの相談も受けています。</p>'
  + mamoru('返せないと感じたら、新しく借りて返す前に、貸金業相談・紛争解決センター（0570-051-051、平日9時〜17時）か、法テラスに相談する。') +
  f'<p class="src">{src("fsa_kashikin", "jfsa")}</p>', M),
 sec('yokin', '銀行が破綻したとき：預金保険', '<p class="point">銀行などが破綻しても、利息のつかない「決済用預金」は全額、ふつうの預金は1つの金融機関ごとに1人あたり元本1,000万円までとその利息が守られます。外貨預金は対象外です（預金保険機構）。</p>'
  + mamoru('1つの銀行に1,000万円をこえて預けるときは、この上限を知っておく。外貨預金は守られる対象に入らない。') +
  f'<p class="src">{src("dic")}</p>', M),
 sec('shoken', '証券会社が破綻したとき：分別管理と投資者保護基金', '<p class="point">証券会社は、預かったお金や株を自分の財産と分けて管理することが法律で決まっています（分別管理）。それでも返せないときは、投資者保護基金が1人1,000万円まで補償します（金融庁）。</p>'
  + why('ただし、株や投資信託の値下がりで出た損は補償されません。守られるのは「預けた物がなくなること」で、「値段が下がること」ではありません。') +
  f'<p class="src">{src("fsa_jipf")}</p>', M),
 sec('hokenhogo', '保険会社が破綻したとき：契約者保護機構', '<p class="point">生命保険会社が破綻しても、契約はほかの会社などに引きつがれます。破綻したときの責任準備金の90％までが原則として守られますが、保険金が90％出るとはかぎりません（生命保険文化センター）。</p>'
  '<p>約束した利回り（予定利率）が引き下げられることがあり、貯蓄の性格が強い保険ほど減りやすいとされています。</p>'
  + mamoru('保険料は払い続けないと契約が続かない。破綻のあとすぐの解約は、上乗せで差し引かれることがある。') +
  f'<p class="src">{src("jili_hogo")}</p>', M),
 sec('kyusai', '詐欺のあと：振り込め詐欺救済法', '<p class="point">詐欺で振り込んだお金が、相手の口座にまだ残っていれば、口座が止められ、残ったお金が「被害回復分配金」として被害を受けた人に分けられることがあります（金融庁）。</p>'
  '<p>SNS型投資詐欺やロマンス詐欺も対象です。犯人がすでに引き出していると、支払いは受けられません。申し込みの期間は決まっていて（30日以上）、過ぎると受け取れません。支払いまでは6か月以上かかることが多く、全額は戻らないこともあります。</p>'
  + mamoru('気づいたらすぐに、警察（110番か近くの警察署）と、振り込んだ先の銀行に連絡する。手続きの公告は預金保険機構のサイトでも確かめられます。') +
  f'<p class="src">{src("fsa_kyusai")}</p>', M),
 sec('stema', '広告と分からない広告は違反', '<p class="point">2023年10月1日から、広告なのに広告と分からない表示（ステルスマーケティング）は、景品表示法の違反です。規制されるのは、表示の中身を決めた広告主です（消費者庁）。</p>'
  + mamoru('インフルエンサーのおすすめでも、広告主が中身にかかわっていれば「広告」「PR」の表示が必要です。表示がないのに不自然にほめている投稿は、まず疑ってみる。') +
  f'<p class="src">{src("caa_stema")}</p>', M),
 sec('data', '自分の情報を止めてもらう', '<p class="point">2022年4月1日から、会社が自分の個人情報を使う必要がなくなったときや、自分の権利や利益が害されるおそれがあるときなどに、使うのをやめることや消すことを求められるようになりました（個人情報保護委員会）。</p>'
  + mamoru('止めてと言ったのにダイレクトメールが届き続けるときは、その会社に利用停止や消去を求められます。') +
  f'<p class="src">{src("ppc")}</p>', M),
 sec('soudan', '困ったときの相談先', '<p class="point">払う前でも、払ったあとでも、ひとりで抱えずに相談できます。</p>'
  '<ul><li><b>188</b>（消費者ホットライン）：近くの消費生活センターにつながります。契約、解約、定期購入など。</li>'
  '<li><b>#9110</b>（警察相談専用電話）：詐欺の疑いがあるとき。急ぐときは110番。</li>'
  '<li><b>0570-016811</b>（金融庁 金融サービス利用者相談室、平日10時〜17時）：銀行、保険、投資、貸金など。</li>'
  '<li><b>0570-050588</b>（金融庁 詐欺的な投資に関する相談ダイヤル、平日10時〜17時）：あやしい投資の誘い。</li>'
  '<li><b>0570-051-051</b>（日本貸金業協会 貸金業相談・紛争解決センター、平日9時〜17時）：借金、返済、貸付自粛。</li>'
  '<li><b>0570-078374</b>（法テラス・サポートダイヤル、平日9時〜21時、土曜9時〜17時）：法律のもめごとの相談先の案内。</li></ul>'
  f'<p class="src">{src("fsa_soudan", "fsa_sagi", "jfsa", "houterasu")}</p>', M),
 sec('ippo', '守る一歩のまとめ', '<p class="point">上の制度から、ふだんできることを短くまとめました。' + YOMI + '</p>'
  '<ul><li><b>注文の前</b>：最後の画面で、回数、2回目からの値段、やめ方を見る。写真に撮る。</li>'
  '<li><b>毎月</b>：カードと口座の明細で、手数料、リボ、続けて払っているものを見る。</li>'
  '<li><b>借りる前</b>：全部でいくら返すかを聞く。年20％をこえたら止まる。</li>'
  '<li><b>預けるとき</b>：預金は1つの銀行で元本1,000万円まで。値下がりはどこも補償しない。</li>'
  '<li><b>誘われたら</b>：その場で払わない。書面をもらう。日数のうちならやめられる。</li>'
  '<li><b>やられたら</b>：すぐ警察と銀行へ。そして188。</li></ul>'),

 # ---------- 貧富の差 ----------
 sec('hinpu', '貧富の差：日本の数字', '<p class="point">日本では、働いて得る所得（当初所得）の差は大きく、税と社会保険でかなり小さくなっています。</p>'
  '<p>所得の差の大きさを0から1で表す「ジニ係数」は、当初所得で0.5855、税と社会保険で再分配したあとの所得で0.3825でした。差が34.7％小さくなり、そのうち社会保障による分が31.6％、税による分が4.4％です（厚生労働省、令和5年調査）。同じ報告書は、当初所得のジニ係数が上がっていることに、世帯の高齢化が影響していると分析しています（年金で暮らす世帯は、働いて得る所得が少ないため）。</p>'
  '<p>真ん中の人の半分に届かない所得の人の割合（相対的貧困率）は、2021年に15.4％でした。17歳以下の子どもでは11.5％、子どもがいて大人が一人の世帯では44.5％です（貧困線は127万円。厚生労働省）。</p>'
  '<p>働き方による差もあります。2025年の月の賃金は、正社員・正職員の35万8,800円に対し、それ以外は24万1,700円で、正社員を100とすると67.4でした（厚生労働省）。</p>'
  f'<p class="src">{src("mhlw_saibunpai", "mhlw_hinkon", "mhlw_chingin")}</p>', H),
 sec('sekai_sa', '貧富の差：世界の数字', '<p class="point">世界全体では、所得の上位10％の人が、残りの90％を合わせたより多くの所得を得ており、下半分の人の所得は全体の10％未満です（World Inequality Report 2026）。</p>'
  '<p>財産（資産）ではさらに差が大きく、上位10％が世界の財産の約4分の3を持ち、下半分は約2％です（同じ報告書）。</p>'
  '<p>OECDの2018年の報告書は、加盟国の平均で、所得がいちばん低い1割の家庭に生まれた子の家系が平均の所得に届くまで、いまの動きのままなら4〜5世代かかると試算しています。</p>'
  f'<p class="src">{src("wir", "oecd_elevator")}</p>', H),
 sec('naze', 'なぜ差が広がるのか：主な説明', '<p class="point">差が広がる理由について、研究者の説明は一つではありません。主なものを並べます。どれか一つが正しいというより、国や時代によって重なり方がちがうと考える研究者が多くいます。</p>'
  '<ul><li><b>技能と教育</b>：機械やコンピューターが広がり、高い技能や教育を持つ人の仕事の価値が上がった。上位1％の話とは別に、ふつうの働き手のあいだの差の多くはここから説明できる、とする研究があります（Autor、2014年）。</li>'
  '<li><b>貿易とグローバル化</b>：安い輸入品と競う産業が集まる地域では、仕事と賃金が下がったまま、10年以上回復が遅れた、という研究があります（Autor・Dorn・Hanson、2016年）。</li>'
  '<li><b>財産が財産を生む</b>：財産から得られる収益（利子、配当、家賃など）が経済の成長より速いと、財産を持つ人に富が集まりやすい、という説明です（Piketty、2014年）。</li>'
  '<li><b>制度と政治</b>：上の説明は、税、労働組合、教育、社会保障などの制度や政治の影響を軽く見ている、という反論があります（Acemoglu・Robinson、2015年）。</li>'
  '<li><b>働き方の変化</b>：非正規や短時間の仕事が増え、仕事が高い技能と低い技能の両はしに分かれてきたことを、OECDは差の広がりの一因として挙げています（2015年）。日本では高齢化の影響も示されています（上の「日本の数字」）。</li></ul>'
  f'<p class="src">{src("autor", "adh", "piketty", "ar", "oecd_together")}</p>', H),
 sec('ronten', '差をどう考えるか：意見が分かれるところ', '<p class="point">貧富の差を「どこまで問題とし、どうするか」は、研究者や政治の立場によって意見が分かれます。このサイトはどちらかに決めず、主な考え方を並べます。</p>'
  '<ul><li><b>差が大きいと成長がにぶる</b>：OECDは、所得の下の4割が取り残されると、その人たちが学ぶ機会や技能をのばす機会が減り、国全体の経済成長がにぶると分析しています（2015年）。</li>'
  '<li><b>新しい価値を生んだ人が多く得るのは自然</b>：大きな成功をした人は、新しい商品などで社会に大きな価値を生んでおり、その収入をどこまで分け直すべきかは慎重に考えるべきだ、という考え方があります（Mankiw、2013年）。</li>'
  '<li><b>政治の力で差は変えられる</b>：差が大きくなりすぎると民主主義をおびやかしうるが、これまでも政治の行動で差は小さくなってきた、という考え方があります（Piketty、2014年）。</li></ul>'
  '<p>どの考え方にも、それを支える研究と、反対の研究があります。数字を見て、自分で考えるための材料にしてください。</p>'
  + mamoru('個人にできることとして、上の「守るしくみ」で取られすぎを防ぐこと、税と社会保険で受け取れるもの（年金、手当、医療費の負担の上限など）を知っておくことがあります。自分の場合は、市区町村の窓口や年金事務所で確かめられます。' + YOMI) +
  f'<p class="src">{src("oecd_together", "mankiw", "piketty")}</p>', H),

 sec('daiji', 'お金が本当に大事な面：暮らしのほとんどがお金を通る', '<p class="point">お金が大事と感じるのには、本当の理由があります。いまの暮らしでは、食べる、住む、移動する、学ぶ、そのほとんどがお金を通ります。</p>'
  '<p>日本銀行は、お札を人が受け取るのは「自分がほしいものを売っている人は、必ずこのお札を受け取ってくれるはずだ」という、みんなが共有する信念があるからだと説明しています。お金は、みんなが信じることで道具として働いています。</p>'
  '<p>お金が足りないこと自体が、心の余裕をうばうことも分かっています。Mani らの研究（2013年、アメリカとインド）では、収入の少ない人がお金の難しい問題を考えたあとでは、考える力のテストの点が、IQで13ポイント下がったり一晩眠らなかったりしたときと同じくらい下がりました。インドのサトウキビ農家では、同じ人が、収入の入る収穫の前より後のほうが、テストの点が高くなりました。</p>'
  + why('お金がないと本当に困るので、「お金は大事」はただの思いこみではありません。そのうえで、ここから先の項目のように、必要以上に大事だと感じさせる力も働いています。' + YOMI).replace('なぜお金が集まるの？', 'どう考えればいい？') +
  f'<p class="src">{src("boj", "mani")}</p>', D),
 sec('koukoku_hoshii', '広告が「ほしい」を育てる', '<p class="point">広告をよく見る子どもほど、1年後に、物やお金を大事にする考え（物質主義）が強くなっていた、という研究があります。</p>'
  '<p>オランダの8〜11歳の子ども466人を1年あけて2回調べた研究（2014年）では、テレビ広告をよく見ることが、広告の商品をほしがる気持ちを通して、物質主義を強めていました。</p>'
  '<p>一方で、259のグループ（のべ753の結果）をまとめた研究（2014年）では、物やお金を大事にする考えが強い人ほど、心の健康や幸せの感じ方が低い傾向がありました。研究者は、人とのつながりや、自分で決められる感じなど、心の基本的な欲求が満たされにくくなることが、その理由の一つだと分析しています。</p>'
  + why('広告は、物を買えば満たされるという見せ方をくり返します。小さいころからそれを見て育つと、「お金があれば幸せ」という考えが自然なものに感じられやすくなります。' + YOMI).replace('なぜお金が集まるの？', 'なぜそう感じるの？') +
  mamoru('広告を見て「ほしい」と思ったら、一晩おいてから決める。子どもと広告を見るときは、「これは売るための見せ方だね」と話してみる。' + YOMI) +
  f'<p class="src">{src("opree", "dittmar")}</p>', D),
 sec('kuraberu', '人とくらべると、お金がもっと大事に見える', '<p class="point">自分の収入が同じでも、近所の人の収入が高いと、幸せだと感じる度合いが下がる、という研究があります（Luttmer、2005年、アメリカ）。</p>'
  '<p>研究者は、人の満足は、自分がどれだけ持っているかだけでなく、まわりとくらべてどうかにも左右されるようだ、と述べています（ただし決定的ではなく、そう示唆されるという書き方です）。</p>'
  + why('SNSでは、人の暮らしのいちばん良いところが目に入りやすくなります。くらべる相手が増えるほど、「もっとお金が必要だ」と感じやすくなると考えられます。' + YOMI).replace('なぜお金が集まるの？', 'なぜそう感じるの？') +
  mamoru('くらべてつらくなったら、その人が見せていない部分があることを思い出す。くらべる相手を「去年の自分」にしてみる。' + YOMI) +
  f'<p class="src">{src("luttmer")}</p>', D),
 sec('fuan', '不安なときほど、お金と物にたよりやすい', '<p class="point">自分に自信が持てないときほど、持ち物で成功を示そうとする傾向がある、という研究があります（Chang・Arkin、2002年）。お金持ちになりたい気持ちの下には、安心したい、自由な時間がほしい、認められたい、という気持ちがあると考えられます。</p>'
  '<p>この研究と、お金で本当にほしいものは何かについては、<a href="yokkyu.html#nekko">人の欲求のまとめ「お金持ちになりたい」の根っこ</a>と<a href="yokkyu.html#okane">「お金は道具」</a>に、出典つきでまとめています。</p>', D),
 sec('dougu', 'お金とのつきあい方：道具として見る', '<p class="point">ここまでの研究をまとめると、お金は暮らしに本当に必要な道具であり、同時に、広告や人とのくらべあいで、必要以上に大事だと感じさせられやすいもの、といえます。' + YOMI + '</p>'
  '<ul><li><b>足りないと本当に困る</b>：すぐ使えるお金を少しずつ持つことは、心の余裕にもつながる（<a href="yokkyu.html#nekko">人の欲求のまとめ</a>）。</li>'
  '<li><b>増やすことだけが目的になると苦しくなりやすい</b>：物やお金を大事にする考えが強いほど、幸せを感じにくい傾向がある。</li>'
  '<li><b>何のためのお金かを言葉にする</b>：安心、自由な時間、だれかのため。人のために使うお金と幸せの研究は<a href="shiawase.html">幸せと脳のしくみ</a>にあります。</li></ul>', D),
 sec('kanren', 'あわせて読みたい',
  '<p class="point">お金のしくみは、ほかのページにも分けてまとめています。</p>'
  '<ul><li><a href="annai.html">はじめての副業ガイド</a>の「お金を守る知識」</li>'
  '<li><a href="mawaru.html">お金と世の中が回るしくみ</a></li>'
  '<li><a href="shinri.html">売れる仕組みと心理</a></li>'
  '<li><a href="kiki.html">お金と詐欺の危機管理</a></li>'
  '<li><a href="nagare.html">稼げる話のお金の流れ</a></li>'
  '<li><a href="majime.html">まじめな人・いい人が損をしやすいしくみ</a></li>'
  '<li><a href="katayori.html">情報のかたより</a></li>'
  '<li><a href="zeikin.html">副業の税金</a></li></ul>'),
 sec('shutten', '出典', f'<p class="point">このページの説明は、次のページを読んで書きました（{CHECKED}確認）。</p><ul>' + ''.join(f'<li>{a(*S[k])}</li>' for k in S) + '</ul>'
  '<p>研究者の名前は、出典を示すためにのせています。このページは、しくみの説明です。特定の商品やサービス、投資をすすめるものではなく、法律の判断や医療の助言でもありません。自分の場合は、上の相談先で確かめてください。</p>'),
]

FAQ = [
 ('世の中でお金が人から集まるしくみには、どんなものがありますか？', '主に、手数料、利息、定期購入やサブスクのように続けて払う契約、前払い、保険料の中の運営費、くじの売上から先に引かれる分、広告とデータ、人を誘うと得をする勧誘、詐欺があります。税金と社会保険も公的に集めるお金ですが、公共サービスや給付の形で戻るしくみです。'),
 ('クーリング・オフは何日以内ですか？', '訪問販売、電話勧誘販売、エステなどの特定継続的役務提供、訪問購入は8日以内、マルチ商法（連鎖販売取引）と、仕事を紹介すると言って講座や商品を買わせる取引は20日以内です。自分で申し込む通信販売にはクーリング・オフがありません（消費者庁）。'),
 ('銀行が破綻したら、預金はどうなりますか？', '利息のつかない決済用預金は全額、ふつうの預金は1つの金融機関ごとに1人あたり元本1,000万円までとその利息が守られます。外貨預金は対象外です（預金保険機構）。'),
 ('詐欺で振り込んだお金は戻りますか？', '相手の口座にお金が残っていれば、振り込め詐欺救済法で「被害回復分配金」として戻ることがあります。引き出されたあとは戻りません。すぐに警察と振込先の銀行に連絡してください（金融庁）。'),
 ('日本の貧富の差はどれくらいですか？', '所得の差を表すジニ係数は、働いて得る所得で0.5855、税と社会保険で再分配したあとで0.3825です（厚生労働省、令和5年調査）。相対的貧困率は2021年に15.4％でした。'),
 ('なぜお金が大事だと思うようになるのですか？', 'お金がないと本当に困るという理由に加えて、広告をよく見る子どもほど物質主義が強くなる研究（Opree ほか 2014年）や、近所の人の収入が高いと幸せを感じにくくなる研究（Luttmer 2005年）があります。物やお金を大事にする考えが強い人ほど、幸せを感じにくい傾向も分かっています（Dittmar ほか 2014年）。'),
 ('貧富の差はなぜ広がるのですか？', '技能と教育、貿易とグローバル化、財産の収益が成長より速いこと、制度と政治、働き方の変化など、いくつもの説明があり、研究者のあいだでも意見が分かれています。このページでは主な説明を出典つきで並べています。'),
]
LD = json.dumps([
 {"@context": "https://schema.org", "@type": "WebPage", "name": "お金を集めるしくみと、守るしくみ（貧富の差のしくみも）", "url": "https://hatyu21-png.github.io/okane-shikumi.html", "inLanguage": "ja",
  "description": "世の中でお金が人から集まるしくみ（手数料、利息、定期購入、前払い、保険、くじ、広告とデータ、マルチ商法、詐欺）と、日本でお金を守る制度（クーリング・オフ、消費者契約法、預金保険、投資者保護基金、振り込め詐欺救済法、相談先）、貧富の差の数字と主な説明、なぜお金が大事と思わされるのかを、公的な出典と研究つきでまとめたページ。",
  "isPartOf": {"@type": "WebSite", "name": "はじめて福業ナビ", "url": "https://hatyu21-png.github.io/"}, "dateModified": "2026-12-18",
  "citation": [u for u, _ in S.values()]},
 {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": t}} for q, t in FAQ]},
], ensure_ascii=False)
FAQ_HTML = sec('faq', 'よくある質問', '<p class="point">よく聞かれることを、短くまとめました。</p>' + ''.join(f'<h3>{q}</h3><p>{t}</p>' for q, t in FAQ))

page = f'''<!DOCTYPE html>
<html lang="ja">
<head>
{GA}<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>お金を集めるしくみと、守るしくみ（貧富の差も）｜はじめて福業ナビ</title>
<meta name="description" content="手数料、利息、リボ払い、定期購入、保険、宝くじ、広告とデータ、マルチ商法、詐欺など、世の中でお金が集まるしくみと、クーリング・オフや預金保険などお金を守る制度、貧富の差、なぜお金が大事と思わされるのかを、出典つきでまとめました。副業を始める前の守りの知識に。">
<meta name="robots" content="index,follow">
<link rel="canonical" href="https://hatyu21-png.github.io/okane-shikumi.html">
<meta property="og:type" content="article">
<meta property="og:locale" content="ja_JP">
<meta property="og:site_name" content="はじめて福業ナビ">
<meta property="og:title" content="お金を集めるしくみと、守るしくみ">
<meta property="og:url" content="https://hatyu21-png.github.io/okane-shikumi.html">
<meta property="og:description" content="お金が集まる形、守る制度、貧富の差。公的な出典つきで。">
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
<div class="title-row">{ART}<h1>お金を集めるしくみと、守るしくみ</h1></div>
<p class="lede">世の中でお金が人から集まる形と、それから自分のお金を守る日本の制度を、公的な出典つきでまとめました。貧富の差のしくみと、なぜお金が大事と思わされるのかも、数字と研究で並べています。</p>
<p class="meta">最終確認 {CHECKED} ・ 国や公的機関の資料と、研究論文をもとにしています</p>
</div></header>
<nav aria-label="ページ内の目次"><div class="in"><a href="./">トップへ</a><a href="#tesuryo">集める</a><a href="#coolingoff">守る</a><a href="#hinpu">貧富の差</a><a href="#daiji">お金が大事なわけ</a><a href="#soudan">相談先</a></div></nav>
<main>
{''.join(SECS)}{FAQ_HTML}</main>
<footer class="band"><div class="wrap"><p class="meta" style="margin:0"><a href="./">はじめて福業ナビ</a> ・ {CHECKED}更新</p></div></footer>
</body>
</html>
'''
out = os.path.join(site, 'okane-shikumi.html')
open(out, 'w', encoding='utf-8').write(page)
print('built okane-shikumi.html')
import runpy as _rp
_rp.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'simple.py'))['apply'](out)
