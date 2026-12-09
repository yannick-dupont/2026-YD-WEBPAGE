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

  // Blog category filter
  var filters = document.querySelectorAll('.blog-filters button');
  var list = document.querySelector('[data-blog-list]');
  filters.forEach(function (b) {
    b.addEventListener('click', function () {
      var cat = b.dataset.cat;
      filters.forEach(function (o) { o.setAttribute('aria-pressed', String(o === b)); });
      list.querySelectorAll(':scope > div').forEach(function (d) { d.hidden = !!cat && d.dataset.cat !== cat; });
    });
  });

  // Image sliders
  document.querySelectorAll('[data-slider]').forEach(function (s) {
    // The track never scrolls on its own (overflow: hidden); only arrows, keys and swipes move it.
    var track = s.querySelector('.slides');
    var n = track.children.length;
    var cur = s.querySelector('[data-current]');
    var i = 0;
    function go(next, smooth) {
      i = (next + n) % n;
      track.scrollTo({ left: i * track.clientWidth, behavior: smooth === false ? 'auto' : 'smooth' });
      cur.textContent = i + 1;
    }
    s.querySelector('.prev').addEventListener('click', function () { go(i - 1); });
    s.querySelector('.next').addEventListener('click', function () { go(i + 1); });
    track.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowLeft') { e.preventDefault(); go(i - 1); }
      if (e.key === 'ArrowRight') { e.preventDefault(); go(i + 1); }
    });
    // Block trackpad / wheel scrolling inside the box; the page scrolls instead.
    track.addEventListener('wheel', function (e) {
      if (Math.abs(e.deltaX) > Math.abs(e.deltaY)) e.preventDefault();
    }, { passive: false });
    // Touch swipe
    var x0 = null;
    track.addEventListener('touchstart', function (e) { x0 = e.touches[0].clientX; }, { passive: true });
    track.addEventListener('touchend', function (e) {
      if (x0 === null) return;
      var dx = e.changedTouches[0].clientX - x0; x0 = null;
      if (Math.abs(dx) > 40) go(dx < 0 ? i + 1 : i - 1);
    }, { passive: true });
    window.addEventListener('resize', function () { go(i, false); });
  });
})();
