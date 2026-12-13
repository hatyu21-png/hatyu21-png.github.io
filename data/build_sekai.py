#!/usr/bin/env python3
"""Build sekai.html (世界のいま：紛争・市場・文化のまとめ). World affairs gathered in one place, each item with its source and date.
Usage: python3 -I data/build_sekai.py SITE_DIR
Every figure comes from a named source that was read. Conflict data dates fast, so the "as of" date is shown at the top.
Conflicts are written neutrally. "Little covered in Japan" is the page's framing; no claim that anyone hides them.
National character is shown as survey tendencies with a note that individuals vary. Markets are explanation only: no investment advice, no products.
No ads. No personal names of private people, no personal info. The site author's opinions live on kangae.html only.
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
 'unhcr': ('https://www.unhcr.org/sites/default/files/2026-06/global-trends-report-2025.pdf', 'UNHCR（国連難民高等弁務官事務所）「Global Trends 2025」（2026年6月公表、2025年末の数字）'),
 'crisis': ('https://www.crisisgroup.org/crisiswatch/november-trends-and-december-alerts-2026', 'International Crisis Group「CrisisWatch：2026年11月の動きと12月の警報」（2026年12月公表）'),
 'gho': ('https://www.unocha.org/publications/report/world/global-humanitarian-overview-2027-7-december-2026', '国連OCHA「Global Humanitarian Overview 2027」（2026年12月7日公表。数字は同日の European Express の記事で確認）'),
 'ghonews': ('https://www.european.express/2026/12/07/humanitarians-seek-37-billion-for-aid-operations-in-2027/', 'European Express「Humanitarians seek $37 billion for aid operations in 2027」（2026年12月7日）'),
 'myanmar': ('https://myanmar.un.org/sites/default/files/2026-07/OCHA%20Myanmar%20-%20Humanitarian%20Update%20No.%2052_final.pdf', '国連OCHA「Myanmar Humanitarian Update No.52」（2026年7月13日）'),
 'haiti': ('https://www.globalsecurity.org/military/library/news/2026/09/mil-260925-iom01.htm', 'IOM（国際移住機関）のハイチの避難者の発表（2026年9月25日の週。GlobalSecurity.org の転載で確認）'),
 'imf10': ('https://www.imf.org/en/publications/weo/issues/2026/10/13/world-economic-outlook-october-2026', 'IMF（国際通貨基金）「World Economic Outlook」（2026年10月13日）'),
 'imf7': ('https://www.imf.org/-/media/files/publications/weo/2026/update/july/english/text.pdf', 'IMF「World Economic Outlook Update」表1（2026年7月）'),
 'demin': ('https://www.jetro.go.jp/biz/areareports/2025/7d1295e3c43b3772.html', 'ジェトロ（日本貿易振興機構）「越境ECビジネスにもたらす変化」（2025年10月27日）'),
 'eu3': ('https://commission.europa.eu/news-and-media/news/ensuring-fairness-and-safety-eur3-customs-duty-low-value-parcels-2026-06-29_en', '欧州委員会「Ensuring fairness and safety: €3 customs duty on low-value parcels」（2026年6月29日）'),
 'wvs': ('https://www.worldvaluessurvey.org/WVSContents.jsp?CMSID=Findings', '世界価値観調査（World Values Survey）「Findings and Insights」'),
 'wvsmap': ('https://www.worldvaluessurvey.org/WVSNewsShow.jsp?ID=467', '世界価値観調査「WVS Cultural Map: 2023 Version Released」（2023年2月17日）'),
 'pewrel': ('https://www.pewresearch.org/religion/2025/05/06/religious-importance-and-religious-affiliation/', 'Pew Research Center「Religious importance and religious affiliation」（2025年5月6日、36か国）'),
 'pewpride': ('https://www.pewresearch.org/wp-content/uploads/sites/20/2026/02/pg_2026.02.17_national-pride_report.pdf', 'Pew Research Center「What Makes People Proud of Their Country?」（2026年2月17日、2025年春の25か国調査）'),
 'pewus': ('https://www.pewresearch.org/global/2026/12/07/americans-like-other-countries-food-athletes-and-music-more-than-their-politics/', 'Pew Research Center「Americans Like Other Countries’ Food, Athletes and Music More Than Their Politics」（2026年12月7日、2026年9月の調査）'),
 'gerlach': ('https://pmc.ncbi.nlm.nih.gov/articles/PMC8056018', 'Gerlach & Eriksson（2021年）ホフステードの文化の物差しの検証、Frontiers in Psychology 12巻'),
 'jnto': ('https://www.jnto.go.jp/news/press/20260121_monthly.html', '日本政府観光局（JNTO）「訪日外客数（2025年12月および年間推計値）」（2026年1月21日）'),
 'anzen': ('https://www.anzen.mofa.go.jp/masters/wide.html', '外務省 海外安全ホームページ「海外安全ホームページを使いこなそう！」'),
 'tabireg': ('https://www.ezairyu.mofa.go.jp/tabireg/index.html', '外務省「たびレジ」'),
}
def src(*keys): return '<p class="src">出典：' + '、'.join(a(*S[k]) for k in keys) + '</p>'

style += '''
/* SEKAI: */
.asof{margin:12px 0 0;padding:10px 12px;border:2px solid var(--red);border-radius:8px;background:var(--paper);font-weight:700}
.hint{margin:10px 0 12px;padding:10px 12px;border-left:4px solid var(--slate);background:var(--panel)}
.hint b{display:block;margin-bottom:4px}
.src{font-size:15px;margin:6px 0 14px}
.when{font-size:15px;font-weight:700;color:var(--red)}
.num{display:grid;grid-template-columns:auto 1fr;gap:4px 12px;margin:8px 0 12px}
.num dt{font-weight:700}.num dd{margin:0}
.title-row{display:flex;align-items:center;gap:16px}
.title-row h1{margin:0}
.title-art{flex:none;width:72px;height:72px}
@media(max-width:600px){.title-row{gap:12px}.title-art{width:52px;height:52px}}
'''
_K = 'stroke="var(--ink)" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round"'
ART = (f'<svg class="title-art" viewBox="0 0 64 64" aria-hidden="true" focusable="false"><circle cx="32" cy="32" r="30" fill="var(--sky1)" {_K}/>'
       f'<path d="M14 22 C20 18 24 26 30 22 C34 19 32 30 26 32 C20 34 16 30 14 22 Z" fill="var(--sunsoft)" {_K}/>'
       f'<path d="M36 36 C42 32 50 36 48 44 C46 50 38 50 36 44 Z" fill="var(--sunsoft)" {_K}/>'
       f'<path d="M2 32 H62 M32 2 C22 14 22 50 32 62 M32 2 C42 14 42 50 32 62" fill="none" stroke="var(--ink)" stroke-width="1.5" opacity=".5"/></svg>')

def sec(sid, title, body):
    return f'<section class="band sec" id="{sid}"><div class="wrap">\n<h2>{title}</h2>\n{body}\n</div></section>\n'
def hint(t): return f'<div class="hint"><b>ここから考えられるヒント</b>{t}</div>'
def when(t): return f'<p class="when">{t}</p>'
NOTE = '（このページの考えで、確かめた事実ではありません。収入を約束するものではありません）'

SECS = [
 sec('ichigen', 'ひとことで：世界のいまを、一か所に集めました',
  '<p class="point">日本のニュースだけでは見えにくい世界のことを、国連や国際機関などの出典つきで集めました。紛争、世界の市場、国ごとの文化と国民性の4つです。</p>'
  '<ul><li><b>紛争と人道危機</b>：日本で大きく報道されることが少ないものを中心に。</li>'
  '<li><b>世界の経済と市場</b>：アメリカ、ヨーロッパ、アジアの成長の見通しと、海外に物を売るときのルールの変化。</li>'
  '<li><b>文化と国民性</b>：調査で見える「国ごとの傾向」。一人ひとりはちがいます。</li>'
  '<li><b>つながりそうなヒント</b>：集めた情報から考えられる、副業や商売の手がかり。</li></ul>'
  '<p>紛争の状況は、毎週のように変わります。ここに書いたのは' + CHECKED + '時点で確かめた内容です。最新の状況は、いちばん下の「自分で最新を確かめる場所」で確かめてください。</p>'
  '<p>投資のすすめではありません。特定の金融商品もすすめません。</p>'),
 sec('kazu', '数字で見る、世界のいま',
  when('2025年末の数字（2026年6月公表）と、2027年の支援の計画（2026年12月公表）') +
  '<p class="point">紛争や迫害で家を追われた人は、世界で約1億1780万人います。2024年末より540万人減りましたが、まだとても多い数です。</p>'
  '<dl class="num"><dt>家を追われた人</dt><dd>1億1780万人（2025年末）。2026年4月末の推計も1億1700万〜1億1800万人。</dd>'
  '<dt>国の外へ逃れた難民</dt><dd>4160万人（パレスチナ難民600万人をふくむ）。</dd>'
  '<dt>国の中で避難している人</dt><dd>6870万人。</dd>'
  '<dt>難民を多く受け入れている国</dt><dd>コロンビア280万人、ドイツ270万人、トルコ240万人、ウガンダ190万人、イラン170万人、チャド150万人、パキスタン130万人。</dd></dl>'
  '<p>国連などは、2027年の人道支援に約370億ドルが必要だとして、29の計画で支援を呼びかけています。2026年は9500万人に支援が届いた一方、深刻な状況の3100万人には届かなかったとしています。</p>'
  + src('unhcr', 'gho', 'ghonews')),
 sec('houdou', '日本で報道されることが少ない紛争と危機',
  when(CHECKED + '時点。紛争の状況は変わりやすいので、最新は国連などで確かめてください。') +
  '<p class="point">ウクライナやガザのほかにも、世界には多くの人が巻きこまれている紛争があります。日本で大きく報道されることが少ないものを、国連などの出典から並べました。</p>'
  '<ul><li><b>スーダン</b>：国の中で避難している人は910万人、国の外へ逃れた人は280万人（2025年末）。2026年11月も、政府軍とRSF（即応支援部隊）などの戦闘がコルドファン地方や青ナイル州で続きました。隣のエチオピアとの関係も悪くなっています。</li>'
  '<li><b>コンゴ民主共和国（東部）</b>：国の中で避難している人は570万人（2025年末。この年に360万人が帰還）。2026年11月、武装勢力の連合が東部のキブ地方で支配を広げ、ウビラという町に向かって進んでいると報告されました。</li>'
  '<li><b>ミャンマー</b>：国の中で避難している人は約380万人、支援が必要な人は1620万人（2026年7月の国連の報告）。北西部や南東部で戦闘が続き、2025年3月の大地震の影響も残っています。</li>'
  '<li><b>サヘル（マリ、ブルキナファソ、ニジェール）</b>：2026年11月も、武装グループの攻撃が続きました。マリでは兵士約30人が亡くなった攻撃、ニジェールでは68人以上が亡くなった襲撃が報告されています。</li>'
  '<li><b>ハイチ</b>：武装集団（ギャング）の暴力で、国の中で避難している人は約150万人（2026年9月のIOMの発表）。約8割は首都の外にいて、暴力が地方に広がっています。</li>'
  '<li><b>エチオピアとエリトリア</b>：2026年11月、エチオピア政府軍とティグレの勢力の戦闘がエリトリアとの国境近くに広がり、国どうしの戦争になるおそれが指摘されています。</li>'
  '<li><b>イエメンと湾岸</b>：フーシ派がアデンに向けて進み、サウジアラビアとの越境攻撃が激しくなっていると報告されています（2026年11月）。アメリカとイランの衝突が再び起きるおそれも、湾岸の国々への警報として出ています。</li>'
  '<li><b>ソマリアと南スーダン</b>：ソマリアでは武装勢力アッシャバーブが中部で勢力を広げ、南スーダンでは12月の選挙が2027年2月11日に延期されました（2026年11月）。</li>'
  '<li><b>そのほか</b>：西サハラでは国連の監視団が任務を終え、ギニアでは金の採掘の禁止をめぐる衝突、コロンビアでは武装勢力によるドローン攻撃、バングラデシュでは抗議の衝突が報告されました（いずれも2026年11月）。</li></ul>'
  '<p>どの紛争も、どちらか一方が正しいと決めつけず、起きていることを国際機関の報告から書いています。</p>'
  + hint('紛争は、遠い国のことでも、エネルギーや食べ物の値段を通して日本の家計につながっています。下の「世界の経済と市場」も合わせて読むと、つながりが見えます。また、世界の出来事を自分で調べて、やさしい日本語で伝える力は、それだけで人の役に立ちます。' + NOTE)
  + src('unhcr', 'crisis', 'myanmar', 'haiti')),
 sec('ookii', '大きく報道されている戦争の数字（ウクライナ、ガザ）',
  when('2025年末の数字と、2027年の支援の計画') +
  '<p class="point">日本でもよく報道される戦争も、数字で見ておくと規模がわかります。</p>'
  '<ul><li><b>ウクライナ</b>：国の外へ逃れた難民は520万人、国の中で避難している人は370万人（2025年末）。2027年の人道支援の計画は27億ドル。</li>'
  '<li><b>パレスチナ（ガザなど）</b>：2027年の人道支援の計画は46億ドルで、約300万人の支援を目指す、世界でいちばん大きな計画です。</li>'
  '<li><b>シリア</b>：多くの人が帰還し、難民は490万人、国の中の避難者は550万人に減りました（2025年末）。それでも、2027年の計画は29億ドルです。</li></ul>'
  + src('unhcr', 'ghonews')),
 sec('keizai', '世界の経済と市場の見通し（IMF）',
  when('IMF の2026年7月と10月の見通し') +
  '<p class="point">世界の経済は、2026年に3.1%、2027年に3.4%成長する見通しです。中東の戦争でエネルギーが高くなった一方、AI への投資が成長を支えています（成長率は IMF 2026年10月、戦争とエネルギーの説明は IMF 2026年7月）。</p>'
  '<p>国や地域ごとの成長の見通し（2026年→2027年、IMF 2026年7月）：</p>'
  '<dl class="num"><dt>アメリカ</dt><dd>2.3% → 2.2%</dd><dt>ユーロ圏</dt><dd>0.9% → 1.2%（ドイツ 0.7%→1.0%、フランス 0.6%→0.9%）</dd>'
  '<dt>イギリス</dt><dd>1.0% → 1.3%</dd><dt>日本</dt><dd>0.6% → 0.7%</dd><dt>中国</dt><dd>4.6% → 4.1%</dd>'
  '<dt>インド（年度）</dt><dd>6.4% → 6.7%</dd><dt>東南アジア5か国</dt><dd>4.1% → 4.3%</dd><dt>アフリカ（サハラより南）</dt><dd>4.3% → 4.5%</dd></dl>'
  '<ul><li>世界の物価の上がり方は、2026年4.7%、2027年4.1%の見通しです（IMF、2026年10月）。</li>'
  '<li>エネルギーの値段は、戦争の前より約25%高いとされています（IMF、2026年7月）。</li>'
  '<li>IMF は、AI への期待が見直されること、貿易の対立、紛争の拡大、国の借金を、悪い方向のリスクとしてあげています。</li></ul>'
  '<p>これは経済のしくみを知るための数字です。投資の判断に使うものではありません。お金がどう回っているかは<a href="mawaru.html">「お金と世の中が回るしくみ」</a>にあります。</p>'
  + hint('成長が速いのは、インドや東南アジア、アフリカなど、日本の外の地域です。若い人が多く、これから物やサービスを買う人が増える地域だと言えます。そうした地域の言葉や文化を知ることは、長い目で見て役に立つかもしれません。' + NOTE)
  + src('imf10', 'imf7')),
 sec('america', 'アメリカの市場で知っておきたいこと',
  when('2025年8月〜2026年12月の情報') +
  '<p class="point">アメリカは、海外から小さな荷物を送るときの関税のルールが大きく変わりました。</p>'
  '<ul><li>800ドル以下の荷物を関税なしで受け入れていたしくみ（デミニミス）が、2025年8月29日に日本をふくむすべての国で止まりました。小さな荷物でも、商売の荷物と同じような書類と、10けたの品目の番号が必要になり、通関に数日かかることもあるとジェトロは伝えています。</li>'
  '<li>アメリカの大人5,193人の調査（2026年9月）では、日本の食べ物を「よい」と答えた人が63%、「よくない」は3%でした。日本の生活の質を「よい」と答えた人は58%でした。日本の音楽は、43%が「よく知らない」と答えています。</li></ul>'
  + hint('日本の食べ物への好感は高いままです。一方で、小さな荷物をアメリカに直接送る商売は、手間と費用が増えています。始める前に、ジェトロの最新の情報を確かめるのが安全です。' + NOTE)
  + src('demin', 'pewus')),
 sec('europe', 'ヨーロッパの市場で知っておきたいこと',
  when('2026年6月〜7月の情報') +
  '<p class="point">ヨーロッパ（EU）でも、2026年7月1日から、海外からの安い小包に関税がかかるようになりました。</p>'
  '<ul><li>150ユーロ以下の小包に、品目の分類ごとに3ユーロの関税がかかります。同じ分類のTシャツ5枚なら3ユーロ、Tシャツ3枚と時計1つなら6ユーロです。一時的なしくみとされています。</li>'
  '<li>ユーロ圏の成長は、2026年0.9%の見通しで、アメリカより低めです（IMF、2026年7月）。</li></ul>'
  + hint('アメリカもヨーロッパも、「海外の安い小包」へのルールを厳しくしています。海外に物を売る副業を考えるなら、「どこで作り、どこから送るか」が前より大事になっています。' + NOTE)
  + src('eu3', 'imf7')),
 sec('bunka', '国ごとの文化のちがい（世界価値観調査）',
  '<p class="point">世界価値観調査は、1980年代から世界の人の価値観を調べています。国ごとの価値観は、大きく2つの物差しで並べられることがわかっています。</p>'
  '<ul><li><b>伝統的か、世俗的・合理的か</b>：宗教、親子のつながり、権威への敬意、国への誇りをどれだけ大事にするか。</li>'
  '<li><b>生きのびることが優先か、自分らしさの表現が優先か</b>：暮らしの安全を第一にするか、寛容さ、環境、男女平等、決めることへの参加を大事にするか。</li></ul>'
  '<p>この調査では、日本、スウェーデン、ノルウェー、ドイツ、フランスなどは、どちらの物差しでも「世俗的」「自分らしさ」の側に入っています。アメリカは、豊かな国の中ではアイルランドの次に伝統的な価値観が強い「例外」とされています。中東・北アフリカのイスラム教の国々、旧共産圏の国々、ラテンアメリカ、英語圏の国々は、それぞれ近い価値観のまとまりをつくっています。</p>'
  '<p>国が豊かになるにつれて、価値観は「伝統・生きのびる」から「世俗・自分らしさ」の方向へ動く傾向があるとされています。宗教や、昔の植民地の歴史も、価値観に影響しています。</p>'
  + src('wvs', 'wvsmap')),
 sec('kokuminsei', '国民性を調査で見る（国の誇り、宗教の大切さ）',
  '<p class="point">「国民性」は、決めつけではなく、調査で見える傾向として読むのが安全です。一人ひとりの考えは、国が同じでも大きくちがいます。</p>'
  '<p><b>自分の国の何を誇りに思うか</b>（2025年春、25か国の33,486人に自由に答えてもらった調査）：</p>'
  '<ul><li><b>日本</b>：日本の人々（41%）、平和と安全（18%）。</li>'
  '<li><b>アメリカ</b>：自由（22%）。誇りではなく不満を答えた人も20%。</li>'
  '<li><b>ドイツ</b>：政治のしくみと民主主義（36%）、経済（18%）。</li>'
  '<li><b>フランス</b>：芸術と文化（26%）、人々（24%）、歴史（22%）。</li>'
  '<li><b>イギリス</b>：人々（25%）。不満を答えた人は29%。</li>'
  '<li><b>そのほか</b>：スウェーデンは政治のしくみ（53%）、イタリアは芸術と文化（38%）、ギリシャは歴史（37%）、インドネシアは多様性（30%）。</li></ul>'
  '<p><b>宗教が「とても大切」と答えた人</b>（36か国の調査、2025年公表）：日本7%、フランス18%、韓国18%、イスラエル37%、アメリカ38%。</p>'
  + hint('日本の人が誇りに思うのは「人」と「平和と安全」でした。安全で、人が誠実だと感じられることは、海外から来る人にとっても日本の魅力として伝えやすいかもしれません。' + NOTE)
  + src('pewpride', 'pewrel')),
 sec('chuui', '国民性の話を読むときの注意',
  '<p class="point">国ごとの平均点で「〇〇人はこうだ」と言うのは危険です。</p>'
  '<ul><li>国の中の人どうしのばらつきは大きく、国の平均で「国の文化」をくらべても、現実に合わないことがあると指摘されています。価値観は時代とともに変わるので、古い点数はあてにならなくなります（Gerlach & Eriksson、2021年。よく使われるホフステードの物差しを検証した研究）。</li>'
  '<li>「日本人は集団主義」という通説にも、研究からの反論があります。くわしくは<a href="shigarami.html#seken">「人間関係のしがらみの心理学」</a>にあります。</li></ul>'
  + src('gerlach')),
 sec('kuru', '日本に来る人たち',
  when('2025年の年間の数字（2026年1月公表）') +
  '<p class="point">2025年に日本を訪れた外国の人は、4268万3600人でした。前の年より15.8%多く、これまでで最も多い数です。</p>'
  '<p>年間100万人をこえたのは、中国、韓国、台湾、アメリカ、香港、タイ、オーストラリアからの人でした。20の国と地域で、年間の最多を更新しました。</p>'
  + hint('世界のことを知りに出かけなくても、世界の人は日本に来ています。来る人の国の文化や、国の誇りを知っておくと、案内や通訳、体験づくりなどの手がかりになるかもしれません。' + NOTE)
  + src('jnto')),
 sec('tsunagari', 'つながりそうなヒント（まとめ）',
  '<p class="point">集めた情報から考えられる、副業や商売の手がかりを並べました。' + NOTE + '</p>'
  '<ol><li><b>海外のことを、やさしく伝える</b>：日本で報道が少ない出来事を、出典つきでわかりやすく伝える。</li>'
  '<li><b>日本に来る人を助ける</b>：年間4000万人をこえる訪日客の、国ごとの文化を知って案内する。</li>'
  '<li><b>日本の食べ物の人気</b>：アメリカでの好感は高い。ただし、海外へ送る関税のルールは厳しくなった。</li>'
  '<li><b>伸びる地域を知る</b>：インド、東南アジア、アフリカの成長は日本より速い。</li>'
  '<li><b>暮らしを守る目で見る</b>：紛争はエネルギーや物の値段を通して家計に届く。</li></ol>'
  '<p>「海外の投資で必ずもうかる」「海外の仕事で高収入」という誘いには気をつけてください。詐欺の見分け方は<a href="kiki.html">「お金と詐欺の危機管理」</a>にあります。人がどんなことを求めているかは<a href="yokkyu.html">「人の欲求のまとめ」</a>、お金の回り方は<a href="mawaru.html">「お金と世の中が回るしくみ」</a>にあります。</p>'),
 sec('tashikame', '自分で最新を確かめる場所',
  '<p class="point">世界のことは、変わるのが速いです。次の場所で、最新の情報を確かめられます。</p>'
  '<ul><li><b>外務省 海外安全ホームページ</b>：国や地域ごとの危険情報、スポット情報、安全対策の基礎データ。複数の国にまたがる注意は「広域情報」。海外に行く前に。</li>'
  '<li><b>外務省「たびレジ」</b>：海外に行くときに登録すると、外務省からテロや犯罪、感染症などの情報を受け取れます。</li>'
  '<li><b>CrisisWatch</b>（International Crisis Group）：世界の紛争の動きを毎月まとめています（英語）。</li>'
  '<li><b>UNHCR、国連OCHA</b>：難民と人道支援の数字（英語）。</li>'
  '<li><b>IMF「World Economic Outlook」</b>：年に数回の世界経済の見通し（英語）。</li>'
  '<li><b>ジェトロ</b>：国ごとのビジネスや、海外に物を売るときのルール（日本語）。</li></ul>'
  + src('anzen', 'tabireg', 'crisis', 'unhcr', 'imf10', 'demin')),
 sec('shutten', '出典', '<p class="point">このページの数字と内容は、次のページを読んで書きました（' + CHECKED + '確認）。</p><ul>' + ''.join(f'<li>{a(u, t)}</li>' for u, t in S.values()) + '</ul>'
  '<p>英語の資料は、やさしい日本語にまとめました。国連OCHA の2027年の計画の数字は、OCHA のページを直接開けなかったため、公表日の報道記事で確認しています。</p>'),
]

FAQ = [
 ('日本であまり報道されない紛争には、どんなものがありますか？', 'スーダン、コンゴ民主共和国東部、ミャンマー、サヘル（マリ、ブルキナファソ、ニジェール）、ハイチ、エチオピアとエリトリアの国境、イエメンなどです。たとえばスーダンでは、国の中で910万人が避難しています（UNHCR、2025年末）。最新の状況は、International Crisis Group の CrisisWatch などで確かめてください。'),
 ('世界の経済の見通しはどうですか？', 'IMF（2026年10月）は、世界の経済が2026年に3.1%、2027年に3.4%成長すると見ています。2026年7月の見通しでは、アメリカ2.3%、ユーロ圏0.9%、日本0.6%、インド6.4%（年度）でした。投資の判断に使うものではありません。'),
 ('国民性はどう考えればいいですか？', '調査で見える国ごとの傾向は参考になりますが、国の中の人どうしのばらつきは大きいです。「〇〇人はこうだ」と決めつけず、一人ひとりを見ることが大切です。'),
 ('海外に物を売る副業で、気をつけることは？', 'アメリカは2025年8月29日に小さな荷物の関税の免除を止め、EUは2026年7月1日から150ユーロ以下の小包に品目の分類ごと3ユーロの関税をかけています。始める前に、ジェトロなどで最新のルールを確かめてください。'),
]
LD = json.dumps([
 {"@context": "https://schema.org", "@type": "WebPage", "name": "世界のいま：紛争・市場・文化のまとめ", "url": "https://hatyu21-png.github.io/sekai.html", "inLanguage": "ja",
  "description": "日本で報道が少ない紛争と人道危機、アメリカ・ヨーロッパ・世界の経済と市場のルールの変化、国ごとの文化と国民性の調査を、国連・IMF・ジェトロ・Pew などの出典と日付つきでまとめ、副業や商売につながりそうなヒントを添えたページ。",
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
<title>世界のいま：紛争・市場・文化のまとめ｜はじめて副業ナビ</title>
<meta name="description" content="日本で報道が少ない紛争、アメリカとヨーロッパの市場のルールの変化、国ごとの文化と国民性の調査を、国連・IMF・ジェトロなどの出典と日付つきで一か所に集めました。副業につながりそうなヒントも。">
<meta name="robots" content="index,follow">
<link rel="canonical" href="https://hatyu21-png.github.io/sekai.html">
<meta property="og:type" content="article">
<meta property="og:locale" content="ja_JP">
<meta property="og:site_name" content="はじめて副業ナビ">
<meta property="og:title" content="世界のいま：紛争・市場・文化のまとめ">
<meta property="og:url" content="https://hatyu21-png.github.io/sekai.html">
<meta property="og:description" content="世界の紛争、市場、文化を出典と日付つきで一か所に。">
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
<div class="title-row">{ART}<h1>世界のいま：紛争・市場・文化のまとめ</h1></div>
<p class="lede">日本だけでは見えにくい世界のことを、国連や国際機関などの出典と日付つきで一か所に集めました。</p>
<p class="asof">この情報は {CHECKED} 時点のものです。紛争の状況は変わりやすいので、最新は国連などで確かめてください。</p>
<p class="meta">最終確認 {CHECKED} ・ 数字はすべて出典と日付つき</p>
</div></header>
<nav aria-label="ページ内の目次"><div class="in"><a href="./">トップへ</a><a href="mawaru.html">お金と世の中が回るしくみ</a><a href="yokkyu.html">人の欲求のまとめ</a></div></nav>
<main>
{''.join(SECS)}{FAQ_HTML}</main>
<footer class="band"><div class="wrap"><p class="meta" style="margin:0"><a href="./">はじめて副業ナビ</a> ・ {CHECKED}更新</p></div></footer>
</body>
</html>
'''
open(os.path.join(site, 'sekai.html'), 'w', encoding='utf-8').write(page)
print('built sekai.html')
import runpy as _rp
_rp.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'simple.py'))['apply'](os.path.join(site, 'sekai.html'))
