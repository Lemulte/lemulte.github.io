// Fichas de juego (juegos/*.html): menú en móvil y visor de capturas
const toggle = document.querySelector('.menu-toggle');
const nav = document.querySelector('.nav');
if (toggle && nav) toggle.addEventListener('click', () => toggle.setAttribute('aria-expanded', String(nav.classList.toggle('open'))));

const shots = [...document.querySelectorAll('.shot img')].map(i => i.src);
if (shots.length) {
  const titulo = document.querySelector('h1').textContent;
  const lb = document.createElement('div');
  lb.className = 'lightbox'; lb.hidden = true;
  lb.innerHTML = '<button class="lb-close" aria-label="Cerrar">✕</button><button class="lb-prev" aria-label="Anterior">‹</button><figure><img alt=""><figcaption></figcaption></figure><button class="lb-next" aria-label="Siguiente">›</button>';
  document.body.appendChild(lb);
  let idx = 0;
  const mostrar = () => {
    lb.querySelector('img').src = shots[idx];
    lb.querySelector('img').alt = `${titulo} — captura ${idx + 1}`;
    lb.querySelector('figcaption').textContent = `${titulo} · ${idx + 1} / ${shots.length}`;
    lb.querySelector('.lb-prev').hidden = lb.querySelector('.lb-next').hidden = shots.length < 2;
  };
  const cerrar = () => { lb.hidden = true; document.body.style.overflow = ''; };
  const mover = d => { idx = (idx + d + shots.length) % shots.length; mostrar(); };
  document.querySelectorAll('.shot').forEach(b => b.addEventListener('click', () => { idx = +b.dataset.i; mostrar(); lb.hidden = false; document.body.style.overflow = 'hidden'; }));
  lb.querySelector('.lb-close').onclick = cerrar;
  lb.querySelector('.lb-prev').onclick = e => { e.stopPropagation(); mover(-1); };
  lb.querySelector('.lb-next').onclick = e => { e.stopPropagation(); mover(1); };
  lb.addEventListener('click', e => { if (e.target === lb) cerrar(); });
  document.addEventListener('keydown', e => {
    if (lb.hidden) return;
    if (e.key === 'Escape') cerrar();
    if (e.key === 'ArrowRight') mover(1);
    if (e.key === 'ArrowLeft') mover(-1);
  });
  let x0 = null;
  lb.addEventListener('touchstart', e => { x0 = e.touches[0].clientX; }, { passive: true });
  lb.addEventListener('touchend', e => {
    if (x0 === null) return;
    const dx = e.changedTouches[0].clientX - x0;
    if (Math.abs(dx) > 40) mover(dx < 0 ? 1 : -1);
    x0 = null;
  });
}
