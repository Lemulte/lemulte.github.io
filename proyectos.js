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
  { juego: "Spirit Hunter: NG", plataforma: "PC · STEAM", steam: 1100430, porcentaje: 80, estado: "Traduciendo", fecha: "2026-12-23", pedido: true,
    novedades: [] },
  { juego: "Spirit Hunter: Death Mark II", plataforma: "PC · STEAM", steam: 2080800, porcentaje: 20, estado: "Traduciendo", fecha: "2026-12-23", pedido: true,
    novedades: [] },
  { juego: "Undernauts: Labyrinth of Yomi", plataforma: "PC · STEAM", steam: 1570510, porcentaje: 15, estado: "Traduciendo", fecha: "2026-12-23", pedido: true,
    novedades: [] },
  { juego: "AKIBA'S TRIP: Hellbound & Debriefed", plataforma: "PC · STEAM", steam: 1236780, porcentaje: 10, estado: "Traduciendo", fecha: "2026-12-23", pedido: true,
    novedades: [] },
  { juego: "AKIBA'S TRIP: Undead & Undressed", plataforma: "PC · STEAM", steam: 333980, porcentaje: 10, estado: "Traduciendo", fecha: "2026-12-23", pedido: true,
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
