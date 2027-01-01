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
  { juego: "TOKYO CHRONOS & ALTDEUS: Beyond Chronos TWIN PACK", plataforma: "NINTENDO SWITCH", porcentaje: 90, estado: "Traduciendo", fecha: "2026-12-31", pedido: true,
    img: "https://www.nintendo.com/eu/media/images/10_share_images/games_15/nintendo_switch_download_software_1/2x1_NSwitchDS_TokyoChronosAltdeusBeyondChronosTwinPack_image1280w.jpg",
    novedades: [] },
  { juego: "Root Letter", plataforma: "PS VITA", porcentaje: 80, estado: "Traduciendo", fecha: "2026-12-31", pedido: true,
    img: "https://shared.steamstatic.com/store_item_assets/steam/apps/543240/header.jpg",
    novedades: [] },
  { juego: "Zill O'll Infinite Plus", plataforma: "PSP", porcentaje: 75, estado: "Traduciendo", fecha: "2026-12-31", pedido: true,
    img: "img/zill-oll-infinite-plus.webp?v=2",
    novedades: [] },
  { juego: "Dusk Diver", plataforma: "PC · STEAM", steam: 911220, porcentaje: 40, estado: "Traduciendo", fecha: "2026-12-31", pedido: true,
    novedades: [] },
  { juego: "Dusk Diver 2", plataforma: "PC · STEAM", steam: 1792600, porcentaje: 35, estado: "Traduciendo", fecha: "2026-12-31", pedido: true,
    novedades: [] },
  { juego: "FATAL TWELVE", plataforma: "NINTENDO SWITCH", porcentaje: 90, estado: "Traduciendo", fecha: "2026-12-31", pedido: false,
    img: "https://www.nintendo.com/eu/media/images/10_share_images/games_15/nintendo_switch_download_software_1/H2x1_NSwitchDS_FatalTwelve_image1280w.jpg",
    novedades: [] }
];

/* PENDIENTES
   estado: "Pedido", "En estudio", "En revisión", "Próximamente", "Siguiente proyecto" o "Traduciendo"
   img: (opcional) dirección exacta de la imagen. Hace falta en juegos nuevos de Steam,
        que guardan la imagen en una dirección con un código; también vale en EN_DESARROLLO. */
const PENDIENTES = {
  comunidad: [
    { juego: "The Legend of Dragoon (Rewrite + Undub)", plataforma: "PLAYSTATION", estado: "En revisión",
      img: "https://image.api.playstation.com/vulcan/ap/rnd/202301/1219/pLVrNAtkYrFl2ruO5rjncLKC.jpg?w=620&thumb=false" },
    { juego: "Super Robot Wars V", plataforma: "PS VITA", estado: "En revisión",
      img: "https://shared.steamstatic.com/store_item_assets/steam/apps/1031500/header.jpg" },
    { juego: "Record of Agarest War Mariage", plataforma: "PC · STEAM", estado: "En revisión", steam: 740550 }
  ],
  mios: []
};
