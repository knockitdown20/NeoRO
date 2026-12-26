"""Shared helpers for the general head and neck generators (December 2026).

Modules scripts/hn_general_<topic>.py define BOXES, NAMES, UNREADABLE, NO_RESULTS and ERRORS; scripts/gen_hn_general.py
merges them. CIT() writes a whole citation from the PubMed record of a PMID, so that citations are never typed by hand.
The records come from .github/workflows/hn_general_pubmed.yml; the citation data of those used is kept in
data/hn_general_records.json (without abstracts).
"""
import json
import os

from neoro_lib import ROOT, a, esc

D = "2026-12-26"
_KEPT = os.path.join(ROOT, "data", "hn_general_records.json")
_FULL = os.environ.get("HN_DB", "/home/claude/work/db/records.json")
REC = json.load(open(_KEPT, encoding="utf-8")) if os.path.exists(_KEPT) else {}
if os.path.exists(_FULL):
    REC.update(json.load(open(_FULL, encoding="utf-8")))
USED = {}


def _t(s):
    return esc(s.replace("\u2013", "-").replace("\u2014", "-").replace("\u2010", "-").replace("\u2011", "-"))


def _rec(pmid):
    pmid = str(pmid)
    if pmid not in REC:
        raise SystemExit(f"PMID {pmid} is not in the PubMed records: fetch it first")
    USED[pmid] = {k: v for k, v in REC[pmid].items() if k not in ("abstract", "types", "nct", "month")}
    return REC[pmid]


def CIT(pmid):
    """Authors. Title. Journal year;volume(issue):pages. doi, PubMed."""
    x = _rec(pmid)
    au = ", ".join(x["authors"][:3]) + (", et al" if x["n_authors"] > 3 else "")
    ref = f"{x['journal']} {x['year']}" + (f";{x['vol']}" + (f"({x['issue']})" if x["issue"] else "") if x["vol"] else "") \
        + (f":{x['pages']}" if x["pages"] and x["vol"] else "")
    links = ([a(f"https://doi.org/{x['doi']}", f"doi:{esc(x['doi'])}")] if x["doi"] else []) + [a(f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/", "PubMed")]
    return f"{_t(au)}. {_t(x['title'].rstrip('.'))}. {_t(ref)}. " + ", ".join(links) + "."


def _surname(x):
    """First author's surname; keeps compound names ('van Zandwijk') whole."""
    return x['authors'][0].rsplit(' ', 1)[0] if x['authors'] else ''


def ABSTRACT(pmid):
    """'Read at' link for a PubMed abstract."""
    x = _rec(pmid)
    return (f"PubMed abstract ({_surname(x)} {x['year']})", f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/")


def FULL(pmid):
    """'Read at' link for a PMC full text."""
    x = _rec(pmid)
    if not x["pmc"]:
        raise SystemExit(f"PMID {pmid} has no PMC full text")
    return (f"PMC full text ({_surname(x)} {x['year']})", f"https://pmc.ncbi.nlm.nih.gov/articles/{x['pmc']}/")


def GR(label, pmid):
    """One supporting paper for a guideline recommendation."""
    x = _rec(pmid)
    return f'<a href="https://pubmed.ncbi.nlm.nih.gov/{pmid}/" title="{_t(x["title"])}">{label}</a>'


def refs(*items):
    """The cyan 'Supporting papers' line placed inside a guideline recommendation."""
    return '<div class="gl-refs">Supporting papers: ' + "; ".join(items) + "</div>"


def dump_records():
    with open(_KEPT, "w", encoding="utf-8") as fh:
        json.dump(dict(sorted(USED.items())), fh, indent=0, ensure_ascii=False)
    print("citations used:", len(USED))


# Common grey tags
META = "Meta-analysis"
IPD = "Individual patient data"
ABS = "Abstract only"
CONG = "Congress report only"
RP2 = "Randomised phase II"
SA2 = "Single-arm phase II"
RETRO = "Retrospective series"
EARLY = "Stopped early"
