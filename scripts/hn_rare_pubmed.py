#!/usr/bin/env python3
"""PubMed search and abstract download for the head and neck rare-site updates (runs on GitHub Actions).

Input (environment variable REQ): JSON {"queries": ["PubMed term", ...], "pmids": ["123", ...], "retmax": 30}.
Output: pubmed_out.json with one record per article (title, abstract, authors, journal, volume, pages, DOI, types).
"""
import json
import os
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

BASE = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"


def get(endpoint, **p):
    p["tool"] = "NeoRO"
    data = urllib.parse.urlencode(p).encode()
    for i in range(6):
        try:
            with urllib.request.urlopen(BASE + endpoint, data=data, timeout=60) as r:
                time.sleep(0.5)
                return r.read()
        except Exception as e:  # rate limit or a dropped connection
            print("retry", endpoint, e, flush=True)
            time.sleep(4 * (i + 1))
    return b""


def text(el):
    return "".join(el.itertext()).strip() if el is not None else ""


def main():
    req = json.loads(os.environ["REQ"])
    out = {"queries": {}, "articles": {}}
    ids = [str(x) for x in req.get("pmids", [])]
    for q in req.get("queries", []):
        d = json.loads(get("esearch.fcgi", db="pubmed", term=q, retmax=min(int(req.get("retmax", 30)), 200), sort="relevance", retmode="json") or b"{}")
        r = d.get("esearchresult", {})
        out["queries"][q] = {"count": r.get("count"), "ids": r.get("idlist", [])}
        ids += r.get("idlist", [])
        print(q, r.get("count"), flush=True)
    ids = list(dict.fromkeys(ids))
    for k in range(0, len(ids), 100):
        root = ET.fromstring(get("efetch.fcgi", db="pubmed", id=",".join(ids[k:k + 100]), retmode="xml"))
        for a in root.iter("PubmedArticle"):
            pmid = text(a.find("MedlineCitation/PMID"))
            art = a.find("MedlineCitation/Article")
            ab = []
            for t in art.findall("Abstract/AbstractText"):
                ab.append((t.get("Label") + ": " if t.get("Label") else "") + text(t))
            au = [" ".join(x for x in (text(x.find("LastName")), text(x.find("Initials"))) if x) or text(x.find("CollectiveName"))
                  for x in art.findall("AuthorList/Author")]
            idl = {i.get("IdType"): text(i) for i in a.findall("PubmedData/ArticleIdList/ArticleId")}
            out["articles"][pmid] = {
                "title": text(art.find("ArticleTitle")), "abstract": "\n".join(ab), "authors": au[:8] + (["et al"] if len(au) > 8 else []),
                "journal": text(art.find("Journal/ISOAbbreviation")),
                "year": text(art.find("Journal/JournalIssue/PubDate/Year")) or text(art.find("Journal/JournalIssue/PubDate/MedlineDate")),
                "vol": text(art.find("Journal/JournalIssue/Volume")), "issue": text(art.find("Journal/JournalIssue/Issue")),
                "pages": text(art.find("Pagination/MedlinePgn")), "doi": idl.get("doi", ""), "pmc": idl.get("pmc", ""),
                "types": [text(t) for t in art.findall("PublicationTypeList/PublicationType")],
                "notes": [c.get("RefType") + ": " + text(c.find("RefSource")) for c in a.findall("MedlineCitation/CommentsCorrectionsList/CommentsCorrections")
                          if c.get("RefType") in ("ErratumIn", "RetractionIn", "ExpressionOfConcernIn", "UpdateIn")],
            }
    json.dump(out, open("pubmed_out.json", "w"), ensure_ascii=False, indent=1)
    print(len(out["articles"]), "articles")


if __name__ == "__main__":
    main()
