/* hero rotation: ek ke baad ek series, link hamesha usi series ka jo dikh rahi hai */
(function () {
  var root = document.getElementById('hero-rot');
  if (!root) return;
  var slides = [].slice.call(root.querySelectorAll('.hero-slide'));
  if (slides.length < 2) return;
  var dotsBox = document.getElementById('hero-dots');
  var dots = dotsBox ? [].slice.call(dotsBox.querySelectorAll('.hero-dot')) : [];
  var sticky = document.querySelector('.mobile-cta a');
  var DELAY = 5500;
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var i = 0, timer = null;

  function show(n) {
    i = (n + slides.length) % slides.length;
    slides.forEach(function (s, k) {
      var on = k === i;
      s.classList.toggle('is-active', on);
      s.setAttribute('aria-hidden', on ? 'false' : 'true');
    });
    dots.forEach(function (d, k) {
      d.classList.toggle('is-on', k === i);
      if (k === i) { d.setAttribute('aria-current', 'true'); }
      else { d.removeAttribute('aria-current'); }
    });
    var s = slides[i];
    if (sticky && s.getAttribute('data-pf')) { sticky.setAttribute('href', s.getAttribute('data-pf')); }
  }
  function start() { if (reduce) return; stop(); timer = setInterval(function () { show(i + 1); }, DELAY); }
  function stop() { if (timer) { clearInterval(timer); timer = null; } }

  if (dotsBox) dotsBox.hidden = false;
  show(0);
  dots.forEach(function (d, k) { d.addEventListener('click', function () { show(k); }); });
  root.addEventListener('mouseenter', stop);
  root.addEventListener('mouseleave', start);
  root.addEventListener('focusin', stop);
  root.addEventListener('focusout', function (e) { if (!root.contains(e.relatedTarget)) start(); });
  document.addEventListener('visibilitychange', function () { if (document.hidden) stop(); else start(); });
  document.addEventListener('keydown', function (e) {
    if (!root.contains(e.target) && e.target !== document.body) return;
    if (e.key === 'ArrowRight') { show(i + 1); e.preventDefault(); }
    else if (e.key === 'ArrowLeft') { show(i - 1); e.preventDefault(); }
  });
  start();
})();


/* episode numbers ko latest.json se fresh rakhta hai (index par latest.js load) */
(function () {
  if (document.querySelector('script[src="/pocketfm/latest.js"]')) return;
  var s = document.createElement('script');
  s.src = '/pocketfm/latest.js';
  s.defer = true;
  document.head.appendChild(s);
})();
