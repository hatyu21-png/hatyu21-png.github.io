#!/usr/bin/env python3
"""Build furimawasarenai.html (人に振り回されない・ためこまない・ぐるぐるしないしくみ).
Usage: python3 -I data/build_furimawasarenai.py SITE_DIR
Every "why" carries a named public source that was read. No figures unless a named source gives them.
General information only, not medical or legal advice. Beliefs and faith are respected: only exploitative selling is described.
No ads, no product or service recommendations. Opinions go in kangae.html, not here.
"""
import sys, re, os, json
site = sys.argv[1]
idx = open(os.path.join(site, 'index.html'), encoding='utf-8').read()
style = re.search(r'<style>([\s\S]*?)</style>', idx).group(1)
sprite = re.search(r'<svg width="0" height="0"[\s\S]*?</svg>', idx).group(0)
GA = re.search(r'<!-- Google tag \(gtag\.js\) -->[\s\S]*?</script>\s*<script>[\s\S]*?</script>\n', idx)
GA = GA.group(0) if GA else ''
CHECKED = '2026年12月17日'
def a(u, t): return f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'

S = {
 'ross': ('https://www.weforum.org/stories/2016/04/why-do-people-view-the-world-so-differently/', '世界経済フォーラム「Why do people view the world so differently?」（2016年4月28日。Ross・Ward 1995年「素朴な実在論」の紹介）'),
 'pronin': ('https://collaborate.princeton.edu/en/publications/the-bias-blind-spot-perceptions-of-bias-in-self-versus-others/', 'Pronin・Lin・Ross「The bias blind spot」Personality and Social Psychology Bulletin 28巻（2002年）'),
 'skitka': ('https://escholarship.org/content/qt5rt9h4m3/qt5rt9h4m3.pdf', 'Bauman・Helzer「道徳的確信（moral conviction）」の章、Routledge Handbook of the Psychology of Morality（2023年。Skitka ほか 2005年の研究の紹介）'),
 'milgram': ('https://www.psy.miami.edu/_assets/pdf/rpo-articles/milgram-1963.pdf', 'Milgram「Behavioral study of obedience」Journal of Abnormal and Social Psychology 67巻（1963年）'),
 'haslam': ('https://pmc.ncbi.nlm.nih.gov/articles/PMC3976349/', 'Haslam・Loughnan・Perry「Meta-Milgram」PLoS ONE 9巻（2014年）'),
 'bad': ('https://fbaum.unc.edu/teaching/articles/Baumeister_2001.pdf', 'Baumeister ほか「Bad is stronger than good」Review of General Psychology 5巻（2001年）'),
 'sdt': ('https://apa.org/research-practice/conduct-research/self-determination-theory', '米国心理学会「自己決定理論」の解説（2025年3月2日）'),
 'pawa': ('https://www.no-harassment.mhlw.go.jp/foundation/harassment_list/power-hara', '厚生労働省「あかるい職場応援団」パワハラの定義と6つの類型'),
 'dv': ('https://www.gender.go.jp/policy/no_violence/e-vaw/dv/02_1.html', '内閣府男女共同参画局「暴力の事例」'),
 'dvsoudan': ('https://www.gender.go.jp/policy/no_violence/e-vaw/index.html', '内閣府男女共同参画局「女性に対する暴力の根絶」（DV相談ナビ・DV相談＋）'),
 'forer': ('https://psych.fullerton.edu/mbirnbaum/psych101/barnum_demo.htm', 'カリフォルニア州立大学フラトン校「バーナム効果」の解説（Forer 1949年の実験）'),
 'whitson': ('https://www.npr.org/2008/10/03/95296627/study-lack-of-control-plays-with-our-minds', 'NPR「Study: Lack Of Control Plays With Our Minds」（2008年10月3日。Whitson・Galinsky、Science 2008年の紹介）'),
 'kokusen': ('https://www.kokusen.go.jp/news/data/n-20201126_1.html', '国民生活センター「それって占い？！…占いサイトのトラブルに注意」（2020年11月26日）'),
 'caa': ('https://www.caa.go.jp/policies/policy/consumer_research/white_paper/2023/white_paper_204.html', '消費者庁「消費者白書2023」（霊感商法・不当な寄附の勧誘への対応）'),
 'mcewen': ('https://www.psychiatry.wisc.edu/courses/Nitschke/seminar/mcewen_njm_1998.pdf', 'McEwen「Protective and damaging effects of stress mediators」New England Journal of Medicine 338巻（1998年）'),
 'gross': ('https://pubmed.ncbi.nlm.nih.gov/12916575/', 'Gross・John「Individual differences in two emotion regulation processes」Journal of Personality and Social Psychology（2003年）'),
 'butler': ('https://experts.arizona.edu/en/publications/the-social-consequences-of-expressive-suppression/', 'Butler ほか「The social consequences of expressive suppression」Emotion 3巻（2003年）'),
 'chapman': ('https://pmc.ncbi.nlm.nih.gov/articles/PMC3939772/', 'Chapman ほか「Emotion suppression and mortality risk over a 12-year follow-up」Journal of Psychosomatic Research 75巻（2013年）'),
 'lieberman': ('https://www.uclahealth.org/news/release/putting-feelings-into-words-produces-therapeutic-effects-in-the-brain-ucla-neuroimaging-study-supports-ancient-buddhist-teachings', 'UCLA「Putting feelings into words…」（Lieberman ほか、Psychological Science 2007年の紹介）'),
 'pennebaker': ('https://www.amherst.edu/system/files/media/1253/Pennebaker%20%281997%29.pdf', 'Pennebaker「Writing about emotional experiences as a therapeutic process」Psychological Science 8巻（1997年）'),
 'niles': ('https://pmc.ncbi.nlm.nih.gov/articles/PMC3830620/', 'Niles ほか「Effects of expressive writing on psychological and physical health」Anxiety, Stress, & Coping（2014年）'),
 'anger': ('https://news.osu.edu/breathe-dont-vent-turning-down-the-heat-is-key-to-managing-anger/', 'オハイオ州立大学「Breathe, don’t vent」（Kjærvik・Bushman、Clinical Psychology Review 2024年の紹介）'),
 'wegner': ('https://pubmed.ncbi.nlm.nih.gov/3612492/', 'Wegner ほか「Paradoxical effects of thought suppression」Journal of Personality and Social Psychology 53巻（1987年）'),
 'apathought': ('https://www.apa.org/monitor/2011/10/unwanted-thoughts', '米国心理学会 Monitor「Suppressing the ‘white bears’」（2011年10月）'),
 'smith': ('https://pmc.ncbi.nlm.nih.gov/articles/PMC2832862/', 'Smith・Alloy「A roadmap to rumination」Clinical Psychology Review 29巻（2009年）'),
 'watkins': ('https://pmc.ncbi.nlm.nih.gov/articles/PMC2672052/', 'Watkins「Constructive and unconstructive repetitive thought」Psychological Bulletin 134巻（2008年）'),
 'bratman': ('https://pmc.ncbi.nlm.nih.gov/articles/PMC4507237/', 'Bratman ほか「Nature experience reduces rumination」PNAS 112巻（2015年）'),
 'plan': ('https://pmc.ncbi.nlm.nih.gov/articles/PMC3760067/', 'McVay・Kane「Dispatching the wandering mind?」Frontiers in Psychology 4巻（2013年。Masicampo・Baumeister 2011年の研究の紹介）'),
 'selfcare': ('https://kokoro.mhlw.go.jp/selfcare/', '厚生労働省「こころの耳」eラーニングで学ぶ15分でわかるセルフケア'),
 'kokoro': ('https://www.mhlw.go.jp/mamorouyokokoro/soudan/tel/index.html', '厚生労働省「まもろうよ こころ」電話相談'),
 'roudou': ('https://www.mhlw.go.jp/general/seido/chihou/kaiketu/index.html', '厚生労働省「個別労働紛争解決制度（総合労働相談コーナー）」'),
 'oettingen': ('https://www.weforum.org/stories/leadership/positive-thinking-leads-to-success-doesnt-it/', '世界経済フォーラム「Positive thinking leads to success. Doesn’t it?」（2016年5月18日。心理学者エッティンゲンの研究の紹介）'),
}
def src(*keys): return '出典：' + '、'.join(a(*S[k]) for k in keys)

style += '''
/* FURIMAWASARENAI: */
.why{margin:0 0 12px;padding:10px 12px;border-left:4px solid var(--slate);background:var(--panel)}
.why b{display:block;margin-bottom:4px}
.mamoru{margin:0 0 12px;padding:10px 12px;border-left:4px solid var(--grass);background:var(--paper)}
.mamoru b{display:block;margin-bottom:4px}
.yomi{font-size:15px;color:var(--slate)}
.src{font-size:15px;margin:6px 0 14px}
.title-row{display:flex;align-items:center;gap:16px}
.title-row h1{margin:0}
.title-art{flex:none;width:72px;height:72px}
@media(max-width:600px){.title-row{gap:12px}.title-art{width:52px;height:52px}}
'''
_K = 'stroke="var(--ink)" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round"'
ART = (f'<svg class="title-art" viewBox="0 0 64 64" aria-hidden="true" focusable="false"><circle cx="32" cy="32" r="31" fill="var(--sunsoft)"/>'
       f'<path d="M10 22 Q18 16 26 22 M38 22 Q46 16 54 22" fill="none" {_K}/>'
       f'<circle cx="32" cy="24" r="6" fill="var(--paper)" {_K}/><path d="M32 30 V46 M24 38 H40 M32 46 L26 54 M32 46 L38 54" fill="none" {_K}/>'
       f'<path d="M12 50 Q20 46 24 50" fill="none" {_K}/><circle cx="50" cy="44" r="3" fill="var(--sun)" {_K}/></svg>')

def sec(sid, title, body):
    return f'<section class="band sec" id="{sid}"><div class="wrap">\n<h2>{title}</h2>\n{body}\n</div></section>\n'
def why(t): return f'<div class="why"><b>なぜそうなるの？</b>{t}</div>'
def mamoru(t): return f'<div class="mamoru"><b>守る目で見ると</b>{t}</div>'
YOMI = '<span class="yomi">（ここはこのサイトの読み取りです）</span>'

SECS = [
 sec('ichigen', 'ひとことで：振り回されるのも、ためこむのも、ぐるぐるするのも、しくみがある',
  '<p class="point">人に振り回されること、ストレスをためこむこと、頭の中でぐるぐるすることには、それぞれ研究で分かってきたしくみがあります。</p>'
  '<ul><li><b>押しつける人</b>：人は「自分は世界をそのまま見ている」と思いやすく、ちがう意見を「相手がおかしい」と受け取りやすい。</li>'
  '<li><b>従ってしまう</b>：肩書きや命令があると、人は思った以上に従う。ただし、一人でも断る人がいると、従う人はぐっと減る。</li>'
  '<li><b>嫌なことは強く残る</b>：悪い出来事は、良い出来事より心に強く残る。</li>'
  '<li><b>夢</b>：夢をいい気分で思いえがくだけだと、かえって動く力が下がることがある。</li>'
  '<li><b>スピリチュアル</b>：自分ではどうにもできないと感じると、人は意味やつながりを探しやすい。そこにつけこむ売り方がある。</li>'
  '<li><b>ためこむ</b>：短いストレスは体を守るが、長く続くと体をすり減らす。気持ちをおさえこむ習慣は、人とのつながりも弱めやすい。</li>'
  '<li><b>ぐるぐる</b>：「なぜ」をくり返すほど深みにはまりやすく、「どうする」に変えると抜けやすい。</li></ul>'
  '<p>下の題目を押すと、それぞれのしくみ、「なぜそうなるのか」、同じ研究からいえる「守る目」が、出典つきで開きます。</p>'
  '<p>ここにのせた研究の多くは、アメリカやヨーロッパで行われたものです。研究が示すのは傾向で、全員にあてはまるわけではありません。このページは一般的な情報で、医療や法律の助言ではありません。つらさが続くときは、下の<a href="#soudan">相談先</a>を使ってください。</p>'),

 sec('oshitsuke', '「自分が正しい」と押しつける人のしくみ',
  '<p class="point">人は「自分は物事をそのまま見ている」と思いやすく、そのため、ちがう意見の人を「分かっていない」「おかしい」と受け取りやすいことが分かっています。</p>'
  + why('心理学者のロスとウォードは、これを「素朴な実在論」と呼びました。自分の見方は事実そのもので、同じ事実を見れば、まともな人なら同じ考えになるはずだ、と感じてしまうのです。だから、意見がちがうと「相手は知らないか、考えが足りないか、かたよっている」と考えやすくなります。'
        '<br>プロニンらの研究（2002年）では、人は、かたよりを自分より他人に多く見つけました。自分のかたよりは見えにくいのです（「バイアスの盲点」）。'
        '<br>正しい・まちがっているの問題（道徳）として強く信じていることほど、この傾向は強まります。スキトカらの研究を紹介した章によると、道徳として強く信じている人は、意見のちがう人を避け、実験では座る席も離し、ちがう意見を「人柄が悪い」と受け取りやすく、ゆずり合いにも応じにくくなりました。その考えを「だれにでもあてはまる、事実のようなもの」と感じやすいことも分かっています。') +
  '<p>押しつけてくる人は、多くの場合、相手を困らせようとしているのではなく、「正しいことを教えてあげている」と感じています。' + YOMI + '</p>'
  + mamoru('<ul><li><b>言い負かそうとしない</b>：相手は自分を「事実を見ている側」と感じているので、言い合いになるほど、相手は「やっぱりおかしい」と受け取りやすくなります。' + YOMI + '</li>'
           '<li><b>状況から考える</b>：同じ章は、相手の人柄ではなく、相手の立場や置かれた状況から理由を考えてみることを、すれちがいをやわらげる方法として挙げています。</li>'
           '<li><b>自分にも同じくせがある</b>：かたよりは他人に見えやすく、自分には見えにくいものです。自分が押しつける側になっていないかを見る手がかりにもなります。</li>'
           '<li><b>決めるのは自分</b>：意見を聞くことと、そのとおりにすることは別です。自分も相手も大切にした言い方は、<a href="shigarami.html#kyori">「人との距離のとり方」</a>にまとめています。</li></ul>') +
  f'<p class="src">{src("ross", "pronin", "skitka")}</p>'),

 sec('kenni', '肩書きや命令に、思った以上に従ってしまう',
  '<p class="point">人は、肩書きのある人から命令されると、自分では選ばないことでも、思った以上に従ってしまうことが分かっています。</p>'
  '<p>心理学者ミルグラムの実験（1963年）では、参加者は、別の人に電気ショックを与えるよう、白衣の実験者に指示されました（実際には電気は流れていません）。40人のうち26人が、いちばん強い450ボルトまで続けました。</p>'
  + why('のちに、この種の実験21条件（740人）をまとめ直した研究（2014年）では、いちばん強いところまで続けた人は全体で約44%でした。従う人は、実験者が強い命令口調で指示したとき、近くにいたときに多くなりました。') +
  mamoru('同じまとめ直しの研究では、ほかの参加者が指示を断る条件では、最後まで続けた人は約10%に減りました（断る人がいない条件では約46%）。<br>一人でも「おかしい」と言う人がいると、従わずにすむ人がぐっと増えるということです。おかしいと思ったら、まわりにひとりでも同じ考えの人を見つけること、外の相談先に話すことは、この力を借りる方法です。' + YOMI) +
  f'<p class="src">{src("milgram", "haslam")}</p>'),

 sec('warui', '嫌な一言ほど、頭から離れない',
  '<p class="point">悪い出来事や嫌な一言は、良い出来事より強く心に残ることが、多くの研究で分かっています。</p>'
  + why('バウマイスターらは、たくさんの研究を見わたして、「悪いことは良いことより強い」とまとめました（2001年）。人は、悪い情報により注意を向け、長く覚えていて、より強く反応します。危ないことにすばやく気づくほうが、生きのびるのに役立ってきたため、と考えられています。'
        '<br>同じまとめでは、長続きする夫婦は、よいやりとりが悪いやりとりのおよそ5倍ある、というゴットマンの研究も紹介されています。') +
  mamoru('<ul><li><b>強く残るのは「ふつう」</b>：一つの嫌な言葉が頭から離れないのは、心が弱いからではなく、人の心のしくみです。</li>'
         '<li><b>良いことは意識して数える</b>：良いことは残りにくいので、意識して思い出したり、書き留めたりしないと、嫌なことばかりが心に積もりやすくなります。</li>'
         '<li><b>悪いやりとりが多い関係を見直す</b>：悪いやりとりは一回で強く残るので、それが多い関係からは、距離をとることも考えてよいのです。</li></ul>' + YOMI) +
  f'<p class="src">{src("bad")}</p>'),

 sec('jibun', '「自分で選んでいる」と感じられるかどうか',
  '<p class="point">人は、自分で選んでいると感じられるときに、生き生きと動けることが、「自己決定理論」の研究で分かっています。</p>'
  + why('米国心理学会の解説によると、人には三つの心の欲求があります。<ul><li><b>自分で選ぶこと（自律）</b>：だれかにやらされるのではなく、自分で決めていると感じること。</li><li><b>できること（有能感）</b>：やればできると感じること。</li><li><b>つながること（関係性）</b>：人とつながっていると感じること。</li></ul>外からの圧力でやらされていると、人は打ちこみにくく、満たされにくくなります。') +
  mamoru('人に振り回されてつらいのは、この「自分で選ぶ」感覚がうばわれるからでもあります。全部を自分で決められなくても、「ここは自分で決める」という部分を一つ持っておくことは、この感覚を取りもどす手がかりになります。' + YOMI) +
  f'<p class="src">{src("sdt")}</p>'),

 sec('harassment', 'それ、ハラスメントやDVかもしれない',
  '<p class="point">「自分が悪いから」と思っていることが、実はハラスメントやDV（配偶者や恋人からの暴力）にあたることがあります。名前を知ると、相談しやすくなります。</p>'
  '<p>厚生労働省は、職場のパワーハラスメントの代表的な形として、次の6つを挙げています（これだけに限りません）。</p>'
  '<ul><li>身体的な攻撃</li><li>精神的な攻撃（ひどい暴言など）</li><li>人間関係からの切り離し</li><li>過大な要求（できないことを押しつける）</li><li>過小な要求（仕事を与えない）</li><li>個の侵害（私生活に立ち入りすぎる）</li></ul>'
  + why('DVは、なぐる・けるだけではありません。内閣府は、精神的な暴力の例として、「一切、外と連絡をとれないようにされていました。」「光熱費の領収書とぴったりのお金しか、くれない。」といった声を紹介しています。外とのつながりやお金を断たれると、だれかに相談することも、離れることもむずかしくなります。') +
  mamoru('<ul><li>職場のことは、各地の<b>総合労働相談コーナー</b>（厚生労働省）で相談できます。</li>'
         '<li>DVは、<b>DV相談ナビ「#8008」</b>に電話すると、近くの相談窓口につながります。チャットで相談できる「DV相談＋」もあります（内閣府）。</li>'
         '<li>いのちや体に危険があるときは、すぐに110番してください。</li></ul>') +
  f'<p class="src">{src("pawa", "dv", "dvsoudan", "roudou")}</p>'),

 sec('spiritual', 'スピリチュアルや占いに、はまっていくしくみ',
  '<p class="point">信じることや、占い・おまじないを楽しむことは、その人の自由です。ここで扱うのは、不安な気持ちにつけこんで、お金を取りつづける売り方のしくみです。</p>'
  + why('<ul><li><b>だれにでもあてはまる言葉</b>：心理学者フォアの実験（1949年）では、全員に同じ「性格の説明」を配ったのに、多くの人が「自分によくあてはまる」と感じました。だれにでもあてはまる言葉を、自分だけのことと受け取りやすいのです（バーナム効果）。</li>'
        '<li><b>どうにもできないと感じるとき</b>：ホイットソンらの研究（2008年）では、自分ではどうにもできないと感じた人ほど、ざらざらした画像の中に形を見つけたり、迷信や陰謀の話に引かれたりしました。自分にとって大切な価値について書いてもらうと、この傾向は消えました。</li></ul>'
        '人は、つらいときほど、意味やつながりを求めます。それ自体は自然なことです。' + YOMI) +
  '<p>国民生活センターには、占いサイトについての相談が、2016年度から毎年1,400件ほど寄せられ、2019年度は1,837件でした（2020年度は10月末までで1,016件）。相談した人の約8割は女性でした。よくある流れは次のとおりです（国民生活センター）。</p>'
  '<ul><li>はじめは無料で、気づくと有料のやりとりになっている</li><li>「波動が乱れている」など、不安になる言葉をかけられる</li><li>「あと少しで運が開ける」と、やりとりや追加料金を続けさせる</li><li>「だれにも言わないで」と、まわりに相談させない</li></ul>'
  + mamoru('<ul><li><b>お金の話が出たら立ち止まる</b>：「払えば救われる」「払わないと不幸になる」という話は、信じることとは別の、お金のやりとりです。' + YOMI + '</li>'
           '<li><b>「だれにも言わないで」は合図</b>：まわりに話すことを止められたら、だれかに話すときです。' + YOMI + '</li>'
           '<li><b>あとから取り消せることがある</b>：2023年から、霊感などで不安をあおって結ばされた契約は、取り消せる範囲が広がり、期間ものびました。不当な寄附の勧誘を禁じる法律もできました（消費者庁）。</li>'
           '<li><b>困ったら188</b>：消費者ホットライン「188（いやや）」で、近くの消費生活センターにつながります。</li></ul>') +
  '<p>急がせたり、「残りわずか」と言ったりする売り方のしくみは、<a href="shinri.html">「売れる仕組みと心理」</a>にもまとめています。</p>'
  f'<p class="src">{src("forer", "whitson", "kokusen", "caa")}</p>'),

 sec('yume', '夢に振り回されるしくみ',
  '<p class="point">夢をいい気分で思いえがくだけだと、かえって動く力が下がることがあると、心理学者エッティンゲンの研究で分かっています。</p>'
  + why('<ul><li><b>思いえがくと、体がゆるむ</b>：うまくいった未来を思いえがいてもらうと、血圧が下がり、ゆったりした気分になりました。気持ちはよくなりますが、むずかしい目標に向かう力は出にくくなる、とエッティンゲンは考えています。</li>'
        '<li><b>夢見るほど、届きにくい</b>：やせた自分をよく思いえがいた人ほど体重が減らず、仕事さがしの大成功をよく思いえがいた卒業生ほど、2年後の収入が低めでした。気になる相手とうまくいく場面をよく思いえがいた人ほど、実際にはつきあいにくい結果でした。</li>'
        '<li><b>見えている成功は一部</b>：成功した人の話は目立ちますが、うまくいかなかった人の話は見えにくいものです。くわしくは<a href="seikou.html">「成功した人と、うまくいかなかった人」</a>にまとめています。</li></ul>') +
  '<p>夢を見ること自体は、悪いことではありません。困るのは、夢の気持ちよさだけが続いて動けなくなるとき、そして、その気持ちよさを売る人がいるときです。' + YOMI + '</p>'
  + mamoru('エッティンゲンがすすめているのは、夢と、そこに立ちはだかる壁を、セットで考える方法です。頭文字から「WOOP（ウープ）」と呼ばれます。<ul>'
           '<li><b>願い（Wish）</b>：かなえたいことを決める。</li>'
           '<li><b>結果（Outcome）</b>：かなったときのいちばんいい結果を思いえがく。</li>'
           '<li><b>壁（Obstacle）</b>：自分の中にある、いちばんの壁を思いえがく。</li>'
           '<li><b>計画（Plan）</b>：「もし壁が出たら、こうする」と決めておく。</li></ul>'
           '壁が大きすぎると分かったら、その夢を先にのばしたり、手放したりする判断にも役立つ、とされています。<br>「だれでも夢がかなう」とうたう高い講座や「稼げる」話のしくみは、<a href="okane-shikumi.html#koza">「お金を集めるしくみと守るしくみ」</a>にまとめています。') +
  f'<p class="src">{src("oettingen")}</p>'),

 sec('stress', 'ストレスは、短ければ体を守り、長く続くと体をすり減らす',
  '<p class="point">ストレスへの反応は、本来は体を守るしくみです。困るのは、それが長く続いたり、終わったあとも切りかわらなかったりするときです。</p>'
  + why('マキューアンの論文（1998年）によると、危ない場面では、ストレスのホルモンが出て、体はすばやく動けるようになり、終われば元にもどります。ところが、ストレスが何度もくり返されたり、終わっても反応が止まらなかったりすると、体はすり減っていきます。これを「アロスタティック負荷」と呼びます。'
        '<br>同じ論文では、そのすり減りが、心臓や血管、記憶にかかわる脳の部分（海馬）、体を守る免疫にあらわれる例が挙げられています。') +
  mamoru('ストレスは「ためないこと」より、「終わらせること」が大事だといえます。一日のどこかで、体と気持ちを元にもどす時間をつくることが、すり減りを止める手がかりです。' + YOMI) +
  f'<p class="src">{src("mcewen")}</p>'),

 sec('osaekomu', 'がまんして気持ちをおさえこむと、どうなるか',
  '<p class="point">いやな気持ちを顔や言葉に出さずにおさえこむ習慣は、自分の気分にも、人とのつながりにもよくない傾向があることが分かっています。</p>'
  + why('<ul><li><b>気分とつながり</b>：グロスとジョンの研究（2003年）では、気持ちをおさえこむことが多い人は、よい気分が少なく、いやな気分が多く、人との関係もよくない傾向がありました。反対に、出来事の見方を変える人は、よい傾向がありました。</li>'
        '<li><b>相手にも伝わる</b>：バトラーらの実験（2003年）では、話しながら気持ちをおさえこむと、相手との打ち解けた感じが下がり、相手の血圧まで上がりました。</li>'
        '<li><b>長い目で見ると</b>：アメリカの729人を約12年追った研究（2013年）では、気持ちをおさえこむ傾向が強い人は、亡くなる割合がおよそ1.35倍でした。ただし研究者自身が、亡くなった人の数が少ないこと、原因と結果を示すものではないこと、ほかの事情のあらわれかもしれないこと、アメリカだけのデータであることを、注意として挙げています。</li></ul>') +
  mamoru('おさえこむ代わりにできることは、次の「上手な吐き出し方」にまとめました。日本では、感情を出さないことが礼儀とされる場面も多くあります。人前で出さないことと、自分の中でなかったことにすることは、別のことです。' + YOMI) +
  f'<p class="src">{src("gross", "butler", "chapman")}</p>'),

 sec('hakidasu', '上手な吐き出し方：言葉にする、書く、しずめる',
  '<p class="point">気持ちは、ぶつけるより、言葉にしたり、書き出したり、体をしずめたりするほうが、落ち着きやすいことが分かっています。</p>'
  + why('<ul><li><b>名前をつける</b>：UCLAのリーバーマンらの研究（2007年、30人）では、怒った顔の写真を見て「怒り」と言葉にすると、不安や恐れにかかわる脳の部分（扁桃体）の動きが下がりました。</li>'
        '<li><b>書き出す</b>：ペネベーカーのまとめ（1997年）では、つらい体験について1日15〜30分、3〜5日書くと、そのあと病院に行く回数が減るなどの結果が出ました。ただし、書いている間は、かえってつらくなることもありました。あとの研究のまとめでは、効果は小さく、人によってちがうとされています。気持ちをふだん表に出さない人には合わないかもしれない、という研究もあります。</li>'
        '<li><b>ぶつけても、怒りはおさまらない</b>：154の研究（10,189人）をまとめた研究（2024年）では、物をたたく、大声を出すなど、怒りをぶつけるやり方では、怒りは減りませんでした。ゆっくりした呼吸、体の力を抜くこと、マインドフルネス、ゆったりしたヨガ、その場を離れることなど、体をしずめるやり方が効いていました。ジョギングは、かえって怒りを強めることがありました。</li></ul>') +
  mamoru('「吐き出す」は、人やものにぶつけることではなく、外に出して形にすることだといえます。信頼できる人に話す、紙に書く、気持ちに名前をつける、呼吸でしずめる。どれも、だれも傷つけずにできる吐き出し方です。' + YOMI) +
  f'<p class="src">{src("lieberman", "pennebaker", "niles", "anger")}</p>'),

 sec('guruguru', '頭の中でぐるぐるするしくみと、抜け出し方',
  '<p class="point">同じことを頭の中でくり返し考えてしまうことを「反すう」といいます。「なぜ」をくり返すほど深みにはまり、「どうする」に変えると抜けやすくなることが分かっています。</p>'
  + why('<ul><li><b>反すうとは</b>：自分のいやな気分の原因や結果を、くり返し考えつづけることです。落ちこみを長引かせ、問題を解く力を下げることと関係しています（スミスとアロイ、2009年）。</li>'
        '<li><b>「考えないように」は逆効果</b>：ウェグナーらの実験（1987年）では、「白いクマのことを考えないで」と言われた人ほど、あとで白いクマのことを多く考えました。おさえこもうとすると、かえって浮かびやすくなるのです。</li>'
        '<li><b>「なぜ」より「どうする」</b>：ワトキンスのまとめ（2008年）によると、「なぜこうなったのか」とぼんやり考えるくり返しは役に立ちにくく、「次に何をどうするか」を具体的に考えるくり返しは役に立ちやすいとされています。</li>'
        '<li><b>やり残しが頭に残る</b>：やり残したことについて、計画を立てなかった人の65%が作業中に別のことを考えたのに対し、計画を立てた人では33%でした（マシカンポとバウマイスターの研究の紹介）。</li></ul>') +
  mamoru('研究から挙げられている方法です。<ul>'
         '<li><b>次の一歩を書く</b>：気になっていることの「次に何をするか」と「いつやるか」を紙に書く（計画の研究）。</li>'
         '<li><b>考える時間を決める</b>：心配する時間を一日のうちで決めておき、それ以外の時間は後回しにする（米国心理学会の記事）。</li>'
         '<li><b>ひとつのことに集中する</b>：ぼんやり別のことをするより、決めた一つのことに打ちこむ。ながら作業を減らす（同じ記事）。</li>'
         '<li><b>自然の中を歩く</b>：38人の研究（2015年）では、自然の中を90分歩いた人は、街中を歩いた人より、反すうが減りました。人数が少なく、一回だけの研究です。</li>'
         '<li><b>今に意識を向ける</b>：マインドフルネスは、反すうを減らす結果が出ています（スミスとアロイ）。</li></ul>'
         '「考えないようにする」より、「別のことに向ける」「次の一歩に変える」ほうが、抜けやすいといえます。' + YOMI) +
  '<p>心がさまようことと、幸せの関係は、<a href="shiawase.html#samayoi">「幸せと脳のしくみ」</a>にもまとめています。</p>'
  f'<p class="src">{src("smith", "wegner", "watkins", "plan", "apathought", "bratman")}</p>'),

 sec('selfcare', '毎日できる、ためこまない工夫',
  '<p class="point">厚生労働省の「こころの耳」は、自分でできるストレスへの対処として、次のようなことを挙げています。</p>'
  '<ul><li>リラックスする、ゆっくり呼吸する</li><li>体を伸ばす（ストレッチ）、ほどよく体を動かす</li><li>よく眠る</li><li>身近な人に話を聞いてもらう</li><li>笑う、趣味の時間をつくる</li></ul>'
  + mamoru('同じページは、たばこやお酒でまぎらわすことはすすめていません。運動や趣味も、やりすぎるとかえって負担になるとしています。話しても楽にならないときは、職場の産業保健スタッフ、地域の医療機関や保健所などに相談するよう、すすめています。') +
  f'<p class="src">{src("selfcare")}</p>'),

 sec('soudan', 'ひとりで抱えきれないときの相談先（日本）',
  '<p class="point">話すことは、ためこまないためのいちばん身近な方法です。家族や友だちに話しにくいときは、次の窓口があります。</p>'
  '<ul><li><b>こころの健康相談統一ダイヤル</b>：0570-064-556（都道府県などの相談窓口につながります）</li>'
  '<li><b>まもろうよ こころ</b>（厚生労働省）：電話やSNSで相談できる窓口をまとめたページ</li>'
  '<li><b>DV相談ナビ</b>：#8008（近くの相談窓口につながります）</li>'
  '<li><b>総合労働相談コーナー</b>：職場のトラブルやハラスメント（各都道府県の労働局など）</li>'
  '<li><b>消費者ホットライン</b>：188（占い・霊感商法などのお金のトラブル）</li></ul>'
  '<p>受付時間は窓口によってちがいます。いのちや体に危険があるときは、すぐに110番や119番をしてください。ほかの相談先は、<a href="shigarami.html#soudan">「人間関係のしがらみ」の相談先</a>にもまとめています。</p>'
  f'<p class="src">{src("kokoro", "dvsoudan", "roudou", "kokusen")}</p>'),

 sec('matome', '振り回されず、ためこまず、ぐるぐるしないために',
  '<p class="point">どの研究も、自分を責めることではなく、しくみに気づいて、ひとりで抱えないことを手がかりにしています。' + YOMI + '</p>'
  '<ul><li><b>押しつけは相手のくせ</b>：言い負かそうとせず、決めるのは自分だと覚えておく（押しつける人）。</li>'
  '<li><b>ひとりでもおかしいと言う人がいれば変わる</b>：仲間や外の相談先を見つける（従ってしまう）。</li>'
  '<li><b>良いことは意識して数える</b>：嫌なことが強く残るのは、ふつうのこと（嫌な一言）。</li>'
  '<li><b>夢は壁とセットで</b>：思いえがくだけでなく、壁と「もしこうなったら」を決める（夢）。</li>'
  '<li><b>お金の話と「だれにも言わないで」は合図</b>：信じることと、お金のやりとりは別（スピリチュアル）。</li>'
  '<li><b>ストレスは終わらせる</b>：体を元にもどす時間をつくる（ストレス）。</li>'
  '<li><b>ぶつけずに、外に出す</b>：話す、書く、名前をつける、呼吸でしずめる（吐き出し方）。</li>'
  '<li><b>「なぜ」より「次の一歩」</b>：書き出して、時間を決めて、別のことに打ちこむ（ぐるぐる）。</li></ul>'),

 sec('kanren', 'あわせて読みたい',
  '<p class="point">人の心のくせや、売る側のしくみは、ほかのページにもまとめています。</p>'
  '<ul><li><a href="shigarami.html">人間関係のしがらみ</a>（返報性、同調、人との距離のとり方）</li>'
  '<li><a href="majime.html">まじめな人・いい人が損をしやすいしくみ</a></li>'
  '<li><a href="shinri.html">売れる仕組みと心理</a></li>'
  '<li><a href="shiawase.html">幸せと脳のしくみ</a></li>'
  '<li><a href="ningen.html">人間ってどんな生き物？</a></li></ul>'),

 sec('shutten', '出典', '<p class="point">このページの説明は、次のページを読んで書きました（2026年12月17日確認）。</p><ul>' + ''.join(f'<li>{a(*S[k])}</li>' for k in S) + '</ul>'
  '<p>研究者の名前は、出典を示すためにのせています。このページは、しくみの説明です。医療や法律の助言ではなく、特定の商品やサービス、信仰をすすめたり否定したりするものではありません。</p>'),
]

FAQ = [
 ('自分が正しいと押しつけてくる人がいるのはなぜですか？', '人は「自分は物事をそのまま見ている」と感じやすく、ちがう意見を「相手が分かっていない」と受け取りやすいことが分かっています（Ross・Ward「素朴な実在論」）。道徳として強く信じていることほど、この傾向は強まります。'),
 ('ストレスをためこまないほうがいいのはなぜですか？', 'ストレスへの反応は、短ければ体を守りますが、長く続いたり切りかわらなかったりすると、心臓や血管、脳、免疫などをすり減らすとされています（McEwen 1998年）。気持ちをおさえこむ習慣は、気分や人との関係にもよくない傾向があります（Gross・John 2003年）。'),
 ('怒りは発散したほうがいいのですか？', '154の研究をまとめた研究（2024年）では、物をたたく、大声を出すなど怒りをぶつけるやり方では怒りは減らず、ゆっくりした呼吸や体の力を抜くなど、体をしずめるやり方が効いていました。'),
 ('頭の中でぐるぐる考えてしまうのを止めるには？', '「考えないように」とおさえこむと、かえって浮かびやすくなります（Wegner ほか 1987年）。「なぜ」ではなく「次に何をするか」を具体的に考える、次の一歩を書き出す、考える時間を決める、ひとつのことに打ちこむ、といった方法が研究で挙げられています。'),
 ('スピリチュアルにはまるのはなぜですか？', '自分ではどうにもできないと感じると、人は意味やつながりを探しやすくなります（Whitson・Galinsky 2008年）。信じることは自由ですが、不安につけこんでお金を取る売り方には注意が必要です。困ったときは消費者ホットライン188に相談できます。'),
 ('夢を思いえがくと、かなうのではないのですか？', 'エッティンゲンの研究では、うまくいった未来をいい気分で思いえがくだけの人ほど、体重が減らなかったり、2年後の収入が低めだったりしました。夢と、そこに立ちはだかる壁を一緒に考え、「もし壁が出たらこうする」と決める方法（WOOP）がすすめられています。'),
 ('この研究は日本にもあてはまりますか？', 'ここにのせた研究の多くはアメリカやヨーロッパのもので、傾向を示すものです。国や文化、人によって、ちがう結果になることもあります。'),
]
LD = json.dumps([
 {"@context": "https://schema.org", "@type": "WebPage", "name": "人に振り回されない・ストレスをためこまない・頭の中でぐるぐるしないしくみ", "url": "https://hatyu21-png.github.io/furimawasarenai.html", "inLanguage": "ja",
  "description": "自分が正しいと押しつける人、肩書きへの服従、嫌なことが強く残るしくみ、ハラスメントとDV、夢に振り回されるしくみ、スピリチュアルにはまるしくみ、ストレスとがまん、上手な吐き出し方、頭の中のぐるぐる（反すう）を、研究と公的機関の出典つきで説明するページ。",
  "isPartOf": {"@type": "WebSite", "name": "はじめて福業ナビ", "url": "https://hatyu21-png.github.io/"}, "dateModified": "2026-12-17",
  "citation": [u for u, _ in S.values()]},
 {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": t}} for q, t in FAQ]},
], ensure_ascii=False)
FAQ_HTML = sec('faq', 'よくある質問', '<p class="point">よく聞かれることを、短くまとめました。</p>' + ''.join(f'<h3>{q}</h3><p>{t}</p>' for q, t in FAQ))

page = f'''<!DOCTYPE html>
<html lang="ja">
<head>
{GA}<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>人に振り回されない・ストレスをためこまない・頭の中でぐるぐるしないしくみ｜はじめて福業ナビ</title>
<meta name="description" content="自分が正しいと押しつける人のしくみ、肩書きに従ってしまうしくみ、夢に振り回されるしくみ、スピリチュアルにはまるしくみ、ストレスをためこまないほうがいい理由、上手な吐き出し方、頭の中のぐるぐるから抜け出す方法を、研究と公的機関の出典つきで説明します。">
<meta name="robots" content="index,follow">
<link rel="canonical" href="https://hatyu21-png.github.io/furimawasarenai.html">
<meta property="og:type" content="article">
<meta property="og:locale" content="ja_JP">
<meta property="og:site_name" content="はじめて福業ナビ">
<meta property="og:title" content="人に振り回されない・ためこまない・ぐるぐるしないしくみ">
<meta property="og:url" content="https://hatyu21-png.github.io/furimawasarenai.html">
<meta property="og:description" content="振り回される、ためこむ、ぐるぐるするしくみと、抜け出す手がかりを、出典つきで。">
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
<div class="title-row">{ART}<h1>人に振り回されない・ためこまない・ぐるぐるしないしくみ</h1></div>
<p class="lede">人に振り回されること、ストレスをためこむこと、頭の中でぐるぐるすることのしくみを、研究と公的機関の出典つきで説明します。抜け出す手がかりと、ひとりで抱えないための相談先も紹介します。</p>
<p class="meta">最終確認 {CHECKED} ・ 研究論文と、研究機関や公的機関の公式ページをもとにしています</p>
</div></header>
<nav aria-label="ページ内の目次"><div class="in"><a href="./">トップへ</a><a href="shigarami.html">人間関係のしがらみ</a><a href="#soudan">相談先</a><a href="kangae.html">運営者の考え</a></div></nav>
<main>
{''.join(SECS)}{FAQ_HTML}</main>
<footer class="band"><div class="wrap"><p class="meta" style="margin:0"><a href="./">はじめて福業ナビ</a> ・ {CHECKED}更新</p></div></footer>
</body>
</html>
'''
open(os.path.join(site, 'furimawasarenai.html'), 'w', encoding='utf-8').write(page)
print('built furimawasarenai.html')
import runpy as _rp
_rp.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'simple.py'))['apply'](os.path.join(site, 'furimawasarenai.html'))
