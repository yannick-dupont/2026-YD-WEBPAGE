(function () {
  var root = document.documentElement;

  // Dark mode toggle (remembers choice; otherwise follows the OS setting)
  var toggle = document.querySelector('.theme-toggle');
  function isDark() {
    var t = root.dataset.theme;
    return t ? t === 'dark' : window.matchMedia('(prefers-color-scheme: dark)').matches;
  }
  function sync() { if (toggle) toggle.setAttribute('aria-pressed', String(isDark())); }
  sync();
  if (toggle) toggle.addEventListener('click', function () {
    var next = isDark() ? 'light' : 'dark';
    root.dataset.theme = next;
    try { localStorage.setItem('yd-theme', next); } catch (e) {}
    sync();
  });

  // Fullscreen menu
  var btn = document.querySelector('.menu-toggle');
  var menu = document.getElementById('fullscreen-menu');
  function setMenu(open) {
    btn.setAttribute('aria-expanded', String(open));
    btn.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
    menu.hidden = !open;
    document.body.classList.toggle('menu-open', open);
  }
  if (btn && menu) {
    btn.addEventListener('click', function () { setMenu(menu.hidden); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !menu.hidden) { setMenu(false); btn.focus(); } });
  }

  // Back-to-top arrow
  var top = document.querySelector('.to-top');
  if (top) {
    var onScroll = function () { top.classList.toggle('show', window.scrollY > 600); };
    window.addEventListener('scroll', onScroll, { passive: true });
    onScroll();
  }

  // Image sliders
  document.querySelectorAll('[data-slider]').forEach(function (s) {
    var track = s.querySelector('.slides');
    var n = track.children.length;
    var cur = s.querySelector('[data-current]');
    function index() { return Math.round(track.scrollLeft / track.clientWidth); }
    function go(i) { i = (i + n) % n; track.scrollTo({ left: i * track.clientWidth, behavior: 'smooth' }); }
    s.querySelector('.prev').addEventListener('click', function () { go(index() - 1); });
    s.querySelector('.next').addEventListener('click', function () { go(index() + 1); });
    track.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowLeft') { e.preventDefault(); go(index() - 1); }
      if (e.key === 'ArrowRight') { e.preventDefault(); go(index() + 1); }
    });
    track.addEventListener('scroll', function () { cur.textContent = index() + 1; }, { passive: true });
  });
})();
