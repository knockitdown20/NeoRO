#!/usr/bin/env python3
"""Keep edits made with the in-page editor when the site is rebuilt.

The editor (editor/) saves one file per page, edits/<page path>.json:

  base     the page body as it was built, before the edit
  edited   the same body after the edit
  pending  clashes from earlier builds that have not been looked at yet
  rev      a random id for this save; saved: when it was saved (UTC); day: the date where the editor was

original/, updates/ and neoro_pages/ are never touched, so deleting an edits file brings the page back.

At build time the page is built from its sources as before ("current"). If it still equals `base`, the
edited body is used as it is. If a chapter update has changed the page since, the two sets of changes are
merged block by block (paragraph, list item, table cell...). Where both changed the same passage the edit
stays on the page and the update's version is kept as a clash, which the editor shows and the build logs.

Only the Python standard library is used.
"""
import difflib
import hashlib
import html
import json
import os
import re
from collections import Counter
from html.parser import HTMLParser

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EDITS = os.path.join(ROOT, "edits")

VOID = set("area base br col embed hr img input link meta source track wbr".split())
BLOCK = set("""address article aside blockquote caption center col colgroup dd details div dl dt fieldset figcaption
figure footer form h1 h2 h3 h4 h5 h6 header hr li main nav ol p pre section style summary table tbody td tfoot th thead tr
ul""".split())
CLOSES_P = set("""address article aside blockquote center details dialog dir div dl fieldset figcaption figure footer form h1
h2 h3 h4 h5 h6 header hr main menu nav ol p pre section summary table ul""".split())
HEADINGS = {"h1", "h2", "h3", "h4", "h5", "h6"}
SCOPE_END = {"table", "td", "th", "caption", "button", "object", "#root"}
TABLE_PARTS = {"table", "tbody", "thead", "tfoot", "tr"}
NEVER = {"script", "iframe", "object", "embed", "form", "base", "meta", "frame", "frameset", "applet", "textarea", "select"}
URL_ATTRS = {"href", "src", "srcset", "action", "formaction", "poster", "background", "xlink:href", "data"}
DATE = re.compile(r"\d{4}-\d{2}-\d{2}")
WS = re.compile(r"[ \t\r\n\f]+")


# ---------------------------------------------------------------- reading HTML into a tree

class Node:
    """An element. Text is kept as plain strings in `children`, exactly as written."""
    __slots__ = ("tag", "attrs", "children", "_key", "_words", "blocky")

    def __init__(self, tag, attrs=()):
        self.tag = tag
        self.attrs = list(attrs)
        self.children = []
        self._key = None
        self._words = None
        self.blocky = False

    def get(self, name):
        for k, v in self.attrs:
            if k == name:
                return v or ""
        return None


class Run:
    """Inline content between two block elements: one passage."""
    __slots__ = ("nodes", "_key", "_words")
    tag = "#run"

    def __init__(self, nodes):
        self.nodes = nodes
        self._key = None
        self._words = None


class TreeBuilder(HTMLParser):
    """The parts of a browser's parsing rules that matter for this site's pages."""

    def __init__(self):
        super().__init__(convert_charrefs=False)
        self.root = Node("#root")
        self.stack = [self.root]

    def _text(self, s):
        if s:
            self.stack[-1].children.append(s)

    handle_data = _text

    def handle_entityref(self, name):
        self._text(f"&{name};")

    def handle_charref(self, name):
        self._text(f"&#{name};")

    def _close_to(self, index):
        del self.stack[index:]

    def _find(self, names, stop):
        for i in range(len(self.stack) - 1, 0, -1):
            tag = self.stack[i].tag
            if tag in names:
                return i
            if tag in stop:
                return None
        return None

    def handle_starttag(self, tag, attrs):
        if tag in CLOSES_P:
            i = self._find({"p"}, SCOPE_END)
            if i:
                self._close_to(i)
        if tag in HEADINGS and self.stack[-1].tag in HEADINGS:
            self.stack.pop()
        elif tag == "li":
            i = self._find({"li"}, {"ul", "ol"} | SCOPE_END)
            if i:
                self._close_to(i)
        elif tag in ("dt", "dd"):
            i = self._find({"dt", "dd"}, {"dl"} | SCOPE_END)
            if i:
                self._close_to(i)
        elif tag in ("tr", "td", "th", "tbody", "thead", "tfoot", "caption", "colgroup"):
            i = self._find({"table"}, {"#root"})
            if i is None:
                return
            keep = {"tr": {"table", "tbody", "thead", "tfoot"}, "td": {"table", "tbody", "thead", "tfoot", "tr"}}
            allowed = keep.get("td" if tag == "th" else tag, {"table"})
            while self.stack[-1].tag not in allowed:
                self.stack.pop()
            if tag in ("tr", "td", "th") and self.stack[-1].tag == "table":
                self._push("tbody", [])
            if tag in ("td", "th") and self.stack[-1].tag != "tr":
                self._push("tr", [])
        node = self._push(tag, attrs)
        if tag in VOID:
            self.stack.pop()
        return node

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in VOID and self.stack[-1].tag == tag and self._foreign():
            self.stack.pop()

    def _foreign(self):
        return any(n.tag in ("math", "svg") for n in self.stack)

    def _push(self, tag, attrs):
        node = Node(tag, attrs)
        self.stack[-1].children.append(node)
        self.stack.append(node)
        return node

    def handle_endtag(self, tag):
        if tag in VOID:
            if tag == "br":
                self.handle_starttag("br", [])
            return
        i = self._find({tag}, {"#root"} if tag in TABLE_PARTS | {"td", "th", "caption"} else SCOPE_END - {tag})
        if i:
            self._close_to(i)
        elif tag == "p":
            self._push("p", [])
            self.stack.pop()


def parse(text):
    b = TreeBuilder()
    b.feed(text)
    b.close()
    _mark_blocks(b.root)
    _group(b.root)
    return b.root


def _mark_blocks(node):
    inside = False
    for c in node.children:
        if isinstance(c, Node):
            _mark_blocks(c)
            inside = inside or c.blocky
    node.blocky = node.tag in BLOCK or node.tag == "#root" or inside


def _group(node):
    """Gather neighbouring inline children into runs, all the way down. Empty runs are dropped."""
    if node.tag == "pre" or not node.blocky:
        kids = node.children
        node.children = [Run(kids)] if node.blocky and kids else kids
        return
    out, run = [], []

    def flush():
        if run:
            r = Run(list(run))
            if r_key(r):
                out.append(r)
            run.clear()

    for c in node.children:
        if isinstance(c, Node) and c.blocky:
            flush()
            _group(c)
            out.append(c)
        else:
            run.append(c)
    flush()
    node.children = out


# ---------------------------------------------------------------- comparing and writing

def attrs_key(node):
    return " ".join(f"{k}={v or ''!r}" for k, v in sorted(dict(node.attrs).items()))


def _inline_key(nodes, out):
    for n in nodes:
        if isinstance(n, str):
            out.append(html.unescape(n))
        else:
            out.append(f"\x01<{n.tag} {attrs_key(n)}>\x01")
            _inline_key(n.children, out)
            if n.tag not in VOID:
                out.append(f"\x01</{n.tag}>\x01")


def r_key(run):
    if run._key is None:
        out = []
        _inline_key(run.nodes, out)
        run._key = WS.sub(" ", "".join(out)).strip(" ")
    return run._key


def key(node):
    if isinstance(node, Run):
        return r_key(node)
    if node._key is None:
        inner = "\x02".join(key(c) for c in node.children)
        if node.tag == "div" and "neoro-update-label" in (node.get("class") or ""):
            inner = DATE.sub("DATE", inner)  # every box on a page gets a new date with each update
        digest = hashlib.sha1(f"{node.tag}\x03{attrs_key(node)}\x03{inner}".encode()).hexdigest()
        node._key = digest
    return node._key


def _inline_html(nodes):
    return "".join(n if isinstance(n, str) else to_html(n) for n in nodes)


def start_tag(node):
    a = "".join(f' {k}="{html.escape(v, quote=True)}"' if v is not None else f' {k}=""' for k, v in node.attrs)
    return f"<{node.tag}{a}>"


def to_html(node):
    if isinstance(node, str):
        return node
    if isinstance(node, Run):
        return _inline_html(node.nodes)
    if node.tag in VOID:
        return start_tag(node)
    inner = "".join(to_html(c) for c in node.children)
    if node.tag == "#root":
        return inner
    return f"{start_tag(node)}{inner}</{node.tag}>"


def text_of(node):
    if isinstance(node, str):
        return html.unescape(node)
    if isinstance(node, Run):
        return "".join(text_of(n) for n in node.nodes)
    if node.tag == "style":
        return ""
    sep = " " if node.blocky or node.tag == "br" else ""
    return sep + "".join(text_of(c) for c in node.children) + sep


def plain(node):
    return WS.sub(" ", text_of(node)).strip()


def words(node):
    if node._words is None:
        node._words = Counter(re.findall(r"\w+|<img", plain(node).lower() + " " + " ".join(images_in(node))))
    return node._words


def images_in(node):
    if isinstance(node, str):
        return []
    if isinstance(node, Node) and node.tag == "img":
        return ["<img " + (node.get("src") or "")]
    kids = node.nodes if isinstance(node, Run) else node.children
    return [i for c in kids for i in images_in(c)]


def likeness(a, b):
    if a.tag != b.tag:
        return 0.0
    wa, wb = words(a), words(b)
    total = sum(wa.values()) + sum(wb.values())
    if not total:
        return 0.6
    return 2 * sum((wa & wb).values()) / total


# ---------------------------------------------------------------- three-way merge

def align(base, other):
    """Match two lists of children. Returns (match, inserts): match[i] is the counterpart of base[i] or None,
    inserts[i] lists the children of `other` that stand before base[i] and have no counterpart."""
    match = [None] * len(base)
    inserts = [[] for _ in range(len(base) + 1)]
    sm = difflib.SequenceMatcher(None, [key(n) for n in base], [key(n) for n in other], autojunk=False)
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == "equal":
            for d in range(i2 - i1):
                match[i1 + d] = other[j1 + d]
            continue
        a, b = base[i1:i2], other[j1:j2]
        pairs = _pair(a, b)
        at = i1
        for j, node in enumerate(b):
            i = pairs.get(j)
            if i is None:
                inserts[at].append(node)
            else:
                match[i1 + i] = node
                at = i1 + i + 1
    return match, inserts


def _pair(a, b):
    """Best in-order pairing of changed children, {index in b: index in a}."""
    n, m = len(a), len(b)
    if not n or not m:
        return {}
    if n * m > 40000:
        return {k: k for k in range(min(n, m)) if likeness(a[k], b[k]) > 0.35}
    only = n == 1 and m == 1
    score = [[0.0] * (m + 1) for _ in range(n + 1)]
    like = [[0.0] * m for _ in range(n)]
    for i in range(n - 1, -1, -1):
        for j in range(m - 1, -1, -1):
            s = likeness(a[i], b[j])
            if only and a[i].tag == b[j].tag:
                s = max(s, 0.5)
            like[i][j] = s if s > 0.35 else 0.0
            take = like[i][j] + score[i + 1][j + 1] if like[i][j] else 0.0
            score[i][j] = max(take, score[i + 1][j], score[i][j + 1])
    pairs, i, j = {}, 0, 0
    while i < n and j < m:
        if like[i][j] and score[i][j] == like[i][j] + score[i + 1][j + 1]:
            pairs[j] = i
            i, j = i + 1, j + 1
        elif score[i][j] == score[i + 1][j]:
            i += 1
        else:
            j += 1
    return pairs


class Merger:
    def __init__(self):
        self.clashes = []
        self.heading = ""

    def clash(self, base, mine, theirs):
        def show(n):
            return to_html(n) if n is not None else ""
        c = {"heading": self.heading, "base": show(base), "mine": show(mine), "theirs": show(theirs)}
        c["id"] = hashlib.sha1("\x00".join([c["base"], c["mine"], c["theirs"]]).encode()).hexdigest()[:12]
        self.clashes.append(c)

    def emit(self, out, node):
        out.append(node)
        self._see(node)

    def _see(self, node):
        if isinstance(node, Node):
            if node.tag in HEADINGS:
                self.heading = plain(node)
            else:
                for c in node.children:
                    self._see(c)

    def children(self, base, mine, theirs):
        me, my_new = align(base, mine)
        them, their_new = align(base, theirs)
        out = []
        for i in range(len(base) + 1):
            seen = set()
            for node in their_new[i]:
                seen.add(key(node))
                self.emit(out, node)
            for node in my_new[i]:
                if key(node) not in seen:
                    self.emit(out, node)
            if i == len(base):
                break
            b, m, t = base[i], me[i], them[i]
            m_same = m is not None and key(m) == key(b)
            t_same = t is not None and key(t) == key(b)
            if m_same:
                if t is not None:
                    self.emit(out, t)
            elif t_same:
                if m is not None:
                    self.emit(out, m)
            elif m is None and t is None:
                pass
            elif m is None:
                self.clash(b, None, t)
            elif t is None:
                self.clash(b, m, None)
                self.emit(out, m)
            elif key(m) == key(t):
                self.emit(out, t)
            elif isinstance(b, Run):
                self.emit(out, self.passage(b, m, t))
            else:
                self.element(out, b, m, t)
        return out

    def element(self, out, b, m, t):
        if b.tag in HEADINGS:
            self.heading = plain(m)
        node = Node(m.tag, self.attrs(b, m, t))
        node.blocky = m.blocky
        node.children = self.children(b.children, m.children, t.children)
        out.append(node)

    @staticmethod
    def attrs(b, m, t):
        base, mine, theirs = dict(b.attrs), dict(m.attrs), dict(t.attrs)
        out = []
        for k in list(dict.fromkeys(list(theirs) + list(mine))):
            v = theirs.get(k, ...) if mine.get(k, ...) == base.get(k, ...) else mine.get(k, ...)
            if v is not ...:
                out.append((k, v))
        return out

    def passage(self, b, m, t):
        """Both changed the same passage. If the update only changed links or other tags, not the words,
        its new tags are carried into the edit; otherwise the edit stays and the clash is noted."""
        if plain(b) == plain(t):
            old, new = [], []
            _tags(b.nodes, old)
            _tags(t.nodes, new)
            if [n.tag for n in old] == [n.tag for n in new]:
                swap = {}
                for o, n in zip(old, new):
                    if attrs_key(o) != attrs_key(n):
                        swap[(o.tag, attrs_key(o))] = n.attrs
                mine = parse(to_html(m)).children
                if len(mine) == 1 and isinstance(mine[0], Run):
                    tags = []
                    _tags(mine[0].nodes, tags)
                    for n in tags:
                        n.attrs = swap.get((n.tag, attrs_key(n)), n.attrs)
                    return mine[0]
        self.clash(b, m, t)
        return m


def _tags(nodes, out):
    for n in nodes:
        if isinstance(n, Node):
            out.append(n)
            _tags(n.children, out)


def merge(base, edited, current):
    """Return (html, clashes)."""
    b, e, c = parse(base), parse(edited), parse(current)
    if key(b) == key(c):
        return edited, []
    m = Merger()
    root = Node("#root")
    root.children = m.children(b.children, e.children, c.children)
    return to_html(root), m.clashes


# ---------------------------------------------------------------- safety, files

RISKY = re.compile(r"<\s*/?\s*(?:" + "|".join(sorted(NEVER)) + r")\b|\son[a-z]+\s*=|(?:java|vb)script\s*:|data\s*:\s*text", re.I)


def make_safe(text):
    """Drop scripts, frames, forms, on... handlers and script links. The editor does this too; the wikibook
    pages have none, so this normally changes nothing."""
    if not RISKY.search(text):
        return text

    def walk(node):
        kids = node.nodes if isinstance(node, Run) else node.children
        kept = []
        for c in kids:
            if isinstance(c, Node):
                if c.tag in NEVER:
                    continue
                c.attrs = [(k, v) for k, v in c.attrs if not k.startswith("on") and not (
                    k in URL_ATTRS and re.match(r"(?:java|vb)script:|data:text", re.sub(r"[\s\x00-\x20]", "", v or ""), re.I))]
            if not isinstance(c, str):
                walk(c)
            kept.append(c)
        kids[:] = kept
    root = parse(text)
    walk(root)
    return to_html(root)


def edit_file(path):
    return os.path.join(EDITS, path + ".json")


def load_edit(path):
    """The saved edit for a page, or None. Text may be stored as one string or as a list of lines."""
    f = edit_file(path)
    if not os.path.exists(f):
        return None
    with open(f, encoding="utf-8") as fh:
        d = json.load(fh)
    for k in ("base", "edited"):
        if isinstance(d.get(k), list):
            d[k] = "\n".join(d[k])
        if not isinstance(d.get(k), str):
            raise ValueError(f"no '{k}' text")
    if not d.get("rev") or not DATE.match(d.get("saved", "")):
        raise ValueError("no 'rev' or 'saved'")
    d["pending"] = d.get("pending") or []
    if not DATE.fullmatch(str(d.get("day"))):
        d["day"] = d["saved"][:10]
    return d


def all_edits():
    """Page paths that have an edits file."""
    out = []
    for root, _, files in os.walk(EDITS):
        for name in files:
            if name.endswith(".json"):
                out.append(os.path.relpath(os.path.join(root, name), EDITS)[:-5].replace(os.sep, "/"))
    return sorted(out)


def apply_edit(path, current):
    """Return None when the page has no edit, else a dict: html, base (the page without the edit), rev, saved, clashes."""
    d = load_edit(path)
    if d is None:
        return None
    merged, clashes = merge(d["base"], d["edited"], current)
    seen = {c["id"] for c in clashes}
    clashes += [c for c in d["pending"] if c.get("id") not in seen]
    return {"html": make_safe(merged), "base": current, "rev": d["rev"], "saved": d["day"], "clashes": clashes}
