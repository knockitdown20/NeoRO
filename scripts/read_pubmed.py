#!/usr/bin/env python3
"""Read PubMed records, open-access full texts and trial registrations through the official APIs.

Runs on GitHub Actions (.github/workflows/read_pubmed.yml, started by hand or with `gh api`); the result is
stored as an unattached git blob (its id is in the run's notice), nothing is committed. Request (JSON in the REQUEST environment variable):
  {"search": ["PubMed query", ...], "n": 15,          titles and abstracts of the best matches
   "pmid": ["12345678", ...],                         titles and abstracts
   "pmc": ["PMC1234567", ...],                        open-access full text (E-utilities, db=pmc)
   "nct": ["NCT01234567", ...]}                       ClinicalTrials.gov registration, status and posted results
"""
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

EU = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"


def get(url, data=None):
    err = None
    for k in range(5):
        try:
            req = urllib.request.Request(url, data=data, headers={"User-Agent": "NeoRO (https://github.com/knockitdown20/NeoRO)"})
            with urllib.request.urlopen(req, timeout=60) as r:
                time.sleep(0.4)
                return r.read()
        except Exception as e:  # noqa: BLE001
            err = e
            time.sleep(2 * (k + 1))
    print("failed", url[:150], err)
    return b""


def eu(ep, **p):
    p["tool"] = "NeoRO"
    return get(EU + ep, urllib.parse.urlencode(p).encode())


def txt(e):
    return re.sub(r"\s+", " ", "".join(e.itertext())).strip() if e is not None else ""


def records(ids):
    out = {}
    ids = list(dict.fromkeys(ids))
    for i in range(0, len(ids), 100):
        raw = eu("efetch.fcgi", db="pubmed", id=",".join(ids[i:i + 100]), retmode="xml")
        if not raw:
            continue
        for a in ET.fromstring(raw).iter("PubmedArticle"):
            c, art = a.find("MedlineCitation"), a.find("MedlineCitation/Article")
            j = art.find("Journal")
            au = [txt(x.find("LastName")) + " " + txt(x.find("Initials")) if x.find("LastName") is not None else txt(x.find("CollectiveName"))
                  for x in art.findall("AuthorList/Author")]
            aids = {x.get("IdType"): x.text for x in a.findall("PubmedData/ArticleIdList/ArticleId")}
            out[txt(c.find("PMID"))] = {
                "title": txt(art.find("ArticleTitle")), "authors": au[:4] + (["et al"] if len(au) > 4 else []),
                "journal": txt(j.find("ISOAbbreviation")) or txt(j.find("Title")),
                "year": txt(j.find("JournalIssue/PubDate/Year")) or txt(j.find("JournalIssue/PubDate/MedlineDate")),
                "vol": txt(j.find("JournalIssue/Volume")), "issue": txt(j.find("JournalIssue/Issue")),
                "pages": txt(art.find("Pagination/MedlinePgn")) or txt(art.find("ELocationID")),
                "doi": aids.get("doi", ""), "pmc": aids.get("pmc", ""),
                "types": [txt(x) for x in art.findall("PublicationTypeList/PublicationType")],
                "notes": [x.get("RefType") + ": " + txt(x) for x in c.findall("CommentsCorrectionsList/CommentsCorrections")
                          if x.get("RefType") in ("ErratumIn", "RetractionIn", "ExpressionOfConcernIn", "UpdateIn")],
                "abstract": " ".join(((x.get("Label") + ": ") if x.get("Label") else "") + txt(x) for x in art.findall("Abstract/AbstractText")),
            }
    return out


def fulltext(pmc):
    raw = eu("efetch.fcgi", db="pmc", id=pmc.replace("PMC", ""), retmode="xml")
    if not raw:
        return ""
    root = ET.fromstring(raw)
    out = []

    def walk(e):
        if e.tag in ("ref-list", "front", "journal-meta"):
            return
        if e.tag in ("title", "p", "caption", "label"):
            out.append(txt(e))
            return
        if e.tag == "tr":
            out.append(" | ".join(txt(x) for x in e))
            return
        for x in e:
            walk(x)
    for part in ("body", "back", "floats-group"):
        for e in root.iter(part):
            walk(e)
    return "\n".join(x for x in out if x)


def main():
    r = json.loads(os.environ["REQUEST"])
    out = {"search": {}, "records": {}, "pmc": {}, "nct": {}}
    ids = list(r.get("pmid", []))
    for q in r.get("search", []):
        d = eu("esearch.fcgi", db="pubmed", term=q, retmax=r.get("n", 15), sort=r.get("sort", "relevance"), retmode="json")
        res = json.loads(d or b"{}").get("esearchresult", {})
        out["search"][q] = {"count": res.get("count"), "ids": res.get("idlist", [])}
        ids += res.get("idlist", [])
    if ids:
        out["records"] = records(ids)
    for p in r.get("pmc", []):
        out["pmc"][p] = fulltext(p)
    for n in r.get("nct", []):
        out["nct"][n] = json.loads(get(f"https://clinicaltrials.gov/api/v2/studies/{urllib.parse.quote(n)}") or b"{}")
    with open(sys.argv[1], "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    print({k: len(v) for k, v in out.items()})


if __name__ == "__main__":
    main()
