#!/usr/bin/env python3
"""Make a built page simple to look at: one-line point per page and section, details folded behind 「くわしく見る」.
All text stays in the HTML (inside <details>), so search engines and AI can still read it.
Usage: python3 -I data/simple.py SITE_DIR [page.html ...]   (builders call apply() themselves)
"""
import os, re, sys
LEDE = {
 'index.html': 'まじめにコツコツやりたい人が、だまされずに一歩ずつ進むための場所です。',
 'komarigoto.html': '副業とAIまわりの困り事を毎日集めて、分析しています。',
 'shikaku.html': '資格や得意なことから、向いている副業サイトを選べます。',
 'kiki.html': '「必ずもうかる」という話の多くは、お金をだまし取る入口です。',
 'horidashi.html': '検索の上に出にくい、信頼できるページを紹介します。',
 'nagare.html': '「稼げる」と発信する人は、読む人がもうからなくても報酬を得られることがあります。',
 'ideas.html': 'アプリを作れるけれど、何を作るか思いつかない人のためのアイデア帳です。',
}
OUTER_TITLE = {('index.html', 'now'): '今月の数字'}
KEEP = object()  # section stays open
POINT = {
 'index.html': {
  'now': 'AI講座を含むビジネス講座の相談は5年で約3倍になり、SNS型投資詐欺の被害額は2026年上半期で797.9億円（暫定値）です。',
  'real': '始める前の不安は「安定して稼げるか」が1位で、やめた理由の1位は「本業が忙しい」です。',
  'choose': '資格や得意なことから、向いている副業サイトを選べます。',
  'report': '副業とAIまわりの困り事を毎日集めて、分析しています。',
  'scam': '「AIで簡単に稼げる」は、多くの場合、高額な契約や入金への入口です。',
  'kiki': '投資詐欺の見分け方と、合法な取引にもある損失のリスクをまとめています。',
  'start': '会社のルール、税金（年20万円）、働く時間の3つを先に確かめます。',
  'ai': 'AIは時間を少し生み出せますが、収入を約束するものではありません。',
  'send': '広告だと分かるように書き、根拠のない「稼げる」は書かないことです。',
  'connect': '相談先は、公的な窓口だけを紹介しています。',
  'about': '「必ず稼げる」とは書かず、数字には出典と日付をつけています。',
  'faq': 'よく聞かれる質問に、出典つきで答えます。',
  'help': KEEP,
  'log': 'サイトの更新の記録です。',
  'sources': 'このページの数字の出典です。',
 },
 'komarigoto.html': {'latest': KEEP, 'trend': '分類ごとの件数の移り変わりです。', 'log': 'これまでの日ごとの記録です。', 'how': '集め方の説明です。'},
 'shikaku.html': {'type': KEEP, 'keep': '1万円の売上で手元に残る額は、サイトの手数料しだいで変わります。', 'qual': '資格ごとの使い方の例です。資格があれば必ず仕事が取れるわけではありません。', 'svc': 'サイトごとの手数料と、気をつけることです。', 'how': 'このページの作り方です。'},
 'kiki.html': {'news': '国や公的機関が出した最近の注意です。', 'stop': KEEP, 'sns': '金融庁は、非公開のチャットや偽のアプリに誘う手口を挙げています。', 'fx': 'FXは合法な取引でも、預けた額以上の損が出ることがあります。', 'ask': KEEP},
 'horidashi.html': {'list': KEEP, 'policy': 'お金をもらって載せることはせず、広告や紹介リンクも入れません。'},
 'ideas.html': {'list': KEEP, 'before': KEEP, 'how': 'だれでも読めるページから集め、投稿した人の名前は載せていません。', 'faq': 'よく聞かれる質問への答えです。'},
 'nagare.html': {
  'flow': '紹介する人は、読む人がもうかったかどうかに関係なく報酬を受け取れることがあります。',
  'loss': '欧州では、CFD（FXを含む）で個人口座の74〜89%が損をしていました（2018年）。',
  'product': '損をした人が多い商品がある一方、日本では公表されていない数字も多くあります。',
  'method': '短い期間の売り買いと、分散した長期の積立では、結果が大きく違います。',
  'creator': 'アフィリエイトをしている人の30.3%は、収入がありません。',
  'stema': '広告を隠した表示は、2023年10月から景品表示法違反です。',
  'check': KEEP, 'faq': 'よく聞かれる質問への答えです。'},
}
DOORS = [('<b>だまされないために</b>', '<b>詐欺に注意</b>'), ('<b>相談先とつながる</b>', '<b>相談先</b>')]
CSS = '''
/* SIMPLE: fewer colors and decorations, more space */
header.band{background:var(--bg)!important;color:var(--ink)!important}
header.band h1,header.band .lede{color:var(--ink)!important}
.band.sec{background:transparent!important;border-top:1px solid var(--rule)}
.band{padding-top:36px;padding-bottom:36px}
.item,.card,.pick,.mnode,.stop div,.type,.stat,.hero,.notice,.ck li,.alerts li,.lev,.marr,.teaser div,.check,.pair,.pct .box{background:var(--paper)!important;border:1px solid var(--rule)!important;box-shadow:none!important;border-radius:12px!important}
.dot{background:transparent!important;color:var(--slate)!important}
.dot.r,.door.warn .dot{color:var(--red)!important}
.tag{background:transparent!important;border:1px solid var(--rule);color:var(--sub)!important}
.sign{transform:translate(-50%,-50%)!important;box-shadow:none!important;border-width:2px!important}
.door{border-width:2px!important}
.door small{display:none}
.ck .n{background:var(--panel)!important}
p.point{font-size:18px;font-weight:700;line-height:1.6;margin:6px 0 0;max-width:40em}
header .lede{font-size:20px;font-weight:700}
details.more{margin-top:14px}
details.more>summary{display:inline-flex;align-items:center;gap:6px;cursor:pointer;color:var(--slate);font-weight:700;padding:8px 14px;border:1px solid var(--rule);border-radius:999px;list-style:none}
details.more>summary::-webkit-details-marker{display:none}
details.more>summary::after{content:"＋"}
details.more[open]>summary::after{content:"－"}
details.more[open]>summary{margin-bottom:14px}
details.more .wrap.inner{padding:0;max-width:none}
details.about-page{margin-top:10px}
details.about-page>summary{cursor:pointer;color:var(--sub);font-size:15px}
'''
VISITS = '<p class="visits" data-visits hidden>今日 <b class="vt">―</b>人 ・ 12月12日からの合計 <b class="va">―</b>人</p>'
# Counts once per browser per day (Japan time) with the free Abacus counter (abacus.jasoncameron.dev).
# Only the page's request reaches it; no name, address or cookie. Shows nothing if the counter can't be reached.
VISITS_JS = '''<script>
(function(){
var els=document.querySelectorAll('[data-visits]');if(!els.length||!window.fetch)return;
var B='https://abacus.jasoncameron.dev/',NS='hatyu21-png-github-io';
var d=new Intl.DateTimeFormat('en-CA',{timeZone:'Asia/Tokyo'}).format(new Date()).replace(/-/g,'');
var seen=false;try{seen=localStorage.getItem('hfn-visit')===d}catch(e){}
var how=seen?'get':'hit';
function one(k){return fetch(B+how+'/'+NS+'/'+k).then(function(r){return r.ok?r.json():null}).then(function(j){return j&&typeof j.value==='number'?j.value:null}).catch(function(){return null})}
Promise.all([one('d'+d),one('total')]).then(function(v){
if(!seen&&v[0]!==null){try{localStorage.setItem('hfn-visit',d)}catch(e){}}
if(v[0]===null||v[1]===null)return;
els.forEach(function(x){x.querySelector('.vt').textContent=v[0].toLocaleString('ja-JP');x.querySelector('.va').textContent=v[1].toLocaleString('ja-JP');x.hidden=false});
});
})();
</script>'''
VISITS_CSS = '''
/* VISITS */
.visits{margin:8px 0 0;font-size:15px;color:var(--sub)}
.visits b{color:var(--ink);font-size:17px}
.map+.visits{text-align:center;margin:10px auto 0}
'''
def add_visits(s, name):
    if 'data-visits' in s:
        return s
    if '/* VISITS */' not in s:
        s = s.replace('</style>', VISITS_CSS + '</style>', 1)
    s = re.sub(r'(<footer class="band"><div class="wrap"><p class="meta" style="margin:0">[\s\S]*?</p>)', lambda m: m.group(1) + VISITS, s, count=1)
    if name == 'index.html':
        s = s.replace('</svg></div>\n<nav class="entries"', '</svg></div>\n' + VISITS + '\n<nav class="entries"', 1)
    return s.replace('</body>', VISITS_JS + '\n</body>', 1)
def apply(path):
    name = os.path.basename(path)
    s = open(path, encoding='utf-8').read()
    if '<!-- simple -->' in s:
        t = add_visits(s, name)
        if t != s:
            open(path, 'w', encoding='utf-8').write(t)
        return False
    if '/* SIMPLE:' not in s:
        s = s.replace('</style>', CSS + '</style>', 1)
    m = re.search(r'<p class="lede">([\s\S]*?)</p>', s)
    if m and name in LEDE:
        s = s[:m.start()] + f'<p class="lede">{LEDE[name]}</p>\n<details class="about-page"><summary>このページについて</summary><p>{m.group(1)}</p></details>' + s[m.end():]
    for sid, point in POINT.get(name, {}).items():
        sm = re.search(r'<section class="[^"]*" id="%s"[^>]*>' % re.escape(sid), s)
        if not sm or point is KEEP:
            continue
        start = sm.end()
        end = s.index('</section>', start)
        inner = s[start:end]
        h = re.search(r'</h2>', inner)
        close = inner.rfind('</div>')
        if not h or close < h.end():
            continue
        wm = re.match(r'\s*<div class="([^"]*)">', inner)
        if wm and inner[wm.end():h.start()].strip().startswith('<h2'):
            body = inner[h.end():close]
            new_inner = inner[:h.end()] + f'\n<p class="point">{point}</p>\n<details class="more"><summary>くわしく見る</summary>{body}</details>\n' + inner[close:]
        elif wm:
            # heading sits deeper (a grid or a hero): put a plain heading on top and fold the whole block
            title = OUTER_TITLE.get((name, sid), re.sub(r'<[^>]+>', '', re.search(r'<h2[^>]*>([\s\S]*?)</h2>', inner).group(1)))
            body = inner[wm.end():close]
            new_inner = (inner[:wm.start()] + '\n<div class="wrap">' + f'<h2>{title}</h2>\n<p class="point">{point}</p>\n'
                         + f'<details class="more"><summary>くわしく見る</summary><div class="{wm.group(1)} inner">{body}</div></details>\n' + inner[close:])
        else:
            continue
        s = s[:start] + new_inner + s[end:]
    if name == 'index.html':
        for a, b in DOORS:
            s = s.replace(a, b)
    s = s.replace('</body>', '<!-- simple -->\n</body>', 1)
    s = add_visits(s, name)
    open(path, 'w', encoding='utf-8').write(s)
    return True
if __name__ == '__main__':
    site = sys.argv[1]
    for f in (sys.argv[2:] or list(LEDE)):
        print(f, apply(os.path.join(site, f)))
