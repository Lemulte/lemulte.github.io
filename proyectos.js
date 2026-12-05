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
    juego: "Monark",
    plataforma: "PC · STEAM",
    steam: 1539620,
    porcentaje: 83.6,
    estado: "Traduciendo",
    fecha: "2026-12-06",
    pedido: true,
    novedades: []
  }
];

/* PENDIENTES
   estado: "Pedido", "En estudio", "Próximamente" o "Traduciendo" */
const PENDIENTES = {
  comunidad: [
    { juego: "Monark", plataforma: "PC · STEAM", estado: "Traduciendo", steam: 1539620 }
  ],
  mios: []
};
