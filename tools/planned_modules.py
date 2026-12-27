"""Give every module that has no lesson yet a folder and a short README.md with its plan.

    python3 tools/planned_modules.py

The text comes from papers/plan.txt. Once a lesson is in the folder, the README.md is removed again.
"""
import csv, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parents[1]
NEW = {"39": "viral_genomics", "40": "nanopore_sequencing", "41": "pacbio_hifi", "42": "multiplexing_and_demultiplexing",
       "43": "microscopy_and_bioimage_analysis", "44": "cell_painting", "45": "multiplexed_tissue_imaging",
       "46": "crispr_editing_outcomes", "47": "integrative_epigenomics"}
MARK = "<!-- written by tools/planned_modules.py -->"
papers = {r["key"]: r for r in csv.DictReader(open(ROOT / "papers/catalogue.tsv"), delimiter="\t")}


def cite(key):
    p = papers.get(key)
    return f"[{p['first_author']} {p['year']}](https://doi.org/{p['doi']})" if p and p["doi"] else key


for block in re.split(r"^@", (ROOT / "papers/plan.txt").read_text(), flags=re.M)[1:]:
    lines = block.splitlines()
    number, title = lines[0].split("|")[0].split(" ", 1)
    folder = next(ROOT.glob(f"modules/{number}_*"), None) or (ROOT / f"modules/{number}_{NEW[number]}")
    page = folder / "README.md"
    if any(folder.glob("*.ipynb")) or any(folder.glob("*.Rmd")):
        if page.exists() and MARK in page.read_text():
            page.unlink()
        continue
    (folder / "figures").mkdir(parents=True, exist_ok=True)
    part = lambda tag: [l[len(tag) + 1:].strip() for l in lines[1:] if l.startswith(tag + " ")]
    steps = [s.split("|") for s in part("S")]
    out = [f"# {number} · {title}", "", MARK, "", "**Status: planned.** The lessons of this module are not written yet.", ""]
    out += [f"**The question.** {q}\n" for q in part("Q")] + [f"**Biology.** {b}\n" for b in part("B")] + [f"**Mathematics.** {m}\n" for m in part("M")]
    out += ["| step | papers |", "|---|---|"] + [f"| {s[0]} | {', '.join(cite(k) for k in s[1].split())} |" for s in steps if len(s) > 1]
    if any((folder / "figures").iterdir()):
        out += ["", "The pictures in `figures/` were fetched ahead of time from open access papers."]
    page.write_text("\n".join(out) + "\n")
    print(page.relative_to(ROOT))
