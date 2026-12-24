const menu = document.querySelector('#menu');
const nav = document.querySelector('nav');
function toggleMenu(open) {
  nav.classList.toggle('open', open);
  menu.setAttribute('aria-expanded', String(open));
}
menu.onclick = () => toggleMenu(!nav.classList.contains('open'));
nav.onclick = () => toggleMenu(false);
document.addEventListener('keydown', e => {
  if (e.key === 'Escape') toggleMenu(false);
});

const dialog = document.querySelector('dialog');
const video = dialog.querySelector('video');
document.querySelectorAll('[data-video]').forEach(button => {
  button.onclick = () => {
    const name = button.dataset.video;
    document.querySelector('#caption').textContent = button.getAttribute('aria-label').slice(5);
    video.poster = 'posters/' + name + '.webp';
    video.src = 'videos/' + name + '.mp4';
    dialog.showModal();
    video.play().catch(() => { /* Native controls remain available. */ });
  };
});
document.querySelector('#close').onclick = () => dialog.close();
dialog.onclose = () => {
  video.pause();
  video.removeAttribute('src');
  video.load();
};


// Keep most embers near the edges of the viewport.
const atmosphere = document.createElement('div');
atmosphere.className = 'embers';
atmosphere.setAttribute('aria-hidden', 'true');
const count = Math.min(155, Math.round(innerWidth / 11) + 32);
for (let i = 0; i < count; i++) {
  const ember = document.createElement('span');
  const edge = Math.random() ** 1.65 * 50;
  ember.style.left = (i % 2 ? edge : 100 - edge) + '%';
  const height = 35 + Math.random() * 72;
  ember.style.setProperty('--rise', -height + 'vh');
  ember.style.setProperty('--wind', (Math.random() - 0.5) * 62 + 'px');
  ember.style.setProperty('--still', 100 - Math.random() * height + '%');
  ember.style.setProperty('--size', (1.1 + Math.random() ** 2 * 2.2) + 'px');
  ember.style.setProperty('--light', (edge < 17 ? 1 : 0.6) * (0.5 + Math.random() / 2));
  ember.style.setProperty('--speed', (height / (5 + Math.random() * 6)) + 's');
  ember.style.setProperty('--delay', -Math.random() * 24 + 's');
  atmosphere.append(ember);
}
document.body.prepend(atmosphere);
const motion = document.createElement('button');
motion.id = 'motion';
motion.textContent = 'Pause embers';
motion.onclick = () => {
  const paused = atmosphere.classList.toggle('paused');
  motion.textContent = paused ? 'Resume embers' : 'Pause embers';
};
document.querySelector('footer a').before(motion);

function revealSample() {
  const sample = document.querySelector('details#debug');
  if (sample && location.hash === '#debug') sample.open = true;
}
window.addEventListener('hashchange', revealSample);
document.querySelector('a[href="#debug"]')?.addEventListener('click', () => {
  document.querySelector('details#debug').open = true;
});
revealSample();
