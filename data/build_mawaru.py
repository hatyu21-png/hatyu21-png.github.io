#!/usr/bin/env python3
"""Build mawaru.html (お金と世の中が回るしくみ). How money moves between households, companies, banks and government, with reasons and sources.
Usage: python3 -I data/build_mawaru.py SITE_DIR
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
CHECKED = '2026年12月15日'
def a(u, t): return f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'

S = {
 'digital': ('https://www.digital.go.jp/resources/japandashboard/circular-flow/components', 'デジタル庁「日本経済の循環図で扱っている項目の説明」'),
 'fsa': ('https://www.fsa.go.jp/teach/kurashi/03.html', '金融庁 子ども向けパンフレット「くらしと金融」'),
 'jflec': ('https://j-flec.go.jp/wpimages/uploads/%E5%88%86%E5%89%B2%E7%89%88_%E7%89%B9%E5%88%A5%E7%B7%A8_%E9%87%91%E8%9E%8D%E3%81%AE%E5%BD%B9%E5%89%B2%EF%BC%88932KB%EF%BC%89.pdf', '金融経済教育推進機構（J-FLEC）「特別編：金融の役割」'),
 'mof': ('https://www.mof.go.jp/tax_policy/publication/brochure/zeisei0507/01.htm', '財務省「もっと知りたい税のこと」（令和5年7月）第1章'),
 'boj_note': ('https://www.boj.or.jp/about/education/oshiete/money/c04.htm', '日本銀行「お札はどのようにして日本銀行から世の中に送り出されるのですか？」'),
 'boj_ms': ('https://www.boj.or.jp/about/education/oshiete/statistics/h07.htm', '日本銀行「「マネーストック」とは何ですか？」'),
 'boj_ff': ('https://www.boj.or.jp/about/education/oshiete/statistics/h10.htm', '日本銀行「「資金循環統計」とは何ですか？」'),
 'boj_rate': ('https://www.boj.or.jp/about/education/oshiete/seisaku/b28.htm', '日本銀行「金融政策はどのように景気や物価に影響するのですか？」'),
 'boj_mopo': ('https://www.boj.or.jp/mopo/outline/index.htm', '日本銀行「金融政策の概要」'),
 'boj_kids': ('https://www.boj.or.jp/z/kids/book.html', '日本銀行「にちぎん☆キッズ」'),
 'mhlw': ('https://www.mhlw.go.jp/content/12602000/000815636.pdf', '厚生労働省「社会保障教育モデル授業副教材（案）」（2021年4月1日）'),
 'mhlw_edu': ('https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/hokabunya/shakaihoshou/kyouiku', '厚生労働省「社会保障教育」'),
 'boj_payoff': ('https://www.boj.or.jp/about/education/oshiete/pfsys/e28.htm', '日本銀行「ペイオフとは何ですか？」'),
 'meti_dpf': ('https://www.meti.go.jp/press/2022/12/20221222005/20221222005.html', '経済産業省「特定デジタルプラットフォームの透明性及び公正性についての評価」（2022年12月22日）'),
 'rakuten': ('https://www.rakuten.co.jp/ec/plan/', '楽天市場「出店プラン・料金」'),
 'mercari': ('https://help.jp.mercari.com/guide/articles/usage_fee/', 'メルカリ ガイド「販売手数料について」'),
 'apple': ('https://developer.apple.com/jp/support/payment-options-on-the-app-store-in-japan/', 'Apple Developer「日本のApp Storeにおける決済オプション」'),
 'jalan': ('https://www.city.ise.mie.jp/_res/projects/default_project/_page_/001/017/846/semina-siryou.pdf', 'リクルート「宿泊税に関するセミナー」資料（2025年12月11日、伊勢市掲載）'),
 'crowdworks': ('https://crowdworks.jp/p-journal/archives/1802/', 'クラウドワークス「システム利用料について」'),
 'coconala': ('https://coconala.com/news/226', 'ココナラ「出品者手数料の変更について」（2018年2月21日）'),
 'ubereats': ('https://merchants.ubereats.com/jp/ja/pricing/', 'Uber Eats レストランパートナー「価格設定」'),
 'kakaku': ('https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100YBGN.pdf', 'カカクコム「有価証券報告書」（2026年3月期、2026年6月17日提出）'),
 'caa_af': ('https://www.cao.go.jp/consumer/iinkai/2022/367/doc/20220303_shiryou1.pdf', 'アフィリエイト広告等に関する検討会「報告書」（2022年2月15日）'),
 'meti_cl': ('https://www.meti.go.jp/shingikai/mono_info_service/cashless_payment/pdf/20220318_3.pdf', '経済産業省「キャッシュレス決済の中小店舗への更なる普及促進に向けた環境整備検討会 とりまとめ 概要」（2022年3月）'),
 'daiwa': ('https://www.daiwa.jp/glossary/YST0295.html', '大和証券「金融・証券用語解説［株式売買委託手数料］」'),
}
OFFICIAL = ['boj_ff', 'boj_kids', 'boj_mopo', 'boj_ms', 'boj_note', 'boj_payoff', 'boj_rate', 'digital', 'fsa', 'jflec', 'mhlw', 'mhlw_edu', 'mof']
def src(*keys): return '出典：' + '、'.join(a(*S[k]) for k in keys)

style += '''
/* MAWARU: */
.flowfig{margin:10px 0 6px;max-width:440px}
.flowfig svg{width:100%;height:auto;display:block}
.flowfig .bx{fill:var(--paper);stroke:var(--ink);stroke-width:3}
.flowfig .bx.gov{fill:var(--sky1)}.flowfig .bx.home{fill:var(--sunsoft)}.flowfig .bx.co{fill:var(--grass)}.flowfig .bx.bank{fill:var(--panel)}
.flowfig .bx.boj{fill:#fff;stroke-dasharray:6 4;stroke-width:2}
.flowfig .nm{font-size:17px;font-weight:700;fill:var(--ink);text-anchor:middle}
.flowfig .ar{stroke:var(--slate);stroke-width:2.5;fill:none;marker-end:url(#mw-arrow)}
.flowfig .lb{font-size:12.5px;fill:var(--ink);text-anchor:middle;paint-order:stroke;stroke:#fff;stroke-width:4px;stroke-linejoin:round}
.flowfig .sm{font-size:11.5px;fill:var(--ink);text-anchor:middle}
.why{margin:0 0 12px;padding:10px 12px;border-left:4px solid var(--slate);background:var(--panel)}
.why b{display:block;margin-bottom:4px}
.src{font-size:15px;margin:6px 0 14px}
.title-row{display:flex;align-items:center;gap:16px}
.title-row h1{margin:0}
.title-art{flex:none;width:72px;height:72px}
@media(max-width:600px){.title-row{gap:12px}.title-art{width:52px;height:52px}}
'''
_K = 'stroke="var(--ink)" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round"'
ART = (f'<svg class="title-art" viewBox="0 0 64 64" aria-hidden="true" focusable="false"><circle cx="32" cy="32" r="31" fill="var(--grass)"/>'
       f'<path d="M32 14 A18 18 0 0 1 50 32" fill="none" {_K}/><path d="M46 28 L50 32 L54 28" fill="none" {_K}/>'
       f'<path d="M32 50 A18 18 0 0 1 14 32" fill="none" {_K}/><path d="M18 36 L14 32 L10 36" fill="none" {_K}/>'
       f'<circle cx="32" cy="32" r="9" fill="var(--sun)" {_K}/><path d="M32 27 V37 M29 30 H35 M29 34 H35" stroke="var(--ink)" stroke-width="2" stroke-linecap="round"/></svg>')

FIG = '''<figure class="flowfig"><svg viewBox="0 0 340 400" role="img" aria-labelledby="mw-t mw-d">
<title id="mw-t">お金が回るしくみの図</title>
<desc id="mw-d">家計は会社に買い物の代金を払い、会社は家計に給料を払う。家計と会社は国や自治体に税金や社会保険料を納め、国や自治体は公共サービス、年金や医療の給付、補助金で返す。家計は銀行に預金し、銀行はそのお金を会社などに貸し出し、借りた側は返済と利子を払う。日本銀行はお札を出し、金利を通して物価の安定をめざす。</desc>
<defs><marker id="mw-arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 Z" fill="var(--slate)"/></marker></defs>
<rect class="bx gov" x="100" y="8" width="140" height="46" rx="6"/><text class="nm" x="170" y="37">国・自治体</text>
<rect class="bx home" x="6" y="168" width="104" height="50" rx="6"/><text class="nm" x="58" y="199">家計</text>
<rect class="bx co" x="230" y="168" width="104" height="50" rx="6"/><text class="nm" x="282" y="199">会社</text>
<rect class="bx bank" x="120" y="340" width="100" height="48" rx="6"/><text class="nm" x="170" y="370">銀行</text>
<path class="ar" d="M114 182 H224"/><text class="lb" x="170" y="176">買い物の代金</text>
<path class="ar" d="M226 206 H116"/><text class="lb" x="170" y="224">給料</text>
<path class="ar" d="M40 164 L112 60"/><path class="ar" d="M126 58 L62 162"/>
<text class="lb" x="38" y="104">税金・保険料</text><text class="lb" x="96" y="130" style="text-anchor:start">年金・サービス</text>
<path class="ar" d="M300 164 L228 60"/><path class="ar" d="M214 58 L278 162"/>
<text class="lb" x="302" y="104">税金・保険料</text><text class="lb" x="244" y="152" style="text-anchor:end">補助金など</text>
<path class="ar" d="M56 222 L128 336"/><text class="lb" x="70" y="292">預金</text>
<path class="ar" d="M214 336 L276 222"/><text class="lb" x="282" y="300">貸し出し</text>
<path class="ar" d="M296 222 L230 340"/><text class="lb" x="304" y="330">返済と利子</text>
<rect class="bx boj" x="110" y="246" width="120" height="54" rx="6"/><text class="sm" x="170" y="264">日本銀行</text><text class="sm" x="170" y="279">お札を出す</text><text class="sm" x="170" y="294">金利で物価を見守る</text>
</svg></figure>'''

def sec(sid, title, body):
    return f'<section class="band sec" id="{sid}"><div class="wrap">\n<h2>{title}</h2>\n{body}\n</div></section>\n'
def why(t): return f'<div class="why"><b>なぜそうなるの？</b>{t}</div>'

SECS = [
 sec('ichigen', '世の中どないなっとん？をひとことで', '<p class="point">人は働いて、会社は物やサービスを作り、国はみんなのお金で暮らしの土台を支える。そのあいだを、お金が回っています。</p>'
  '<ul><li><b>働く</b>：人は会社などで働き、給料を受け取ります。</li><li><b>作って売る</b>：会社は物やサービスを作って売り、その売上で給料や次の仕事のお金を払います。</li><li><b>出し合う</b>：人も会社も税金と社会保険料を出し合い、国や自治体が道路、教育、医療、年金などに使います。</li><li><b>貸し借り</b>：銀行が、余っているお金を必要な人や会社に回します。</li><li><b>見守る</b>：日本銀行が、お札を出し、物価が大きく動かないように見守ります。</li></ul>'
  '<p>下の題目を押すと、それぞれのしくみと「なぜそうなるのか」が、出典つきで開きます。</p>'
  '<p>このしくみをどう見るかについての運営者の考えは、<a href="kangae.html">「運営者の考え」</a>の15「社会の仕組みから抜け出すのは、本当は簡単だと思う」にあります（ひとりの意見です）。</p>'
  f'<p class="src">{src("fsa", "digital", "mof", "mhlw")}</p>'),
 sec('zu', 'ひと目で見る：お金の回り方', '<p class="point">お金は、家計・会社・銀行・国のあいだをぐるぐる回っています。</p>' + FIG +
  '<ul><li>家計が買い物をすると、代金は会社に入ります。会社はそのお金で給料を払います。</li><li>家計と会社は税金と社会保険料を納めます。国や自治体は、それを公共サービスや、年金・医療などの給付、補助金に使います。</li><li>家計が銀行に預けたお金は、銀行を通してお金が必要な会社や人に貸し出されます。借りた側は、返すときに利子をつけます。</li><li>日本銀行は、お札を世の中に出し、金利を通して物価が大きく動かないように見守っています。</li></ul>'
  '<p>図は、公的な機関の説明をもとに、このサイトで分かりやすく描き直したものです。海外とのお金のやりとり（輸出や輸入など）もありますが、ここでははぶいています。</p>'
  f'<p class="src">{src("fsa", "digital")}</p>'),
 sec('kyuryo', '給料と買い物：いちばん大きな輪', '<p class="point">働いて給料をもらい、それで買い物をすると、そのお金がまただれかの給料になります。</p>'
  '<p>家計は、働いた分の給料を受け取り、それを買い物（消費）と貯蓄に分けて使います。会社は、売上から給料や税金などを払い、残りが会社のもうけになります。</p>'
  + why('会社は、売上を使って新しい商品を作ったり、工場を広げたりします。売上は、そこで働く人の給料にもなります。だから、だれかの買い物は、別のだれかの給料につながっています（金融庁）。') +
  f'<p class="src">{src("fsa", "digital")}</p>'),
 sec('ginko', '銀行：余っているお金を、必要な人へ', '<p class="point">銀行は、預かったお金を、お金が必要な会社や人に貸し出すことで、お金を回しています。</p>'
  '<p>銀行のおもな仕事は三つです。</p><ul><li><b>預金</b>：人や会社からお金を預かる。</li><li><b>貸し出し</b>：工場を建てたい会社や、家を買いたい人に貸す。</li><li><b>決済</b>：振り込みや口座からの引き落としで、お金を動かす。現金を運ばずにすみます。</li></ul>'
  + why('お金が余っている人と、お金が足りない人は、別々にいます。銀行がそのあいだに立つことで、余っているお金が、必要なところに届きます。これを「金融仲介」といいます（J-FLEC）。') +
  '<p>銀行は、預かったお金の一部を払い戻しに備えて残し、残りを貸し出します。貸したお金は、借りた人の支払いを通して、また別の銀行の預金になります。これがくり返されて、世の中の預金が増えていきます。これを「信用創造」といいます（J-FLEC）。</p>'
  '<p>会社は、銀行から借りるほかに、株や債券を出して、お金を出す人から直接集めることもできます（J-FLEC、金融庁）。</p>'
  f'<p class="src">{src("jflec", "fsa")}</p>'),
 sec('kinri', '金利：お金を借りるときにかかる費用', '<p class="point">金利が下がるとお金を借りやすくなり、上がると借りにくくなります。</p>'
  '<p>お金を借りた人は、返すときに、借りた額に利子をつけて返します。その割合が金利です。</p>'
  + why('日本銀行の説明では、金利が下がると、銀行が会社や人に貸すときの金利も下がります。会社は工場や機械のお金を、人は家を買うお金を借りやすくなり、景気が上向いて、物価は上がりやすくなります。金利が上がると、その逆で、借りにくくなり、景気の行きすぎがおさえられて、物価は下がりやすくなります。') +
  '<p>金利は、借りる側にとっては払うお金、預ける側にとっては受け取るお金です。どちらの立場なのかで、金利が上がったときの意味が変わります。</p>'
  f'<p class="src">{src("boj_rate", "boj_mopo")}</p>'),
 sec('zeikin', '税金：みんなで出し合うお金', '<p class="point">税金は、みんなが使う公共サービスのお金を、広く出し合うしくみです。</p>'
  '<p>財務省は、税の役割を三つにまとめています。</p><ul><li><b>公共サービスのお金を集める</b>：年金、医療、教育、道路、警察などは、お店で売り買いするだけでは十分に用意できないため、税で費用を分け合います。</li><li><b>差をやわらげる</b>：所得税や相続税は、経済力のある人ほど負担が重くなるしくみです。社会保障とあわせて、収入や財産の差をやわらげます。</li><li><b>景気の波を小さくする</b>：景気がよいときは税収が増えて買い物の勢いをおさえ、悪いときは税収が減って暮らしを支えます。</li></ul>'
  + why('道路や警察のように、みんなが使うけれど、使った分だけ一人ずつお金をとるのが難しいものがあります。だから、税でみんなが出し合うしくみになっています（財務省）。') +
  f'<p class="src">{src("mof", "fsa")}</p>'),
 sec('hoken', '社会保険：もしものときの支え合い', '<p class="point">病気、けが、失業、長生き。だれにでも起こりうることに、みんなで保険料を出し合って備えるしくみです。</p>'
  '<p>社会保険には、年金保険、医療保険、介護保険、雇用保険、労災保険があります。病気やけがの治療、老後の年金、障害を負ったときの年金、仕事を失ったときの支えなど、一生を通じた暮らしの支えです（厚生労働省）。</p>'
  + why('こうした困りごとは、いつ、だれに起こるか分かりません。ひとりの貯金だけでは足りないこともあります。だから、多くの人が保険料を出し合い、困ったことが起きた人にお金やサービスを届ける形にしています（厚生労働省）。') +
  '<p>医療・年金・介護は、おもに保険料と税金で動いています。保険料は収入に応じて負担し、会社で働く人は、会社と本人が半分ずつ出します（厚生労働省）。給料から引かれている保険料は、このしくみに入っているお金です。</p>'
  f'<p class="src">{src("mhlw", "mhlw_edu")}</p>'),
 sec('nichigin', 'お札と日本銀行', '<p class="point">お札は、日本銀行から銀行を通って、私たちの手元に届きます。</p>'
  '<p>銀行は、日本銀行に持っている口座からお金を引き出して、お札を受け取ります。私たちは、その銀行の預金を引き出してお札を手にし、買い物や税金の支払いに使います。</p>'
  + why('お札をどれだけ出すかは、世の中でどれだけお札が必要とされているかで決まります。買い物や取引が増えると、必要なお札も増えます（日本銀行）。') +
  '<p>世の中に出回っているお金の量は「マネーストック」という数字で見ることができます。会社や個人、自治体が持っている現金や預金の合計です。家計や会社がどんなお金を持っているかは「資金循環統計」で分かります。どちらも日本銀行が公表しています。</p>'
  f'<p class="src">{src("boj_note", "boj_ms", "boj_ff")}</p>'),
 sec('bukka', '物価：お金の価値が変わるとき', '<p class="point">物価が上がり続けても、下がり続けても、暮らしは困ります。だから日本銀行は、物価の安定をめざしています。</p>'
  '<p>物価とは、いろいろな物やサービスの値段をまとめて見たものです。物価が上がり続けることをインフレ、下がり続けることをデフレといい、日本銀行はどちらも生活に困りごとをもたらすと説明しています。</p>'
  + why('人や会社は、値段を手がかりに、何を買うか、何にお金を使うかを決めています。物価が大きく動くと、その手がかりが分かりにくくなり、お金がうまく使われなくなったり、収入の分かれ方にゆがみが出たりします（日本銀行）。') +
  '<p>同じ金額のお金でも、物価が上がれば買える量は減ります。お金を守る目で見るなら、「いくら持っているか」だけでなく、「それで何が買えるか」も見ておくことが大切です。</p>'
  f'<p class="src">{src("boj_mopo", "boj_kids")}</p>'),
 sec('chukai', 'ネットの仲介手数料：場所を持つ会社のもうけ方', '<p class="point">ネットには、自分では物を作らずに、売りたい人と買いたい人を結ぶ「場所」を用意して、取引のたびに手数料を受け取る会社がたくさんあります。</p>'
  '<p>日本でよく使われる例を、手数料をだれが払うかで10の形に分けました。手数料の割合は、会社ごと、時期ごとに変わるため、ここには書いていません。</p>'
  '<ol>'
  '<li><b>ネット通販モール</b>（楽天市場、Amazon、Yahoo!ショッピングなど）：お店がモールに出店し、月々の出店料や、売上に応じた利用料などを払います。（' + a(*S['rakuten']) + '、' + a(*S['meti_dpf']) + '）</li>'
  '<li><b>フリマ</b>（メルカリなど）：品物が売れると、売れた金額の一定の割合が、出品した人の売上から引かれます。出品するだけならお金はかかりません。（' + a(*S['mercari']) + '）</li>'
  '<li><b>アプリストア</b>（App Store、Google Play）：アプリやアプリの中での課金が売れると、作った会社や人がストアに手数料を払います。（' + a(*S['apple']) + '、' + a(*S['meti_dpf']) + '）</li>'
  '<li><b>宿の予約サイト</b>（じゃらんなど）：予約サイトを通して泊まりの予約が入ると、宿が予約サイトに利用料を払います。（' + a(*S['jalan']) + '）</li>'
  '<li><b>仕事やスキルの仲介</b>（クラウドワークス、ココナラなど）：仕事のお金から手数料が引かれ、残りが働いた人に支払われます。（' + a(*S['crowdworks']) + '、' + a(*S['coconala']) + '）</li>'
  '<li><b>料理の配達</b>（Uber Eatsなど）：お店は、配達の方法に応じた手数料を払います。注文する人も、配送手数料を払うことがあります。（' + a(*S['ubereats']) + '）</li>'
  '<li><b>比べるサイト</b>（価格.comなど）：比べたあとにお店やサービスへ人を送ると、送った数や売れた数、申し込みの数に応じて、お店や会社から手数料を受け取ります。広告の収入もあります。（' + a(*S['kakaku']) + '）</li>'
  '<li><b>アフィリエイト</b>：ブログなどに広告のリンクをのせ、そこから買い物や申し込みがあると、広告を出した会社から、仲立ちの会社を通して報酬が支払われます。仲立ちの会社は、その報酬の一部などから収入を得ます。（' + a(*S['caa_af']) + '）</li>'
  '<li><b>キャッシュレス決済</b>（クレジットカード、電子マネー、QRコード決済）：お店は、カードなどで支払いを受けるたびに、決済の会社に手数料を払います。（' + a(*S['meti_cl']) + '）</li>'
  '<li><b>株の売買</b>（ネット証券など）：株を買ったり売ったりして取引が成立すると、注文した人が証券会社に手数料を払います。（' + a(*S['daiwa']) + '）</li>'
  '</ol>'
  + why('売りたい人と買いたい人が多く集まる場所ほど、どちらにとっても便利になり、さらに人が集まります。場所を持つ会社は、その一つひとつの取引から少しずつ受け取ることで、大きな収入になります。だから国は、大きなネット通販モールとアプリストアを「特定デジタルプラットフォーム」に指定し、取引条件が公正かどうかを見ています（経済産業省）。') +
  '<p>使う側から見ると、手数料は、値段の中や、売上から引かれる形でかかっていることがあります。売る側でも買う側でも、使う前に、そのサービスの公式ページで手数料のしくみを確かめておくと安心です。</p>'
  '<p>ここにのせた会社やサービスは、しくみを説明するための例です。すすめているわけではありません。</p>'),
 sec('mamoru', '守る目で見ると', '<p class="point">お金の回り方が分かると、自分のお金がどこにあって、何に左右されるかが見えてきます。</p>'
  '<ul><li><b>預けたお金</b>：銀行が破綻したとき、預金保険で守られるのは一定の額までで、それをこえる分は戻らないことがあります。くわしくは預金保険機構が案内しています（日本銀行）。</li><li><b>借りたお金</b>：借りると、利子を払う側になります。金利が上がると、払う額が増えることがあります（日本銀行）。</li><li><b>物価</b>：物価が上がると、同じお金で買えるものが減ります。</li><li><b>社会保険</b>：給料から引かれる保険料は、病気や老後、失業に備える支え合いのお金です（厚生労働省）。</li></ul>'
  '<p>増やす話の前に、守る知識を。お金を守るための具体的な知識は<a href="annai.html#mamoru">「お金を守る知識」</a>に、もうけ話のお金の流れは<a href="nagare.html">「お金の流れ」</a>に、運営者の考えは<a href="kangae.html">「運営者の考え」</a>にあります。日本の外の紛争や市場、文化は<a href="sekai.html">「世界のいま」</a>にまとめています。</p>'
  '<p>このページは、しくみの説明です。特定の商品やサービスをすすめるものではありません。</p>'
  f'<p class="src">{src("boj_payoff", "boj_rate")}</p>'),
 sec('shutten', '出典', '<p class="point">このページの説明は、次のページを読んで書きました。</p><p>公的な機関のページ（2026年12月13日確認）</p><ul>' + ''.join(f'<li>{a(*S[k])}</li>' for k in S if k in OFFICIAL) + '</ul><p>ネットの仲介手数料の項で読んだページ（2026年12月15日確認）</p><ul>' + ''.join(f'<li>{a(*S[k])}</li>' for k in S if k not in OFFICIAL) + '</ul>'),
]

FAQ = [
 ('お金は世の中をどう回っていますか？', '家計が買い物をすると代金は会社に入り、会社はそれを給料として払います。家計と会社は税金を納め、国や自治体は公共サービスに使います。家計が銀行に預けたお金は、銀行を通して必要な会社や人に貸し出されます。'),
 ('銀行は預かったお金をどうしていますか？', '一部を払い戻しに備えて残し、残りをお金が必要な会社や人に貸し出します。余っているお金を必要なところに届けるこの働きを、金融仲介といいます（金融経済教育推進機構）。'),
 ('金利が上がると何が変わりますか？', '日本銀行の説明では、金利が上がると借りにくくなり、景気の行きすぎがおさえられ、物価は下がりやすくなります。金利が下がると、その逆になります。'),
 ('社会保険は何のためにありますか？', '病気、けが、失業、長生きなど、だれにでも起こりうることに備えるためです。多くの人が保険料を出し合い、困ったことが起きた人にお金やサービスを届けます（厚生労働省）。'),
 ('ネットの仲介手数料とは何ですか？', '売りたい人と買いたい人を結ぶ場所を持つ会社が、取引のたびに受け取るお金です。ネット通販モール、フリマ、アプリストア、予約サイト、仕事の仲介、配達、比べるサイト、アフィリエイト、キャッシュレス決済、株の売買などがあります。'),
 ('税金にはどんな役割がありますか？', '財務省は、公共サービスのお金を集めること、収入や財産の差をやわらげること、景気の波を小さくすることの三つを挙げています。'),
]
LD = json.dumps([
 {"@context": "https://schema.org", "@type": "WebPage", "name": "お金と世の中が回るしくみ", "url": "https://hatyu21-png.github.io/mawaru.html", "inLanguage": "ja",
  "description": "家計・会社・銀行・国のあいだでお金がどう回っているかを、理由と公的な出典つきで説明するページ。",
  "isPartOf": {"@type": "WebSite", "name": "はじめて副業ナビ", "url": "https://hatyu21-png.github.io/"}, "dateModified": "2026-12-15",
  "citation": [u for u, _ in S.values()]},
 {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": t}} for q, t in FAQ]},
], ensure_ascii=False)
FAQ_HTML = sec('faq', 'よくある質問', '<p class="point">よく聞かれることを、短くまとめました。</p>' + ''.join(f'<h3>{q}</h3><p>{t}</p>' for q, t in FAQ))

page = f'''<!DOCTYPE html>
<html lang="ja">
<head>
{GA}<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>お金と世の中が回るしくみ｜はじめて副業ナビ</title>
<meta name="description" content="家計・会社・銀行・国のあいだで、お金がどう回っているか。給料、買い物、預金、貸し出し、金利、税金、社会保険、物価、ネットの仲介手数料を、理由と出典つきでやさしく説明します。">
<meta name="robots" content="index,follow">
<link rel="canonical" href="https://hatyu21-png.github.io/mawaru.html">
<meta property="og:type" content="article">
<meta property="og:locale" content="ja_JP">
<meta property="og:site_name" content="はじめて副業ナビ">
<meta property="og:title" content="お金と世の中が回るしくみ">
<meta property="og:url" content="https://hatyu21-png.github.io/mawaru.html">
<meta property="og:description" content="給料、買い物、預金、貸し出し、金利、税金、物価。お金の回り方を、理由と出典つきで。">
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
<div class="title-row">{ART}<h1>お金と世の中が回るしくみ</h1></div>
<p class="lede">世の中はどうなっているのか。働く人、会社、銀行、国のあいだを、お金がどう回っているかを、理由と出典つきでやさしく説明します。</p>
<p class="meta">最終確認 {CHECKED} ・ 公的な機関や各社の公式ページの説明をもとにしています</p>
</div></header>
<nav aria-label="ページ内の目次"><div class="in"><a href="./">トップへ</a><a href="annai.html#mamoru">お金を守る</a><a href="nagare.html">お金の流れ</a></div></nav>
<main>
{''.join(SECS)}{FAQ_HTML}</main>
<footer class="band"><div class="wrap"><p class="meta" style="margin:0"><a href="./">はじめて副業ナビ</a> ・ {CHECKED}更新</p></div></footer>
</body>
</html>
'''
open(os.path.join(site, 'mawaru.html'), 'w', encoding='utf-8').write(page)
print('built mawaru.html')
import runpy as _rp
_rp.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'simple.py'))['apply'](os.path.join(site, 'mawaru.html'))
