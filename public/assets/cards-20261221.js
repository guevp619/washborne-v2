/* Homepage cards on phones and tablets: the Swipe, Back and Next buttons, the progress bars, and one small nudge
   that shows the cards move. Swiping itself is plain scrolling and works without this file. */
(function () {
  var box = document.querySelector('[data-qa]');
  if (!box) return;
  var rail = box.querySelector('.qa-rail'), track = box.querySelector('.qa-track');
  var cards = track.children, bars = box.querySelectorAll('.qa-bars i');
  var next = box.querySelector('.qa-next'), back = box.querySelector('.qa-back'), swipe = box.querySelector('.qa-swipe');
  var label = next.querySelector('span'), swipeLabel = swipe.querySelector('span');
  var last = cards.length - 1, at = -1, moved = false;
  var calm = window.matchMedia('(prefers-reduced-motion: reduce)');

  function step() { return cards.length > 1 ? cards[1].offsetLeft - cards[0].offsetLeft : 1; }
  function show(n) {
    if (n === at) return;
    at = n;
    for (var i = 0; i < bars.length; i++) bars[i].className = i <= n ? 'is-on' : '';
    back.disabled = n === 0;
    label.textContent = n === last ? 'Start again' : 'Next question';
    swipeLabel.textContent = n === last ? 'Start again' : 'Swipe';
  }
  function read() {
    /* On desktop all six cards show at once, so the row is not a stop for the Tab key. */
    rail.tabIndex = rail.scrollWidth > rail.clientWidth + 2 ? 0 : -1;
    var end = rail.scrollLeft + rail.clientWidth >= rail.scrollWidth - 4;
    show(end && rail.scrollLeft > 0 ? last : Math.max(0, Math.min(last, Math.round(rail.scrollLeft / step()))));
  }
  function go(n) {
    moved = true;
    rail.scrollTo({ left: n * step(), behavior: calm.matches ? 'auto' : 'smooth' });
  }
  function forward() { go(at >= last ? 0 : at + 1); }

  next.addEventListener('click', forward);
  swipe.addEventListener('click', forward);
  back.addEventListener('click', function () {
    /* Tablets show two or three cards at once, so the last positions share the same end point: step back past it. */
    var end = rail.scrollWidth - rail.clientWidth, n = at - 1;
    while (n > 0 && n * step() >= end - 4) n--;
    go(Math.max(0, n));
  });
  rail.addEventListener('scroll', function () { if (rail.scrollLeft > 6) moved = true; read(); }, { passive: true });
  window.addEventListener('resize', read);
  read();

  if ('IntersectionObserver' in window) {
    var seen = new IntersectionObserver(function (entries) {
      if (!entries[0].isIntersecting) return;
      seen.disconnect();
      setTimeout(function () { if (!moved) track.classList.add('is-nudge'); }, 900);
    }, { threshold: 0.35 });
    seen.observe(rail);
  }
  rail.addEventListener('touchstart', function () { track.classList.remove('is-nudge'); }, { passive: true });
})();
