# Web de Lemulte — guía para Claude

Web oficial de **Lemulte**, traductor de videojuegos al castellano. Web estática publicada con
GitHub Pages en **https://lemulte.github.io** (repo `Lemulte/lemulte.github.io`, rama `main`).
Cada `git push` a `main` se publica solo en 1–2 minutos.

Lemulte no programa: él pasa textos, imágenes y enlaces por el chat y Claude edita, prueba
y sube los cambios. Habla con él en español, de forma cercana y sin tecnicismos.

## Archivos

| Archivo | Qué es |
|---|---|
| `index.html` | Toda la página: cabecera, banner, traducciones terminadas, en desarrollo, pendientes, cómo trabajo, sobre Lemulte, contacto, pie. |
| `styles.css` | Estilos (tema oscuro, rojo `#e12a35`, fuentes Barlow Condensed + Inter). Se añaden reglas al final. |
| `script.js` | Redes sociales, menú móvil, filtros y contadores, portadas, galería de capturas, pendientes, en desarrollo y formulario de contacto. |
| `proyectos.js` | **Datos** de "En desarrollo" (`EN_DESARROLLO`) y "Pendientes" (`PENDIENTES`). Se carga antes que `script.js`. |
| `img/` | Portadas, capturas, logo y banner. |
| `og-image.png`, `favicon.png`, `apple-touch-icon.png` | Vista previa al compartir e iconos. |
| `robots.txt`, `sitemap.xml` | Para Google (`sitemap.xml` lo rehace `tools/fichas.py`). |
| `juegos/<slug>.html` | **Ficha de cada traducción terminada** (generada, no editar a mano). |
| `ficha.js` | Menú móvil y visor de capturas de las fichas. |
| `tools/fichas.py` + `tools/fichas.json` | Generador de las fichas y sus textos propios (sinopsis, resumen, datos del juego). |

**No borrar nunca** la línea `<meta name="google-site-verification" ...>` de `index.html`
(es la verificación de Google Search Console).

## Traducciones terminadas (tarjetas en `index.html`)

Cada juego es un `<article class="project-card" data-platform="pc|ps2">`. Desde el 20/12/2026 las terminadas van
**por secciones** (`.project-group`): **PC** con dos subsecciones (`.project-subgroup`): "★ Pedidos por la comunidad"
(Spirit Hunter: Death Mark, Utawarerumono, Lost Dimension, Monark) y "Mis traducciones"; y **PlayStation 2**. Cada una tiene su `.project-grid`.
Un juego nuevo va el primero de SU subsección (pedido por la comunidad o no: preguntarle si no lo dice).
Dentro de cada una, la más reciente va **la primera**. Los filtros Todos/PC/PS2 ocultan también las secciones. Contadores, números de portada
y filtros se calculan solos.

Estructura de una tarjeta (copiar una existente):
- `.cover` con `data-img="slug"` (y opcional `data-src="URL externa"` como portada de reserva).
- `.project-top` → `<span class="platform">PC · STEAM</span><span class="status">● TERMINADO</span>`
- `<h3>Título</h3>` y `<p>Traducción al castellano · Versión X</p>` (puede llevar `<b class="improved">…</b>` en rojo).
- `<details class="translated"><summary>Qué está traducido</summary><ul><li><b>Inicio en negrita,</b> resto…</li>…</ul></details>`
  - sublistas: `<ul class='sublist'>…</ul>` dentro de un `<li>`.
  - aclaraciones/notas: `<p class="translated-note">…</p>` dentro del `<details>` (recuadro con línea roja).
  - novedades de versión: segundo `<details class="translated changes">` con `<p class="changes-title">`.
- `.project-links` → `<a href="MEDIAFIRE" target="_blank" rel="noopener">Descargar parche ↗</a>`

Slugs actuales: `spirit-hunter-death-mark`, `utawarerumono`, `lost-dimension`, `monark`, `conception-2`, `hyperdimension-neptunia-rebirth3`, `conception-plus`, `murders-on-the-yangtze-river`, `caligula-effect-overdose`,
`caligula-effect-2`, `dragon-star-varnir`, `livestream`, `livestream-2`, `shadow-hearts-covenant`.

### Fichas de cada juego (`juegos/<slug>.html`, desde el 23/12/2026)
Cada terminada tiene su página (idea sacada de alexen64bits, **sin** apartado de «Cómo instalar»): cabecera con portada,
botones Descargar / Ver capturas / Avisar de un error (abre `index.html?motivo=error&juego=…#contacto` con el formulario relleno),
tira de datos (idioma, plataforma, versión, fecha, estado), «De qué va» (sinopsis) + «Ficha del juego», «La traducción»
(qué está traducido + recuadro de lo que se deja sin traducir), «Historial de versiones» y galería de capturas.
- **Se generan con `python3 tools/fichas.py`**: lee las tarjetas de `index.html` (lo traducido, las notas `translated-note`,
  las novedades `translated changes`, la descarga, la versión, si está en «Pedidos por la comunidad»), las capturas de `img/`
  y los textos de `tools/fichas.json` (`steam`, `desarrolla`, `distribuye`, `lanzamiento`, `fecha` de la traducción, `genero`,
  `resumen` = la frase de lo que se ha hecho, `sinopsis` = párrafos escritos con nuestras palabras).
  También pone en cada tarjeta el título enlazado y el botón «Ver ficha →», y rehace `sitemap.xml`.
- **Al terminar un juego o cambiar una tarjeta**: añadir su entrada en `fichas.json` (si falta, el script avisa) y volver a
  ejecutar el script. Cambios cortos de una versión que no merecen salir en la tarjeta: campo `cambios` (lista de frases)
  en `fichas.json`, solo se ven en la ficha. Neptunia y Caligula Effect 2: la V1.1 solo corrigió un fallo del instalador.

### Imágenes
- **Portada**: `img/<slug>.jpg|png|webp` (horizontal ~16:9; si es vertical o cuadrada, componerla
  centrada sobre un fondo difuminado de la propia imagen a 1200×690).
- **Capturas**: `img/<slug>-1.webp`, `-2`, `-3`… numeradas sin huecos, en el orden que diga Lemulte.
  Se convierten a WebP (máx. 1600 px de ancho, calidad ~86). El botón "Ver capturas (N)" aparece solo.
- Si una captura tiene avisos superpuestos (NVIDIA, datos del emulador), taparlos con inpainting
  y avisarle.
- Las portadas de Steam se pueden enlazar: `https://shared.steamstatic.com/store_item_assets/steam/apps/<appid>/capsule_616x353.jpg`
  (también `header.jpg` 460×215 y `library_600x900_2x.jpg` vertical 600×900).

## En desarrollo y Pendientes (`proyectos.js`)

```js
const EN_DESARROLLO = [
  { juego, plataforma, steam: appid, porcentaje: 0-100, estado, fecha: "AAAA-MM-DD", pedido: true|false,
    novedades: [ { fecha: "AAAA-MM-DD", texto: "..." } ] }  // la novedad más reciente ARRIBA
];
const PENDIENTES = { comunidad: [ { juego, plataforma, estado, steam } ], mios: [ ... ] };
```
- estados en desarrollo: Empezando, Traduciendo, Revisando, Probando, Casi listo, Completo (100 % → barra verde).
- estados en pendientes: Pedido, En estudio, En revisión, Próximamente, Siguiente proyecto, Traduciendo.
- `fecha` se muestra como "Actualizado el DD/MM/AAAA"; `pedido: true` muestra "★ Pedido por la comunidad".
- Si `novedades` está vacío no sale la caja de novedades.
- `img` (opcional, en ambos): dirección exacta de la imagen. Los juegos nuevos de Steam (p. ej. Utawarerumono)
  guardan la imagen en `.../apps/<appid>/<código>/header.jpg` y la dirección normal sale rota: sacar la buena
  abriendo la tienda en el navegador integrado (`.game_header_image_full`).

**Bloques de progreso.** Lemulte traduce en otro chat y pega aquí bloques así:
```
PROGRESO LEMULTE
Juego: …
Porcentaje: XX%
Estado: …
Novedad: …
```
→ actualizar `porcentaje` y `estado`, y añadir la novedad **arriba** con la fecha del día.
Respetar su texto tal cual (él escribe "español"; la web usa "castellano" en el resto).

**Al terminar un juego**: pedirle enlace de descarga, versión, texto de "Qué está traducido"
y capturas; crear su tarjeta la primera de su subsección, quitarlo de `EN_DESARROLLO`, escribir su entrada en
`tools/fichas.json` (sinopsis propia) y ejecutar `python3 tools/fichas.py`.

## Traspasos entre conversaciones (regla de Lemulte)
Cuando la conversación se haga demasiado larga, **avisarle** y dejar este CLAUDE.md al día (estado actual,
lo último hecho, lo pendiente) para mudarse a un chat nuevo sin consumir de más. Recordárselo siempre que pase.
En el chat nuevo basta con pedir: conectar el repo `Lemulte/lemulte.github.io` con permiso de escritura, clonarlo y leer este archivo.

## Estado actual (actualizado el 23/12/2026)

- **14 traducciones terminadas.** Orden (más reciente primero): Spirit Hunter: Death Mark (V1.0, 22/12/2026, PC · Steam,
  appid 980830, 5 capturas, nota "Sin traducir a propósito", portada enlazada de Steam capsule_616x353) → Utawarerumono: Past and Present Rediscovered (V1.0, 19/12/2026,
  PC · Steam, appid 4264260, 4 capturas, nota "Sin traducir a propósito"; portada enlazada de Steam con código en la ruta:
  `.../apps/4264260/22ce513584b0b8eebe23138b4a700af0c523936a/capsule_616x353.jpg`) → Lost Dimension (V1.0, 12/12/2026, PC · Steam, appid 626600,
  5 capturas, nota "Sin traducir a propósito") → Monark (V1.0, 06/12/2026, PC · Steam, appid 1539620,
  9 capturas) → Conception II (V1.0, 05/12, appid 458730, 11 capturas) → Hyperdimension Neptunia Re;Birth3 V Generation
  (V1.1, 05/12, PC · Steam / GOG, appid 353270, 6 capturas; enlace v1.1 puesto el 06/12) → Conception PLUS → Murders on the Yangtze River →
  Caligula Effect Overdose → Caligula Effect 2 (V1.1, enlace puesto el 16/12) → Dragon Star Varnir → Livestream → Livestream 2 → Shadow Hearts Covenant (PS2).
  "¡Nuevo!" solo lo lleva el último juego terminado (Spirit Hunter: Death Mark); al añadir uno nuevo se le quita al anterior.
  Lemulte quiere las portadas enlazadas de Steam y las capturas en el orden en que las pasa.
  En la tarjeta de Monark, "Sin traducir a propósito" va en un recuadro de nota.
- **En desarrollo** (23/12/2026, todos "Traduciendo" y pedidos por la comunidad): Spirit Hunter: NG (1100430) 80 %,
  Spirit Hunter: Death Mark II (2080800) 20 %, Undernauts: Labyrinth of Yomi (1570510) 15 %,
  AKIBA'S TRIP: Hellbound & Debriefed (1236780) 10 % y AKIBA'S TRIP: Undead & Undressed (333980) 10 %.
  Los porcentajes admiten decimales y se muestran con coma.
- **Pendientes**: comunidad → vacío (el 23/12 los cuatro que había pasaron a En desarrollo). Los Super Robot Wars se quitaron el 19/12.
  "Mis pendientes": vacío. El estado "Siguiente proyecto" (verde) se añadió en `script.js` el 19/12.
- **Carruseles de Instagram** (formato de Lemulte: imágenes 16:9 a 1600×900, `00_portada` + `01`, `02`…; portada = vertical
  de Steam `library_600x900_2x.jpg` centrada sobre su propio fondo difuminado; además `Historia_portada_1080x1920.jpg`).
  Hechos: Neptunia, Conception II, Monark, Lost Dimension, Death Mark (22/12: su vertical de Steam `portrait.png` es solo la cabecera
  sobre un degradado, así que la portada se hizo con `capsule_616x353` centrada sobre su fondo difuminado), Utawarerumono (19/12; en juegos nuevos de Steam la vertical
  se saca con la API IStoreBrowseService/GetItems include_assets → `library_capsule_2x`, que lleva código en la ruta). Se entregan en .zip con SendUserFile y copia en C:\Users\Enrique\Downloads
  (carpeta ya concedida en ese chat; en uno nuevo hay que pedir acceso).
  Cómo conseguir la portada de Steam (el entorno no tiene internet): abrirla en el navegador integrado, ponerle tamaño de
  ventana 600×900 con la imagen a 600×900 fija, y hacer un `screenshot` a escala 1 (sale a 600×900 exacto y se guarda en
  /tmp/claude-tool-results/…). OJO: el `zoom` por mitades falló el 12/12 (la mitad de arriba salió ampliada y no casaba). (La descarga a Descargas funcionó un día y otro no.)
- Cuando Lemulte solo da porcentaje y fecha, actualizar `porcentaje` y `fecha` sin añadir novedades.
- Revisión pendiente para una posible V1.1 de Conception PLUS (se le avisó): en las capturas siguen en inglés
  la pantalla de misiones (QUEST INFORMATION, CONDITIONS, REWARD, MONEY, NEW), la imagen del tutorial de
  Comprar/Vender (WEAPON, Buy, Sell, Trade-In…), "TEAM A" en el menú, y el tendero sale como "Dependienta".
- Imágenes ya hechas para Instagram antes de estos chats: portadas verticales 1080×1920 de los 8 primeros juegos y carruseles.

## Contacto
Formulario en `#contacto` que envía con **EmailJS** (desde el 17/12/2026; antes FormSubmit, que fallaba).
Cuenta de Lemulte en dashboard.emailjs.com (plan gratis: 200 envíos/mes; cada petición gasta 2: aviso + respuesta).
Datos en `script.js`, objeto `EMAILJS`: publicKey `em8M47BlLLykPMJFX`, servicio Gmail `service_0grl92n`,
plantilla `template_fffcr3o` ("Contact Us": el aviso que le llega a Lemulte; params name, email, title, message)
y `template_kk7j0jn` ("Auto-Reply": respuesta automática a `{{email}}`, asunto "Gracias por tu petición de {{title}}").
La respuesta automática solo se manda si el motivo es "Petición de un juego". Su texto se edita en EmailJS (Code Editor).
Campos: correo, motivo, juego, mensaje, pregunta anti-robots y campo trampa `_honey`.
El botón "Pedir un juego" de Pendientes rellena el motivo "Petición de un juego".
Si EmailJS da error 412 de Gmail: reconectar la cuenta en Email Services marcando "Enviar correo en tu nombre".

## Redes
En `script.js`, objeto `REDES` (instagram, facebook, x, discord, youtube). Los vacíos no se muestran.
Instagram: https://www.instagram.com/lemulte/ · Facebook: https://www.facebook.com/Lemulte · X: https://x.com/Lemulte · Ko-fi: https://ko-fi.com/lemulte · Correo: lemulte@gmail.com

## Cómo trabajar
1. `git pull` antes de tocar nada.
2. Editar y **probar** en local con Playwright + Chrome (`/usr/bin/google-chrome`), en escritorio (1280) y móvil (390):
   sin errores de consola, sin scroll horizontal, contadores correctos. En local no hay internet:
   las imágenes de Steam salen en blanco, es normal.
3. Commit con autor `Lemulte <Lemulte@users.noreply.github.com>`, mensaje corto en español.
4. `git push origin main` y avisarle de que en 1–2 minutos estará online (Ctrl+F5 si no lo ve).
5. Para comprobar la web real, el navegador integrado de la app (si está disponible).

Para Instagram: carruseles con las capturas en orden (todas del mismo formato), textos con
"enlace en la bio" y hashtags; historias a 1080×1920 solo con la imagen, sin logos ni texto.
