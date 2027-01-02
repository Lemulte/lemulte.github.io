# Web de Lemulte — guía para Claude

Web oficial de **Lemulte**, traductor de videojuegos al castellano. Web estática publicada con
GitHub Pages en **https://lemulte.github.io** (repo `Lemulte/lemulte.github.io`, rama `main`).
Cada `git push` a `main` se publica solo en 1–2 minutos.

Lemulte no programa: él pasa textos, imágenes y enlaces por el chat y Claude edita, prueba
y sube los cambios. Habla con él en español, de forma cercana y sin tecnicismos.

## Archivos

| Archivo | Qué es |
|---|---|
| `index.html` | Portada: cabecera, banner, tarjetas de terminadas (generadas), en desarrollo, pendientes, cómo trabajo, sobre Lemulte, contacto, pie. |
| `styles.css` | Estilos (tema oscuro, rojo `#e12a35`, fuentes Barlow Condensed + Inter). Se añaden reglas al final. |
| `script.js` | Redes sociales, menú móvil, filtros y contadores, portadas, pendientes, en desarrollo y formulario de contacto. |
| `proyectos.js` | **Datos** de "En desarrollo" (`EN_DESARROLLO`) y "Pendientes" (`PENDIENTES`). Se carga antes que `script.js`. |
| `img/` | Portadas, capturas, logo y banner. |
| `og-image.png`, `favicon.png`, `apple-touch-icon.png` | Vista previa al compartir e iconos. |
| `robots.txt`, `sitemap.xml` | Para Google (`sitemap.xml` lo rehace `tools/fichas.py`). |
| `juegos/<slug>.html` | **Ficha de cada traducción terminada** (generada, no editar a mano). |
| `ficha.js` | Menú móvil y visor de capturas de las fichas. |
| `tools/fichas.py` + `tools/fichas.json` | **Todos los datos de las terminadas** y el generador de tarjetas + fichas. |

**No borrar nunca** la línea `<meta name="google-site-verification" ...>` de `index.html`
(es la verificación de Google Search Console).

## Traducciones terminadas: TODO sale de `tools/fichas.json` (desde el 23/12/2026)

**Ya no se editan tarjetas a mano.** Cada traducción terminada es una entrada de `tools/fichas.json` y
`python3 tools/fichas.py` genera:
- las **tarjetas de la portada** (`index.html`, entre `<!-- TARJETAS:INICIO -->` y `<!-- TARJETAS:FIN -->`): estilo
  alexen64bits, solo portada + etiqueta de género (roja) + plataforma + «¡Nuevo!» + título + frase corta (`resumen`) +
  «● Terminada» y versión. Toda la tarjeta es un enlace a la ficha. Descarga y capturas **solo en la ficha**.
- las **fichas** `juegos/<slug>.html` (no editar a mano) y `sitemap.xml`.

Secciones: **PC** («★ Pedidos por la comunidad» y «Mis traducciones») , **Nintendo Switch** (desde el 02/01/2027) y **PlayStation 2**; los filtros Todos/PC/Switch/PS2,
(para otra consola: añadir el grupo en `tools/fichas.py` y su botón de filtro en `index.html`)
contadores y números de portada se calculan solos. **El orden de `fichas.json` es el orden de la web** (dentro de cada
grupo, el más reciente primero).

Campos de cada entrada (clave = slug):
- `titulo`, `grupo` (`comunidad` | `mios` | `switch` | `ps2`; los dos primeros son PC), `pedido` (true en juegos de Switch o PS2 pedidos por la comunidad), `plataforma` (p. ej. "PC · STEAM"), `version` ("Versión 1.0"),
  `nuevo` (true solo en el último terminado), `descarga` (Mediafire), `etiqueta` (género corto de la tarjeta: JRPG, Terror,
  RPG táctico, Detectives…), `portada` {`clase`, `src` (URL de Steam si no hay img/<slug>.jpg), `kicker`, `titulo`, `sub`:
  textos de la portada de reserva}.
- `traducido` (HTML: `<ul><li><b>Inicio en negrita,</b> resto…</li></ul>`, sublistas `<ul class='sublist'>`),
  `notas` (HTML `<p class="translated-note"><b>Sin traducir a propósito:</b> …</p>`), `titulo_notas` (opcional: título del recuadro de notas
  si no trata de lo que queda sin traducir, p. ej. "Antes de instalar" en Undernauts), `novedades` (opcional:
  [{`titulo`: "Novedades de la V2", `html`: con `<p class="changes-title">` y listas}]), `cambios` (opcional: frases
  cortas para el historial, p. ej. Neptunia y Caligula 2: la V1.1 solo corrigió un fallo del instalador),
  `primera_publicada` (opcional, true si la primera versión que sale en la web no es la 1.0, p. ej. NG v1.2: así el historial no inventa una 1.0).
- `cifras` (opcional): recuadros «El juego y la traducción» de la ficha, [{`valor`: "46.780", `texto`: "líneas de texto
  traducidas"}] (3 o 4 queda mejor). Las tienen todas las fichas menos Undernauts y TOKYO CHRONOS & ALTDEUS (Death Mark II: contadas el 26/12/2026 en `E:\Juegos PC\Spirit.Hunter.Death.Mark.II.Build.14702864\Spirit Hunter Death Mark II\Traduccion_ES\es`; NG: contadas el 24/12/2026 de `E:\Juegos PC\Spirit.Hunter.NG-Chronos\Spirit Hunter NG\Traduccion_ES`, glosario y carpeta `es`; las de Death Mark, Utawarerumono, Lost Dimension,
  Monark y Dragon Star Varnir salen de los traspasos de cada traducción). Al terminar un juego, pedirle a Lemulte su
  TRASPASO/ESTADO (o permiso de lectura a la carpeta del juego, donde suele estar la traducción) y sacarlas de ahí (líneas/frases, imágenes retocadas, letras añadidas a la fuente…), sin inventar ninguna.
- `resumen` (frase de lo que se ha hecho), `sinopsis` (párrafos con nuestras palabras), `genero`, `desarrolla`,
  `distribuye`, `lanzamiento`, `fecha` (de la traducción, DD/MM/AAAA), `steam` (appid).

La ficha (idea de alexen64bits, **sin** «Cómo instalar»): cabecera con portada, botones Descargar / Ver capturas /
Avisar de un error (abre `index.html?motivo=error&juego=…#contacto` con el formulario relleno), tira de datos,
«De qué va» + «Ficha del juego», «La traducción» (traducido + lo que se deja sin traducir), «Historial de versiones»
y galería (visor en `ficha.js`).

Slugs actuales: `tokyo-chronos-altdeus-twin-pack`, `progress-orders`, `akibas-trip-undead-undressed`, `akibas-trip-hellbound-debriefed`, `undernauts-labyrinth-of-yomi`, `spirit-hunter-death-mark-ii`, `spirit-hunter-ng`, `spirit-hunter-death-mark`, `utawarerumono`, `lost-dimension`, `monark`, `conception-2`, `hyperdimension-neptunia-rebirth3`, `conception-plus`, `murders-on-the-yangtze-river`, `caligula-effect-overdose`,
`caligula-effect-2`, `dragon-star-varnir`, `livestream`, `livestream-2`, `shadow-hearts-covenant`.

### Imágenes
- **Portada**: `img/<slug>.jpg|png|webp` (horizontal ~16:9; si es vertical o cuadrada, componerla
  centrada sobre un fondo difuminado de la propia imagen a 1200×690).
- **Capturas**: `img/<slug>-1.webp`, `-2`, `-3`… numeradas sin huecos, en el orden que diga Lemulte.
  OJO: un slug no puede acabar en `-2` si existe el mismo sin número con capturas (`juego-2.webp` sería la captura 2 del primero
  y saldría de portada): por eso Death Mark II es `spirit-hunter-death-mark-ii`.
  Se convierten a WebP (máx. 1600 px de ancho, calidad ~86). Salen en la galería de la ficha (regenerar con tools/fichas.py).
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
y capturas; añadir su entrada en `tools/fichas.json` la primera de su grupo (con `nuevo: true`, quitándoselo al anterior,
y sinopsis propia), quitarlo de `EN_DESARROLLO` y ejecutar `python3 tools/fichas.py`.

## Traspasos entre conversaciones (regla de Lemulte)
Cuando la conversación se haga demasiado larga, **avisarle** y dejar este CLAUDE.md al día (estado actual,
lo último hecho, lo pendiente) para mudarse a un chat nuevo sin consumir de más. Recordárselo siempre que pase.
En el chat nuevo basta con pedir: conectar el repo `Lemulte/lemulte.github.io` con permiso de escritura, clonarlo y leer este archivo.

## Estado actual (actualizado el 02/01/2027)

- **21 traducciones terminadas.** Orden (más reciente primero): TOKYO CHRONOS & ALTDEUS: Beyond Chronos TWIN PACK (V1.0, 02/01/2027, Nintendo Switch, primer juego del grupo `switch`,
  4 capturas, portada `img/tokyo-chronos-altdeus-twin-pack.webp` hecha con la imagen de nintendo.com a 1200×690 para que la tarjeta no corte los logos; hecha solo con el Leeme, **sin `cifras`**) → PROGRESS ORDERS (V1.0, 01/01/2027, PC · Steam, appid 3090610,
  5 capturas, `cifras` del TRASPASO; portada enlazada de Steam con código en la ruta: `.../apps/3090610/632a61a6627289328bf5c678885cd7d1f92f2404/capsule_616x353.jpg`) → AKIBA'S TRIP: Undead & Undressed (V1.1, primera publicada, 31/12/2026, PC · GOG / Steam, appid 333980,
  4 capturas, portada enlazada de Steam capsule_616x353, `cifras` sacadas de su CONTINUAR.md) → AKIBA'S TRIP: Hellbound & Debriefed (V1.1, 30/12/2026, PC · GOG / Steam desde la V1.1, appid 1236780,
  5 capturas, portada enlazada de Steam capsule_616x353, `cifras` sacadas del TRASPASO y el glosario) → Undernauts: Labyrinth of Yomi (V1.0, 28/12/2026, PC · Steam, appid 1570510,
  5 capturas, portada enlazada de Steam capsule_616x353; hecha solo con el Leeme, **sin `cifras`**: añadirlas si Lemulte pasa el traspaso) → Spirit Hunter: Death Mark II (V1.0, 26/12/2026, PC · Steam, appid 2080800,
  4 capturas, portada enlazada de Steam capsule_616x353) → Spirit Hunter: NG (V1.2, 24/12/2026, PC · Steam, appid 1100430,
  4 capturas, portada enlazada de Steam capsule_616x353) → Spirit Hunter: Death Mark (V1.0, 22/12/2026, PC · Steam,
  appid 980830, 5 capturas, nota "Sin traducir a propósito", portada enlazada de Steam capsule_616x353) → Utawarerumono: Past and Present Rediscovered (V1.0, 19/12/2026,
  PC · Steam, appid 4264260, 4 capturas, nota "Sin traducir a propósito"; portada enlazada de Steam con código en la ruta:
  `.../apps/4264260/22ce513584b0b8eebe23138b4a700af0c523936a/capsule_616x353.jpg`) → Lost Dimension (V1.0, 12/12/2026, PC · Steam, appid 626600,
  5 capturas, nota "Sin traducir a propósito") → Monark (V1.0, 06/12/2026, PC · Steam, appid 1539620,
  9 capturas) → Conception II (V1.0, 05/12, appid 458730, 11 capturas) → Hyperdimension Neptunia Re;Birth3 V Generation
  (V1.1, 05/12, PC · Steam / GOG, appid 353270, 6 capturas; enlace v1.1 puesto el 06/12) → Conception PLUS → Murders on the Yangtze River →
  Caligula Effect Overdose → Caligula Effect 2 (V1.1, enlace puesto el 16/12) → Dragon Star Varnir → Livestream → Livestream 2 → Shadow Hearts Covenant (PS2).
  "¡Nuevo!" solo lo lleva el último juego terminado (TOKYO CHRONOS & ALTDEUS); al añadir uno nuevo se le quita al anterior.
  Lemulte quiere las portadas enlazadas de Steam y las capturas en el orden en que las pasa.
  En la tarjeta de Monark, "Sin traducir a propósito" va en un recuadro de nota.
- **En desarrollo** (02/01/2027), todos "Traduciendo". Pedidos por la comunidad → Root Letter (PS Vita, imagen de la versión de Steam 543240) 90 %,
  Zill O'll Infinite Plus (PSP, imagen `img/zill-oll-infinite-plus.webp` hecha con la carátula japonesa, sacada de 4gamer.net) 85 %, Dusk Diver (911220) 70 %,
  Dusk Diver 2 (1792600) 55 % y The Legend of Dragoon (Rewrite + Undub) (PS1, imagen de playstation.com) 30 %.
  Proyecto propio de Lemulte (`pedido: false`) → FATAL TWELVE (Nintendo Switch, imagen de nintendo.com) 95 %.
  The Piper of Dawn se quitó el 24/12 (inviable por limitaciones de IA): no volver a ponerlo.
  Los porcentajes admiten decimales y se muestran con coma.
- **Pendientes** (02/01/2027), en la lista de la comunidad y todos "En revisión": Super Robot Wars V (PS Vita, imagen de la versión de Steam 1031500),
  Asdivine Dios (PC · Steam, 1015550) y Raging Loop (PC · Steam, 648100). Su lista propia está vacía.
  Quitados: Record of Agarest War Mariage (02/01) y Super Robot Wars X y 30 (19/12).
  El estado "Siguiente proyecto" (verde) se añadió en `script.js` el 19/12.
- **Carruseles de Instagram** (formato de Lemulte: imágenes 16:9 a 1600×900, `00_portada` + `01`, `02`…; portada = vertical
  de Steam `library_600x900_2x.jpg` centrada sobre su propio fondo difuminado; además `Historia_portada_1080x1920.jpg`).
  Hechos: TOKYO CHRONOS & ALTDEUS (02/01/2027; sin vertical de Steam: portada con la imagen 2:1 de nintendo.com, e historia con las dos mitades apiladas), PROGRESS ORDERS (01/01/2027), AKIBA'S TRIP: Undead & Undressed (31/12), AKIBA'S TRIP: Hellbound & Debriefed (30/12), Undernauts (28/12), Spirit Hunter: Death Mark II (26/12), Spirit Hunter: NG (24/12), Neptunia, Conception II, Monark, Lost Dimension, Death Mark (22/12: su vertical de Steam `portrait.png` es solo la cabecera
  sobre un degradado, así que la portada se hizo con `capsule_616x353` centrada sobre su fondo difuminado), Utawarerumono (19/12; en juegos nuevos de Steam la vertical
  se saca con la API IStoreBrowseService/GetItems include_assets → `library_capsule_2x`, que lleva código en la ruta). Se entregan en .zip con SendUserFile y copia en C:\Users\Enrique\Downloads
  (carpeta ya concedida en ese chat; en uno nuevo hay que pedir acceso).
  Cómo conseguir la portada de Steam (el entorno no tiene internet): abrirla en el navegador integrado, ponerle tamaño de
  ventana 600×900 con la imagen a 600×900 fija, y hacer un `screenshot` a escala 1 (sale a 600×900 exacto y se guarda en
  /tmp/claude-tool-results/…; el 24/12 hubo que poner la imagen a 100vw×100vh para que saliera a 600×900). OJO: el `zoom` por mitades falló el 12/12 (la mitad de arriba salió ampliada y no casaba). (La descarga a Descargas funcionó un día y otro no.)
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
0. **Siempre ejecutar `python3 tools/fichas.py` antes de subir** (también tras tocar `proyectos.js`, `styles.css`,
   `script.js` o `ficha.js`): pone `?v=…` a esos archivos en las páginas para que el navegador no use versiones viejas.
1. `git pull` antes de tocar nada.
2. Editar y **probar** en local con Playwright + Chrome (`/usr/bin/google-chrome`), en escritorio (1280) y móvil (390):
   sin errores de consola, sin scroll horizontal, contadores correctos. En local no hay internet:
   las imágenes de Steam salen en blanco, es normal.
3. Commit con autor `Lemulte <Lemulte@users.noreply.github.com>`, mensaje corto en español.
4. `git push origin main` y avisarle de que en 1–2 minutos estará online (Ctrl+F5 si no lo ve).
5. Para comprobar la web real, el navegador integrado de la app (si está disponible).

Para Instagram: carruseles con las capturas en orden (todas del mismo formato), textos con
"enlace en la bio" y hashtags; historias a 1080×1920 solo con la imagen, sin logos ni texto.
