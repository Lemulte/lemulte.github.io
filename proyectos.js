/* =========================================================
   PROYECTOS DE LEMULTE — lo único que hay que tocar para
   actualizar "En desarrollo" y "Pendientes".
   ========================================================= */

/* EN DESARROLLO
   porcentaje: número de 0 a 100
   estado: "Empezando", "Traduciendo", "Revisando", "Probando", "Casi listo" o "Completo"
   fecha: "AAAA-MM-DD" → se muestra como "Actualizado el DD/MM/AAAA" (opcional)
   pedido: true → muestra la etiqueta "Pedido por la comunidad" (opcional)
   novedades: la más reciente arriba. fecha en formato "AAAA-MM-DD". Si está vacío no se muestra la caja. */
const EN_DESARROLLO = [
  { juego: "AKIBA'S TRIP: Hellbound & Debriefed", plataforma: "PC · GOG", steam: 1236780, porcentaje: 90, estado: "Traduciendo", fecha: "2026-12-28", pedido: true,
    novedades: [] },
  { juego: "AKIBA'S TRIP: Undead & Undressed", plataforma: "PC · GOG", steam: 333980, porcentaje: 80, estado: "Traduciendo", fecha: "2026-12-28", pedido: true,
    novedades: [] },
  { juego: "PROGRESS ORDERS", plataforma: "PC · STEAM", steam: 3090610, porcentaje: 80, estado: "Traduciendo", fecha: "2026-12-28", pedido: true,
    novedades: [] },
  { juego: "TOKYO CHRONOS & ALTDEUS: Beyond Chronos TWIN PACK", plataforma: "NINTENDO SWITCH", porcentaje: 50, estado: "Traduciendo", fecha: "2026-12-28", pedido: true,
    img: "https://www.nintendo.com/eu/media/images/10_share_images/games_15/nintendo_switch_download_software_1/2x1_NSwitchDS_TokyoChronosAltdeusBeyondChronosTwinPack_image1280w.jpg",
    novedades: [] },
  { juego: "Root Letter", plataforma: "PS VITA", porcentaje: 20, estado: "Traduciendo", fecha: "2026-12-28", pedido: true,
    img: "https://shared.steamstatic.com/store_item_assets/steam/apps/543240/header.jpg",
    novedades: [] },
  { juego: "Zill O'll Infinite Plus", plataforma: "PSP", porcentaje: 15, estado: "Traduciendo", fecha: "2026-12-28", pedido: true,
    img: "img/zill-oll-infinite-plus.webp?v=2",
    novedades: [] },
  { juego: "Dusk Diver", plataforma: "PC · STEAM", steam: 911220, porcentaje: 10, estado: "Traduciendo", fecha: "2026-12-28", pedido: true,
    novedades: [] },
  { juego: "Dusk Diver 2", plataforma: "PC · STEAM", steam: 1792600, porcentaje: 10, estado: "Traduciendo", fecha: "2026-12-28", pedido: true,
    novedades: [] },
  { juego: "FATAL TWELVE", plataforma: "NINTENDO SWITCH", porcentaje: 35, estado: "Traduciendo", fecha: "2026-12-28", pedido: false,
    img: "https://www.nintendo.com/eu/media/images/10_share_images/games_15/nintendo_switch_download_software_1/H2x1_NSwitchDS_FatalTwelve_image1280w.jpg",
    novedades: [] }
];

/* PENDIENTES
   estado: "Pedido", "En estudio", "En revisión", "Próximamente", "Siguiente proyecto" o "Traduciendo"
   img: (opcional) dirección exacta de la imagen. Hace falta en juegos nuevos de Steam,
        que guardan la imagen en una dirección con un código; también vale en EN_DESARROLLO. */
const PENDIENTES = {
  comunidad: [],
  mios: []
};
