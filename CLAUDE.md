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
| `robots.txt`, `sitemap.xml` | Para Google. |

**No borrar nunca** la línea `<meta name="google-site-verification" ...>` de `index.html`
(es la verificación de Google Search Console).

## Traducciones terminadas (tarjetas en `index.html`)

Cada juego es un `<article class="project-card" data-platform="pc|ps2">` dentro de la
rejilla de traducciones. La más reciente va **la primera**. Contadores, números de portada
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

Slugs actuales: `lost-dimension`, `monark`, `conception-2`, `hyperdimension-neptunia-rebirth3`, `conception-plus`, `murders-on-the-yangtze-river`, `caligula-effect-overdose`,
`caligula-effect-2`, `dragon-star-varnir`, `livestream`, `livestream-2`, `shadow-hearts-covenant`.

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
- estados en pendientes: Pedido, En estudio, En revisión, Próximamente, Traduciendo.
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
y capturas; crear su tarjeta la primera de la lista y quitarlo de `EN_DESARROLLO`.

## Traspasos entre conversaciones (regla de Lemulte)
Cuando la conversación se haga demasiado larga, **avisarle** y dejar este CLAUDE.md al día (estado actual,
lo último hecho, lo pendiente) para mudarse a un chat nuevo sin consumir de más. Recordárselo siempre que pase.
En el chat nuevo basta con pedir: conectar el repo `Lemulte/lemulte.github.io` con permiso de escritura, clonarlo y leer este archivo.

## Estado actual (actualizado el 17/12/2026)

- **12 traducciones terminadas.** Orden (más reciente primero): Lost Dimension (V1.0, 12/12/2026, PC · Steam, appid 626600,
  5 capturas, nota "Sin traducir a propósito") → Monark (V1.0, 06/12/2026, PC · Steam, appid 1539620,
  9 capturas) → Conception II (V1.0, 05/12, appid 458730, 11 capturas) → Hyperdimension Neptunia Re;Birth3 V Generation
  (V1.1, 05/12, PC · Steam / GOG, appid 353270, 6 capturas; enlace v1.1 puesto el 06/12) → Conception PLUS → Murders on the Yangtze River →
  Caligula Effect Overdose → Caligula Effect 2 (V1.1, enlace puesto el 16/12) → Dragon Star Varnir → Livestream → Livestream 2 → Shadow Hearts Covenant (PS2).
  "¡Nuevo!" solo lo lleva el último juego terminado (Lost Dimension); al añadir uno nuevo se le quita al anterior.
  Lemulte quiere las portadas enlazadas de Steam y las capturas en el orden en que las pasa.
  En la tarjeta de Monark, "Sin traducir a propósito" va en un recuadro de nota.
- **En desarrollo**: Utawarerumono: Past and Present Rediscovered — PC · Steam (appid 4264260, con `img`) — 90 % — Traduciendo —
  17/12/2026 — pedido por la comunidad (pasó de Pendientes a En desarrollo el 12/12).
  Los porcentajes admiten decimales y se muestran con coma.
- **Pendientes**: comunidad → Super Robot Wars V (appid 1031500), Super Robot Wars X (1031510) y Super Robot Wars 30 (898750),
  los tres PC · Steam, estado "En revisión" (añadidos el 13/12/2026). "Mis pendientes": vacío.
- **Carruseles de Instagram** (formato de Lemulte: imágenes 16:9 a 1600×900, `00_portada` + `01`, `02`…; portada = vertical
  de Steam `library_600x900_2x.jpg` centrada sobre su propio fondo difuminado; además `Historia_portada_1080x1920.jpg`).
  Hechos: Neptunia, Conception II, Monark, Lost Dimension. Se entregan en .zip con SendUserFile y copia en C:\Users\Enrique\Downloads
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
Formulario en `#contacto` que envía por AJAX a **FormSubmit** (`https://formsubmit.co/ajax/lemulte@gmail.com`).
Ya está activado. Campos: correo (para responder), motivo, juego, mensaje, pregunta anti-robots y campo trampa `_honey`.
El botón "Pedir un juego" de Pendientes rellena el motivo "Petición de un juego".
**Respuesta automática** (desde el 17/12/2026): solo cuando el motivo es "Petición de un juego", se manda `_autoresponse`
con el texto de `RESPUESTA_PETICION` (en `script.js`, `{juego}` se cambia por el título). FormSubmit la envía al campo `email`
(por eso el correo se manda como `email`, no `Correo`). Para cambiar el texto, editar esa constante.
OJO: FormSubmit **no** manda la respuesta automática por AJAX ni con `_captcha: false`. Por eso las peticiones se envían
con un formulario normal (pasan por la página anti-robots de FormSubmit) y vuelven con `_next` a `?peticion=enviada#contacto`,
donde se muestra el aviso de enviado. Los demás motivos siguen por AJAX. El 17/12/2026 FormSubmit dio "Server Error" un rato.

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
