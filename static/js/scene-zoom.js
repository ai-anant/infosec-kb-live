/* Second tier: zoom the scene into one room and reveal the devices in it.
   Progressive enhancement — without JS the scene and its issue hotspots work as before. */
(function () {
  var scene = document.querySelector('[data-zoom]');
  if (!scene) return;

  var inner  = scene.querySelector('.scene-inner');
  var svg    = inner ? inner.querySelector('svg') : null;
  if (!inner || !svg) return;

  var rooms;
  try { rooms = JSON.parse(scene.getAttribute('data-rooms') || '[]'); } catch (e) { return; }
  if (!rooms.length) return;

  var VB  = parseFloat(scene.getAttribute('data-vb-w')) || 1200;
  var VH  = parseFloat(scene.getAttribute('data-vb-h')) || 700;
  var MAX = 3.2;

  var bar     = document.querySelector('[data-zoom-bar]');
  var buttons = bar ? Array.prototype.slice.call(bar.querySelectorAll('[data-room]')) : [];
  var resetBt = bar ? bar.querySelector('[data-zoom-reset]') : null;
  var capEl   = document.querySelector('[data-zoom-caption]');
  var baseCap = capEl ? capEl.textContent : '';

  var tier1   = Array.prototype.slice.call(inner.querySelectorAll('.hotspot:not(.detail)'));
  var details = Array.prototype.slice.call(inner.querySelectorAll('.hotspot.detail'));
  var active  = -1;

  function pxPerUnit() { return inner.clientWidth / VB; }

  function scaleDot(el, s) {
    el.style.transform = 'translate(-50%,-50%) scale(' + (1 / s) + ')';
  }

  function zoomTo(i) {
    if (i === active) return resetView();
    var r = rooms[i];
    if (!r || !r.box) return;

    var box = r.box;
    var s = Math.min(VB / box[2], VH / box[3]);
    s = Math.max(1, Math.min(s, MAX));

    var k  = pxPerUnit() * s;
    var tx = -box[0] * k;
    var ty = -box[1] * k;

    inner.style.transformOrigin = '0 0';
    inner.style.transform = 'translate(' + tx + 'px,' + ty + 'px) scale(' + s + ')';
    scene.classList.add('is-zoomed');
    active = i;

    tier1.forEach(function (el) {
      el.style.opacity = '0';
      el.style.pointerEvents = 'none';
      el.setAttribute('aria-hidden', 'true');
    });

    details.forEach(function (el) {
      var on = el.getAttribute('data-room-idx') === String(i);
      el.hidden = !on;
      el.removeAttribute('aria-hidden');
      scaleDot(el, s);
    });

    buttons.forEach(function (b, j) {
      b.setAttribute('aria-pressed', j === i ? 'true' : 'false');
    });

    if (capEl) {
      var n = details.filter(function (el) { return el.getAttribute('data-room-idx') === String(i); }).length;
      capEl.textContent = r.name + ' close up — ' + n + ' devices' + (r.note ? ' · ' + r.note : '');
    }
  }

  function resetView() {
    inner.style.transform = 'none';
    scene.classList.remove('is-zoomed');
    active = -1;

    tier1.forEach(function (el) {
      el.style.opacity = '';
      el.style.pointerEvents = '';
      el.removeAttribute('aria-hidden');
    });
    details.forEach(function (el) { el.hidden = true; });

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

  var t;
  window.addEventListener('resize', function () {
    if (active === -1) return;
    clearTimeout(t);
    t = setTimeout(function () { var i = active; active = -1; zoomTo(i); }, 150);
  });

  details.forEach(function (el) { el.hidden = true; });
}());
