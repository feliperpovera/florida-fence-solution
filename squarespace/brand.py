# Shared business facts and the English <-> Spanish page map. Used by build.py and cities.py (and the files it runs).
REVIEWS = 24          # Google reviews (checked 14 Dec 2026). Change here, then rerun build.py and cities.py.
RATING = '5.0'
SITE = 'https://www.floridafencesolution.com'

# English slug ('' = home, served from /new-home) -> Spanish slug
ES = {
 '': 'es/inicio',
 'vinyl-pvc-fence-installation': 'es/cercas-de-pvc',
 'aluminum-pool-fence-installation': 'es/cercas-de-aluminio',
 'wood-fence-installation': 'es/cercas-de-madera',
 'chain-link-fence-installation': 'es/cercas-de-ciclon',
 'fence-repair': 'es/reparacion-de-cercas',
 'fence-repair-fort-lauderdale-fl': 'es/reparacion-de-cercas-fort-lauderdale-fl',
 **{f'fence-company-{c}-fl': f'es/compania-de-cercas-{c}-fl' for c in
    ['hollywood', 'fort-lauderdale', 'pembroke-pines', 'miramar', 'davie', 'weston', 'coral-springs', 'plantation']},
 'residential-fence-solutions': 'es/cercas-residenciales',
 'fence-company-reviews': 'es/resenas',
 'fence-installation-process': 'es/proceso-de-instalacion',
 'service-areas': 'es/areas-de-servicio',
 'fence-faq': 'es/preguntas-frecuentes',
 'blog': 'es/blog',
 'how-to-clean-a-fence-in-florida': 'es/como-limpiar-una-cerca-en-florida',
 'fence-permit-broward-county': 'es/permiso-de-cerca-en-broward',
 'best-hurricane-fence-south-florida': 'es/mejor-cerca-para-huracanes-en-florida',
 'wood-vs-vinyl-vs-aluminum-fence-florida': 'es/cerca-de-madera-pvc-o-aluminio',
 'pool-fence-requirements-florida': 'es/requisitos-cerca-de-piscina-florida',
}

def url(slug):
    return f'{SITE}/{slug}'.rstrip('/') + ('/' if not slug else '')

def lang_switch(lang, en_slug):
    """EN | ES pill for the header. Links to the same page in the other language."""
    if lang == 'en':
        return (f'<span class="lang" role="group" aria-label="Language"><span class="on" aria-current="true">EN</span>'
                f'<a href="/{ES[en_slug]}" lang="es" hreflang="es" aria-label="Ver esta p&#225;gina en espa&#241;ol">ES</a></span>')
    return (f'<span class="lang" role="group" aria-label="Idioma"><a href="/{en_slug}" lang="en" hreflang="en" aria-label="View this page in English">EN</a>'
            f'<span class="on" aria-current="true">ES</span></span>')

OG = 'https://feliperpovera.github.io/florida-fence-solution/img/og-logo.jpg'
OG_IMG = (f'<meta property="og:image" content="{OG}">\n<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">\n'
          f'<meta name="twitter:image" content="{OG}">\n')
def hreflang(en_slug, lang):
    en, es = url(en_slug), url(ES[en_slug])
    loc, alt = ('en_US', 'es_US') if lang == 'en' else ('es_US', 'en_US')
    return (f'<link rel="alternate" hreflang="en" href="{en}">\n<link rel="alternate" hreflang="es" href="{es}">\n'
            f'<link rel="alternate" hreflang="x-default" href="{en}">\n'
            f'<meta property="og:locale" content="{loc}">\n<meta property="og:locale:alternate" content="{alt}">\n'
            + ('' if (en_slug, lang) == ('', 'en') else OG_IMG)  # the English home already gets its image from Squarespace
            + ("<script>document.documentElement.lang='es'</script>\n" if lang == 'es' else ''))  # Squarespace fixes lang=en-US site-wide

# CSS for the pill as links (index.html styles it for buttons)
LANG_CSS = ('.ffs .lang a,.ffs .lang span.on{color:#fff;padding:6px 11px;border-radius:999px;font:700 .78rem var(--f);letter-spacing:.04em;min-width:38px;min-height:32px;display:inline-grid;place-items:center;text-decoration:none}'
            '.ffs .lang a:hover{background:rgba(255,255,255,.2)}.ffs .lang span.on{background:#fff;color:var(--dark)}'
            '@media (max-width:400px){.ffs .logo img{height:30px;width:auto}.ffs .h-right{gap:4px}.ffs .lang a,.ffs .lang span.on{min-width:30px;padding:6px 6px}.ffs .h-right .btn{padding:8px 10px;white-space:nowrap}}')
