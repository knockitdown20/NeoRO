"""Reads PubMed records for the cervix chapter through NCBI E-utilities (runs on GitHub Actions)."""
import json, time, urllib.request, urllib.parse, xml.etree.ElementTree as ET
B = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"
def get(u, d):
    for i in range(5):
        try:
            r = urllib.request.Request(B + u, data=urllib.parse.urlencode(d).encode(), headers={"User-Agent": "NeoRO (https://github.com/knockitdown20/NeoRO)"})
            return urllib.request.urlopen(r, timeout=60).read()
        except Exception as e:
            print(e); time.sleep(3 * (i + 1))
    raise SystemExit("failed")
def txt(e): return " ".join("".join(e.itertext()).split()) if e is not None else ""
def recs(ids):
    out = []
    for i in range(0, len(ids), 100):
        root = ET.fromstring(get("efetch.fcgi", {"db": "pubmed", "id": ",".join(ids[i:i+100]), "retmode": "xml"})); time.sleep(0.5)
        for a in root.iter("PubmedArticle"):
            c = a.find("MedlineCitation"); art = c.find("Article"); j = art.find("Journal"); ji = j.find("JournalIssue")
            au = [f"{txt(x.find('LastName'))} {txt(x.find('Initials'))}".strip() or txt(x.find("CollectiveName")) for x in art.iter("Author")]
            au = [x for x in au if x]
            pd = ji.find("PubDate")
            ids_ = {x.get("IdType"): txt(x) for x in a.find("PubmedData").find("ArticleIdList")}
            out.append({"pmid": txt(c.find("PMID")), "title": txt(art.find("ArticleTitle")), "au": ", ".join(au[:3]) + (", et al." if len(au) > 3 else "."),
              "cite": f"{txt(j.find('ISOAbbreviation')).replace('.', '')} {txt(pd.find('Year')) or txt(pd.find('MedlineDate'))[:4]};{txt(ji.find('Volume'))}" + (f"({txt(ji.find('Issue'))})" if ji.find('Issue') is not None else "") + f":{txt(art.find('Pagination/MedlinePgn')) or txt(art.find('ELocationID'))}",
              "doi": ids_.get("doi", ""), "pmc": ids_.get("pmc", ""), "types": [txt(x) for x in art.iter("PublicationType")],
              "ab": " ".join((x.get("Label", "") + ": " if x.get("Label") else "") + txt(x) for x in art.iter("AbstractText"))})
    return out
q = json.load(open("reading/request.json"))
res = {}
for name, term in q.get("search", {}).items():
    r = json.loads(get("esearch.fcgi", {"db": "pubmed", "term": term, "retmax": 400, "retmode": "json", "sort": "pub_date"})); time.sleep(0.5)
    ids = r["esearchresult"]["idlist"]
    res[name] = {"term": term, "count": r["esearchresult"]["count"], "recs": recs(ids) if ids else []}
if q.get("ids"): res["ids"] = {"recs": recs([str(x) for x in q["ids"]])}
json.dump(res, open(f"reading/{q['out']}.json", "w"), ensure_ascii=False, indent=0)
