"""Shared helpers for the rectum chapter generators (December 2026).

Modules scripts/rectum_<topic>.py define BOXES, NAMES and UNREADABLE; scripts/gen_rectum.py merges them.
PL() links a trial citation and GR() a guideline supporting paper. Where no PubMed ID is given, the
reference is queued in data/refs_rectum.json; GitHub Actions (pmids_rectum.yml) looks it up and writes
data/pmids_rectum.json, which is used when the title match is 0.85 or more.
"""
import json
import os

from neoro_lib import ROOT, a, esc

D = "2026-12-23"
REFS = {}
# Matches below 0.85 that were checked by hand (journal, year and subject agree with the source read).
HAND_CHECKED = {
    "Wang_2026_Doublet long-course total neoadjuvant th": "42492015",
    "Bach_2026_Chemoradiotherapy versus short-course ra": "42633754",
    "Xia_2024_TORCH toripalimab short-course radiother": "38950321",
    "Dossa_2017_Dossa watch and wait clinical complete r": "28479372"
}
_PMIDS_FILE = os.path.join(ROOT, "data", "pmids_rectum.json")
try:
    _PM = json.load(open(_PMIDS_FILE, encoding="utf-8"))
except FileNotFoundError:
    _PM = {}


def _lookup(title, first, year, pmid, doi):
    key = f"{first}_{year}_{title[:40]}"
    if pmid:
        return str(pmid)
    hit = _PM.get(key)
    if hit and hit.get("pmid") and ((hit.get("score") or 0) >= 0.85 or hit["pmid"] == HAND_CHECKED.get(key)):
        return hit["pmid"]
    REFS[key] = {"first": first, "title": title, "year": str(year), **({"doi": doi} if doi else {})}
    return None


def PL(title, first, year, pmid=None, doi=None):
    """Links for a trial citation: 'doi:..., PubMed' (whichever are known). Returns '' if neither."""
    p = _lookup(title, first, year, pmid, doi)
    out = []
    if doi:
        out.append(a(f"https://doi.org/{doi}", f"doi:{doi}"))
    if p:
        out.append(a(f"https://pubmed.ncbi.nlm.nih.gov/{p}/", "PubMed"))
    return ", ".join(out)


def GR(label, title, first, year, pmid=None, doi=None):
    """One supporting paper for a guideline recommendation, linked to PubMed where the PMID is known."""
    p = _lookup(title, first, year, pmid, doi)
    if p:
        return f'<a href="https://pubmed.ncbi.nlm.nih.gov/{p}/" title="{esc(title)}">{label}</a>'
    if doi:
        return f'<a href="https://doi.org/{esc(doi)}" title="{esc(title)}">{label}</a>'
    return label


def refs(*items):
    """The cyan 'Supporting papers' line placed inside a guideline recommendation."""
    return '<div class="gl-refs">Supporting papers: ' + "; ".join(items) + "</div>"


def dump_refs():
    f = os.path.join(ROOT, "data", "refs_rectum.json")
    with open(f, "w", encoding="utf-8") as fh:
        json.dump(REFS, fh, indent=1, ensure_ascii=False)
    print("refs still without a PubMed ID:", len(REFS))
