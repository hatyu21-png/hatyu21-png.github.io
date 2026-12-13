# はじめて副業ナビ：作業メモ（Claude Code 向け）

このリポジトリだけで、サイトの作り直し・毎日の更新・公開ができるようにしてあります。
このファイルは公開リポジトリにあり、サイトの URL からも読めます。秘密の情報や個人情報は書かないでください。

## サイト

- 公開先: https://hatyu21-png.github.io/ （GitHub Pages のユーザーサイト。`main` ブランチの直下をそのまま配信）
- サーバー側のビルドはありません。HTML をそのまま置いているだけです。
- 目的: まじめにコツコツやりたい人が、だまされずに一歩ずつ副業を進めるための場所。副業をしたい人と、合うサイトや公的な相談先をつなぐ。
- 言語: 日本語。読み手はふつうの人。やさしい言葉で、一文を短く。

## ファイル

| ファイル | 中身 | 作り方 |
|---|---|---|
| `index.html` | トップ。ドット絵の木だけ（入口の地図）。ほかの節は置かない | **手で直す静的ファイル**（生成スクリプトなし） |
| `annai.html` | はじめての副業ガイド。もとトップにあった節（今月の数字、始める前に、詐欺の手口、相談先、このサイトについて、FAQ、出典など） | **手で直す静的ファイル** |
| `komarigoto.html` | 毎日の困り事レポート | `data/build.py` が `data/reports.json` から作る |
| `shikaku.html` | 資格・タイプ別 副業サイトの選び方 | `data/build_sites.py` が `data/sites.json` から作る |
| `kiki.html` | お金と詐欺の危機管理 | `data/build_kiki.py` が `data/alerts.json` から作る |
| `horidashi.html` | 掘り出しサイト（信頼できるページ集） | `data/build_horidashi.py` が `data/picks.json` から作る |
| `nagare.html` | 稼げる話のお金の流れ | `data/build_nagare.py`（数字はスクリプトの中） |
| `ideas.html` | 「こんなアプリが欲しい」アイデア帳 | `data/build_ideas.py`（声と出典はスクリプトの中。投稿の文章はまねせず、投稿した人の名前は載せない） |
| `kangae.html` | 運営者の考え（運営者の意見と体験。事実とは分けて、ひとりの意見だと書く） | `data/build_kangae.py`（中身はスクリプトの中） |
| `katayori.html` | 情報のかたより（お金の情報と画面の作りのかたよりを、出典つきのCSSグラフで。運営者の考えは別の箱） | `data/build_katayori.py`（数字と出典はスクリプトの中） |
| `mawaru.html` | お金と世の中が回るしくみ（家計・会社・銀行・国、税、社会保険、金利、物価を理由と公的な出典つきで。図はインラインSVG） | `data/build_mawaru.py`（中身はスクリプトの中） |
| `yokkyu.html` | 人の欲求のまとめ（欲求ごとに出典と「商売のヒント」。運営者の考えはページ内の別の箱。ideas.html の「作る前に」からリンク） | `data/build_yokkyu.py`（中身はスクリプトの中） |
| `zeikin.html` | 副業の税金のしくみと、メリット・デメリット（確定申告と住民税、雑所得と事業所得、経費、インボイス、社会保険、よく出回っている話と実際。すべて出典と年つき。運営者の考えは kangae.html へのリンクだけ） | `data/build_zeikin.py`（中身はスクリプトの中） |
| `sekai.html` | 世界のいま（日本で報道が少ない紛争、世界とアメリカ・ヨーロッパの市場、国ごとの文化と国民性、訪日客、副業のヒント。紛争は「時点」を目立たせる。国民性は調査の傾向として、一人ひとりはちがうと書く。投資の助言なし） | `data/build_sekai.py`（中身はスクリプトの中。mawaru.html の「守る目で見ると」からリンク） |
| `shigarami.html` | 人間関係のしがらみの心理学（返報性、同調、多元的無知、世間と空気、仲間はずれ、サンクコスト、人の目、職場の数字、相互尊重の伝え方、相談先。すべて出典と年つき。運営者の考えは kangae.html へのリンクだけ。yokkyu.html#tsunagari からリンク） | `data/build_shigarami.py`（中身はスクリプトの中） |
| `shinri.html` | 売れる仕組みと心理（人の心理を使って売上を上げる35の仕組みを6分野で：心のくせ、ゲーム、買い物・値段、サブスク、お金・投資、広告・SNS。すべて出典つき。「身近な例」は一般的な例で特定の会社や商品ではない。気づくための合図（このページの考えと明記）、売る側として越えてはいけない線、188。katayori.html の「あわせて読みたい」からリンク。調べたメモは共有フォルダの shinri-shikumi） | `data/build_shinri.py`（中身はスクリプトの中） |
| `seikou.html` | 成功した人と、うまくいかなかった人（国内外の有名な成功者の歩みとつまずきを、本人の言葉・会社の記録・大きな報道から。うまくいかなかった人は名前を出さず、公的な調査の数字と公的機関の匿名の相談例だけ。分かれ目は出典つきの図、このサイトの読み取りは別の箱。yokkyu.html#nekko と kangae.html の16からリンク。有名な成功者の名前は、このページでは例外として出してよい（2026-12-13 運営者の依頼）） | `data/build_seikou.py`（中身はスクリプトの中） |
| `pet.html` | ペットは家族（飼い主の気持ちと困りごと、飼えない理由、高齢のペット、災害、ペットロス、市場、マイクロチップ、アメリカ。すべて出典と年つき。商売のヒントは困りごとの分野だけで約束ではない。獣医の助言はしない。運営者の考えは kangae.html の9へリンク） | `data/build_pet.py` |
| `shindan.html` | 向いている副業の診断（10問をタップ、方向7つから2〜3つ。結果ごとに理由、このサイトのページへのボタン、最初の一歩。答えは送らず保存せず、アドレスにも残さない。収入の約束や数字なし、外のサービス・商品へのリンクなし。トップの木の上の黄色いボタン `.sd-entry` が入口） | `data/build_shindan.py`（質問と点数と方向はスクリプトの中） |
| `data/simple.py` | 全ページ共通の「シンプルな見せ方」の後処理 | 各ビルドスクリプトが最後に自動で呼ぶ |
| `llms.txt` | AI 向けのサイト要約 | 手で直す |
| `sitemap.xml`, `robots.txt` | 検索エンジン向け | 手で直す（ページを足したら sitemap に追加） |

各ビルドスクリプトは、`index.html` から `<style>` とアイコン（SVG スプライト）を写して使います。見た目の CSS を変えるときは `index.html` を直してから、全ページを作り直します。

## 作り直す

リポジトリの直下で:

```bash
python3 -I data/build.py .
python3 -I data/build_sites.py .
python3 -I data/build_kiki.py .
python3 -I data/build_horidashi.py .
python3 -I data/build_nagare.py .
python3 -I data/build_ideas.py .
python3 -I data/build_kangae.py .
python3 -I data/build_katayori.py .
python3 -I data/build_mawaru.py .
python3 -I data/build_yokkyu.py .
python3 -I data/build_zeikin.py .
python3 -I data/build_sekai.py .
python3 -I data/build_shigarami.py .
python3 -I data/build_shindan.py .
python3 -I data/build_pet.py .
python3 -I data/build_seikou.py .
python3 -I data/build_shinri.py .
```

- Python 3 の標準ライブラリだけで動きます。
- `AD_PREVIEW=1` をつけると、空の広告枠を見本として表示します（確認用。公開版ではつけない）。
- `data/simple.py` は何度実行しても同じ結果になります（`<!-- simple -->` の印で判定）。

## 毎日の困り事レポート

1. 副業と AI まわりの困り事を、出典つきで集める（公的機関、ニュース、調査など）。
2. `data/reports.json` の `reports` の先頭に 1 日分を足す:
   `{"date": "YYYY-MM-DD", "summary": ["…"], "items": [{"cat": "<categories の id>", "text": "…", "who": "出典名", "date": "YYYY-MM-DD", "url": "https://…"}], "stats": [任意]}`
   分類（`categories`）は決まった一覧から選ぶ。
3. `python3 -I data/build.py .` を実行し、`komarigoto.html` を確かめる。
4. 持ち主の確認をもらってから公開する（下の「公開」）。

国や公的機関の新しい注意喚起を見つけたら、`data/alerts.json` に足す候補として持ち主に伝える。信頼できるページは `data/picks.json` の候補として伝え、確認後に載せる。

## 公開

- `main` に push すると、1 分ほどで公開サイトに出ます。**push は公開と同じなので、必ず持ち主の「反映して」をもらってから。**
- 公開後は各ページを開いて、新しい中身が出ているか確かめる。
- コミットの作者は `hatyu21-png <281801640+hatyu21-png@users.noreply.github.com>`。

## 決めたこと（守ること）

**見た目**
- シンプルが一番。色と飾りは少なく、余白をとる。
- 背景は白で明るく。スマホがダークモードでも明るい色のまま（`index.html` の `/* BRIGHT */` ブロック、`color-scheme:light`）。
- 文字は読みやすさを優先（2026-12-12「文字が見にくい」→「全部」）。本文・見出し h2/h3・木の入口は BIZ UDPゴシック、灰色の字は濃いめ、出典や日付は15px（`index.html` の `/* READ: */` ブロック）。ページ名 h1 だけ夢のある字（Kaisei Decol 700）で紺色のまま。グラデーションは「まだ」と言われた。
- ページ名の横に小さな絵（2026-12-12「見本を作って」）。字の後ろに絵は敷かない。絵は `data/simple.py` の `TITLE_ART`（ページごとの手描きSVG、サイトの色の変数を使う）。借りた画像は使わない。
- トップは木の絵だけ（2026-12-13「ホーム画面木だけにしてシンプルに」）。地面の下に yokkyu.html と seikou.html の入口（2026-12-13「入口つけて」「そっちもつけて」）。木はドット絵（`/* PIXEL: */`、1マス15px）。枝・根・幹と木の実の 10 か所を押すとそのページへ。「始める前に」「サイトについて」「相談先」は `annai.html` の節へ。押しやすい大きさのボタンにする。
- 各ページ・各節は、見出しと一行の要点だけを先に見せる。数字、出典、長い一覧は `<details>`（「くわしく見る」）の中へ。
- たたんだ中身も HTML に残す（検索エンジンや AI が読めるように）。

**中身**
- 数字には必ず出典と日付をつける。出典のない数字は載せない。日本の公的な数字がないときは「ない」と書く。
- 「必ず稼げる」とは書かない。収入の約束をしない。
- 投資の助言や、特定の金融商品のおすすめはしない。
- 個人名や特定のチャンネル名は出さない。
- 名前や連絡先など、個人を特定する情報は集めない（会員登録や問い合わせフォームは作らない）。

**広告**
- 広告枠は `<aside class="ad">…<!-- AD:名前 --></aside>`。中身が空のあいだは表示されない。
- 広告には「広告」または「PR」と表示する。FX や投資をすすめる広告は載せない。
- `kiki.html`、`horidashi.html`、`nagare.html` には広告を入れない。お金をもらって掲載することもしない。
- 広告サービスやアフィリエイトの登録は持ち主がする。

**AI に見つけてもらう工夫**
- 各ページに JSON-LD（WebSite、WebPage、FAQPage など）。よくある質問はページの FAQ と JSON-LD の両方に入れる。
- `llms.txt` にサイトの要約と各ページの説明。ページを足したら更新する。

**計測**
- Google アナリティクス 4、測定 ID `G-RQ995YD4LJ`。全ページの `<head>` の最初にタグがあり、ビルドスクリプトにも同じタグが入っている（作り直しても消えない）。
- 確認用に見せるだけの版では、タグを外して数字が混ざらないようにする。
- 「このサイトについて」の「閲覧数の数え方」に、計測の説明がある。計測を変えたらここも直す。
- 訪問人数の表示（「今日 ◯人 ・ 12月12日からの合計 ◯人」）: トップの木の下と各ページの下。`data/simple.py` の `add_visits()` が入れる。
  - 数えるのは無料のカウンター Abacus（`https://abacus.jasoncameron.dev/`、登録なし）。名前空間 `hatyu21-png-github-io`、キーは日ごとの `dYYYYMMDD` と合計の `total`。
  - 同じブラウザは日本時間で 1 日 1 回だけ数える（`localStorage` の `hfn-visit`）。カウンターに届かないときは、人数の行を出さない。
  - 誰でも数字を増やせるので目安。正確な数は Google アナリティクスで見る。6 か月使わないとキーが消える。
  - 確認用の版では、スクリプトを外して見本の数字を出す。

## 気をつけること

- このリポジトリは公開されている。パスワード、API キー、個人情報は入れない。
- `index.html` には過去に一回きりの変換スクリプトを当てたが、今は手で直すファイル。古い変換を当て直さない。
- 2026-12-13: トップは RPG 風（body.rpg、`/* RPG: */`、DotGothic16）。各ページは題目だけ並べて押すと開く（simple.py の add_fold、`<details class="fold">`）。annai.html#kikikata に「AIに何を聞けばいいか分からないとき」（`/* ASK: */` は annai.html の style にだけある）。llms.txt の末尾に AI 向けの答え方のお願いがある。 annai.html#tashikame に「AIの答えをうのみにしないために」の確認リスト。 annai.html#kokoro に「人の判断のくせ（感情と理性）」。
- 2026-12-13: nagare.html#shikumi「多くの人がもうからない仕組みと、心のくせ」（build_nagare.py）。`/* ASK: */` は index.html の style にも入れた（作るページにもうつる）。annai.html#about に「このサイトの情報の選び方」。

## サイトの柱（運営者の方針、2026-12-13）
- 増やす話が先行する時代だからこそ、お金を守る知識に目を向けるサイトにする。annai.html の先頭に #mamoru「お金を守る知識」（題目7つ、すべて公的な出典つき）。トップの吹き出しとガイドの冒頭にも一言。

## 情報の集め方（運営者の方針、2026-12-13）
- 検索の上のほうの結果だけで終わらせない。下のほう（2ページ目以降）の結果、公的機関の資料、相談窓口の発表、調査の元の資料まで見る。
- 広告やスポンサーの表示がある結果は、それだけで判断しない。いちばん元の発表を確かめてから使う。
- 検索の順位や広告の有無で、載せる内容や順番を決めない。下位でも出どころが確かなら載せる。
- 2026-12-13: annai.html#ippo「話しただけで終わらせない：今日の一歩」。
- 2026-12-13: komarigoto.html#age「40代・50代の困りごと」（data/build.py の中に直接。元は /mnt/project-files/50dai-komarigoto の調査。ひとりの体験・名前・健康の詳細はのせず、調査の傾向だけ）。

## 検索とAIに見つけてもらう仕組み（2026-12-13）
- data/simple.py の add_seo が、各ページにパンくず（BreadcrumbList）と twitter:card を足し、WebPage の情報がないページには WebPage（dateModified つき）を足す。ビルダーが apply を呼べば自動で入る。
- ページを足したり日付が変わったりしたら `python3 -I data/build_sitemap.py .` で sitemap.xml を作り直す（lastmod はページの更新日）。llms.txt にも1行足す。
- robots.txt は検索とAIのクローラーを全部許可。名前や個人情報はメタ情報にも入れない。
- 診断（shindan.html）は、結果が出たとき shindan_result、ページへのリンクを押したとき shindan_go を GA に送る。送るのは方向のID（例 oshieru）だけで、答えは送らない。
- ichiran.html（ページの一覧）は data/build_ichiran.py で作る。ページを足したら作り直す。トップの木の一番下「ほかのページ」から入る。
- privacy.html（プライバシーについて）と menseki.html（注意書き・免責）は data/build_policy.py で作る。全ページのフッターにリンクを置くのは data/simple.py の add_policy_links。使う仕組み（アクセス解析や広告）を変えたら privacy.html も書き直す。運営者の名前や連絡先は載せない。
