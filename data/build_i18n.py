"""Build the English, Chinese (Simplified), Korean, Spanish, Portuguese, French and
Hindi versions of the top page (en/ zh/ ko/ es/ pt/ fr/ hi/ index.html) from the Japanese index.html.
Also adds the language switcher, hreflang links and the browser-language
redirect to the Japanese top page. Run after any change to index.html:
  python3 -I data/build_i18n.py .
Policy (2026-12-13): when the site is updated, publish in ja/en/zh/ko/es/pt/fr/hi.
No right-to-left languages (they would need a layout change).
Pages not yet translated link to the Japanese page."""
import json, os, re, sys
site = sys.argv[1] if len(sys.argv) > 1 else '.'
BASE = 'https://hatyu21-png.github.io/'
LANGS = [('ja', 'ja', '日本語', ''), ('en', 'en', 'English', 'en/'), ('zh', 'zh-Hans', '简体中文', 'zh/'), ('ko', 'ko', '한국어', 'ko/'), ('es', 'es', 'Español', 'es/'), ('pt', 'pt', 'Português', 'pt/'), ('fr', 'fr', 'Français', 'fr/'), ('hi', 'hi', 'हिन्दी', 'hi/')]

def switcher(cur):
    a = []
    for code, tag, label, path in LANGS:
        cs = ' aria-current="true"' if code == cur else ''
        a.append(f'<a href="/{path}" lang="{tag}" hreflang="{tag}" data-lang="{code}"{cs}>{label}</a>')
    return '<nav class="langs" aria-label="Language">' + ''.join(a) + '</nav>'

HREFLANG = ''.join(f'<link rel="alternate" hreflang="{tag}" href="{BASE}{path}">' for code, tag, label, path in LANGS) + f'<link rel="alternate" hreflang="x-default" href="{BASE}">'
LANG_CSS = ('/* I18N */.langs{display:flex;flex-wrap:wrap;justify-content:flex-end;gap:6px;margin:0 0 10px}'
            '.langs a{font-size:14px;line-height:1;padding:7px 10px;border:2px solid #1b2a4a;background:#fff;color:#1b2a4a;text-decoration:none;font-weight:700}'
            '.langs a[aria-current]{background:#1b2a4a;color:#fff}'
            'html:lang(zh-Hans) body.rpg h1,html:lang(zh-Hans) body.rpg header .lede,html:lang(zh-Hans) body.rpg .mapsvg .pin text,html:lang(zh-Hans) .sd-entry a,'
            'html:lang(ko) body.rpg h1,html:lang(ko) body.rpg header .lede,html:lang(ko) body.rpg .mapsvg .pin text,html:lang(ko) .sd-entry a'
            '{font-family:system-ui,"Noto Sans SC","Noto Sans KR","PingFang SC","Apple SD Gothic Neo","Malgun Gothic",sans-serif!important;font-weight:700}'
            'html:lang(hi) body.rpg h1,html:lang(hi) body.rpg header .lede,html:lang(hi) body.rpg .mapsvg .pin text,html:lang(hi) .sd-entry a{font-family:system-ui,"Noto Sans Devanagari","Nirmala UI","Kohinoor Devanagari",sans-serif!important;font-weight:700}'
            'html:lang(hi) *{letter-spacing:0!important}'
            'html:not(:lang(ja)) body.rpg h1{letter-spacing:.02em;font-size:clamp(30px,7vw,56px)}'
            '.i18n-note{font-size:14px;color:#1b2a4a;text-align:center;margin:10px auto 0;max-width:40em}')
# runs on the Japanese top page only: send first-time visitors whose browser is not Japanese to their language
REDIRECT = ('<script>(function(){try{if(localStorage.getItem("hfn-lang"))return;var u=navigator.userAgent||"";'
            'if(navigator.webdriver||/bot|crawl|spider|slurp|lighthouse|preview|headless/i.test(u))return;'
            'var l=((navigator.languages&&navigator.languages[0])||navigator.language||"ja").toLowerCase();'
            'if(l.indexOf("ja")===0)return;var p=l.slice(0,2);if(["zh","ko","es","pt","fr","hi"].indexOf(p)<0)p="en";'
            'location.replace("/"+p+"/"+location.search+location.hash)}catch(e){}})();</script>')
REMEMBER = ('<script>document.addEventListener("click",function(e){var a=e.target.closest&&e.target.closest(".langs a");'
            'if(a){try{localStorage.setItem("hfn-lang",a.getAttribute("data-lang"))}catch(x){}}});</script>')

T = {
 'en': {
  'name': 'First Side-Job Navi',
  'title': 'First Side-Job Navi | Side jobs in Japan and "make money with AI" scams, with sources',
  'desc': 'An information site for people who want to work steadily and honestly and choose a side job in Japan without getting scammed. Sources and dates for every figure.',
  'lede_b': '▶ Your side-job adventure starts here.',
  'lede': 'First, learn how to protect your money. A place for people who want to work steadily and honestly to move forward one step at a time, without getting scammed.',
  'note': 'This site covers side jobs and rules in Japan. Most pages are in Japanese for now, and we are translating them step by step.',
  'quiz': '▶ Find side jobs that suit you (10 questions, in Japanese)',
  'map': 'A map shaped like a big tree. Its branches, roots, trunk and fruit lead to the site\'s 15 sections. Below the ground are "What people want" and "Success & failure", and under those, a list of all pages.',
  'pins': ['By type', 'By license', 'Hidden gems', 'First steps', 'Trouble log', 'Scam alert', 'About', 'Where to ask', 'App ideas', 'Protect money', 'Money flow', 'How society works', 'Opinions', 'What people want', 'Success & failure', 'All pages'],
  'updated': 'Updated December 13, 2026', 'privacy': 'Privacy (Japanese)', 'disclaimer': 'Disclaimer (Japanese)',
  'visits': 'Today <b class="vt">―</b> ・ Total since Dec 12 <b class="va">―</b>',
  'page_name': 'First Side-Job Navi: connecting people who want to start a side job with suitable sites and places to ask',
  'page_desc': 'The top page of First Side-Job Navi. From the big tree, go to guides on choosing side-job sites, spotting scams, daily trouble reports and public help desks in Japan.',
 },
 'zh': {
  'name': '副业入门导航',
  'title': '副业入门导航｜日本的副业与“用AI赚钱”诈骗知识（附出处）',
  'desc': '为想踏实做事、不被骗地选择日本副业的人准备的信息网站。所有数字都附有出处和日期。',
  'lede_b': '▶ 副业之旅，从这里开始。',
  'lede': '首先，学习守护钱财的知识。这里是为想踏实认真的人准备的地方，帮助你不被骗、一步一步向前走。',
  'note': '本站介绍日本的副业和相关规定。目前大部分页面仍是日文，我们会逐步翻译。',
  'quiz': '▶ 测一测适合你的副业（10题，日文）',
  'map': '一棵大树形状的地图。树枝、树根、树干和果实连接着本站的15个入口。地面下有“人的需求汇总”和“成功与失败的故事”，再往下是全部页面的列表。',
  'pins': ['按类型选', '按资格选', '宝藏网站', '开始之前', '烦恼报告', '小心诈骗', '关于本站', '咨询窗口', '应用点子', '守护钱财', '钱的流向', '社会的运作', '运营者的想法', '人的需求汇总', '成功与失败的故事', '其他页面'],
  'updated': '2026年12月13日更新', 'privacy': '隐私（日文）', 'disclaimer': '免责声明（日文）',
  'visits': '今天 <b class="vt">―</b> 人 ・ 自12月12日起累计 <b class="va">―</b> 人',
  'page_name': '副业入门导航：连接想开始副业的人与合适的网站和咨询窗口',
  'page_desc': '副业入门导航的首页。从大树的入口可以前往副业网站的选择方法、识别诈骗、每日烦恼报告、日本的公共咨询窗口等页面。',
 },
 'ko': {
  'name': '처음 부업 내비',
  'title': '처음 부업 내비｜일본의 부업과 “AI로 돈 벌기” 사기에 대한 지식(출처 포함)',
  'desc': '성실하게 꾸준히 하고 싶은 사람이 속지 않고 일본에서 부업을 고르기 위한 정보 사이트입니다. 모든 숫자에 출처와 날짜를 달았습니다.',
  'lede_b': '▶ 여기서 부업 여행이 시작됩니다.',
  'lede': '먼저 돈을 지키는 지식부터. 성실하게 꾸준히 하고 싶은 사람이 속지 않고 한 걸음씩 나아가기 위한 곳입니다.',
  'note': '이 사이트는 일본의 부업과 규칙을 다룹니다. 지금은 대부분의 페이지가 일본어이며, 차례로 번역하고 있습니다.',
  'quiz': '▶ 나에게 맞는 부업 알아보기 (10문항, 일본어)',
  'map': '큰 나무 모양의 지도입니다. 가지, 뿌리, 줄기, 열매가 사이트의 15개 입구로 이어집니다. 땅 아래에는 “사람의 욕구 정리”와 “성공과 실패 이야기”, 그 아래에 전체 페이지 목록이 있습니다.',
  'pins': ['유형으로 찾기', '자격으로 찾기', '숨은 사이트', '시작하기 전에', '고민 리포트', '사기 주의', '사이트 소개', '상담 창구', '앱 아이디어', '돈 지키기', '돈의 흐름', '세상의 구조', '운영자 생각', '사람의 욕구 정리', '성공과 실패 이야기', '다른 페이지'],
  'updated': '2026년 12월 13일 업데이트', 'privacy': '개인정보(일본어)', 'disclaimer': '면책(일본어)',
  'visits': '오늘 <b class="vt">―</b>명 ・ 12월 12일부터 합계 <b class="va">―</b>명',
  'page_name': '처음 부업 내비: 부업을 시작하고 싶은 사람과 맞는 사이트, 상담 창구를 이어 주는 곳',
  'page_desc': '처음 부업 내비의 첫 페이지입니다. 큰 나무의 입구에서 부업 사이트 고르는 법, 사기 구별법, 매일의 고민 리포트, 일본의 공적 상담 창구 등으로 이동할 수 있습니다.',
 },
 'es': {
  'name': 'Guía Primer Trabajo Extra',
  'title': 'Guía Primer Trabajo Extra | Trabajos extra en Japón y estafas de "gana dinero con IA", con fuentes',
  'desc': 'Sitio informativo para quienes quieren trabajar con constancia y honestidad y elegir un trabajo extra en Japón sin caer en estafas. Todas las cifras llevan fuente y fecha.',
  'lede_b': '▶ Aquí empieza tu aventura del trabajo extra.',
  'lede': 'Primero, aprende a proteger tu dinero. Un lugar para quienes quieren avanzar paso a paso, con constancia y honestidad, sin caer en estafas.',
  'note': 'Este sitio trata sobre los trabajos extra y las reglas en Japón. Por ahora la mayoría de las páginas están en japonés y las estamos traduciendo poco a poco.',
  'quiz': '▶ Descubre qué trabajo extra te va (10 preguntas, en japonés)',
  'map': 'Un mapa en forma de gran árbol. Sus ramas, raíces, tronco y frutos llevan a las 15 secciones del sitio. Bajo tierra están «Deseos humanos» y «Éxito y fracaso», y debajo, la lista de todas las páginas.',
  'pins': ['Por tipo', 'Por titulación', 'Sitios ocultos', 'Antes de empezar', 'Problemas', 'Ojo: estafas', 'Acerca de', 'Dónde consultar', 'Ideas de apps', 'Proteger dinero', 'Flujo del dinero', 'Cómo va la sociedad', 'Opiniones', 'Deseos humanos', 'Éxito y fracaso', 'Todas las páginas'],
  'updated': 'Actualizado el 13 de diciembre de 2026', 'privacy': 'Privacidad (en japonés)', 'disclaimer': 'Aviso legal (en japonés)',
  'visits': 'Hoy <b class="vt">―</b> ・ Total desde el 12 de dic. <b class="va">―</b>',
  'page_name': 'Guía Primer Trabajo Extra: conecta a quien quiere empezar un trabajo extra con sitios adecuados y lugares donde consultar',
  'page_desc': 'Portada de la Guía Primer Trabajo Extra. Desde el gran árbol puedes ir a guías para elegir sitios de trabajo extra, reconocer estafas, informes diarios de problemas y ventanillas públicas de consulta en Japón.',
 },
 'pt': {
  'name': 'Guia Primeiro Trabalho Extra',
  'title': 'Guia Primeiro Trabalho Extra | Trabalhos extras no Japão e golpes de "ganhe dinheiro com IA", com fontes',
  'desc': 'Site informativo para quem quer trabalhar com constância e honestidade e escolher um trabalho extra no Japão sem cair em golpes. Todos os números têm fonte e data.',
  'lede_b': '▶ Aqui começa a sua aventura no trabalho extra.',
  'lede': 'Primeiro, aprenda a proteger o seu dinheiro. Um lugar para quem quer avançar passo a passo, com constância e honestidade, sem cair em golpes.',
  'note': 'Este site trata de trabalhos extras e regras no Japão. Por enquanto, a maioria das páginas está em japonês, e estamos traduzindo aos poucos.',
  'quiz': '▶ Descubra o trabalho extra ideal para você (10 perguntas, em japonês)',
  'map': 'Um mapa em forma de grande árvore. Galhos, raízes, tronco e frutos levam às 15 seções do site. Abaixo do chão estão «Desejos humanos» e «Sucesso e fracasso» e, mais abaixo, a lista de todas as páginas.',
  'pins': ['Por tipo', 'Por certificação', 'Sites escondidos', 'Antes de começar', 'Problemas', 'Cuidado: golpes', 'Sobre', 'Onde pedir ajuda', 'Ideias de apps', 'Proteger dinheiro', 'Fluxo do dinheiro', 'Como a sociedade funciona', 'Opiniões', 'Desejos humanos', 'Sucesso e fracasso', 'Todas as páginas'],
  'updated': 'Atualizado em 13 de dezembro de 2026', 'privacy': 'Privacidade (em japonês)', 'disclaimer': 'Aviso legal (em japonês)',
  'visits': 'Hoje <b class="vt">―</b> ・ Total desde 12 de dez. <b class="va">―</b>',
  'page_name': 'Guia Primeiro Trabalho Extra: liga quem quer começar um trabalho extra a sites adequados e a lugares onde pedir ajuda',
  'page_desc': 'Página inicial do Guia Primeiro Trabalho Extra. Da grande árvore, você chega a guias para escolher sites de trabalho extra, reconhecer golpes, relatórios diários de problemas e serviços públicos de atendimento no Japão.',
 },
 'fr': {
  'name': "Guide Premier Job d'Appoint",
  'title': "Guide Premier Job d'Appoint | Jobs d'appoint au Japon et arnaques « gagner de l'argent avec l'IA », avec sources",
  'desc': "Site d'information pour celles et ceux qui veulent travailler avec sérieux et choisir un job d'appoint au Japon sans se faire arnaquer. Chaque chiffre a une source et une date.",
  'lede_b': "▶ Votre aventure du job d'appoint commence ici.",
  'lede': "D'abord, apprenez à protéger votre argent. Un lieu pour avancer pas à pas, avec sérieux et honnêteté, sans se faire arnaquer.",
  'note': "Ce site porte sur les jobs d'appoint et les règles au Japon. Pour l'instant, la plupart des pages sont en japonais, et nous les traduisons peu à peu.",
  'quiz': "▶ Trouvez le job d'appoint qui vous convient (10 questions, en japonais)",
  'map': "Une carte en forme de grand arbre. Ses branches, racines, tronc et fruits mènent aux 15 rubriques du site. Sous terre se trouvent « Désirs humains » et « Succès et échecs », et plus bas, la liste de toutes les pages.",
  'pins': ['Par type', 'Par diplôme', 'Sites méconnus', 'Avant de commencer', 'Problèmes', 'Gare aux arnaques', 'À propos', 'Où demander', "Idées d'apps", 'Protéger son argent', "Flux de l'argent", 'La société', 'Opinions', 'Désirs humains', 'Succès et échecs', 'Toutes les pages'],
  'updated': 'Mis à jour le 13 décembre 2026', 'privacy': 'Confidentialité (en japonais)', 'disclaimer': 'Avertissement (en japonais)',
  'visits': 'Aujourd\'hui <b class="vt">―</b> ・ Total depuis le 12 déc. <b class="va">―</b>',
  'page_name': "Guide Premier Job d'Appoint : relier les personnes qui veulent commencer un job d'appoint à des sites adaptés et à des lieux où demander conseil",
  'page_desc': "Page d'accueil du Guide Premier Job d'Appoint. Depuis le grand arbre, accédez aux guides pour choisir un site de jobs d'appoint, repérer les arnaques, aux rapports quotidiens de problèmes et aux services publics de conseil au Japon.",
 },
 'hi': {
  'name': 'पहली साइड जॉब गाइड',
  'title': 'पहली साइड जॉब गाइड | जापान में साइड जॉब और "AI से पैसा कमाओ" ठगी की जानकारी, स्रोतों के साथ',
  'desc': 'उन लोगों के लिए जानकारी की साइट जो ईमानदारी और लगन से काम करना चाहते हैं और बिना ठगे जापान में साइड जॉब चुनना चाहते हैं। हर आँकड़े के साथ स्रोत और तारीख दी गई है।',
  'lede_b': '▶ आपकी साइड जॉब की यात्रा यहीं से शुरू होती है।',
  'lede': 'सबसे पहले, अपने पैसे की सुरक्षा का ज्ञान। यह उन लोगों की जगह है जो ईमानदारी और लगन से, बिना ठगे, एक-एक कदम आगे बढ़ना चाहते हैं।',
  'note': 'यह साइट जापान की साइड जॉब और नियमों के बारे में है। अभी ज़्यादातर पेज जापानी में हैं, और हम उनका धीरे-धीरे अनुवाद कर रहे हैं।',
  'quiz': '▶ जानें कौन सी साइड जॉब आपके लिए सही है (10 सवाल, जापानी में)',
  'map': 'एक बड़े पेड़ के आकार का नक्शा। उसकी शाखाएँ, जड़ें, तना और फल साइट के 15 हिस्सों तक ले जाते हैं। ज़मीन के नीचे "इंसान की इच्छाएँ" और "सफलता और असफलता" हैं, और उनके नीचे सभी पेजों की सूची है।',
  'pins': ['प्रकार से', 'योग्यता से', 'छिपी साइटें', 'शुरू करने से पहले', 'परेशानियाँ', 'ठगी से सावधान', 'साइट के बारे में', 'कहाँ पूछें', 'ऐप के आइडिया', 'पैसे की सुरक्षा', 'पैसे का प्रवाह', 'समाज कैसे चलता है', 'संचालक के विचार', 'इंसान की इच्छाएँ', 'सफलता और असफलता', 'सभी पेज'],
  'updated': '13 दिसंबर 2026 को अपडेट किया गया', 'privacy': 'गोपनीयता (जापानी में)', 'disclaimer': 'अस्वीकरण (जापानी में)',
  'visits': 'आज <b class="vt">―</b> ・ 12 दिसंबर से कुल <b class="va">―</b>',
  'page_name': 'पहली साइड जॉब गाइड: साइड जॉब शुरू करने वालों को सही साइटों और सलाह की जगहों से जोड़ना',
  'page_desc': 'पहली साइड जॉब गाइड का मुख्य पेज। बड़े पेड़ से आप साइड जॉब साइट चुनने, ठगी पहचानने, रोज़ की परेशानियों की रिपोर्ट और जापान में सरकारी सलाह केंद्रों के पेजों पर जा सकते हैं।',
 },
}

def est_width(text, lang):
    w = 0
    for ch in text:
        w += 23 if ord(ch) > 0x2E80 else (7 if ch == ' ' else 13)
    return w

ja_path = os.path.join(site, 'index.html')
ja = open(ja_path, encoding='utf-8').read()
# --- Japanese top page: switcher, hreflang, redirect (idempotent) ---
if '/* I18N */' not in ja:
    ja = ja.replace('</style>', LANG_CSS + '</style>', 1)
if 'hreflang="x-default"' not in ja:
    ja = ja.replace('<link rel="canonical" href="https://hatyu21-png.github.io/">', '<link rel="canonical" href="https://hatyu21-png.github.io/">' + HREFLANG, 1)
if 'hfn-lang")' not in ja.split('</head>')[0]:
    ja = ja.replace('</head>', REDIRECT + '\n</head>', 1)
if 'class="langs"' not in ja:
    ja = ja.replace('<header class="band" style="padding-bottom:0">\n<div class="wrap">\n', '<header class="band" style="padding-bottom:0">\n<div class="wrap">\n' + switcher('ja') + '\n', 1)
if 'closest(".langs a")' not in ja:
    ja = ja.replace('</body>', REMEMBER + '\n</body>', 1)
open(ja_path, 'w', encoding='utf-8').write(ja)

JA = {
 'name': 'はじめて副業ナビ',
 'lede': '<p class="lede"><b>▶ ここから、副業の旅がはじまる。</b>まずは、お金を守る知識から。まじめにコツコツやりたい人が、だまされずに一歩ずつ進むための場所です。</p>',
 'quiz': '▶ 向いている副業を しらべる（10問）',
 'visits': '今日 <b class="vt">―</b>人 ・ 12月12日からの合計 <b class="va">―</b>人',
}
for code, tag, label, path in LANGS[1:]:
    t = T[code]
    s = ja
    # head
    s = s.replace('<html lang="ja">', f'<html lang="{tag}">', 1)
    head, body = s.split('</head>', 1)
    head = head.replace(REDIRECT + '\n', '')
    head = re.sub(r'<title>[\s\S]*?</title>', f'<title>{t["title"]}</title>', head, count=1)
    head = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{t["desc"]}">', head, count=1)
    head = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{t["desc"]}">', head, count=1)
    head = re.sub(r'<meta property="og:(site_name|title)" content="[^"]*">', lambda m: f'<meta property="og:{m.group(1)}" content="{t["name"]}">', head)
    head = re.sub(r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{BASE}{path}">', head)
    head = re.sub(r'<meta property="og:locale" content="[^"]*">', '', head)
    head = head.replace('<link rel="canonical" href="https://hatyu21-png.github.io/">', f'<link rel="canonical" href="{BASE}{path}">', 1)
    ld = [{"@context": "https://schema.org", "@type": "WebSite", "name": t['name'], "alternateName": JA['name'], "url": BASE, "inLanguage": tag, "description": t['desc']},
          {"@context": "https://schema.org", "@type": "WebPage", "name": t['page_name'], "url": BASE + path, "inLanguage": tag, "datePublished": "2026-12-13", "dateModified": "2026-12-13", "description": t['page_desc'], "isPartOf": {"@type": "WebSite", "url": BASE}}]
    head = re.sub(r'<script type="application/ld\+json"[^>]*>[\s\S]*?</script>', '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>', head, count=1)
    # body text
    body = body.replace(switcher('ja'), switcher(code), 1)
    body = body.replace(f'<h1>{JA["name"]}</h1>', f'<h1>{t["name"]}</h1>', 1)
    assert JA['lede'] in body
    body = body.replace(JA['lede'], f'<p class="lede"><b>{t["lede_b"]}</b>{t["lede"]}</p>\n<p class="i18n-note">{t["note"]}</p>', 1)
    body = body.replace(JA['quiz'], t['quiz'], 1)
    body = re.sub(r'<title id="maptitle">[\s\S]*?</title>', f'<title id="maptitle">{t["map"]}</title>', body, count=1)
    pins = list(re.finditer(r'(<rect x="\d+" y="\d+" width="(\d+)" height="\d+"/>)<text ([^>]*)>([^<]*)</text>', body))
    assert len(pins) == len(t['pins']) == 16, len(pins)
    out, last = [], 0
    for m, lab in zip(pins, t['pins']):
        attrs = m.group(3)
        room = int(m.group(2)) - 24
        if est_width(lab, code) > room:
            attrs += f' textLength="{room}" lengthAdjust="spacingAndGlyphs"'
        out.append(body[last:m.start()] + f'{m.group(1)}<text {attrs}>{lab}</text>')
        last = m.end()
    body = ''.join(out) + body[last:]
    body = re.sub(r'(<p class="meta" style="margin:0">)はじめて副業ナビ ・ \d{4}年\d{1,2}月\d{1,2}日更新 ・ <a href="privacy.html">プライバシー</a> ・ <a href="menseki.html">注意書き</a>',
                  lambda m: f'{m.group(1)}{t["name"]} ・ {t["updated"]} ・ <a href="privacy.html" hreflang="ja">{t["privacy"]}</a> ・ <a href="menseki.html" hreflang="ja">{t["disclaimer"]}</a>', body, count=1)
    assert t['updated'] in body
    body = body.replace(JA['visits'], t['visits'], 1)
    s = head + '</head>' + body
    # relative links point to the Japanese pages one level up
    s = re.sub(r'((?:href|src)=")(?!https?:|#|/|\.\./|data:|mailto:|tel:)([^"]+")', r'\1../\2', s)
    s = s.replace('href=".././"', 'href="./"')
    left = re.sub(r'<(script|style)[\s\S]*?</\1>', '', s.split('<body', 1)[1])
    left = re.sub(r'<[^>]+>', ' ', left)
    os.makedirs(os.path.join(site, code), exist_ok=True)
    open(os.path.join(site, code, 'index.html'), 'w', encoding='utf-8').write(s)
    print(code, 'japanese left:', re.findall(r'[ぁ-んァ-ヶ]+', left)[:8])
