#!/usr/bin/env python3
"""Download the open-access PDF of every paper in papers/catalogue.tsv.

Order of sources
  1. PubMed Central Open Data on AWS (PDF, XML and licence, checked by MD5)
  2. the open copies that OpenAlex knows (publisher, repository, arXiv)
A server that refuses an automated download is left alone: the paper is then
listed as "manual" with its DOI, to be fetched through a library.

A PDF from source 2 is kept only when its first pages contain the title.
Result: PDFs in $GOLDSTANDARD_PAPERS/<module>/, one row per paper in papers/files.tsv,
article XML in papers/xml/ (not in git) for searching and for figure captions.

    python3 tools/fetch_papers.py              # papers without a PDF
    python3 tools/fetch_papers.py --only Love2014 Dobin2013
"""
import argparse, csv, datetime, hashlib, json, os, pathlib, re, subprocess, tempfile, time, unicodedata, urllib.error, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor

ROOT = pathlib.Path(__file__).resolve().parent.parent
STORE = pathlib.Path(os.environ.get("GOLDSTANDARD_PAPERS", "/home/bhagesh/Documents/sync_laptop/2026/ReadingList/Personal/GoldStandard"))
XML, FILES = ROOT / "papers/xml", ROOT / "papers/files.tsv"
S3 = "https://pmc-oa-opendata.s3.amazonaws.com/"
FIELDS = "key status licence pdf bytes sha256 source checked note".split()
AGENT = {"User-Agent": "paper-catalogue/1.0 (python-urllib)", "Accept": "application/pdf,*/*"}
MODULES = {l.split("\t")[0]: l.rstrip("\n").split("\t")[1] for l in open(ROOT / "papers/modules.tsv")}


def fetch(url, tries=3):
    for i in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=AGENT), timeout=90) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503) and i + 1 < tries:
                time.sleep(4 * (i + 1)); continue
            raise
        except (urllib.error.URLError, TimeoutError, ConnectionError):
            if i + 1 == tries:
                raise
            time.sleep(3)


def words(s):
    s = unicodedata.normalize("NFKD", re.sub(r"<[^>]+>", "", s)).encode("ascii", "ignore").decode().lower()
    return set(re.findall(r"[a-z0-9]{4,}", s))


def is_the_paper(data, title):
    """Is this a PDF, and are 80% of the title's words on the first three pages?"""
    if not data.startswith(b"%PDF"):
        return False, "not a PDF"
    with tempfile.NamedTemporaryFile(suffix=".pdf") as f:
        f.write(data); f.flush()
        t = subprocess.run(["pdftotext", "-l", "3", f.name, "-"], capture_output=True, text=True, errors="ignore").stdout
    have, want = words(t.replace("-\n", "")), words(title)
    if len(t.strip()) < 200:
        return True, "scanned, title not checked by machine"
    share = len(want & have) / max(1, len(want))
    return share >= 0.8, f"title words found {share:.0%}"


def from_pmc(r):
    if not r["pmcid"]:
        return None
    keys = re.findall(r"<Key>([^<]+)</Key>", fetch(f"{S3}?list-type=2&prefix={r['pmcid']}.").decode())
    versions = sorted({int(k.split("/")[0].split(".")[1]) for k in keys})
    if not versions:
        return None
    base = f"{r['pmcid']}.{versions[-1]}"
    meta = json.loads(fetch(f"{S3}{base}/{base}.json"))
    lic = meta.get("license_code") or ("author manuscript" if meta.get("is_manuscript") else "unknown")
    if meta.get("xml_url"):
        XML.mkdir(exist_ok=True)
        (XML / f"{r['key']}.xml").write_bytes(fetch(f"{S3}{base}/{base}.xml"))
        (XML / f"{r['key']}.json").write_text(json.dumps(meta))
    if not meta.get("pdf_url"):
        return dict(status="xml", licence=lic, source=f"{S3}{base}/", note="PMC has the text but no PDF")
    data = fetch(f"{S3}{base}/{base}.pdf")
    if hashlib.md5(data).hexdigest() != meta["pdf_url"].split("md5=")[1]:
        raise ValueError("MD5 differs")
    return dict(status="pdf", licence=lic, data=data, source=f"{S3}{base}/{base}.pdf", note="MD5 as published by PMC" + ("; RETRACTED" if meta.get("is_retracted") else ""))


def from_openalex(r):
    if r["doi"].startswith("10.48550/arXiv."):
        locs = [dict(pdf_url="https://arxiv.org/pdf/" + r["doi"].split("arXiv.")[1], license="arXiv")]
    else:
        d = json.loads(fetch("https://api.openalex.org/works/doi:" + urllib.parse.quote(r["doi"]) + "?select=locations,open_access"))
        locs = [l for l in d["locations"] if l.get("is_oa") and l.get("pdf_url")]
    tried = []
    for l in locs[:8]:
        host = urllib.parse.urlparse(l["pdf_url"]).netloc
        try:
            data = fetch(l["pdf_url"], tries=2)
        except Exception as e:
            tried.append(f"{host}: {getattr(e, 'code', type(e).__name__)}"); continue
        ok, why = is_the_paper(data, r["title"])
        if ok:
            return dict(status="pdf", licence=l.get("license") or "open copy, licence not stated", data=data, source=l["pdf_url"], note=why)
        tried.append(f"{host}: {why}")
    return dict(status="manual", licence="", source="https://doi.org/" + r["doi"], note="; ".join(tried)[:200] or "no open copy known to OpenAlex")


EXTRA = {e["key"]: e for e in csv.DictReader(open(ROOT / "papers/extra_locations.tsv"), delimiter="\t")}


def from_extra(r):
    """Copies found by hand and looked at: an author's website, or a preprint whose title changed."""
    e = EXTRA.get(r["key"])
    if not e:
        return None
    data = fetch(e["url"])
    if not data.startswith(b"%PDF"):
        raise ValueError("not a PDF")
    return dict(status="pdf", licence="open copy, licence not stated", data=data, source=e["url"], note=e["what"])


def one(r):
    out, xml = None, None
    for source in (from_pmc, from_extra, from_openalex):
        try:
            out = source(r)
        except Exception as e:
            out = dict(status="manual", licence="", source="https://doi.org/" + r["doi"], note=f"{source.__name__}: {e}"[:200])
        if out and out["status"] == "xml":
            xml = out
        if out and out["status"] == "pdf":
            break
    if xml and out["status"] != "pdf":
        out = xml
    row = dict(key=r["key"], checked=datetime.date.today().isoformat(), pdf="", bytes="", sha256="")
    row.update({k: v for k, v in out.items() if k != "data"})
    if "data" in out:
        folder = MODULES[r["modules"].split(",")[0]]
        slug = re.sub(r"[^A-Za-z0-9]+", "-", unicodedata.normalize("NFKD", r["title"]).encode("ascii", "ignore").decode())[:70].strip("-")
        path = STORE / folder / f"{r['key']}_{slug}.pdf"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(out["data"])
        row.update(pdf=str(path.relative_to(STORE)), bytes=len(out["data"]), sha256=hashlib.sha256(out["data"]).hexdigest())
    return row


def main():
    p = argparse.ArgumentParser(); p.add_argument("--only", nargs="*"); a = p.parse_args()
    papers = list(csv.DictReader(open(ROOT / "papers/catalogue.tsv"), delimiter="\t"))
    old = {r["key"]: r for r in csv.DictReader(open(FILES), delimiter="\t")} if FILES.exists() else {}
    todo = [r for r in papers if (r["key"] in a.only if a.only else old.get(r["key"], {}).get("status") not in ("pdf", "rendered"))]
    with ThreadPoolExecutor(6) as ex:
        old.update({r["key"]: r for r in ex.map(one, todo)})
    with open(FILES, "w", newline="") as f:
        w = csv.DictWriter(f, FIELDS, delimiter="\t"); w.writeheader(); w.writerows(old[r["key"]] for r in papers if r["key"] in old)
    for s in ("pdf", "rendered", "xml", "manual"):
        print(s, sum(old[r["key"]]["status"] == s for r in papers if r["key"] in old))


main()
