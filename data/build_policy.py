"""Build privacy.html (プライバシーについて) and menseki.html (注意書き・免責).
Uses kangae.html as the look template. No personal name or contact of the operator.
Run: python3 -I data/build_policy.py ."""
import os, re, sys, runpy
site = sys.argv[1] if len(sys.argv) > 1 else '.'
here = os.path.dirname(os.path.abspath(__file__))
TODAY = '2026年12月16日'
BASE = 'https://hatyu21-png.github.io/'
def ext(href, text):
    return f'<a href="{href}" target="_blank" rel="noopener">{text}</a>'
GOOGLE_PARTNER = ext('https://policies.google.com/technologies/partner-sites?hl=ja', 'Googleのサービスを使うサイトやアプリから収集した情報のGoogleによる使用')
GOOGLE_COOKIES = ext('https://policies.google.com/technologies/cookies?hl=ja', 'GoogleのCookieの説明')
GA_OPTOUT = ext('https://tools.google.com/dlpage/gaoptout?hl=ja', 'Googleアナリティクス オプトアウト アドオン')
PAGES = {
 'privacy.html': ('プライバシーについて',
  'はじめて福業ナビが集める情報と、Googleアナリティクス（Cookie）の使い方、止め方をまとめたページです。',
  'このサイトが集める情報と、アクセス解析の使い方、止め方です。',
  [('ひとことで', '<p>会員登録や問い合わせフォームはなく、名前や連絡先など、あなたを特定する情報は集めません。どのページがよく読まれているかを知るために、アクセス解析（Googleアナリティクス）と閲覧数のカウンターを使っています。</p>'),
   ('Googleアナリティクス（アクセス解析）', '<p>ページの閲覧数や、どのページがよく読まれているかを知り、サイトを良くするために、Googleアナリティクスを使っています。Googleアナリティクスは、Cookie（ブラウザに保存される小さな記録）を使います。</p>'
     '<p>このサイトを開くと、見たページのアドレスや、通信元のIPアドレスなどがGoogleに届きます。このサイトが、それをもとに個人を特定することはありません。Googleがこの情報をどう使うかは、Googleの「' + GOOGLE_PARTNER + '」に書かれています。</p>'
     '<p>「向いている副業の診断」では、どの方向が結果に出たかと、結果のリンクが押されたかの数だけを数えます。答えそのものは送らず、保存もしません。</p>'),
   ('閲覧数のカウンター', '<p>ページの下に出す「今日」と「合計」の人数は、無料のカウンター（Abacus）で数えています。同じブラウザは1日1回だけ数えます。送るのは「ページが開かれた」ことだけで、名前やメールアドレスは送りません。ただし、どのWebサービスとも同じく、通信元のIPアドレスは相手のサーバーに届きます。</p>'),
   ('アクセス解析を止めたいとき', '<ul><li>Googleが用意している「' + GA_OPTOUT + '」をブラウザに入れると、Googleアナリティクスに情報が送られなくなります。</li><li>ブラウザの設定でCookieを止めたり消したりすることもできます。くわしくは' + GOOGLE_COOKIES + 'にあります。</li><li>止めても、このサイトはそのまま読めます。</li></ul>'),
   ('広告について', '<p><a href="osusume.html">「福業のおすすめ（PR）」</a>のページには、紹介リンク（アフィリエイト）をのせます。紹介リンクには「PR」と表示します。リンク先で買い物や申し込みをすると、このサイトに紹介料が入ることがあります。そのとき、紹介を記録するために、リンク先の会社などがCookieを使うことがあります。くわしくは、それぞれのリンク先の説明を見てください。このサイトが、あなたの名前や連絡先を受け取ることはありません。</p><p>ほかに広告をのせるときも、「広告」または「PR」と表示し、このページを書き直します。レバレッジ取引や投資をすすめる広告は載せません。</p>'),
   ('このページの変更', f'<p>このページは、使う仕組みが変わったときに書き直します。最終更新は{TODAY}です。サイトの考え方は<a href="annai.html#about">「このサイトについて」</a>、注意書きは<a href="menseki.html">「注意書き（免責）」</a>にあります。</p>')]),
 'menseki.html': ('注意書き（免責）',
  'はじめて福業ナビの情報の使い方についての注意書きです。情報は参考で、判断はご自身で。収入の約束や、税金・法律・医療・投資の助言ではありません。',
  '情報は参考にとどめて、最後はご自身で判断してください。',
  [('ひとことで', '<p>このサイトの情報は、判断の参考にしてもらうためのものです。副業や、お金の使い方を決めるのは、あなた自身です。</p>'),
   ('収入は約束しません', '<p>「必ず稼げる」「このとおりにすれば稼げる」とは書きません。副業の収入は人によって大きく違い、お金が減ることもあります。「向いている副業の診断」の結果も目安で、向いているかどうかや収入を約束するものではありません。</p>'),
   ('専門家の助言ではありません', '<p>このサイトの内容は、税金、法律、医療、投資についての助言ではありません。自分の場合どうなるかは、税務署や税理士、弁護士、医師や薬剤師など、それぞれの専門家や公的な窓口で確かめてください。相談できる公的な窓口は<a href="annai.html#connect">「相談先」</a>にまとめています。</p>'
     '<p>投資や、お金を増やすことをうたう商品はすすめません。<a href="osusume.html">「福業のおすすめ（PR）」</a>のページでは、運営者が選んだ物を、紹介リンクつきでのせます。紹介料が入ることがありますが、紹介料の高さで、のせる物や順番は決めていません。</p>'),
   ('情報は確かめた日のものです', '<p>数字や制度には出典と日付をつけていますが、あとで変わることがあります。大事なことを決める前に、出典の最新のページで確かめてください。まちがいに気づいたときは、分かりしだい直します。</p>'),
   ('意見と事実は分けています', '<p><a href="kangae.html">「運営者の考え」</a>などに書いている意見は、ひとりの考えで、確かめた事実ではありません。事実は、出典つきで別の箱に分けて書いています。</p>'),
   ('ほかのサイトへのリンク', '<p>このサイトからリンクしているほかのサイトの内容は、それぞれのサイトが責任を持つものです。リンク先で申し込みや支払いをするときは、その会社や機関の説明をよく読んでください。</p>'),
   ('損や不利益について', f'<p>このサイトの情報を使ったことで起きた損や不利益について、運営者は責任を負えません。最終更新は{TODAY}です。集める情報については<a href="privacy.html">「プライバシーについて」</a>にあります。</p>')]),
}
tpl = open(os.path.join(site, 'kangae.html'), encoding='utf-8').read()
apply = runpy.run_path(os.path.join(here, 'simple.py'))['apply']
for name, (title, desc, lede, secs) in PAGES.items():
    head = tpl[:tpl.index('</head>')]
    head = re.sub(r'<script type="application/ld\+json"[\s\S]*?</script>\n?', '', head)
    head = re.sub(r'<title>[\s\S]*?</title>', f'<title>{title}｜はじめて福業ナビ</title>', head)
    head = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{desc}">', head)
    head = re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{BASE}{name}">', head)
    head = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{title}">', head)
    head = re.sub(r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{BASE}{name}">', head)
    head = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{desc}">', head)
    head = head.replace('<meta property="og:type" content="article">', '<meta property="og:type" content="website">')
    body_start = tpl[tpl.index('</head>'):tpl.index('<header class="band">')]
    header = (f'<header class="band"><div class="wrap">\n<a class="tab" href="./" style="text-decoration:none">はじめて福業ナビ</a>\n'
              f'<h1>{title}</h1>\n<p class="lede">{lede}</p>\n<p class="meta">最終更新 {TODAY}</p>\n</div></header>\n')
    body = ''.join(f'<section class="band sec" id="s{i+1}"><div class="wrap">\n<h2>{h}</h2>\n{c}\n</div></section>\n' for i, (h, c) in enumerate(secs))
    main = f'<main>\n{body}</main>'
    tail = tpl[tpl.index('</main>') + len('</main>'):]
    tail = re.sub(r'\d{4}年\d{1,2}月\d{1,2}日更新', f'{TODAY}更新', tail, count=1)
    path = os.path.join(site, name)
    open(path, 'w', encoding='utf-8').write(head + body_start + header + main + tail)
    apply(path)
    print(name)
