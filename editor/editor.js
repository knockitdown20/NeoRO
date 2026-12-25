/* NeoRO in-page editor: the buttons, typing, and moving and resizing pictures. Saving is in core.js. */
(function () {
  'use strict';
  var C = window.NeoROCore, P = window.NeoROPage;
  if (!C || !P || window.NeoROEditor) return;

  var PLACEHOLDER = 'Write a caption';
  var area = document.querySelector('.mw-body-content');
  if (!area) return;
  var S = { mode: 'idle', key: null, gh: null, base: '', start: '', rev: '', pending: [], touched: false, images: {}, unit: null, known: new WeakSet() };
  try { S.key = localStorage.getItem(C.KEY); } catch (e) { /* no storage: practice only */ }
  if (S.key) S.gh = new C.GitHub(S.key);

  // ------------------------------------------------------------ small helpers

  function make(tag, props, kids) {
    var el = document.createElement(tag);
    Object.keys(props || {}).forEach(function (k) {
      if (k === 'on') Object.keys(props.on).forEach(function (e) { el.addEventListener(e, props.on[e]); });
      else if (k in el && k !== 'style') el[k] = props[k];
      else el.setAttribute(k, props[k]);
    });
    (kids || []).forEach(function (c) { if (c) el.appendChild(typeof c === 'string' ? document.createTextNode(c) : c); });
    return el;
  }
  function icon(d) {
    var s = document.createElementNS('http://www.w3.org/2000/svg', 'svg');
    s.setAttribute('viewBox', '0 0 24 24'); s.setAttribute('aria-hidden', 'true');
    var p = document.createElementNS('http://www.w3.org/2000/svg', 'path');
    p.setAttribute('d', d); s.appendChild(p);
    return s;
  }
  var ICON = {
    undo: 'M9 14 4 9l5-5M4 9h10a6 6 0 0 1 0 12h-3', redo: 'm15 14 5-5-5-5M20 9H10a6 6 0 0 0 0 12h3',
    link: 'M10 14a4 4 0 0 0 6 0l3-3a4 4 0 0 0-6-6l-1 1M14 10a4 4 0 0 0-6 0l-3 3a4 4 0 0 0 6 6l1-1',
    picture: 'M4 5h16v14H4zM4 16l5-5 4 4 3-3 4 4M15.5 9.5h.01', past: 'M12 7v5l3 2M3 12a9 9 0 1 0 3-6.7L3 8M3 3v5h5',
    left: 'M4 5h16M4 19h16M4 9h7v6H4zM14 10h6M14 14h6', center: 'M4 5h16M4 19h16M8 9h8v6H8z', right: 'M4 5h16M4 19h16M13 9h7v6h-7zM4 10h6M4 14h6',
    up: 'M12 19V5M6 11l6-6 6 6', down: 'M12 5v14M6 13l6 6 6-6', bin: 'M5 7h14M10 7V4h4v3M7 7l1 13h8l1-13M10 11v5M14 11v5', close: 'M6 6l12 12M18 6 6 18', pen: 'M4 20l4-1L19 8l-3-3L5 16zM14 7l3 3'
  };
  function button(label, content, act, cls) {
    var b = make('button', { type: 'button', className: cls || '', title: label, on: { click: function (e) { e.preventDefault(); act(e); } } }, [ICON[content] ? icon(ICON[content]) : content]);
    b.setAttribute('aria-label', label);
    // Keep the caret in the text when a button is pressed.
    b.addEventListener('mousedown', function (e) { e.preventDefault(); });
    return b;
  }
  function when(iso) {
    var d = new Date(iso);
    return d.toLocaleDateString(undefined, { day: 'numeric', month: 'short', year: 'numeric' }) + ', ' + d.toLocaleTimeString(undefined, { hour: '2-digit', minute: '2-digit' });
  }
  function today() { var d = new Date(); return d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0'); }
  function rectOf(nodes) {
    var r = document.createRange();
    r.setStartBefore(nodes[0]); r.setEndAfter(nodes[nodes.length - 1]);
    return r.getBoundingClientRect();
  }

  // ------------------------------------------------------------ interface

  var ui = make('div', { id: 'nro-ui' });
  var editBtn = button('Edit this page', 'pen', startEditing, 'nro-edit');
  editBtn.appendChild(document.createTextNode(' Edit'));
  var state = make('span', { className: 'nro-state' });
  var idle = make('div', { className: 'nro-idle' }, [state, make('a', { href: P.root + 'edit.html', title: 'Editor set-up', className: 'nro-setup' }, [S.key ? 'Editor' : 'Practice mode']), editBtn]);
  var B = {};
  var bar = make('div', { className: 'nro-bar', hidden: true, role: 'toolbar', 'aria-label': 'Page editor' }, [
    B.undo = button('Undo', 'undo', function () { step(-1); }), B.redo = button('Redo', 'redo', function () { step(1); }),
    make('i'),
    button('Bold', make('b', {}, ['B']), function () { command('bold'); }), button('Italic', make('em', {}, ['I']), function () { command('italic'); }),
    button('Link', 'link', link), button('Add picture', 'picture', function () { rememberCaret(); file.click(); }),
    make('i'),
    button('Earlier versions', 'past', versions),
    make('span', { className: 'nro-gap' }),
    B.cancel = button('Cancel', 'close', cancel, 'nro-text nro-cancel'), B.save = button('Save', 'Save', save, 'nro-text nro-save')
  ]);
  var note = make('div', { className: 'nro-note', hidden: true, role: 'status' });
  var panel = make('div', { className: 'nro-panel', hidden: true });
  var file = make('input', { type: 'file', accept: 'image/*', multiple: true, hidden: true, on: { change: function () { addFiles(Array.from(file.files), null); file.value = ''; } } });
  var top = make('div', { className: 'nro-top', hidden: true }, [bar, note]);
  bar.hidden = false;
  B.cancel.appendChild(make('span', {}, ['Cancel']));
  var sel = make('div', { className: 'nro-sel', hidden: true });
  var size = make('span', { className: 'nro-size', hidden: true });
  sel.appendChild(size);
  ['nw', 'ne', 'sw', 'se'].forEach(function (c) { var h = make('span', { className: 'nro-h nro-' + c }); h.dataset.c = c; sel.appendChild(h); });
  var U = {};
  var unitBar = make('div', { className: 'nro-unitbar', hidden: true, role: 'toolbar', 'aria-label': 'Picture' }, [
    U.left = button('Left', 'left', function () { place('left'); }), U.center = button('Centre', 'center', function () { place('center'); }), U.right = button('Right', 'right', function () { place('right'); }),
    button('Move up', 'up', function () { nudge(-1); }), button('Move down', 'down', function () { nudge(1); }),
    U.caption = button('Caption', 'Caption', caption, 'nro-text'), button('Delete', 'bin', removeUnit)
  ]);
  var line = make('div', { className: 'nro-line', hidden: true }, [make('span')]);
  var ghost = make('div', { className: 'nro-ghost', hidden: true });
  [idle, top, panel, file, sel, unitBar, line, ghost].forEach(function (n) { ui.appendChild(n); });
  document.body.appendChild(ui);

  function say(text, buttons, kind) {
    note.textContent = '';
    note.hidden = !text;
    note.className = 'nro-note' + (kind ? ' nro-' + kind : '');
    if (!text) return room();
    note.appendChild(make('span', {}, [text]));
    (buttons || []).forEach(function (b) { note.appendChild(button(b[0], b[0], b[1], 'nro-text')); });
    room();
  }
  function idleSay(text) { state.textContent = text || ''; }
  function room() { document.body.style.setProperty('--nro-top', (top.hidden ? 0 : top.offsetHeight) + 'px'); placeOverlay(); }
  function openPanel(title, kids) {
    panel.textContent = '';
    panel.appendChild(make('div', { className: 'nro-panel-head' }, [make('strong', {}, [title]), button('Close', 'Close', closePanel, 'nro-text')]));
    kids.forEach(function (k) { panel.appendChild(k); });
    panel.hidden = false;
  }
  function closePanel() { panel.hidden = true; }

  // ------------------------------------------------------------ opening a page for editing

  async function fetchText(url) {
    var r = await fetch(url, { cache: 'no-store' });
    if (!r.ok) throw C.Problem('site', "The page couldn't be read from the site (" + r.status + '). Try again in a minute.');
    return r.text();
  }

  /** Work out what to edit: the published page, or a newer save that is still being published. */
  async function load() {
    var page = C.readPage(await fetchText(location.pathname));
    if (!page) throw C.Problem('site', "This page can't be edited.");
    var made = page.rev ? JSON.parse(await fetchText(P.root + C.urlPath(C.editPath(P.page)))) : null;
    if (made && made.rev !== page.rev) throw C.Problem('site', 'The site is being updated right now. Try again in a minute.');
    var out = { base: made ? C.normal(made.base) : page.content, content: page.content, rev: page.rev, pending: made ? made.pending || [] : [], newer: false };
    if (S.gh) {
      var repo = await S.gh.readEdit(P.page);
      var rev = repo ? repo.rev : '';
      if (rev !== page.rev) {
        out = repo ? { base: C.normal(repo.base), content: C.normal(repo.edited), rev: rev, pending: repo.pending, newer: true }
                   : { base: out.base, content: out.base, rev: '', pending: [], newer: true };
      }
    }
    return out;
  }

  async function startEditing() {
    if (S.mode !== 'idle') return;
    if (/\btranslated-(?:ltr|rtl)\b/.test(document.documentElement.className)) return idleSay('Turn off page translation first, then press Edit.');
    S.mode = 'opening';
    editBtn.disabled = true;
    idleSay('Opening…');
    var got;
    try { got = await load(); }
    catch (e) {
      S.mode = 'idle'; editBtn.disabled = false;
      idleSay(e.kind ? e.message : "The page couldn't be opened for editing. Check your connection and try again.");
      return;
    }
    idleSay('');
    S.mode = 'editing'; editBtn.disabled = false;
    clearInterval(S.poll);
    S.base = got.base; S.start = got.content; S.rev = got.rev; S.pending = got.pending.slice(); S.touched = false; S.images = {};
    var live = area.cloneNode(true);
    if (C.normal(live.innerHTML) !== got.content) area.innerHTML = got.content;
    idle.hidden = true; top.hidden = false;
    document.body.classList.add('nro-editing');
    watch(true);
    area.contentEditable = 'true'; area.spellcheck = true;
    area.setAttribute('translate', 'no');
    try { document.execCommand('styleWithCSS', false, false); document.execCommand('defaultParagraphSeparator', false, 'p'); } catch (e) { /* older browsers */ }
    H.clear(); H.push();
    room(); window.scrollBy(0, top.offsetHeight);
    greet(got.newer);
    offerDraft();
  }

  function greet(newer) {
    if (S.pending.length) {
      var n = S.pending.length;
      say((n === 1 ? 'An update changed a passage' : 'Updates changed ' + n + ' passages') + ' you had edited. Yours ' + (n === 1 ? 'is' : 'are') + ' still on the page.', [['Review', clashes]], 'warn');
    } else if (newer) say('This is your last save, which is still being published.');
    else if (!S.key) say('Practice mode: try anything, nothing is saved.');
    else say('Tap the text to change it, or tap a picture to move or resize it.');
  }

  function stopEditing() {
    S.mode = 'idle';
    unselect(); closePanel(); say('');
    watch(false);
    area.removeAttribute('contenteditable'); area.removeAttribute('spellcheck'); area.removeAttribute('translate');
    area.querySelectorAll('[contenteditable]').forEach(function (n) { n.removeAttribute('contenteditable'); });
    document.body.classList.remove('nro-editing');
    var h = top.offsetHeight;
    top.hidden = true; idle.hidden = false;
    room(); window.scrollBy(0, -h);
  }

  function content() {
    if (!S.baseTree || S.baseTree.html !== S.base) S.baseTree = { html: S.base, el: C.read(S.base) };
    return C.cleaned(area, { root: P.root, placeholder: PLACEHOLDER, base: S.baseTree.el });
  }
  function dirty() { return S.mode === 'editing' && (S.touched || content() !== S.start); }

  // Elements the browser adds by itself while typing are marked, so that only those are tidied when saving.
  var observer = new MutationObserver(function (list) {
    list.forEach(function (m) { m.addedNodes.forEach(function (n) {
      if (n.nodeType !== 1 || !area.contains(n)) return;
      [n].concat(Array.from(n.querySelectorAll('*'))).forEach(function (e) { if (!S.known.has(e)) { S.known.add(e); e.setAttribute('data-nro-new', ''); } });
    }); });
  });
  function watch(on) {
    observer.disconnect();
    if (!on) return;
    area.querySelectorAll('*').forEach(function (e) { S.known.add(e); });
    area.querySelectorAll('.neoro-update-label').forEach(function (l) { l.contentEditable = 'false'; });
    area.querySelectorAll('img').forEach(function (i) { i.draggable = false; });
    observer.observe(area, { childList: true, subtree: true });
  }
  /** Our own additions (pictures) are known from the start and keep their styles. */
  function own(el) { [el].concat(Array.from(el.querySelectorAll('*'))).forEach(function (e) { S.known.add(e); }); return el; }

  // A picture from the last save may not be on the site yet: show it from the repository meanwhile.
  area.addEventListener('error', function (e) {
    var i = e.target, m = i.tagName === 'IMG' && !i.hasAttribute('data-nro-path') && /(?:^|\/)(assets\/edits\/[\w.-]+)$/.exec(i.getAttribute('src') || '');
    if (!m || S.mode !== 'editing') return;
    i.setAttribute('data-nro-path', m[1]);
    i.src = 'https://raw.githubusercontent.com/' + C.REPO.owner + '/' + C.REPO.name + '/' + C.REPO.branch + '/' + m[1];
  }, true);

  // ------------------------------------------------------------ undo

  var H = {
    list: [], at: -1, timer: 0,
    clear: function () { clearTimeout(H.timer); H.timer = 0; H.list = []; H.at = -1; },
    push: function () {
      clearTimeout(H.timer); H.timer = 0;
      var html = area.innerHTML;
      if (H.at >= 0 && H.list[H.at].html === html) return;
      H.list.length = H.at + 1;
      H.list.push({ html: html, caret: caretPath() });
      var total = H.list.reduce(function (n, x) { return n + x.html.length; }, 0);
      while (H.list.length > 2 && (total > 3e7 || H.list.length > 200)) total -= H.list.shift().html.length;
      H.at = H.list.length - 1;
      buttons(); draftSoon();
    },
    soon: function () { clearTimeout(H.timer); H.timer = setTimeout(H.push, 450); buttons(true); }
  };
  function buttons(typing) { B.undo.disabled = !typing && H.at < 1; B.redo.disabled = typing || H.at >= H.list.length - 1; }
  function step(by) {
    if (H.timer) H.push();
    var to = H.at + by;
    if (to < 0 || to >= H.list.length) return;
    H.at = to;
    unselect();
    setContent(H.list[to].html);
    putCaret(H.list[to].caret);
    buttons(); draftSoon();
  }
  function setContent(html) {
    observer.disconnect();
    area.innerHTML = html;
    area.querySelectorAll('img[data-nro-path]').forEach(function (i) { var x = S.images[i.getAttribute('data-nro-path')]; if (x) i.src = x.url; });
    watch(true);
  }
  function caretPath() {
    var s = getSelection();
    if (!s.rangeCount || !area.contains(s.focusNode)) return null;
    var n = s.focusNode, path = [s.focusOffset];
    while (n !== area) { path.unshift(Array.prototype.indexOf.call(n.parentNode.childNodes, n)); n = n.parentNode; }
    return path;
  }
  function putCaret(path) {
    if (!path) return;
    var n = area, at = path[path.length - 1];
    for (var i = 0; i < path.length - 1; i++) { if (!n.childNodes[path[i]]) return; n = n.childNodes[path[i]]; }
    try { getSelection().collapse(n, Math.min(at, n.nodeType === 3 ? n.length : n.childNodes.length)); } catch (e) { /* the place is gone */ }
  }
  /** Run a change of our own as one undo step. */
  function act(change) { if (H.timer) H.push(); change(); H.push(); placeOverlay(); }

  // ------------------------------------------------------------ typing

  area.addEventListener('input', function () { if (S.mode === 'editing') { H.soon(); placeOverlay(); } });
  area.addEventListener('beforeinput', function (e) {
    if (S.mode !== 'editing') return;
    if (e.inputType === 'historyUndo' || e.inputType === 'historyRedo') { e.preventDefault(); step(e.inputType === 'historyUndo' ? -1 : 1); }
    var at = getSelection().anchorNode, cap = at && (at.nodeType === 1 ? at : at.parentElement);
    if (e.inputType === 'insertParagraph' && cap && cap.closest('figcaption')) e.preventDefault(); // a caption is one line
  });
  document.addEventListener('keydown', function (e) {
    if (S.mode !== 'editing') return;
    var k = e.key.toLowerCase(), mod = e.ctrlKey || e.metaKey;
    if (mod && k === 'z') { e.preventDefault(); return step(e.shiftKey ? 1 : -1); }
    if (mod && k === 'y') { e.preventDefault(); return step(1); }
    if (mod && k === 's') { e.preventDefault(); return save(); }
    if (!S.unit || ui.contains(document.activeElement)) return;
    if (k === 'delete' || k === 'backspace') { e.preventDefault(); removeUnit(); }
    else if (k === 'escape') unselect();
    else if (k === 'arrowup' || k === 'arrowdown') { e.preventDefault(); nudge(k === 'arrowup' ? -1 : 1); }
  });
  function command(name, value) { rememberCaret(); restoreCaret(); document.execCommand(name, false, value); H.push(); }

  var saved = null;
  function rememberCaret() { var s = getSelection(); if (s.rangeCount && area.contains(s.anchorNode)) saved = s.getRangeAt(0).cloneRange(); }
  function restoreCaret() {
    if (!saved || !area.contains(saved.startContainer)) return false;
    area.focus({ preventScroll: true });
    var s = getSelection(); s.removeAllRanges(); s.addRange(saved);
    return true;
  }
  document.addEventListener('selectionchange', function () { if (S.mode === 'editing') rememberCaret(); });

  function link() {
    rememberCaret();
    var s = getSelection(), n = s.anchorNode && (s.anchorNode.nodeType === 1 ? s.anchorNode : s.anchorNode.parentElement);
    var a = n && area.contains(n) ? n.closest('a') : null;
    if (!a && (!s.rangeCount || s.isCollapsed || !area.contains(s.anchorNode))) return say('Select the words to turn into a link first.');
    var url = prompt(a ? 'Link address (leave empty to remove the link)' : 'Link address', a ? a.getAttribute('href') : 'https://');
    if (url === null) return;
    url = url.trim();
    if (a) return act(function () { if (url) a.setAttribute('href', address(url)); else C.unwrap(a); });
    if (!url || url === 'https://') return;
    restoreCaret(); command('createLink', address(url));
  }
  function address(u) { return /^(?:https?:|mailto:|#|\.{0,2}\/)/i.test(u) || /^[\w%&-]+(?:\/[\w%&-]+)*\.html/.test(u) ? u : 'https://' + u.replace(/^[a-z]+:\/*/i, ''); }

  area.addEventListener('paste', function (e) {
    if (S.mode !== 'editing') return;
    var d = e.clipboardData, files = Array.from(d.files || []).filter(function (f) { return /^image\//.test(f.type); });
    var html = d.getData('text/html'), text = d.getData('text/plain');
    e.preventDefault();
    if (files.length && !C.squash(text)) { rememberCaret(); return addFiles(files, null); }
    var at = e.target.nodeType === 1 ? e.target : e.target.parentElement;
    if (html && !at.closest('h1,h2,h3,h4,h5,h6,figcaption')) {
      var clean = C.pasted(html);
      if (clean) { document.execCommand('insertHTML', false, clean); return H.push(); }
    }
    if (text) { document.execCommand('insertText', false, text); H.push(); }
  });
  area.addEventListener('dragstart', function (e) { if (S.mode === 'editing' && e.target.nodeType === 1 && e.target.closest('img')) e.preventDefault(); });
  area.addEventListener('dragover', function (e) {
    if (S.mode !== 'editing' || !e.dataTransfer || Array.from(e.dataTransfer.types).indexOf('Files') < 0) return;
    e.preventDefault(); showLine(dropAt(e.clientX, e.clientY, null));
  });
  area.addEventListener('dragleave', function () { line.hidden = true; });
  area.addEventListener('drop', function (e) {
    if (S.mode !== 'editing' || !e.dataTransfer || !e.dataTransfer.files.length) return;
    e.preventDefault(); line.hidden = true;
    addFiles(Array.from(e.dataTransfer.files), dropAt(e.clientX, e.clientY, null));
  });

  // ------------------------------------------------------------ pictures and boxes: selecting

  /** What a tap selects: a picture with its frame and caption, or a whole coloured box (by its label). */
  function unitAt(target) {
    if (!target || target.nodeType !== 1 || !area.contains(target)) return null;
    var label = target.closest('.neoro-update-label');
    if (label && label.closest('aside')) return { kind: 'box', el: label.closest('aside') };
    var img = target.closest('img');
    if (!img && target.closest('a,figure')) { var f = target.closest('a'); img = f && !C.squash(f.textContent) ? f.querySelector('img') : null; }
    if (!img || !area.contains(img)) return null;
    var el = img.closest('figure');
    if (!el || !area.contains(el)) el = img.closest('li.gallerybox');
    if (!el || !area.contains(el)) {
      el = img;
      while (el.parentElement !== area && /^(?:A|SPAN)$/.test(el.parentElement.tagName) && !C.squash(el.parentElement.textContent) && el.parentElement.querySelectorAll('img').length === 1) el = el.parentElement;
    }
    return { kind: 'picture', el: el, img: img };
  }
  function select(u) {
    S.unit = u;
    if (document.activeElement === area) area.blur(); // puts the phone keyboard away
    getSelection().removeAllRanges();
    sel.classList.toggle('nro-box', u.kind === 'box');
    sel.hidden = unitBar.hidden = false;
    unitBar.setAttribute('aria-label', u.kind === 'box' ? 'Box' : 'Picture');
    ['left', 'center', 'right', 'caption'].forEach(function (k) { U[k].hidden = u.kind === 'box'; });
    placeOverlay();
  }
  function unselect() { S.unit = null; sel.hidden = unitBar.hidden = true; size.hidden = true; }

  function placeOverlay() {
    var u = S.unit;
    if (!u) return;
    if (!area.contains(u.el)) return unselect();
    var r = (u.img || u.el).getBoundingClientRect(), x = window.pageXOffset, y = window.pageYOffset;
    sel.style.left = r.left + x + 'px'; sel.style.top = r.top + y + 'px';
    sel.style.width = r.width + 'px'; sel.style.height = r.height + 'px';
    var side = sideOf(u.el);
    ['left', 'center', 'right'].forEach(function (k) { U[k].classList.toggle('nro-on', side === k); });
    var w = unitBar.offsetWidth, h = unitBar.offsetHeight, topEdge = top.offsetHeight + 6;
    var t = r.top - h - 12;
    if (t < topEdge) t = Math.min(r.bottom + 12, innerHeight - h - 8);
    if (t < topEdge) t = topEdge;
    unitBar.style.top = t + 'px';
    unitBar.style.left = Math.max(6, Math.min(innerWidth - w - 6, r.left + r.width / 2 - w / 2)) + 'px';
    unitBar.classList.toggle('nro-away', r.bottom < topEdge || r.top > innerHeight);
  }
  window.addEventListener('scroll', placeOverlay, { passive: true });
  window.addEventListener('resize', room);
  area.addEventListener('load', placeOverlay, true);

  area.addEventListener('click', function (e) {
    if (S.mode !== 'editing') return;
    if (e.target.closest('a')) e.preventDefault();
    var u = unitAt(e.target);
    if (u) { e.preventDefault(); select(u); } else if (S.unit) unselect();
  });
  document.addEventListener('pointerdown', function (e) {
    if (S.mode !== 'editing' || ui.contains(e.target)) return;
    if (S.unit && !area.contains(e.target)) return unselect();
    if (e.pointerType !== 'mouse' || e.button !== 0) return;
    var u = unitAt(e.target);
    if (u && u.kind === 'picture') { e.preventDefault(); select(u); startDrag(e); } // a mouse can pick a picture up straight away
  });
  // A link in the text must not open while editing, whichever way it is pressed.
  area.addEventListener('auxclick', function (e) { if (S.mode === 'editing' && e.target.closest('a')) e.preventDefault(); });

  // ------------------------------------------------------------ pictures: size and side

  function sideOf(el) {
    var c = el.classList;
    if (c.contains('neoro-left')) return 'left';
    if (c.contains('neoro-right')) return 'right';
    return c.contains('neoro-center') ? 'center' : '';
  }
  /** Pictures in tables, galleries or running text become a free-standing picture once they are moved or aligned. */
  function toFigure(u) {
    if (u.el.tagName === 'FIGURE') {
      if (!u.el.style.width) { var now = u.img.getBoundingClientRect().width; setWidth(u, now, now >= widest(u) - 6); }
      u.el.classList.add('neoro-img');
      return u.el;
    }
    var text = u.el.classList.contains('gallerybox') && u.el.querySelector('.gallerytext');
    var inner = u.img.closest('a') && u.el.contains(u.img.closest('a')) ? u.img.closest('a') : u.img;
    var fig = make('figure', { className: 'neoro-img' });
    fig.style.width = Math.round(u.img.getBoundingClientRect().width) + 'px';
    u.img.style.width = ''; u.img.style.height = '';
    if (!u.img.getAttribute('style')) u.img.removeAttribute('style');
    u.el.parentNode.insertBefore(own(fig), u.el);
    fig.appendChild(inner);
    if (text && C.squash(text.textContent)) { var cap = own(make('figcaption')); while (text.firstChild) cap.appendChild(text.firstChild); fig.appendChild(cap); }
    if (u.el !== inner) u.el.remove();
    u.el = fig;
    return fig;
  }
  function setSide(fig, side) {
    fig.classList.remove('neoro-left', 'neoro-center', 'neoro-right', 'mw-halign-left', 'mw-halign-right', 'mw-halign-center', 'tleft', 'tright');
    fig.classList.add('neoro-img', 'neoro-' + side);
  }
  /** A figure may not stand inside a paragraph: put it before that paragraph instead. */
  function freeFromText(fig) {
    var p = fig.parentElement.closest('p,h1,h2,h3,h4,h5,h6,pre');
    if (p && area.contains(p) && p !== area) p.parentNode.insertBefore(fig, p);
  }
  function place(side) {
    var u = S.unit;
    if (!u || u.kind !== 'picture') return;
    act(function () { var f = toFigure(u); freeFromText(f); setSide(f, side); });
  }
  function widest(u) {
    var p = (u.el.tagName === 'FIGURE' ? u.el : u.img).parentElement;
    while (p !== area && getComputedStyle(p).display === 'inline') p = p.parentElement;
    var s = getComputedStyle(p);
    return Math.max(60, p.clientWidth - parseFloat(s.paddingLeft || 0) - parseFloat(s.paddingRight || 0));
  }
  function setWidth(u, w, full) {
    var value = full ? '100%' : Math.round(w) + 'px';
    if (u.el.tagName === 'FIGURE') { u.el.classList.add('neoro-img'); u.el.style.width = value; }
    else {
      if (u.el.classList.contains('gallerybox')) {
        u.el.style.width = Math.round(w) + 35 + 'px';
        var t = u.el.querySelector('.thumb');
        if (t) { t.style.width = Math.round(w) + 30 + 'px'; t.style.height = 'auto'; }
      }
      u.img.style.width = value; u.img.style.height = 'auto';
    }
  }
  function sharpen(img, w) {
    var set = /\/(?:page\d+-)?(\d+)px-/.exec(img.getAttribute('srcset') || ''), need = Math.ceil(w * Math.max(1.5, Math.min(2, devicePixelRatio || 1)));
    if (set && +set[1] >= need && (devicePixelRatio || 1) >= 1.5) return;
    var better = C.sharper(img.getAttribute('src'), +img.getAttribute('data-file-width'), need);
    if (!better) return;
    var old = { src: img.getAttribute('src'), srcset: img.getAttribute('srcset') };
    img.addEventListener('error', function () { img.setAttribute('src', old.src); if (old.srcset) img.setAttribute('srcset', old.srcset); H.push(); }, { once: true });
    img.removeAttribute('srcset'); img.setAttribute('src', better);
  }

  sel.addEventListener('pointerdown', function (e) {
    if (!S.unit || S.unit.kind !== 'picture' || (e.pointerType === 'mouse' && e.button !== 0)) return;
    e.preventDefault(); e.stopPropagation();
    if (e.target.dataset.c) startResize(e, e.target.dataset.c); else startDrag(e);
  });

  function follow(e, move, done) {
    var id = e.pointerId;
    function m(ev) { if (ev.pointerId === id) { ev.preventDefault(); move(ev); } }
    function end(ev) {
      if (ev.pointerId !== undefined && ev.pointerId !== id) return;
      document.removeEventListener('pointermove', m, true); document.removeEventListener('pointerup', end, true);
      document.removeEventListener('pointercancel', stop, true); document.removeEventListener('keydown', esc, true);
      done(ev, false);
    }
    function stop(ev) { if (ev.pointerId === id) { ev.stopPropagation(); end2(ev); } }
    function esc(ev) { if (ev.key === 'Escape') { ev.preventDefault(); ev.stopPropagation(); end2({ pointerId: id }); } }
    function end2(ev) { var d = done; done = function () { d(ev, true); }; end(ev); }
    document.addEventListener('pointermove', m, true); document.addEventListener('pointerup', end, true);
    document.addEventListener('pointercancel', stop, true); document.addEventListener('keydown', esc, true);
    try { sel.setPointerCapture(id); } catch (x) { /* the pointer is already gone */ }
  }

  function startResize(e, corner) {
    if (H.timer) H.push();
    var u = S.unit, r = u.img.getBoundingClientRect(), max = widest(u), w = r.width, full = false, moved = false;
    var fromLeft = corner.indexOf('w') >= 0 ? -1 : 1, fromTop = corner.indexOf('n') >= 0 ? -1 : 1, both = sideOf(u.el) === 'center' ? 2 : 1;
    var before = { el: u.el.getAttribute('style'), cls: u.el.getAttribute('class'), img: u.img.getAttribute('style') };
    follow(e, function (ev) {
      var dx = (ev.clientX - e.clientX) * fromLeft * both, dy = (ev.clientY - e.clientY) * fromTop * (r.width / r.height);
      if (!moved && Math.abs(dx) + Math.abs(dy) < 3) return;
      moved = true;
      w = r.width + (Math.abs(dx) >= Math.abs(dy) ? dx : dy);
      w = Math.max(40, Math.min(max, w)); full = w >= max - 6 && u.el.tagName === 'FIGURE';
      setWidth(u, w, full);
      size.hidden = false; size.textContent = full ? 'Full width' : Math.round(w) + ' px wide';
      placeOverlay();
    }, function (ev, undo) {
      size.hidden = true;
      if (undo) {
        [['style', before.el, u.el], ['class', before.cls, u.el], ['style', before.img, u.img]].forEach(function (a) { if (a[1] === null) a[2].removeAttribute(a[0]); else a[2].setAttribute(a[0], a[1]); });
      } else if (moved) { sharpen(u.img, w); H.push(); }
      placeOverlay();
    });
  }

  // ------------------------------------------------------------ pictures: moving

  var HOLDER = /^(?:DIV|LI|TD|TH|DD|ASIDE|SECTION|BLOCKQUOTE|CENTER)$/;
  function holds(el) { return el === area || (HOLDER.test(el.tagName) && !el.matches('.mw-heading,.neoro-update-label,.thumb,.gallerytext,.gallerybox,.toctitle')); }
  function blocky(n) { return n.nodeType === 1 && !/^(?:inline|none|contents)/.test(getComputedStyle(n).display); }

  /** The children of a holder, with neighbouring text and inline tags taken together. */
  function groups(holder, skip) {
    var out = [], run = [];
    function flush() { if (run.some(function (n) { return n.nodeType === 1 ? n.tagName !== 'BR' : C.squash(n.data); })) out.push(run); run = []; }
    Array.from(holder.childNodes).forEach(function (n) {
      if (n === skip) return flush();
      if (blocky(n)) { flush(); out.push([n]); } else if (n.nodeType === 1 || n.nodeType === 3) run.push(n);
    });
    flush();
    return out.filter(function (g) { return !(g[0].nodeType === 1 && /^(?:STYLE|LINK)$/.test(g[0].tagName)); });
  }

  /** Where a picture let go at (x, y) would land: the nearest gap between blocks, and left, middle or right of it. */
  function dropAt(x, y, skip) {
    var a = area.getBoundingClientRect();
    var t = document.elementsFromPoint(Math.max(a.left + 2, Math.min(a.right - 2, x)), y).find(function (n) { return area.contains(n) && !(skip && skip.contains(n)); });
    if (!t) t = area;
    if (/^(?:UL|OL|DL|TBODY|TR|TABLE)$/.test(t.tagName)) {
      var near = Array.from(t.children).sort(function (p, q) { return gap(p) - gap(q); })[0];
      if (near && /^LI|DD$/.test(near.tagName)) t = near;
    }
    function gap(n) { var r = n.getBoundingClientRect(); return y < r.top ? r.top - y : y > r.bottom ? y - r.bottom : 0; }
    while (!holds(t)) t = t.parentElement;
    var g = groups(t, skip);
    while (!g.length && t !== area) { t = t.parentElement; while (!holds(t)) t = t.parentElement; g = groups(t, skip); }
    if (g.length === 1 && g[0][0].nodeType === 1 && holds(g[0][0]) && t !== area && g[0][0].tagName === 'DIV') { t = g[0][0]; g = groups(t, skip); }
    if (t === area && g.length === 1 && g[0][0].nodeType === 1 && g[0][0].classList.contains('mw-parser-output')) { t = g[0][0]; g = groups(t, skip); }
    var best = null;
    for (var i = 0; i <= g.length; i++) {
      var prev = i ? rectOf(g[i - 1]) : null, next = i < g.length ? rectOf(g[i]) : null;
      if (!i && next && g[0][0].nodeType === 1 && g[0][0].matches('.neoro-update-label')) continue; // stay below a box's label
      var at = prev && next ? (prev.bottom + next.top) / 2 : prev ? prev.bottom : next ? next.top : a.top;
      if (!best || Math.abs(at - y) < Math.abs(best.y - y)) best = { holder: t, before: i < g.length ? g[i][0] : null, y: at };
    }
    var h = t.getBoundingClientRect(), part = (x - h.left) / Math.max(1, h.width);
    best.left = h.left; best.width = h.width;
    best.side = part < 0.34 ? 'left' : part > 0.66 ? 'right' : 'center';
    return best;
  }
  function showLine(d) {
    line.hidden = false;
    line.style.left = d.left + 'px'; line.style.top = d.y - 2 + 'px'; line.style.width = d.width + 'px';
    line.className = 'nro-line nro-to-' + d.side;
  }

  function startDrag(e) {
    var u = S.unit, on = false, drop = null, last = e, timer = 0;
    function lift() {
      on = true;
      ghost.textContent = '';
      var c = make('img', { src: u.img.currentSrc || u.img.src, alt: '' });
      ghost.appendChild(c); ghost.hidden = false;
      document.body.classList.add('nro-dragging');
      timer = setInterval(function () { // scroll when held near the top or bottom
        var edge = 70, t = top.offsetHeight, y = last.clientY, by = y < t + edge ? -(t + edge - y) / 5 : y > innerHeight - edge ? (y - innerHeight + edge) / 5 : 0;
        if (by) { window.scrollBy(0, by); aim(); }
      }, 16);
    }
    function aim() { drop = dropAt(last.clientX, last.clientY, u.el); showLine(drop); }
    follow(e, function (ev) {
      last = ev;
      if (!on && Math.hypot(ev.clientX - e.clientX, ev.clientY - e.clientY) < 6) return;
      if (!on) lift();
      ghost.style.left = ev.clientX + 'px'; ghost.style.top = ev.clientY + 'px';
      aim();
    }, function (ev, undo) {
      clearInterval(timer);
      ghost.hidden = line.hidden = true;
      document.body.classList.remove('nro-dragging');
      if (on && !undo && drop) act(function () {
        var f = toFigure(u);
        if (drop.before === f || (drop.before && !drop.holder.contains(drop.before))) drop.before = drop.before === f ? f.nextSibling : null;
        drop.holder.insertBefore(f, drop.before);
        setSide(f, drop.side);
      });
      if (S.unit) placeOverlay();
    });
  }

  /** Up and down buttons: past the neighbouring block, or out of the list or box when at its end. */
  function nudge(by) {
    var u = S.unit;
    if (!u) return;
    act(function () {
      var el = u.kind === 'box' ? u.el : toFigure(u);
      freeFromText(el);
      var p = el.parentElement;
      while (!holds(p)) { p.insertBefore(el, null); p = p.parentElement; }
      var g = groups(p, null), i = g.findIndex(function (x) { return x.indexOf(el) >= 0; }), other = g[i + by];
      if (other && !(by < 0 && other[0].nodeType === 1 && other[0].matches('.neoro-update-label'))) {
        p.insertBefore(el, by < 0 ? other[0] : other[other.length - 1].nextSibling);
      } else if (p !== area && !p.classList.contains('mw-parser-output')) {
        var out = p;
        while (out.parentElement !== area && !holds(out.parentElement)) out = out.parentElement;
        out.parentElement.insertBefore(el, by < 0 ? out : out.nextSibling);
      }
      if (u.kind === 'picture' && !sideOf(el)) setSide(el, 'center');
    });
    var r = u.el.getBoundingClientRect();
    if (r.top < top.offsetHeight + 60 || r.bottom > innerHeight - 20) window.scrollBy({ top: r.top - innerHeight / 3, behavior: 'smooth' });
  }
  function removeUnit() {
    var u = S.unit;
    if (!u) return;
    act(function () { u.el.remove(); unselect(); });
    say(u.kind === 'box' ? 'Box deleted.' : 'Picture deleted.', [['Undo', function () { step(-1); say(''); }]]);
  }
  function caption() {
    var u = S.unit;
    if (!u) return;
    var cap;
    act(function () {
      var f = toFigure(u);
      freeFromText(f);
      cap = f.querySelector('figcaption');
      if (!cap) f.appendChild(cap = own(make('figcaption')));
      if (!C.squash(cap.textContent)) { cap.textContent = PLACEHOLDER; cap.setAttribute('data-nro-ph', ''); }
    });
    unselect();
    area.focus({ preventScroll: true });
    var s = getSelection(), r = document.createRange();
    r.selectNodeContents(cap);
    if (!cap.hasAttribute('data-nro-ph')) r.collapse(false);
    s.removeAllRanges(); s.addRange(r);
  }

  // ------------------------------------------------------------ pictures: adding

  /** Every picture is redrawn before it is stored. That limits its size and drops hidden data such as where a photo was taken. */
  async function prepare(f) {
    var bmp;
    try { bmp = await createImageBitmap(f, { imageOrientation: 'from-image' }); }
    catch (e) {
      bmp = await new Promise(function (ok, no) { var i = new Image(); i.onload = function () { ok(i); }; i.onerror = no; i.src = URL.createObjectURL(f); });
    }
    var w = bmp.width || 800, h = bmp.height || 600, k = Math.min(1, 1800 / Math.max(w, h));
    var c = make('canvas'); c.width = Math.max(1, Math.round(w * k)); c.height = Math.max(1, Math.round(h * k));
    var g = c.getContext('2d');
    g.drawImage(bmp, 0, 0, c.width, c.height);
    function blob(type, q) { return new Promise(function (ok) { c.toBlob(ok, type, q); }); }
    var out = /png|gif|webp|svg/.test(f.type) ? await blob('image/png') : null;
    if (!out || out.size > 2.5e6) {
      g.globalCompositeOperation = 'destination-over'; g.fillStyle = '#fff'; g.fillRect(0, 0, c.width, c.height);
      out = await blob('image/jpeg', 0.88);
    }
    var bytes = new Uint8Array(await out.arrayBuffer());
    var hash = Array.from(new Uint8Array(await crypto.subtle.digest('SHA-1', bytes))).slice(0, 6).map(function (x) { return x.toString(16).padStart(2, '0'); }).join('');
    var day = new Date().toISOString().slice(0, 10).replace(/-/g, '');
    return { path: 'assets/edits/' + day + '-' + hash + (out.type === 'image/png' ? '.png' : '.jpg'), blob: out, url: URL.createObjectURL(out), width: c.width, height: c.height };
  }
  async function addFiles(files, at) {
    var pics = files.filter(function (f) { return /^image\//.test(f.type) || /\.(?:jpe?g|png|gif|webp)$/i.test(f.name || ''); }), bad = files.length - pics.length;
    for (var i = 0; i < pics.length; i++) {
      try { var p = await prepare(pics[i]); S.images[p.path] = p; insertPicture(p, at); } catch (e) { bad++; }
    }
    if (bad) return say(bad === 1 ? "One file couldn't be read as a picture. Save it as JPEG or PNG and try again." : bad + " files couldn't be read as pictures. Save them as JPEG or PNG and try again.", null, 'warn');
    if (pics.length) say('Picture added. Anyone can see it once you save, so use one you may share, with no patient details.');
  }
  function insertPicture(p, at) {
    act(function () {
      var img = make('img', { alt: '', width: p.width, height: p.height });
      img.setAttribute('data-nro-path', p.path); img.setAttribute('data-nro-alt', ''); img.setAttribute('loading', 'lazy');
      img.src = p.url; img.draggable = false;
      var fig = own(make('figure', { className: 'neoro-img neoro-' + (at ? at.side : 'center') }, [img]));
      fig.style.width = Math.min(400, p.width) + 'px';
      if (at) at.holder.insertBefore(fig, at.before && at.holder.contains(at.before) ? at.before : null);
      else {
        var spot = caretSpot();
        spot.holder.insertBefore(fig, spot.before);
      }
      select({ kind: 'picture', el: fig, img: img });
      fig.scrollIntoView({ block: 'nearest' });
    });
  }
  /** After the passage the caret is in, or, with no caret, near the middle of the screen. */
  function caretSpot() {
    var n = saved && area.contains(saved.endContainer) && saved.endContainer !== area ? saved.endContainer : null;
    if (n) {
      var r = (n.nodeType === 1 ? n : n.parentElement).getBoundingClientRect();
      if (r.bottom < 0 || r.top > innerHeight) n = null;
    }
    if (!n) { var a = area.getBoundingClientRect(); return dropAt(a.left + a.width / 2, Math.max(a.top, Math.min(a.bottom, innerHeight / 2)), null); }
    var h = n.nodeType === 1 ? n : n.parentElement;
    while (!holds(h)) h = h.parentElement;
    if (h.closest('figure')) h = h.closest('figure').parentElement;
    var g = groups(h, null), i = g.findIndex(function (x) { return x.some(function (y) { return y === n || y.contains(n); }); });
    if (i < 0) return { holder: h, before: null };
    return { holder: h, before: g[i][g[i].length - 1].nextSibling };
  }

  // ------------------------------------------------------------ passages both changed

  function passageLike(html) {
    var want = C.read(html), text = C.squash(want.textContent), only = want.childNodes.length === 1 && want.firstChild.nodeType === 1 ? want.firstChild : null;
    if (!text && !want.querySelector('img')) return null;
    if (only && blockTag(only)) {
      var el = Array.from(area.querySelectorAll(only.tagName)).find(function (n) { return C.squash(n.textContent) === text; });
      return el ? [el] : null;
    }
    var hosts = area.querySelectorAll('p,li,td,th,dd,dt,div,h2,h3,h4,h5,h6,figcaption,caption,pre,aside,blockquote');
    for (var i = 0; i < hosts.length; i++) {
      if (hosts[i].textContent.length < text.length) continue;
      var g = groups(hosts[i], null).find(function (x) { return !blocky(x[0]) && C.squash(x.map(function (n) { return n.textContent; }).join('')) === text; });
      if (g) return g;
    }
    return null;
  }
  function blockTag(n) { return /^(?:P|DIV|UL|OL|LI|DL|DD|DT|TABLE|TBODY|THEAD|TR|TD|TH|CAPTION|FIGURE|FIGCAPTION|ASIDE|H[1-6]|PRE|BLOCKQUOTE|SECTION|HR|CENTER)$/.test(n.tagName); }
  function under(heading) {
    var h = Array.from(area.querySelectorAll('h2,h3,h4,h5,h6')).find(function (x) { return C.squash(x.textContent) === heading; });
    return h && h.parentElement.classList.contains('mw-heading') ? h.parentElement : h;
  }
  function show(nodes) {
    var r = rectOf(nodes);
    window.scrollBy({ top: r.top - top.offsetHeight - 80, behavior: 'smooth' });
  }
  function useTheirs(c) {
    act(function () {
      var mine = c.mine ? passageLike(c.mine) : null, fresh = Array.from(own(C.safe(C.read(c.theirs))).childNodes).map(function (n) { return document.importNode(n, true); });
      fresh.forEach(function (n) { if (n.nodeType === 1) own(n); });
      if (mine) { fresh.forEach(function (n) { mine[0].parentNode.insertBefore(n, mine[0]); }); mine.forEach(function (n) { n.remove(); }); }
      else if (fresh.length) {
        var h = under(c.heading), host = h ? h.parentElement : area.querySelector('.mw-parser-output') || area, ref = h ? h.nextSibling : host.firstChild;
        if (fresh.some(function (n) { return n.nodeType === 1 && n.tagName === 'LI'; })) { var ul = own(make('ul')); fresh.forEach(function (n) { ul.appendChild(n); }); fresh = [ul]; }
        else if (!fresh.some(function (n) { return n.nodeType === 1 && blockTag(n); })) { var p = own(make('p')); fresh.forEach(function (n) { p.appendChild(n); }); fresh = [p]; }
        fresh.forEach(function (n) { host.insertBefore(n, ref); });
      }
      if (fresh[0] && area.contains(fresh[0])) show([fresh[0]]);
    });
    settle(c);
  }
  function settle(c) {
    S.pending = S.pending.filter(function (x) { return x !== c; });
    S.touched = true;
    if (S.pending.length) clashes(); else { closePanel(); say('All reviewed. Press Save to finish.'); }
  }
  function clashes() {
    openPanel('Changed by an update after your edit', S.pending.map(function (c) {
      function side(label, html) {
        var d = make('div', { className: 'nro-side' }, [make('small', {}, [label])]), body = make('div');
        if (html) Array.from(C.safe(C.read(html)).childNodes).forEach(function (n) { body.appendChild(document.importNode(n, true)); }); else body.appendChild(make('em', {}, ['(deleted)']));
        d.appendChild(body);
        return d;
      }
      var here = c.mine && passageLike(c.mine);
      return make('div', { className: 'nro-clash' }, [
        c.heading ? make('div', { className: 'nro-where' }, [c.heading]) : null,
        side('Yours, on the page now', c.mine), side("The update's version", c.theirs),
        make('div', { className: 'nro-row' }, [button('Keep mine', 'Keep mine', function () { settle(c); }, 'nro-text'), button("Use the update's", "Use the update's", function () { useTheirs(c); }, 'nro-text'),
          here ? button('Show on page', 'Show on page', function () { closePanel(); show(here); }, 'nro-text') : null])
      ]);
    }));
  }

  // ------------------------------------------------------------ earlier versions

  async function versions() {
    var list = make('div', {}, [make('p', {}, ['Loading…'])]);
    openPanel('Earlier versions', [make('p', {}, ['Pick one to put it on the page, then press Save to keep it.']), list]);
    var rows = [];
    if (S.gh) {
      try {
        var all = await S.gh.versions(P.page);
        all.forEach(function (v, i) {
          rows.push(button(when(v.date), when(v.date) + (i ? '' : ' (last save)'), function () { openVersion(v.sha, when(v.date)); }, 'nro-text'));
        });
      } catch (e) { list.textContent = ''; return list.appendChild(make('p', {}, [e.message])); }
    }
    rows.push(button('Without my edits', 'Without my edits', function () { swap(S.base, S.base, [], 'This is the page without your edits.'); }, 'nro-text'));
    list.textContent = '';
    rows.forEach(function (r) { list.appendChild(make('div', { className: 'nro-row' }, [r])); });
  }
  async function openVersion(sha, label) {
    try {
      var d = await S.gh.readEdit(P.page, sha);
      if (d) swap(C.normal(d.base), C.normal(d.edited), d.pending, 'This is your version of ' + label + '.');
      else swap(S.base, S.base, [], 'Your edits were removed in that version.');
    } catch (e) { say(e.message, null, 'warn'); }
  }
  function swap(base, html, pending, text) {
    closePanel(); unselect();
    act(function () { S.base = base; S.pending = pending; S.touched = true; setContent(html); });
    say(text + ' Press Save to keep it, or Cancel to go back.');
  }

  // ------------------------------------------------------------ unsaved work, kept in this browser

  var DB = {
    open: function () { return new Promise(function (ok, no) { var r = indexedDB.open('neoro-editor', 1); r.onupgradeneeded = function () { r.result.createObjectStore('drafts'); }; r.onsuccess = function () { ok(r.result); }; r.onerror = no; }); },
    run: async function (mode, work) {
      try {
        var db = await DB.open();
        return await new Promise(function (ok, no) { var t = db.transaction('drafts', mode), q = work(t.objectStore('drafts')); t.oncomplete = function () { db.close(); ok(q && q.result); }; t.onerror = t.onabort = function () { db.close(); no(t.error); }; });
      } catch (e) { return null; } // private windows may not allow it
    }
  };
  var draftTimer = 0;
  function draftSoon() { clearTimeout(draftTimer); if (S.key) draftTimer = setTimeout(keepDraft, 1500); }
  async function keepDraft() {
    if (S.mode !== 'editing') return;
    if (!dirty()) return DB.run('readwrite', function (s) { return s.delete(P.page); });
    var pics = Object.keys(S.images).map(function (p) { return { path: p, blob: S.images[p].blob }; });
    await DB.run('readwrite', function (s) { return s.put({ time: new Date().toISOString(), rev: S.rev, base: S.base, html: area.innerHTML, pending: S.pending, pics: pics }, P.page); });
  }
  function dropDraft() { clearTimeout(draftTimer); return DB.run('readwrite', function (s) { return s.delete(P.page); }); }
  async function offerDraft() {
    if (!S.key) return;
    var d = await DB.run('readonly', function (s) { return s.get(P.page); });
    if (!d || S.mode !== 'editing' || H.list.length > 1) return;
    clearTimeout(draftTimer);
    say('You have unsaved changes here from ' + when(d.time) + '.', [['Bring back', function () {
      d.pics.forEach(function (p) { S.images[p.path] = { path: p.path, blob: p.blob, url: URL.createObjectURL(p.blob) }; });
      act(function () { S.base = d.base; S.rev = d.rev; S.pending = d.pending; S.touched = true; setContent(d.html); });
      greet(false);
    }], ['Discard', function () { dropDraft(); greet(false); }]], 'warn');
  }
  window.addEventListener('beforeunload', function (e) { if (S.mode === 'saving' || (S.key && dirty())) { keepDraft(); e.preventDefault(); e.returnValue = ''; } });
  document.addEventListener('visibilitychange', function () { if (document.hidden && S.mode === 'editing' && S.key) keepDraft(); });

  // ------------------------------------------------------------ cancel and save

  async function cancel() {
    if (S.mode !== 'editing') return;
    if (dirty() && !confirm('Discard your changes to this page?')) return;
    await dropDraft();
    S.mode = 'leaving';
    location.reload();
  }

  function base64(blob) {
    return new Promise(function (ok, no) { var r = new FileReader(); r.onload = function () { ok(String(r.result).split(',')[1]); }; r.onerror = no; r.readAsDataURL(blob); });
  }
  async function save(force) {
    if (S.mode !== 'editing') return;
    if (H.timer) H.push();
    unselect(); closePanel();
    if (!S.gh) return say('Practice mode: nothing was saved. Add your key on the editor set-up page to save for real.', [['Set-up page', function () { location.href = P.root + 'edit.html'; }]]);
    var html = content();
    if (!S.touched && html === S.start) return say('Nothing has changed yet.');
    S.mode = 'saving';
    area.contentEditable = 'false'; B.save.disabled = B.cancel.disabled = true;
    say('Saving…');
    var same = html === S.base && !S.pending.length;
    var doc = same ? null : { page: P.page, title: P.title, rev: C.newRev(), saved: new Date().toISOString(), day: today(), base: S.base, edited: html, pending: S.pending };
    try {
      var pics = [];
      for (var path in S.images) if (html.indexOf(path) >= 0) pics.push({ path: path, base64: await base64(S.images[path].blob) });
      await S.gh.save({ page: P.page, doc: doc, pictures: pics, expect: typeof force === 'string' ? force : S.rev, message: (doc ? 'Edit ' : 'Remove edits from ') + P.page + ' (page editor)' });
    } catch (e) {
      S.mode = 'editing'; area.contentEditable = 'true'; B.save.disabled = B.cancel.disabled = false;
      if (e.kind === 'changed') return say(e.message + ' Saving now replaces that save; it stays under Earlier versions.', [['Save mine', function () { save(e.rev); }]], 'warn');
      keepDraft();
      return say((e.kind ? e.message : "Saving didn't work. Try again.") + ' Your changes are still here.', e.kind === 'key' || e.kind === 'access' ? [['Set-up page', function () { location.href = P.root + 'edit.html'; }]] : null, 'warn');
    }
    await dropDraft();
    S.start = html; S.touched = false;
    B.save.disabled = B.cancel.disabled = false;
    stopEditing();
    waitUntilLive(doc ? doc.rev : '');
  }
  function waitUntilLive(rev) {
    var n = 0;
    idleSay('Saved. The site shows it in a few minutes.');
    clearInterval(S.poll);
    S.poll = setInterval(async function () {
      if (++n > 60) { clearInterval(S.poll); return idleSay("Saved, but it isn't on the site yet. Check again later."); }
      try {
        var page = C.readPage(await fetchText(location.pathname + '?t=' + Date.now()));
        if (page && page.rev === rev) { clearInterval(S.poll); idleSay('Saved and live.'); setTimeout(function () { idleSay(''); }, 8000); }
      } catch (e) { /* try again at the next turn */ }
    }, 15000);
  }

  window.NeoROEditor = { state: S, start: startEditing, save: save, content: content, dropAt: dropAt, step: step }; // for tests
})();
