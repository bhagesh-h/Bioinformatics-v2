#!/usr/bin/env python3
"""Turn papers/seed.psv (titles) into papers/catalogue.tsv (verified records).

A title is looked up in Europe PMC, then in Crossref. A hit is accepted only
when the title is nearly the same, the first author's family name fits the key
and the year is within one year (print and online dates differ). Everything
else is written with status "unresolved" so that a person looks at it.

    python3 tools/resolve_papers.py            # only rows not resolved yet
    python3 tools/resolve_papers.py --all      # everything again
"""
import argparse, csv, difflib, json, pathlib, re, time, unicodedata, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor

ROOT = pathlib.Path(__file__).resolve().parent.parent
SEED, OUT = ROOT / "papers/seed.psv", ROOT / "papers/catalogue.tsv"
FIELDS = "key modules role title authors first_author year journal volume pages doi pmid pmcid match note".split()
AGENT = {"User-Agent": "paper-catalogue/1.0 (python-urllib)"}


def get(url, tries=4):
    for i in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=AGENT), timeout=40) as r:
                return json.load(r)
        except Exception as e:
            if getattr(e, "code", 0) == 404:
                return None
            time.sleep(2 * (i + 1))
    return None


def norm(s):
    s = re.sub(r"<[^>]+>", "", s or "")
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", " ", s).strip()


def same_title(a, b):
    a, b = norm(a), norm(b)
    r = difflib.SequenceMatcher(None, a, b).ratio()
    short, long_ = sorted((a, b), key=len)
    return 0.97 if len(short) > 30 and long_.startswith(short) and r < 0.97 else r


def author_ok(key, family):
    k = norm(re.sub(r"\d.*$", "", key)).replace(" ", "")
    f = norm(family).replace(" ", "")
    return bool(f) and (k.startswith(f[:5]) or f.startswith(k[:5]) or k in f or f in k)


def from_epmc(row):
    title = re.sub(r'["():]', " ", row["title"])
    out = []
    for q in (f'TITLE:"{title}"', f"TITLE:({title})"):
        d = get("https://www.ebi.ac.uk/europepmc/webservices/rest/search?format=json&resultType=core&pageSize=10&query="
                + urllib.parse.quote(q))
        for r in (d or {}).get("resultList", {}).get("result", []):
            fam = (r.get("authorList", {}).get("author") or [{}])[0]
            j = r.get("journalInfo", {})
            out.append(dict(title=re.sub(r"<[^>]+>", "", r.get("title", "")).rstrip("."), authors=r.get("authorString", ""),
                            first_author=fam.get("lastName") or fam.get("collectiveName") or r.get("authorString", "").split(" ")[0],
                            year=r.get("pubYear", ""), journal=j.get("journal", {}).get("title", "") or r.get("bookOrReportDetails", {}).get("publisher", ""),
                            volume=j.get("volume", ""), pages=r.get("pageInfo", ""), doi=r.get("doi", ""), pmid=r.get("pmid", ""),
                            pmcid=r.get("pmcid", ""), preprint=r.get("source") == "PPR"))
        if out:
            break
    return out


def from_crossref(row):
    d = get("https://api.crossref.org/works?rows=6&query.bibliographic=" + urllib.parse.quote(row["title"] + " " + re.sub(r"\d.*", "", row["key"])))
    out = []
    for r in (d or {}).get("message", {}).get("items", []):
        a = r.get("author") or [{}]
        out.append(dict(title=" ".join(r.get("title") or [""]), authors=", ".join(f"{x.get('family', x.get('name', ''))} {x.get('given', '')[:1]}".strip() for x in a),
                        first_author=a[0].get("family") or a[0].get("name", ""), year=str((r.get("issued", {}).get("date-parts") or [[""]])[0][0] or ""),
                        journal=" ".join(r.get("container-title") or []), volume=r.get("volume", ""), pages=r.get("page", ""),
                        doi=r.get("DOI", ""), pmid="", pmcid="", preprint=r.get("type") == "posted-content"))
    return out


def by_doi(row, doi):
    """For the few papers that a title search cannot find (papers/doi_overrides.tsv)."""
    d = get("https://www.ebi.ac.uk/europepmc/webservices/rest/search?format=json&resultType=core&query=" + urllib.parse.quote(f'DOI:"{doi}"'))
    for r in (d or {}).get("resultList", {}).get("result", []):
        if r.get("doi", "").lower() == doi.lower():
            j = r.get("journalInfo", {})
            return dict(title=r["title"].rstrip("."), authors=r.get("authorString", ""), first_author=r.get("authorString", "").split(",")[0],
                        year=r.get("pubYear", ""), journal=j.get("journal", {}).get("title", "") or r.get("bookOrReportDetails", {}).get("publisher", ""),
                        volume=j.get("volume", ""), pages=r.get("pageInfo", ""), doi=doi, pmid=r.get("pmid", ""), pmcid=r.get("pmcid", ""))
    d = get("https://api.datacite.org/dois/" + urllib.parse.quote(doi))
    if d:
        r = d["data"]["attributes"]
        return dict(title=r["titles"][0]["title"], authors=", ".join(c["name"] for c in r["creators"]), first_author=r["creators"][0].get("familyName", ""),
                    year=str(r["publicationYear"]), journal=r["publisher"] if isinstance(r["publisher"], str) else r["publisher"]["name"], doi=doi)
    return None


OVERRIDE = {r["key"]: r["doi"] for r in csv.DictReader(open(ROOT / "papers/doi_overrides.tsv"), delimiter="\t")}


def resolve(row):
    if row["key"] in OVERRIDE:
        c = by_doi(row, OVERRIDE[row["key"]])
        if c:
            return {**{f: c.get(f, "") for f in FIELDS}, "key": row["key"], "modules": row["modules"], "role": row["role"], "match": "doi", "note": ""}
    best = None
    for name, source in (("epmc", from_epmc), ("crossref", from_crossref)):
        for c in source(row):
            t = same_title(row["title"], c["title"])
            a = author_ok(row["key"], c["first_author"])
            y = c["year"].isdigit() and abs(int(c["year"]) - int(row["year"])) <= 1
            score = t + 0.1 * a + 0.1 * y - 0.05 * c["preprint"]
            if t >= 0.9 and a and y and (best is None or score > best[0]):
                best = (score, c, name)
        if best and not best[1]["preprint"]:
            break
    if best:
        return {**{f: best[1].get(f, "") for f in FIELDS}, "key": row["key"], "modules": row["modules"], "role": row["role"], "match": best[2], "note": ""}
    return {**dict.fromkeys(FIELDS, ""), **row, "match": "unresolved"}


def main():
    p = argparse.ArgumentParser(); p.add_argument("--all", action="store_true"); a = p.parse_args()
    seed = [dict(zip(("key", "modules", "role", "year", "title"), l.rstrip("\n").split("|", 4))) for l in open(SEED) if l.strip() and l[0] != "#"]
    old = {r["key"]: r for r in csv.DictReader(open(OUT), delimiter="\t")} if OUT.exists() else {}
    todo = [r for r in seed if a.all or old.get(r["key"], {}).get("match", "unresolved") == "unresolved" or (r["key"] in OVERRIDE and old[r["key"]]["match"] != "doi")]
    with ThreadPoolExecutor(6) as ex:
        new = {r["key"]: r for r in ex.map(resolve, todo)}
    rows = []
    for s in seed:
        r = new.get(s["key"]) or old[s["key"]]
        r["modules"], r["role"] = s["modules"], s["role"]
        rows.append(r)
    with open(OUT, "w", newline="") as f:
        w = csv.DictWriter(f, FIELDS, delimiter="\t", extrasaction="ignore"); w.writeheader(); w.writerows(rows)
    bad = [r["key"] for r in rows if r["match"] == "unresolved"]
    print(f"{len(rows)} papers, {len(rows) - len(bad)} resolved, {sum(bool(r['pmcid']) for r in rows)} with a PMC id")
    print("unresolved:", *bad)


main()
