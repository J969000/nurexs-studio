(() => {
  'use strict';
  document.querySelectorAll('h1 .w').forEach((word, i) => word.style.setProperty('--i', i));

  const reduced = window.matchMedia('(prefers-reduced-motion: reduce)');
  const videos = [...document.querySelectorAll('video[data-src]')];
  const controls = [...document.querySelectorAll('.motion-toggle')];
  const visible = new Set();
  const near = new Set();
  let paused = false;
  // Videos wait until the page has loaded, so the first image and text arrive first.
  let ready = document.readyState === 'complete';

  function syncVideo(video) {
    if (reduced.matches || paused || document.hidden || !visible.has(video)) {
      video.pause();
      return;
    }
    if (video.hasAttribute('src') && !video.dataset.failed) {
      const promise = video.play();
      if (promise) promise.catch(() => { /* Autoplay denial keeps the poster visible. */ });
    }
  }
  function loadVideo(video) {
    if (!ready || reduced.matches || paused || document.hidden || video.hasAttribute('src')) return;
    video.muted = true;
    video.src = video.dataset.src;
    video.load();
  }
  function sync() {
    controls.forEach((control) => {
      control.hidden = reduced.matches;
      control.setAttribute('aria-label', paused ? 'Play all motion' : 'Pause all motion');
      control.title = paused ? 'Play all motion' : 'Pause all motion';
      const label = control.querySelector('.motion-label');
      if (label) label.textContent = paused ? 'Play motion' : 'Pause motion';
    });
    document.documentElement.classList.toggle('motion-paused', paused);
    near.forEach(loadVideo);
    videos.forEach(syncVideo);
  }
  videos.forEach((video) => {
    video.addEventListener('playing', () => {
      video.classList.add('is-playing');
      // Recheck in case visibility changed while play() was pending.
      syncVideo(video);
    });
    video.addEventListener('error', () => {
      video.dataset.failed = 'true';
      video.classList.remove('is-playing');
    });
    video.addEventListener('canplay', () => syncVideo(video));
  });
  controls.forEach((control) => control.addEventListener('click', () => {
    paused = !paused;
    sync();
  }));
  document.addEventListener('visibilitychange', sync);
  reduced.addEventListener('change', () => {
    if (reduced.matches) {
      videos.forEach((video) => {
        video.pause();
        video.classList.remove('is-playing');
        if (video.hasAttribute('src')) {
          video.removeAttribute('src');
          delete video.dataset.failed;
          video.load();
        }
      });
    }
    sync();
  });

  if ('IntersectionObserver' in window) {
    const loader = new IntersectionObserver((entries) => {
      entries.forEach(({ target, isIntersecting }) => {
        if (isIntersecting) { near.add(target); loadVideo(target); }
        else near.delete(target);
      });
    }, { rootMargin: '250px' });
    const playback = new IntersectionObserver((entries) => {
      entries.forEach(({ target, isIntersecting }) => {
        if (isIntersecting) visible.add(target);
        else visible.delete(target);
        syncVideo(target);
      });
    }, { threshold: 0 });
    videos.forEach((video) => { loader.observe(video); playback.observe(video); });

    const cards = [...document.querySelectorAll('.reveal')];
    const reveal = new IntersectionObserver((entries) => {
      entries.forEach(({ target, isIntersecting }) => {
        if (!isIntersecting) return;
        target.classList.remove('is-pending');
        target.classList.add('is-visible');
        reveal.unobserve(target);
      });
    }, { threshold: 0.08 });
    if (!reduced.matches) cards.forEach((card) => {
      const index = [...card.parentElement.children].indexOf(card);
      card.style.setProperty('--delay', `${Math.min(index, 2) * 70}ms`);
      card.style.setProperty('--tilt', `${index % 2 ? -2.5 : 2.5}deg`);
      card.classList.add('is-pending');
      reveal.observe(card);
    });
    sync();
  }

  if (!ready) window.addEventListener('load', () => {
    setTimeout(() => { ready = true; near.forEach(loadVideo); }, 600);
  }, { once: true });

  // Scroll drift for the stickers and pointer tilt for the portrait card.
  const stickers = [...document.querySelectorAll('[data-depth]')];
  const tilt = document.querySelector('[data-tilt]');
  const still = () => reduced.matches || paused;
  let queued = false;
  window.addEventListener('scroll', () => {
    if (queued || still()) return;
    queued = true;
    requestAnimationFrame(() => {
      queued = false;
      const y = Math.min(window.scrollY, 900);
      stickers.forEach((el) => el.style.setProperty('--py', `${(y * el.dataset.depth).toFixed(1)}px`));
    });
  }, { passive: true });
  if (tilt && window.matchMedia('(hover: hover) and (pointer: fine)').matches) {
    const reset = () => ['--rx', '--ry'].forEach((name) => tilt.style.setProperty(name, '0deg'));
    tilt.closest('section').addEventListener('pointermove', (event) => {
      if (still()) { reset(); return; }
      const box = tilt.getBoundingClientRect();
      const x = (event.clientX - box.left - box.width / 2) / window.innerWidth;
      const y = (event.clientY - box.top - box.height / 2) / window.innerHeight;
      tilt.style.setProperty('--ry', `${(x * 14).toFixed(2)}deg`);
      tilt.style.setProperty('--rx', `${(-y * 10).toFixed(2)}deg`);
    });
    tilt.closest('section').addEventListener('pointerleave', reset);
  }
})();
