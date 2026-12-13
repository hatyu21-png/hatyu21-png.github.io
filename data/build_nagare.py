#!/usr/bin/env python3
"""Build nagare.html (稼げる話のお金の流れ). Facts checked 2026-12-11; each has its source on the page.
Usage: python3 -I data/build_nagare.py SITE_DIR
No ads or affiliate links on this page, ever. Name no individual people or channels.
"""
import sys, re, os, json, html
site = sys.argv[1]
idx = open(os.path.join(site, 'index.html'), encoding='utf-8').read()
style = re.search(r'<style>([\s\S]*?)</style>', idx).group(1)
sprite = re.search(r'<svg width="0" height="0"[\s\S]*?</svg>', idx).group(0)
def ic(n): return f'<svg class="ic" aria-hidden="true"><use href="#i-{n}"/></svg>'
CHECKED = '2026年12月11日'
ESMA = 'https://www.esma.europa.eu/node/84933'
ESMA_PDF = 'https://www.esma.europa.eu/sites/default/files/library/esma35-43-1135_notice_of_pi_decisions_on_cfds_and_binary_options.pdf'
OANDA = 'https://oanda.com/uk-en/awards/'
AMA = 'https://affiliate-marketing.jp/release/202506.pdf'
CAA = 'https://www.caa.go.jp/policies/policy/representation/fair_labeling/stealth_marketing'
MIN = 'https://min-fx.jp/affiliate/'
GAI = 'https://www.gaitame.com/company/affiliate.html'
FSA_FX = 'https://www.fsa.go.jp/ordinary/iwagai/index.html'
FSA_SNS = 'https://www.fsa.go.jp/receipt/toushisagi_koukoku/shuhou.html'
KPI = 'https://www.fsa.go.jp/news/r8/kokyakuhoni/20260918/kpi_toushin_20260918.pdf'
BIS = 'https://www.bis.org/publ/bisbull69.htm'
DAY = 'https://ideas.repec.org/p/fgv/eesptd/525.html'
JVCEA = 'https://www.fsa.go.jp/singi/singi_kinyu/angoshisanseido_wg/gijishidai/05.pdf'
JPX = 'https://www.jpx.co.jp/corporate/research-study/working-paper/JPXWP_Vol49.pdf'
TSUMI = 'https://www.fsa.go.jp/policy/nisa/20170614-2/14.pdf'
NOMURA_SHIN = 'https://www.nomura.co.jp/onlineservice/help/rule/deal_inquiry/margintrading_risk.html'
NISA_BASIC = 'https://www.fsa.go.jp/policy/nisa2/knowledge/basic/'
NAM_COST = 'https://nomura-am.co.jp/basicknowledge/investment-trust-abc/cost.html'
BO = 'https://faculty.haas.berkeley.edu/odean/papers/returns/Returns.html'
HOSHINO = 'https://www.cao.go.jp/consumer/kabusoshiki/digital_technology/doc/001_240430_shiryou3.pdf'
HAKUSHO = 'https://www.caa.go.jp/policies/policy/consumer_research/white_paper/assets/consumer_research_cms201_260612_34.pdf'
IG_RES = 'https://pdf.dfcfw.com/pdf/H22_AN202507241714754487_1.pdf'
IG_UK = 'https://www.ig.com/uk'
SEC_DEP = "https://www.sec.gov/news/press-release/2021-167"
FCA_DEP = "https://www.fca.org.uk/news/press-releases/fca-keeps-trading-apps-under-review-over-gaming-concerns"
TK92 = "https://psych.fullerton.edu/mbirnbaum/psych466/articles/Tversky_Kahneman_JRU_92.pdf"
ODEAN98 = "https://faculty.haas.berkeley.edu/odean/papers/disposition/disposition.html"
FIORILLO = "https://pubmed.ncbi.nlm.nih.gov/12649484/"
HP14 = "https://ideas.repec.org/a/eee/soceco/v52y2014icp23-28.html"
FSA_MU = 'https://www.fsa.go.jp/ordinary/chuui/mutouroku.html'
def a(u, t): return f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'
style += '''
.mflow{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px;margin-top:14px}
.mnode{background:var(--paper);border:3px solid var(--panel);border-radius:20px;padding:14px;text-align:center}
.mnode b{display:block;font-family:"M PLUS Rounded 1c",sans-serif;font-size:19px;margin:6px 0 2px}
.mnode .dot{margin:0 auto}
.mnode.you{border-color:var(--coralsoft)}
.marrows{display:grid;gap:10px;margin-top:14px}
.marr{display:grid;grid-template-columns:minmax(0,9em) auto minmax(0,9em) minmax(0,1fr);gap:10px;align-items:center;background:var(--panel);border-radius:16px;padding:10px 14px}
.marr .to{font-weight:800;color:var(--slate);font-size:20px}
.marr.loss{background:var(--coralsoft)}
.marr.loss .to{color:var(--red)}
.marr span:first-child,.marr span:nth-child(3){font-weight:700}
.lossbar{display:grid;grid-template-columns:minmax(0,10em) minmax(0,1fr) 4.5em;gap:10px;align-items:center;margin:10px 0}
.lossbar .t{height:26px;background:var(--panel);border-radius:999px;overflow:hidden;display:flex}
.lossbar .t i{display:block;height:100%;background:var(--red)}
.lossbar .t u{display:block;height:100%;background:var(--mint);text-decoration:none}
.lossbar .v{font-weight:800;white-space:nowrap}
.inc{display:grid;gap:6px;margin-top:10px}
.inc .r{display:grid;grid-template-columns:minmax(0,10em) minmax(0,1fr) 4em;gap:10px;align-items:center}
.inc .t{height:22px;background:var(--panel);border-radius:999px;overflow:hidden}
.inc .t i{display:block;height:100%;background:var(--slate)}
.ptab{width:100%;border-collapse:collapse;margin-top:12px;font-size:15px}
.ptab th,.ptab td{border-bottom:2px solid var(--panel);padding:10px 8px;text-align:left;vertical-align:top}
.ptab th{background:var(--panel)}
.ptab td b{font-size:18px;font-family:"M PLUS Rounded 1c",sans-serif}
.ptab .none{color:var(--sub)}
.tw{overflow-x:auto}
.ck{list-style:none;margin:12px 0 0;padding:0;display:grid;gap:10px}
.ck li{display:grid;grid-template-columns:auto minmax(0,1fr);gap:12px;align-items:start;background:var(--paper);border:2px solid var(--panel);border-radius:18px;padding:12px 14px}
.ck .n{display:grid;place-items:center;width:34px;height:34px;border-radius:50%;background:var(--sun);font-weight:800;font-family:"M PLUS Rounded 1c",sans-serif}
.ck b{display:block}
@media(max-width:720px){.mflow{grid-template-columns:minmax(0,1fr)}.marr{grid-template-columns:minmax(0,1fr) auto minmax(0,1fr)}.marr em{grid-column:1/-1}.lossbar,.inc .r{grid-template-columns:minmax(0,1fr) 4.5em}.lossbar>span:first-child,.inc .r>span:first-child{grid-column:1/-1}}
'''
def incrow(label, pct):
    return f'<div class="r"><span>{label}</span><div class="t"><i style="width:{pct}%"></i></div><b>{pct}%</b></div>'
# アフィリエイトマーケティング協会 2025: n=1,374
n = 1374
rows = [('収入はない', 417), ('1,000円未満', 177), ('1,000円〜1万円未満', 209), ('1万円〜10万円未満', 238), ('10万円〜100万円未満', 150), ('100万円以上', 183)]
assert sum(c for _, c in rows) == n
inc = ''.join(incrow(l, round(c * 100 / n, 1)) for l, c in rows)
under10k = round((417 + 177 + 209) * 100 / n, 1)
QA = [
 ("「レバレッジ取引で稼げる」と発信している人は、どうやって収入を得ているのですか？",
  f"人によって違いますが、レバレッジ取引の会社は口座開設などの成果に応じて、アフィリエイト会社を通じて紹介した人に報酬を払う仕組みを公式ページで案内しています。つまり、発信する人は読者や視聴者が取引でもうけたかどうかに関係なく、口座が開かれるなどの成果で収入を得られます。欧州の規制当局ESMAは2018年、CFD（為替の証拠金取引を含む差金決済取引）で個人の口座の74〜89%が損をしていたと発表しています。"),
 ("投資で損をしている人の割合は、商品ごとに分かりますか？",
  "一部は分かります。欧州ではCFD（為替の証拠金取引を含む）の個人口座の74〜89%が損をしていました（ESMA、2018年）。ブラジルで先物のデイトレードを300日以上続けた人の97%が損をしていました（2020年の研究）。BISは、ほぼすべての国で暗号資産アプリ利用者の過半数がビットコインで損をしたと推計しています（2023年）。日本の投資信託では、2026年3月末に運用損益がプラスの顧客が85.5%でした（金融庁 共通KPI）。日本の為替の証拠金取引、株、暗号資産で損をした人の割合を示す公的な数字は、このサイトでは見つけられませんでした。"),
 ("アフィリエイトで稼いでいる人は多いのですか？",
  f"アフィリエイトマーケティング協会の2025年の調査（回答1,374件）では、ひと月のアフィリエイト収入が「収入はない」人が30.3%、1万円未満の人を合わせると{under10k}%でした。月100万円以上の人は13.3%です。稼ぐ人もいますが、多くは少額です。"),
]
ld = json.dumps([
 {"@context":"https://schema.org","@type":"WebPage","name":"稼げる話のお金の流れ","url":"https://hatyu21-png.github.io/nagare.html","inLanguage":"ja","dateModified":"2026-12-11",
  "isPartOf":{"@type":"WebSite","name":"はじめて副業ナビ","url":"https://hatyu21-png.github.io/"},
  "description":"「レバレッジ取引で稼げる」「副業で稼げる」という発信の裏にあるお金の流れを、レバレッジ取引の会社の紹介報酬の仕組み、欧州で義務になっている損失口座の割合の表示、アフィリエイト収入の調査、ステルスマーケティング規制をもとに出典つきで説明するページ。"},
 {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":t}} for q, t in QA]}
], ensure_ascii=False).replace('</', '<\\/')
faq = ''.join(f'<div class="item faq"><h3>{html.escape(q)}</h3><p>{html.escape(t)}</p></div>' for q, t in QA)
GA = re.search(r'<!-- Google tag \(gtag\.js\) -->[\s\S]*?</script>\s*<script>[\s\S]*?</script>\n', idx)
GA = GA.group(0) if GA else ''
# 損の計算機（ゆうさんの依頼、2026-12-13）。ブラウザの中だけで計算し、何も送らない。
CALC = r'''<section class="band sec" id="keisan"><div class="wrap">
<h2>損の計算機：1か月、1年でどれだけ減るか</h2>
<p class="point">元手と回数を入れると、1か月、3か月、半年、1年で、お金が平均でどれだけ減るかを棒で見られます。</p>
<p class="intro">勝ち負けと手数料だけで考える、単純な計算のモデルです。勝つか負けるかは自分では決められないので、毎回五分五分（50%）と置きます。1回の勝ち額と負け額も自分では決められないので、毎回、元手の0%から2%のあいだ（平均で元手の1%）でランダムに決まる形で試算します。実際の取引の結果や、これからの値動きを示すものではありません。入れた数字はこのページの中だけで計算し、どこにも送りません。</p>
<style>
.kc-video{margin:12px 0}
.kc-video video{display:block;width:100%;max-width:360px;border:3px solid var(--ink);background:#1b2a4a}
.kc-video figcaption{margin:8px 0 4px;font-weight:600}
.kc-points{margin:4px 0 0;padding-left:1.4em}
.kc-points li{margin:4px 0}
.kc-note{margin:10px 0 0;padding:10px 12px;border-left:4px solid #e0a800;background:#fff8e1;font-size:.95em}
.calc{border:3px solid var(--ink);background:#fff;padding:16px;margin:12px 0}
.calc .row{display:grid;grid-template-columns:1fr 150px;gap:8px;align-items:center;margin:8px 0}
.calc label{font-weight:600}
.calc label small{display:block;font-weight:400;color:#556;font-size:.85em}
.calc input{width:100%;box-sizing:border-box;font-size:1.05em;padding:8px;border:2px solid var(--ink);text-align:right}
.calc .btns{display:flex;flex-wrap:wrap;gap:8px;margin:12px 0}
.calc button{font:inherit;padding:8px 12px;border:2px solid var(--ink);background:#1b2a4a;color:#fff;cursor:pointer}
.calc .out{margin-top:12px;background:#1b2a4a;color:#fff;padding:14px;border:3px solid #fff;outline:3px solid #1b2a4a}
.calc .out p{margin:6px 0}
.calc .out b{color:#ffd23f}
.calc .kc-head{font-size:1.15em}
.calc .kc-bars{margin:12px 0}
.calc .kc-lab b{white-space:normal}
.calc .kc-lab span{min-width:0}
.calc .kc-bar{margin:10px 0}
.calc .kc-bar .kc-lab{display:flex;justify-content:space-between;gap:8px;flex-wrap:wrap;font-size:.95em}
.calc .kc-bar .kc-track{height:22px;background:#3a4a6b;border:2px solid #fff;margin-top:4px;position:relative}
.calc .kc-bar .kc-fill{height:100%;background:#7fd36b}
.calc .kc-bar .kc-fill.low{background:#ffb347}
.calc .kc-bar .kc-fill.zero{background:#ff8a8f}
.calc .kc-win{border:2px solid #ffd23f;padding:10px 12px;margin-top:12px}
.calc .kc-win ul{margin:6px 0;padding-left:1.2em}
.calc .kc-win li{margin:4px 0}
.calc .note{font-size:.9em;color:#445;margin-top:10px}
@media (max-width:520px){.calc .row{grid-template-columns:1fr 120px}}
</style>
<figure class="kc-video"><video controls playsinline preload="none" poster="shikumi-poster.png"><source src="shikumi.mp4" type="video/mp4">動画を再生できないときは、下の計算機で確かめてください。</video><figcaption>動画で見る（45秒・音声つき）：勝ち負けも額も自分では決められないと、なぜ減っていくのか。ポイントは3つです。</figcaption>
<ol class="kc-points"><li>勝つか負けるか、勝ち額と負け額は、自分では決められません。</li><li>そうなると勝ち負けは五分五分ですが、1回ごとに手数料がかかります。</li><li>回数が増えるほど、手数料の分だけ平均で減っていきます。1日5回、月20日で、1年に1,200回です。</li></ol></figure>
<p class="kc-note">平均では勝ちにくい仕組みなのに、ゲームのような作りやスマホへのお知らせで、つい続けたくなるように作られていることがあります。イギリスの金融行動監視機構（FCA）の実験では、お知らせで取引の回数が11%、ポイントや抽選で12%増えました（くわしくは<a href="#shikumi">「多くの人がもうからない仕組みと、心のくせ」</a>の9）。</p>
<details class="ask"><summary>一度あの気持ちよさを知ると、やめにくくなるわけ</summary><p class="asknote" style="margin-top:0">気持ちの側は「まだやめたくない」と言い、考える側は「お金が減っている、やめよう」と言います。この二つが引っぱり合うと、気持ちの側が勝ってしまうことがあります。</p>
<ul>
<li>厚生労働省の依存症の資料は、ギャンブルでスリルや興奮を味わうと、脳の「報酬系」という回路が刺激され、くり返すうちに「したい・続けたい」という命令を、本人の意思と関係なく出すようになると説明しています。そして、「ほどほど」でやめられなくなると書いています。</li>
<li>サルの実験（2003年、Science誌）では、ごほうびが出るかどうか分からない度合いが大きいほど、ドーパミンをつくる神経の活動が高まりました。分からない度合いがいちばん大きいのは、五分五分のときです。</li>
<li>厚生労働省の資料は、依存が進むと、さらに強いスリルや興奮を求めて、掛け金や回数が増えると説明しています。長野県の依存症の啓発資料も、脳の報酬系が変わると、その行動のほかへの関心が薄くなると説明しています。テレビやゲームなど、ふだんの楽しみが前ほど楽しく感じられなくなったら、立ち止まりたいサインです（このサイトの考え）。</li>
</ul>
<p class="asknote">ふだんの楽しみがつまらなく感じたとき、本当は楽しみ方を工夫すればよいのですが、報酬系は「あの刺激をもう一度」という方向へ引っぱります。上の資料のとおり、その命令は本人の意思と関係なく出るため、考える側だけでは止めにくくなります。抜け出すのがむずかしいこともありますが、厚生労働省は、依存症は適切な治療とその後の支援で回復できる病気だとしています。</p>
<p class="asknote">勝つか負けるか分からない取引も、勝ち負けが不確かという点ではギャンブルと似ています（このサイトの考え）。やめたいのにやめられないと感じたら、<a href="https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/0000070789.html" target="_blank" rel="noopener">厚生労働省の依存症対策のページ</a>に相談先がまとまっています。</p>
<p class="src">出典：<a href="https://izonsho.mhlw.go.jp/pdf/leaf_gbl.pdf" target="_blank" rel="noopener">厚生労働省 依存症の啓発資料「ギャンブル等依存症」</a>、<a href="https://pubmed.ncbi.nlm.nih.gov/12649484/" target="_blank" rel="noopener">Fiorillo, Tobler, Schultz「Discrete coding of reward probability and uncertainty by dopamine neurons」Science 2003年</a>、<a href="https://www.pref.nagano.lg.jp/seishin/heisetsu/addiction/keihatsu/documents/3g-keihatsu.pdf" target="_blank" rel="noopener">長野県 依存症の啓発資料「依存症のメカニズム」</a>、<a href="https://www.kantei.go.jp/jp/singi/gambletou_izonsho/setsumeikai/dai2/siryou5.pdf" target="_blank" rel="noopener">厚生労働省「ギャンブル等依存症に係る行政施策について」</a></p></details>
<div class="calc" id="calcbox">
<div class="row"><label for="c-cap">元手（はじめのお金）<small>円</small></label><input id="c-cap" type="number" inputmode="numeric" min="0" value="1000000"></div>
<div class="row"><label for="c-d">1日に取引する回数<small>回</small></label><input id="c-d" type="number" inputmode="numeric" min="0" max="100" value="5"></div>
<div class="row"><label for="c-m">1か月に取引する日数<small>日</small></label><input id="c-m" type="number" inputmode="numeric" min="1" max="31" value="20"></div>
<div class="row"><label for="c-c">手数料・スプレッド<small>1回あたり、円</small></label><input id="c-c" type="number" inputmode="numeric" min="0" value="200"></div>
<div class="btns"><button type="button" id="c-go">計算する</button><button type="button" id="c-p2">例：取り返そうと額を5倍にしたとき</button><button type="button" id="c-again">もう一度ランダムに試す</button></div>
<div class="out" id="c-out" aria-live="polite"><p>数字を入れて「計算する」を押してください。</p></div>
<p class="note">計算のしかた：勝ち負けは五分五分、1回の勝ち額と負け額はそれぞれ元手の0%から2%のあいだでランダムに決め、勝ち負けと額の並びを1,000通り作ります。平均の増減は、その1,000通りの平均です。資金がなくなった並びは、そこで取引をやめたとして、その時の残りで数えます。ランダムなので、押すたびに少し数字が変わります。「プラスにするために必要なこと」は、この試算で出た勝ち額と負け額の平均と手数料から計算します（必要な勝率＝（負け額の平均＋手数料）÷（勝ち額の平均＋負け額の平均））。資金がなくなる確率は、その時までに元手が「元手の1%」より少なくなった割合です（このサイトの計算）。投資や特定の商品をすすめるものではありません。</p>
</div>
<script>
(function(){
var $=function(i){return document.getElementById(i)};
var yen=function(v){var s=Math.round(Math.abs(v)).toLocaleString('ja-JP');return (v<0?'－':v>0?'＋':'')+s+'円'};
var yen0=function(v){return Math.round(v).toLocaleString('ja-JP')+'円'};
var num=function(i){var v=parseFloat($(i).value);return isFinite(v)?v:0};
var P=[[1,'1か月'],[3,'3か月'],[6,'半年'],[12,'1年']],K=0.01;
function run(){
 var cap=Math.max(0,num('c-cap')),d=Math.min(100,Math.max(0,num('c-d'))),md=Math.min(31,Math.max(1,num('c-m'))),c=Math.max(0,num('c-c'));
 var a=cap*K,per=Math.round(d*md),maxN=per*12,T=1000,hits=[0,0,0,0],sums=[0,0,0,0],ws=0,wn=0,ls=0,ln=0;
 for(var t=0;t<T;t++){var m=cap,gone=-1,q=0;
  for(var k=1;k<=maxN;k++){
   if(gone<0){var x=2*a*Math.random();if(Math.random()<0.5){m+=x;ws+=x;wn++;}else{m-=x;ls+=x;ln++;}m-=c;if(m<a||m<=0){gone=k;m=Math.max(0,m);}}
   if(q<4&&k===per*P[q][0]){sums[q]+=m;q++;}
  }
  if(gone>0)for(var j=0;j<4;j++)if(gone<=per*P[j][0])hits[j]++;}
 var aw=wn?ws/wn:0,al=ln?ls/ln:0,avg=sums.map(function(v){return v/T});
 var y=avg[3]-cap;
 var h='<p class="kc-head">'+(y<0?'1年で、平均 <b>'+yen0(-y)+'</b> 減りました':'1年の平均の増減は <b>'+yen(y)+'</b> でした')+'</p>';
 h+='<p>1か月の取引：<b>'+per.toLocaleString('ja-JP')+'回</b>　この試算での1回の勝ち額の平均：<b>'+yen0(aw)+'</b>　負け額の平均：<b>'+yen0(al)+'</b></p><div class="kc-bars">';
 for(var j=0;j<4;j++){var n=per*P[j][0],rem=avg[j],ch=rem-cap,pct=cap>0?Math.max(0,Math.min(100,rem/cap*100)):0,cls=pct<=0?'zero':pct<50?'low':'';
  h+='<div class="kc-bar"><div class="kc-lab"><span>'+P[j][1]+'後（'+n.toLocaleString('ja-JP')+'回）：平均 <b>'+yen0(rem)+'</b>（'+yen(ch)+'）</span><span>資金がなくなる確率 約'+(Math.round(hits[j]/T*1000)/10)+'%</span></div>'
   +'<div class="kc-track" role="img" aria-label="'+P[j][1]+'後に残るお金は元手の'+Math.round(pct)+'%"><div class="kc-fill '+cls+'" style="width:'+pct+'%"></div></div></div>';}
 h+='</div><p>手数料・スプレッドの合計（1年、資金がなくならなかった場合）：<b>'+yen0(c*per*12)+'</b></p>';
 var need=(al+c)/(aw+al),needW=al+2*c,needL=aw-2*c;
 h+='<div class="kc-win"><p class="kc-head">結果でプラスにするために必要なこと</p><ul>'
  +'<li>勝つ確率：<b>'+(need>1?'100%を超える（勝てない）':(Math.round(need*1000)/10)+'%を超える')+'</b>（この試算の勝ち額と負け額の平均なら）</li>'
  +'<li>1回の勝ち額：平均 <b>'+yen0(needW)+'を超える</b>（勝率50%で、負け額の平均が '+yen0(al)+'なら）</li>'
  +'<li>1回の負けを抑える額：'+(needL>0?'平均 <b>'+yen0(needL)+'未満</b>（勝率50%で、勝ち額の平均が '+yen0(aw)+'なら）':'<b>0円にしても足りません</b>（手数料が勝ち額の半分以上あるため）')+'</li>'
  +'</ul><p>勝率も額も自分では決められないので、五分五分のままだと、平均では手数料の分だけ減っていきます。</p></div>';
 $('c-out').innerHTML=h;
}
$('c-go').addEventListener('click',function(){K=0.01;run();});
$('c-again').addEventListener('click',run);
$('c-p2').addEventListener('click',function(){K=0.05;run();});
run();
})();
</script>
</div></section>
'''

page = f'''<!DOCTYPE html>
<html lang="ja">
<head>
{GA}<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>稼げる話のお金の流れ｜はじめて副業ナビ</title>
<meta name="description" content="「レバレッジ取引で稼げる」「副業で稼げる」という発信の裏にあるお金の流れを、紹介報酬の仕組み、欧州で義務の「損をした口座の割合」の表示、アフィリエイト収入の調査、ステマ規制をもとに出典つきで説明します。広告や紹介リンクはありません。">
<meta name="robots" content="index,follow">
<link rel="canonical" href="https://hatyu21-png.github.io/nagare.html">
<meta property="og:type" content="article">
<meta property="og:locale" content="ja_JP">
<meta property="og:site_name" content="はじめて副業ナビ">
<meta property="og:title" content="稼げる話のお金の流れ">
<meta property="og:url" content="https://hatyu21-png.github.io/nagare.html">
<meta property="og:description" content="勝つか負けるかも、勝ち額も負け額も自分では決められない。すると1年で平均24万円減る計算に。数字を入れて確かめられる損の計算機つき。">
<meta property="og:image" content="https://hatyu21-png.github.io/og-keisan.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="1年で平均24万円減る計算。1か月後98万円から1年後76万円まで、残るお金を棒で表した図">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#ffffff">
<script type="application/ld+json">{ld}</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=DotGothic16&display=swap" rel="stylesheet">
<link href="https://fonts.googleapis.com/css2?family=M+PLUS+Rounded+1c:wght@400;500;700;800;900&family=Kaisei+Decol:wght@700&family=BIZ+UDPGothic:wght@400;700&family=Noto+Sans+JP:wght@400;500;700&display=swap" rel="stylesheet">
<style>{style}</style>
</head>
<body>
{sprite}
<header class="band"><div class="wrap">
<a class="tab" href="./" style="text-decoration:none">はじめて副業ナビ</a>
<h1>稼げる話のお金の流れ</h1>
<p class="lede">「レバレッジ取引で稼げる」「この副業で稼げる」という話を見たら、誰にお金が入る仕組みなのかを一度確かめてみてください。紹介する人は、読者がもうかったかどうかに関係なく報酬を受け取れることがあります。為替の証拠金取引、デイトレード、ビットコインなどで損をした人の割合も、確かめられた範囲で載せています。このページに広告や紹介リンクはありません。</p>
<p class="meta">最終確認 {CHECKED} ・ 特定の人やチャンネルを指すものではありません</p>
</div></header>
<nav aria-label="ページ内の目次"><div class="in"><a href="./">トップへ</a><a href="#flow">お金の流れ</a><a href="#loss">損をする口座の割合</a><a href="#product">商品別の数字</a><a href="#method">やり方で変わる</a><a href="#creator">発信する人の収入</a><a href="#stema">ステマ規制</a><a href="#check">見分け方</a><a href="#faq">よくある質問</a></div></nav>
<main>
<section class="band" id="flow"><div class="wrap">
<h2>お金の流れ：レバレッジ取引の紹介の例</h2>
<p class="intro">登場するのは3者です。</p>
<div class="mflow">
<div class="mnode you"><span class="dot r">{ic("heart")}</span><b>読む人・見る人</b>口座を開き、自分のお金で取引します</div>
<div class="mnode"><span class="dot">{ic("building")}</span><b>レバレッジ取引の会社</b>取引の手数料やスプレッドで収入を得ます</div>
<div class="mnode"><span class="dot">{ic("mega")}</span><b>紹介する人</b>記事や動画で口座開設をすすめます</div>
</div>
<div class="marrows">
<div class="marr"><span>レバレッジ取引の会社</span><span class="to">→</span><span>紹介する人</span><em>口座開設などの成果に応じた報酬。アフィリエイト会社を通して払われます</em></div>
<div class="marr loss"><span>読む人・見る人</span><span class="to">→</span><span>相場</span><em>取引の結果は自分のもの。預けた額以上の損が出ることもあります</em></div>
<div class="marr"><span>動画サイトなど</span><span class="to">→</span><span>紹介する人</span><em>見られた回数などに応じた広告収入を受け取ることもあります</em></div>
</div>
<p style="margin-top:14px">レバレッジ取引の会社の公式ページでは、掲載した広告から成果が出るとアフィリエイト会社を通して報酬を払うこと（トレイダーズ証券）や、アフィリエイトを代理店が運用していること（外為どっとコム）が案内されています。1件あたりの報酬額は、登録した人に見せる形で、公開されているページでは確かめられませんでした。</p>
<p class="src">出典：{a(MIN, "トレイダーズ証券「アフィリエイトプログラムについて」")}、{a(GAI, "外為どっとコム「アフィリエイトプログラム」")}。確認 {CHECKED}。動画サイトの広告収入は一般的な仕組みとして書いています。</p>
<div class="notice" style="margin-top:14px">{ic("check")}<p style="margin:0">紹介で報酬を受け取ること自体は違法ではなく、報酬があることを正直に示して紹介している人もいます。大切なのは、仕組みを知ったうえで自分で判断することです。</p></div>
</div></section>
<section class="band sec" id="loss"><div class="wrap">
<h2>損をした口座の割合：欧州では表示が義務</h2>
<p class="intro">欧州では、個人向けにCFD（為替の証拠金取引を含む差金決済取引）を扱う会社に、「個人の口座の何%が損をしたか」の表示が求められています。数字は直近12か月の取引で、3か月ごとに計算し直し、手数料も含めます。</p>
<div class="lossbar"><span>ESMAが調べた範囲（2018年）</span><div class="t"><i style="width:74%"></i><u style="width:26%;opacity:.35"></u></div><span class="v">74〜89%</span></div>
<div class="lossbar"><span>英国の大手の一例（表示を確認 {CHECKED}）</span><div class="t"><i style="width:73%"></i><u style="width:27%"></u></div><span class="v">73%</span></div>
<p>ESMA（欧州証券市場監督機構）は2018年3月27日、各国の分析で、個人の口座の74〜89%がふつう損をしており、平均の損失は1口座あたり1,600〜29,000ユーロだったと発表しました。英国の会社のページにも「個人投資家の口座の73%が、この会社でCFDを取引して損をしています」という表示があります。</p>
<p>これは欧州と英国の数字で、日本の数字ではありません。日本で同じような割合を公表する決まりは、このサイトでは見つけられませんでした。日本の金融庁は、外国為替証拠金取引を「証拠金以上の多額の損失が生じるおそれのある非常にリスクの高い商品」と説明しています。</p>
<p class="src">出典：{a(ESMA, "ESMA、2018年3月27日")}、{a(ESMA_PDF, "ESMA 表示の決まり（計算のしかた）")}、{a(OANDA, "OANDA Europe（英国FCAの監督）のページの表示")}、{a(FSA_FX, "金融庁「外国為替証拠金取引について」")}</p>
</div></section>
<section class="band sec" id="product"><div class="wrap">
<h2>商品別：損をした人の割合と、公表されていないもの</h2>
<p class="intro">売る側があまり大きく書かない数字を、確かめられた範囲で並べました。国や時期、数え方がそれぞれ違うので、数字どうしを直接くらべることはできません。</p>
<div class="tw"><table class="ptab">
<thead><tr><th>商品</th><th>数字</th><th>どこの、いつの数字か</th></tr></thead>
<tbody>
<tr><td>為替の証拠金取引・CFD</td><td><b>74〜89%</b>の個人口座が損</td><td>欧州各国の分析（ESMA、2018年発表）。{a(ESMA, "出典")}。日本：公表された数字は見つけられませんでした</td></tr>
<tr><td>先物のデイトレード</td><td><b>97%</b>が損</td><td>ブラジルで2013〜2015年に始め、300日以上続けた個人。銀行の窓口係より多く稼いだのは0.4%（Chague、De-Losso、Giovannetti、2020年の研究）。{a(DAY, "出典")}。日本：見つけられませんでした</td></tr>
<tr><td>ビットコイン</td><td><b>過半数</b>が損</td><td>ほぼすべての国で、暗号資産アプリの利用者の過半数がビットコインで損をしていたと推計（BIS、2023年2月20日。2015年8月〜2022年12月）。{a(BIS, "出典")}。日本：業界団体の資料にも損益の割合はありませんでした（{a(JVCEA, "日本暗号資産等取引業協会の資料")}）</td></tr>
<tr><td>投資信託</td><td>マイナスの人は<b>約14.5%</b></td><td>日本の販売会社244社の平均で、2026年3月末に運用損益がプラスの顧客は85.5%（金融庁「共通KPI」）。マイナスの割合はこのサイトの計算です。1年前の2025年3月末はプラスが71.5%で、相場によって大きく変わります。{a(KPI, "出典")}</td></tr>
<tr><td>個別の株</td><td class="none">数字なし</td><td>日本の個人で、損をした人の割合を示す公的な数字は見つけられませんでした。日本取引所グループの研究（2025年）も、利益を得やすい傾向は分析していますが、損をした人の割合は出していません。{a(JPX, "出典")}</td></tr>
</tbody></table></div>
</div></section>
<section class="band sec" id="method"><div class="wrap">
<h2>同じ「投資」でも、やり方で結果は大きく変わる</h2>
<p class="intro">上の表で損をした人が多いのは、借りたお金のように大きな額を動かす取引や、短い期間で売り買いをくり返すやり方です。投資のすべてが損をするわけではありません。</p>
<div class="grid2">
<div class="item"><div class="ih"><span class="dot r">{ic("clock")}</span><h3>短い期間でくり返す売り買い</h3></div><p>ブラジルの研究では、先物のデイトレードを300日以上続けた人の97%が損をしていました。欧州のCFDでも、個人口座の74〜89%が損をしていました。</p></div>
<div class="item"><div class="ih"><span class="dot">{ic("trend")}</span><h3>分散して、長く少しずつ積み立てる</h3></div><p>金融庁は、資産や地域を分散した積立投資を長期間続けると、元本割れする可能性が低くなる傾向があると説明しています。1995年から2015年に国内外の株式と債券へ同じ割合で積み立てた例では、年平均4.0%でした（同じ期間の定期預金は年平均0.1%）。</p></div>
</div>
<p>これは過去の実績で、将来の結果を約束するものではありません。金融庁も、投資信託には元本割れのリスクがあり、途中で売ったり積立をやめたりすると効果が弱まると書いています。このページは特定の商品や投資をすすめるものではありません。</p>
<p class="src">出典：{a(TSUMI, "金融庁「ちょっとずつ、資産形成を始めてみませんか？」")}、{a(DAY, "Chague ほか（2020）")}、{a(ESMA, "ESMA（2018）")}</p>
</div></section>
<section class="band sec" id="creator"><div class="wrap">
<h2>発信する人も、多くは少額</h2>
<p class="intro">紹介する側なら必ず稼げる、というわけでもありません。アフィリエイトをしている人への調査では、ひと月の収入は次のとおりでした。</p>
<div class="inc">{inc}</div>
<p style="margin-top:12px">「収入はない」人が30.3%で、1万円未満までを合わせると{under10k}%です。一方で、月100万円以上の人も13.3%います。一部の人に収入が集まる形です。</p>
<p class="src">出典：{a(AMA, "アフィリエイトマーケティング協会「アフィリエイト・プログラムに関する意識調査2025」")}（2025年4月、有効回答1,374件。アフィリエイトをしている人が自分で答えた調査です）。割合はこのサイトが件数から計算しました。</p>
</div></section>
<section class="band sec" id="stema"><div class="wrap">
<h2>広告なのに広告と分からない表示は、違反です</h2>
<div class="grid2">
<div class="item"><div class="ih"><span class="dot">{ic("doc")}</span><h3>2023年10月1日から</h3></div><p>広告であることを隠した表示（ステルスマーケティング）は、景品表示法の違反になりました。会社が頼んだインフルエンサーなどの投稿も、SNS、レビュー、テレビ、雑誌などが対象です。</p></div>
<div class="item"><div class="ih"><span class="dot">{ic("building")}</span><h3>処分されるのは広告主</h3></div><p>規制の対象は、商品やサービスを売る会社（広告主）です。頼まれて投稿したインフルエンサーなどは、規制の対象にはなりません。</p></div>
</div>
<p class="src">出典：{a(CAA, "消費者庁「令和5年10月1日からステルスマーケティングは景品表示法違反となります。」")}</p>
</div></section>
<section class="band sec" id="shikumi"><div class="wrap">
<h2>多くの人がもうからない仕組みと、心のくせ</h2>
<p class="point">「老後に備えて増やそう」という情報は多いですが、やり方によっては多くの人が損をする仕組みがあります。</p>
<p class="intro">国がすすめる長期・積立・分散と、レバレッジ取引や短い期間の売り買い、借りたお金での取引は、同じ「投資」でも性質がちがいます。ここでは分けて書きます。特定の商品をすすめたり、投資そのものを否定したりするものではありません。下の題目を押すと中身が開きます。</p>
<div class="asks">
<details class="ask"><summary>1. 少しの元手で大きく取引できるぶん、損も大きい</summary><p class="asknote" style="margin-top:0">個人の為替の証拠金取引では、取引額の4%以上の証拠金（最大25倍の取引）が必要です。金融庁は、証拠金以上の損失が出るおそれがあり、相場が急に動くと強制的な決済（ロスカット）があっても証拠金を超える損が出ることがあると説明しています。欧州では、為替の証拠金取引を含むCFDの個人口座の74〜89%が損をしていました。</p><div class="askwin" style="margin-bottom:10px"><p class="asklabel">▶ 気をつけること</p><p class="askq">「少しの元手で大きく増やせる」は、損も大きくなる仕組みの言いかえだと覚えておく。</p></div><p class="src" style="margin:0 14px 14px">出典：{a(FSA_FX, "金融庁「外国為替証拠金取引について」")}、{a(ESMA, "ESMA、2018年")}</p></details>
<details class="ask"><summary>2. 株でも危ないやり方がある</summary><p class="asknote" style="margin-top:0">株の信用取引は、少ない保証金で多くの取引ができるぶん、損が差し入れた保証金を上回るおそれがあります。保証金が売買代金の30%を下回ると、追加のお金を入れる必要があり、入れないと損を出したまま決済されることがあります。また、一つの銘柄だけに投資するより、値動きの違う資産に分けるほうが値動きをある程度おさえられるとされています。</p><div class="askwin" style="margin-bottom:10px"><p class="asklabel">▶ 気をつけること</p><p class="askq">「信用取引で何倍にも」「この一銘柄に全部」とすすめられたら、損が元手を超えたり、一度に大きく減ったりするやり方だと確かめる。</p></div><p class="src" style="margin:0 14px 14px">出典：{a(NOMURA_SHIN, "野村證券「オンライン信用取引のリスクに関する説明事項」")}、{a(NISA_BASIC, "金融庁 NISA特設ウェブサイト「資産形成の基本」")}</p></details>
<details class="ask"><summary>3. 売り買いが多いほど、手数料で差がつく</summary><p class="asknote" style="margin-top:0">アメリカの6万を超える世帯の取引記録（1991〜1996年）を調べた研究では、手数料を引く前の成績は市場の平均並み（年17.7%）でしたが、引いた後は年15.3%でした。いちばんよく売り買いした2割の世帯は年10.0%にとどまり、研究者は自分の判断を信じすぎる心のくせで説明しています。ブラジルで先物のデイトレードを300日以上続けた人の97%は損をしていました。</p><div class="askwin" style="margin-bottom:10px"><p class="asklabel">▶ 気をつけること</p><p class="askq">毎日のように売り買いするやり方をすすめられたら、手数料と、損をした人の割合を聞く。</p></div><p class="src" style="margin:0 14px 14px">出典：{a(BO, "Barber・Odean「The Common Stock Investment Performance of Individual Investors」")}、{a(DAY, "Chague ほか（2020）")}</p></details>
<details class="ask"><summary>4. 長期・積立・分散は、考え方がちがう</summary><p class="asknote" style="margin-top:0">金融庁は、長く続けると複利の効果が大きくなること、決まった額を続けて買う積立、値動きの違う資産に分ける分散を、資産づくりの基本として説明しています。そのうえで、株や投資信託には元本割れのおそれもあるとしています。日本の投資信託では、2026年3月末に運用損益がプラスの顧客が85.5%でした。レバレッジ取引や短期の売り買いとは、同じ「投資」でも性質がちがいます。</p><div class="askwin" style="margin-bottom:10px"><p class="asklabel">▶ 気をつけること</p><p class="askq">「増やせる」と言われたら、どのやり方の話か、元本割れのおそれがあるかを確かめる。</p></div><p class="src" style="margin:0 14px 14px">出典：{a(NISA_BASIC, "金融庁 NISA特設ウェブサイト「資産形成の基本」")}、{a(KPI, "金融庁 共通KPI（2026年9月18日）")}</p></details>
<details class="ask"><summary>5. 運営会社とすすめる側は、どこから収入を得ているか</summary><p class="asknote" style="margin-top:0">少ない元手で大きく取引できるしくみでは、利用者がもうかっても損をしても、取引のたびに手数料やスプレッド（買う値段と売る値段の差）が会社に入る形があります。取引の回数が増えるほど、会社の収入は増えやすくなります。金融庁は、店頭での為替の証拠金取引は業者と利用者の相対取引（業者が取引の相手になる）だと説明しています。業者は相場の動きによる損を減らすため、ほかの金融機関とも取引（カバー取引）をしますが、その割合は業者ごとに違います。紹介した人には、口座開設などの成果で報酬が払われる仕組みもあります（このページの「お金の流れ」）。</p><div class="loop" role="img" aria-label="考え方の図：運営会社に手数料が入り、そのお金で広告を出し、新しい利用者が集まり、取引が増えて、また運営会社に手数料が入る、という輪"><p class="loopt">▶ お金の輪（考え方の図）</p><ol><li>利用者が取引するたびに、運営会社に手数料などが入る</li><li>そのお金で、広告をたくさん出す</li><li>広告を見た人が、新しく始める</li><li>取引が増えて、また1にもどる</li></ol></div><p class="asknote">この輪はこのサイトの考え方を図にしたものです。国内には、個人の為替の証拠金取引は最大25倍まで、という決まりや、業者の登録の制度、広告だと隠した表示（ステルスマーケティング）の禁止があります。それでも広告やSNSで誘う手口は多いので、自分で見分けることが大切です。投資信託でも、買うときの手数料は販売会社に、持っている間の手数料（信託報酬）は運用会社・販売会社・信託銀行などに配られます。手数料がかからない投資信託もあります。</p><div class="askwin" style="margin-bottom:10px"><p class="asklabel">▶ 気をつけること</p><p class="askq">「少ない元手で大きな利益」とすすめられたら、利用者の勝ち負けに関係なく、だれにお金が入る仕組みかを考える。</p></div><p class="src" style="margin:0 14px 14px">出典：{a(FSA_FX, "金融庁「外国為替証拠金取引について」")}、{a(FSA_MU, "金融庁 無登録で金融商品取引業を行う者の名称等について")}、{a(CAA, "消費者庁 ステルスマーケティング規制")}、{a(MIN, "トレイダーズ証券「アフィリエイトプログラムについて」")}、{a(NAM_COST, "野村アセットマネジメント「投資信託のコスト」")}</p></details>
<details class="ask"><summary>6. 数字で見る：会社の利益と、損をした利用者の割合</summary><p class="asknote" style="margin-top:0">イギリスのレバレッジ取引の大手、IGグループの2025年5月期の決算では、売上が10億7,590万ポンド、税引前利益が4億9,920万ポンドでした。売上のおよそ46%が税引前の利益として残った計算です（このサイトが計算）。同じ会社は、自社のサイトで「個人の口座の70%が、この会社でのCFDなどの取引で損をしている」と表示しています。</p><div class="loop"><p class="loopt">▶ 損をした個人の割合（取引と期間はそれぞれ違います）</p><ol><li>欧州：CFD（為替の証拠金取引を含む）の個人口座の74〜89%（2018年発表）</li><li>イギリスのIGグループ：個人口座の70%（同社サイトの表示、2026年12月に確認）</li><li>ブラジル：先物のデイトレードを300日以上続けた人の97%（2020年の研究）</li><li>日本：レバレッジ取引で損をした個人の割合を示す公的な数字は、このサイトでは見つけられませんでした</li></ol></div><p class="asknote">これはレバレッジ取引や短期の売り買いの数字で、投資全体の数字ではありません。日本の投資信託では、2026年3月末に運用損益がプラスの顧客が85.5%でした。</p><p class="src" style="margin:0 14px 14px">出典：{a(IG_RES, "IG Group Holdings plc「Results for the financial year ended 31 May 2025」（2025年7月24日）")}、{a(IG_UK, "IG（英国）サイトの表示")}、{a(ESMA, "ESMA、2018年")}、{a(DAY, "Chague ほか（2020）")}、{a(KPI, "金融庁 共通KPI（2026年9月18日）")}</p></details>
<details class="ask"><summary>7. 損を取り返したくなる・信じすぎる・みんなに合わせる</summary><p class="asknote" style="margin-top:0">損をしたときの痛みは、同じだけ得をした喜びより大きく感じやすいとされています。使ったお金や時間をむだにしたくなくて、損だと分かっていてもやめられないことや、多くの人が支持しているものを良いと思ってしまうこともあるとされています。</p><div class="askwin" style="margin-bottom:10px"><p class="asklabel">▶ 気をつけること</p><p class="askq">「取り返したい」と思った日は、売り買いしない。くわしくは「はじめての副業ガイド」の「人の判断のくせ」へ。</p></div><p class="src" style="margin:0 14px 14px">出典：{a(HOSHINO, "星野崇宏「消費者被害と行動経済学」消費者委員会 専門調査会の資料（2024年）")}、{a(HAKUSHO, "消費者庁「消費者白書」特集")}</p></details>
<details class="ask"><summary>8. 頭では分かっていても、心のくせが損の計算を悪くする</summary><p class="asknote" style="margin-top:0">損をしやすい取引には、数字の上で不利な仕組みがあります（1、3、6を参照）。そこに人の心のくせが重なると、計算がさらに悪い方へずれやすくなります。4つに分けて、計算の例と一緒に書きます。計算の例はこのサイトが作ったもので、実際の取引の結果ではありません。</p><p class="asknote"><b>① 損を確定させたくない</b>：実験では、損をしたときの気持ちの重さは、同じ額を得たときの約2.25倍と見積もられています。1万の口座の取引記録を調べた研究では、値上がりした株は売り、値下がりした株は持ち続けやすい傾向が見られました。たとえば「利益1万円・損1万円」で区切るつもりでも、利益は5千円で早く確定し、損は5万円まで持ち続けると、損をしないために必要な勝率は約91%になります（5万÷5万5千。1万円ずつなら50%。手数料は除く）。</p><p class="asknote"><b>② ドキドキが、取引の回数を増やす</b>：サルの実験では、報酬がもらえるかどうか分からない場面ほど、報酬の時までドーパミンを出す神経の活動がじわじわ高まる反応が見つかっています。人でも、お知らせやポイントで取引の回数が増えることが実験で分かっています（9を参照）。たとえば1回の取引で手数料やスプレッドが200円かかると、勝ち負けが五分でも、500回で10万円減ります。</p><p class="asknote"><b>③ 取り返そうとして、1回の額を上げる</b>：使ったお金や時間をむだにしたくない気持ちや、損を取り返したくなる気持ちは7で紹介しました。勝つ確率が55%、勝ちと負けが同じ額の賭けを続ける単純な計算では、資金を20回分に分けて賭けると、資金がなくなる確率は約1.8%です。1回の額を5倍にして4回分にすると、約45%に上がります（計算は、負ける確率÷勝つ確率を、回数分かけたもの）。</p><p class="asknote"><b>④ 都合のよい考え方に書きかえる</b>：証券会社の顧客の調査と取引記録を合わせた研究では、自分の成績がよかった後ほど「結果は自分の腕のおかげ」と考える人が多くなりました。損が続いても、手数料を「勝つための経費」、たまたまの勝ちを「上達のしるし」と考えると、やめどきが見えにくくなります（このサイトの考え）。</p><div class="loop"><p class="loopt">▶ 心のくせが計算をずらす流れ（このサイトの考え）</p><ol><li>ドキドキを求めて取引が増え、手数料で少しずつ減る</li><li>利益は早く、損は遅く確定して、大きな損が出る</li><li>取り返そうと額を上げ、資金がなくなる確率が上がる</li><li>「次は勝てる」と考えて、また1にもどる</li></ol></div><p class="asknote">意志の強さだけで、この流れに逆らうのはむずかしいことです。だからこそ、始める前に決まりを作っておきます（このサイトの考え）。</p><div class="askwin" style="margin-bottom:10px"><p class="asklabel">▶ 気をつけること</p><p class="askq">始める前に「1回の損の上限」と「やめる条件」を書いておく。損が出た日は、額を上げない。</p></div><p class="src" style="margin:0 14px 14px">出典：{a(TK92, "Tversky・Kahneman「Advances in Prospect Theory」1992年")}、{a(ODEAN98, "Odean「Are Investors Reluctant to Realize Their Losses?」1998年")}、{a(FIORILLO, "Fiorillo ほか、Science 2003年")}、{a(HP14, "Hoffmann・Post、2014年")}、{a(HOSHINO, "星野崇宏「消費者被害と行動経済学」（2024年）")}、{a(FCA_DEP, "英国金融行動監視機構（FCA）発表 2024年6月20日")}</p></details>
<details class="ask"><summary>9. お金の流れに、脳が負けやすい作りが組みこまれている</summary><p class="asknote" style="margin-top:0">運営会社の収入は、取引の回数が増えるほど増えやすい形があります（5を参照）。そのため、アプリや広告には、人の心のくせに働きかけて売り買いを増やす作りが入ることがあります。アメリカの証券取引委員会（SEC）は2021年8月27日、ゲームのような機能や、行動をうながすしかけについて広く意見を募りました。委員長は、こうした機能が取引の回数を増やしたり、商品ややり方を変えさせたりするおそれがあると述べています。</p><p class="asknote">イギリスの金融行動監視機構（FCA）が9,000人を超える人で行った実験（2024年6月発表）では、スマホへのお知らせ（プッシュ通知）で取引の回数が11%、ポイントや抽選で12%増えました。値動きの大きい商品で取引する割合も、お知らせで8%、ポイントや抽選で6%増えています。お金の知識が少ない人や、18〜34歳の人で影響が大きく出やすい結果もありました。</p><div class="loop"><p class="loopt">▶ 実験で調べられた作り</p><ol><li>お知らせが届いて、つい開いて売り買いする</li><li>ポイントや抽選、利用者の順位表で、ゲームのように感じる</li><li>値段が点滅して、急がないといけない気持ちになる</li></ol></div><p class="asknote">日本で同じことを調べた公的な数字は、このサイトでは見つけられませんでした。</p><div class="askwin" style="margin-bottom:10px"><p class="asklabel">▶ 気をつけること</p><p class="askq">投資アプリのお知らせは切っておき、売り買いするかどうかは落ち着いた時間に決める。ポイントや順位は、取引を増やすための作りかもしれないと考える。</p></div><p class="src" style="margin:0 14px 14px">出典：{a(SEC_DEP, "米国証券取引委員会（SEC）発表 2021年8月27日")}、{a(FCA_DEP, "英国金融行動監視機構（FCA）発表 2024年6月20日")}</p></details>
<details class="ask"><summary>10. 広告やSNSが使う心の手口</summary><p class="asknote" style="margin-top:0">金融庁は、SNSの投資詐欺で、非公開のグループチャットに誘い、もうかっているふりをするサクラを置く、要人の画像を使った偽ニュースや「政府公認」のような偽の表示で信用させる、偽のアプリで利益があるように見せる、といった手口を挙げています。「本日限り」のような売り方はうそのことも少なくないとされています。</p><div class="askwin" style="margin-bottom:10px"><p class="asklabel">▶ 気をつけること</p><p class="askq">SNSで知り合った人から投資の話が来たら、お金を払う前に金融庁の警告一覧で業者名を確かめ、迷ったら188に相談する。</p></div><p class="src" style="margin:0 14px 14px">出典：{a(FSA_SNS, "金融庁「それ詐欺です！SNS上の投資勧誘にご注意ください！」")}、{a(FSA_MU, "金融庁 無登録で金融商品取引業を行う者の名称等について")}、{a(HAKUSHO, "消費者庁「消費者白書」特集")}</p></details>
<details class="ask"><summary>11. 動画や配信も、お金の仕組みで成り立っている</summary><p class="asknote" style="margin-top:0">発信する人の中には、会社から頼まれた紹介（案件）や、紹介リンク（アフィリエイト）で収入を得ている人がいます。役に立つ発信もたくさんありますが、話の中身と、その人の収入の仕組みは分けて考えます。広告であることを隠した表示は、2023年10月1日から景品表示法の違反です。</p><div class="askwin" style="margin-bottom:10px"><p class="asklabel">▶ 気をつけること</p><p class="askq">「PR」「広告」「提供」の表示があるか、紹介リンクで収入が入る話かを見る。表示がなくても、すすめられた商品は公式の情報で確かめる。</p></div><p class="src" style="margin:0 14px 14px">出典：{a(CAA, "消費者庁「令和5年10月1日からステルスマーケティングは景品表示法違反となります。」")}、{a(AMA, "アフィリエイトマーケティング協会「アフィリエイト・プログラムに関する意識調査2025」")}</p></details>
<details class="ask"><summary>12. 「負けない方法」を調べる前に、まず止まる</summary><p class="asknote" style="margin-top:0">一度始めると、やめるのはとてもむずかしくなることがあります。厚生労働省の依存症の資料は、くり返すうちに脳の報酬系が「続けたい」という命令を本人の意思と関係なく出すようになり、「ほどほど」でやめられなくなると説明しています。そして、この取引の作りには、抜け出す仕組みがほぼありません（このサイトの考え）。だから、いちばんの守りは、始める前に立ち止まることです。すでに始めている人は、ひとりで抱えずに、だれかに話してください。回復の道と相談先があります（下を参照）。</p>
<p class="asknote">損をしたあとに「負けない方法」を調べると、取引の会社が書いた解説が出てくることがあります。そうした会社には、利用者がもうかっても損をしても、取引のたびに手数料やスプレッドが入る形があります（5を参照）。書いた側の収入の仕組みを知ったうえで読みます。</p>
<p class="asknote">「感情を抑える」「自分のルールを守る」「なくなってもよいお金で」という助言は、それ自体はまちがいではありません。ただ、損の痛みは同じ額の得の約2.25倍と見積もられ、値下がりしたものほど持ち続けやすい傾向も見つかっています（8を参照）。厚生労働省の依存症の資料も、「負けたお金はギャンブルで取り返そう」という考え方を、依存が進むときにあらわれる考え方のゆがみとして挙げています。分かっていても、守るのはむずかしいことがあります。</p>
<p class="asknote">続け方の情報は多くても、「いったんやめる」という選択肢は目立ちにくいと、このサイトは考えています。</p>
<p class="asknote">大きな損や借金で頭がいっぱいになると、とてもつらい気持ちになり、落ち着いて考えられなくなることがあります。そんなときこそ、ひとりで抱えずに、だれかに話してください。借金は法テラスに相談でき、依存症も治療と支援で回復できると厚生労働省はしています。</p><div class="askwin" style="margin-bottom:10px"><p class="asklabel">▶ つらいときの相談先</p><ul style="margin:0;padding-left:1.3em"><li>こころの健康相談統一ダイヤル：0570-064-556（受付の曜日と時間は都道府県によってちがいます）</li><li>いのちの電話：0120-783-556（無料、毎日16時から21時）</li><li>借金の相談：法テラス・サポートダイヤル 0570-078374（平日9時から21時、土曜9時から17時）</li><li>お金の契約のトラブル：消費者ホットライン 188</li><li>依存症の相談先：<a href="https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/0000070789.html" target="_blank" rel="noopener">厚生労働省の依存症対策のページ</a></li></ul></div><div class="askwin" style="margin-bottom:10px"><p class="asklabel">▶ 気をつけること</p><p class="askq">損をしたら、続け方を調べる前に、まず取引を止める。やめる・休むも立派な選択肢として考え、ひとりで決めずに家族や188、<a href="https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/0000070789.html" target="_blank" rel="noopener">厚生労働省の依存症対策のページ</a>にある相談先に話す。</p></div><p class="src" style="margin:0 14px 14px">出典：<a href="https://izonsho.mhlw.go.jp/pdf/leaf_gbl.pdf" target="_blank" rel="noopener">厚生労働省 依存症の啓発資料「ギャンブル等依存症」</a>、<a href="https://www.mhlw.go.jp/mamorouyokokoro/soudan/tel/index.html" target="_blank" rel="noopener">厚生労働省「まもろうよ こころ」電話相談</a>、<a href="https://www.fsa.go.jp/policy/kashikin/poster2026.pdf" target="_blank" rel="noopener">金融庁 多重債務の相談ポスター（2026年）</a>、<a href="https://www.kantei.go.jp/jp/singi/gambletou_izonsho/setsumeikai/dai2/siryou5.pdf" target="_blank" rel="noopener">厚生労働省「ギャンブル等依存症に係る行政施策について」</a>。この項目の数字は8と同じ出典です</p></details>
<details class="ask"><summary>13. 体験談：「いつか勝てる」と信じて続けていたころ</summary><p class="asknote" style="margin-top:0">このサイトの作り手が、自分で為替の証拠金取引をしていたころの体験です。ひとりの体験なので、すべての人に当てはまるわけではありません。</p>
<p class="asknote">はじめは、「経験を積めばいつか勝てるようになる。勝てるようになれば、将来の安定にも、老後のお金にもつながる」と本気で考えていました。「多くの人は負けるけれど、一部の人は勝てるようになる」という話を聞いていたので、今の負けは、勝てる側に入るために必要な経験だと思っていました。</p>
<p class="asknote">ところが途中から、取引すること自体が楽しみになっていきました。脳が取引を求めているような感じで、最初の「お金を増やす」という目的は、いつのまにか消えていました。</p>
<p class="asknote">続けている間は、「自分はほかの人とはちがう経験を積んでいる。この経験は自分だけのもので、将来きっと役に立つ」と本気で思っていました。そう信じているからこそ、なおさらやめにくくなります。落ち着いてまわりを見れば、どんどん深みにはまっていると分かるはずなのに、そのことにすら気づけなくなっていきました。</p>
<p class="asknote">負けが続くと、頭では「やめたい」と思います。それでも気持ちのほうが「やめるな」と言ってきて、やめたくても、やめられませんでした。本当に危ないところまで来たとき、ようやく頭のほうが「やめろ」と強く言ってくれて、抜け出すことができました。</p>
<p class="asknote">ふり返ると、「お金を増やす」という目的から入ると、それを達成できないかぎり、やめる理由が見つかりにくくなります。そして「いつか自分も勝ち残る一部に入れる」という思いが、続ける理由になっていました。</p>
<p class="asknote"><b>「自分は大丈夫」と思う人ほど</b>：私の実感では、こうしたものにはまりやすいのは、「自分は大丈夫」と思っている人です。研究でも、多くの人は悪いことが自分に起きる確率を、まわりの人より低く見積もりやすいとされています。また、アメリカの3万5千を超える世帯の取引記録（1991〜1997年）を調べた研究では、自分の判断を信じすぎる傾向が強いとされる男性は、女性より約45%多く売り買いしていました。売り買いで下がった年の成績は、男性が2.65ポイント、女性が1.72ポイントでした。「自分は大丈夫」と思うほど、立ち止まるきっかけを逃しやすいと、このサイトは考えています。</p>
<p class="asknote"><b>勝ち残る人は、どれくらいいるのか</b>：台湾のデイトレーダーを1992〜2006年にわたって調べた研究では、手数料を引いたあとも安定して利益を出せた人は1%未満でした。ブラジルで先物のデイトレードを始めて300日以上続けた人を調べた研究では、97%が損をし、銀行の窓口係の日給（54ドル）より多く稼げた人は0.4%でした。どちらも為替ではなく株や先物の研究です。「ある1年に勝った人」と「何年も勝ち続ける人」は別で、長く勝ち続ける人はとても少ないと、このサイトは考えています。</p>
<div class="askwin" style="margin-bottom:10px"><p class="asklabel">▶ つらいときの相談先</p><ul style="margin:0;padding-left:1.3em"><li>こころの健康相談統一ダイヤル：0570-064-556（受付の曜日と時間は都道府県によってちがいます）</li><li>いのちの電話：0120-783-556（無料、毎日16時から21時）</li><li>借金の相談：法テラス・サポートダイヤル 0570-078374（平日9時から21時、土曜9時から17時）</li><li>お金の契約のトラブル：消費者ホットライン 188</li><li>依存症の相談先：<a href="https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/0000070789.html" target="_blank" rel="noopener">厚生労働省の依存症対策のページ</a></li></ul></div><div class="askwin" style="margin-bottom:10px"><p class="asklabel">▶ 気をつけること</p><p class="askq">「今の負けは勝つための経験」と思い始めたら、続け方を調べる前に、まず取引を止める。ひとりで決めずに、上の相談先や家族に話す。</p></div><p class="src" style="margin:0 14px 14px">出典：<a href="https://doi.org/10.1016/j.finmar.2013.05.006" target="_blank" rel="noopener">Barber ほか「The cross-section of speculator skill: Evidence from day trading」（2014年）</a>、{a(DAY, "Chague ほか「Day Trading for a Living?」（2020年）")}、<a href="https://cancercontrol.cancer.gov/brp/research/constructs/optimistic-bias" target="_blank" rel="noopener">米国国立がん研究所「Optimistic Bias」（Weinstein 1980年の研究の紹介）</a>、<a href="https://ideas.repec.org/a/oup/qjecon/v116y2001i1p261-292..html" target="_blank" rel="noopener">Barber・Odean「Boys will be Boys」（2001年）</a>、<a href="https://izonsho.mhlw.go.jp/pdf/leaf_gbl.pdf" target="_blank" rel="noopener">厚生労働省 依存症の啓発資料「ギャンブル等依存症」</a>。相談先は12と同じ出典です</p></details>
</div>
</div></section>
{CALC}
<section class="band sec" id="check"><div class="wrap">
<h2>「稼げる」と言われたときの見分け方</h2>
<ol class="ck">
<li><span class="n">1</span><div><b>その人に紹介の報酬が入るか</b>「広告」「PR」「アフィリエイト」などの表示を探します。表示がなくても、広告でないとは限りません。</div></li>
<li><span class="n">2</span><div><b>損をした話も書いてあるか</b>もうけた画面だけで、損をした期間や手数料が出てこない話は、一部だけを見せている可能性があります。</div></li>
<li><span class="n">3</span><div><b>損をする人の割合に触れているか</b>欧州の表示のように、多くの口座が損をすることがある商品です。リスクの説明がない話は疑ってかまいません。</div></li>
<li><span class="n">4</span><div><b>「誰でも」「必ず」「すぐに」と言っていないか</b>こうした言葉と、申し込みを急がせる話はセットで出てきやすいです。</div></li>
<li><span class="n">5</span><div><b>業者は登録を受けているか</b>金融庁の「金融事業者一括検索機能」で確かめられます。{a(FSA_SNS, "金融庁の注意喚起")}も参考になります。</div></li>
</ol>
<p class="src">見分け方は、上の出典をもとにこのサイトがまとめたものです。<a href="kiki.html">お金と詐欺の危機管理</a>もあわせてどうぞ。</p>
</div></section>
<section class="band sec" id="faq"><div class="wrap">
<h2>よくある質問</h2>
<div class="grid2">{faq}</div>
</div></section>
</main>
<footer class="band"><div class="wrap"><p class="meta" style="margin:0"><a href="./">はじめて副業ナビ</a> ・ {CHECKED}更新</p></div></footer>
</body>
</html>
'''
open(os.path.join(site, 'nagare.html'), 'w', encoding='utf-8').write(page)
print('built nagare.html', under10k)
# simple look (see data/simple.py)
import runpy as _rp
_rp.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'simple.py'))['apply'](os.path.join(site, 'nagare.html'))
