#!/usr/bin/env python3
"""Plain text of every stored paper in papers/text/ and abstracts in papers/abstracts.tsv.

Used to check a sentence in a lesson against the paper it cites:
    grep -il "effective length" papers/text/*.txt
"""
import csv, json, os, pathlib, re, subprocess, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor
ROOT = pathlib.Path(__file__).resolve().parent.parent
STORE = pathlib.Path(os.environ.get("GOLDSTANDARD_PAPERS", "/home/bhagesh/Documents/sync_laptop/2026/ReadingList/Personal/GoldStandard"))
T = ROOT / "papers/text"; T.mkdir(exist_ok=True)
files = list(csv.DictReader(open(ROOT / "papers/files.tsv"), delimiter="\t"))
def text(r):
    if r["pdf"] and not (T / f"{r['key']}.txt").exists():
        subprocess.run(["pdftotext", str(STORE / r["pdf"]), str(T / f"{r['key']}.txt")], capture_output=True)
with ThreadPoolExecutor(12) as ex:
    list(ex.map(text, files))
def abstract(r):
    q = f'EXT_ID:{r["pmid"]}' if r["pmid"] else f'DOI:"{r["doi"]}"'
    try:
        with urllib.request.urlopen("https://www.ebi.ac.uk/europepmc/webservices/rest/search?format=json&resultType=core&query=" + urllib.parse.quote(q), timeout=40) as f:
            res = json.load(f)["resultList"]["result"]
        return r["key"], re.sub(r"<[^>]+>|\s+", " ", res[0].get("abstractText", "")) if res else ""
    except Exception:
        return r["key"], ""
with ThreadPoolExecutor(6) as ex:
    a = list(ex.map(abstract, csv.DictReader(open(ROOT / "papers/catalogue.tsv"), delimiter="\t")))
with open(ROOT / "papers/abstracts.tsv", "w") as f:
    f.writelines(f"{k}\t{v}\n" for k, v in a)
print(len(list(T.glob("*.txt"))), "texts,", sum(bool(v) for _, v in a), "abstracts")
print("almost empty texts (scans):", [p.stem for p in T.glob("*.txt") if p.stat().st_size < 3000])
