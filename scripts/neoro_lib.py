"""Small helpers for writing NeoRO update files (updates/<page path>.html).

Each update file starts with <!-- summary: ... --> and <!-- updated: YYYY-MM-DD -->, then
<section data-place="top|after:<heading id>" [data-kind=guideline|astro|figure data-label=...]> blocks.
scripts/build_site.py inserts the blocks into the page and lists the change on the Updates page.
"""
import html
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WIKI = "/wiki/Radiation_Oncology/"


def esc(t):
    return html.escape(t, quote=True)


def a(url, label):
    return f'<a href="{esc(url)}">{label}</a>'


def pm(pmid, label="PubMed"):
    return a(f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/", label)


def doi(d, label=None):
    return a(f"https://doi.org/{d}", label or f"doi:{d}")


def wiki(page, label):
    """Link to another page of the book (rewritten to the NeoRO copy by build_site.py)."""
    return a(WIKI + page, label)


def tag(text):
    return f'<span class="neoro-tag">{text}</span>'


def _items(items):
    out = []
    for it in items:
        if isinstance(it, tuple):
            text, sub = it
            out.append(f"<li>{text}{_ul(sub)}</li>")
        else:
            out.append(f"<li>{it}</li>")
    return "".join(out)


def _ul(items):
    return f"<ul>{_items(items)}</ul>" if items else ""


def E(name, comparison, items, read=(), tags=()):
    """One trial or meta-analysis entry: name -- comparison, details, then 'Read at' links."""
    t = "".join(tag(x) for x in tags)
    links = "; ".join(a(u, l) for l, u in read)
    src = f'<li class="src">Read at: {links}</li>' if read else ""
    return f"<li><b>{name}</b> -- {comparison} {t}<ul>{_items(items)}{src}</ul></li>"


def S(place, heading, entries, intro=""):
    """A green evidence box holding a heading and a list of entries."""
    h = f"<h4>{heading}</h4>" if heading else ""
    p = f"<p>{intro}</p>" if intro else ""
    return f'<section data-place="{place}">\n{h}{p}<ul>\n' + "\n".join(entries) + "\n</ul>\n</section>"


def HTML(place, body):
    """A green box with free HTML."""
    return f'<section data-place="{place}">\n{body}\n</section>'


def G(place, label, recs, src):
    """An orange guideline box. recs: (topic, text, level) tuples; src: source line (HTML)."""
    rows = "\n".join(
        f'<div class="rec"><b>{t}</b> {x}' + (f' <span class="lvl">{l}</span>' if l else "") + "</div>"
        for t, x, l in recs)
    return (f'<section data-place="{place}" data-kind="guideline" data-label="{esc(label)}">\n'
            f'{rows}\n<p class="src">{src}</p>\n</section>')


def FIG(place, src, alt, caption, label="Figure: WHO 2021 classification of diffuse gliomas"):
    """A grey figure box; src may be 'asset:<file>' for a file in assets/."""
    return (f'<section data-place="{place}" data-kind="figure" data-label="{esc(label)}">\n'
            f'<figure><a href="{esc(src)}"><img src="{esc(src)}" alt="{esc(alt)}" loading="lazy"></a>'
            f'<figcaption>{caption}</figcaption></figure>\n</section>')


def write(path, summary, date, sections):
    f = os.path.join(ROOT, "updates", path + ".html")
    os.makedirs(os.path.dirname(f), exist_ok=True)
    with open(f, "w", encoding="utf-8") as fh:
        fh.write(f"<!-- summary: {summary} -->\n<!-- updated: {date} -->\n" + "\n".join(sections) + "\n")
    print("wrote", os.path.relpath(f, ROOT))


def write_page(path, title, summary, date, parts):
    """A NeoRO page of its own (a new subsection the wikibook lacks): neoro_pages/<path>.html.

    title is the full page title, e.g. "Radiation Oncology/Palliation/Oligometastases"; it must match
    the path with spaces for underscores. parts are HTML strings: plain HTML (headings with id="...",
    paragraphs) and S()/G()/HTML() boxes, which the builder draws as green or orange boxes.
    """
    if title.replace(" ", "_") != "Radiation_Oncology/" + path:
        raise SystemExit(f"title {title!r} does not match path {path!r}")
    f = os.path.join(ROOT, "neoro_pages", path + ".html")
    os.makedirs(os.path.dirname(f), exist_ok=True)
    with open(f, "w", encoding="utf-8") as fh:
        fh.write(f"<!-- title: {title} -->\n<!-- summary: {summary} -->\n<!-- updated: {date} -->\n"
                 + "\n".join(parts) + "\n")
    print("wrote", os.path.relpath(f, ROOT))
