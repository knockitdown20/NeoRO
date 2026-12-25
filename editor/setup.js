/* NeoRO editor set-up page (edit.html): the key, practice mode and the list of edited pages. */
(function () {
  'use strict';
  var C = window.NeoROCore, $ = function (id) { return document.getElementById(id); };
  var box = $('nro-key'), out = $('nro-result');
  function has() { try { return localStorage.getItem(C.KEY); } catch (e) { return null; } }
  function show() {
    var on = !!has();
    $('nro-have').hidden = !on; $('nro-need').hidden = on;
  }
  function say(text, good) { out.textContent = text; out.className = good ? 'nro-good' : 'nro-bad'; }

  $('nro-form').addEventListener('submit', async function (e) {
    e.preventDefault();
    var key = box.value.trim();
    if (!key) return say('Paste your key first.');
    if (/^gh[opsur]_/.test(key)) return say('This kind of key opens all your repositories. Make a fine-grained one with step 1 instead; it starts with github_pat_.');
    if (!/^github_pat_\w+$/.test(key)) return say("This doesn't look like a GitHub key. A fine-grained key starts with github_pat_.");
    $('nro-save').disabled = true;
    say('Checking the key with GitHub…', true);
    try {
      await new C.GitHub(key).check();
      localStorage.setItem(C.KEY, key);
      sessionStorage.removeItem(C.PRACTICE);
      box.value = ''; out.textContent = '';
      show();
    } catch (x) { say(x.kind ? x.message : "The key couldn't be saved in this browser. Private windows may not allow it."); }
    $('nro-save').disabled = false;
  });
  $('nro-forget').addEventListener('click', function () {
    if (!confirm('Remove the key from this browser? The Edit button goes away here until you add a key again.')) return;
    localStorage.removeItem(C.KEY);
    show();
  });
  $('nro-practice').addEventListener('click', function () {
    try { sessionStorage.setItem(C.PRACTICE, '1'); location.href = 'index.html'; } catch (e) { say("This browser doesn't allow practice mode."); }
  });
  show();
})();
