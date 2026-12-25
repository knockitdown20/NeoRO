"""Shared helpers for the cervix chapter generators (December 2026).

Modules scripts/cervix_<topic>.py define BOXES, NAMES and UNREADABLE; scripts/gen_cervix.py merges them.
PL() links a trial citation and GR() a guideline supporting paper. Where no PubMed ID is given, the
reference is listed in data/refs_cervix.json (same format as data/refs_needed.json) for a lookup on GitHub Actions.
Q(), M() and T() take citations and titles from data/cervix_records.json.
"""
import json
import os

from neoro_lib import ROOT, a, esc

D = "2026-12-25"
REFS = {}
# Matches below 0.85 that were checked by hand (key -> PubMed ID).
HAND_CHECKED = {}
_PMIDS_FILE = os.path.join(ROOT, "data", "pmids_cervix.json")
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


def sp(x):
    """A space before a link list, or nothing when PL() found no link."""
    return " " + x if x else ""


def refs(*items):
    """The cyan 'Supporting papers' line placed inside a guideline recommendation."""
    return '<div class="gl-refs">Supporting papers: ' + "; ".join(items) + "</div>"


def dump_refs():
    for p in sorted(PMIDS):
        if p not in TITLES:
            REFS["PMID_" + p] = {"title": "", "term": p + "[uid]"}
    if not REFS:
        print("every reference has a PubMed ID")
        return
    f = os.path.join(ROOT, "data", "refs_cervix.json")
    with open(f, "w", encoding="utf-8") as fh:
        json.dump(REFS, fh, indent=1, ensure_ascii=False)
    print("refs still without a PubMed ID:", len(REFS))


PMIDS = set()   # PubMed IDs used through T(); their exact titles come from PubMed through GitHub Actions
TITLES = {v["pmid"]: v.get("pubmed_title", "") for k, v in _PM.items() if k.startswith("PMID_") and v.get("pmid")}


def T(name, comparison, pmid, authors, title, cite, doi, items, tags=(), full=None, read=()):
    """One study with a PubMed record read this session. full: PMC id when the full text was read.

    The citation goes after the first item (design); the entry gets an 'Abstract only' tag unless full or read is given."""
    from neoro_lib import E
    pmid = str(pmid)
    PMIDS.add(pmid)
    hit = TITLES.get(pmid)
    if hit:
        title = hit.rstrip(".")
    src = [("abstract (PubMed)", f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/")]
    if full:
        src.insert(0, ("full text (PMC)", f"https://pmc.ncbi.nlm.nih.gov/articles/{full}/"))
    src = list(read) + src
    links = ([a(f"https://doi.org/{doi}", f"doi:{doi}")] if doi else []) + [a(f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/", "PubMed")]
    c = f"{authors} {title}. {cite}. " + ", ".join(links) + "."
    items = [items[0], c] + list(items[1:])
    tags = list(tags) + ([] if (full or read) else ["Abstract only"])
    return E(name, comparison, items, read=src, tags=tags)


# ---- entries whose citation comes from the PubMed record itself (data/cervix_records.json, read through NCBI E-utilities on GitHub Actions)
_RF = os.path.join(ROOT, "data", "cervix_records.json")
RECORDS = json.load(open(_RF, encoding="utf-8")) if os.path.exists(_RF) else {}
_DBF = os.environ.get("CERVIX_DB")          # optional: the full set of records read in the research session
if _DBF and os.path.exists(_DBF):
    RECORDS.update(json.load(open(_DBF, encoding="utf-8")))


for _p, _r in RECORDS.items():
    TITLES.setdefault(_p, _r["title"].rstrip(".").strip("[]"))


def _rec(pmid):
    pmid = str(pmid)
    r = RECORDS[pmid]
    PMIDS.add(pmid)
    return r


def _cite(pmid):
    r = _rec(pmid)
    t = r["title"].rstrip(".").strip("[]").replace("\u2011", "-").replace("\u2013", "-").replace("\u2014", "-")
    links = ([a(f"https://doi.org/{r['doi']}", f"doi:{r['doi']}")] if r["doi"] else []) + [a(f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/", "PubMed")]
    return f"{r['au']} {t}. {r['cite']}. " + ", ".join(links) + "."


def Q(pmid, name, comparison, items, tags=(), also=()):
    """One study, citation from its PubMed record; abstract read this session. also: PMIDs of further reports."""
    from neoro_lib import E
    its = [items[0], _cite(pmid)] + [("Also: " if i == 0 else "") + _cite(p) for i, p in enumerate(also)] + list(items[1:])
    read = [("abstract (PubMed)" if i == 0 else f"abstract {i + 1}", f"https://pubmed.ncbi.nlm.nih.gov/{p}/") for i, p in enumerate([pmid] + list(also))]
    return E(name, comparison, its, read=read, tags=list(tags) + ["Abstract only"])


def M(name, comparison, rows, intro=None, concl=None, tags=()):
    """Several studies in one entry. rows: (label, pmid, text or list of lines)."""
    from neoro_lib import E
    items, read = ([intro] if intro else []), []
    for label, pmid, txt in rows:
        items.append((f"<b>{label}</b>:", ([txt] if isinstance(txt, str) else list(txt)) + [_cite(pmid)]))
        read.append((label.split(" (")[0].split(",")[0], f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/"))
    if concl:
        items.append("Conclusion: " + concl)
    return E(name, comparison, items, read=read, tags=list(tags) + ["Abstract only"])


def dump_records():
    """Keep the citation data (no abstracts) of every record used, so the pages can be rebuilt."""
    keep = {p: {k: RECORDS[p][k] for k in ("title", "au", "cite", "doi", "pmc")} for p in sorted(PMIDS) if p in RECORDS}
    with open(_RF, "w", encoding="utf-8") as fh:
        json.dump(keep, fh, indent=1, ensure_ascii=False)
    print("records kept:", len(keep))
