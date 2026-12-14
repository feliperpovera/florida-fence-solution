# Spanish site: one /es/... page per indexable English page, plus /es (Spanish home, formerly /cercas-en-broward).
# Run via cities.py (after services.py and pages.py): reuses their templates (page, spage, gpage, HEAD, foot) with the
# Spanish copy from es_text.py, translates the fixed template strings (TR below) and maps English links to /es/ links.
# Output: es/<name>.html (code block), es/head/<name>.html (Page Header Code Injection), es/meta.json, PASTE-es-2026-12-14.md.
import html as H
from brand import RATING, url
TEL = '+19543714879'; TEL_TXT = '(954) 371-4879'
WA_ES = 'https://wa.me/19543714879?text=Hola%2C%20quiero%20una%20cotizaci%C3%B3n%20gratis%20para%20una%20cerca.'
CAT = B + 'img/catalog/'
exec(open('es_text.py').read())

def gal(items):
    return '<div class="cat-grid">' + ''.join(f'<figure class="slide"><a href="{CAT}{f}.webp" target="_blank" rel="noopener"><img src="{CAT}{f}-sm.webp" alt="{c}, instalada por Florida Fence Solution en Broward" loading="lazy" decoding="async" width="640" height="480"></a><figcaption>{c}</figcaption></figure>' for f, c in items) + '</div>'

ES_FAQ = [
 ('&#191;Ustedes sacan el permiso?', 'S&#237;. Sacamos el permiso con su ciudad y construimos seg&#250;n el c&#243;digo, incluidas las reglas del HOA.'),
 ('&#191;Cu&#225;nto tarda la instalaci&#243;n?', 'La mayor&#237;a de casas toma de 1 a 3 d&#237;as con el permiso aprobado.'),
 ('&#191;Cu&#225;nto cuesta una cerca?', 'Depende del material, la altura, el largo, las puertas y si hay que quitar una cerca vieja. Le damos la cotizaci&#243;n por escrito y gratis despu&#233;s de medir.'),
 ('&#191;Qu&#233; material aguanta mejor en el sur de Florida?', 'Aluminio, vinilo PVC y Durafence aguantan humedad, salitre y tormentas con poco mantenimiento. La madera se ve m&#225;s c&#225;lida y cuesta menos al inicio.'),
 ('&#191;Hacen cercas de piscina?', 'S&#237;. Una barrera de piscina en Florida debe medir al menos 4 pies por fuera, sin huecos para trepar, con puertas que cierran y se aseguran solas.'),
 ('&#191;Tienen licencia y seguro?', 'S&#237;. Licencia y seguro. Somos una empresa familiar con sede en Hollywood, FL.'),
]

def es_page():
    faqs = ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in ES_FAQ)
    cities = ''.join(f'<a href="/fence-company-{c["slug"]}-fl">{c["name"]}</a>' for c in C)
    hero = img('pvc', eager=True).replace('alt=""', 'alt="Cerca de PVC instalada por Florida Fence Solution en Broward"')
    return f'''<div class="ffs" lang="es">
{HEAD}
<section class="hero city-hero">{hero}
<div class="wrap"><div class="hero-copy">
<span class="kicker">Contratista de cercas &#183; Condado de Broward, FL</span>
<h1>Compa&#241;&#237;a de cercas en Broward, <em>hablamos espa&#241;ol.</em></h1>
<p class="sub">Cercas de PVC, metal, aluminio, madera y cicl&#243;n para casas y negocios. Medimos, sacamos el permiso e instalamos con nuestro propio equipo.</p>
<div class="ctas"><a class="btn btn-accent" href="#quote">Pida su cotizaci&#243;n gratis <span class="arr" aria-hidden="true">&#8594;</span></a><a class="btn btn-glass" href="tel:{TEL}">Llamar {TEL_TXT}</a></div>
<a class="rating" href="/#reviews"><b>{RATING}</b><span class="stars" aria-hidden="true">&#9733;&#9733;&#9733;&#9733;&#9733;</span><span>{REVIEWS} rese&#241;as en Google</span></a>
</div></div></section>
<div id="quote" class="q-anchor"></div>

<section id="cercas"><div class="wrap">
<div class="head"><div><span class="kicker">Lo que instalamos</span><h2>Cercas para casas y negocios en Broward</h2></div>
<div class="prose"><p>Cada trabajo lo mide, tramita y construye nuestro propio equipo. Estas son las cercas que m&#225;s nos piden en el sur de Florida.</p>
{table(['Cerca', 'Privacidad', 'Ideal para'], [
  ['Cercas de PVC (vinilo)', 'Total', 'Patios, piscinas y comunidades con HOA'],
  ['Cercas de metal y aluminio', 'Abierta o parcial', 'Piscinas, frentes de casa y casas cerca del agua'],
  ['L&#225;minas de metal (Durafence)', 'Total', 'Privacidad con un estilo moderno'],
  ['Cercas de madera', 'Total', 'Privacidad al menor costo inicial'],
  ['Cerca cicl&#243;n (chain-link)', 'Abierta, o parcial con listones', 'Seguridad, mascotas, lotes y negocios']])}
<h3>Cercas de PVC</h3><p>No se pintan, no se pudren y se limpian con manguera. Las instalamos en blanco o beige, de privacidad, horizontales, tipo persiana y shadowbox, con puertas sencillas o dobles. <a href="/vinyl-pvc-fence-installation">Ver PVC</a>.</p>
<h3>Cercas de metal y aluminio</h3><p>El aluminio no se oxida, por eso es la opci&#243;n cerca del mar y de los canales. Hacemos cercas de aluminio de 4 pies en negro o blanco, de listones horizontales, puertas de metal y paneles de l&#225;mina de metal Durafence para privacidad total. <a href="/aluminum-pool-fence-installation">Ver metal y aluminio</a>.</p>
<h3>Cercas de madera</h3><p>Pino tratado, horizontal, board-on-board, shadowbox o estilo rancho, con los postes en concreto. <a href="/wood-fence-installation">Ver madera</a>.</p>
<h3>Cerca cicl&#243;n</h3><p>Malla de alambre galvanizada o negra, con listones de privacidad si quiere tapar la vista. <a href="/chain-link-fence-installation">Ver cicl&#243;n</a>.</p>
</div></div>
{gal([('pvc/pvc-standard-privacy-pvc-04', 'Cerca de PVC blanca'), ('pvc/pvc-louvered-pvc-tan-02', 'PVC beige tipo persiana'), ('aluminum/aluminum-horizontal-durafence-04', 'L&#225;minas de metal Durafence'), ('aluminum/aluminum-4-ft-aluminum-black-13', 'Aluminio negro de 4 pies'), ('wood/wood-horizontal-wood-01', 'Madera horizontal'), ('chain-link/chain-link-black-chain-link-02', 'Cicl&#243;n negra')])}
</div></section>

<section class="why dark"><div class="wrap">
<div class="why-img">{img('crew','', '(max-width:1024px) 90vw, 45vw').replace('alt=""', 'alt="Equipo de Florida Fence Solution"')}</div>
<div class="prose"><span class="kicker">Por qu&#233; nosotros</span><h2>Un equipo familiar. No un call center.</h2>
<p>Estamos en Hollywood. Quien le cotiza la cerca es quien la construye, y le atendemos en espa&#241;ol de principio a fin.</p>
<ol class="reasons"><li><span class="n" aria-hidden="true">1</span><div><h3>Licencia y seguro</h3><p>Su propiedad est&#225; cubierta desde el primer d&#237;a.</p></div></li>
<li><span class="n" aria-hidden="true">2</span><div><h3>Permisos y HOA, resueltos</h3><p>Tramitamos con su ciudad y construimos seg&#250;n el c&#243;digo.</p></div></li>
<li><span class="n" aria-hidden="true">3</span><div><h3>Nuestro propio equipo</h3><p>Sin subcontratistas. Dejamos todo limpio.</p></div></li></ol>
</div></div></section>

<section id="proceso"><div class="wrap"><div class="prose" style="max-width:860px">
<span class="kicker">C&#243;mo funciona</span><h2>De la cotizaci&#243;n a la inspecci&#243;n final</h2>
{table(['Paso', 'Qu&#233; pasa'], [
  ['1. Cotizaci&#243;n gratis', 'Vamos, medimos y le damos una cotizaci&#243;n por escrito.'],
  ['2. Dise&#241;o y permiso', 'Usted escoge el estilo. Nosotros tramitamos el permiso y el HOA.'],
  ['3. Instalaci&#243;n', 'La mayor&#237;a de casas toma de 1 a 3 d&#237;as con el permiso aprobado.'],
  ['4. Inspecci&#243;n final', 'Aprobaci&#243;n de la ciudad. Luego la revisamos con usted.']])}
</div></div></section>

<section id="faq" class="dark"><div class="wrap faq-grid">
<div><span class="kicker">Preguntas</span><h2>Respuestas claras</h2></div>
<div class="faq">{faqs}</div></div></section>

<section class="estimate" id="areas"><div class="wrap">
<div><span class="kicker">Cotizaci&#243;n gratis</span><h2>Cu&#233;ntenos de su cerca</h2><p class="lead">Toma un minuto. Respondemos el mismo d&#237;a.</p>
<div class="ctas" style="margin-top:24px"><a class="btn btn-accent" href="#quote">Pedir cotizaci&#243;n <span class="arr" aria-hidden="true">&#8594;</span></a><a class="btn btn-dark" href="tel:{TEL}">Llamar {TEL_TXT}</a><a class="btn btn-dark" href="{WA_ES}" target="_blank" rel="noopener">WhatsApp</a></div></div>
<div class="near"><span class="kicker">D&#243;nde trabajamos</span><h3 style="margin-bottom:12px">Todo el condado de Broward</h3>{cities}<a href="/service-areas">Otras ciudades</a></div>
</div></section>

{foot(WA_ES)}
</div>'''

# ---------- fixed template strings (English templates in cities.py / services.py / pages.py) ----------
LIC = ('<summary>Are you licensed and insured?</summary><p>Yes. Florida Fence Solution is licensed and insured, family-owned and based in Hollywood, FL.</p>',
       '<summary>&#191;Tienen licencia y seguro?</summary><p>S&#237;. Florida Fence Solution tiene licencia y seguro, es una empresa familiar y tiene su sede en Hollywood, FL.</p>')
TR = [  # every page: header, footer, CTAs
 ('aria-label="Florida Fence Solution, home"', 'aria-label="Florida Fence Solution, inicio"'), ('aria-label="Main"', 'aria-label="Principal"'),
 ('>Fences</a></li>', '>Cercas</a></li>'), ('>Reviews</a></li>', '>Rese&#241;as</a></li>'), ('>Process</a></li>', '>Proceso</a></li>'),
 ('>Areas</a></li>', '>&#193;reas</a></li>'), ('>FAQ</a></li>', '>Preguntas</a></li>'), ('<span class="short">Call</span>', '<span class="short">Llamar</span>'),
 ('>Free estimate</a></div></div></header>', '>Cotizar</a></div></div></header>'),
 ('aria-label="Back to home"', 'aria-label="Volver al inicio"'),
 ('Family-owned fence contractor in Broward County, FL.<br>', 'Contratista familiar de cercas en el condado de Broward, FL.<br>'),
 ('Hablamos espa&#241;ol.', 'We speak English.'), ('<h4>Contact</h4>', '<h4>Contacto</h4>'), ('>Email</a>', '>Correo</a>'),
 ('<a href="/cercas-en-broward" lang="es">En espa&#241;ol</a>', '<a href="@@EN@@" lang="en" hreflang="en">English</a>'),
 ('<h4>Services</h4>', '<h4>Servicios</h4>'), ('>Vinyl &amp; PVC fences</a>', '>Cercas de PVC (vinil)</a>'),
 ('>Aluminum &amp; pool fences</a>', '>Cercas de aluminio y piscina</a>'), ('>Wood fences</a>', '>Cercas de madera</a>'),
 ('>Chain-link fences</a>', '>Cercas de cicl&#243;n</a>'), ('>Fence repair</a>', '>Reparaci&#243;n de cercas</a>'),
 ('<h4>Hours</h4>', '<h4>Horario</h4>'), ('Mon&#8211;Sat<br>', 'Lun&#8211;S&#225;b<br>'),
 ('aria-label="Chat on WhatsApp"', 'aria-label="Escribir por WhatsApp"'), ('aria-label="Quick contact"', 'aria-label="Contacto r&#225;pido"'),
 ('>Call</a><a href="', '>Llamar</a><a href="'),
 ('>Get a free estimate <span', '>Pida su cotizaci&#243;n gratis <span'), ('>Call (954) 371-4879</a>', '>Llamar al (954) 371-4879</a>'),
 (f'<span>{REVIEWS} Google reviews</span>', f'<span>{REVIEWS} rese&#241;as en Google</span>'),
 ('>Free estimate</span>', '>Cotizaci&#243;n gratis</span>'), ('Takes a minute. We answer the same day. ', 'Toma un minuto. Respondemos el mismo d&#237;a. '),
 ('>Request an estimate <span', '>Pedir cotizaci&#243;n <span'), ('alt="Florida Fence Solution crew"', 'alt="Equipo de Florida Fence Solution"'),
 ('<span class="kicker">FAQ</span>', '<span class="kicker">Preguntas</span>'),
 ('<h3>Licensed and insured</h3><p>Family-owned, based in Hollywood, FL.</p>', '<h3>Licencia y seguro</h3><p>Empresa familiar con sede en Hollywood, FL.</p>'),
 ('<h3>Permits and HOA, handled</h3>', '<h3>Permisos y HOA, resueltos</h3>'),
 ('<h3>Our own crew</h3><p>No random subs. We clean up before we leave.</p>', '<h3>Nuestro propio equipo</h3><p>Sin subcontratistas. Dejamos todo limpio.</p>'),
 LIC,
]
def TR_CITY(n): return [
 ('Fence contractor &#183; ', 'Contratista de cercas &#183; '),
 (f'<h1>Fence company in {n}, FL <em>built for Florida weather.</em></h1>', f'<h1>Compa&#241;&#237;a de cercas en {n}, FL. <em>Hechas para el clima de Florida.</em></h1>'),
 (f'Fence installed by Florida Fence Solution in {n}, FL', f'Cerca instalada por Florida Fence Solution en {n}, FL'),
 (f'>Fences in {n}</span><h2>What we install in {n}</h2>', f'>Cercas en {n}</span><h2>Lo que instalamos en {n}</h2>'),
 ('Every job is measured, permitted and built by our own crew. Serving ', 'Cada trabajo lo mide, tramita y construye nuestro propio equipo. Atendemos '),
 (f'alt="White PVC privacy fence in {n}, FL"', f'alt="Cerca de privacidad de PVC blanca en {n}, FL"'),
 ('<span class="tag">Vinyl</span><h3>PVC vinyl fences</h3><p>Privacy without painting. Hose it off.</p>', '<span class="tag">Vinil</span><h3>Cercas de PVC (vinil)</h3><p>Privacidad sin pintar. Se limpia con manguera.</p>'),
 ('See catalog &#8594;', 'Ver cat&#225;logo &#8594;'),
 (f'alt="Horizontal wood fence in {n}, FL"', f'alt="Cerca de madera horizontal en {n}, FL"'),
 ('<span class="tag">Wood</span><h3>Wood fences</h3><p>Horizontal, board-on-board, shadowbox, stockade.</p>', '<span class="tag">Madera</span><h3>Cercas de madera</h3><p>Horizontal, board-on-board, shadowbox y stockade.</p>'),
 (f'alt="Black chain-link fence in {n}, FL"', f'alt="Cerca de cicl&#243;n negra en {n}, FL"'),
 ('<span class="tag">Coated steel</span><h3>Chain-link</h3><p>Black or galvanized security.</p>', '<span class="tag">Acero recubierto</span><h3>Cicl&#243;n (chain-link)</h3><p>Seguridad en negro o galvanizada.</p>'),
 ("<span class=\"tag\">Aluminum</span><h3>Aluminum &amp; Durafence</h3><p>Won't rust. Built for hurricane season.</p>", '<span class="tag">Aluminio</span><h3>Aluminio y Durafence</h3><p>No se oxida. Hecha para la temporada de huracanes.</p>'),
 (f'>Local know-how</span><h2>Fencing {n} properties the right way</h2>', f'>Experiencia local</span><h2>Cercas bien hechas para casas en {n}</h2>'),
 ('We handle the permit with the city, follow your HOA rules and build to Florida code, including pool barrier requirements. Free on-site estimates, written quotes and a final walkthrough with you.',
  'Tramitamos el permiso con la ciudad, seguimos las reglas de su HOA y construimos seg&#250;n el c&#243;digo de Florida, incluidas las barreras de piscina. Cotizaci&#243;n gratis en su propiedad, precio por escrito y revisi&#243;n final con usted.'),
 (f'<p>We file with {n} and build to code.</p>', f'<p>Tramitamos con {n} y construimos seg&#250;n el c&#243;digo.</p>'),
 (f'<summary>How much does a fence cost in {n}?</summary><p>It depends on material, height and length. We give you a free written estimate after measuring on site.</p>',
  f'<summary>&#191;Cu&#225;nto cuesta una cerca en {n}?</summary><p>Depende del material, la altura y el largo. Le damos una cotizaci&#243;n gratis por escrito despu&#233;s de medir en su propiedad.</p>'),
 (f'<h2>Fence questions in {n}</h2>', f'<h2>Preguntas sobre cercas en {n}</h2>'),
 (f'<h2>Get your {n} fence quote</h2>', f'<h2>Pida su cotizaci&#243;n de cerca en {n}</h2>'),
 ('>Nearby areas</span><h3 style="margin-bottom:12px">We also build fences in</h3>', '>Zonas cercanas</span><h3 style="margin-bottom:12px">Tambi&#233;n hacemos cercas en</h3>'),
 ('>Fence company in ', '>Cercas en '), ('>All of Broward County</a>', '>Todo el condado de Broward</a>')]
def TR_SVC(s): return [
 (f'{s["tag"]} fence {s.get("alt_verb", "installed")} by Florida Fence Solution in {s["area"]}', f'{s["name"]}: trabajo de Florida Fence Solution en {s["area"]}'),
 (f' by Florida Fence Solution in {s["area"]}"', f' por Florida Fence Solution en {s["area"]}"'),
 (f'<h2>{s["label"]} fence questions</h2>', f'<h2>{s["faqh"]}</h2>'),
 (f'<h2>Get your {s["label"].lower()} fence quote</h2>', f'<h2>{s["quoteh"]}</h2>'),
 ('>Pricing</span><h2>What affects the price</h2>', '>Precios</span><h2>Qu&#233; influye en el precio</h2>'),
 ('Every estimate is free and in writing, after we measure on site. No surprises: permit, materials, labor and cleanup are included in the quote.',
  'Toda cotizaci&#243;n es gratis y por escrito, despu&#233;s de medir en su propiedad. Sin sorpresas: el permiso, los materiales, la mano de obra y la limpieza van incluidos.'),
 ('<p>We file with your city and build to Florida code.</p>', '<p>Tramitamos con su ciudad y construimos seg&#250;n el c&#243;digo de Florida.</p>'),
 ('>More services</span><h3 style="margin-bottom:12px">We also install</h3>', '>M&#225;s servicios</span><h3 style="margin-bottom:12px">Tambi&#233;n instalamos</h3>'),
 ('>Areas we serve</h3>', '>D&#243;nde trabajamos</h3>')]
TR_PAGE = [
 ('alt="Fence installed by Florida Fence Solution in Broward County"', 'alt="Cerca instalada por Florida Fence Solution en el condado de Broward"'),
 ('<h2>Common questions</h2>', '<h2>Preguntas frecuentes</h2>'), ('<h2>Get your fence quote</h2>', '<h2>Pida su cotizaci&#243;n de cerca</h2>'),
 ('>Services</span><h3 style="margin-bottom:12px">Fences we install</h3>', '>Servicios</span><h3 style="margin-bottom:12px">Cercas que instalamos</h3>'),
 ('>Guides</h3><a href="/blog">Fence blog</a><a href="/fence-faq">Fence FAQ</a>', '>Gu&#237;as</h3><a href="/blog">Blog de cercas</a><a href="/fence-faq">Preguntas frecuentes</a>')]

LINKS = {f'href="/{en}"': f'href="/{es}"' for en, es in ES.items() if en}
LINKS.update({'href="/"': 'href="/es/inicio"', 'href="/#estimate"': 'href="/es/inicio#quote"', 'href="/#reviews"': 'href="/es/resenas"',
  'href="/#areas"': 'href="/es/areas-de-servicio"', 'href="/#catalog-pvc"': f'href="/{ES["vinyl-pvc-fence-installation"]}"',
  'href="/#catalog-wood"': f'href="/{ES["wood-fence-installation"]}"', 'href="/#catalog-chain-link"': f'href="/{ES["chain-link-fence-installation"]}"',
  'href="/#catalog-aluminum"': f'href="/{ES["aluminum-pool-fence-installation"]}"'})
USED = set()
ES_CSS = '''<style>
.fluid-engine:has(.ffs[lang=es]) .fe-block:has(.sqs-block-form) .sqs-block-content::before{content:"Pida su cotizaci\\F3n gratis"}
.fluid-engine:has(.ffs[lang=es]) .fe-block:has(.sqs-block-form) .form-wrapper::before{content:"Respondemos el mismo d\\ED a. We speak English."}
.fluid-engine:has(.ffs[lang=es]) .fe-block:has(.sqs-block-form) .sqs-block-content::after{content:"Sin spam. Sin compromiso."}
</style>'''
FORM_ES = '''<script>/* ffs-form-es: traduce solo el texto visible del formulario; los valores enviados no cambian */
(function(){var T={"Name":"Nombre","First Name":"Nombre","Last Name":"Apellido","Email":"Correo electrónico","Phone":"Teléfono","City":"Ciudad","Fence type":"Tipo de cerca","Project details (optional)":"Detalles del proyecto (opcional)","(required)":"(obligatorio)","Select an option":"Seleccione una opción","e.g. Weston":"ej. Weston","Aluminum":"Aluminio","PVC Vinyl":"PVC (vinil)","Wood (horizontal, board-on-board, shadowbox, stockade)":"Madera (horizontal, board-on-board, shadowbox, stockade)","Black Chain-Link":"Ciclón negro","Not sure yet":"Aún no sé","Get My Free Estimate":"Quiero mi cotización gratis","Submit":"Enviar","Thank you!":"¡Gracias! Le respondemos hoy mismo.","Country":"País"},
R=[[/^(.+) is required\\.?$/,function(m,a){return (T[a]||a)+" es obligatorio."}],[/^Email is not valid.*$/i,function(){return "El correo no es válido."}],[/^Phone number .*invalid.*$/i,function(){return "El teléfono no es válido."}]];
function tr(t){var k=t.trim();if(!k)return null;if(T[k])return t.replace(k,T[k]);for(var i=0;i<R.length;i++)if(R[i][0].test(k))return t.replace(k,k.replace(R[i][0],R[i][1]));return null}
function run(root){root.querySelectorAll(".sqs-block-form, .form-wrapper").forEach(function(f){var w=document.createTreeWalker(f,NodeFilter.SHOW_TEXT),n;while(n=w.nextNode()){var v=tr(n.nodeValue);if(v!==null&&v!==n.nodeValue)n.nodeValue=v}
f.querySelectorAll("[placeholder]").forEach(function(e){var v=tr(e.getAttribute("placeholder"));if(v)e.setAttribute("placeholder",v)});
f.querySelectorAll("input[type=submit][value]").forEach(function(e){var v=tr(e.value);if(v)e.value=v})})}
function go(){run(document);new MutationObserver(function(){run(document)}).observe(document.body,{childList:true,subtree:true,characterData:true})}
document.readyState=="loading"?document.addEventListener("DOMContentLoaded",go):go()})();</script>
'''
strip = lambda t: H.unescape(re.sub('<[^>]+>', '', t)).strip()

def es_finish(body, en_slug, extra=()):
    for a, b in TR:
        if a in body: USED.add(a); body = body.replace(a, b)
    for a, b in extra:
        assert a in body, (en_slug, a); body = body.replace(a, b)
    body = re.sub(r'https://wa\.me/19543714879\?text=[^"]*', WA_ES, body)
    for a, b in LINKS.items(): body = body.replace(a, b)
    body = body.replace('@@LANG@@', lang_switch('es', en_slug)).replace('@@EN@@', '/' + en_slug)
    if 'class="ffs" lang="es"' not in body: body = body.replace('<div class="ffs">', '<div class="ffs" lang="es">', 1)
    bad = [h for h in re.findall(r'href="(/[^"]*)"', body) if not h.startswith('/es') and h != '/' + en_slug]
    assert not bad, (en_slug, bad)
    assert body.count('<h1') == 1, (en_slug, 'h1')
    for w in ('Get a free', 'Google reviews', 'See catalog', 'Free estimate', 'Request an estimate', 'fence questions', 'We also', 'Hablamos', 'Common questions'):
        assert w not in body, (en_slug, w)
    html = (css + ES_CSS + '\n' + body).replace('loading="lazy"', 'loading="lazy" fetchpriority="low"').encode('ascii', 'xmlcharrefreplace').decode()
    assert html.count('<div') == html.count('</div'), en_slug
    return html

# ---------- JSON-LD (Page Header Code Injection) ----------
ADDR = {'@type': 'PostalAddress', 'streetAddress': '1331 N 70th Way', 'addressLocality': 'Hollywood', 'addressRegion': 'FL', 'postalCode': '33024', 'addressCountry': 'US'}
BIZ_ID = SITE + '/#business'
def biz(full=False):
    b = {'@type': 'HomeAndConstructionBusiness', '@id': BIZ_ID, 'name': 'Florida Fence Solution LLC', 'url': SITE + '/', 'telephone': '+1-954-371-4879', 'address': ADDR, 'knowsLanguage': ['en', 'es']}
    if full:
        b.update({'image': SITE + '/img/horizontal-louvered-pvc-fence-alley.webp', 'logo': SITE + '/img/logo.png', 'email': 'floresfloridafencing@gmail.com',
          'geo': {'@type': 'GeoCoordinates', 'latitude': 26.0213951, 'longitude': -80.2297613}, 'hasMap': 'https://maps.google.com/?cid=273622298774698385',
          'areaServed': [{'@type': 'AdministrativeArea', 'name': 'Condado de Broward, FL'}],
          'openingHoursSpecification': {'@type': 'OpeningHoursSpecification', 'dayOfWeek': ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'], 'opens': '08:00', 'closes': '18:00'},
          'makesOffer': [{'@type': 'Offer', 'itemOffered': {'@type': 'Service', 'name': n}} for n in
            ['Instalación de cercas de madera', 'Instalación de cercas de PVC (vinil)', 'Instalación de cercas de aluminio', 'Instalación de Durafence', 'Instalación de cercas de ciclón', 'Reparación de cercas']]})
    return b

def ld(en_slug, title, desc, name, html, kind='page', area=None, post=None):
    u = url(ES[en_slug]); g = [biz(en_slug == '')]
    crumbs = [('Inicio', url('es/inicio'))] + ([('Blog', url('es/blog'))] if kind == 'post' else []) + ([(name, u)] if en_slug else [])
    g.append({'@type': 'WebPage', '@id': u + '#webpage', 'url': u, 'name': title, 'description': desc, 'inLanguage': 'es',
              'about': {'@id': BIZ_ID}, 'breadcrumb': {'@id': u + '#breadcrumb'}})
    g.append({'@type': 'BreadcrumbList', '@id': u + '#breadcrumb', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': x} for i, (n, x) in enumerate(crumbs)]})
    if kind == 'service':
        g.append({'@type': 'Service', 'name': name, 'serviceType': name, 'url': u, 'provider': {'@id': BIZ_ID},
                  'areaServed': {'@type': 'City', 'name': area} if area else {'@type': 'AdministrativeArea', 'name': 'Condado de Broward, FL'}})
    if kind == 'post':
        g.append({'@type': 'BlogPosting', '@id': u + '#article', 'headline': name, 'description': desc, 'inLanguage': 'es', 'datePublished': '2026-12-14', 'dateModified': '2026-12-14',
                  'image': post, 'author': {'@id': BIZ_ID}, 'publisher': {'@id': BIZ_ID}, 'mainEntityOfPage': {'@id': u + '#webpage'}})
    qa = re.findall(r'<details><summary>(.*?)</summary><p>(.*?)</p></details>', html)
    if qa:
        g.append({'@type': 'FAQPage', '@id': u + '#faq', 'inLanguage': 'es', 'mainEntity': [{'@type': 'Question', 'name': strip(q), 'acceptedAnswer': {'@type': 'Answer', 'text': strip(a)}} for q, a in qa]})
    j = json.dumps({'@context': 'https://schema.org', '@graph': g}, ensure_ascii=False, indent=1).replace('</', '<\\/')
    json.loads(j)
    return hreflang(en_slug, 'es') + f'<script type="application/ld+json">\n{j}\n</script>\n' + FORM_ES

# ---------- build ----------
os.makedirs('es/head', exist_ok=True)
ES_META = []; BAD = []
def out(en_slug, html, head, nav, title, desc, kind):
    name = ES[en_slug][3:] or 'portada'
    if not (len(title) <= 60 and title.endswith('Florida Fence Solution')): BAD.append((len(title), title))
    if not (120 <= len(desc) <= 155 and desc.endswith('Florida Fence Solution.')): BAD.append((len(desc), desc))
    open(f'es/{name}.html', 'w').write(html); open(f'es/head/{name}.html', 'w').write(head)
    ES_META.append(dict(en='/' + en_slug if en_slug else '/new-home (/)', es='/' + ES[en_slug], kind=kind, nav=nav, title=title, desc=desc, file=f'squarespace/es/{name}.html', head=f'squarespace/es/head/{name}.html'))

def city_title(n):
    for t in (f'Compañía de Cercas en {n}, FL | Florida Fence Solution', f'Cercas en {n}, FL | Florida Fence Solution'):
        if len(t) <= 60: return t

# home (/es)
h = es_finish(es_page().replace('href="/#estimate"', 'href="#quote"'), '')
out('', h, ld('', HOME_ES['title'], HOME_ES['desc'], 'Inicio', h), HOME_ES['nav'], HOME_ES['title'], HOME_ES['desc'], 'home')
open('head/new-home.html', 'w').write(hreflang('', 'en'))

# cities
C_EN = C
C = [dict(c, **{k: (v() if k == 'more' else v) for k, v in CITIES_ES[c['slug']].items()}) for c in C_EN]
for c in C:
    sl = f'fence-company-{c["slug"]}-fl'; t = city_title(c['name'])
    h = es_finish(page(c).replace('href="/#estimate"', 'href="#quote"'), sl, TR_CITY(c['name']))
    out(sl, h, ld(sl, t, c['desc'], f'Compañía de cercas en {c["name"]}, FL', h, 'service', c['name'] + ', FL'), f'Cercas {c["name"]} (ES)', t, c['desc'], 'ciudad')

# services
S_ES = []
for s0 in S + L:
    x = SVC_ES[s0['slug']]
    s = dict(s0, **{k: v for k, v in x.items() if k != 'caps'}, ld='')
    assert len(x['caps']) == len(s0['gal']), s0['slug']
    s['gal'] = [(f, cap) for (f, _), cap in zip(s0['gal'], x['caps'])]
    S_ES.append(s)
    h = es_finish(spage(s).replace('href="/#estimate"', 'href="#quote"'), s['slug'], TR_SVC(s))
    area = 'Fort Lauderdale, FL' if 'fort-lauderdale' in s['slug'] else None
    out(s['slug'], h, ld(s['slug'], s['title'], s['desc'], strip(s['h1']), h, 'service', area), s['nav'], s['title'], s['desc'], 'servicio')

# pages, blog, posts
def svc_list_es():
    return ''.join(f'<li><a href="/{s["slug"]}">{s["name"]}</a>: {s["sub"]}</li>' for s in S_ES if s['slug'] in [x['slug'] for x in S])
def gal_es():
    return ''.join(f'<figure class="slide"><a href="/{s["slug"]}"><img src="{CAT}{s["gal"][0][0]}-sm.webp" alt="{s["name"]}, trabajo de Florida Fence Solution" loading="lazy" decoding="async" width="640" height="480"></a><figcaption>{s["name"]}</figcaption></figure>' for s in S_ES if s['slug'] in [x['slug'] for x in S])
P_EN = {p['slug']: p for p in PAGES}
POSTS_X = [dict(q, **POSTS_ES[q['slug']], kicker=f'{POSTS_ES[q["slug"]]["tag"]} &#183; Gu&#237;a de cercas') for q in POSTS]
BLOG_X = dict(BLOG, **BLOG_ES, body='<div class="posts">' + ''.join(f'<a class="post-card" href="/{q["slug"]}"><span class="kicker">{q["tag"]}</span><h3>{strip(q["h1"])}</h3><p>{q["sub"]}</p><span class="meta">{FECHA}</span></a>' for q in POSTS_X) + '</div>')
for p in [dict(P_EN[k], **v) for k, v in PAGES_ES.items()] + [BLOG_X] + POSTS_X:
    post = p['slug'] in POSTS_ES
    by = f'<p class="meta">Por Florida Fence Solution &#183; {FECHA}</p>' if post else ''
    h = es_finish(gpage(p, by), p['slug'], TR_PAGE)
    img_url = f'{B}{IMG[p["hero"]]}.webp'
    out(p['slug'], h, ld(p['slug'], p['title'], p['desc'], strip(p['h1']).rstrip('.'), h, 'post' if post else 'page', post=img_url),
        p['nav'], p['title'], p['desc'], 'artículo' if post else 'página')
C = C_EN

assert not BAD, '\n'.join(map(str, BAD))
unused = [a for a, _ in TR if a not in USED]
assert not unused, unused
assert len(ES_META) == len(ES), (len(ES_META), len(ES))
json.dump(ES_META, open('es/meta.json', 'w'), indent=1, ensure_ascii=False)
print('es', len(ES_META), 'pages')

# ---------- paste guide ----------
EN_FILES = [('/new-home (portada, se ve en /)', 'block-a.html + block-a2.html + block-b.html (los 3 bloques de la portada)', 'head/new-home.html')]
EN_FILES += [(f'/fence-company-{c["slug"]}-fl', f'cities/{c["slug"]}.html', f'head/fence-company-{c["slug"]}-fl.html') for c in C_EN]
EN_FILES += [(f'/{s["slug"]}', f'services/{s["slug"]}.html', f'head/{s["slug"]}.html') for s in S + L]
EN_FILES += [(f'/{p["slug"]}', f'pages/{p["slug"]}.html', f'head/{p["slug"]}.html') for p in PAGES + [BLOG] + POSTS]
g = [f'''# Florida Fence · sitio en español + reseñas en {REVIEWS} (14 dic 2026)

Generado por `python3 squarespace/build.py && python3 squarespace/cities.py` (cities.py también corre services.py, pages.py y es.py).
Textos en español: `squarespace/es_text.py`. Conteo de reseñas y mapa de URLs inglés↔español: `squarespace/brand.py` (`REVIEWS = {REVIEWS}`).
No se toca GTM/GA4: ningún bloque ni snippet de esta guía los incluye.

## 0. Antes de empezar (5 min)
1. **Slugs con `/`:** crea primero `/es/cercas-de-pvc` (paso 2). Si Squarespace no acepta la barra en el slug, para y avisa: hay que regenerar con slugs tipo `es-cercas-de-pvc` (se cambia solo en `brand.py`).
2. **Code Injection por página:** Page Settings → Advanced → **Page Header Code Injection** debe existir en el plan. Si no aparece, avisa (sin eso no hay hreflang ni JSON-LD en español).
3. Squarespace ya pone el `<link rel="canonical">` propio de cada página: **no** lo agregues a mano. Los snippets solo traen hreflang, `og:locale` y JSON-LD.

## 1. Portada en español: /cercas-en-broward pasa a ser /es
Decisión: no se crea otra página. La página que ya existe (con su bloque de formulario) cambia de slug a `es` y se vuelve la portada española, pareja de `/` en hreflang. La URL vieja redirige con 301.
1. Pages → *Cercas en Broward (ES)* → Settings → General: título de navegación `Inicio (ES)`, URL slug `es`.
2. SEO: título y descripción de la tabla de abajo (fila `/es`).
3. Edita la página → bloque de código → selecciona todo → pega `squarespace/es/portada.html` → Save.
4. Advanced → Page Header Code Injection: pega `squarespace/es/head/portada.html`.
5. Settings → Developer Tools → **URL Mappings**, agrega esta línea y guarda:
```
/cercas-en-broward -> /es 301
```
6. Google Ads: cambia la URL final de los anuncios en español de `/cercas-en-broward` a `https://www.floridafencesolution.com/es` (la redirección los cubre mientras tanto).

## 2. Páginas nuevas en español (25)
Para cada fila, en este orden:
1. Duplica la página inglesa de la columna **Inglés** (Pages → ⋯ → Duplicate). Así se conserva el bloque de formulario y el diseño. Déjala en **Not Linked**.
2. Settings → General: título de navegación y **URL slug** (sin la barra inicial; ej. `es/cercas-de-pvc`).
3. Settings → SEO: SEO title y SEO description exactos.
4. Edita → bloque de código → reemplaza todo con el archivo **Bloque**. Si la página tiene formulario, puedes traducir sus etiquetas en el propio bloque de formulario; el título y el aviso ya salen en español por CSS.
5. Advanced → Page Header Code Injection: borra lo que haya copiado el duplicado y pega el archivo **Head**.
6. Activa la página (Enable) y guarda.

Orden sugerido: servicios → ciudades → páginas → blog → artículos (así los enlaces internos ya existen cuando publicas cada grupo).
''']
order = {'servicio': 0, 'ciudad': 1, 'página': 2, 'artículo': 4}
rows = sorted([m for m in ES_META if m['kind'] != 'home'], key=lambda m: (3 if m['es'] == '/es/blog' else order[m['kind']]))
home = next(m for m in ES_META if m['kind'] == 'home')
for i, m in enumerate([home] + rows):
    g.append(f'''
### {i}. `{m['es']}`{'  (paso 1)' if m['kind'] == 'home' else ''}
- Inglés: `{m['en']}`
- Título de navegación: `{m['nav']}`
- URL slug: `{m['es'][1:]}`
- SEO title ({len(m['title'])}): `{m['title']}`
- SEO description ({len(m['desc'])}):
```
{m['desc']}
```
- Bloque: `{m['file']}`
- Head (Page Header Code Injection): `{m['head']}`
''')
g.append(f'''
## 3. Volver a pegar las {len(EN_FILES)} páginas en inglés
Todas cambiaron: el botón EN | ES en el encabezado (lleva a la misma página en español), el enlace "En español" del pie y {REVIEWS} reseñas en vez de 17 (donde aparece el conteo).
Hazlo **después** del paso 2, para que el botón ES no lleve a una página que no existe. En cada una: bloque de código → reemplazar todo → Save; y en Page Header Code Injection **agrega al final** (no borres lo que haya) el snippet de la columna Head. Título y descripción SEO no cambian.

| Página | Bloque | Head |
|---|---|---|
''' + '\n'.join(f'| `{a}` | `squarespace/{b}` | `squarespace/{c}` |' for a, b, c in EN_FILES) + f'''

## 4. Sitemap e indexación
Squarespace regenera `/sitemap.xml` solo. Al activar las páginas aparecerán las {len(ES_META) - 1} URLs nuevas `/es/...` más `/es`, y desaparecerá `/cercas-en-broward`.
No marques ninguna página española como "Hide from search engines".
Después de publicar: Search Console → Sitemaps → reenviar `sitemap.xml`; URL Inspection → Request indexing para `/es`, `/es/cercas-de-pvc`, `/es/cercas-de-aluminio` y `/es/compania-de-cercas-hollywood-fl`.
Prueba 2 o 3 URLs en https://search.google.com/test/rich-results (deben salir FAQ, Breadcrumbs y, en artículos, Article).

## 5. Revisión rápida
- En `/fence-repair`, el botón ES lleva a `/es/reparacion-de-cercas`, y su EN vuelve a `/fence-repair`.
- Ver código fuente de una página española: 3 líneas `hreflang` (en, es, x-default) y un solo canonical (el de Squarespace).
- Squarespace mantiene `<html lang="en-US">` en todo el sitio; el contenido español va dentro de `<div class="ffs" lang="es">`, que es lo que leen buscadores y lectores de pantalla.
''')
open('PASTE-es-2026-12-14.md', 'w').write(''.join(g))
