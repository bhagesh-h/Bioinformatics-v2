#!/usr/bin/env python3
"""Reuse a figure from an open-access paper, with its licence and source.

    python3 tools/paper_figure.py list Love2014          # figures and captions
    python3 tools/paper_figure.py get 14 Love2014 2      # Figure 2 into modules/14_*/figures/

Only papers under CC BY, CC0 or CC BY-NC are accepted (NC: this course is not
commercial). The file is stored unchanged and noted in papers/figures.tsv.
"""
import csv, json, pathlib, re, sys, urllib.request
import xml.etree.ElementTree as ET
ROOT = pathlib.Path(__file__).resolve().parent.parent
S3 = "https://pmc-oa-opendata.s3.amazonaws.com/"
OK = {"CC BY": "CC BY", "CC0": "CC0", "CC BY-NC": "CC BY-NC"}
TABLE = ROOT / "papers/figures.tsv"
FIELDS = "module key figure file licence caption source".split()


def figures(key):
    meta = json.loads((ROOT / f"papers/xml/{key}.json").read_text())
    tree = ET.parse(ROOT / f"papers/xml/{key}.xml")
    media = [u.split("?")[0].replace("s3://pmc-oa-opendata/", S3) for u in meta.get("media_urls", [])]
    out = []
    for f in tree.iter("fig"):
        text = lambda tag: " ".join("".join(e.itertext()) for e in f.findall(tag))
        label = re.sub(r"\s+", " ", text("label")).strip()
        cap = re.sub(r"\s+", " ", text("caption")).strip()
        g = next(f.iter("graphic"), None)
        href = next((v for k, v in g.attrib.items() if k.endswith("href")), "") if g is not None else ""
        stem = re.sub(r"\.(jpe?g|gif|png|tiff?)$", "", href, flags=re.I).split("/")[-1]
        hit = [u for u in media if re.sub(r"\.\w+$", "", u.split("/")[-1]) == stem and u.lower().endswith((".jpg", ".jpeg", ".png", ".gif"))]
        out.append(dict(label=label, caption=cap, url=hit[0] if hit else ""))
    return meta.get("license_code"), out


def main():
    cmd = sys.argv[1]
    if cmd == "list":
        for key in sys.argv[2:]:
            lic, figs = figures(key)
            print(f"== {key} [{lic}]")
            for f in figs:
                print(f"  {f['label']}: {f['caption'][:170]}{'' if f['url'] else '  [no image]'}")
        return
    module, key, number = sys.argv[2:5]
    lic, figs = figures(key)
    if lic not in OK:
        sys.exit(f"{key}: licence {lic} does not allow reuse here")
    f = next((f for f in figs if re.search(rf"(?<![A-Z\d]){number}\b", f["label"])), None)
    if not f or not f["url"]:
        sys.exit(f"{key}: no image for figure {number}")
    folder = next(ROOT.glob(f"modules/{module}_*")) / "figures"
    folder.mkdir(exist_ok=True)
    name = f"{key}_fig{number}{pathlib.PurePosixPath(f['url']).suffix}"
    (folder / name).write_bytes(urllib.request.urlopen(f["url"], timeout=60).read())
    rows = list(csv.DictReader(open(TABLE), delimiter="\t")) if TABLE.exists() else []
    rows = [r for r in rows if (r["module"], r["file"]) != (module, name)]
    rows.append(dict(module=module, key=key, figure=f["label"], file=name, licence=OK[lic], caption=f["caption"][:400], source=f["url"]))
    rows.sort(key=lambda r: (r["module"], r["file"]))
    with open(TABLE, "w", newline="") as o:
        w = csv.DictWriter(o, FIELDS, delimiter="\t"); w.writeheader(); w.writerows(rows)
    print(f"{folder.relative_to(ROOT)}/{name}  [{lic}] {f['label']}: {f['caption'][:120]}")


main()
