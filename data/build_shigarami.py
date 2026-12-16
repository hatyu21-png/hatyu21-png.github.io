#!/usr/bin/env python3
"""Build shigarami.html (人間関係のしがらみの心理学). Psychology behind relationship ties and obligations, each with its source and year.
Usage: python3 -I data/build_shigarami.py SITE_DIR
Every figure comes from a named source that was read. Theories that are disputed say so.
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

S = {
 'hashimoto': ('https://www.jstage.jst.go.jp/article/jssp/31/1/31_882/_article/-char/ja', '橋本剛（2015年）「貢献感と援助要請の関連に及ぼす互恵性規範の増幅効果」社会心理学研究 31巻1号'),
 'naito': ('https://www.jstage.jst.go.jp/article/psysoc/53/3/53_3_179/_article/-char/ja', '内藤俊史・坂田悠里子（2010年）友人から親切を受けたときの感謝と負債感の研究、Psychologia 53巻3号'),
 'gao': ('https://pmc.ncbi.nlm.nih.gov/articles/PMC10762097/', 'Gao ほか（2024年）負債感（借りがある気持ち）の心理と脳の研究、Nature Communications 15巻'),
 'foot': ('https://web.mit.edu/curhan/www/docs/Articles/15341_Readings/Influence_Compliance/Freedman_Fraser_Foot-in-the-door.pdf', 'Freedman & Fraser（1966年）「Compliance without pressure: The foot-in-the-door technique」Journal of Personality and Social Psychology 4巻2号'),
 'asch': ('https://eclass.uowm.gr/modules/document/file.php/NURED262/%CE%A0%CE%A1%CE%A9%CE%A4%CE%9F%CE%A4%CE%A5%CE%A0%CE%91%20%CE%91%CE%A1%CE%98%CE%A1%CE%91/Asch%20studies%20in%20independence%20and%20conformity%201956%20PM.pdf', 'Asch（1956年）「Studies of independence and conformity」Psychological Monographs 70巻9号'),
 'bond': ('https://d-r-b-o-b.github.io/teaching/web_PSY333/Week_12/Ashe_meta.pdf', 'Bond & Smith（1996年）「Culture and conformity」Psychological Bulletin 119巻1号'),
 'takano': ('https://www.jstage.jst.go.jp/article/jjpsy1926/68/4/68_4_312/_article/-char/ja', '高野陽太郎・纓坂英子（1997年）「“日本人の集団主義”と“アメリカ人の個人主義” 通説の再検討」心理学研究 68巻4号'),
 'prentice': ('https://www.gsb.stanford.edu/faculty-research/publications/pluralistic-ignorance-alcohol-use-campus-some-consequences', 'Prentice & Miller（1993年）「Pluralistic ignorance and alcohol use on campus」Journal of Personality and Social Psychology 64巻2号'),
 'abe': ('https://www.kodansha.co.jp/book/products/0000146724', '阿部謹也『「世間」とは何か』（講談社現代新書、1995年）'),
 'yamamoto': ('https://books.bunshun.jp/ud/book/num/9784167911997', '山本七平『「空気」の研究』（1977年、文春文庫 2018年）'),
 'kokami': ('https://www.kodansha.co.jp/book/products/0000210492', '鴻上尚史『「空気」と「世間」』（講談社現代新書、2009年）'),
 'yamagishi': ('https://lynx.let.hokudai.ac.jp/COE21/workingpaper/no01abstract.pdf', '山岸俊男による日米の信頼の実験の解説（北海道大学）。もとの研究は山岸俊男・山岸みどり（1994年）Motivation and Emotion 18巻2号'),
 'belong': ('https://www.hendrix.edu/uploadedFiles/Academics/Faculty_Resources/2016_FFC/Baumeister%20and%20Leary%20(1995).pdf', 'Baumeister & Leary（1995年）「The need to belong」Psychological Bulletin 117巻3号'),
 'reject': ('https://www.sciencedaily.com/releases/2003/10/031010074045.htm', 'ScienceDaily（2003年10月10日）：Eisenberger・Lieberman・Williams（2003年）Science 掲載の仲間はずれの脳の研究の紹介'),
 'sunk': ('https://cognition.aau.at/bg/BA/Arkes%20%26%20Blumer%201985.pdf', 'Arkes & Blumer（1985年）「The psychology of sunk cost」Organizational Behavior and Human Decision Processes 35巻'),
 'rusbult': ('https://faculty.wcas.northwestern.edu/eli-finkel/documents/13_Rusbult1983_JournalOfPersonalityAndSocialPsychology.pdf', 'Rusbult（1983年）関係を続ける気持ち（投資モデル）の7か月の追跡研究、Journal of Personality and Social Psychology 45巻1号'),
 'spot': ('https://www.psychologytoday.com/us/blog/decisions-that-matter/202206/stuck-in-your-own-spotlight-misery', 'Psychology Today（2022年6月30日）：Gilovich・Medvec・Savitsky（2000年）Journal of Personality and Social Psychology のTシャツ実験の紹介'),
 'koyou': ('https://www.mhlw.go.jp/toukei/itiran/roudou/koyou/doukou/26-2/dl/gaikyou.pdf', '厚生労働省「令和7年 雇用動向調査結果の概況」（2026年8月31日公表）14ページ'),
 'anzen': ('https://www.mhlw.go.jp/toukei/list/dl/r06-46-50_gaikyo.pdf', '厚生労働省「令和6年 労働安全衛生調査（実態調査）の概況」（2025年8月7日公表）'),
 'assert1': ('https://www.no-harassment.mhlw.go.jp/countermeasure/conversation-technique/c1', '厚生労働省 あかるい職場応援団「【1】相互尊重｜言い方ひとつで変わる会話術」（2026年）'),
 'assert6': ('https://www.no-harassment.mhlw.go.jp/countermeasure/conversation-technique/c6', '厚生労働省 あかるい職場応援団「【6】すぐに使える相互尊重｜言い方ひとつで変わる会話術」（2026年）'),
 'roudou': ('https://www.mhlw.go.jp/general/seido/chihou/kaiketu/index.html', '厚生労働省「個別労働紛争解決制度（労働相談、助言・指導、あっせん）」'),
 'kokoro': ('https://www.mhlw.go.jp/mamorouyokokoro/soudan/tel/index.html', '厚生労働省「まもろうよ こころ」電話相談'),
}
def src(*keys): return '<p class="src">出典：' + '、'.join(a(*S[k]) for k in keys) + '</p>'

style += '''
/* SHIGARAMI: */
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
       f'<circle cx="17" cy="22" r="6" fill="var(--paper)" {_K}/><path d="M9 44 C9 34 25 34 25 44" fill="var(--sun)" {_K}/>'
       f'<circle cx="47" cy="22" r="6" fill="var(--paper)" {_K}/><path d="M39 44 C39 34 55 34 55 44" fill="var(--sunsoft)" {_K}/>'
       f'<path d="M24 38 C30 30 28 48 33 40 C37 33 36 46 40 38" fill="none" stroke="var(--red)" stroke-width="2.5" stroke-linecap="round"/></svg>')

def sec(sid, title, body):
    return f'<section class="band sec" id="{sid}"><div class="wrap">\n<h2>{title}</h2>\n{body}\n</div></section>\n'
def hint(t): return f'<div class="hint"><b>気づくと、少し楽になること</b>{t}</div>'
NOTE = '（このページの考えで、研究で確かめたことではありません）'

SECS = [
 sec('ichigen', 'ひとことで：しがらみは、だれにでもある心のしくみから生まれる',
  '<p class="point">人間関係のしがらみは、その人が弱いから生まれるのではありません。だれにでもある心のしくみが、いくつも重なって生まれます。</p>'
  '<ul><li><b>借りを返したくなる</b>：親切を受けると、お返しをしなければと感じる。</li>'
  '<li><b>まわりに合わせてしまう</b>：みんなとちがうことを言うのはこわい。</li>'
  '<li><b>みんながそう思っていると思いこむ</b>：本当は自分と同じ考えの人も多いのに。</li>'
  '<li><b>仲間はずれがつらい</b>：つながりたい気持ちは、とても強い。</li>'
  '<li><b>ここまで続けたから、やめられない</b>：使った時間やお金が惜しい。</li>'
  '<li><b>人の目が気になる</b>：でも、思っているほど見られていない。</li></ul>'
  '<p>下の題目を押すと、それぞれの研究と出典、それに「気づくと、少し楽になること」が開きます。最後に、ほどよい距離のとり方と相談先があります。</p>'
  '<p>心理学の研究は、人の傾向を調べたものです。全員にあてはまるわけではありません。</p>'),
 sec('henpo', '借りを返したくなる（返報性と、借りがある気持ち）',
  '<p class="point">親切を受けると、うれしい気持ちと同時に「返さなければ」という気持ちも生まれます。この「返さなければ」が強いと、重荷になります。</p>'
  '<ul><li>日本の大学生の研究では、友人から親切を受けたとき、うれしい気持ちは「人を助けたい」につながり、借りがある気持ち（負債感）は「助けなければならない」という義務感につながっていました（内藤・坂田、2010年）。</li>'
  '<li>借りがある気持ちは、「相手に負担をかけた」という申し訳なさと、「返さなければ」という義務感が合わさったものだ、とする研究があります。義務感は、相手に見返りを期待する気持ちが見えたときに強くなり、重荷や不安、反発と結びついていました。申し訳なさや義務感が強い人ほど、助けを断りやすくなっていました（Gao ほか、2024年。中国の人を対象にした研究で、文化による差はまだわかっていません）。</li>'
  '<li>日本の大人500人の調査では、「自分は人の役に立てていない」と感じている人ほど、困ったときに助けを求めにくい傾向がありました。「お互いさま」の意識が強い職場ほど、この傾向は強くなっていました（橋本、2015年）。</li></ul>'
  '<p>日本語の「義理」も、この「返さなければ」に近い言葉です。ただ、「義理」そのものを数字で測った研究は、このページでは見つけられませんでした。</p>'
  + hint('「返さなければ」と感じたら、それが感謝なのか、義務感なのかを分けてみる。相手の見返りの期待に気づいたときの重さは、あなたの心が狭いからではありません。')
  + src('naito', 'gao', 'hashimoto')),
 sec('chiisana', '小さな「はい」から、断りにくくなる',
  '<p class="point">小さなお願いを一度引き受けると、次の大きなお願いも断りにくくなることが、昔から知られています。</p>'
  '<p>アメリカの実験では、家の庭に大きな看板を立てさせてほしいという大きなお願いを、いきなりされた人で引き受けたのは2割未満でした。先に小さなお願いを引き受けていた人たちは、半分以上が引き受けました（Freedman & Fraser、1966年）。</p>'
  '<p>人づきあいでも、最初は軽い手伝いだったものが、いつのまにか当たり前の役目になっていることがあります。</p>'
  + hint('お願いされたら、すぐに「はい」と言う前に一呼吸おく。「この先も続けられるか」で決めてよい。' + NOTE)
  + src('foot')),
 sec('douchou', 'まわりに合わせてしまう（同調圧力）',
  '<p class="point">答えがはっきりしていても、まわりの全員がちがう答えを言うと、人はそれに合わせてしまうことがあります。</p>'
  '<ul><li>線の長さを比べる簡単な実験で、まわりの人（実はサクラ）がそろってまちがった答えを言うと、まちがった答えに合わせた答えが全体の36.8%ありました。ひとりで答えたときのまちがいは0.7%でした。一度も合わせなかった人は、約4分の1でした（Asch、1956年、123人）。</li>'
  '<li>17か国の133の実験をまとめた研究では、まわりの人数が多いほど合わせやすく、集団を重んじる文化の国ほど合わせやすい傾向がありました。アメリカでは、1950年代から合わせる人が減っていました（Bond & Smith、1996年）。</li></ul>'
  '<p>合わせてしまうのは、多くの人に起きることです。逆に、約4分の1の人は一度も合わせませんでした。合わせない選択も、ちゃんとあります。</p>'
  + hint('自分の答えがみんなとちがっても、それだけでまちがいとは限らない。まずは心の中で「自分はこう思う」と決めておく。' + NOTE)
  + src('asch', 'bond')),
 sec('omoikomi', 'みんながそう思っていると思いこむ（多元的無知）',
  '<p class="point">本当は多くの人が「いやだな」と思っているのに、「みんなは平気なんだ」とおたがいに思いこんで、だれも言い出せないことがあります。</p>'
  '<p>アメリカの大学の4つの研究では、学生は、まわりの学生が大学の飲酒の習慣を自分より気楽に受け入れていると思いこんでいました。友だちについても同じでした。男子学生は、思いこんだ「みんなの考え」に、自分の考えを寄せていきました（Prentice & Miller、1993年）。</p>'
  '<p>「空気」が強く感じられるとき、その空気を本当に望んでいる人は、思ったより少ないかもしれません。</p>'
  + hint('「いやだと思っているのは自分だけ」と感じたら、ほかにも同じ人がいるかもしれないと考えてみる。信頼できるひとりに、小さく話してみる。' + NOTE)
  + src('prentice')),
 sec('seken', '日本の「世間」と「空気」',
  '<p class="point">日本では、人を動かすものとして「世間」や「空気」がよく語られます。ただし、これは主に考え方や評論で、実験で確かめたものとは分けて読む必要があります。</p>'
  '<ul><li><b>世間</b>：歴史学者の阿部謹也は、古代から今まで日本人の生活を支配してきた枠組みを「世間」と呼び、その正体を考えました（1995年）。</li>'
  '<li><b>空気</b>：評論家の山本七平は、その場の「空気」が、大きな力を持って人の判断を決めてしまうことを論じました（1977年）。</li>'
  '<li><b>空気と世間</b>：作家・演出家の鴻上尚史は、「空気」の存在におびえている人は多いとして、二つの関係を考えました（2009年）。</li></ul>'
  '<p class="point">「日本人は集団に合わせる」という話には、研究からの反論もあります。</p>'
  '<ul><li>日本とアメリカをくらべた10の研究を見直した論文は、合わせる行動の実験などでは大きな差がなく、「日本人は集団主義」という通説は支持されないと結論づけています（高野・纓坂、1997年。著者たちの見方で、意見は分かれています）。</li>'
  '<li>「人は一般に信頼できる」と考える人は、日本人よりアメリカ人のほうが多いという調査結果があります（山岸・山岸、1994年。国を代表する選び方ではありません）。研究者の山岸俊男は、日本の協力は、人を信じているからというより、まわりの目や関係の中で安心できるしくみに支えられていると論じました。</li></ul>'
  + hint('「日本人だから合わせるのは仕方ない」とは限りません。しがらみは、国民性よりも、その場のしくみ（だれが見ているか、断ったら何が起きるか）から生まれていることがあります。' + NOTE)
  + src('abe', 'yamamoto', 'kokami', 'takano', 'yamagishi')),
 sec('nakama', '仲間はずれがつらい（つながりたい欲求）',
  '<p class="point">人とつながりたい気持ちは、とても強く、基本的な欲求だとされています。だから、関係を切ることもこわくなります。</p>'
  '<ul><li>研究をまとめた論文は、人はすぐにつながりをつくり、いったんできたつながりを終わらせることに抵抗すると述べています。つながりがないことは、健康や心の状態の悪さと関係していました（Baumeister & Leary、1995年）。</li>'
  '<li>ボール回しのコンピューターゲームで仲間はずれにされると、体の痛みに関わる脳の部分が活発になっていました。研究者は、仲間はずれのつらさは、つながりを取り戻させるために進化したのではないかと述べています（Eisenberger ほか、2003年、13人）。研究者のひとりは、つらさを言葉にすると、つらさを感じる脳の働きが少しおさまるかもしれないと話しています。</li></ul>'
  + hint('グループを抜けるのがつらいのは、自然なことです。ひとつの場所だけにつながりを頼らず、ほかにもつながれる場所をもっておくと、抜けるときの痛みは小さくなるかもしれません。' + NOTE)
  + src('belong', 'reject')),
 sec('sunk', 'ここまで続けたから、やめられない（サンクコスト）',
  '<p class="point">もう戻ってこない時間やお金（サンクコスト）が惜しくて、合わないとわかっていても続けてしまうことがあります。</p>'
  '<ul><li>劇場の年間チケットを定価で買った人は、割引で買った人より、前半の公演によく足を運んでいました（Arkes & Blumer、1985年）。払ったお金が、続ける理由になっていました。</li>'
  '<li>恋人どうし34組を7か月追った研究では、関係を続けようという気持ちは、満足しているほど、ほかの選択肢が少ないほど、そしてそれまでにかけてきたもの（時間、思い出、共通の友人など）が多いほど強くなっていました（Rusbult、1983年）。</li></ul>'
  '<p>長いつきあいの人間関係や、長くいる職場をやめにくいのも、このしくみと関係しています。お金の話のサンクコストは<a href="nagare.html">「稼げる話のお金の流れ」</a>にもあります。</p>'
  + hint('「これまで」ではなく「これから」で考えてみる。「今日はじめて出会った関係だとしたら、自分は続けるだろうか」と問い直す。' + NOTE)
  + src('sunk', 'rusbult')),
 sec('hitonome', '人の目が気になる（思っているほど見られていない）',
  '<p class="point">人は、自分がどれだけ人の目に入っているかを、大きく見積もりがちです。</p>'
  '<p>大学の実験で、目立つ人の顔がのったTシャツを着て部屋に入った学生は、「半分くらいの人が気づいた」と予想しました。実際に気づいていたのは23%でした（Gilovich ほか、2000年。数字は2022年の紹介記事から）。</p>'
  '<p>断ったら嫌われる、変に思われる、という心配も、実際より大きく感じているのかもしれません。</p>'
  + hint('人の目が気になったら、「みんなは自分のことで忙しい」と思い出す。' + NOTE)
  + src('spot')),
 sec('shokuba', '数字で見る、職場の人間関係',
  '<p class="point">仕事をやめた理由として、「職場の人間関係」はいつも上のほうに入っています。</p>'
  '<ul><li>2025年に転職した人が前の仕事をやめた理由で、「職場の人間関係が好ましくなかった」は男性8.9%、女性11.5%でした。女性では、「その他の個人的理由」を除くと、「労働時間、休日等の労働条件が悪かった」12.9%に次いで2番目でした（厚生労働省、2026年8月公表）。</li>'
  '<li>仕事で強い不安やストレスを感じている働く人のうち、その中身に「対人関係（セクハラ・パワハラを含む）」を挙げた人は26.1%でした（厚生労働省、2025年8月公表）。</li></ul>'
  + hint('人間関係で仕事を変える人はめずらしくありません。ただ、副業や働き方を考えるときも、お金だけでなく「どんな人とどれくらい関わるか」を考えておくと、あとで楽になります。' + NOTE)
  + src('koyou', 'anzen')),
 sec('kyori', 'ほどよい距離のとり方（自分も相手も大切にする）',
  '<p class="point">しがらみを減らすのは、人を切ることではなく、自分も相手も大切にする伝え方を身につけることから始められます。</p>'
  '<p>厚生労働省のハラスメント対策のページは、伝え方を3つに分けています。</p>'
  '<ul><li><b>相手を否定する（攻撃型）</b>：自分の意見を押しつけて、相手の考えを聞かない。</li>'
  '<li><b>自分を否定する（受け身型）</b>：相手に合わせすぎて、謝ってばかり。軽く扱われやすくなる。</li>'
  '<li><b>おたがいを大切にする（相互尊重）</b>：自分の考えをはっきり伝え、相手の話もよく聞く。ほかの2つの真ん中ではない、と書かれています。</li></ul>'
  '<p>同じページは、すぐに使える工夫として、話の目的と時間を先に伝える、お願いは「〜していただけませんか」の形にする、反対するときは賛成できるところを具体的に伝えてから自分の考えを言う、「すみません」の代わりに「ありがとう」「助かりました」を使う、などを挙げています。</p>'
  '<p class="point">このページで集めた研究から、しがらみに気づくための問いをまとめると、次のようになります。' + NOTE + '</p>'
  '<ol><li>これは感謝？　それとも義務感？（借りを返したくなる）</li>'
  '<li>この「はい」は、この先も続けられる？（小さな「はい」）</li>'
  '<li>みんな本当にそう思っている？（多元的無知）</li>'
  '<li>「これまで」ではなく「これから」で選んでいる？（サンクコスト）</li>'
  '<li>ほかにもつながれる場所はある？（仲間はずれのつらさ）</li></ol>'
  + src('assert1', 'assert6')),
 sec('soudan', 'ひとりで抱えきれないときの相談先',
  '<p class="point">職場のいじめや嫌がらせ、つらい気持ちは、ひとりで抱えなくて大丈夫です。</p>'
  '<ul><li><b>総合労働相談コーナー</b>（各都道府県の労働局など）：職場の問題を相談できます。いじめ・嫌がらせなどの職場の争いについて、労働局の助言・指導やあっせんという制度があり、利用は無料です。</li>'
  '<li><b>こころの健康相談統一ダイヤル</b>：0570-064-556（受付の曜日と時間は都道府県によってちがいます）。ほかの電話やSNSの相談先は、厚生労働省の「まもろうよ こころ」にまとまっています。</li></ul>'
  + src('roudou', 'kokoro')),
 sec('kanren', 'あわせて読みたいページ',
  '<p class="point">しがらみの話は、このサイトのほかのページともつながっています。</p>'
  '<ul><li><a href="yokkyu.html">人の欲求のまとめ</a>：「人とつながりたい、でもしがらみは減らしたい」という欲求と、そこから見える商売のヒント。</li>'
  '<li><a href="kangae.html">運営者の考え</a>：運営者ひとりの意見。「会社の人間関係でも、自分の得意なことで生きていくのがいい」「人は、感情と理性のせめぎ合いの中で生きている」「社会の仕組みから抜け出すのは、本当は簡単」など。</li>'
  '<li><a href="mawaru.html">お金と世の中が回るしくみ</a>：家計、会社、国のつながり。人間関係のしがらみの外側にある、社会のしくみ。</li>'
  '<li><a href="annai.html#kokoro">人の判断のくせ（感情と理性）</a>：はじめての副業ガイドの中の節。</li></ul>'),
 sec('shutten', '出典', '<p class="point">このページの研究と数字は、次のページを読んで書きました（' + CHECKED + '確認）。</p><ul>' + ''.join(f'<li>{a(u, t)}</li>' for u, t in S.values()) + '</ul>'
  '<p>本の内容は、出版社の紹介文をもとに短くまとめました。英語の研究は、論文か大学・専門誌の紹介を読んで、やさしい日本語にしています。</p>'),
]

FAQ = [
 ('人間関係のしがらみは、なぜ生まれるのですか？', '心理学では、借りを返したくなる気持ち（返報性）、まわりに合わせる傾向（同調）、みんながそう思っていると思いこむこと（多元的無知）、仲間はずれのつらさ、ここまで続けたから惜しいという気持ち（サンクコスト）などが重なって生まれると考えられます。だれにでもある心のしくみです。'),
 ('同調圧力に負けてしまうのは、自分が弱いからですか？', 'いいえ。Asch（1956年）の実験では、まわりがそろってまちがえると、まちがった答えに合わせた答えが全体の36.8%ありました。多くの人に起きることです。一方で約4分の1の人は一度も合わせませんでした。'),
 ('日本人は特に空気を読むのですか？', '「世間」や「空気」は日本でよく論じられてきましたが、日本人が特に集団主義だという通説には、日米をくらべた研究からの反論もあります（高野・纓坂、1997年）。しがらみは国民性よりも、その場のしくみから生まれていることがあります。'),
 ('しがらみを減らすにはどうすればいいですか？', '厚生労働省は、自分も相手も大切にする「相互尊重」の伝え方をすすめています。お願いされたらすぐに引き受けず一呼吸おく、「これまで」ではなく「これから」で考える、ほかにもつながれる場所をもつ、なども手がかりになります。'),
]
LD = json.dumps([
 {"@context": "https://schema.org", "@type": "WebPage", "name": "人間関係のしがらみの心理学", "url": "https://hatyu21-png.github.io/shigarami.html", "inLanguage": "ja",
  "description": "人間関係のしがらみが生まれる心のしくみ（返報性、同調、多元的無知、世間と空気、仲間はずれ、サンクコスト、人の目）を、心理学の研究と公的な調査から出典と年つきでまとめ、ほどよい距離のとり方と相談先を書いたページ。",
  "isPartOf": {"@type": "WebSite", "name": "はじめて福業ナビ", "url": "https://hatyu21-png.github.io/"}, "dateModified": "2026-12-13",
  "citation": [u for u, _ in S.values()]},
 {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": t}} for q, t in FAQ]},
], ensure_ascii=False)
FAQ_HTML = sec('faq', 'よくある質問', '<p class="point">よく聞かれることを、短くまとめました。</p>' + ''.join(f'<h3>{q}</h3><p>{t}</p>' for q, t in FAQ))

page = f'''<!DOCTYPE html>
<html lang="ja">
<head>
{GA}<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>人間関係のしがらみの心理学｜はじめて福業ナビ</title>
<meta name="description" content="借りを返したくなる、まわりに合わせてしまう、やめたくてもやめられない。人間関係のしがらみが生まれる心のしくみを、心理学の研究と公的な調査から出典と年つきでまとめ、ほどよい距離のとり方と相談先を書きました。">
<meta name="robots" content="index,follow">
<link rel="canonical" href="https://hatyu21-png.github.io/shigarami.html">
<meta property="og:type" content="article">
<meta property="og:locale" content="ja_JP">
<meta property="og:site_name" content="はじめて福業ナビ">
<meta property="og:title" content="人間関係のしがらみの心理学">
<meta property="og:url" content="https://hatyu21-png.github.io/shigarami.html">
<meta property="og:description" content="しがらみが生まれる心のしくみを、研究の出典つきで。ほどよい距離のとり方と相談先も。">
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
<div class="title-row">{ART}<h1>人間関係のしがらみの心理学</h1></div>
<p class="lede">人間関係のしがらみは、だれにでもある心のしくみから生まれます。心理学の研究と公的な調査を、出典と年つきで集めました。</p>
<p class="meta">最終確認 {CHECKED} ・ 研究と数字はすべて出典と年つき</p>
</div></header>
<nav aria-label="ページ内の目次"><div class="in"><a href="./">トップへ</a><a href="yokkyu.html">人の欲求のまとめ</a><a href="kangae.html">運営者の考え</a></div></nav>
<main>
{''.join(SECS)}{FAQ_HTML}</main>
<footer class="band"><div class="wrap"><p class="meta" style="margin:0"><a href="./">はじめて福業ナビ</a> ・ {CHECKED}更新</p></div></footer>
</body>
</html>
'''
open(os.path.join(site, 'shigarami.html'), 'w', encoding='utf-8').write(page)
print('built shigarami.html')
import runpy as _rp
_rp.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'simple.py'))['apply'](os.path.join(site, 'shigarami.html'))
