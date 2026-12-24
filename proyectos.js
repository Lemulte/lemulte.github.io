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
  { juego: "Spirit Hunter: Death Mark II", plataforma: "PC · STEAM", steam: 2080800, porcentaje: 80, estado: "Traduciendo", fecha: "2026-12-24", pedido: true,
    novedades: [] },
  { juego: "Undernauts: Labyrinth of Yomi", plataforma: "PC · STEAM", steam: 1570510, porcentaje: 70, estado: "Traduciendo", fecha: "2026-12-24", pedido: true,
    novedades: [] },
  { juego: "AKIBA'S TRIP: Hellbound & Debriefed", plataforma: "PC · GOG", steam: 1236780, porcentaje: 70, estado: "Traduciendo", fecha: "2026-12-24", pedido: true,
    novedades: [] },
  { juego: "AKIBA'S TRIP: Undead & Undressed", plataforma: "PC · GOG", steam: 333980, porcentaje: 65, estado: "Traduciendo", fecha: "2026-12-24", pedido: true,
    novedades: [] },
  { juego: "PROGRESS ORDERS", plataforma: "PC · STEAM", steam: 3090610, porcentaje: 30, estado: "Traduciendo", fecha: "2026-12-24", pedido: false,
    novedades: [] },
  { juego: "The Piper of Dawn", plataforma: "PC · STEAM", steam: 3804370, porcentaje: 15, estado: "Traduciendo", fecha: "2026-12-24", pedido: false,
    img: "https://shared.steamstatic.com/store_item_assets/steam/apps/3804370/b0b1618ddb8da523981054d022b748fc55222d75/header.jpg",
    novedades: [] }
];

/* PENDIENTES
   estado: "Pedido", "En estudio", "En revisión", "Próximamente", "Siguiente proyecto" o "Traduciendo"
   img: (opcional) dirección exacta de la imagen. Hace falta en juegos nuevos de Steam,
        que guardan la imagen en una dirección con un código; también vale en EN_DESARROLLO. */
const PENDIENTES = {
  comunidad: [],
  mios: [
    { juego: "TOKYO CHRONOS & ALTDEUS: Beyond Chronos TWIN PACK", plataforma: "NINTENDO SWITCH", estado: "En revisión",
      img: "https://www.nintendo.com/eu/media/images/10_share_images/games_15/nintendo_switch_download_software_1/2x1_NSwitchDS_TokyoChronosAltdeusBeyondChronosTwinPack_image1280w.jpg" }
  ]
};
