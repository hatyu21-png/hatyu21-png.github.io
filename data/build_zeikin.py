#!/usr/bin/env python3
"""Build zeikin.html (副業の税金のしくみと、メリット・デメリット).
Usage: python3 -I data/build_zeikin.py SITE_DIR
Every fact carries a named public source that was read, with the year of the rules it describes.
No figures unless a named source gives them. No product or service recommendations. No word "FX".
Opinions go in kangae.html (linked), not here.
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
 'nta1900': ('https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/1900.htm', '国税庁 タックスアンサーNo.1900「給与所得者で確定申告が必要な人」（令和8年4月1日現在）'),
 'nta1900qa': ('https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/1900_qa.htm', '国税庁 タックスアンサー「20万円以下の所得と還付申告」の質疑（令和8年4月1日現在）'),
 'yokohama': ('https://www.city.yokohama.lg.jp/kurashi/koseki-zei-hoken/zeikin/faq/answer2.html', '横浜市「給与以外に副収入がある場合の住民税の申告は」（2026年4月1日更新）'),
 'minato': ('https://www.city.minato.tokyo.jp/kazei/kuse/kocho/faq/zekin/109.html', '港区「給与の他に原稿料が15万円ほどありました。住民税の申告は」（2025年2月12日更新）'),
 'nta1500': ('https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/1500.htm', '国税庁 タックスアンサーNo.1500「雑所得」（令和8年4月1日現在）'),
 'tsutatsu': ('https://www.nta.go.jp/law/tsutatsu/kihon/shotoku/04/09.htm', '国税庁 所得税基本通達35-2（業務に係る雑所得の例示）'),
 'tsutatsu_kai': ('https://www.nta.go.jp/law/tsutatsu/kihon/shotoku/kaisei/221007/pdf/02.pdf', '国税庁 所得税基本通達の改正資料（令和4年10月）'),
 'kicho': ('https://www.nta.go.jp/taxes/shiraberu/shinkoku/kojin_jigyo/index.htm', '国税庁「白色申告の方の記帳・帳簿等の保存制度」'),
 'nta2210': ('https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/2210.htm', '国税庁 タックスアンサーNo.2210「必要経費の知識」（令和8年4月1日現在）'),
 'nta2072': ('https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/2072.htm', '国税庁 タックスアンサーNo.2072「青色申告特別控除」（令和8年4月1日現在）'),
 'nta2024': ('https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/2024.htm', '国税庁 タックスアンサーNo.2024「確定申告を忘れたとき」（令和8年4月1日現在）'),
 'nta3105': ('https://www.nta.go.jp/taxes/shiraberu/taxanswer/joto/3105.htm', '国税庁 タックスアンサーNo.3105「譲渡所得の対象となる資産と課税方法」（令和8年4月1日現在）'),
 'invoice': ('https://www.nta.go.jp/taxes/shiraberu/zeimokubetsu/shohi/keigenzeiritsu/pdf/0023011-048_01.pdf', '国税庁「インボイス制度 導入編」（令和8年5月）'),
 'tebiki': ('https://www.nta.go.jp/taxes/shiraberu/shinkoku/tebiki/2025/03/order6/3-6_02.htm', '国税庁 確定申告の手引き「手順6 住民税、事業税に関する事項」（令和7年分）'),
 'bunkyo': ('https://www.city.bunkyo.lg.jp/b008/p000363.html', '文京区「副業がある場合の徴収方法について」（2026年12月1日更新）'),
 'digital': ('https://www.digital.go.jp/policies/mynumber_faq_01', 'デジタル庁「よくある質問：マイナンバー制度について（総論）」Q1-6'),
 'nenkin': ('https://www.nenkin.go.jp/service/kounen/tekiyo/hihokensha1/20131022.html', '日本年金機構「複数の事業所に雇用されるようになったときの手続き」（2025年12月25日更新）'),
 'mhlw': ('https://www.mhlw.go.jp/content/11201250/001503717.pdf', '厚生労働省「副業・兼業の促進に関するガイドライン」（平成30年1月策定、令和4年7月改定）'),
 'koumuin': ('https://www.cas.go.jp/jp/gaiyou/jimu/jinjikyoku/files/kengyou_qa.pdf', '内閣人事局・人事院「一般職の国家公務員の兼業について（Q&A集）」（令和6年6月）'),
}
def src(*keys): return '出典：' + '、'.join(a(*S[k]) for k in keys)

style += '''
/* ZEIKIN: */
.steps{counter-reset:st;list-style:none;padding:0;margin:8px 0 14px}
.steps>li{counter-increment:st;position:relative;padding:10px 12px 10px 52px;margin:0 0 10px;background:var(--panel);border-radius:6px}
.steps>li::before{content:counter(st);position:absolute;left:12px;top:10px;width:28px;height:28px;border-radius:50%;background:var(--sun);color:var(--ink);font-weight:700;text-align:center;line-height:28px}
.steps>li b{display:block;margin-bottom:2px}
.myth{margin:0 0 14px;border:2px solid var(--line,#d8dee6);border-radius:8px;overflow:hidden}
.myth .say{margin:0;padding:10px 12px;background:var(--sunsoft)}
.myth .say::before{content:"よく聞く話　";font-weight:700}
.myth .fact{margin:0;padding:10px 12px}
.myth .fact::before{content:"実際は　";font-weight:700;color:var(--slate)}
.myth .src{margin:0;padding:0 12px 10px}
.pc{display:grid;grid-template-columns:1fr 1fr;gap:12px}
@media(max-width:600px){.pc{grid-template-columns:1fr}}
.pc>div{background:var(--panel);border-radius:6px;padding:10px 12px}
.pc h3{margin-top:0}
.why{margin:0 0 12px;padding:10px 12px;border-left:4px solid var(--slate);background:var(--panel)}
.why b{display:block;margin-bottom:4px}
.iken{margin:0 0 12px;padding:10px 12px;border:2px dashed var(--slate);border-radius:8px}
.src{font-size:15px;margin:6px 0 14px}
.title-row{display:flex;align-items:center;gap:16px}
.title-row h1{margin:0}
.title-art{flex:none;width:72px;height:72px}
@media(max-width:600px){.title-row{gap:12px}.title-art{width:52px;height:52px}}
'''
_K = 'stroke="var(--ink)" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round"'
ART = (f'<svg class="title-art" viewBox="0 0 64 64" aria-hidden="true" focusable="false"><circle cx="32" cy="32" r="31" fill="var(--sky1)"/>'
       f'<path d="M20 12 H38 L46 20 V52 H20 Z" fill="#fff" {_K}/><path d="M38 12 V20 H46" fill="none" {_K}/>'
       f'<path d="M25 28 H41 M25 35 H41 M25 42 H34" stroke="var(--ink)" stroke-width="2" stroke-linecap="round"/>'
       f'<circle cx="44" cy="46" r="8" fill="var(--sun)" {_K}/><path d="M44 42 V50 M41 44.5 H47 M41 47.5 H47" stroke="var(--ink)" stroke-width="1.8" stroke-linecap="round"/></svg>')

def sec(sid, title, body):
    return f'<section class="band sec" id="{sid}"><div class="wrap">\n<h2>{title}</h2>\n{body}\n</div></section>\n'
def why(t): return f'<div class="why"><b>なぜそうなるの？</b>{t}</div>'
def myth(say, fact, *keys): return f'<div class="myth"><p class="say">{say}</p><p class="fact">{fact}</p><p class="src">{src(*keys)}</p></div>'

SECS = [
 sec('ichigen', 'ひとことで：副業の税金は「2つの申告」', '<p class="point">副業の税金は、国に納める所得税（確定申告）と、住んでいる市区町村に納める住民税（住民税の申告）の2つで考えます。</p>'
  '<ul><li><b>見るのは「所得」</b>：売上そのものではなく、売上から経費を引いた額です（国税庁 No.1500、No.2210）。</li>'
  '<li><b>所得税</b>：会社員で給与を1か所から受け取っている人は、給与以外の所得が年20万円を超えると確定申告が必要です（国税庁 No.1900）。</li>'
  '<li><b>住民税</b>：所得税の「20万円」は住民税には当てはまりません。金額にかかわらず申告が必要と市区町村は案内しています（横浜市、港区）。</li></ul>'
  '<p>決まりは毎年のように変わります。このページの説明には、もとにしたページの年を書いています。自分の場合は、国税庁のページ、税務署、住んでいる市区町村の住民税の窓口、税理士で確かめてください。</p>'
  f'<p class="src">{src("nta1900", "nta1500", "nta2210", "yokohama", "minato")}</p>'),
 sec('steps', '副業の税金を、順番に見る', '<p class="point">「どんな副業か」→「所得はいくらか」→「所得税」→「住民税」→「期限」の順に見ると迷いにくくなります。</p>'
  '<ol class="steps">'
  '<li><b>どんな副業かを見る</b>アルバイトなど雇われて給料をもらう副業は「給与所得」です。原稿料や、自分で仕事を受けて得るお金は、多くの場合「雑所得」で、事業といえる程度なら「事業所得」です（国税庁 No.1500、所得税基本通達35-2）。</li>'
  '<li><b>所得を出す</b>売上（収入）から、その仕事のためにかかった経費を引きます。これが所得です（国税庁 No.1500、No.2210）。</li>'
  '<li><b>所得税：確定申告が要るか見る</b>給与を1か所から受け取り、年末調整を受けている人は、給与以外の所得の合計が20万円を超えると確定申告が必要です。給与を2か所以上から受け取っている人は、年末調整されない給与と給与以外の所得の合計が20万円を超えると必要です（給与が少ない場合などの例外あり）。給与の年収が2,000万円を超える人も必要です（国税庁 No.1900、令和8年4月1日現在）。</li>'
  '<li><b>住民税：申告する</b>住民税は、所得の多少にかかわらず、給与とあわせて計算します。確定申告をした人は、住民税の申告もしたことになります。確定申告をしない人は、市区町村に住民税の申告をします（横浜市、2026年4月1日更新）。</li>'
  '<li><b>期限を守る</b>確定申告の期限は翌年の3月15日です（国税庁 No.2072）。期限を過ぎると、無申告加算税と延滞税がかかることがあります（国税庁 No.2024）。</li>'
  '</ol>'
  + why('会社員の所得税は、ふつうは会社の年末調整で終わります。会社が知らない副業の所得は、年末調整に入っていません。だから、一定の額をこえたら自分で確定申告をするしくみです。住民税は所得税とは別の決まりで、少額でも合算して計算するため、20万円以下でも申告がいります（国税庁 No.1900、横浜市）。') +
  f'<p class="src">{src("nta1900", "nta1500", "tsutatsu", "nta2210", "yokohama", "nta2072", "nta2024")}</p>'),
 sec('kubun', '雑所得と事業所得のちがい', '<p class="point">副業の多くは「雑所得」です。事業所得になるかどうかは、活動の中身と、帳簿をつけて残しているかで判断されます。</p>'
  '<ul><li><b>判断のものさし</b>：国税庁の通達は、その活動が「社会通念上事業と称するに至る程度」で行われているかどうかで判定するとしています（所得税基本通達35-2）。</li>'
  '<li><b>帳簿の保存</b>：取引を帳簿に記録して保存していない場合は、原則として事業所得ではなく雑所得になると書かれています（収入が300万円を超え、事業と認められる事実がある場合を除く）（所得税基本通達35-2）。</li>'
  '<li><b>収入が少ない場合</b>：例年、収入が300万円以下で、主な収入の10%未満のときなどは、一件ずつ判断するとされています（国税庁 通達改正資料、令和4年10月）。</li>'
  '<li><b>赤字のとき</b>：雑所得の赤字は、給与など他の所得と差し引き（損益通算）できません（国税庁 No.1500、令和8年4月1日現在）。</li>'
  '<li><b>青色申告の控除</b>：青色申告特別控除（65万円・55万円・10万円）は、事業所得や不動産所得などについての決まりです。65万円と55万円には、複式簿記や期限内の申告などの条件があります（国税庁 No.2072、令和8年4月1日現在）。</li></ul>'
  f'<p class="src">{src("tsutatsu", "tsutatsu_kai", "nta1500", "nta2072")}</p>'),
 sec('keihi', '経費になるもの、ならないもの', '<p class="point">経費になるのは、その仕事のために使ったお金です。生活のためのお金は経費になりません。</p>'
  '<ul><li><b>経費になる</b>：売るものの仕入れなど、収入を得るために直接かかった費用と、その年の販売費、一般管理費など仕事の費用です。</li>'
  '<li><b>経費にならない</b>：生活のための費用（家事費）です。</li>'
  '<li><b>半分仕事、半分生活のもの</b>：家賃や電気代のように、生活と仕事の両方に使うもの（家事関連費）は、取引の記録などで、仕事に直接必要だった部分をはっきり分けられる場合に、その部分だけが経費になります。</li></ul>'
  f'<p class="src">{src("nta2210")}</p>'),
 sec('hozon', '帳簿と書類を残す', '<p class="point">お金の出入りの記録とレシートなどの書類は、あとで説明できるように残しておきます。</p>'
  '<ul><li>事業所得などがある人は、白色申告でも記帳と帳簿の保存が必要です。確定申告が要らない人も含みます（国税庁）。</li>'
  '<li>令和4年からは、前々年の業務に係る雑所得の収入が300万円を超える人は、その仕事の現金や預金の取引などの書類を5年間保存することになりました（国税庁）。</li></ul>'
  + why('記録があると、どの収入にどの経費がかかったかを、自分でも税務署にも説明できます。帳簿を残しているかどうかは、事業所得かどうかの判断にも使われます（所得税基本通達35-2）。') +
  f'<p class="src">{src("kicho", "tsutatsu")}</p>'),
 sec('juminzei', '住民税の納め方', '<p class="point">副業の所得にかかる住民税の納め方は、所得の種類によって決まり方がちがいます。</p>'
  '<ul><li><b>給与の副業</b>：アルバイトなど給与所得の住民税は、給与から差し引かれます（国税庁 確定申告の手引き、令和7年分）。</li>'
  '<li><b>給与以外の副業</b>：雑所得などの住民税は、確定申告書の第二表で「特別徴収（給与から差し引く）」か「自分で納付」を選べます（65歳未満の場合）（国税庁 確定申告の手引き、令和7年分）。</li>'
  '<li><b>選んでも、そのとおりにならない場合</b>：「自分で納付」を選んでも、計算の結果や申告の内容によっては、給与から差し引く形になる場合があると文京区は案内しています（2026年12月1日更新）。</li></ul>'
  '<p>納め方を変えても、住民税の額は変わりません（文京区）。会社の副業のルールは、税金とは別に、先に確かめておきます（下の「メリットとデメリット」）。</p>'
  f'<p class="src">{src("tebiki", "bunkyo")}</p>'),
 sec('invoice', '消費税とインボイス', '<p class="point">インボイスの登録は、するかしないかを自分で決められます。登録すると、消費税の申告が必要になります。</p>'
  '<ul><li>個人の場合、前々年の課税売上高が1,000万円以下なら、消費税の申告がいらない「免税事業者」です。</li>'
  '<li>インボイスの登録を受けるかどうかは、事業者の任意です。</li>'
  '<li>登録を受けると課税事業者になり、登録日からの売上について、消費税の申告が必要です。</li>'
  '<li>インボイスを機に免税事業者から課税事業者になった人には、納める消費税を売上の消費税の2割にできる特例があります。令和5年10月1日から令和8年9月30日までの日をふくむ期間が対象です（そのほかの条件もあります）。</li></ul>'
  '<p>登録するかどうかは、取引先との関係でも変わります。国税庁の資料や税務署で確かめてから決めます。</p>'
  f'<p class="src">{src("invoice")}</p>'),
 sec('hoken', '社会保険と働く時間（雇われる副業）', '<p class="point">2か所以上で雇われて働くと、社会保険の届け出や、働く時間の合算が関わってきます。</p>'
  '<ul><li><b>社会保険</b>：2か所以上の会社で健康保険・厚生年金保険に入ることになったら、10日以内に本人が「被保険者所属選択・二以上事業所勤務届」を日本年金機構に出します。保険料は、それぞれの給料を合計した額をもとに決まります（日本年金機構、2025年12月25日更新）。</li>'
  '<li><b>働く時間</b>：雇われて働く場合、ちがう会社で働いた時間も、労働基準法では合算して考えます（厚生労働省ガイドライン、労働基準法38条）。</li>'
  '<li><b>雇用保険</b>：週の時間が短い仕事をいくつか掛け持ちしている人は、雇用保険の対象にならない場合があります（厚生労働省ガイドライン）。</li></ul>'
  f'<p class="src">{src("nenkin", "mhlw")}</p>'),
 sec('meritto', '副業のメリットとデメリット', '<p class="point">国のガイドラインは、副業の良い面と、気をつける面の両方を挙げています。</p>'
  '<div class="pc"><div><h3>メリット（働く人）</h3><ul><li>会社をやめずに、別の仕事ができる。</li><li>スキルや経験が身につき、自分でキャリアをつくれる。</li><li>収入が増えることがある。</li><li>自分がやりたいことに取り組める。</li><li>将来の起業や転職の準備を、少ない危険で試せる。</li></ul></div>'
  '<div><h3>デメリット・気をつけること</h3><ul><li>働く時間が長くなりやすく、時間と健康を自分でも管理する必要がある。</li><li>本業の仕事に集中する義務、会社の秘密を守る義務、本業と競合しない義務に気をつける。</li><li>掛け持ちの短い仕事では、雇用保険の対象外になる場合がある。</li><li>税金の申告（このページの上の節）を自分でする手間がある。</li></ul></div></div>'
  '<p><b>会社のルール</b>：ガイドラインは、副業を原則として認める方向を示しています。会社が制限できるのは、働きすぎで本業に支障が出る、会社の秘密がもれる、本業と競合する、会社の名誉や信用をそこなう、といった場合です。会社への届け出が必要なこともあるので、就業規則を先に確かめます（厚生労働省ガイドライン、令和4年7月改定）。</p>'
  '<p><b>公務員</b>：国家公務員の兼業は、国家公務員法で制限されていて、許可などが必要です（内閣人事局・人事院、令和6年6月）。</p>'
  f'<p class="src">{src("mhlw", "koumuin")}</p>'),
 sec('uwasa', 'よく出回っている話と、実際', '<p class="point">ネットでよく見る税金の話を、国税庁や市区町村などの元のページと見くらべました。</p>'
  + myth('副業が20万円以下なら、何もしなくていい。',
         '所得税の確定申告は要らない場合があります。でも住民税は、金額にかかわらず申告が必要と市区町村は案内しています。また、20万円は売上ではなく、売上から経費を引いた「所得」で見ます。', 'nta1900', 'yokohama', 'minato', 'nta1500')
  + myth('20万円以下の副業は、医療費控除などで確定申告するときも書かなくていい。',
         '国税庁は、20万円以下の決まりは「申告しなくてよい場合」の決まりで、申告するときに書かなくてよいという決まりではないとしています。医療費控除の還付申告などをするときは、その所得もあわせて申告します。', 'nta1900qa')
  + myth('副業で赤字を出せば、給料の税金が戻ってくる。',
         '副業の多くがあたる雑所得の赤字は、給与などほかの所得と差し引きできません。事業所得になるかどうかは、活動が事業といえる程度かと、帳簿を残しているかで判断されます。', 'nta1500', 'tsutatsu')
  + myth('開業届を出せば、事業所得になる。',
         '国税庁の通達が判定のものさしとして書いているのは、活動が「社会通念上事業と称するに至る程度」かどうかと、帳簿書類の保存です。届け出を出したかどうかで決まる、とは書かれていません。', 'tsutatsu')
  + myth('家のものは、なんでも経費にできる。',
         '生活のための費用は経費になりません。家賃や電気代のように生活と仕事の両方に使うものは、仕事に直接必要だった部分をはっきり分けられる場合に、その部分だけが経費になります。', 'nta2210')
  + myth('マイナンバーで、副業が会社にばれる。',
         'デジタル庁は、マイナンバー制度で副業の事実が新たに分かるものではないと答えています。一方で、会社に届く住民税の通知には前の年の給与の合計が書かれるため、以前から副業が推測されることはあったとも書いています。', 'digital')
  + myth('住民税を「自分で納付」にすれば、会社には何も分からない。',
         '選べるのは、給与以外の所得の住民税の納め方です。アルバイトなど給与の副業の住民税は、給与から差し引かれます。また「自分で納付」を選んでも、給与から差し引く形になる場合があります。会社のルールは先に確かめるのが安全です。', 'tebiki', 'bunkyo', 'mhlw')
  + myth('インボイスに登録しないと、副業はできない。',
         '登録を受けるかどうかは事業者の任意です。登録すると課税事業者になり、消費税の申告が必要になります。', 'invoice')
  + myth('フリマアプリで売ったお金には、全部税金がかかる。',
         '家具、食器などの台所用品、通勤用の自動車、衣服など、生活に使っていた物を売った所得には、所得税がかかりません。ただし、貴金属、宝石、書画、骨とうなどで、1個（1組）30万円を超えるものは除かれます。仕事として仕入れて売る場合は、この扱いに当たるか税務署などで確かめます。', 'nta3105')
  + myth('少しの額なら、申告しなくても大丈夫。',
         '申告が必要なのに期限を過ぎると、無申告加算税と延滞税がかかることがあります。税務署から調査の連絡が来る前に自分で申告した場合は5%、調査のあとなどは15%（50万円を超える部分などはもっと高い率）です。', 'nta2024')
  + myth('会社は副業を禁止できない（または、いつでも禁止できる）。',
         '国のガイドラインは、副業を原則として認める方向を示しつつ、本業に支障が出る、秘密がもれる、本業と競合する、会社の信用をそこなう場合は制限できるとしています。どちらか一方だけではありません。', 'mhlw')
  + f'<p>ここに書いた決まりの年は、それぞれの出典にあります。決まりは変わるので、申告の前に国税庁のページや税務署で確かめてください。</p>'),
 sec('tashikame', '自分の場合を確かめる', '<p class="point">このページは、しくみの説明です。自分の場合は、決まりを出しているところで確かめます。</p>'
  '<ul><li><b>所得税・確定申告</b>：国税庁のタックスアンサー、住所地の税務署、国税の電話相談センター（相談先は<a href="annai.html#help">ガイドの相談先</a>にあります）。</li>'
  '<li><b>住民税</b>：住んでいる市区町村の住民税の窓口。納め方や申告のしかたは、市区町村ごとに案内があります。</li>'
  '<li><b>社会保険</b>：日本年金機構、勤め先の担当。</li><li><b>会社のルール</b>：勤め先の就業規則。</li>'
  '<li><b>むずかしい場合</b>：税理士。</li></ul>'
  '<p>このページは、特定の商品やサービスをすすめるものではありません。</p>'),
 sec('iken', '運営者の考え（ひとりの意見）', '<div class="iken"><p>このサイトの運営者は、年金や長生きへの不安から、投資や副業へと人が向かう流れについて考えています。その考えは<a href="kangae.html">「運営者の考え」</a>の1「「2000万円足りない」とNISAは、投資へ向かわせる仕組みだと思う」にあります。</p><p>これは運営者ひとりの意見です。このページの事実の説明とは分けています。</p></div>'),
 sec('shutten', '出典', '<p class="point">このページの説明は、次の公的な機関のページを読んで書きました（' + CHECKED + '確認）。</p><ul>' + ''.join(f'<li>{a(u, t)}</li>' for u, t in S.values()) + '</ul>'),
]

FAQ = [
 ('会社員の副業は、いくらから確定申告が必要ですか？', '給与を1か所から受け取り、年末調整を受けている人は、給与以外の所得（売上から経費を引いた額）の合計が年20万円を超えると確定申告が必要です（国税庁 No.1900、令和8年4月1日現在）。'),
 ('副業が20万円以下なら、住民税の申告はいりませんか？', '住民税は所得の多少にかかわらず合算して計算するため、申告が必要と市区町村は案内しています（横浜市、港区）。確定申告をした場合は、住民税の申告もしたことになります。'),
 ('副業の赤字は、給料と差し引きできますか？', '雑所得の赤字は、給与など他の所得と損益通算できません（国税庁 No.1500）。'),
 ('インボイスの登録は必要ですか？', '登録を受けるかどうかは事業者の任意です。登録すると課税事業者になり、消費税の申告が必要になります（国税庁「インボイス制度 導入編」令和8年5月）。'),
 ('副業のメリットとデメリットは何ですか？', '厚生労働省のガイドラインは、会社をやめずに別の仕事ができる、スキルや経験が身につく、収入が増えることがある、などをメリットに、働く時間が長くなりやすい、秘密保持や競業避止に気をつける必要がある、などを留意点に挙げています。'),
]
LD = json.dumps([
 {"@context": "https://schema.org", "@type": "WebPage", "name": "副業の税金のしくみと、メリット・デメリット", "url": "https://hatyu21-png.github.io/zeikin.html", "inLanguage": "ja",
  "description": "副業の所得税（確定申告）と住民税のしくみ、雑所得と事業所得、経費、帳簿、インボイス、社会保険、メリットとデメリット、よく出回っている税金の話と実際を、国税庁などの出典つきで説明するページ。",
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
<title>副業の税金のしくみと、メリット・デメリット｜はじめて副業ナビ</title>
<meta name="description" content="副業の確定申告と住民税のしくみを順番に。雑所得と事業所得、経費、帳簿、インボイス、社会保険、メリットとデメリット、ネットでよく見る税金の話と実際を、国税庁などの出典つきでやさしく説明します。">
<meta name="robots" content="index,follow">
<link rel="canonical" href="https://hatyu21-png.github.io/zeikin.html">
<meta property="og:type" content="article">
<meta property="og:locale" content="ja_JP">
<meta property="og:site_name" content="はじめて副業ナビ">
<meta property="og:title" content="副業の税金のしくみと、メリット・デメリット">
<meta property="og:url" content="https://hatyu21-png.github.io/zeikin.html">
<meta property="og:description" content="確定申告と住民税、経費、インボイス、よく出回っている話と実際。国税庁などの出典つきで。">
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
<div class="title-row">{ART}<h1>副業の税金のしくみと、メリット・デメリット</h1></div>
<p class="lede">副業をするときの税金（確定申告と住民税）を順番に。メリットとデメリット、ネットでよく見る税金の話と実際も、国税庁などの出典つきでまとめました。</p>
<p class="meta">最終確認 {CHECKED} ・ 決まりは変わります。自分の場合は国税庁、税務署、市区町村、税理士で確かめてください</p>
</div></header>
<nav aria-label="ページ内の目次"><div class="in"><a href="./">トップへ</a><a href="annai.html#start">始める前に</a><a href="mawaru.html">世の中のしくみ</a></div></nav>
<main>
{''.join(SECS)}{FAQ_HTML}</main>
<footer class="band"><div class="wrap"><p class="meta" style="margin:0"><a href="./">はじめて副業ナビ</a> ・ {CHECKED}更新</p></div></footer>
</body>
</html>
'''
open(os.path.join(site, 'zeikin.html'), 'w', encoding='utf-8').write(page)
print('built zeikin.html')
import runpy as _rp
_rp.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'simple.py'))['apply'](os.path.join(site, 'zeikin.html'))
