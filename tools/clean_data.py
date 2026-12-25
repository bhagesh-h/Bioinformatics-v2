#!/usr/bin/env python3
"""Free disk space: remove a data set once every module that uses it is finished.

    python3 tools/clean_data.py            # only show what could go
    python3 tools/clean_data.py --delete   # remove it

A data set may go only if ALL of this is true:
  * its folder is listed in data/datasets.tsv (anything else belongs to somebody else and is left alone);
  * every module in its "modules" column is listed in data/finished_modules.txt,
    and each lesson of those modules has an HTML page that is newer than the lesson and shows no error;
  * a finished lesson names the folder, so running that lesson again brings the data back;
  * it is a real folder inside the open data folder, not a link, and holds no file that is unknown to the lesson.
The folders "cytometry" and "Olink" are never touched, whatever the lists say.

It also clears the results in work/ of finished modules: work/<module folder> and the test runs in
work/try/<module>*. A lesson makes them again when it runs. KEEP_RESULTS lists the small results that a second lesson reads.
"""
import csv, json, os, re, shutil, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
DATA = Path(os.environ.get("GOLDSTANDARD_DATA", "/home/bhagesh/Documents/data/OpenAccess")).resolve()
PROTECTED = [DATA / "cytometry", DATA / "Olink"]
DONE = {l.split("#")[0].strip() for l in open(ROOT / "data/finished_modules.txt")} - {""}

KEEP_RESULTS = {"14_bulk_rnaseq/counts", "15_isoforms_and_splicing"}  # read by 14b and 15b

def lessons(module):
    return [p for d in (ROOT / "modules").glob(f"{module}_*") for p in d.iterdir() if p.suffix in (".ipynb", ".Rmd")]

def lesson_problem(p):
    page = p.with_suffix(".html")
    if not page.exists(): return f"{p.name} has no page"
    if page.stat().st_mtime < p.stat().st_mtime - 5: return f"{page.name} is older than its lesson"
    if p.suffix == ".ipynb":
        for c in json.loads(p.read_text())["cells"]:
            if c["cell_type"] == "code" and (any(o["output_type"] == "error" for o in c["outputs"]) or c["execution_count"] is None and "".join(c["source"]).strip()):
                return f"{p.name} has a cell that failed or was not run"
    elif re.search(r"<code>#*\s*Error in ", page.read_text()): return f"{page.name} shows an error"

def named(name, text, logged):
    """Is this file known to the lesson? By its name, by the download log, as {who}.xyz with who written in the lesson, or as the index of such a file."""
    if name in text or name in logged: return True
    who, _, rest = name.partition(".")
    if rest and "{who}." + rest in text and f'"{who}\\"' in text: return True
    return name.endswith((".bai", ".tbi", ".csi", ".fai")) and named(name[:-4], text, logged)

def why_keep(row):
    folder = DATA / row["folder"]
    for q in PROTECTED:
        if folder.resolve() == q or q in folder.resolve().parents: return "protected"
    if folder.is_symlink() or DATA not in folder.resolve().parents or len(Path(row["folder"]).parts) < 2: return "not a plain data folder"
    mods = row["modules"].split(",")
    open_ = [m for m in mods if m not in DONE]
    if open_: return "still needed by " + ", ".join(open_)
    all_ = [p for m in mods for p in lessons(m)]
    for m in mods:
        if not lessons(m): return f"module {m} has no lesson"
    for p in all_:
        if (x := lesson_problem(p)): return x
    text = " ".join(p.read_text() for p in all_)
    if Path(row["folder"]).name not in text: return "no lesson names this folder, so it could not be fetched again"
    log = folder / "provenance.tsv"
    logged = {l.split("\t")[0] for l in open(log)} if log.exists() else set()
    unknown = [f.name for f in (folder / "data").rglob("*") if f.is_file() and not named(f.name, text, logged)
               and not any(f.is_relative_to(folder / "data" / d) for d in ("fastq", "unpacked"))] if (folder / "data").exists() else []
    if unknown: return "holds files that no lesson names: " + ", ".join(sorted(unknown)[:4])

freed = 0
for row in csv.DictReader(open(ROOT / "data/datasets.tsv"), delimiter="\t"):
    folder = DATA / row["folder"]
    if not folder.exists(): continue
    size = sum(f.stat().st_size for f in folder.rglob("*") if f.is_file() and not f.is_symlink())
    why = why_keep(row)
    print(f"{'keep  ' if why else 'remove'} {size/1e6:8.1f} MB  {row['folder']}" + (f"   ({why})" if why else ""))
    if why: continue
    freed += size
    if "--delete" in sys.argv:
        assert not any(folder.resolve() == q or q in folder.resolve().parents for q in PROTECTED)
        shutil.rmtree(folder)
        with open(ROOT / "data/removed.tsv", "a") as log: log.write(f"{row['folder']}\t{size}\t{row['modules']}\n")
        if not any(folder.parent.iterdir()): folder.parent.rmdir()

def bytes_in(p): return sum(f.stat().st_size for f in p.rglob("*") if f.is_file() and not f.is_symlink())

for m in sorted(DONE):
    for p in [*(ROOT / "work").glob(f"{m}_*"), *(ROOT / "work/try").glob(f"{m}*")]:
        if p.is_symlink() or not p.is_dir() or str(p.relative_to(ROOT / "work")) in KEEP_RESULTS: continue
        kept = [ROOT / "work" / k for k in KEEP_RESULTS]
        for q in [p] if not any(k.is_relative_to(p) for k in kept) else [x for x in p.iterdir() if x not in kept]:
            size = bytes_in(q) if q.is_dir() else q.stat().st_size
            print(f"remove {size/1e6:8.1f} MB  {q.relative_to(ROOT)}   (results of a finished module)"); freed += size
            if "--delete" in sys.argv: shutil.rmtree(q) if q.is_dir() else q.unlink()
print(f"\n{'freed' if '--delete' in sys.argv else 'could free'} {freed/1e6:.1f} MB")
