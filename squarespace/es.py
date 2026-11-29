# Spanish landing page for Spanish-language Google Ads. Run via cities.py (uses css, img, table, B, C).
ES_SLUG = 'cercas-en-broward'
TEL = '+19543714879'; TEL_TXT = '(954) 371-4879'
WA_ES = 'https://wa.me/19543714879?text=Hola%2C%20quiero%20una%20cotizaci%C3%B3n%20gratis%20para%20una%20cerca.'
CAT = B + 'img/catalog/'

HEAD_ES = f'''<header class="site-header"><div class="wrap"><a class="logo" href="/{ES_SLUG}" aria-label="Florida Fence Solution, inicio en espa&#241;ol"><img src="{B}img/logo.png" alt="Florida Fence Solution" width="69" height="44"></a>
<nav aria-label="Principal"><ul><li><a href="#cercas">Cercas</a></li><li><a href="#proceso">Proceso</a></li><li><a href="#areas">&#193;reas</a></li><li><a href="#faq">Preguntas</a></li><li><a href="/" lang="en">English</a></li></ul></nav>
<div class="h-right">{HCALL.replace('>Call<', '>Llamar<')}<a class="btn btn-accent" href="#quote">Cotizaci&#243;n gratis</a></div></div></header>'''

FOOT_ES = f'''<div class="ffs-foot"><div class="wrap">
<div><a class="logo" href="/{ES_SLUG}" aria-label="Volver al inicio"><img src="{B}img/logo.png" alt="Florida Fence Solution" width="69" height="44" loading="lazy" decoding="async"></a><p>Contratista familiar de cercas en el condado de Broward, FL.<br>1331 N 70th Way, Hollywood, FL 33024. We speak English.</p></div>
<div><h4>Contacto</h4><a href="tel:{TEL}">{TEL_TXT}</a><a href="{WA_ES}" target="_blank" rel="noopener">WhatsApp</a><a href="mailto:floresfloridafencing@gmail.com">Correo</a><a href="/" lang="en">English site</a></div>
<div><h4>Cercas</h4><a href="/vinyl-pvc-fence-installation" lang="en">PVC / vinilo</a><a href="/aluminum-pool-fence-installation" lang="en">Metal y aluminio</a><a href="/wood-fence-installation" lang="en">Madera</a><a href="/chain-link-fence-installation" lang="en">Cicl&#243;n</a><a href="/fence-repair" lang="en">Reparaci&#243;n</a></div>
<div><h4>Horario</h4><p>Lun&#8211;S&#225;b<br>8 AM&#8211;6 PM</p></div>
<div class="copy">&#169; 2026 Florida Fence Solution LLC</div></div></div>
<a class="wa-float" href="{WA_ES}" target="_blank" rel="noopener" aria-label="Escribir por WhatsApp"><svg width="30" height="30" viewBox="0 0 32 32" fill="currentColor" aria-hidden="true"><path d="M16 3C8.8 3 3 8.7 3 15.8c0 2.3.6 4.5 1.8 6.5L3 29l6.9-1.8c1.9 1 4 1.6 6.1 1.6 7.2 0 13-5.7 13-12.8S23.2 3 16 3z"/></svg></a>
<nav class="mobile-bar" aria-label="Contacto r&#225;pido"><a href="tel:{TEL}">Llamar</a><a href="{WA_ES}" target="_blank" rel="noopener">WhatsApp</a></nav>'''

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
    cities = ''.join(f'<a href="/fence-company-{c["slug"]}-fl" lang="en">{c["name"]}</a>' for c in C)
    hero = img('pvc', eager=True).replace('alt=""', 'alt="Cerca de PVC instalada por Florida Fence Solution en Broward"')
    return f'''<div class="ffs" lang="es">
{HEAD_ES}
<section class="hero city-hero">{hero}
<div class="wrap"><div class="hero-copy">
<span class="kicker">Contratista de cercas &#183; Condado de Broward, FL</span>
<h1>Compa&#241;&#237;a de cercas en Broward, <em>hablamos espa&#241;ol.</em></h1>
<p class="sub">Cercas de PVC, metal, aluminio, madera y cicl&#243;n para casas y negocios. Medimos, sacamos el permiso e instalamos con nuestro propio equipo.</p>
<div class="ctas"><a class="btn btn-accent" href="#quote">Pida su cotizaci&#243;n gratis <span class="arr" aria-hidden="true">&#8594;</span></a><a class="btn btn-glass" href="tel:{TEL}">Llamar {TEL_TXT}</a></div>
<a class="rating" href="/#reviews"><b>5.0</b><span class="stars" aria-hidden="true">&#9733;&#9733;&#9733;&#9733;&#9733;</span><span>Rese&#241;as en Google</span></a>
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
<h3>Cercas de PVC</h3><p>No se pintan, no se pudren y se limpian con manguera. Las instalamos en blanco o beige, de privacidad, horizontales, tipo persiana y shadowbox, con puertas sencillas o dobles. <a href="/vinyl-pvc-fence-installation" lang="en">Ver PVC</a>.</p>
<h3>Cercas de metal y aluminio</h3><p>El aluminio no se oxida, por eso es la opci&#243;n cerca del mar y de los canales. Hacemos cercas de aluminio de 4 pies en negro o blanco, de listones horizontales, puertas de metal y paneles de l&#225;mina de metal Durafence para privacidad total. <a href="/aluminum-pool-fence-installation" lang="en">Ver metal y aluminio</a>.</p>
<h3>Cercas de madera</h3><p>Pino tratado, horizontal, board-on-board, shadowbox o estilo rancho, con los postes en concreto. <a href="/wood-fence-installation" lang="en">Ver madera</a>.</p>
<h3>Cerca cicl&#243;n</h3><p>Malla de alambre galvanizada o negra, con listones de privacidad si quiere tapar la vista. <a href="/chain-link-fence-installation" lang="en">Ver cicl&#243;n</a>.</p>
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
<div class="near"><span class="kicker">D&#243;nde trabajamos</span><h3 style="margin-bottom:12px">Todo el condado de Broward</h3>{cities}<a href="/service-areas" lang="en">Otras ciudades</a></div>
</div></section>

{FOOT_ES}
</div>'''

# Spanish labels for the native English form block (Squarespace Basic has no per-form translation on copies).
ES_CSS = '''<style>
.fluid-engine:has(.ffs[lang=es]) .fe-block:has(.sqs-block-form) .sqs-block-content::before{content:"Pida su cotizaci\\F3n gratis"}
.fluid-engine:has(.ffs[lang=es]) .fe-block:has(.sqs-block-form) .form-wrapper::before{content:"Respondemos el mismo d\\ED a. We speak English."}
</style>'''

html = (css + ES_CSS + '\n' + es_page()).replace('loading="lazy"', 'loading="lazy" fetchpriority="low"').encode('ascii', 'xmlcharrefreplace').decode()
assert html.count('<div') == html.count('</div'), 'es'
open('pages/' + ES_SLUG + '.html', 'w').write(html)
meta = json.load(open('pages/meta.json'))
meta = [m for m in meta if m['slug'] != ES_SLUG] + [dict(slug=ES_SLUG, nav='Cercas en Broward (ES)',
    title='Compañía de Cercas en Broward, FL | Florida Fence Solution',
    desc='Cercas de PVC, metal, aluminio, madera y ciclón en Broward. Permisos y HOA incluidos. Hablamos español. Cotización gratis: (954) 371-4879.')]
json.dump(meta, open('pages/meta.json', 'w'), indent=1, ensure_ascii=False)
print('es', len(html))
