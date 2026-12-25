#!/usr/bin/env python3
"""Make a readable PDF of papers for which PMC offers only the article XML.

These are mostly author manuscripts (licence "TDM"). The PDF is a private
reading copy with a notice on page 1. Its figures must not be copied into
the repository. Needs pandoc and Chrome.
"""
import csv, datetime, hashlib, json, pathlib, re, shutil, subprocess, tempfile, urllib.request
from concurrent.futures import ThreadPoolExecutor
import importlib.util, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.argv = sys.argv[:1]
src = (ROOT / "tools/fetch_papers.py").read_text().rsplit("main()", 1)[0]
F = {"__file__": str(ROOT / "tools/fetch_papers.py")}
exec(compile(src, "fetch_papers.py", "exec"), F)
CSS = "body{font:10.5pt/1.45 serif;max-width:17cm;margin:auto}img{max-width:100%;max-height:20cm}table{border-collapse:collapse;font-size:8pt}td,th{border:1px solid #aaa;padding:2px 4px}.notice{border:1px solid #888;padding:6px;font:9pt sans-serif}"


def render(r, row):
    xml, meta = ROOT / f"papers/xml/{r['key']}.xml", json.loads((ROOT / f"papers/xml/{r['key']}.json").read_text())
    with tempfile.TemporaryDirectory(dir=pathlib.Path.home() / ".cache") as t:
        t = pathlib.Path(t)
        body = subprocess.run(["pandoc", "-f", "jats", "-t", "html", "--mathml", str(xml)], capture_output=True, text=True).stdout
        if len(body) < 5000:
            return {**row, "note": "XML could not be rendered"}
        media = {pathlib.PurePosixPath(u.split("?")[0]).name: u.split("?")[0].replace("s3://pmc-oa-opendata/", F["S3"]) for u in meta.get("media_urls", [])}
        def image(m):
            stem = pathlib.PurePosixPath(m.group(2)).stem
            for n, u in media.items():
                if pathlib.PurePosixPath(n).stem == stem and n.lower().endswith((".jpg", ".png", ".gif")):
                    (t / n).write_bytes(F["fetch"](u)); return f'{m.group(1)}"{n}"'
            return m.group(0)
        body = re.sub(r'(<img[^>]*?src=)"([^"]+)"', image, body)
        body = re.sub(r'<embed src="([^"]+)"[^>]*>', lambda m: image(re.match(r'(<img src=)"([^"]+)"', f'<img src="{m.group(1)}"')) + ">", body)
        head = f"<h1>{r['title']}</h1><p>{r['authors']}</p><p><i>{r['journal']}</i> {r['year']};{r['volume']}:{r['pages']}. doi:{r['doi']}. {r['pmcid']}</p><p class=notice>Reading copy made from the article XML in PubMed Central Open Data (licence code {meta.get('license_code')}). Text and tables only: PMC does not release the figures of these papers. Not the publisher's PDF. Do not redistribute; cite the published version.</p>"
        (t / "a.html").write_text(f"<!doctype html><meta charset=utf-8><style>{CSS}</style>{head}{body}")
        subprocess.run(["google-chrome", "--headless=new", "--disable-gpu", f"--user-data-dir={t}/profile", "--no-pdf-header-footer", f"--print-to-pdf={t}/a.pdf", f"file://{t}/a.html"], capture_output=True, timeout=180)
        data = (t / "a.pdf").read_bytes()
    slug = re.sub(r"[^A-Za-z0-9]+", "-", r["title"])[:70].strip("-")
    path = F["STORE"] / F["MODULES"][r["modules"].split(",")[0]] / f"{r['key']}_{slug}_from-PMC-XML.pdf"
    path.parent.mkdir(exist_ok=True, parents=True); path.write_bytes(data)
    return {**row, "status": "rendered", "pdf": str(path.relative_to(F["STORE"])), "bytes": len(data), "sha256": hashlib.sha256(data).hexdigest(), "note": "rendered from PMC XML, not the publisher's PDF"}


papers = {r["key"]: r for r in csv.DictReader(open(ROOT / "papers/catalogue.tsv"), delimiter="\t")}
rows = list(csv.DictReader(open(F["FILES"]), delimiter="\t"))
def safe(row):
    if row["status"] != "xml":
        return row
    try:
        return render(papers[row["key"]], row)
    except Exception as e:
        return {**row, "note": f"render failed: {e}"[:150]}
with ThreadPoolExecutor(4) as ex:
    rows = list(ex.map(safe, rows))
with open(F["FILES"], "w", newline="") as f:
    w = csv.DictWriter(f, F["FIELDS"], delimiter="\t"); w.writeheader(); w.writerows(rows)
for s in ("pdf", "rendered", "xml", "manual"):
    print(s, sum(r["status"] == s for r in rows))
