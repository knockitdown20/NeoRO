#!/usr/bin/env python3
"""Search PubMed for the head and neck update and save the records with their abstracts (runs on GitHub Actions).

Usage: python3 scripts/hn_general_pubmed.py data/hn_general_queries.json out/
queries: {"searches": {name: PubMed term}, "pmids": [...], "pmc": [PMC ids for open-access full text], "dois": [...]}
Writes out/records.json (pmid -> citation and abstract), out/hits.json (name -> pmids) and out/pmc/<id>.txt.
The result is stored as an unattached git blob (its id is in the run's notice), not committed, because abstracts
belong to their publishers.
"""
import json, os, re, sys, time, urllib.parse, urllib.request
import xml.etree.ElementTree as ET

BASE = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"


def get(endpoint, **p):
    p.update(tool="NeoRO")
    data = urllib.parse.urlencode(p).encode()
    for i in range(6):
        try:
            with urllib.request.urlopen(BASE + endpoint, data=data, timeout=90) as r:
                time.sleep(0.4)
                return r.read()
        except Exception as e:
            print("retry", endpoint, e, flush=True)
            time.sleep(4 * (i + 1))
    return b""


def search(term, retmax=3000):
    raw = get("esearch.fcgi", db="pubmed", term=term, retmax=retmax, retmode="json", sort="pub_date")
    try:
        r = json.loads(raw)["esearchresult"]
        return r.get("idlist", []), int(r.get("count", 0))
    except Exception as e:
        print("bad search", term[:80], e)
        return [], 0


def text(el):
    return re.sub(r"\s+", " ", "".join(el.itertext())).strip() if el is not None else ""


def records(ids):
    out = {}
    for i in range(0, len(ids), 150):
        raw = get("efetch.fcgi", db="pubmed", id=",".join(ids[i:i + 150]), retmode="xml")
        try:
            root = ET.fromstring(raw)
        except ET.ParseError as e:
            print("parse", e); continue
        for a in root.iter("PubmedArticle"):
            m = a.find("MedlineCitation"); art = m.find("Article"); j = art.find("Journal")
            pmid = m.findtext("PMID")
            aid = {x.get("IdType"): x.text for x in a.findall("PubmedData/ArticleIdList/ArticleId")}
            ab = "\n".join((f"{t.get('Label')}: " if t.get("Label") else "") + text(t) for t in art.findall("Abstract/AbstractText"))
            au = [f"{x.findtext('LastName') or x.findtext('CollectiveName') or ''} {x.findtext('Initials') or ''}".strip() for x in art.findall("AuthorList/Author")]
            out[pmid] = {"title": text(art.find("ArticleTitle")), "journal": j.findtext("ISOAbbreviation") or "",
                         "year": j.findtext("JournalIssue/PubDate/Year") or (j.findtext("JournalIssue/PubDate/MedlineDate") or "")[:4],
                         "month": j.findtext("JournalIssue/PubDate/Month") or "",
                         "vol": j.findtext("JournalIssue/Volume") or "", "issue": j.findtext("JournalIssue/Issue") or "",
                         "pages": art.findtext("Pagination/MedlinePgn") or art.findtext("ELocationID") or "",
                         "doi": aid.get("doi") or "", "pmc": aid.get("pmc") or "", "authors": au[:6], "n_authors": len(au),
                         "types": [text(t) for t in art.findall("PublicationTypeList/PublicationType")],
                         "nct": sorted({x.text for x in art.iter("AccessionNumber") if x.text}), "abstract": ab}
        print("fetched", len(out), flush=True)
    return out


def pmc(ids, d):
    os.makedirs(d, exist_ok=True)
    for i in ids:
        raw = get("efetch.fcgi", db="pmc", id=i.replace("PMC", ""), retmode="xml")
        try:
            root = ET.fromstring(raw)
        except ET.ParseError as e:
            print("pmc parse", i, e); continue
        art = root.find(".//article")
        if art is None or art.find("body") is None:
            print("pmc no body", i); continue
        lines = []
        def walk(el):
            for c in el:
                if c.tag in ("p", "title", "label", "caption") and not c.findall(".//table"):
                    t = text(c)
                    if t: lines.append(t)
                elif c.tag == "tr":
                    lines.append(" | ".join(text(x) for x in c))
                elif c.tag in ("ref-list",):
                    continue
                else:
                    walk(c)
        for part in ("front/article-meta/title-group", "front/article-meta/abstract", "body", "floats-group", "back"):
            e = art.find(part)
            if e is not None: walk(e)
        open(os.path.join(d, i + ".txt"), "w").write("\n".join(lines))
        print("pmc", i, len(lines), flush=True)


q = json.load(open(sys.argv[1])); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
hits, ids = {}, list(map(str, q.get("pmids", [])))
for name, term in q.get("searches", {}).items():
    got, n = search(term)
    hits[name] = got; ids += got
    print(name, n, len(got), flush=True)
for d in q.get("dois", []):
    got, n = search(f'"{d}"[aid]', 3)
    hits["doi:" + d] = got; ids += got
ids = list(dict.fromkeys(ids))
json.dump(hits, open(os.path.join(out, "hits.json"), "w"))
json.dump(records(ids), open(os.path.join(out, "records.json"), "w"), ensure_ascii=False)
pmc(q.get("pmc", []), os.path.join(out, "pmc"))
