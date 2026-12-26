"""Shared helpers for the head and neck SITES generators (larynx, hypopharynx, oropharynx, oral cavity, unknown primary) (December 2026).

Modules scripts/hn_sites_<topic>.py define BOXES, NAMES, UNREADABLE, NO_RESULTS and ERRORS; scripts/gen_hn_sites.py merges them.
PL() links a trial citation and GR() a guideline supporting paper. Where no PubMed ID is given, the
reference is queued in data/refs_hn_sites.json; GitHub Actions (pmids_hn_sites.yml) looks it up and writes
data/pmids_hn_sites.json, which is used when the title match is 0.85 or more.
"""
import json
import os

from neoro_lib import ROOT, a, esc

D = "2026-12-26"
REFS = {}
# Looked up by pmids_hn_sites.yml and checked by hand (title, journal, year, first author and DOI agree). Kept here because
# the workflow rewrites its result file each time the list of references changes.
HAND_CHECKED = {
    "Jang_2025_Guidelines for the Treatment of Laryngea": "40199514",
}
_PMIDS_FILE = os.path.join(ROOT, "data", "pmids_hn_sites.json")
try:
    _PM = json.load(open(_PMIDS_FILE, encoding="utf-8"))
except FileNotFoundError:
    _PM = {}


def _lookup(title, first, year, pmid, doi):
    key = f"{first}_{year}_{title[:40]}"
    if pmid:
        return str(pmid)
    if key in HAND_CHECKED:
        return HAND_CHECKED[key]
    hit = _PM.get(key)
    if hit and hit.get("pmid") and (hit.get("score") or 0) >= 0.85:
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


def sp(x):
    """A space before a link list, or nothing when PL() found no link."""
    return " " + x if x else ""


def refs(*items):
    """The cyan 'Supporting papers' line placed inside a guideline recommendation."""
    return '<div class="gl-refs">Supporting papers: ' + "; ".join(items) + "</div>"


def dump_refs():
    f = os.path.join(ROOT, "data", "refs_hn_sites.json")
    with open(f, "w", encoding="utf-8") as fh:
        json.dump(REFS, fh, indent=1, ensure_ascii=False)
    print("refs still without a PubMed ID:", len(REFS))


# Common grey tags
META = "Meta-analysis"
ABS = "Abstract only"
CONG = "Congress report only"
RP2 = "Randomised phase II"
SA2 = "Single-arm phase II"
RETRO = "Retrospective series"
REG = "Registry analysis"


def hn(page, label):
    """Link to a page of the head and neck section: hn("Post-op", "label") -> Head_%26_Neck/Post-op."""
    return a("/wiki/Radiation_Oncology/Head_%26_Neck" + (f"/{page}" if page else ""), label)
