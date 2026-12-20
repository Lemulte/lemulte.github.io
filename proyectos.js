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
  { juego: "Spirit Hunter: Death Mark", plataforma: "PC · STEAM", steam: 980830, porcentaje: 45, estado: "Traduciendo", fecha: "2026-12-20", pedido: true,
    novedades: [] }
];

/* PENDIENTES
   estado: "Pedido", "En estudio", "En revisión", "Próximamente", "Siguiente proyecto" o "Traduciendo"
   img: (opcional) dirección exacta de la imagen. Hace falta en juegos nuevos de Steam,
        que guardan la imagen en una dirección con un código; también vale en EN_DESARROLLO. */
const PENDIENTES = {
  comunidad: [
    { juego: "Spirit Hunter: NG", plataforma: "PC · STEAM", estado: "Siguiente proyecto", steam: 1100430 },
    { juego: "Spirit Hunter: Death Mark II", plataforma: "PC · STEAM", estado: "Pedido", steam: 2080800 },
    { juego: "Undernauts: Labyrinth of Yomi", plataforma: "PC · STEAM", estado: "En revisión", steam: 1570510 },
    { juego: "AKIBA'S TRIP: Hellbound & Debriefed", plataforma: "PC · STEAM", estado: "En revisión", steam: 1236780 },
    { juego: "AKIBA'S TRIP: Undead & Undressed", plataforma: "PC · STEAM", estado: "En revisión", steam: 333980 }
  ],
  mios: []
};
