#!/usr/bin/env python3
"""Read PubMed records (and open-access full texts in PMC) for the nasopharynx update of NeoRO.

Runs on GitHub Actions, which can reach NCBI E-utilities. Input: data/hn_npc_queries.json with
"queries" (name -> PubMed search), "pmids" (list) and "fulltext" (list of PMC IDs). Output goes to the
folder given as second argument (kept as a short-lived workflow artifact, not committed): records.json
and one text file per PMC article.
"""
import json, os, re, sys, time, urllib.parse, urllib.request
import xml.etree.ElementTree as ET

BASE = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"


def get(endpoint, **p):
    p["tool"] = "NeoRO"
    data = urllib.parse.urlencode(p).encode()
    for k in range(6):
        try:
            with urllib.request.urlopen(BASE + endpoint, data=data, timeout=120) as r:
                b = r.read()
            time.sleep(0.4)
            return b
        except Exception as e:
            print("retry", endpoint, e, flush=True)
            time.sleep(4 * (k + 1))
    return b""


def txt(el):
    return re.sub(r"\s+", " ", "".join(el.itertext())).strip() if el is not None else ""


def records(ids):
    out = {}
    for i in range(0, len(ids), 150):
        b = get("efetch.fcgi", db="pubmed", id=",".join(ids[i:i + 150]), retmode="xml")
        if not b:
            continue
        for art in ET.fromstring(b).iter("PubmedArticle"):
            c = art.find("MedlineCitation")
            pid = c.findtext("PMID")
            A = c.find("Article")
            J = A.find("Journal")
            ji = J.find("JournalIssue")
            ab = "\n".join((x.get("Label") + ": " if x.get("Label") else "") + txt(x) for x in A.findall("Abstract/AbstractText"))
            au = [" ".join(filter(None, (x.findtext("LastName"), x.findtext("Initials")))) or (x.findtext("CollectiveName") or "") for x in A.findall("AuthorList/Author")]
            aid = {x.get("IdType"): x.text for x in art.findall("PubmedData/ArticleIdList/ArticleId")}
            out[pid] = {
                "title": txt(A.find("ArticleTitle")), "authors": au[:8], "n_authors": len(au),
                "journal": J.findtext("ISOAbbreviation") or J.findtext("Title"),
                "year": ji.findtext("PubDate/Year") or (ji.findtext("PubDate/MedlineDate") or "")[:4],
                "month": ji.findtext("PubDate/Month") or "", "vol": ji.findtext("Volume") or "", "issue": ji.findtext("Issue") or "",
                "pages": A.findtext("Pagination/MedlinePgn") or "", "doi": aid.get("doi", ""), "pmc": aid.get("pmc", ""),
                "types": [x.text for x in A.findall("PublicationTypeList/PublicationType")],
                "nct": sorted(set(re.findall(r"NCT\d{8}|ChiCTR[-\w]+|ISRCTN\d+", ab + " ".join(x.text or "" for x in A.iter("AccessionNumber"))))),
                "corrections": [(x.get("RefType"), txt(x.find("RefSource"))) for x in c.findall("CommentsCorrectionsList/CommentsCorrections") if x.get("RefType") in ("ErratumIn", "RetractionIn", "ExpressionOfConcernIn", "UpdateIn")],
                "abstract": ab}
    return out


def fulltext(pmc, folder):
    b = get("efetch.fcgi", db="pmc", id=pmc.replace("PMC", ""), retmode="xml")
    if not b:
        return False
    try:
        root = ET.fromstring(b)
    except ET.ParseError:
        return False
    body = root.find(".//body")
    if body is None:
        return False
    lines = [txt(root.find(".//article-title")), "\n".join(txt(x) for x in root.iter("abstract"))]

    def walk(e):
        for x in e:
            if x.tag == "title":
                lines.append("\n## " + txt(x))
            elif x.tag in ("p", "list"):
                lines.append(txt(x))
            elif x.tag in ("table-wrap",):
                lines.append("[TABLE] " + txt(x.find("label")) + " " + txt(x.find("caption")))
                for tr in x.iter("tr"):
                    lines.append(" | ".join(txt(c) for c in tr))
                lines.append(txt(x.find("table-wrap-foot")))
            elif x.tag == "fig":
                lines.append("[FIG] " + txt(x))
            else:
                walk(x)
    walk(body)
    fl = root.find(".//floats-group")
    if fl is not None:
        walk(fl)
    open(os.path.join(folder, pmc + ".txt"), "w", encoding="utf-8").write("\n".join(lines))
    return True


def main():
    q = json.load(open(sys.argv[1]))
    out = sys.argv[2]
    os.makedirs(out, exist_ok=True)
    hits, ids = {}, list(q.get("pmids", []))
    for name, term in q.get("queries", {}).items():
        d = json.loads(get("esearch.fcgi", db="pubmed", term=term, retmax=2000, retmode="json") or "{}")
        got = d.get("esearchresult", {}).get("idlist", [])
        print(name, d.get("esearchresult", {}).get("count"), flush=True)
        hits[name] = got
        ids += got
    ids = list(dict.fromkeys(ids))
    rec = records(ids)
    for n, got in hits.items():
        for i in got:
            if i in rec:
                rec[i].setdefault("queries", []).append(n)
    json.dump(rec, open(os.path.join(out, "records.json"), "w"), ensure_ascii=False, indent=0)
    miss = [p for p in q.get("fulltext", []) if not fulltext(p, out)]
    print("records", len(rec), "full texts missing:", miss)


if __name__ == "__main__":
    main()
