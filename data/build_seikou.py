#!/usr/bin/env python3
"""Build seikou.html (成功した人と、うまくいかなかった人). Well-known people who became rich, what each did,
what happened to people who did not succeed (data and anonymous cases from public sources), and what made the difference.
Usage: python3 -I data/build_seikou.py SITE_DIR
Rules: famous people are named only with their own published words, company filings or major reporting, and the page says which.
No defamatory claims. People who did not succeed are never named: only data and anonymous public cases.
Every figure has a named source and year. The site's own reading is labelled as such, separate from the data.
No ads, no product or service recommendations, no investment advice.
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
 'zozo': ('https://edinetdb.jp/company/E05725/history', '株式会社ZOZO 有価証券報告書「沿革」（EDINET DB の公開ページ）'),
 'zozo2': ('https://www.itmedia.co.jp/news/article/1909/12/1190912153/', 'ITmedia NEWS「ヤフーがZOZO買収に至った理由とは？」（2019年9月12日）'),
 'zozo3': ('https://group.softbank/ja-JP/news/press/20190912', 'ソフトバンクグループ「ヤフーによるZOZO株式の公開買付けの開始予定に関するお知らせ」（2019年9月12日）'),
 'uniqlo': ('https://www.fastretailing.com/jp/about/history/2003.html', 'ファーストリテイリング「沿革 1949年〜2003年」'),
 'yanai': ('https://www.shinchosha.co.jp/book/464201/', '新潮社『一勝九敗』（柳井正著、2003年）の紹介ページ'),
 'ando': ('https://www.nippon.com/ja/views/b07206/', 'nippon.com「安藤百福：インスタントラーメンを生んだ発明家」（2018年4月18日）'),
 'ando2': ('https://www.gov-online.go.jp/hlj/ja/november_2024/november_2024-05.html', '政府広報オンライン Highlighting Japan（2024年11月号）'),
 'rowling': ('https://news.harvard.edu/gazette/story/2008/06/text-of-j-k-rowling-speech', 'ハーバード大学 Harvard Gazette：J.K.ローリングのスピーチ全文（2008年6月5日）'),
 'jobs': ('https://news.stanford.edu/stories/2005/06/youve-got-find-love-jobs-says', 'スタンフォード大学 Stanford Report：スティーブ・ジョブズのスピーチ全文（2005年6月12日）'),
 'sanders': ('https://www.smithsonianmag.com/smithsonian-institution/how-colonel-sanders-made-kentucky-fried-chicken-american-success-story-180955806/', 'スミソニアン誌「How Colonel Sanders Made Kentucky Fried Chicken an American Success Story」（2015年7月6日）'),
 'kfc': ('https://global.kfc.com/our-history', 'KFC「Our History」'),
 'bezos': ('https://achievement.org/video/jeff-bezos-12/', 'Academy of Achievement：ジェフ・ベゾスのインタビュー動画（2001年の受賞者の記録）'),
 'bls': ('https://www.bls.gov/opub/ted/2024/34-7-percent-of-business-establishments-born-in-2013-were-still-operating-in-2023.htm', 'アメリカ労働統計局（BLS）「2013年に生まれた事業所の34.7%が2023年も営業」（2024年1月12日）'),
 'hakusho': ('https://www.chusho.meti.go.jp/pamflet/hakusyo/H29/PDF/chusho/04Hakusyo_part2_chap1_web.pdf', '中小企業庁『2017年版 中小企業白書』第2部第1章 コラム2-1-2（109ページ）'),
 'jfc': ('https://www.jfc.go.jp/n/findings/pdf/ronbun2202_01.pdf', '日本政策金融公庫総合研究所 井上考二「2016年に開業した企業の5年間の動向」日本政策金融公庫論集 第54号（2022年2月）'),
 'jil': ('https://www.jil.go.jp/institute/research/2024/documents/0245_01.pdf', '労働政策研究・研修機構『副業者の就労に関する調査』調査シリーズNo.245（2024年、調査は2022年10月）46ページ'),
 'kokusen': ('https://www.kokusen.go.jp/news/data/n-20231027_1.html', '国民生活センター「【20代特に注意！】簡単に稼げるという副業」（2023年10月27日）'),
 'denrell': ('https://www.gsb.stanford.edu/faculty-research/publications/vicarious-learning-undersampling-failure-myths-management', 'Denrell（2003年）「Vicarious Learning, Undersampling of Failure, and the Myths of Management」Organization Science（スタンフォード大学の紹介ページ）'),
 'luck': ('https://arxiv.org/abs/1802.07068v3', 'Pluchino・Biondo・Rapisarda（2018年）「Talent vs Luck」（Advances in Complex Systems、arXiv）'),
}
def src(*keys): return '<p class="src">出典：' + '、'.join(a(*S[k]) for k in keys) + '</p>'

style += '''
/* SEIKOU: */
.src{font-size:15px;margin:6px 0 14px}
.sk-person{border:2px solid var(--rule);border-radius:10px;padding:12px 14px;margin:12px 0;background:var(--paper)}
.sk-person h3{margin:0 0 6px}
.sk-person ul{margin:6px 0 0;padding-left:1.2em}
.sk-tag{display:inline-block;font-size:14px;padding:1px 8px;border-radius:999px;background:var(--panel);margin-left:6px;vertical-align:middle}
.sk-chart{margin:12px 0 6px;padding:12px 14px;border:2px solid var(--rule);border-radius:10px;background:var(--paper)}
.sk-chart b.sk-title{display:block;margin-bottom:8px}
.sk-row>span:first-child{white-space:nowrap}
.sk-row{display:grid;grid-template-columns:7.5em 1fr auto;align-items:center;gap:8px;margin:6px 0}
.sk-track{height:18px;background:var(--panel);border-radius:4px;overflow:hidden}
.sk-fill{height:100%;background:var(--slate)}
.sk-fill.sk-b{background:var(--sun)}
.sk-fill.sk-c{background:var(--red)}
.sk-val{text-align:right;font-weight:700;white-space:nowrap;min-width:3.6em}
.sk-pair{margin:10px 0}
.sk-pair>span{display:block;font-weight:700;margin-bottom:2px}
.sk-legend{font-size:15px;margin:4px 0 0}
.sk-legend i{display:inline-block;width:12px;height:12px;border-radius:2px;vertical-align:middle;margin:0 4px 0 10px}
.sk-legend i:first-child{margin-left:0}
.sk-dots{display:grid;grid-template-columns:repeat(10,1fr);gap:4px;max-width:300px;margin:8px 0}
.sk-dots span{aspect-ratio:1;border-radius:3px;background:var(--rule)}
.sk-dots span.on{background:var(--slate)}
.sk-view{border:3px solid var(--ink);background:#fff8e1;padding:12px 14px;margin:12px 0}
.title-row{display:flex;align-items:center;gap:16px}
.title-row h1{margin:0}
.title-art{flex:none;width:72px;height:72px}
@media(max-width:600px){.title-row{gap:12px}.title-art{width:52px;height:52px}.sk-row{grid-template-columns:6em 1fr auto;gap:6px}}
'''
_K = 'stroke="var(--ink)" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round"'
ART = (f'<svg class="title-art" viewBox="0 0 64 64" aria-hidden="true" focusable="false"><circle cx="32" cy="32" r="31" fill="var(--sunsoft)"/>'
       f'<path d="M14 46 L26 46 L26 38 L38 38 L38 28 L50 28" fill="none" {_K}/>'
       f'<path d="M50 28 L50 18 L58 21 L50 24" fill="var(--sun)" {_K}/>'
       f'<path d="M14 50 L50 50" fill="none" stroke="var(--rule)" stroke-width="2.5" stroke-linecap="round"/></svg>')

def sec(sid, title, body):
    return f'<section class="band sec" id="{sid}"><div class="wrap">\n<h2>{title}</h2>\n{body}\n</div></section>\n'
def bar(label, val, maxv=100, unit='%', cls=''):
    w = max(0.5, min(100, val / maxv * 100))
    shown = f'{val:.1f}{unit}'
    return f'<div class="sk-row"><span>{label}</span><div class="sk-track"><div class="sk-fill {cls}" style="width:{w:.1f}%"></div></div><span class="sk-val">{shown}</span></div>'
def pair(label, a_val, b_val, unit='%', maxv=100):
    return (f'<div class="sk-pair"><span>{label}</span>' + bar('続いている', a_val, maxv, unit) + bar('やめた', b_val, maxv, unit, 'sk-c') + '</div>')
def person(name, tag, lines, keys):
    return (f'<div class="sk-person"><h3>{name}<span class="sk-tag">{tag}</span></h3><ul>' + ''.join(f'<li>{l}</li>' for l in lines) + '</ul>' + src(*keys) + '</div>')

dots = '<div class="sk-dots" role="img" aria-label="100のうち35が色つき">' + ''.join('<span class="on"></span>' if i < 35 else '<span></span>' for i in range(100)) + '</div>'

SECS = [
 sec('ichigen', 'ひとことで：見えている成功は、ほんの一部', '<p class="point">お金持ちになった人の話は、よく目に入ります。でも、同じように始めて、うまくいかなかった人のほうが多いのが現実です。このページでは、両方を出典つきで並べました。</p>'
  '<ul><li><b>成功した人も、途中で大きく失敗している</b>：会社を追い出された、財産を一晩で失った、店をたたんだ。本人の言葉や会社の記録に残っています。</li>'
  '<li><b>始めた人の多くは、続いていない</b>：アメリカの統計では、10年後も営業している事業所は約3分の1でした（2024年公表）。</li>'
  '<li><b>副業の収入は、多くの人が小さい</b>：日本の調査では、副業の月収の真ん中の値は5万円でした（2024年公表）。</li>'
  '<li><b>分かれ目は、調べると少し見えてくる</b>：仕事の経験、準備のしかた。ただし、運も大きいという研究もあります。</li></ul>'
  '<p>このページは、だれかの成功をまねすれば同じようになれる、という話ではありません。収入を約束するものでもありません。下の題目を押すと、くわしく開きます。</p>'),

 sec('zu', '図で見る：始めた100のうち、何が残るか', '<p class="point">本や記事に出てくるのは、残った人の話だけです。やめた人の話は、ほとんど表に出ません。</p>'
  '<div class="sk-chart"><b class="sk-title">アメリカで2013年に生まれた事業所が、営業を続けている割合</b>'
  + bar('1年後', 79.6) + bar('5年後', 50.6) + bar('10年後', 34.7) +
  '<p class="sk-legend">10年後に残っていたのは、100のうち約35です。</p>' + dots +
  '<p class="sk-legend"><i style="background:var(--slate)"></i>10年後も続いている（話として目に入りやすい）<i style="background:var(--rule)"></i>やめた（話になりにくい）</p></div>'
  + src('bls') +
  '<p><b>日本の数字</b>：2017年版の中小企業白書は、日本の企業の5年後の生存率を81.7%としています。ただし白書は、民間のデータベースに載った企業だけを数えていて、載るまでに時間がかかるため、生存率が高めに出ている可能性があると書いています。国によって統計のとり方がちがうため、そのまま比べられないとも注意しています。</p>'
  '<p>日本政策金融公庫が2016年に開業した3,517社を追った調査では、5年間でやめた企業は8.9%でした。ただし、これは公庫の融資の審査を通った企業だけの数字です。計画がしっかりしていて、準備をした企業が中心だと、調査自身が書いています。</p>'
  + src('hakusho', 'jfc')),

 sec('nihon', '日本の成功者の歩み', '<p class="point">会社の記録、本人の本、大きな報道から、何をしてきたかを短くまとめました。どの人にも、つまずきがあります。</p>'
  + person('前澤友作さん', 'ZOZO の創業者', [
     '1998年、輸入したCDやレコードを通信販売する会社として、有限会社スタート・トゥデイを作りました。',
     '2000年にネットでのCD・レコードの販売を始め、2004年に服のネット通販サイト「ZOZOTOWN」を始めました。2007年に上場しています。',
     '2019年9月、ヤフーがZOZOの株の公開買付けを発表しました。同じ日に、前澤さんは社長を退きました（報道）。',
     '好きなものを売る小さな通販から始まり、売るものと売り方を変えながら大きくなった、と記録から読めます（ここはこのサイトの読み取りです）。'], ['zozo', 'zozo2', 'zozo3'])
  + person('柳井正さん', 'ユニクロ（ファーストリテイリング）', [
     '家業は1949年に山口県宇部市で始まった紳士服の店です。1984年に広島市にユニクロの1号店を出しました。',
     '会社の記録では、1号店は1991年に閉店しています。2002年に始めた食品の事業「SKIP」は、2004年に撤退しました。',
     '本人の本の題は『一勝九敗』です。出版社は「数え切れぬ失敗の歴史があった」「業績低迷や海外進出の失敗にも率直に触れ」と紹介しています。'], ['uniqlo', 'yanai'])
  + person('安藤百福さん', '日清食品の創業者', [
     '理事長をしていた信用組合が1957年に破綻し、借家を残して一夜で財産を失ったと紹介されています。',
     '自宅の裏庭に小屋を建て、一人で研究を始めました。1958年に「チキンラーメン」を出したとき、すでに48歳でした。',
     '1971年には、アメリカで紙コップに麺を入れて食べる人を見たことから、「カップヌードル」を作りました。'], ['ando', 'ando2'])),

 sec('kaigai', '海外の成功者の歩み', '<p class="point">本人のスピーチやインタビューなど、自分の言葉で語ったものを中心にまとめました。</p>'
  + person('J.K.ローリングさん', '『ハリー・ポッター』の作者', [
     '2008年のハーバード大学のスピーチで、大学を出て7年後の自分を「とてつもない規模で失敗していた」と話しています。結婚はすぐに終わり、仕事がなく、一人で子どもを育て、家がないこと以外は、イギリスでこれ以上ないほど貧しかったそうです。',
     '本人は、そのどん底が「人生を建て直す、かたい土台になった」と言っています。失敗で、大事でないものがはがれ落ち、本当に大事な仕事に力を注げた、という話です。'], ['rowling'])
  + person('スティーブ・ジョブズさん', 'アップルの共同創業者', [
     '2005年のスタンフォード大学のスピーチで、30歳のとき、自分が作った会社アップルを追い出されたと話しています。',
     'その後の5年で、NeXT と Pixar という会社を始めました。本人は「アップルを追い出されたことは、起こりうる中で最高のことだった」と語っています。'], ['jobs'])
  + person('カーネル・サンダースさん', 'ケンタッキー・フライド・チキンの創業者', [
     'ケンタッキー州で、道路を行く人に向けて店でフライドチキンを出していました。最初のフランチャイズの店は1952年です。',
     'その後、新しい道路が店から離れた所を通るようになり、客が減りました。1956年、店を競売で損をして売り、65歳ごろで仕事もお金もない状態になった、と報じられています。',
     'その後、圧力なべと味つけの材料を車に積んで町から町へ回り、店に作り方を売りました。お金を節約するため、車で寝たそうです。'], ['sanders', 'kfc'])
  + person('ジェフ・ベゾスさん', 'アマゾンの創業者', [
     'ニューヨークの金融の会社で働いていて、「ネットで本を売る会社を始める」と上司に伝えました。',
     '上司からは「いい仕事を持っていない人のほうが向いている」と言われ、48時間考えるようにすすめられたそうです。',
     '本人は、80歳になってふり返ったとき、挑戦して失敗しても後悔しないが、挑戦しなかったことは後悔すると考えた、と話しています。'], ['bezos'])),

 sec('kyotsu', '成功した人の話に共通していること', '<p class="point">上の7人の話を並べると、いくつか共通点が見えます。ただし、うまくいかなかった人にも同じことをした人はいます。</p>'
  '<ul><li><b>大きな失敗を一度はしている</b>：会社を追い出された（ジョブズさん）、財産を失った（安藤さん）、店を手放した（サンダースさん）、1号店や新しい事業をやめた（柳井さん）。</li>'
  '<li><b>小さく、身近なところから始めている</b>：CDの通販、本のネット販売、一人の小屋での研究、1軒の店。</li>'
  '<li><b>やめたあとも、別の形で続けている</b>：失敗のあとに、次の会社や次の商品を出しています。</li></ul>'
  '<div class="sk-view"><b>気をつけたいこと</b><br>同じように「大きく賭けた」「あきらめなかった」人でも、うまくいかなかった人はたくさんいます。その人たちの話は本になりません。経営の研究では、生き残った会社だけを見ると、本当は成果と関係のない、危ないやり方まで「成功のひけつ」に見えてしまうことがあると指摘されています（2003年）。</div>'
  + src('denrell')),

 sec('umakuikanai', 'うまくいかなかった人の中身（データと匿名の話）', '<p class="point">うまくいかなかった人の名前は出しません。公的な調査の数字と、公的機関が名前を伏せて出した相談の例だけを載せます。</p>'
  '<div class="sk-chart"><b class="sk-title">副業の月収（単位は円。すべての副業の合計、副業をしている11,358人）</b>'
  + bar('5万未満', 41.2, 45, cls='sk-b') + bar('5〜10万', 30.0, 45, cls='sk-b') + bar('10〜15万', 13.2, 45, cls='sk-b') + bar('15〜20万', 4.9, 45, cls='sk-b') + bar('20〜25万', 3.9, 45, cls='sk-b') + bar('25万以上', 6.9, 45, cls='sk-b') +
  '<p class="sk-legend">真ん中の値は5万円、平均は約9.2万円です。平均は、少数の大きな収入に引っぱられて高く見えます。</p></div>'
  + src('jil') +
  '<p><b>やめた会社に多かったこと</b>：2016年に開業した企業を5年追った調査では、やめた企業は、その仕事の経験がない人の割合や、準備が「あまりできなかった」という割合が高めでした（下の「分かれ目」に図があります）。飲食・宿泊や小売の割合も高めでした。この調査は、やめた理由そのものは聞いていません。</p>'
  + src('jfc') +
  '<p><b>「簡単に稼げる」に乗ってしまった人の例</b>：国民生活センターが2023年に出した注意から。どれも20歳代の人の相談です。</p>'
  '<ul><li>「スマホで1日10分の簡単作業」という副業ランキング1位の仕事。LINEに登録すると、仕事の中身を知るには2万2,000円のマニュアルが必要と言われて申し込んだ。マニュアルは届かなかった。</li>'
  '<li>「1日1万円簡単に稼げる」「初期費用0円」の広告からLINEに登録。断ると約2万円を請求され、払わないと手続きをとるようなメッセージが届いた。</li>'
  '<li>「アフィリエイトで簡単にもうかる」広告で約3,000円のマニュアルを買い、そのあと電話で約60万円のプランをすすめられて契約。毎日ブログを書いたが収入はなく、業者と連絡がとれなくなった。</li></ul>'
  + src('kokusen')),

 sec('wakareme', '分かれ目を図で見る', '<p class="point">2016年に開業した企業を5年追った調査で、続いている企業とやめた企業を比べると、次のちがいがありました。</p>'
  '<div class="sk-chart"><b class="sk-title">続いている企業と、やめた企業のちがい（日本、2016年開業）</b>'
  + pair('その仕事の経験があった', 85.9, 69.4)
  + pair('準備が「あまりできなかった」', 28.7, 38.9)
  + pair('開業までの準備期間（平均）', 9.5, 7.9, 'か月', 12)
  + pair('自分で用意したお金（平均）', 320.7, 282.7, '万円', 400) +
  '<p class="sk-legend"><i style="background:var(--slate)"></i>続いている企業<i style="background:var(--red)"></i>やめた企業</p></div>'
  '<p>これは「関係がある」という結果で、これが原因だとまでは分かりません。また、公庫の融資を受けた企業だけの調査です。</p>'
  + src('jfc') +
  '<p><b>運の大きさ</b>：才能と運のどちらが成功を決めるかを、コンピューターの模型で調べた研究（2018年）では、いちばん才能のある人が頂点に立つことはほとんどなく、ほどほどの才能で運のよかった人が上に行きやすい、という結果でした。ある程度の才能は必要だとも書いています。模型の結果で、現実の人を調べたものではありません。</p>'
  + src('luck') +
  '<div class="sk-view"><b>このサイトの読み取り（調査そのものではありません）</b><br>'
  '調査で見えた分かれ目は、「派手な才能」より「経験と準備」でした。そして運は、自分では決められません。だからこそ、運が悪くても暮らしがこわれない大きさで試すことが、守りになると、このサイトは考えます。成功した人の話を見るときは、「同じことをして、うまくいかなかった人はどれくらいいるか」も一緒に考えてみてください。</div>'
  '<p>運営者自身の考えは<a href="kangae.html">「運営者の考え」</a>に、お金持ちになりたい気持ちの根っこは<a href="yokkyu.html#nekko">「人の欲求のまとめ」</a>にあります。</p>'),

 sec('sagi', '成功した人の話が、お金を払わせる道具になることもある', '<p class="point">「この人のようになれる」という話は、高い講座や商品を売るときにもよく使われます。</p>'
  '<p>国民生活センターは、広告やSNS、ランキングサイトが「短時間で簡単に稼げる」と、楽さや得なことばかりを強く見せることが多いと注意しています。仕事の中身や、どうやってもうかるのかが分からないうちは申し込まないこと、「あとの稼ぎで払える」という話に気をつけることをすすめています。迷ったら、消費者ホットライン<b>188</b>（いやや）に早めに相談できます。</p>'
  '<p>もうけ話のお金の流れは<a href="nagare.html">「稼げる話のお金の流れ」</a>に、詐欺の手口は<a href="kiki.html">「お金と詐欺の危機管理」</a>にあります。</p>'
  + src('kokusen')),

 sec('shutten', '出典', '<p class="point">このページの数字と説明は、次のページを読んで書きました（最終確認 ' + CHECKED + '）。人物の話は、本人の言葉、会社の記録、大きな報道からとり、どれからとったかを書いています。</p><ul>'
  + ''.join(f'<li>{a(u, t)}</li>' for u, t in S.values()) + '</ul>'),
]

FAQ = [
 ('成功した人のまねをすれば、お金持ちになれますか？', 'なれるとは限りません。本や記事には残った人の話だけが出てきます。同じことをしてうまくいかなかった人の話は表に出にくく、生き残った人だけを見ると、成果と関係のないやり方まで成功のひけつに見えることがあると指摘されています（Denrell、2003年）。'),
 ('始めた事業は、どれくらい続きますか？', 'アメリカの労働統計局によると、2013年に生まれた事業所のうち、1年後も営業していたのは79.6%、5年後は50.6%、10年後は34.7%でした（2024年1月公表）。日本の数字はデータの取り方で大きく変わり、そのまま比べられません。'),
 ('副業でどれくらい稼いでいる人が多いですか？', '労働政策研究・研修機構の調査（2022年10月実施）では、副業の月収の真ん中の値は5万円、平均は約9.2万円でした。5万円未満の人が41.2%、25万円以上の人は6.9%でした。'),
 ('続く事業とやめる事業の分かれ目は何ですか？', '日本政策金融公庫の調査（2022年）では、続いている企業はやめた企業より、その仕事の経験がある割合が高く（85.9%と69.4%）、準備が「あまりできなかった」割合が低い（28.7%と38.9%）結果でした。関係を見たもので、原因とは限りません。運の役割が大きいという研究もあります。'),
 ('有名な成功者も失敗していますか？', 'はい。スティーブ・ジョブズさんは30歳でアップルを追い出され、安藤百福さんは信用組合の破綻で財産を失ったあと48歳でチキンラーメンを出しました。柳井正さんの本の題は『一勝九敗』です。'),
]
LD = json.dumps([
 {"@context": "https://schema.org", "@type": "WebPage", "name": "成功した人と、うまくいかなかった人", "url": "https://hatyu21-png.github.io/seikou.html", "inLanguage": "ja",
  "description": "国内外の成功者が何をしてきたかを本人の言葉や会社の記録から、うまくいかなかった人の実情を公的な調査と匿名の相談例から、出典つきでまとめ、分かれ目を図にしたページ。",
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
<title>成功した人と、うまくいかなかった人｜はじめて副業ナビ</title>
<meta name="description" content="国内外の成功者が何をしてきたかと、うまくいかなかった人の実情を、出典つきで両方並べました。続いた事業とやめた事業の分かれ目も図にしています。">
<meta name="robots" content="index,follow">
<link rel="canonical" href="https://hatyu21-png.github.io/seikou.html">
<meta property="og:type" content="article">
<meta property="og:locale" content="ja_JP">
<meta property="og:site_name" content="はじめて副業ナビ">
<meta property="og:title" content="成功した人と、うまくいかなかった人">
<meta property="og:url" content="https://hatyu21-png.github.io/seikou.html">
<meta property="og:description" content="成功者の歩みと、うまくいかなかった人の実情を、出典つきで。分かれ目の図も。">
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
<div class="title-row">{ART}<h1>成功した人と、うまくいかなかった人</h1></div>
<p class="lede">お金持ちに憧れるとき、目に入るのは成功した人の話です。でも同じように始めて、うまくいかなかった人もたくさんいます。両方を出典つきで並べ、分かれ目を図にしました。</p>
<p class="meta">最終確認 {CHECKED} ・ 数字はすべて出典つき</p>
</div></header>
<nav aria-label="ページ内の目次"><div class="in"><a href="./">トップへ</a><a href="yokkyu.html">人の欲求のまとめ</a><a href="kangae.html">運営者の考え</a></div></nav>
<main>
{''.join(SECS)}{FAQ_HTML}</main>
<footer class="band"><div class="wrap"><p class="meta" style="margin:0"><a href="./">はじめて副業ナビ</a> ・ {CHECKED}更新</p></div></footer>
</body>
</html>
'''
open(os.path.join(site, 'seikou.html'), 'w', encoding='utf-8').write(page)
print('built seikou.html')
import runpy as _rp
_rp.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'simple.py'))['apply'](os.path.join(site, 'seikou.html'))
