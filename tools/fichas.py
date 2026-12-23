#!/usr/bin/env python3
"""Genera una página (ficha) por cada traducción terminada: juegos/<slug>.html

Lo traducido, las notas, las novedades de versión, el enlace de descarga, la plataforma
y la versión se sacan de las tarjetas de index.html (no hay que copiarlos a mano).
La sinopsis, el resumen y los datos del juego están en tools/fichas.json.
Las capturas son img/<slug>-1.webp, -2… (las que existan).

También añade a cada tarjeta de index.html el enlace «Ver ficha» y actualiza sitemap.xml.
Uso:  python3 tools/fichas.py
"""
import html, json, os, re, sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WEB = 'https://lemulte.github.io'
os.chdir(RAIZ)

datos = json.load(open('tools/fichas.json', encoding='utf-8'))
index = open('index.html', encoding='utf-8').read()


def limpiar(t):
    return html.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', t))).strip()


def esc(t):
    return html.escape(t, quote=True)


# --- Leer tarjetas -----------------------------------------------------------------------
tarjetas = []
inicio_com = index.find('★ Pedidos por la comunidad')
fin_com = index.find('class="project-subgroup"', inicio_com + 10)
for m in re.finditer(r'<article class="project-card".*?</article>', index, re.S):
    c = m.group(0)
    slug = re.search(r'data-img="([^"]+)"', c).group(1)
    src = re.search(r'data-src="([^"]+)"', c)
    titulo = limpiar(re.search(r'<h3>(.*?)</h3>', c, re.S).group(1))
    plataforma = limpiar(re.search(r'<span class="platform">(.*?)</span>', c).group(1))
    linea = re.search(r'</h3><p>(.*?)</p>', c, re.S).group(1)
    linea = re.sub(r'\s*·\s*<b class="improved">¡Nuevo!</b>', '', linea)
    version = limpiar(linea).replace('Traducción al castellano · ', '')
    descarga = re.search(r'<div class="project-links">.*?<a href="([^"]+)" target="_blank"', c, re.S).group(1)
    detalles = re.findall(r'<details class="translated( changes)?"><summary>(.*?)</summary>(.*?)</details>', c, re.S)
    comunidad = inicio_com < m.start() < (fin_com if fin_com > 0 else len(index))
    tarjetas.append(dict(slug=slug, src=src.group(1) if src else '', titulo=titulo, plataforma=plataforma,
                         version=version, descarga=descarga, detalles=detalles, comunidad=comunidad))

faltan = [t['slug'] for t in tarjetas if t['slug'] not in datos]
if faltan:
    sys.exit('Faltan datos en tools/fichas.json para: ' + ', '.join(faltan))


def portada(t):
    for ext in ('jpg', 'png', 'webp'):
        if os.path.exists(f"img/{t['slug']}.{ext}"):
            return f"../img/{t['slug']}.{ext}", f"{WEB}/img/{t['slug']}.{ext}"
    return t['src'], t['src']


def capturas(slug):
    fotos, n = [], 1
    while True:
        f = next((f"img/{slug}-{n}.{e}" for e in ('webp', 'jpg', 'png') if os.path.exists(f"img/{slug}-{n}.{e}")), None)
        if not f:
            return fotos
        fotos.append(f)
        n += 1


def num_version(v):
    m = re.search(r'(?:Versión\s*|v)([\d.]+(?:\s*V\d+)?)', v)
    return m.group(1) if m else v


CABECERA = '''  <header class="site-header">
    <a class="brand" href="../index.html" aria-label="Lemulte, inicio">
      <img class="brand-logo" src="../img/logo-128.webp" alt="" width="44" height="44">
      <span class="brand-name">LEMULTE<span>TRADUCCIONES</span></span>
    </a>
    <button class="menu-toggle" aria-label="Abrir menú" aria-expanded="false">☰</button>
    <nav class="nav">
      <a href="../index.html#traducciones">Traducciones</a>
      <a href="../index.html#en-desarrollo">En desarrollo</a>
      <a href="../index.html#pendientes">Pendientes</a>
      <a href="../index.html#sobre-mi">Sobre Lemulte</a>
      <a href="../index.html#contacto">Contacto</a>
      <a class="nav-support" href="https://ko-fi.com/lemulte" target="_blank" rel="noopener">Apoyar el proyecto ↗</a>
    </nav>
  </header>'''

PIE = '''  <footer class="footer">
    <a class="brand" href="../index.html"><img class="brand-logo" src="../img/logo-128.webp" alt="" width="44" height="44"><span class="brand-name">LEMULTE<span>TRADUCCIONES</span></span></a>
    <p>Traducciones de videojuegos al castellano.</p>
    <div class="footer-links"><a href="https://www.instagram.com/lemulte/" target="_blank" rel="noopener">Instagram ↗</a><a href="https://x.com/Lemulte" target="_blank" rel="noopener">X ↗</a><a href="https://www.facebook.com/Lemulte" target="_blank" rel="noopener">Facebook ↗</a><a href="https://ko-fi.com/lemulte" target="_blank" rel="noopener">Ko-fi ↗</a></div>
    <small>© 2026 Lemulte. Traducción hecha por fans, gratuita y sin ánimo de lucro, sin afiliación oficial con los titulares del juego. Necesitas tu propia copia original del juego.</small>
  </footer>'''


def ficha(t):
    d = datos[t['slug']]
    img_rel, img_abs = portada(t)
    fotos = capturas(t['slug'])
    ver = num_version(t['version'])
    url = f"{WEB}/juegos/{t['slug']}.html"
    titulo = t['titulo']
    desc = d['resumen']

    # Qué está traducido / sin traducir / novedades
    tradu_html, notas_html, cambios_html = '', '', ''
    for cambios, resumen, cuerpo in t['detalles']:
        if cambios:
            cambios_html += f'<h3>{resumen}</h3>{cuerpo}'
            continue
        notas = re.findall(r'<p class="translated-note">.*?</p>', cuerpo, re.S)
        cuerpo_sin = re.sub(r'<p class="translated-note">.*?</p>', '', cuerpo, flags=re.S)
        tradu_html += cuerpo_sin
        notas_html += ''.join(notas)

    historial = []
    if not cambios_html and d.get('cambios'):  # cambios cortos que solo salen en la ficha (fichas.json)
        cambios_html = '<ul>' + ''.join(f'<li>{esc(x)}</li>' for x in d['cambios']) + '</ul>'
    if cambios_html:
        historial.append(f'<div class="version-item actual"><div class="version-tag">{esc(ver)} · actual</div><div class="version-body">{cambios_html}</div></div>')
        historial.append('<div class="version-item"><div class="version-tag">Versión anterior</div><div class="version-body"><p>Primera versión publicada del parche.</p></div></div>')
    else:
        fecha = f' el {d["fecha"]}' if d.get('fecha') else ''
        historial.append(f'<div class="version-item actual"><div class="version-tag">{esc(ver)} · actual</div><div class="version-body"><p>Versión publicada{fecha}. {"" if ver.startswith("1.0") else "Mejora la versión anterior del parche."}</p></div></div>')
        if not ver.startswith('1.0'):
            historial.append('<div class="version-item"><div class="version-tag">1.0</div><div class="version-body"><p>Primera versión publicada del parche.</p></div></div>')

    datos_juego = [('Género', d.get('genero')), ('Desarrolla', d.get('desarrolla')), ('Distribuye', d.get('distribuye')),
                   ('Lanzamiento', d.get('lanzamiento')), ('Plataforma', t['plataforma'].title().replace('Pc', 'PC').replace('Gog', 'GOG').replace('Playstation', 'PlayStation'))]
    datos_html = ''.join(f'<div><dt>{k}</dt><dd>{esc(v)}</dd></div>' for k, v in datos_juego if v)
    if d.get('steam'):
        datos_html += f'<div><dt>Tienda</dt><dd><a href="https://store.steampowered.com/app/{d["steam"]}/" target="_blank" rel="noopener">Ver en Steam ↗</a></dd></div>'

    tira = [('Idioma', 'Inglés → Castellano'), ('Plataforma', t['plataforma']), ('Versión', ver),
            ('Publicada', d.get('fecha')), ('Estado', '100 % · Terminada')]
    tira_html = ''.join(f'<div><span>{k}</span><b>{esc(v)}</b></div>' for k, v in tira if v)

    galeria = ''.join(f'<button class="shot" data-i="{i}" aria-label="Ver captura {i + 1}"><img src="../{f}" alt="{esc(titulo)} en castellano — captura {i + 1}" loading="lazy"></button>'
                      for i, f in enumerate(fotos))
    error_url = '../index.html?motivo=error&juego=' + html.escape(re.sub(r'\s+', '+', titulo)) + '#contacto'
    comunidad = '<span class="pill pill-star">★ Pedido por la comunidad</span>' if t['comunidad'] else ''
    sinopsis = ''.join(f'<p>{esc(p)}</p>' for p in d['sinopsis'])
    seccion_galeria = f'''
    <section class="ficha-section" id="capturas">
      <h2>Capturas <em>en castellano</em></h2>
      <div class="shots">{galeria}</div>
    </section>''' if fotos else ''
    notas_bloque = f'<div class="ficha-notes"><h3>Lo que se deja sin traducir a propósito</h3>{notas_html}</div>' if notas_html else ''
    ld = json.dumps({"@context": "https://schema.org", "@type": "VideoGame", "name": titulo, "url": url, "image": img_abs,
                     "inLanguage": "es", "description": desc, "author": {"@type": "Person", "name": "Lemulte"}}, ensure_ascii=False)

    return f'''<!doctype html>
<html lang="es">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="theme-color" content="#0b0b0d">
  <title>{esc(titulo)} en castellano — Traducción de Lemulte</title>
  <meta name="description" content="{esc(desc)}">
  <link rel="canonical" href="{url}">
  <link rel="icon" href="../favicon.png" type="image/png">
  <link rel="apple-touch-icon" href="../apple-touch-icon.png">
  <meta property="og:type" content="article">
  <meta property="og:url" content="{url}">
  <meta property="og:site_name" content="Lemulte Traducciones">
  <meta property="og:title" content="{esc(titulo)} — Traducción al castellano">
  <meta property="og:description" content="{esc(desc)}">
  <meta property="og:image" content="{esc(img_abs)}">
  <meta property="og:locale" content="es_ES">
  <meta name="twitter:card" content="summary_large_image">
  <script type="application/ld+json">{ld}</script>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@600;700;800&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="../styles.css">
</head>
<body class="ficha-page">
  <!-- Página generada con tools/fichas.py: no editar a mano (se sobrescribe). -->
  <div class="ambient ambient-one"></div><div class="ambient ambient-two"></div>
{CABECERA}

  <main>
    <a class="ficha-back" href="../index.html#traducciones">← Volver a las traducciones</a>
    <section class="ficha-hero">
      <div class="ficha-hero-bg" style="background-image:url('{esc(img_rel)}')"></div>
      <div class="ficha-hero-copy">
        <div class="eyebrow"><span class="pulse"></span> TRADUCCIÓN AL CASTELLANO</div>
        <h1>{esc(titulo)}</h1>
        <div class="ficha-pills"><span class="pill">{esc(t['plataforma'])}</span><span class="pill">{esc(t['version'])}</span><span class="pill pill-ok">● Terminada</span>{comunidad}</div>
        <p class="ficha-lead">{esc(desc)}</p>
        <div class="hero-actions">
          <a class="button button-primary" href="{esc(t['descarga'])}" target="_blank" rel="noopener">Descargar parche ↗</a>
          {'<a class="button button-quiet" href="#capturas">Ver capturas ↓</a>' if fotos else ''}
          <a class="button button-quiet" href="{error_url}">Avisar de un error</a>
        </div>
      </div>
      <figure class="ficha-cover"><img src="{esc(img_rel)}" alt="Portada de {esc(titulo)}"></figure>
    </section>

    <div class="ficha-strip">{tira_html}</div>

    <section class="ficha-section ficha-two">
      <div>
        <h2>De qué <em>va</em></h2>
        <div class="ficha-text">{sinopsis}</div>
      </div>
      <aside class="ficha-box"><h3>Ficha del juego</h3><dl>{datos_html}</dl></aside>
    </section>

    <section class="ficha-section">
      <h2>La <em>traducción</em></h2>
      <div class="ficha-two ficha-two-even">
        <div class="ficha-list"><h3>Qué está traducido</h3>{tradu_html}</div>
        <div>{notas_bloque}<div class="ficha-notes ficha-notes-soft"><h3>Para jugar</h3><p>Necesitas tu propia copia original del juego. El parche se descarga gratis desde Mediafire y dentro incluye sus instrucciones.</p><p>¿Has visto algún fallo? <a href="{error_url}">Avísame desde el formulario de contacto</a> y lo corrijo en la siguiente versión.</p></div></div>
      </div>
    </section>

    <section class="ficha-section">
      <h2>Historial de <em>versiones</em></h2>
      <div class="versions">{''.join(historial)}</div>
    </section>
{seccion_galeria}
  </main>

{PIE}
  <script src="../ficha.js"></script>
</body>
</html>
'''


os.makedirs('juegos', exist_ok=True)
for t in tarjetas:
    open(f"juegos/{t['slug']}.html", 'w', encoding='utf-8').write(ficha(t))

# Enlace «Ver ficha» en cada tarjeta y título enlazado (idempotente)
def enlazar(m):
    c = m.group(0)
    slug = re.search(r'data-img="([^"]+)"', c).group(1)
    href = f'juegos/{slug}.html'
    c = re.sub(r'<h3>(?!<a)(.*?)</h3>', lambda h: f'<h3><a href="{href}">{h.group(1)}</a></h3>', c, count=1, flags=re.S)
    if 'class="ficha-link"' not in c:
        c = c.replace('<div class="project-links">', f'<div class="project-links"><a class="ficha-link" href="{href}">Ver ficha →</a>', 1)
    return c

nuevo = re.sub(r'<article class="project-card".*?</article>', enlazar, index, flags=re.S)
open('index.html', 'w', encoding='utf-8').write(nuevo)

# sitemap
urls = [f'{WEB}/'] + [f"{WEB}/juegos/{t['slug']}.html" for t in tarjetas]
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + \
     ''.join(f'  <url><loc>{u}</loc></url>\n' for u in urls) + '</urlset>\n'
open('sitemap.xml', 'w', encoding='utf-8').write(sm)
print(f'{len(tarjetas)} fichas generadas en juegos/')
