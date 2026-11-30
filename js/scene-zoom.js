/* Scene interaction.
   Tier 1: the drawn object is the link (in the SVG). Zooming a room swaps each
   object's target to its device page and reveals a name label beside it.
   Progressive enhancement: with JS off, every object still links to its issue. */
(function () {
  var scene = document.querySelector('[data-zoom]');
  if (!scene) return;

  var inner = scene.querySelector('.scene-inner');
  if (!inner) return;

  var rooms;
  try { rooms = JSON.parse(scene.getAttribute('data-rooms') || '[]'); } catch (e) { return; }

  var VB = parseFloat(scene.getAttribute('data-vb-w')) || 1200;
  var VH = parseFloat(scene.getAttribute('data-vb-h')) || 700;
  var MAX = 3.2;

  var bar = document.querySelector('[data-zoom-bar]');
  var buttons = bar ? Array.prototype.slice.call(bar.querySelectorAll('[data-room]')) : [];
  var resetBt = bar ? bar.querySelector('[data-zoom-reset]') : null;
  var capEl = document.querySelector('[data-zoom-caption]');
  var baseCap = capEl ? capEl.textContent : '';

  var hots = Array.prototype.slice.call(inner.querySelectorAll('a.hot'));
  var labels = Array.prototype.slice.call(inner.querySelectorAll('.devlabel'));
  var active = -1;

  function pxPerUnit() { return inner.clientWidth / VB; }

  function setTargets(deviceMode) {
    hots.forEach(function (a) {
      var to = deviceMode ? a.getAttribute('data-device') : a.getAttribute('data-issue');
      if (to) a.setAttribute('href', to);
      else a.setAttribute('href', deviceMode ? a.getAttribute('data-issue') : a.getAttribute('data-device'));
    });
  }

  function zoomTo(i) {
    if (i === active) return resetView();
    var r = rooms[i];
    if (!r || !r.box) return;

    var box = r.box;
    var s = Math.min(VB / box[2], VH / box[3]);
    s = Math.max(1, Math.min(s, MAX));

    var k = pxPerUnit() * s;
    inner.style.transformOrigin = '0 0';
    inner.style.transform = 'translate(' + (-box[0] * k) + 'px,' + (-box[1] * k) + 'px) scale(' + s + ')';
    scene.classList.add('is-zoomed');
    active = i;

    setTargets(true);

    labels.forEach(function (el) {
      var on = el.getAttribute('data-room') === String(i);
      el.hidden = !on;
      el.style.transform = 'translate(-50%,-50%) scale(' + (1 / s) + ')';
    });

    buttons.forEach(function (b, j) { b.setAttribute('aria-pressed', j === i ? 'true' : 'false'); });

    if (capEl) {
      var n = labels.filter(function (el) { return el.getAttribute('data-room') === String(i); }).length;
      capEl.textContent = r.name + ' close up — ' + n + ' devices' + (r.note ? ' · ' + r.note : '') +
        '. Clicking a device now opens its page.';
    }
  }

  function resetView() {
    inner.style.transform = 'none';
    scene.classList.remove('is-zoomed');
    active = -1;
    setTargets(false);
    labels.forEach(function (el) { el.hidden = true; });
    buttons.forEach(function (b) { b.setAttribute('aria-pressed', 'false'); });
    if (capEl) capEl.textContent = baseCap;
  }

  buttons.forEach(function (b) {
    b.addEventListener('click', function () { zoomTo(parseInt(b.getAttribute('data-room'), 10)); });
  });
  if (resetBt) resetBt.addEventListener('click', resetView);

  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape' && active !== -1) resetView();
  });

  /* legend <-> drawing hover sync: hovering the list lights the object */
  document.querySelectorAll('.legend li[data-target]').forEach(function (li) {
    var target = li.getAttribute('data-target');
    var obj = inner.querySelector('a.hot[data-obj="' + target + '"]');
    if (!obj) return;
    li.addEventListener('mouseenter', function () { obj.classList.add('lit'); });
    li.addEventListener('mouseleave', function () { obj.classList.remove('lit'); });
    li.addEventListener('focusin', function () { obj.classList.add('lit'); });
    li.addEventListener('focusout', function () { obj.classList.remove('lit'); });
  });

  /* the reverse: hovering the object highlights its row */
  hots.forEach(function (a) {
    var id = a.getAttribute('data-obj');
    var li = document.querySelector('.legend li[data-target="' + id + '"]');
    var lift = inner.querySelector('.lift[data-obj="' + id + '"]');
    function on() { if (li) li.classList.add('lit'); if (lift) lift.classList.add('lit'); }
    function off() { if (li) li.classList.remove('lit'); if (lift) lift.classList.remove('lit'); }
    a.addEventListener('mouseenter', on);
    a.addEventListener('mouseleave', off);
    a.addEventListener('focus', on);
    a.addEventListener('blur', off);
  });

  var t;
  window.addEventListener('resize', function () {
    if (active === -1) return;
    clearTimeout(t);
    t = setTimeout(function () { var i = active; active = -1; zoomTo(i); }, 150);
  });

  setTargets(false);
}());
