(function () {
  'use strict';
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  function openItem(acc, btn, content) {
    acc.classList.add('t849__opened');
    btn.setAttribute('aria-expanded', 'true');
    content.removeAttribute('hidden');
    content.style.display = 'block';
    if (reduce) { content.style.maxHeight = ''; content.style.opacity = ''; return; }
    var h = content.scrollHeight;
    content.style.maxHeight = '0px';
    content.style.opacity = '0';
    requestAnimationFrame(function () {
      content.style.maxHeight = h + 'px';
      content.style.opacity = '1';
    });
    content.addEventListener('transitionend', function onEnd(e) {
      if (e.propertyName !== 'max-height') return;
      content.style.maxHeight = '';
      content.removeEventListener('transitionend', onEnd);
    });
  }

  function closeItem(acc, btn, content) {
    acc.classList.remove('t849__opened');
    btn.setAttribute('aria-expanded', 'false');
    if (reduce) {
      content.style.display = 'none';
      content.setAttribute('hidden', '');
      return;
    }
    content.style.maxHeight = content.scrollHeight + 'px';
    content.style.opacity = '1';
    requestAnimationFrame(function () {
      content.style.maxHeight = '0px';
      content.style.opacity = '0';
    });
    content.addEventListener('transitionend', function onEnd(e) {
      if (e.propertyName !== 'max-height') return;
      content.style.display = 'none';
      content.style.maxHeight = '';
      content.style.opacity = '';
      content.setAttribute('hidden', '');
      content.removeEventListener('transitionend', onEnd);
    });
  }

  Array.prototype.forEach.call(document.querySelectorAll('.t849__accordion'), function (acc) {
    var btn = acc.querySelector('.t849__trigger-button');
    var content = acc.querySelector('.t849__content');
    if (!btn || !content) return;
    btn.addEventListener('click', function () {
      if (btn.getAttribute('aria-expanded') === 'true') closeItem(acc, btn, content);
      else openItem(acc, btn, content);
    });
  });
})();
