#!/usr/bin/env python3
"""Download the open data of ONE module to $GOLDSTANDARD_DATA (data/datasets.tsv, data/files.tsv).

There is no "download everything": data are fetched when a module is built or studied.

    python3 tools/fetch_data.py --list              # all data sets, and which are here
    python3 tools/fetch_data.py --module 14         # what module 14 needs
    python3 tools/fetch_data.py --check             # compare all files with MANIFEST.tsv

Each data set is a folder <technique>/<author year_content_accession>/ with data/ and
README.md (source, licence, citation). MANIFEST.tsv holds size and SHA-256 of
every file. Files cut out of very large public files come from tools/slice_data.sh,
data inside Bioconductor packages from tools/export_bioc_data.R.
"""
import argparse, csv, datetime, hashlib, json, os, pathlib, sys, urllib.request
from concurrent.futures import ThreadPoolExecutor

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = pathlib.Path(os.environ.get("GOLDSTANDARD_DATA", "/home/bhagesh/Documents/data/OpenAccess"))
AGENT = {"User-Agent": "data-fetch/1.0 (python-urllib)"}
table = lambda p: list(csv.DictReader(open(p), delimiter="\t"))


def ena(url):
    _, run, mate = url.split(":")
    u = f"https://www.ebi.ac.uk/ena/portal/api/filereport?accession={run}&result=read_run&fields=fastq_ftp,fastq_md5&format=json"
    r = json.load(urllib.request.urlopen(u, timeout=60))[0]
    paths, md5 = r["fastq_ftp"].split(";"), r["fastq_md5"].split(";")
    i = next(i for i, p in enumerate(paths) if p.endswith(f"_{mate}.fastq.gz"))
    return "https://" + paths[i], md5[i]


def download(row):
    path = DATA / row["folder"] / "data" / row["file"]
    if path.exists():
        return f"have {row['file']}"
    path.parent.mkdir(parents=True, exist_ok=True)
    part, md5 = path.with_name(path.name + ".part"), None
    for attempt in range(4):
        try:
            url = row["url"]
            if url.startswith("ena:"):
                url, md5 = ena(url)
            h = hashlib.md5()
            with urllib.request.urlopen(urllib.request.Request(url, headers=AGENT), timeout=120) as r, open(part, "wb") as f:
                size = r.headers.get("Content-Length")
                while b := r.read(1 << 20):
                    f.write(b); h.update(b)
            if size and part.stat().st_size != int(size):
                raise IOError("incomplete")
            if md5 and h.hexdigest() != md5:
                raise IOError("MD5 differs from the ENA record")
            part.rename(path)
            return f"ok   {row['folder'].split('/')[-1]}/{row['file']} {path.stat().st_size / 1e6:.1f} MB"
        except Exception as e:
            err = e
    part.unlink(missing_ok=True)
    return f"FAIL {row['folder']}/{row['file']}: {err}"


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        while b := f.read(1 << 22):
            h.update(b)
    return h.hexdigest()


def describe(sets, files):
    """README.md in every folder and one MANIFEST.tsv for all."""
    cat = {r["key"]: r for r in table(ROOT / "papers/catalogue.tsv")}
    urls = {(f["folder"], f["file"]): f["url"] for f in files}
    old = {r["path"]: r for r in table(DATA / "MANIFEST.tsv")} if (DATA / "MANIFEST.tsv").exists() else {}
    rows = []
    for s in sets:
        d = DATA / s["folder"]
        have = sorted(p for p in (d / "data").rglob("*") if p.is_file() and not p.name.endswith(".part")) if d.exists() else []
        if not have:
            continue
        c = cat.get(s["paper"])
        lines = [f"# {d.name}", "", s["what"] + ".", "", f"- Source: {s['accession']}", f"- Licence: {s['licence']}",
                 f"- Used in modules: {s['modules']}"]
        if c:
            lines.append(f"- Cite: {c['authors'].split(',')[0]} et al. ({c['year']}). {c['title']}. *{c['journal']}*. https://doi.org/{c['doi']}")
        lines += ["", "| File | Size | From |", "|---|---|---|"]
        for p in have[:60]:
            rel = str(p.relative_to(DATA)); st = p.stat()
            o = old.get(rel)
            digest = o["sha256"] if o and o["size"] == str(st.st_size) and o["mtime"] == str(int(st.st_mtime)) else sha(p)
            url = urls.get((s["folder"], str(p.relative_to(d / "data"))), "made by tools/slice_data.sh, tools/export_bioc_data.R or by unpacking")
            rows.append(dict(path=rel, size=st.st_size, sha256=digest, mtime=int(st.st_mtime), url=url, checked=datetime.date.today().isoformat()))
            lines.append(f"| {p.relative_to(d / 'data')} | {st.st_size / 1e6:.2f} MB | {url} |")
        if len(have) > 60:
            lines.append(f"| ... {len(have) - 60} more files | | |")
        (d / "README.md").write_text("\n".join(lines) + "\n")
    with open(DATA / "MANIFEST.tsv", "w", newline="") as f:
        w = csv.DictWriter(f, "path size sha256 mtime url checked".split(), delimiter="\t"); w.writeheader(); w.writerows(rows)
    print(f"{len(rows)} files, {sum(r['size'] for r in rows) / 1e9:.1f} GB in MANIFEST.tsv")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--list", action="store_true"); p.add_argument("--check", action="store_true"); p.add_argument("--describe", action="store_true")
    p.add_argument("--module", metavar="NN"); a = p.parse_args()
    sets, files = table(ROOT / "data/datasets.tsv"), table(ROOT / "data/files.tsv")
    if a.list:
        for s in sets:
            print(f"{s['modules']:<12}{'yes' if (DATA / s['folder'] / 'data').exists() else 'no ':<4}{s['folder']}")
        return
    if a.check:
        bad = [r["path"] for r in table(DATA / "MANIFEST.tsv") if not (DATA / r["path"]).exists() or sha(DATA / r["path"]) != r["sha256"]]
        print("changed or missing:", bad or "none"); sys.exit(bool(bad))
    if not a.describe:
        if not a.module:
            p.error("name one module, for example --module 14")
        want = {s["folder"] for s in sets if a.module in s["modules"].split(",")}
        if not want:
            p.error(f"no data set is registered for module {a.module}")
        with ThreadPoolExecutor(3) as ex:
            for m in ex.map(download, [f for f in files if f["folder"] in want]):
                if not m.startswith("have"):
                    print(m, flush=True)
    describe(sets, files)


main()
