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
            'html:lang(ko) body.rpg h1,html:lang(ko) body.rpg header .lede,html:lang(ko) body.rpg .mapsvg .pin text,html:lang(ko) .sd-entry a,html:lang(zh-Hans) .others h2,html:lang(ko) .others h2'
            '{font-family:system-ui,"Noto Sans SC","Noto Sans KR","PingFang SC","Apple SD Gothic Neo","Malgun Gothic",sans-serif!important;font-weight:700}'
            'html:lang(hi) body.rpg h1,html:lang(hi) body.rpg header .lede,html:lang(hi) body.rpg .mapsvg .pin text,html:lang(hi) .sd-entry a,html:lang(hi) .others h2{font-family:system-ui,"Noto Sans Devanagari","Nirmala UI","Kohinoor Devanagari",sans-serif!important;font-weight:700}'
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
  'name': 'Fukugyo Navi',
  'title': 'Fukugyo Navi | Side jobs in Japan without getting scammed, and how to protect yourself, with sources',
  'desc': 'A side-job site for protecting yourself, knowing yourself and living your own way in an unfair world. How to choose a side job in Japan, spot scams, protect your money, how the mind and relationships work, and where to get help, with public sources and dates.',
  'lede_b': '▶ Your side-job adventure starts here.',
  'lede': "A site for choosing and starting your first side job without getting scammed. First, learn how to protect your money.",
  'note': 'This site covers side jobs and rules in Japan. Most pages are in Japanese for now, and we are translating them step by step.',
  'quiz': '▶ Find side jobs that suit you (10 questions, in Japanese)',
  'map': "A map shaped like a big tree. Its branches, roots and trunk lead to 11 side-job sections.",
  'pins': ["By type", "By license", "Hidden gems", "First steps", "Side-job taxes", "Scam alert", "Trouble log", "Where to ask", "Success & failure", "Protect money", "Money flow"],
  'others': ["Our pillars", "Protect yourself", "Know yourself", "Don't carry it alone", "Live your way", "Other", "Why earnest, kind people lose out", "Selling and psychology", "Bias in information", "Social ties and pressure", "How money gets collected, and how to protect it (Japan)", "Not being pushed around or bottling things up", "What people want", "Happiness and the brain", "What kind of creature are humans?", "Which side jobs suit you (quiz)", "Where to turn for help (Japan)", "How society works", "The world now", "Pets are family", "Things we recommend (ad, Japan)", "Opinions", "App ideas", "About this site", "All pages"],
  'pillar': "Here, a side job is not only a way to earn money. It is a second kind of work that helps you find yourself, like a trusted companion in life. In an unfair world: protect yourself, know yourself, be yourself, and don't carry it all alone. So that people who deserve it are truly rewarded. People and AI, getting along. We want this to feel like coming home: a place to sort out your thoughts a little and be yourself again.",
  'fuku': "Fukugyo is what this site calls a side job: in Japanese it sounds the same as the word for side job, and fuku means happiness. A side job that brings happiness to you and the people around you, not only money.",
  'updated': "Updated December 16, 2026", 'privacy': 'Privacy (Japanese)', 'disclaimer': 'Disclaimer (Japanese)',
  'visits': 'Today <b class="vt">―</b> ・ Total since Dec 12 <b class="va">―</b>',
  'page_name': 'Fukugyo Navi: connecting people who want to start a side job with suitable sites and places to ask',
  'page_desc': 'The top page of Fukugyo Navi. From the big tree, go to guides on choosing side-job sites, spotting scams, daily trouble reports and public help desks in Japan.',
 },
 'zh': {
  'name': '福业导航',
  'title': '福业导航｜在日本做副业不被骗，学会保护自己（附出处）',
  'desc': '在不讲理的世界里保护自己、了解自己、活出自己的副业（福业）网站。用公共机构和研究的出处与日期，简明介绍日本副业的选择方法、识别诈骗、保护钱财的机制、心理与人际关系的机制以及咨询窗口。',
  'lede_b': '▶ 副业之旅，从这里开始。',
  'lede': "这是一个帮助你不被骗地选择并开始第一份副业的网站。首先，学习守护钱财的知识。",
  'note': '本站介绍日本的副业和相关规定。目前大部分页面仍是日文，我们会逐步翻译。',
  'quiz': '▶ 测一测适合你的副业（10题，日文）',
  'map': "一棵大树形状的地图。树枝、树根和树干连接着11个副业入口。",
  'pins': ["按类型选", "按资格选", "宝藏网站", "开始之前", "副业的税", "小心诈骗", "烦恼报告", "咨询窗口", "成功与失败的故事", "守护钱财", "钱的流向"],
  'others': ["本站的支柱", "保护自己", "了解自己", "不独自承担", "活出自己", "其他", "认真善良的人为何容易吃亏", "销售的机制与心理", "信息的偏向", "人际关系的束缚", "钱被收走的机制与守护的机制（日本）", "不被他人左右、不积压压力的机制", "人的需求汇总", "幸福与大脑的机制", "人类是什么样的生物？", "适合你的副业测试", "撑不住时的咨询窗口（日本）", "社会的运作", "世界的现在", "宠物是家人", "我们推荐的东西（广告，日本）", "运营者的想法", "应用点子", "关于本站", "全部页面"],
  'pillar': "这里说的副业，不只是赚钱的手段，而是帮助你找到自己、像人生伙伴一样的另一份工作。在不公平的世界里，保护自己，了解自己，活出自己，不独自承担一切。让应得回报的人，真正得到回报。人与AI，和睦相处。我们希望这里像回家一样，让你稍微理清思绪，找回自己。",
  'fuku': "“福业”是本站对副业的叫法：在日语里，它和“副业”读音相同，“福”是幸福的意思。不只是为了钱，而是能给自己和身边的人带来幸福的副业。",
  'updated': "2026年12月16日更新", 'privacy': '隐私（日文）', 'disclaimer': '免责声明（日文）',
  'visits': '今天 <b class="vt">―</b> 人 ・ 自12月12日起累计 <b class="va">―</b> 人',
  'page_name': '福业导航：连接想开始副业的人与合适的网站和咨询窗口',
  'page_desc': '福业导航的首页。从大树的入口可以前往副业网站的选择方法、识别诈骗、每日烦恼报告、日本的公共咨询窗口等页面。',
 },
 'ko': {
  'name': '행복 부업 내비',
  'title': '행복 부업 내비｜속지 않는 부업과 나를 지키는 지식(출처 포함)',
  'desc': '불합리한 세상에서 나를 지키고, 나를 알고, 나답게 살기 위한 부업 사이트입니다. 일본에서 부업 고르는 법, 사기 구별법, 돈을 지키는 구조, 마음과 인간관계의 구조, 상담 창구를 공적 기관과 연구의 출처, 날짜와 함께 쉽게 정리했습니다.',
  'lede_b': '▶ 여기서 부업 여행이 시작됩니다.',
  'lede': "처음 하는 부업을 속지 않고 골라서 시작하기 위한 사이트입니다. 먼저 돈을 지키는 지식부터.",
  'note': '이 사이트는 일본의 부업과 규칙을 다룹니다. 지금은 대부분의 페이지가 일본어이며, 차례로 번역하고 있습니다.',
  'quiz': '▶ 나에게 맞는 부업 알아보기 (10문항, 일본어)',
  'map': "큰 나무 모양의 지도입니다. 가지, 뿌리, 줄기가 부업에 관한 11개의 입구로 이어집니다.",
  'pins': ["유형으로 찾기", "자격으로 찾기", "숨은 사이트", "시작하기 전에", "부업 세금", "사기 주의", "고민 리포트", "상담 창구", "성공과 실패 이야기", "돈 지키기", "돈의 흐름"],
  'others': ["이 사이트의 기둥", "나를 지키기", "나를 알기", "혼자 짊어지지 않기", "나답게 살기", "그 밖에", "성실하고 착한 사람이 손해 보는 구조", "팔리는 구조와 심리", "정보의 쏠림", "인간관계의 얽매임", "돈이 모이는 구조와 지키는 구조(일본)", "휘둘리지 않고 쌓아두지 않는 구조", "사람의 욕구 정리", "행복과 뇌의 구조", "인간은 어떤 생물일까?", "나에게 맞는 부업 진단", "혼자 감당하기 힘들 때의 상담처(일본)", "세상의 구조", "지금의 세계", "반려동물은 가족", "추천하는 물건(광고, 일본)", "운영자 생각", "앱 아이디어", "사이트 소개", "전체 페이지"],
  'pillar': "여기서 말하는 부업은 돈을 버는 것만이 아니라, 나를 찾기 위한, 인생의 든든한 동반자 같은 또 하나의 일입니다. 불합리한 세상에서 나를 지키고, 나를 알고, 나답게, 혼자 다 짊어지지 않고 살기. 보상받아야 할 사람이 제대로 보상받도록. 사람도 AI도 사이좋게. 이곳이 집에 돌아온 것처럼, 머릿속을 조금 정리하고 나 자신으로 돌아올 수 있는 곳이 되길 바랍니다.",
  'fuku': "이 사이트에서는 부업을 ‘福業(후쿠교)’라고 부릅니다. 일본어로 ‘副業(부업)’과 발음이 같고, ‘福’은 행복이라는 뜻입니다. 돈만이 아니라 나와 주변 사람의 행복으로 이어지는 부업입니다.",
  'updated': "2026년 12월 16일 업데이트", 'privacy': '개인정보(일본어)', 'disclaimer': '면책(일본어)',
  'visits': '오늘 <b class="vt">―</b>명 ・ 12월 12일부터 합계 <b class="va">―</b>명',
  'page_name': '행복 부업 내비: 부업을 시작하고 싶은 사람과 맞는 사이트, 상담 창구를 이어 주는 곳',
  'page_desc': '행복 부업 내비의 첫 페이지입니다. 큰 나무의 입구에서 부업 사이트 고르는 법, 사기 구별법, 매일의 고민 리포트, 일본의 공적 상담 창구 등으로 이동할 수 있습니다.',
 },
 'es': {
  'name': 'Guía Fukugyo',
  'title': 'Guía Fukugyo | Trabajos extra en Japón sin caer en estafas y cómo protegerte, con fuentes',
  'desc': 'Un sitio sobre trabajos extra para protegerte, conocerte y vivir a tu manera en un mundo injusto. Cómo elegir un trabajo extra en Japón, reconocer estafas, proteger tu dinero, cómo funcionan la mente y las relaciones, y dónde pedir ayuda, con fuentes públicas y fechas.',
  'lede_b': '▶ Aquí empieza tu aventura del trabajo extra.',
  'lede': "Un sitio para elegir y empezar tu primer trabajo extra sin caer en estafas. Primero, aprende a proteger tu dinero.",
  'note': 'Este sitio trata sobre los trabajos extra y las reglas en Japón. Por ahora la mayoría de las páginas están en japonés y las estamos traduciendo poco a poco.',
  'quiz': '▶ Descubre qué trabajo extra te va (10 preguntas, en japonés)',
  'map': "Un mapa en forma de gran árbol. Sus ramas, raíces y tronco llevan a 11 secciones sobre trabajos extra.",
  'pins': ["Por tipo", "Por titulación", "Sitios ocultos", "Antes de empezar", "Impuestos", "Ojo: estafas", "Problemas", "Dónde consultar", "Éxito y fracaso", "Proteger dinero", "Flujo del dinero"],
  'others': ["Nuestros pilares", "Protegerte", "Conocerte", "No cargarlo en soledad", "Vivir a tu manera", "Otros", "Por qué pierden las personas responsables y amables", "Ventas y psicología", "Sesgos en la información", "Lazos y presiones sociales", "Cómo se recauda tu dinero y cómo protegerlo (Japón)", "No dejarse arrastrar ni guardarse el estrés", "Deseos humanos", "La felicidad y el cerebro", "¿Qué clase de ser es el humano?", "Test: trabajos extra para ti", "Dónde pedir ayuda (Japón)", "Cómo va la sociedad", "El mundo hoy", "Las mascotas son familia", "Lo que recomendamos (publicidad, Japón)", "Opiniones", "Ideas de apps", "Acerca del sitio", "Todas las páginas"],
  'pillar': "Aquí, un trabajo extra no es solo una forma de ganar dinero: es otra labor que te ayuda a encontrarte, como una compañía de confianza en la vida. En un mundo injusto: protégete, conócete, sé quien eres y no lo cargues todo en soledad. Para que quien lo merece reciba de verdad su recompensa. Personas e IA, en buena relación. Queremos que este sitio se sienta como volver a casa: un lugar para ordenar un poco tus ideas y volver a ser tú.",
  'fuku': "Fukugyo es como este sitio llama al trabajo extra: en japonés suena igual que la palabra para trabajo extra, y fuku significa felicidad. Un trabajo extra que trae felicidad a ti y a quienes te rodean, no solo dinero.",
  'updated': "Actualizado el 16 de diciembre de 2026", 'privacy': 'Privacidad (en japonés)', 'disclaimer': 'Aviso legal (en japonés)',
  'visits': 'Hoy <b class="vt">―</b> ・ Total desde el 12 de dic. <b class="va">―</b>',
  'page_name': 'Guía Fukugyo: conecta a quien quiere empezar un trabajo extra con sitios adecuados y lugares donde consultar',
  'page_desc': 'Portada de la Guía Fukugyo. Desde el gran árbol puedes ir a guías para elegir sitios de trabajo extra, reconocer estafas, informes diarios de problemas y ventanillas públicas de consulta en Japón.',
 },
 'pt': {
  'name': 'Guia Fukugyo',
  'title': 'Guia Fukugyo | Trabalhos extras no Japão sem cair em golpes e como se proteger, com fontes',
  'desc': 'Um site sobre trabalhos extras para se proteger, se conhecer e viver do seu jeito em um mundo injusto. Como escolher um trabalho extra no Japão, reconhecer golpes, proteger seu dinheiro, como funcionam a mente e os relacionamentos, e onde pedir ajuda, com fontes públicas e datas.',
  'lede_b': '▶ Aqui começa a sua aventura no trabalho extra.',
  'lede': "Um site para escolher e começar seu primeiro trabalho extra sem cair em golpes. Primeiro, aprenda a proteger seu dinheiro.",
  'note': 'Este site trata de trabalhos extras e regras no Japão. Por enquanto, a maioria das páginas está em japonês, e estamos traduzindo aos poucos.',
  'quiz': '▶ Descubra o trabalho extra ideal para você (10 perguntas, em japonês)',
  'map': "Um mapa em forma de grande árvore. Galhos, raízes e tronco levam a 11 seções sobre trabalho extra.",
  'pins': ["Por tipo", "Por certificação", "Sites escondidos", "Antes de começar", "Impostos", "Cuidado: golpes", "Problemas", "Onde pedir ajuda", "Sucesso e fracasso", "Proteger dinheiro", "Fluxo do dinheiro"],
  'others': ["Nossos pilares", "Proteger-se", "Conhecer-se", "Não carregar tudo sem apoio", "Viver do seu jeito", "Outros", "Por que pessoas dedicadas e gentis saem perdendo", "Vendas e psicologia", "Viés na informação", "Laços e pressões sociais", "Como seu dinheiro é arrecadado e como protegê-lo (Japão)", "Não se deixar levar nem acumular estresse", "Desejos humanos", "A felicidade e o cérebro", "Que tipo de ser é o humano?", "Teste: trabalhos extras para você", "Onde pedir ajuda (Japão)", "Como a sociedade funciona", "O mundo hoje", "Pets são família", "O que recomendamos (publicidade, Japão)", "Opiniões", "Ideias de apps", "Sobre o site", "Todas as páginas"],
  'pillar': "Aqui, um trabalho extra não é só um jeito de ganhar dinheiro: é outro trabalho que ajuda você a se encontrar, como uma companhia de confiança na vida. Num mundo injusto: proteja-se, conheça-se, seja quem você é e não carregue tudo sem apoio. Para que quem merece receba de fato o reconhecimento. Pessoas e IA, em boa convivência. Queremos que este site seja como voltar para casa: um lugar para organizar um pouco os pensamentos e voltar a ser você.",
  'fuku': "Fukugyo é como este site chama o trabalho extra: em japonês, soa igual à palavra para trabalho extra, e fuku significa felicidade. Um trabalho extra que traz felicidade para você e para quem está ao seu redor, não só dinheiro.",
  'updated': "Atualizado em 16 de dezembro de 2026", 'privacy': 'Privacidade (em japonês)', 'disclaimer': 'Aviso legal (em japonês)',
  'visits': 'Hoje <b class="vt">―</b> ・ Total desde 12 de dez. <b class="va">―</b>',
  'page_name': 'Guia Fukugyo: liga quem quer começar um trabalho extra a sites adequados e a lugares onde pedir ajuda',
  'page_desc': 'Página inicial do Guia Fukugyo. Da grande árvore, você chega a guias para escolher sites de trabalho extra, reconhecer golpes, relatórios diários de problemas e serviços públicos de atendimento no Japão.',
 },
 'fr': {
  'name': "Guide Fukugyo",
  'title': "Guide Fukugyo | Jobs d'appoint au Japon sans se faire arnaquer, et se protéger, avec sources",
  'desc': "Un site sur les jobs d'appoint pour se protéger, mieux se connaître et vivre à sa façon dans un monde injuste. Choisir un job d'appoint au Japon, repérer les arnaques, protéger son argent, comprendre l'esprit et les relations, et savoir où demander de l'aide, avec des sources publiques et datées.",
  'lede_b': "▶ Votre aventure du job d'appoint commence ici.",
  'lede': "Un site pour choisir et commencer votre premier job d'appoint sans vous faire arnaquer. D'abord, apprenez à protéger votre argent.",
  'note': "Ce site porte sur les jobs d'appoint et les règles au Japon. Pour l'instant, la plupart des pages sont en japonais, et nous les traduisons peu à peu.",
  'quiz': "▶ Trouvez le job d'appoint qui vous convient (10 questions, en japonais)",
  'map': "Une carte en forme de grand arbre. Ses branches, ses racines et son tronc mènent à 11 rubriques sur les jobs d'appoint.",
  'pins': ["Par type", "Par diplôme", "Sites méconnus", "Avant de commencer", "Impôts", "Gare aux arnaques", "Problèmes", "Où demander", "Succès et échecs", "Protéger son argent", "Flux de l'argent"],
  'others': ["Nos piliers", "Se protéger", "Se connaître", "Ne pas tout porter sans soutien", "Vivre à sa façon", "Autres", "Pourquoi les gens consciencieux et gentils y perdent", "Vente et psychologie", "Les biais de l'information", "Liens et pressions sociales", "Comment votre argent est collecté et comment le protéger (Japon)", "Ne pas se laisser mener ni tout garder pour soi", "Désirs humains", "Le bonheur et le cerveau", "Quel genre d’être est l’humain ?", "Quiz : quel job d'appoint pour vous", "Où demander de l'aide (Japon)", "Comment marche la société", "Le monde aujourd'hui", "Les animaux, c'est la famille", "Nos recommandations (publicité, Japon)", "Opinions", "Idées d'apps", "À propos du site", "Toutes les pages"],
  'pillar': "Ici, un job d'appoint n'est pas seulement une façon de gagner de l'argent : c'est une autre activité qui aide à se trouver, comme une présence de confiance dans la vie. Dans un monde injuste : se protéger, se connaître, être soi-même et ne pas tout porter sans soutien. Pour que celles et ceux qui le méritent soient vraiment récompensés. Humains et IA, en bonne entente. Nous voulons que ce site ressemble à un retour à la maison : un endroit pour remettre un peu d'ordre dans ses pensées et redevenir soi-même.",
  'fuku': "Fukugyo, c'est le nom que ce site donne au job d'appoint : en japonais, il se prononce comme le mot pour job d'appoint, et fuku veut dire bonheur. Un job d'appoint qui apporte du bonheur à soi et à son entourage, pas seulement de l'argent.",
  'updated': "Mis à jour le 16 décembre 2026", 'privacy': 'Confidentialité (en japonais)', 'disclaimer': 'Avertissement (en japonais)',
  'visits': 'Aujourd\'hui <b class="vt">―</b> ・ Total depuis le 12 déc. <b class="va">―</b>',
  'page_name': "Guide Fukugyo : relier les personnes qui veulent commencer un job d'appoint à des sites adaptés et à des lieux où demander conseil",
  'page_desc': "Page d'accueil du Guide Fukugyo. Depuis le grand arbre, accédez aux guides pour choisir un site de jobs d'appoint, repérer les arnaques, aux rapports quotidiens de problèmes et aux services publics de conseil au Japon.",
 },
 'hi': {
  'name': 'फ़ुकुग्यो गाइड',
  'title': 'फ़ुकुग्यो गाइड | जापान में बिना ठगे साइड जॉब और खुद को बचाने की जानकारी, स्रोतों के साथ',
  'desc': 'एक अन्यायपूर्ण दुनिया में खुद को बचाने, खुद को जानने और अपने ढंग से जीने के लिए साइड जॉब की साइट। जापान में साइड जॉब कैसे चुनें, ठगी कैसे पहचानें, अपना पैसा कैसे बचाएँ, मन और रिश्ते कैसे काम करते हैं, और मदद कहाँ मिलती है, यह सब सरकारी स्रोतों और तारीखों के साथ।',
  'lede_b': '▶ आपकी साइड जॉब की यात्रा यहीं से शुरू होती है।',
  'lede': "बिना ठगे अपनी पहली साइड जॉब चुनने और शुरू करने के लिए एक साइट। सबसे पहले, अपने पैसे बचाने का ज्ञान।",
  'note': 'यह साइट जापान की साइड जॉब और नियमों के बारे में है। अभी ज़्यादातर पेज जापानी में हैं, और हम उनका धीरे-धीरे अनुवाद कर रहे हैं।',
  'quiz': '▶ जानें कौन सी साइड जॉब आपके लिए सही है (10 सवाल, जापानी में)',
  'map': "बड़े पेड़ के आकार का नक्शा। इसकी शाखाएँ, जड़ें और तना साइड जॉब के 11 हिस्सों तक ले जाते हैं।",
  'pins': ["प्रकार से", "योग्यता से", "छिपी साइटें", "शुरू करने से पहले", "साइड जॉब टैक्स", "ठगी से सावधान", "परेशानियाँ", "कहाँ पूछें", "सफलता और असफलता", "पैसे की सुरक्षा", "पैसे का प्रवाह"],
  'others': ["इस साइट के स्तंभ", "खुद की रक्षा", "खुद को जानना", "अकेले बोझ न उठाना", "अपने ढंग से जीना", "और", "मेहनती और भले लोग नुकसान क्यों उठाते हैं", "बिक्री और मनोविज्ञान", "जानकारी का झुकाव", "रिश्तों का दबाव", "आपका पैसा किन तरीकों से लिया जाता है और उसे कैसे बचाएँ (जापान)", "दूसरों के इशारों पर न चलना, तनाव न दबाना", "इंसान की इच्छाएँ", "खुशी और दिमाग़ कैसे काम करता है", "इंसान कैसा प्राणी है?", "आपके लिए सही साइड जॉब (क्विज़)", "मदद कहाँ मिले (जापान)", "समाज कैसे चलता है", "आज की दुनिया", "पालतू जानवर परिवार हैं", "हमारी सिफ़ारिशें (विज्ञापन, जापान)", "संचालक के विचार", "ऐप के आइडिया", "साइट के बारे में", "सभी पेज"],
  'pillar': "यहाँ साइड जॉब का मतलब सिर्फ़ पैसा कमाना नहीं है, बल्कि खुद को खोजने वाला एक और काम है, जो ज़िंदगी में भरोसेमंद साथी जैसा हो। अन्याय भरी दुनिया में खुद की रक्षा करें, खुद को जानें, खुद जैसे रहें, और सारा बोझ अकेले न उठाएँ। ताकि जो हक़दार हैं, उन्हें सच में उनका हक़ मिले। इंसान और AI, मिल-जुलकर। हम चाहते हैं कि यह जगह घर लौटने जैसी लगे, जहाँ आप अपने मन को थोड़ा सुलझा सकें और फिर से खुद बन सकें।",
  'fuku': "यह साइट साइड जॉब को फ़ुकुग्यो कहती है: जापानी में यह साइड जॉब वाले शब्द जैसा ही सुनाई देता है, और फ़ुकु का मतलब है ख़ुशी। ऐसा साइड जॉब जो सिर्फ़ पैसा नहीं, आपके और आपके आस-पास के लोगों के लिए भी ख़ुशी लाए।",
  'updated': "16 दिसंबर 2026 को अपडेट किया गया", 'privacy': 'गोपनीयता (जापानी में)', 'disclaimer': 'अस्वीकरण (जापानी में)',
  'visits': 'आज <b class="vt">―</b> ・ 12 दिसंबर से कुल <b class="va">―</b>',
  'page_name': 'फ़ुकुग्यो गाइड: साइड जॉब शुरू करने वालों को सही साइटों और सलाह की जगहों से जोड़ना',
  'page_desc': 'फ़ुकुग्यो गाइड का मुख्य पेज। बड़े पेड़ से आप साइड जॉब साइट चुनने, ठगी पहचानने, रोज़ की परेशानियों की रिपोर्ट और जापान में सरकारी सलाह केंद्रों के पेजों पर जा सकते हैं।',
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
 'name': 'はじめて福業ナビ',
 'lede': '<p class="lede"><b>▶ ここから、副業の旅がはじまる。</b>はじめての副業を、だまされずに選んで始めるためのサイトです。まずは、お金を守る知識から。</p>',
 'others': ["このサイトの柱", "自分を守る", "自分を知る", "ひとりで抱えない", "自分らしく暮らす", "そのほか", "まじめな人が損をするしくみ", "売れる仕組みと心理", "情報のかたより", "人間関係のしがらみ", "お金を集めるしくみと守るしくみ", "振り回されない・ためこまないしくみ", "人の欲求のまとめ", "幸せと脳のしくみ", "人間ってどんな生き物？", "向いている副業の診断", "ひとりで抱えきれないときの相談先", "世の中のしくみ", "世界のいま", "ペットは家族", "福業のおすすめ（PR）", "運営者の考え", "アプリのアイデア", "サイトについて", "全ページの一覧"],
 'pillar': 'ここでいう福業は、お金をかせぐためだけの副業ではなく、自分を見つけるための、人生の相棒のようなもうひとつの仕事です。理不尽な世の中で、自分を守り、自分を知り、自分らしく、ひとりで抱えずに生きる。報われるべき人が、ちゃんと報われるように。人もAIも、仲よく。ここに来ると頭の中が少し整理できて、自分に戻れる、実家のような場所をめざしています。',
 'fuku': '<p class="fuku">「福業（ふくぎょう）」は、このサイトでの副業の呼び方です。お金だけでなく、自分とまわりの人の幸せにつながる副業のこと。</p>',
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
    ld = [{"@context": "https://schema.org", "@type": "WebSite", "name": t['name'], "alternateName": [JA['name'], "はじめて副業ナビ"], "url": BASE, "inLanguage": tag, "description": t['desc']},
          {"@context": "https://schema.org", "@type": "WebPage", "name": t['page_name'], "url": BASE + path, "inLanguage": tag, "datePublished": "2026-12-13", "dateModified": "2026-12-16", "description": t['page_desc'], "isPartOf": {"@type": "WebSite", "url": BASE}}]
    head = re.sub(r'<script type="application/ld\+json"[^>]*>[\s\S]*?</script>', '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>', head, count=1)
    # body text
    body = body.replace(switcher('ja'), switcher(code), 1)
    body = body.replace(f'<h1>{JA["name"]}</h1>', f'<h1>{t["name"]}</h1>', 1)
    assert JA['lede'] in body
    body = body.replace(JA['lede'], f'<p class="lede"><b>{t["lede_b"]}</b>{t["lede"]}</p>\n<p class="i18n-note">{t["note"]}</p>', 1)
    assert JA['fuku'] in body
    body = body.replace(JA['fuku'], f'<p class="fuku">{t["fuku"]}</p>', 1)
    body = body.replace(JA['quiz'], t['quiz'], 1)
    body = re.sub(r'<title id="maptitle">[\s\S]*?</title>', f'<title id="maptitle">{t["map"]}</title>', body, count=1)
    pins = list(re.finditer(r'(<rect x="\d+" y="\d+" width="(\d+)" height="\d+"/>)<text ([^>]*)>([^<]*)</text>', body))
    assert len(pins) == len(t['pins']) == 11, len(pins)
    out, last = [], 0
    for m, lab in zip(pins, t['pins']):
        attrs = m.group(3)
        room = int(m.group(2)) - 24
        if est_width(lab, code) > room:
            attrs += f' textLength="{room}" lengthAdjust="spacingAndGlyphs"'
        out.append(body[last:m.start()] + f'{m.group(1)}<text {attrs}>{lab}</text>')
        last = m.end()
    body = ''.join(out) + body[last:]
    body = re.sub(r'(<p class="meta" style="margin:0">)はじめて福業ナビ ・ \d{4}年\d{1,2}月\d{1,2}日更新 ・ <a href="privacy.html">プライバシー</a> ・ <a href="menseki.html">注意書き</a>',
                  lambda m: f'{m.group(1)}{t["name"]} ・ {t["updated"]} ・ <a href="privacy.html" hreflang="ja">{t["privacy"]}</a> ・ <a href="menseki.html" hreflang="ja">{t["disclaimer"]}</a>', body, count=1)
    assert t['updated'] in body
    body = body.replace(JA['visits'], t['visits'], 1)
    ob = body.split('<!-- OTHERS -->', 1)[1].split('<!-- /OTHERS -->', 1)[0]
    nb = ob.replace(f'>{JA["others"][0]}</h2>', f'>{t["others"][0]}</h2>', 1)
    NG = 5  # pillar groups (h3)
    nb = nb.replace(f'>{JA["pillar"]}</p>', f'>{t["pillar"]}</p>', 1)
    for k in range(1, NG + 1):
        nb = nb.replace(f'<h3>{JA["others"][k]}</h3>', f'<h3>{t["others"][k]}</h3>', 1)
    for k in range(NG + 1, len(JA['others'])):
        assert f'>{JA["others"][k]}</a>' in nb, JA['others'][k]
        nb = nb.replace(f'>{JA["others"][k]}</a>', f' hreflang="ja">{t["others"][k]}</a>', 1)
    body = body.replace(ob, nb, 1)
    s = head + '</head>' + body
    # relative links point to the Japanese pages one level up
    s = re.sub(r'((?:href|src)=")(?!https?:|#|/|\.\./|data:|mailto:|tel:)([^"]+")', r'\1../\2', s)
    s = s.replace('href=".././"', 'href="./"')
    left = re.sub(r'<(script|style)[\s\S]*?</\1>', '', s.split('<body', 1)[1])
    left = re.sub(r'<[^>]+>', ' ', left)
    os.makedirs(os.path.join(site, code), exist_ok=True)
    open(os.path.join(site, code, 'index.html'), 'w', encoding='utf-8').write(s)
    print(code, 'japanese left:', re.findall(r'[ぁ-んァ-ヶ]+', left)[:8])
