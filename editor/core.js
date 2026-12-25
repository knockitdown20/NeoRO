/* NeoRO in-page editor: saving to GitHub, and cleaning what a browser leaves behind when a page is edited.
   No page or button code here, so it can also run in tests (see tests/). */
(function (root, factory) {
  var api = factory(root);
  if (typeof module === 'object' && module.exports) module.exports = api;
  root.NeoROCore = api;
})(typeof self !== 'undefined' ? self : globalThis, function (root) {
  'use strict';

  var REPO = { owner: 'knockitdown20', name: 'NeoRO', branch: 'main' };
  var KEY = 'neoro-editor-key', PRACTICE = 'neoro-editor-practice';

  function Problem(kind, message) {
    var e = new Error(message);
    e.kind = kind;
    return e;
  }

  // ------------------------------------------------------------ GitHub

  function GitHub(key, options) {
    options = options || {};
    this.key = key;
    this.repo = options.repo || REPO;
    this.fetch = options.fetch || root.fetch.bind(root);
    this.base = 'https://api.github.com/repos/' + this.repo.owner + '/' + this.repo.name;
  }

  GitHub.prototype.call = async function (method, path, body, options) {
    options = options || {};
    var r;
    try {
      r = await this.fetch(this.base + path, {
        method: method, cache: 'no-store',
        headers: Object.assign({
          'Authorization': 'Bearer ' + this.key,
          'Accept': options.raw ? 'application/vnd.github.raw+json' : 'application/vnd.github+json'
        }, body ? { 'Content-Type': 'application/json' } : {}),
        body: body ? JSON.stringify(body) : undefined
      });
    } catch (e) {
      throw Problem('offline', "GitHub can't be reached. Check your connection and try again.");
    }
    if (r.status === 404 && options.missing) return null;
    if (r.status === 401) throw Problem('key', 'GitHub no longer accepts this key. It may have expired or been deleted. Make a new one on the editor set-up page.');
    if (r.status === 409 || (r.status === 422 && options.race)) throw Problem('moved', 'The repository changed while saving.');
    if (r.status === 403 || r.status === 404) {
      if (r.status === 403 && r.headers && r.headers.get && r.headers.get('x-ratelimit-remaining') === '0') throw Problem('limit', 'GitHub has had too many requests from this key. Wait a few minutes and try again.');
      throw Problem('access', "This key can't save to NeoRO. It needs access to the NeoRO repository with Contents set to Read and write.");
    }
    if (!r.ok) throw Problem('github', 'GitHub answered with an error (' + r.status + '). Try again in a minute.');
    return options.raw ? r.text() : r.json();
  };

  /** Does the key open NeoRO, and may it write? Writing is checked with a loose blob: it is in no commit and changes nothing. */
  GitHub.prototype.check = async function () {
    await this.call('GET', '');
    await this.call('POST', '/git/blobs', { content: 'NeoRO editor key check', encoding: 'utf-8' });
    return true;
  };

  function editPath(page) { return 'edits/' + page + '.json'; }
  function urlPath(p) { return p.split('/').map(encodeURIComponent).join('/'); }

  GitHub.prototype.readEdit = async function (page, ref) {
    var text = await this.call('GET', '/contents/' + urlPath(editPath(page)) + '?ref=' + encodeURIComponent(ref || this.repo.branch), null, { raw: true, missing: true });
    return text === null ? null : unpack(JSON.parse(text));
  };

  GitHub.prototype.versions = async function (page) {
    var list = await this.call('GET', '/commits?per_page=30&sha=' + encodeURIComponent(this.repo.branch) + '&path=' + encodeURIComponent(editPath(page)));
    return list.map(function (c) { return { sha: c.sha, date: c.commit.committer.date, message: c.commit.message.split('\n')[0] }; });
  };

  /**
   * Save one page as one commit: its edits file and any new pictures.
   * job: {page, doc (null = remove the edit), pictures: [{path, base64}], expect (rev this edit started from), message}
   * Other people's or other tabs' work is never overwritten: a changed edits file stops with 'changed',
   * and a branch that moved is read again and the commit rebuilt on top of it.
   */
  GitHub.prototype.save = async function (job) {
    var self = this, blobs = null;
    for (var attempt = 0; attempt < 6; attempt++) {
      var ref = await self.call('GET', '/git/ref/heads/' + self.repo.branch);
      var head = ref.object.sha;
      var now = await self.readEdit(job.page, head);
      if ((now ? now.rev : '') !== (job.expect || '')) throw Object.assign(Problem('changed', 'This page was saved from another tab or device after you opened it.'), { rev: now ? now.rev : '' });
      if (!blobs) {
        blobs = [];
        for (var i = 0; i < (job.pictures || []).length; i++) {
          var b = await self.call('POST', '/git/blobs', { content: job.pictures[i].base64, encoding: 'base64' });
          blobs.push({ path: job.pictures[i].path, mode: '100644', type: 'blob', sha: b.sha });
        }
        if (job.doc) {
          var d = await self.call('POST', '/git/blobs', { content: JSON.stringify(pack(job.doc), null, 1) + '\n', encoding: 'utf-8' });
          blobs.push({ path: editPath(job.page), mode: '100644', type: 'blob', sha: d.sha });
        }
      }
      var changes = blobs.slice();
      if (!job.doc) {
        if (!now) return { sha: head, nothing: true };
        changes.push({ path: editPath(job.page), mode: '100644', type: 'blob', sha: null });
      }
      var commit = await self.call('GET', '/git/commits/' + head);
      var tree = await self.call('POST', '/git/trees', { base_tree: commit.tree.sha, tree: changes });
      var made = await self.call('POST', '/git/commits', { message: job.message, tree: tree.sha, parents: [head] });
      try {
        await self.call('PATCH', '/git/refs/heads/' + self.repo.branch, { sha: made.sha, force: false }, { race: true });
        return { sha: made.sha };
      } catch (e) {
        if (e.kind !== 'moved') throw e;
        await new Promise(function (r) { setTimeout(r, 400 + 600 * attempt); });
      }
    }
    throw Problem('busy', 'Other updates kept arriving while saving. Try again in a minute.');
  };

  // Long texts are stored line by line, so that each save shows up on GitHub as a readable difference.
  function pack(doc) { return Object.assign({}, doc, { base: doc.base.split('\n'), edited: doc.edited.split('\n') }); }
  function unpack(d) {
    ['base', 'edited'].forEach(function (k) { if (Array.isArray(d[k])) d[k] = d[k].join('\n'); });
    d.pending = d.pending || [];
    return d;
  }

  function newRev() {
    var a = new Uint8Array(6);
    root.crypto.getRandomValues(a);
    return Date.now().toString(36) + '-' + Array.from(a, function (x) { return x.toString(16).padStart(2, '0'); }).join('');
  }

  // ------------------------------------------------------------ cleaning

  var NEVER = 'script,iframe,object,embed,form,base,meta,frame,frameset,applet,textarea,select,noscript';
  var URL_ATTR = /^(?:href|src|srcset|action|formaction|poster|background|xlink:href|data)$/i;
  var BAD_URL = /^(?:java|vb)script:|^data:(?!image\/)/i;

  function safe(el) {
    el.querySelectorAll(NEVER).forEach(function (n) { n.remove(); });
    el.querySelectorAll('*').forEach(function (n) {
      Array.from(n.attributes).forEach(function (a) {
        if (/^on/i.test(a.name) || (URL_ATTR.test(a.name) && BAD_URL.test(a.value.replace(/[\s\u0000-\u0020]/g, '')))) n.removeAttribute(a.name);
      });
    });
    return el;
  }

  function dropComments(el) {
    var w = el.ownerDocument.createTreeWalker(el, 128), list = [];
    while (w.nextNode()) list.push(w.currentNode);
    list.forEach(function (c) { c.remove(); });
    return el;
  }

  function unwrap(n) {
    while (n.firstChild) n.parentNode.insertBefore(n.firstChild, n);
    n.remove();
  }

  /** HTML text -> a detached <div> holding it, read the way a page is read. */
  function read(html) {
    var doc = new root.DOMParser().parseFromString('<!DOCTYPE html><body><div class="mw-body-content">' + html + '</div></body>', 'text/html');
    return doc.body.firstChild;
  }

  /** The body text of a published page, and the id of the edit it was built with. */
  function readPage(html) {
    var doc = new root.DOMParser().parseFromString(html, 'text/html');
    var body = doc.querySelector('.mw-body-content'), s = doc.querySelector('script[data-page]');
    if (!body || !s) return null;
    return { content: dropComments(body).innerHTML, rev: s.getAttribute('data-rev') || '' };
  }

  function normal(html) { return dropComments(read(html)).innerHTML; }
  function squash(s) { return (s || '').replace(/[\s\u00a0\u200b]+/g, ' ').trim(); }

  /**
   * The page body as it should be saved. `area` is the live element; it is copied, not changed.
   * Elements the browser made while editing carry data-nro-new; only those are tidied.
   */
  function cleaned(area, options) {
    var el = area.cloneNode(true);
    dropComments(el);
    el.querySelectorAll('[data-nro-path]').forEach(function (img) {
      img.setAttribute('src', options.root + img.getAttribute('data-nro-path'));
      img.removeAttribute('data-nro-path');
    });
    el.querySelectorAll('figcaption[data-nro-ph]').forEach(function (c) {
      if (squash(c.textContent) === options.placeholder) c.remove();
      else c.removeAttribute('data-nro-ph');
    });
    el.querySelectorAll('img[data-nro-alt]').forEach(function (img) {
      var fig = img.closest('figure'), cap = fig && fig.querySelector('figcaption');
      img.setAttribute('alt', cap ? squash(cap.textContent) : '');
      img.removeAttribute('data-nro-alt');
    });
    var fresh = Array.from(el.querySelectorAll('[data-nro-new]'));
    fresh.forEach(function (n) {
      n.removeAttribute('data-nro-new');
      n.removeAttribute('style');
      n.removeAttribute('dir');
      if (n.id && Array.from(el.querySelectorAll('[id]')).filter(function (x) { return x.id === n.id; }).length > 1) n.removeAttribute('id');
    });
    fresh.reverse().forEach(function (n) {
      if (!n.parentNode) return;
      if ((n.tagName === 'SPAN' && !n.attributes.length) || n.tagName === 'FONT') return unwrap(n);
      if (/^(?:B|I|U|A|STRONG|EM|SUB|SUP|SPAN)$/.test(n.tagName) && !n.textContent && !n.querySelector('img,br')) n.remove();
    });
    el.querySelectorAll('[contenteditable]').forEach(function (n) { n.removeAttribute('contenteditable'); });
    el.querySelectorAll('img[draggable]').forEach(function (n) { n.removeAttribute('draggable'); });
    el.querySelectorAll('aside.neoro-update').forEach(function (box) {
      var label = box.querySelector('.neoro-update-label');
      if (!box.querySelector('img') && squash(box.textContent) === squash(label ? label.textContent : '')) box.remove();
    });
    if (options.base) contentsList(el, options.base);
    return safe(el).innerHTML;
  }

  /** Keep a page's own list of contents in step with headings that were renamed or deleted. */
  function contentsList(el, base) {
    var links = el.querySelectorAll('.toc a[href^="#"], #toc a[href^="#"]');
    if (!links.length) return;
    function byId(where, id) { return Array.from(where.querySelectorAll('[id]')).find(function (x) { return x.id === id; }); }
    links.forEach(function (a) {
      var id = a.getAttribute('href').slice(1);
      try { id = decodeURIComponent(id); } catch (e) { /* keep as written */ }
      var was = byId(base, id), is = byId(el, id), text = a.querySelector('.toctext');
      if (!was || !text) return;
      if (!is) { var li = a.closest('li'); if (li) li.remove(); return; }
      if (squash(is.textContent) !== squash(was.textContent)) text.textContent = squash(is.textContent);
    });
    el.querySelectorAll('.toc ul, #toc ul').forEach(function (u) { if (!u.querySelector('li')) u.remove(); });
  }

  /** Pasted text from Word, Google Docs, web pages: keep the structure, drop the styling, scripts and pictures. */
  var KEEP = { P: 1, BR: 1, B: 1, STRONG: 1, I: 1, EM: 1, U: 1, SUB: 1, SUP: 1, A: 1, UL: 1, OL: 1, LI: 1, TABLE: 1, THEAD: 1, TBODY: 1, TR: 1, TD: 1, TH: 1, H3: 1, H4: 1, BLOCKQUOTE: 1, CODE: 1, PRE: 1 };
  function pasted(html) {
    var doc = new root.DOMParser().parseFromString(html, 'text/html'), body = dropComments(doc.body);
    body.querySelectorAll(NEVER + ',style,link,title,img,svg,video,audio,picture,input,button').forEach(function (n) { n.remove(); });
    Array.from(body.querySelectorAll('*')).reverse().forEach(function (n) {
      var tag = n.tagName, style = n.getAttribute('style') || '';
      if (tag === 'H1' || tag === 'H2' || (tag === 'DIV' && !n.querySelector('p,div,ul,ol,table,h3,h4,pre,blockquote') && squash(n.textContent))) {
        var x = doc.createElement(tag === 'DIV' ? 'p' : 'h3');
        while (n.firstChild) x.appendChild(n.firstChild);
        n.replaceWith(x);
        return;
      }
      if (!KEEP[tag] || ((tag === 'B' || tag === 'STRONG') && /font-weight:\s*(?:normal|[1-4]00)/.test(style))) return unwrap(n);
      Array.from(n.attributes).forEach(function (a) {
        var ok = (tag === 'A' && a.name === 'href' && /^(?:https?:|mailto:|#)/i.test(a.value.trim())) || (/^T[DH]$/.test(tag) && /^(?:col|row)span$/.test(a.name) && /^\d+$/.test(a.value));
        if (!ok) n.removeAttribute(a.name);
      });
      if (tag === 'TABLE') n.className = 'wikitable';
      if (tag === 'A' && !n.hasAttribute('href')) unwrap(n);
    });
    return body.innerHTML.replace(/^\s+|\s+$/g, '');
  }

  // ------------------------------------------------------------ Wikimedia pictures

  /** A sharper copy of a Wikimedia thumbnail for a wider display, or null if the present one is enough.
      Only the sizes Wikimedia keeps ready are used. */
  var THUMB = /^(?:https:)?\/\/(?:thumb|upload)\.wikimedia\.org\/wikipedia\/([a-z]+)\/thumb\/(\w\/\w\w\/([^/]+))\/((?:page\d+-)?)(\d+)px-([^/?]+)(\?.*)?$/;
  function sharper(src, fileWidth, need) {
    var m = THUMB.exec(src || '');
    if (!m || !fileWidth || need <= +m[5]) return null;
    var vector = /\.svg$/i.test(m[3]);
    var size = [250, 330, 500, 960, 1280, 1920].find(function (s) { return s >= need && (vector || s < fileWidth); });
    if (size) return 'https://thumb.wikimedia.org/wikipedia/' + m[1] + '/thumb/' + m[2] + '/' + m[4] + size + 'px-' + m[6] + (m[7] || '');
    if (/\.(?:jpe?g|png|gif)$/i.test(m[3])) return 'https://upload.wikimedia.org/wikipedia/' + m[1] + '/' + m[2];
    return null;
  }

  return {
    REPO: REPO, KEY: KEY, PRACTICE: PRACTICE, GitHub: GitHub, Problem: Problem, newRev: newRev, editPath: editPath, urlPath: urlPath,
    cleaned: cleaned, pasted: pasted, read: read, readPage: readPage, normal: normal, safe: safe, squash: squash, sharper: sharper, unwrap: unwrap
  };
});
