"""Shared helpers for the Toxicity section updates (December 2026): second malignancies, CNS and
spinal cord, GI (liver, small bowel, rectum).

Modules scripts/tox_<topic>.py define their boxes; scripts/gen_toxicity.py writes the update files
(Toxicity/Brain and Toxicity/Brainstem stay with gen_cns_benign.py, which adds the boxes from tox_cns.py).
PL() links a citation and GR() a guideline supporting paper. Where no PubMed ID was seen on a page read,
the reference is queued in data/refs_toxicity.json; GitHub Actions (pmids_toxicity.yml) looks it up and
writes data/pmids_toxicity.json, which is used when the title match is 0.85 or more.
"""
import json
import os

from neoro_lib import ROOT, a, esc

D = "2026-12-24"
REFS = {}
# Matches below 0.85 that were checked by hand (journal, year and subject agree with the source read).
HAND_CHECKED = {
    'Zheng_2023_Hippocampal-avoidance cranial irradiatio': '37936606',
    'Franklin_2017_Optimisation of chemotherapy and radioth': '28901021',
    'Pan_2016_Partial breast irradiation versus whole ': '27713125',
    'Zamboglou_2024_Second primary cancer after radiotherapy': '39196366',
    'Rades_2016_Radiotherapy with 4 Gy x 5 versus 3 Gy x': '26729431',
    'Chow_2014_Single versus multiple fractions of repe': '24369114',
}
_PMIDS_FILE = os.path.join(ROOT, "data", "pmids_toxicity.json")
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
    """Links for a citation: 'doi:..., PubMed' (whichever are known). Returns '' if neither."""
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
    f = os.path.join(ROOT, "data", "refs_toxicity.json")
    with open(f, "w", encoding="utf-8") as fh:
        json.dump(REFS, fh, indent=1, ensure_ascii=False)
    print("refs still without a PubMed ID:", len(REFS))
