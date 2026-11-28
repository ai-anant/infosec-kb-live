/* Filter the device index by environment. Progressive enhancement: without JS every card shows. */
(function () {
  var bar = document.querySelector('[data-filter-bar]');
  var target = document.querySelector('[data-filter-target]');
  if (!bar || !target) return;

  var buttons = Array.prototype.slice.call(bar.querySelectorAll('[data-filter]'));
  var cards = Array.prototype.slice.call(target.querySelectorAll('[data-env]'));

  // fill in the counts for each environment
  buttons.forEach(function (b) {
    var key = b.getAttribute('data-filter');
    if (key === 'all' || b.querySelector('span')) return;
    var n = cards.filter(function (c) { return (' ' + c.getAttribute('data-env') + ' ').indexOf(' ' + key + ' ') > -1; }).length;
    var s = document.createElement('span');
    s.textContent = n;
    b.appendChild(s);
  });

  function apply(key) {
    cards.forEach(function (c) {
      var envs = ' ' + (c.getAttribute('data-env') || '') + ' ';
      c.hidden = key !== 'all' && envs.indexOf(' ' + key + ' ') === -1;
    });
    buttons.forEach(function (b) {
      b.setAttribute('aria-pressed', b.getAttribute('data-filter') === key ? 'true' : 'false');
    });
  }

  buttons.forEach(function (b) {
    b.addEventListener('click', function () { apply(b.getAttribute('data-filter')); });
  });
}());
