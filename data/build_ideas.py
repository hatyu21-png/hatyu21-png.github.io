#!/usr/bin/env python3
"""Build ideas.html (「こんなアプリが欲しい」アイデア帳). Wishes checked 2026-12-12; each card links its source.
Usage: python3 -I data/build_ideas.py SITE_DIR
Summaries are written in this site's own words. Never copy a post's wording or images, and never name the people who posted.
No ads or affiliate links on this page. No earnings promises.
"""
import sys, re, os, json, html
site = sys.argv[1]
idx = open(os.path.join(site, 'index.html'), encoding='utf-8').read()
style = re.search(r'<style>([\s\S]*?)</style>', idx).group(1)
sprite = re.search(r'<svg width="0" height="0"[\s\S]*?</svg>', idx).group(0)
CHECKED = '2026年12月12日'
def a(u, t): return f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'
CW = 'クラウドワークス「こんなサービスあったらいいな」アイデア募集への提案'
HN25 = ('https://hn.svelte.dev/item/45500937', 'Hacker News「Ask HN: What do you wish existed?（2025年10月）」', '2025年10月のスレッド')
HNIDEA = ('https://hn.svelte.dev/item/43115988', 'Hacker News「Ask HN: What\'s your app idea that you don\'t have the time or motivation to build」', '投稿日の表示なし')
HNWEEK = ('https://hn.svelte.dev/item/48606533', 'Hacker News「Ask HN: What\'s a simple app you\'d build if you had a weekend?」', 'ページの表示は約5か月前')
PH = ('https://www.producthunt.com/p/general/if-ph-had-a-app-wish-list-apps-you-wish-someone-would-build-what-would-you-put-on-the-list', 'Product Hunt「If PH had a app wish list…」', 'ページの表示は約3年前')
AARP = ('https://community.aarp.org/t5/Computer-Questions-Tips/If-you-could-make-an-app-what-would-you-make-it-for/m-p/2331104', 'AARP コミュニティ「If you could make an app, what would you make it for?」', '投稿日の表示なし')
def cw(n, d): return (f'https://crowdworks.jp/public/proposal_products/{n}', CW, f'{d}の提案')
# (theme, [(wish, trouble, source)])
GROUPS = [
 ('暮らしとお金', 'yen', [
  ('近所のどの店が一番安いか、すぐ分かるアプリ', '店ごとの安い値段をメモしているのに、買い物に持っていくのを忘れてしまう。', cw(7021616, '2020年11月20日')),
  ('使えるクーポンを自分で探して出してくれるアプリ', 'クーポンを探す手間がかかり、見つからないと損をした気分になる。', cw(6999996, '2020年11月15日')),
  ('買い物かごの品物を読み取り、予算に近づいたら知らせるアプリ', '買い物の途中で、使った金額が分からなくなる。', AARP),
 ]),
 ('料理と家のこと', 'leaf', [
  ('残り物を写真に撮ると、作れる料理を教えてくれるアプリ', '家にある食材で何を作ればいいか、思いつかない。', cw(7035929, '2020年11月23日')),
  ('家にある食材と期限を覚えて、献立を出してくれるアプリ', '食材の在庫と期限を管理しきれない。', PH),
  ('植物の水やりを知らせて、育ち方を記録できるアプリ', '水やりを忘れたり、育ち方が分からなくなったりする。', PH),
 ]),
 ('仕事と勉強', 'clock', [
  ('30分ごとに休憩を入れて、目を休ませてくれるアプリ', '画面を長く見続けて、目が疲れる。', cw(7013050, '2020年11月18日')),
  ('大きな作業を小さな手順に分けて、かかる時間の目安をつけてくれるアプリ', '大きな作業は、どこから手をつければいいか分からない。', HNIDEA),
  ('用事を場所ごとにまとめ、次にやることを選んでくれるToDoアプリ', 'やることが多いと、何から片づけるか迷う。', HNIDEA),
  ('予定に「動かせる」と印をつけて、大事な予定を入れやすくするカレンダー', '大事な予定を入れたいのに、空きが見つからない。', PH),
  ('展示会のブースを地図にして、回る順番を決めてくれるアプリ', '見たいブースが多いと、会場を行ったり来たりしてしまう。', HNIDEA),
 ]),
 ('ネットと情報', 'search', [
  ('にせのレビューや迷惑な投稿を取り除いてくれるツール', 'どのレビューが本物か分からない。', HN25),
  ('古くなった記事に印をつけて、新しい情報を教えてくれる拡張機能', '古い記事のとおりにやって、うまくいかないことがある。', PH),
  ('会社のニュースと求人だけを、SNSの雑音なしで見られるアプリ', '仕事探しの情報が、ほかの投稿に埋もれてしまう。', HNIDEA),
 ]),
 ('人とのつながりと気持ち', 'chat', [
  ('近くに住む同じ趣味の人と、自然につながれるSNS', 'ハッシュタグで探したりメッセージを送ったりするのに手間がかかる。', cw(7009078, '2020年11月17日')),
  ('自転車で走りやすい道を、みんなで直せる地図', 'どの道が安全に走れるか、地図では分からない。', HN25),
  ('1日1回だけ前向きなことばが届く、ほかの機能のないアプリ', '気持ちを上げたいが、多機能なアプリはわずらわしい。', HNWEEK),
 ]),
]
ICONS = set(re.findall(r'<symbol id="i-([\w-]+)"', sprite))
def ic(n):
    n = n if n in ICONS else 'check'
    return f'<svg class="ic" aria-hidden="true"><use href="#i-{n}"/></svg>'
style += '''
/* IDEAS: wish cards */
.wishes{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px;margin-top:12px}
.wish{background:var(--paper);border:2px solid var(--panel);border-radius:20px;padding:14px 16px}
.wish b{display:block;font-size:18px;line-height:1.5}
.wish .why{margin:6px 0 0;color:var(--sub)}
.wish .src{margin:8px 0 0;font-size:15px;line-height:1.7}
.theme{margin:26px 0 0;display:flex;gap:10px;align-items:center;font-size:20px}
.theme:first-of-type{margin-top:8px}
@media(max-width:720px){.wishes{grid-template-columns:minmax(0,1fr)}}
'''
count = sum(len(w) for _, _, w in GROUPS)
cards = ''
for theme, icon, wishes in GROUPS:
    cards += f'<h3 class="theme">{ic(icon)}{theme}</h3>\n<div class="wishes">'
    for wish, why, (u, t, d) in wishes:
        cards += f'<div class="wish"><b>{html.escape(wish)}</b><p class="why">困っていること：{html.escape(why)}</p><p class="src">出典：{a(u, html.escape(t))}（{d}）</p></div>'
    cards += '</div>\n'
QA = [
 ('このページのアイデアは、自由に使ってアプリにしてもいいですか？',
  'ここに載せているのは、ネット上で公開されている「こんなアプリが欲しい」という声を、このサイトの言葉で短くまとめたものです。作るときは元の投稿の文章や画像を使わず、自分の言葉と形で作ってください。似たアプリがすでにないかも、先にApp StoreやGoogle Playで探してみてください。'),
 ('ここに載っているアプリを作れば、稼げますか？',
  'わかりません。ひとりの「欲しい」という声は、たくさんの人がお金を払って使うという証拠ではありません。作る前に、同じ困りごとを持つ人に話を聞いてみるのがおすすめです。'),
 ('どこから集めていますか？',
  'クラウドワークスで公開されたアイデア募集への提案、Hacker News、Product Hunt、AARPのコミュニティなど、だれでも読めるページから集めています。投稿した人の名前は載せていません。'),
]
ld = json.dumps([
 {"@context":"https://schema.org","@type":"WebPage","name":"「こんなアプリが欲しい」アイデア帳","url":"https://hatyu21-png.github.io/ideas.html","inLanguage":"ja","dateModified":"2026-12-12",
  "isPartOf":{"@type":"WebSite","name":"はじめて副業ナビ","url":"https://hatyu21-png.github.io/"},
  "description":"アプリを作れるけれどアイデアが浮かばない人のために、ネット上の「こんなアプリがあったらいいな」という声を、困りごとと出典つきで集めたページ。"},
 {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":t}} for q, t in QA]}
], ensure_ascii=False).replace('</', '<\\/')
faq = ''.join(f'<div class="item faq"><h3>{html.escape(q)}</h3><p>{html.escape(t)}</p></div>' for q, t in QA)
GA = re.search(r'<!-- Google tag \(gtag\.js\) -->[\s\S]*?</script>\s*<script>[\s\S]*?</script>\n', idx)
GA = GA.group(0) if GA else ''
page = f'''<!DOCTYPE html>
<html lang="ja">
<head>
{GA}<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>「こんなアプリが欲しい」アイデア帳｜はじめて副業ナビ</title>
<meta name="description" content="アプリを作れるけれどアイデアが浮かばない人へ。ネット上の「こんなアプリがあったらいいな」という声を{count}件、困りごとと出典つきで集めました。暮らしとお金、料理と家のこと、仕事と勉強、ネットと情報、人とのつながり。">
<meta name="robots" content="index,follow">
<link rel="canonical" href="https://hatyu21-png.github.io/ideas.html">
<meta property="og:type" content="article">
<meta property="og:locale" content="ja_JP">
<meta property="og:site_name" content="はじめて副業ナビ">
<meta property="og:title" content="「こんなアプリが欲しい」アイデア帳">
<meta property="og:url" content="https://hatyu21-png.github.io/ideas.html">
<meta name="theme-color" content="#ffffff">
<script type="application/ld+json">{ld}</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=M+PLUS+Rounded+1c:wght@400;500;700;800;900&family=Kaisei+Decol:wght@700&family=BIZ+UDPGothic:wght@400;700&family=Noto+Sans+JP:wght@400;500;700&display=swap" rel="stylesheet">
<style>{style}</style>
</head>
<body>
{sprite}
<header class="band"><div class="wrap">
<a class="tab" href="./" style="text-decoration:none">はじめて副業ナビ</a>
<h1>「こんなアプリが欲しい」アイデア帳</h1>
<p class="lede">アプリを作る技術はあるのに、何を作ればいいか思いつかない人のためのページです。ネット上で見つけた「こんなアプリがあったらいいな」という声を、困りごとと出典つきで{count}件集めました。内容はこのサイトの言葉で短くまとめていて、投稿した人の名前は載せていません。このページに広告や紹介リンクはありません。</p>
<p class="meta">最終確認 {CHECKED}</p>
</div></header>
<nav aria-label="ページ内の目次"><div class="in"><a href="./">トップへ</a><a href="#list">アイデアの一覧</a><a href="#before">作る前に</a><a href="#how">集め方</a><a href="#faq">よくある質問</a></div></nav>
<main>
<section class="band" id="list"><div class="wrap">
<h2>みんなの「こんなアプリが欲しい」</h2>
<p class="intro">分野ごとに並べています。それぞれ、欲しいものと、それで助かりそうな困りごとです。</p>
{cards}</div></section>
<section class="band sec" id="before"><div class="wrap">
<h2>作る前に確かめたい3つのこと</h2>
<ol class="ck">
<li><span class="n">1</span><div><b>似たアプリがもうないか</b>App StoreやGoogle Playで、困りごとのことばで探してみます。あっても、使いにくい所を直す形で作れることがあります。</div></li>
<li><span class="n">2</span><div><b>同じ困りごとの人が、ほかにもいるか</b>ここにあるのは、ひとりひとりの声です。たくさんの人が使うとは限りません。</div></li>
<li><span class="n">3</span><div><b>元の投稿をまねしないこと</b>文章や画像は使わず、自分の言葉と形で作ります。</div></li>
</ol>
<p class="src">この3つは、このサイトが考えた目安です。作れば稼げる、というものではありません。</p>
<p>みんなが持っている欲求と、それがどんな困りごとにつながるかは、<a href="yokkyu.html">「人の欲求のまとめ」</a>に出典つきで集めています。</p>
</div></section>
<section class="band sec" id="how"><div class="wrap">
<h2>このページの集め方</h2>
<p>だれでも読める募集ページや掲示板から、「こんなアプリがあったらいいな」という声を選んでいます。困っていることは、元の投稿に書かれた理由がある場合はそれを、ない場合はこのサイトの見立てを短く書いています。日付は元のページの表示どおりで、日付が表示されていないものはそう書いています。どのページも{CHECKED}に確かめました。</p>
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
open(os.path.join(site, 'ideas.html'), 'w', encoding='utf-8').write(page)
print('built ideas.html', count)
import runpy as _rp
_rp.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'simple.py'))['apply'](os.path.join(site, 'ideas.html'))
