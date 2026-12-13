#!/usr/bin/env python3
"""Build shindan.html (向いている副業の診断). A light, free self-check: 10 tap questions, then 2-3 directions,
each with why it fits, a button to the matching page of THIS site, and one small first step.
Usage: python3 -I data/build_shindan.py SITE_DIR
Rules: answers stay in the browser (no storage, no sending, no analytics events, nothing in the URL).
A rough guide only: no income promises, no figures, no products or outside services. Links go to this site's own pages only.
"""
import sys, re, os, json
site = sys.argv[1]
idx = open(os.path.join(site, 'index.html'), encoding='utf-8').read()
style = re.search(r'<style>([\s\S]*?)</style>', idx).group(1)
sprite = re.search(r'<svg width="0" height="0"[\s\S]*?</svg>', idx).group(0)
GA = re.search(r'<!-- Google tag \(gtag\.js\) -->[\s\S]*?</script>\s*<script>[\s\S]*?</script>\n', idx)
GA = GA.group(0) if GA else ''
CHECKED = '2026年12月13日'

# Directions. page/label = button to this site's page. more = extra links on this site. step = one small first step.
D = [
 {'id': 'oshieru', 'name': 'スマホやAIの使い方を、近くの人に教える',
  'fit': '人と話すことと教えることが好きで、スマホやAIを使える人に合います。40代・50代でも、スマホやAIの使い方に困っている人は多くいます。',
  'page': 'annai.html#kikikata', 'label': '「AIに何を聞けばいいか分からないとき」を見る',
  'more': [('komarigoto.html#age', '40代・50代の困りごと')],
  'step': '家族や近所の人に「スマホで困っていること、ある？」と聞いて、ひとつだけ一緒にやってみる。'},
 {'id': 'pet', 'name': 'ペットのお世話や見守りを手伝う',
  'fit': '動物が好きで、外に出て動ける人に合います。ペットを家族と感じる人には、留守のときの預け先などの困りごとがあります。',
  'page': 'pet.html#hint', 'label': '「ペットは家族」のページを見る',
  'more': [('kangae.html', '運営者の考え（9. ペットと暮らす人の困りごと）')],
  'step': 'ペットを飼っている知り合いに、留守のときに何が困るかを聞いてみる。',
  'note': 'お金をもらって動物を預かるなどの仕事には、始める前に動物取扱業の登録が必要なものがあります（環境省。くわしくはページの中に）。'},
 {'id': 'hatake', 'name': '畑や直売所など、地元の食の手伝い',
  'fit': '食べ物や野菜に興味があって、外で体を動かすのが好きな人に合います。人の手がいる仕事は、これからも求められると運営者は考えています。',
  'page': 'kangae.html', 'label': '「運営者の考え」（13. 衣食住の仕事）を見る',
  'more': [('pet.html#hint', 'ほかの暮らしの困りごとの例（ペット）')],
  'step': '市区町村の広報や直売所の張り紙で、手伝いの募集がないか見てみる。'},
 {'id': 'te', 'name': '家事・料理・かんたんな修理など、手を動かす暮らしの仕事',
  'fit': '手や体を動かすのが好きで、人の役に立つのがうれしい人に合います。1回だけの短い仕事から試せます。',
  'page': 'shikaku.html#type', 'label': '「タイプで選ぶ」を見る',
  'more': [('kangae.html', '運営者の考え（13. 衣食住の仕事）')],
  'step': '1回だけの短い仕事を一度やってみて、体と時間の感じを確かめる。'},
 {'id': 'kaku', 'name': '文章を書く・調べてまとめる仕事',
  'fit': 'ひとりでじっくり作業できて、書くことや調べることが好きな人に合います。家の中で、短い時間からでも始められます。',
  'page': 'shikaku.html#type', 'label': '「タイプで選ぶ」を見る',
  'more': [('horidashi.html', '信頼できるページの見つけ方（掘り出しサイト）')],
  'step': '好きなテーマで、信頼できる出典を3つ集めて、短いまとめを1本書いてみる。'},
 {'id': 'kiku', 'name': '人の話を聞く・相談に乗る',
  'fit': '人の困りごとを聞くのが苦にならず、人と話すのが好きな人に合います。「1回いくら」の形にしやすい分野です。',
  'page': 'shikaku.html#type', 'label': '「タイプで選ぶ」を見る',
  'more': [('shigarami.html', '人間関係のしがらみの心理学'), ('annai.html#connect', '公的な相談先')],
  'step': '「話を聞くだけで、医療や法律の助言はしない」など、することとしないことを紙に書き出してみる。',
  'note': '深い悩みを聞いたときは、公的な相談先を伝えられるようにしておくと安心です。'},
 {'id': 'tsukuru', 'name': 'AIを使って、アプリや便利なしくみを作る',
  'fit': 'ひとりで画面に向かうのが好きで、スマホやAIが得意な人に合います。「こんなものが欲しい」という声から作るものを選べます。',
  'page': 'ideas.html', 'label': '「アプリのアイデア帳」を見る',
  'more': [('yokkyu.html', '人の欲求のまとめ')],
  'step': 'アイデア帳から声をひとつ選び、AIに「これを作るには何から始めればいい？」と聞いてみる。'},
]
# Questions: each option = (label, trait shown as a reason or '', {direction id: points})
Q = [
 ('人と会って話すのと、ひとりで作業するのと、どちらが好きですか？', [
   ('人と会って話すのが好き', '人と会って話すのが好き', {'oshieru': 2, 'pet': 1, 'hatake': 1, 'te': 1, 'kiku': 2}),
   ('ひとりで作業するのが好き', 'ひとりで作業するのが好き', {'kaku': 2, 'tsukuru': 2}),
   ('どちらも同じくらい', '', {'oshieru': 1, 'kaku': 1})]),
 ('手や体を動かすのと、画面に向かうのと、どちらが好きですか？', [
   ('手や体を動かすほう', '手や体を動かすのが好き', {'pet': 1, 'hatake': 2, 'te': 2}),
   ('画面に向かうほう', '画面に向かう作業が好き', {'kaku': 2, 'tsukuru': 2}),
   ('どちらも同じくらい', '', {'oshieru': 1, 'kiku': 1})]),
 ('動物は好きですか？', [
   ('大好き', '動物が好き', {'pet': 3}),
   ('ふつう', '', {}),
   ('苦手', '', {'pet': -3})]),
 ('料理や食べ物、畑や野菜に興味はありますか？', [
   ('とてもある', '食べ物や畑に興味がある', {'hatake': 3, 'te': 1}),
   ('少しある', '食べ物に少し興味がある', {'hatake': 1, 'te': 1}),
   ('あまりない', '', {'hatake': -1})]),
 ('文章を書いたり、調べてまとめたりするのは好きですか？', [
   ('好き', '書くことや調べることが好き', {'kaku': 3, 'tsukuru': 1}),
   ('ふつう', '', {'kaku': 1}),
   ('苦手', '', {'kaku': -2})]),
 ('人に何かを教えるのは好きですか？', [
   ('好き', '教えることが好き', {'oshieru': 3, 'kiku': 1}),
   ('ふつう', '', {'oshieru': 1}),
   ('苦手', '', {'oshieru': -2})]),
 ('人の困りごとや話を聞くのは、苦になりませんか？', [
   ('苦にならない', '人の話を聞くのが苦にならない', {'kiku': 3, 'oshieru': 1, 'pet': 1}),
   ('ときどきなら', '', {'kiku': 1}),
   ('疲れてしまう', '', {'kiku': -3})]),
 ('スマホやAIを使うのは得意ですか？', [
   ('得意', 'スマホやAIが得意', {'oshieru': 3, 'tsukuru': 3}),
   ('ふつうに使える', 'スマホをふつうに使える', {'oshieru': 1, 'tsukuru': 1, 'kaku': 1}),
   ('まだ苦手', '', {'oshieru': -3, 'tsukuru': -2})]),
 ('家の外に出て動くのと、家の中で過ごすのと、どちらが合いますか？', [
   ('外に出るほう', '外に出て動くのが合う', {'pet': 1, 'hatake': 2, 'te': 1, 'oshieru': 1}),
   ('家の中のほう', '家の中で過ごすのが合う', {'kaku': 2, 'tsukuru': 2, 'kiku': 1}),
   ('どちらも同じくらい', '', {})]),
 ('1週間に、副業に使えそうな時間はどれくらいですか？', [
   ('2時間くらいまで', '使える時間は短め', {'kaku': 1, 'tsukuru': 1, 'kiku': 1}),
   ('3〜5時間くらい', '', {'oshieru': 1, 'pet': 1}),
   ('6時間より多い', 'まとまった時間がとれる', {'hatake': 1, 'te': 1})]),
]
DATA = json.dumps({'d': D, 'q': [{'t': t, 'o': [{'l': l, 'w': w, 'p': p} for l, w, p in o]} for t, o in Q]},
                  ensure_ascii=False).replace('</', '<\\/')

def esc(s): return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
LIST = ''.join(f'<li><b>{esc(d["name"])}</b>：{esc(d["fit"])} <a href="{d["page"]}">{esc(d["label"])}</a></li>' for d in D)
QLIST = ''.join(f'<li>{esc(t)}（{"／".join(esc(l) for l, _, _ in o)}）</li>' for t, o in Q)

FAQ = [
 ('答えはどこかに送られますか？', '送られません。答えはこのページの中だけで使い、保存もしません。ページを閉じると消えます。どの方向が出たかと、結果のリンクが押されたかの数だけ、アクセス解析で数えます。このサイト全体の閲覧数の数え方は「このサイトについて」にあります。'),
 ('診断の結果どおりにすれば、稼げますか？', 'いいえ。この診断は、向いていそうな方向の目安です。向いているかどうかも、収入も約束するものではありません。まず小さく試して、自分に合うか確かめてください。'),
 ('結果のリンクはどこに飛びますか？', 'このサイトの中のページだけです。外のサービスや商品をすすめることはしません。'),
]
FAQ_HTML = ('<section class="band sec" id="faq"><div class="wrap"><h2>よくある質問</h2><div class="faq">'
            + ''.join(f'<div class="item"><h3>{esc(q)}</h3><p>{esc(a)}</p></div>' for q, a in FAQ) + '</div></div></section>')
LD = json.dumps({'@context': 'https://schema.org', '@graph': [
  {'@type': 'WebPage', 'name': '向いている副業の診断', 'url': 'https://hatyu21-png.github.io/shindan.html', 'inLanguage': 'ja',
   'dateModified': '2026-12-13', 'isPartOf': {'@type': 'WebSite', 'name': 'はじめて副業ナビ', 'url': 'https://hatyu21-png.github.io/'},
   'description': '10の質問にタップで答えると、向いていそうな副業の方向が2〜3つと、その理由、くわしいページ、最初の小さな一歩がわかる無料の診断。答えは送らず、保存もしません。収入を約束するものではありません。'},
  {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in FAQ]}]},
  ensure_ascii=False).replace('</', '<\\/')

K = 'stroke="var(--ink)" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round"'
ART = (f'<svg class="title-art" viewBox="0 0 64 64" aria-hidden="true" focusable="false"><circle cx="32" cy="32" r="31" fill="var(--sunsoft)"/>'
       f'<path d="M32 52 V32" {K}/><path d="M32 38 C24 38 18 33 18 25 C26 25 32 30 32 38 Z" fill="var(--leaf2)" {K}/>'
       f'<path d="M32 33 C32 25 38 20 46 20 C46 28 40 33 32 33 Z" fill="var(--leaf1)" {K}/><path d="M22 52 H42" {K}/>'
       f'<text x="47" y="16" text-anchor="middle" font-size="15" font-weight="700" fill="var(--slate)">?</text></svg>')

CSS = '''
/* SHINDAN: one question at a time, big tap buttons */
.sd{max-width:640px}
.sd-bar{height:10px;background:var(--panel);border-radius:999px;overflow:hidden;margin:4px 0 6px}
.sd-bar i{display:block;height:100%;width:0;background:var(--slate);transition:width .2s}
.sd-count{font-size:15px;color:var(--sub);margin:0 0 6px}
.sd-q{font-size:clamp(20px,3vw,24px);font-weight:700;line-height:1.5;margin:6px 0 16px}
.sd-opts{display:grid;gap:12px}
.sd-opt{font:inherit;font-size:18px;font-weight:700;text-align:left;min-height:56px;padding:12px 18px;background:var(--paper);color:var(--ink);border:2px solid var(--ink);border-radius:14px;cursor:pointer}
@media(hover:hover){.sd-opt:hover{background:var(--panel)}}
.sd-opt:focus-visible{background:var(--panel)}
.sd-opt:focus-visible{outline:3px solid var(--slate);outline-offset:2px}
.sd-back{font:inherit;font-size:15px;background:none;border:0;color:var(--slate);text-decoration:underline;cursor:pointer;padding:12px 0;min-height:44px;margin-top:6px}
.sd-start{font:inherit;font-size:19px;font-weight:700;min-height:56px;padding:12px 28px;background:var(--sun);color:#1b1b3a;border:2px solid var(--ink);border-radius:999px;cursor:pointer;margin-top:8px}
.sd-start:focus-visible{outline:3px solid var(--slate);outline-offset:2px}
.sd-safe{font-size:15px;color:var(--sub);margin:12px 0 0}
.sd-res h2{margin:0 0 6px}
.sd-warn{background:var(--panel);border-radius:12px;padding:12px 14px;font-size:16px;margin:10px 0 18px}
.sd-card{background:var(--paper);border:1px solid var(--rule);border-radius:14px;padding:18px;margin:0 0 16px}
.sd-card h3{margin:0 0 8px;font-size:20px;line-height:1.5}
.sd-card .rank{display:inline-block;font-size:14px;color:var(--sub);margin-bottom:4px}
.sd-card p{margin:8px 0}
.sd-card .why b,.sd-card .step b{display:block;font-size:14px;color:var(--slate)}
.sd-go{display:block;text-align:center;font-weight:700;font-size:17px;min-height:52px;line-height:1.4;padding:13px 16px;margin:12px 0 6px;background:var(--ink);color:var(--paper)!important;border-radius:999px;text-decoration:none}
.sd-go:hover,.sd-go:focus-visible{background:var(--slate)}
.sd-go small{display:block;font-weight:400;font-size:13px;opacity:.9}
.sd-card .more{font-size:15px;margin:6px 0 0}
.sd-card .note{font-size:15px;color:var(--sub)}
.sd-common{border-top:1px solid var(--rule);padding-top:12px;font-size:16px}
.sd-common ul{margin:6px 0 0;padding-left:1.2em}
'''
JS = r'''<script>
(function(){
var DATA=__DATA__;
var box=document.getElementById('sd');if(!box)return;
var ans=[],cur=0;
function el(t,c,x){var e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e}
function link(h,x,c){var a=el('a',c,x);a.href=h;return a}
function focusTop(){if(document.activeElement&&document.activeElement.blur)document.activeElement.blur();var h=box.querySelector('h2,.sd-q');if(h){h.setAttribute('tabindex','-1');h.focus({preventScroll:true})}box.scrollIntoView({block:'start'})}
function start(){box.innerHTML='';var p=el('p','sd-q','10の質問に、いちばん近いものを押して答えてください。1分ほどで終わります。');box.appendChild(p);
 var b=el('button','sd-start','診断をはじめる');b.type='button';b.onclick=function(){ans=[];cur=0;ask()};box.appendChild(b);
 box.appendChild(el('p','sd-safe','答えはこのページの中だけで使います。どこにも送らず、保存もしません。数えるのは、どの方向が出たかと、結果のリンクが押された数だけです（アクセス解析）。'))}
function ask(){var q=DATA.q[cur];box.innerHTML='';
 var bar=el('div','sd-bar');var i=el('i');i.style.width=(cur/DATA.q.length*100)+'%';bar.appendChild(i);box.appendChild(bar);
 box.appendChild(el('p','sd-count','質問 '+(cur+1)+' / '+DATA.q.length));
 box.appendChild(el('p','sd-q',q.t));
 var g=el('div','sd-opts');q.o.forEach(function(o,k){var b=el('button','sd-opt',o.l);b.type='button';b.onclick=function(){ans[cur]=k;cur++;if(cur<DATA.q.length)ask();else show()};g.appendChild(b)});box.appendChild(g);
 if(cur>0){var bk=el('button','sd-back','ひとつ前にもどる');bk.type='button';bk.onclick=function(){cur--;ask()};box.appendChild(bk)}
 focusTop()}
function show(){var sc={},why={};DATA.d.forEach(function(d){sc[d.id]=0;why[d.id]=[]});
 ans.forEach(function(k,qi){var o=DATA.q[qi].o[k];for(var id in o.p){sc[id]+=o.p[id];if(o.p[id]>0&&o.w&&why[id].indexOf(o.w)<0)why[id].push(o.w)}});
 var order=DATA.d.map(function(d,i){return [d,i]}).sort(function(a,b){return sc[b[0].id]-sc[a[0].id]||a[1]-b[1]}).map(function(x){return x[0]});
 var top=order.filter(function(d){return sc[d.id]>0}).slice(0,3);if(top.length<2)top=order.slice(0,2);
 if(window.gtag)gtag('event','shindan_result',{direction:top[0].id});
 box.innerHTML='';var r=el('div','sd-res');
 r.appendChild(el('h2',null,'あなたに向いていそうな方向'));
 r.appendChild(el('p','sd-warn','これは目安です。向いているかどうかも、収入も約束するものではありません。気になったものを、小さく試して確かめてください。'));
 top.forEach(function(d,n){var c=el('div','sd-card');c.appendChild(el('span','rank',(n+1)+'つ目'));c.appendChild(el('h3',null,d.name));
  var w=el('p','why');w.appendChild(el('b',null,'向いていそうな理由'));var t=d.fit;if(why[d.id].length)t='あなたの答え（'+why[d.id].slice(0,3).join('、')+'）から選びました。'+t;w.appendChild(document.createTextNode(t));c.appendChild(w);
  var a=link(d.page,'このページが向いています','sd-go');a.addEventListener('click',function(){if(window.gtag)gtag('event','shindan_go',{direction:d.id})});a.appendChild(el('small',null,d.label));c.appendChild(a);
  var s=el('p','step');s.appendChild(el('b',null,'最初の小さな一歩'));s.appendChild(document.createTextNode(d.step));c.appendChild(s);
  if(d.note)c.appendChild(el('p','note',d.note));
  if(d.more&&d.more.length){var m=el('p','more');m.appendChild(document.createTextNode('あわせて：'));d.more.forEach(function(x,j){if(j)m.appendChild(document.createTextNode('、'));m.appendChild(link(x[0],x[1]))});c.appendChild(m)}
  r.appendChild(c)});
 var cm=el('div','sd-common');cm.appendChild(el('b',null,'どれを選んでも、始める前に'));var ul=el('ul');
 [['annai.html#start','会社のルール・税金・働く時間を確かめる'],['zeikin.html','副業の税金のしくみ'],['kiki.html','「必ずもうかる」話に注意する']].forEach(function(x){var li=el('li');li.appendChild(link(x[0],x[1]));ul.appendChild(li)});cm.appendChild(ul);r.appendChild(cm);
 var again=el('button','sd-back','もう一度やる');again.type='button';again.onclick=function(){ans=[];cur=0;ask()};r.appendChild(again);
 box.appendChild(r);focusTop()}
start();
})();
</script>'''.replace('__DATA__', DATA)

page = f'''<!DOCTYPE html>
<html lang="ja">
<head>
{GA}<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>向いている副業の診断（無料・10問）｜はじめて副業ナビ</title>
<meta name="description" content="10の質問にタップで答えると、向いていそうな副業の方向が2〜3つと、くわしいページ、最初の小さな一歩がわかります。無料・登録なし。答えは送らず保存もしません。収入を約束するものではありません。">
<meta name="robots" content="index,follow">
<link rel="canonical" href="https://hatyu21-png.github.io/shindan.html">
<meta property="og:type" content="article">
<meta property="og:locale" content="ja_JP">
<meta property="og:site_name" content="はじめて副業ナビ">
<meta property="og:title" content="向いている副業の診断（無料・10問）">
<meta property="og:url" content="https://hatyu21-png.github.io/shindan.html">
<meta property="og:description" content="10問に答えると、向いていそうな副業の方向と最初の一歩がわかります。答えは送りません。">
<meta name="theme-color" content="#ffffff">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=M+PLUS+Rounded+1c:wght@400;500;700;800;900&family=Kaisei+Decol:wght@700&family=BIZ+UDPGothic:wght@400;700&family=Noto+Sans+JP:wght@400;500;700&display=swap" rel="stylesheet">
<style>{style}{CSS}</style>
<script type="application/ld+json">{LD}</script>
</head>
<body>
{sprite}
<header class="band"><div class="wrap">
<a class="tab" href="./" style="text-decoration:none">はじめて副業ナビ</a>
<div class="title-row">{ART}<h1>向いている副業の診断</h1></div>
<p class="lede">10の質問にタップで答えると、向いていそうな副業の方向と、最初の小さな一歩がわかります。無料で、登録もいりません。</p>
<p class="meta">{CHECKED}作成 ・ 答えは送らず、保存もしません（数えるのは、どの方向が出たかと結果のリンクが押された数だけ）</p>
</div></header>
<nav aria-label="ページ内の目次"><div class="in"><a href="./">トップへ</a><a href="#list">方向の一覧</a><a href="#about">この診断について</a></div></nav>
<main>
<section class="band" id="shindan"><div class="wrap"><div class="sd" id="sd" aria-live="polite">
<noscript><p>この診断はブラウザの JavaScript で動きます。動かないときは、下の「方向の一覧」から選べます。</p></noscript>
</div></div></section>
<section class="band sec" id="list"><div class="wrap"><h2>方向の一覧（7つ）</h2>
<p class="point">診断で出てくる方向と、くわしいページです。どれも収入の約束ではありません。</p>
<ul>{LIST}</ul></div></section>
<section class="band sec" id="about"><div class="wrap"><h2>この診断について</h2>
<p class="point">好きなことや苦手なことから、このサイトで紹介している方向に近いものを選ぶ、かんたんな目安です。</p>
<ul>
<li>答えは、このページの中だけで点数にします。どこにも送らず、保存もせず、アドレスにも残しません。ページを閉じると消えます。</li>
<li>このサイト全体の閲覧数は数えています（くわしくは<a href="annai.html#about">このサイトについて</a>）。診断の答えそのものは送りません。数えるのは、どの方向が出たかと、結果のリンクが押された数だけです（アクセス解析）。</li>
<li>結果のボタンは、このサイトの中のページにだけつながります。外のサービスや商品はすすめません。</li>
<li>向いているかどうかも、収入も約束しません。数字は出していません。</li>
<li>質問：<ol>{QLIST}</ol></li>
</ul></div></section>
{FAQ_HTML}
</main>
<footer class="band"><div class="wrap"><p class="meta" style="margin:0"><a href="./">はじめて副業ナビ</a> ・ {CHECKED}更新</p></div></footer>
{JS}
</body>
</html>
'''
open(os.path.join(site, 'shindan.html'), 'w', encoding='utf-8').write(page)
print('built shindan.html')
import runpy as _rp
_rp.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'simple.py'))['apply'](os.path.join(site, 'shindan.html'))
