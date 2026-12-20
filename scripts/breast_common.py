"""Shared registry for the breast chapter generators (December 2026).

Each scripts/gen_breast_<topic>.py module calls add(page, summary, *sections) and may use GR() for
guideline supporting papers. scripts/gen_breast.py imports every module and writes one update file per page.
"""
import json
import os

from neoro_lib import ROOT, a, esc

D = "2026-12-20"
REG = {}        # page path -> {"summary": [..], "sections": [..]}
REFS = {}       # key -> reference needing a PubMed ID
_PMIDS_FILE = os.path.join(ROOT, "data", "pmids_breast.json")
try:
    _PM = json.load(open(_PMIDS_FILE, encoding="utf-8"))
except FileNotFoundError:
    _PM = {}


def add(page, summary, *sections):
    """Queue sections for updates/<page>.html. page is the path without .html, e.g. 'Breast/DCIS'."""
    r = REG.setdefault(page, {"summary": [], "sections": []})
    if summary and summary not in r["summary"]:
        r["summary"].append(summary)
    r["sections"].extend(sections)


def GR(label, title, first, year, pmid=None, doi=None):
    """One supporting paper for a guideline recommendation, linked to PubMed where the PMID is known.

    label: text shown, e.g. 'Brunt 2020, Lancet (FAST-Forward)'. title: the paper's title (used to find the PMID).
    If no PMID is given, data/pmids_breast.json (filled by GitHub Actions) is used when its title match is 0.85 or more;
    otherwise the DOI is linked; otherwise plain text.
    """
    key = f"{first}_{year}_{title[:40]}"
    if not pmid:
        hit = _PM.get(key)
        if hit and hit.get("pmid") and (hit.get("score") or 0) >= 0.85:
            pmid = hit["pmid"]
        else:
            REFS[key] = {"first": first, "title": title, "year": str(year), **({"doi": doi} if doi else {})}
    if pmid:
        return f'<a href="https://pubmed.ncbi.nlm.nih.gov/{pmid}/" title="{esc(title)}">{label}</a>'
    if doi:
        return f'<a href="https://doi.org/{esc(doi)}" title="{esc(title)}">{label}</a>'
    return label


def refs(*items):
    """The cyan 'Supporting papers' line placed inside a guideline recommendation."""
    return '<div class="gl-refs">Supporting papers: ' + "; ".join(items) + "</div>"
