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
  {
    juego: "Utawarerumono: Past and Present Rediscovered",
    plataforma: "PC · STEAM",
    steam: 4264260,
    img: "https://shared.steamstatic.com/store_item_assets/steam/apps/4264260/e70bcad7912fecea749772dd58368b2879176034/header.jpg",
    porcentaje: 45,
    estado: "Traduciendo",
    fecha: "2026-12-13",
    pedido: true,
    novedades: []
  }
];

/* PENDIENTES
   estado: "Pedido", "En estudio", "En revisión", "Próximamente" o "Traduciendo"
   img: (opcional) dirección exacta de la imagen. Hace falta en juegos nuevos de Steam,
        que guardan la imagen en una dirección con un código; también vale en EN_DESARROLLO. */
const PENDIENTES = {
  comunidad: [
    { juego: "Super Robot Wars V", plataforma: "PC · STEAM", estado: "En revisión", steam: 1031500 },
    { juego: "Super Robot Wars X", plataforma: "PC · STEAM", estado: "En revisión", steam: 1031510 },
    { juego: "Super Robot Wars 30", plataforma: "PC · STEAM", estado: "En revisión", steam: 898750 }
  ],
  mios: []
};
