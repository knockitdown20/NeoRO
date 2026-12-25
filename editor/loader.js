/* NeoRO in-page editor, first step. Does nothing unless this browser holds an editing key (or practice mode is on). */
(function () {
  'use strict';
  var me = document.currentScript, on = false;
  try { on = !!(localStorage.getItem('neoro-editor-key') || sessionStorage.getItem('neoro-editor-practice')); } catch (e) { return; }
  if (!on || !me) return;
  window.NeoROPage = { page: me.getAttribute('data-page'), root: me.getAttribute('data-root'), title: me.getAttribute('data-title') };
  var css = document.createElement('link');
  css.rel = 'stylesheet'; css.href = NeoROPage.root + 'editor/editor.css';
  document.head.appendChild(css);
  ['core.js', 'editor.js'].forEach(function (f) {
    var s = document.createElement('script');
    s.src = NeoROPage.root + 'editor/' + f; s.async = false;
    document.head.appendChild(s);
  });
})();
