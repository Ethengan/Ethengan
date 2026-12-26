(() => {
  const root = document.documentElement;

  // ----- theme toggle -----
  const toggle = document.getElementById('theme-toggle');
  if (toggle) {
    toggle.addEventListener('click', () => {
      const next = root.dataset.theme === 'dark' ? 'light' : 'dark';
      root.dataset.theme = next;
      try { localStorage.setItem('theme', next); } catch (e) {}
    });
  }

  // ----- pointer-follow glow in the hero -----
  const hero = document.querySelector('.hero');
  if (hero && window.matchMedia('(hover: hover)').matches) {
    hero.addEventListener('pointermove', (e) => {
      const r = hero.getBoundingClientRect();
      hero.style.setProperty('--mx', `${e.clientX - r.left}px`);
      hero.style.setProperty('--my', `${e.clientY - r.top}px`);
    });
  }

  // ----- reveal cards on scroll -----
  const cards = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window) {
    const io = new IntersectionObserver((entries) => {
      for (const entry of entries) {
        if (entry.isIntersecting) {
          entry.target.classList.add('is-visible');
          io.unobserve(entry.target);
        }
      }
    }, { threshold: 0.15 });
    cards.forEach((el) => io.observe(el));
  } else {
    cards.forEach((el) => el.classList.add('is-visible'));
  }

  // ----- copy email -----
  const copyBtn = document.getElementById('copy-email');
  if (copyBtn) {
    const email = copyBtn.dataset.email || '';
    const original = copyBtn.textContent;
    let timer;
    copyBtn.addEventListener('click', async () => {
      let ok = false;
      try {
        await navigator.clipboard.writeText(email);
        ok = true;
      } catch (e) {
        const ta = document.createElement('textarea');
        ta.value = email;
        ta.style.position = 'fixed';
        ta.style.opacity = '0';
        document.body.appendChild(ta);
        ta.select();
        ok = document.execCommand('copy');
        ta.remove();
      }
      copyBtn.textContent = ok ? '已复制 ✓' : email;
      clearTimeout(timer);
      timer = setTimeout(() => { copyBtn.textContent = original; }, 1600);
    });
  }
})();
