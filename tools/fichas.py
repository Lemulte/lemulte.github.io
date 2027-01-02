#!/usr/bin/env python3
"""Genera, a partir de tools/fichas.json (TODOS los datos de cada traducción terminada):
  - las tarjetas de la portada (index.html, entre <!-- TARJETAS:INICIO --> y <!-- TARJETAS:FIN -->)
  - una ficha por juego: juegos/<slug>.html
  - sitemap.xml
El orden de fichas.json es el orden en la web (dentro de cada grupo, el más reciente primero).
grupo: "comunidad" (PC, pedidos por la comunidad), "mios" (PC, Mis traducciones), "switch" o "ps2".
"pedido": true marca como pedido por la comunidad un juego de switch o ps2.
Las capturas son img/<slug>-1.webp, -2… (las que existan).
Uso:  python3 tools/fichas.py
"""
import html, json, os, re, sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WEB = 'https://lemulte.github.io'
os.chdir(RAIZ)
import hashlib
VER = hashlib.md5(open('styles.css','rb').read()+open('script.js','rb').read()+open('ficha.js','rb').read()).hexdigest()[:8]

datos = json.load(open('tools/fichas.json', encoding='utf-8'))
index = open('index.html', encoding='utf-8').read()


def limpiar(t):
    return html.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', t))).strip()


def esc(t):
    return html.escape(t, quote=True)


tarjetas = []
for slug, d in datos.items():
    t = dict(d)
    t['slug'] = slug
    t['src'] = d['portada'].get('src', '')
    t['comunidad'] = d['grupo'] == 'comunidad' or bool(d.get('pedido'))
    tarjetas.append(t)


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
    d = t
    img_rel, img_abs = portada(t)
    fotos = capturas(t['slug'])
    ver = num_version(t['version'])
    url = f"{WEB}/juegos/{t['slug']}.html"
    titulo = t['titulo']
    desc = d['resumen']

    tradu_html = t.get('traducido', '')
    notas_html = t.get('notas', '')
    cambios_html = ''.join(f"<h3>{n['titulo']}</h3>{n['html']}" for n in t.get('novedades', []))

    historial = []
    primera = ver.startswith('1.0') or d.get('primera_publicada')  # primera versión que se publica, aunque sea la 1.2
    if not cambios_html and d.get('cambios'):  # cambios cortos que solo salen en la ficha (fichas.json)
        cambios_html = '<ul>' + ''.join(f'<li>{esc(x)}</li>' for x in d['cambios']) + '</ul>'
    if cambios_html:
        historial.append(f'<div class="version-item actual"><div class="version-tag">{esc(ver)} · actual</div><div class="version-body">{cambios_html}</div></div>')
        historial.append('<div class="version-item"><div class="version-tag">Versión anterior</div><div class="version-body"><p>Primera versión publicada del parche.</p></div></div>')
    else:
        fecha = f' el {d["fecha"]}' if d.get('fecha') else ''
        historial.append(f'<div class="version-item actual"><div class="version-tag">{esc(ver)} · actual</div><div class="version-body"><p>Versión publicada{fecha}. {"" if primera else "Mejora la versión anterior del parche."}</p></div></div>')
        if not primera:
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
    cifras = ''.join(f'<div class="cifra"><b>{esc(c["valor"])}</b><span>{esc(c["texto"])}</span></div>' for c in t.get('cifras', []))
    seccion_cifras = f'''
    <section class="ficha-section">
      <h2>El juego y <em>la traducción</em></h2>
      <div class="cifras">{cifras}</div>
    </section>
''' if cifras else ''
    seccion_galeria = f'''
    <section class="ficha-section" id="capturas">
      <h2>Capturas <em>en castellano</em></h2>
      <div class="shots">{galeria}</div>
    </section>''' if fotos else ''
    notas_bloque = f'<div class="ficha-notes"><h3>{esc(t.get("titulo_notas", "Lo que se deja sin traducir a propósito"))}</h3>{notas_html}</div>' if notas_html else ''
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
  <link rel="stylesheet" href="../styles.css?v={VER}">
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
{seccion_cifras}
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
  <script src="../ficha.js?v={VER}"></script>
</body>
</html>
'''


os.makedirs('juegos', exist_ok=True)
for t in tarjetas:
    open(f"juegos/{t['slug']}.html", 'w', encoding='utf-8').write(ficha(t))

# Tarjetas de la portada
def tarjeta(t, n):
    p = t['portada']
    src = f' data-src="{esc(p["src"])}"' if p.get('src') else ''
    clave, plat = {'ps2': ('ps2', 'PS2'), 'switch': ('switch', 'Switch')}.get(t['grupo'], ('pc', 'PC'))
    nuevo = '<span class="game-new">¡Nuevo!</span>' if t.get('nuevo') else ''
    return f'''            <a class="project-card game-card" data-platform="{clave}" href="juegos/{t['slug']}.html">
              <div class="cover {p['clase']}" data-img="{t['slug']}"{src}><span class="cover-kicker">{p['kicker']}</span><strong>{p['titulo']}</strong><small>{p['sub']}</small><span class="cover-number">{n:02d}</span></div>
              <div class="project-info"><div class="game-tags"><span class="tag tag-genre">{esc(t['etiqueta'])}</span><span class="tag tag-plat">{plat}</span>{nuevo}</div><h3>{esc(t['titulo'])}</h3><p class="game-desc">{esc(t['resumen'])}</p><div class="game-foot"><span class="status">● Terminada</span><span class="game-ver">v{esc(num_version(t['version']))}</span></div></div>
            </a>
'''

def rejilla(lista, sangria):
    return f'{sangria}<div class="project-grid">\n' + ''.join(lista) + f'{sangria}</div>\n'

n = 0
cards = {'comunidad': [], 'mios': [], 'switch': [], 'ps2': []}
for t in tarjetas:
    n += 1
    cards[t['grupo']].append(tarjeta(t, n))
bloque = ''
if cards['comunidad'] or cards['mios']:
    bloque += '      <div class="project-group" data-group="pc">\n        <h3 class="group-title">PC <span class="group-count"></span></h3>\n'
    if cards['comunidad']:
        bloque += '        <div class="project-subgroup">\n          <h4 class="subgroup-title">★ Pedidos por la comunidad</h4>\n' + rejilla(cards['comunidad'], '          ') + '        </div>\n'
    if cards['mios']:
        bloque += '        <div class="project-subgroup">\n          <h4 class="subgroup-title">Mis traducciones</h4>\n' + rejilla(cards['mios'], '          ') + '        </div>\n'
    bloque += '      </div>\n'
if cards['switch']:
    bloque += '      <div class="project-group" data-group="switch">\n        <h3 class="group-title">Nintendo Switch <span class="group-count"></span></h3>\n' + rejilla(cards['switch'], '        ') + '      </div>\n'
if cards['ps2']:
    bloque += '      <div class="project-group" data-group="ps2">\n        <h3 class="group-title">PlayStation 2 <span class="group-count"></span></h3>\n' + rejilla(cards['ps2'], '        ') + '      </div>\n'
nuevo_index = re.sub(r'(<!-- TARJETAS:INICIO[^>]*-->\n).*?(      <!-- TARJETAS:FIN -->)', lambda m: m.group(1) + bloque + m.group(2), index, flags=re.S)
if nuevo_index == index and '<!-- TARJETAS:INICIO' not in index:
    sys.exit('No encuentro los marcadores TARJETAS en index.html')
nuevo_index = re.sub(r'href="styles\.css(\?v=[^"]*)?"', f'href="styles.css?v={VER}"', nuevo_index)
nuevo_index = re.sub(r'src="script\.js(\?v=[^"]*)?"', f'src="script.js?v={VER}"', nuevo_index)
nuevo_index = re.sub(r'src="proyectos\.js(\?v=[^"]*)?"', f'src="proyectos.js?v={hashlib.md5(open("proyectos.js","rb").read()).hexdigest()[:8]}"', nuevo_index)
open('index.html', 'w', encoding='utf-8').write(nuevo_index)

# sitemap
urls = [f'{WEB}/'] + [f"{WEB}/juegos/{t['slug']}.html" for t in tarjetas]
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + \
     ''.join(f'  <url><loc>{u}</loc></url>\n' for u in urls) + '</urlset>\n'
open('sitemap.xml', 'w', encoding='utf-8').write(sm)
print(f'{len(tarjetas)} fichas generadas en juegos/')
