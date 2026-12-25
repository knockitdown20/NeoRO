"""Add the December 2026 neuroendocrine boxes to pages whose update files are written by an older generator.

extra(page, base) returns the page's sections with the boxes for that page from ne_nec.py and ne_ppgl.py added.
build_site.py inserts each box straight after its heading, so of two boxes under one heading the later one in the
file is shown first: new boxes go before the older sections (they then read after them), new 'top' boxes at the end.
"""
import re


def _place(sec):
    return re.search(r'data-place="([^"]+)"', sec).group(1)


def order(secs):
    """Sections in reading order -> file order that build_site.py shows in reading order."""
    top = [s for s in secs if _place(s) == "top"]
    return top + [s for s in reversed(secs) if _place(s) != "top"]


def extra(page, base):
    import ne_nec
    import ne_ppgl
    new = [s for m in (ne_nec, ne_ppgl) for p, s in m.BOXES if p == page]
    return [s for s in reversed(new) if _place(s) != "top"] + list(base) + [s for s in new if _place(s) == "top"]
