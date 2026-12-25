import json, re, time, urllib.parse, urllib.request
import xml.etree.ElementTree as ET
ids = json.load(open("audit/ids.json")); out = {}
for i in range(0, len(ids), 80):
    u = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?" + urllib.parse.urlencode({"db": "pubmed", "id": ",".join(ids[i:i+80]), "retmode": "xml", "tool": "NeoRO"})
    for n in range(4):
        try:
            x = urllib.request.urlopen(u, timeout=60).read(); break
        except Exception as e:
            print(e); time.sleep(5)
    for art in ET.fromstring(x).iter("PubmedArticle"):
        p = art.findtext("MedlineCitation/PMID")
        t = lambda path: " ".join("".join(e.itertext()) for e in art.findall(path))
        j = "MedlineCitation/Article/"
        out[p] = {"title": t(j + "ArticleTitle"), "abstract": t(j + "Abstract/AbstractText"), "journal": t(j + "Journal/ISOAbbreviation"),
                  "year": t(j + "Journal/JournalIssue/PubDate/Year"), "vol": t(j + "Journal/JournalIssue/Volume"), "issue": t(j + "Journal/JournalIssue/Issue"),
                  "pages": t(j + "Pagination/MedlinePgn"), "first": art.findtext(j + "AuthorList/Author/LastName") or "",
                  "doi": " ".join(e.text or "" for e in art.findall("PubmedData/ArticleIdList/ArticleId") if e.get("IdType") == "doi")}
    time.sleep(1)
json.dump(out, open("audit/abstracts.json", "w"), ensure_ascii=False, indent=1)
print(len(out))
