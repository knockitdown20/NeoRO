#!/usr/bin/env python3
"""Look up PubMed IDs for the guideline references in data/refs_needed.json.

Runs on GitHub Actions (the runner can reach NCBI E-utilities). Writes
data/pmids.json with each match's PubMed title so every link can be checked.
"""
import difflib, json, re, sys, time, urllib.parse, urllib.request

BASE = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"
TOOL = "NeoRO"

def get(endpoint, **params):
    params.update(tool=TOOL, retmode="json")
    url = BASE + endpoint + "?" + urllib.parse.urlencode(params)
    for attempt in range(5):
        try:
            with urllib.request.urlopen(url, timeout=30) as r:
                time.sleep(0.4)
                return json.load(r)
        except Exception as e:
            print("retry", endpoint, e, flush=True)
            time.sleep(3 * (attempt + 1))
    return {}

def search(term):
    d = get("esearch.fcgi", db="pubmed", term=term, retmax=5)
    return d.get("esearchresult", {}).get("idlist", [])

def summary(ids):
    if not ids:
        return {}
    d = get("esummary.fcgi", db="pubmed", id=",".join(ids))
    res = d.get("result", {})
    return {i: res[i] for i in ids if i in res}

def norm(s):
    return re.sub(r"[^a-z0-9 ]", " ", (s or "").lower()).split()

def sim(a, b):
    return difflib.SequenceMatcher(None, " ".join(norm(a)), " ".join(norm(b))).ratio()

def main():
    refs = json.load(open(sys.argv[1]))
    out = {}
    for key, r in refs.items():
        ids, how = [], ""
        if r.get("term"):
            ids, how = search(r["term"]), "term"
        if not ids and r.get("doi"):
            ids, how = search(f'{r["doi"]}[aid]'), "doi"
        title = r.get("title", "")
        if not ids and title and len(title) > 15:
            clean = re.sub(r'["\[\]()]', " ", title)
            ids, how = search(f'"{clean}"[ti]'), "title"
        if not ids and r.get("first"):
            words = [w for w in norm(title) if len(w) > 4][:5]
            term = f'{r["first"]}[1au]' + (f' AND {r["year"]}[dp]' if r.get("year") else "")
            term += "".join(f" AND {w}[tiab]" for w in words)
            ids, how = search(term), "author+words"
        sums = summary(ids)
        best = None
        for pmid, s in sums.items():
            score = sim(title, s.get("title", "")) if title and title != "RALU" and not key.startswith("G_") else 1.0
            if best is None or score > best[1]:
                best = (pmid, score, s)
        if best:
            pmid, score, s = best
            out[key] = {"pmid": pmid, "how": how, "score": round(score, 3),
                        "pubmed_title": s.get("title", ""), "source": s.get("source", ""),
                        "pubdate": s.get("pubdate", ""),
                        "volume": s.get("volume", ""), "issue": s.get("issue", ""), "pages": s.get("pages", ""),
                        "doi": next((i.get("value", "") for i in s.get("articleids", []) if i.get("idtype") == "doi"), ""), "first_author": (s.get("authors") or [{}])[0].get("name", ""),
                        "n_hits": len(ids)}
        else:
            out[key] = {"pmid": None, "how": how}
        print(key, out[key].get("pmid"), out[key].get("score"), flush=True)
    json.dump(out, open(sys.argv[2], "w"), indent=1, ensure_ascii=False)

if __name__ == "__main__":
    main()
