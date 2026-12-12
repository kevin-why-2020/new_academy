const root = document.documentElement;
const all = selector => document.querySelectorAll(selector);
document.querySelector('#language').onclick = () => {
  root.lang = root.lang === 'en' ? 'zh-CN' : 'en';
  try { localStorage.setItem('hw-language', root.lang); } catch {}
};
document.querySelector('#print')?.addEventListener('click', () => window.print());
for (const button of all('[data-filter]')) {
  button.onclick = () => {
    const key = button.dataset.filter;
    for (const item of all('[data-filter]')) item.setAttribute('aria-pressed', item === button);
    for (const paper of all('article')) paper.hidden = key !== 'all' && paper.dataset.kind !== key;
    document.querySelector('#manuscripts').hidden = !['all', 'manuscript'].includes(key);
  };
}
for (const detail of all('details')) {
  detail.ontoggle = () => {
    if (detail.open) {
      for (const other of detail.parentElement.querySelectorAll('details')) {
        if (other !== detail) other.open = false;
      }
    }
  };
}
for (const button of all('.copy')) {
  const initial = button.innerHTML;
  button.onclick = async () => {
    const code = button.nextElementSibling;
    try {
      await navigator.clipboard.writeText(code.textContent);
      button.textContent = root.lang === 'en' ? 'Copied' : '已复制';
    } catch {
      getSelection().selectAllChildren(code);
      button.textContent = root.lang === 'en' ? 'Press Ctrl/Cmd+C' : '请按 Ctrl/Cmd+C';
    }
    setTimeout(() => { button.innerHTML = initial; }, 2200);
  };
}
const modal = document.querySelector('dialog');
if (modal.showModal) {
  for (const figure of all('.figure')) {
    figure.onclick = event => {
      if (event.metaKey || event.ctrlKey) return;
      event.preventDefault();
      const image = modal.querySelector('img');
      image.src = figure.href;
      image.alt = figure.querySelector('img').alt;
      modal.showModal();
    };
  }
  modal.onclick = event => { if (event.target.tagName !== 'IMG') modal.close(); };
}

// A static wave of points behind the portrait, redrawn only when its container resizes.
const canvas = document.querySelector('canvas');
if (canvas && 'ResizeObserver' in window) {
  new ResizeObserver(() => {
    const w = canvas.clientWidth, h = canvas.clientHeight;
    const ratio = Math.min(devicePixelRatio, 2);
    canvas.width = w * ratio;
    canvas.height = h * ratio;
    const ctx = canvas.getContext('2d');
    ctx.scale(ratio, ratio);
    const small = w <= 780;
    const start = small ? w * 0.48 : w * 0.40;
    const height = small ? 180 : h;
    for (let i = 0; i < 44; i++) {
      const t = i / 43;
      for (let x = start; x < w; x += small ? 5 : 8) {
        const u = (x-start)/(w-start);
        const y = height * (0.7 - u*.36 + .19*Math.sin(6.9*u + t*2.9) + t*.45);
        ctx.fillStyle = 'rgba(47,119,208,' + (u*u*.51*(small ? .56 : 1)) + ')';
        ctx.beginPath();
        ctx.arc(x,y,(.7 + .65*t)*(small ? .62 : 1),0,2*Math.PI);
        ctx.fill();
      }
    }
  }).observe(canvas.parentElement);
}
