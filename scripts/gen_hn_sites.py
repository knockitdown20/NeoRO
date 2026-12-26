#!/usr/bin/env python3
"""NeoRO update files for the larynx, hypopharynx, oropharynx, oral cavity and unknown primary pages (December 2026).

Merges the topic modules hn_sites_a_preservation (larynx preservation, advanced larynx and hypopharynx cancer),
hn_sites_b_glottis (glottis, supraglottis, subglottis), hn_sites_c_deesc (oropharynx: chemoradiotherapy, de-escalation),
hn_sites_d_oropharynx (oropharynx: surgery, neck, protons, biomarkers), hn_sites_e_oral_surgery and hn_sites_f_oral_rt
(oral cavity), hn_sites_g_unknown (unknown primary) and hn_sites_h_guidelines (staging and guidelines), and writes one
update file per page: what is new, notes on the original text, then the boxes under their headings.

Every number was read at the source linked in its entry's "Read at" line on 26 December 2026.
The builder puts each box straight after its heading, so boxes sharing a heading are written in reverse here and read
in the order the modules give.
Run: cd scripts && python3 gen_hn_sites.py
"""
import re
from collections import OrderedDict

from neoro_lib import HTML, write
from hn_sites_common import D, dump_refs, hn
import hn_sites_a_preservation as A
import hn_sites_b_glottis as B
import hn_sites_c_deesc as C
import hn_sites_d_oropharynx as Do
import hn_sites_e_oral_surgery as Eo
import hn_sites_f_oral_rt as F
import hn_sites_g_unknown as Gu
import hn_sites_h_guidelines as H
from hn_sites_notes import NEW, NOTES

MODULES = [("a", A), ("b", B), ("c", C), ("d", Do), ("e", Eo), ("f", F), ("g", Gu), ("h", H)]
HN = "Head_&_Neck/"

# Entries left out because another module has the same study on the same page: (module, page, start of the name).
DROP = [
    ("a", "Larynx/Overview", "Brazilian Head and Neck"),
    ("c", "Oropharynx", "Tata Memorial (India; phase III): IMRT"),
    ("c", "Oropharynx", "IMMUNEBOOST"),
    ("d", "Oropharynx", "RTOG 0129"),
    ("d", "Oropharynx", "OPTIMA II"),
    ("h", "Oropharynx", "HNCIG"),
    ("e", "Oral_cavity", "Singapore trial"),
    ("e", "Oral_cavity", "Systematic review 2021"),
]
# Boxes moved to another heading: (module, page, old place) -> new place.
MOVE = {("f", "Oral_cavity", "top"): "after:Older_staging_systems"}


def place_of(sec):
    return re.search(r'data-place="([^"]+)"', sec).group(1)


def title_of(sec):
    m = re.search(r'data-label="([^"]+)"', sec) or re.search(r"<h[34][^>]*>(.*?)</h[34]>", sec)
    return re.sub("<[^>]+>", "", m.group(1)) if m else ""


def drop_entries(mod, page, sec):
    for m, p, start in DROP:
        if (m, p) != (mod, page):
            continue
        head, *entries = re.split(r"\n(?=<li><b>)", sec)
        keep = [e for e in entries if not e.startswith("<li><b>" + start)]
        if len(keep) == len(entries):
            continue
        DROPPED.add((m, p, start))
        if not keep:
            return None
        if not entries[-1] in keep:      # the closing tags sit in the last entry
            keep[-1] += "\n</ul>\n</section>"
        sec = "\n".join([head] + keep)
    return sec


DROPPED = set()


def anchor(sec, i):
    """Give the box an id, so that the list at the top of the page can link to it."""
    if "<h4>" in sec:
        return sec.replace("<h4>", f'<h4 id="neoro-{i}">', 1)
    return re.sub(r'<div class="rec">', f'<div class="rec" id="neoro-{i}">', sec, count=1)


def order_of_headings(page):
    from neoro_lib import ROOT
    raw = open(f"{ROOT}/original/html/{HN}{page}.html", encoding="utf-8").read()
    return re.findall(r'<h[2-6][^>]*\bid="([^"]+)"', raw)


def main():
    pages, names = OrderedDict(), OrderedDict()
    for key, m in MODULES:
        for page, sec in m.BOXES:
            page = page[len(HN):]
            sec = drop_entries(key, page, sec)
            if sec is None:
                continue
            new = MOVE.get((key, page, place_of(sec)))
            if new:
                sec = sec.replace(f'data-place="{place_of(sec)}"', f'data-place="{new}"', 1)
            sec = re.sub(r"\s*\((?:added|updated) December 2026\)", "", sec)
            # the grade belongs on the line of the recommendation, not after its supporting papers
            sec = re.sub(r'(<div class="gl-refs">(?:(?!</div>).)*</div>)\s*(<span class="lvl">[^<]*</span>)', r" \2\1", sec)
            pages.setdefault(page, []).append(sec)
        for page, ns in m.NAMES.items():
            page = page[len(HN):]
            names.setdefault(page, []).extend(n for n in ns if n not in names.get(page, []))
    left = {d for d in DROP} - DROPPED
    if left:
        raise SystemExit(f"entries to drop not found: {left}")

    count = {}
    for page, secs in pages.items():
        heads = order_of_headings(page)
        pos = {h: i for i, h in enumerate(heads)}
        secs.sort(key=lambda s: pos[place_of(s)[6:].replace("&amp;", "&")])      # stable: module order within a heading
        links = []
        for i, sec in enumerate(secs):
            t = title_of(sec)
            if t:
                secs[i] = anchor(sec, i + 1)
                links.append(f'<li><a href="#neoro-{i + 1}">{t}</a></li>')
        count[page] = (sum(s.count("<li><b>") and len(re.findall(r"^<li><b>", s, re.M)) for s in secs),
                       sum('data-kind="guideline"' in s for s in secs), len(secs))
        jump = ("<p><b>Boxes added on this page, in reading order:</b></p><ul>" + "".join(links) + "</ul>") if len(links) > 3 else ""
        top = [HTML("top", "<h4>What is new (December 2026)</h4><ul>" + "".join(f"<li>{x}</li>" for x in NEW[page]) + "</ul>" + jump)]
        if NOTES.get(page):
            top.append(HTML("top", "<h4>Notes on the original text of this page</h4><p>The text of the wikibook is left as it was. "
                            "These points differ from the sources it cites, or are out of date:</p><ul>"
                            + "".join(f"<li>{x}</li>" for x in NOTES[page]) + "</ul>"))
        groups = OrderedDict()
        for s in secs:
            groups.setdefault(place_of(s), []).append(s)
        out = top + [x for g in groups.values() for x in reversed(g)]
        write(HN + page, "Added evidence: " + "; ".join(names.get(page, [])) + ".", D, out)

    label = OrderedDict([("Larynx/Overview", "Overview"), ("Larynx/Staging", "Staging"), ("Larynx/Glottis", "Glottic larynx"),
                         ("Larynx/Supraglottis", "Supraglottic larynx"), ("Larynx/Subglottis", "Subglottic larynx")])
    rows = "".join(f"<li>{hn(p, l)}: " + "; ".join(t for t in map(title_of, pages[p]) if t) + "</li>" for p, l in label.items())
    write(HN + "Larynx", "Links to the updated larynx pages.", D,
          [HTML("top", "<h4>Updated in December 2026</h4><p>Randomised trials, meta-analyses, staging and current guidelines are in marked boxes on these pages:</p><ul>"
                + rows + "</ul>")])
    dump_refs()
    for p, c in count.items():
        print(p, "entries, guideline boxes, boxes:", c)


if __name__ == "__main__":
    main()
