#!/usr/bin/env python3
"""Keep the topic pages, the term pages, the guide tables and the README in step with the lessons.

    python3 tools/build_docs.py            # write everything
    python3 tools/build_docs.py --check    # only say what is out of date

docs/topics/ is written completely by this tool, from the text of the lessons:
change the lesson, not the topic page. In README.md, docs/guide/ and docs/terms/
only the parts between these markers are generated, the rest is edited by hand:

    <!-- BEGIN crossref:NAME -->   ... generated ...   <!-- END crossref:NAME -->
"""
import posixpath
import re
import sys

import course
from course import ROOT

CHECK = "--check" in sys.argv
stale = []
MODULES = course.modules()
LESSONS = [l for m in MODULES for l in m.lessons]
MODULE_OF = {l.key: m for m in MODULES for l in m.lessons}
LANG = {"python": "Python", "r": "R"}


def write(path, text):
    path = ROOT / path
    old = path.read_text(encoding="utf-8") if path.exists() else None
    if old != text:
        stale.append(str(path.relative_to(ROOT)))
        if not CHECK:
            path.write_text(text, encoding="utf-8")


def between(text, name, new, where):
    pattern = re.compile(rf"(<!-- BEGIN crossref:{name} -->\n).*?(<!-- END crossref:{name} -->)", re.S)
    if not pattern.search(text):
        raise SystemExit(f"{where}: marker crossref:{name} is missing")
    return pattern.sub(lambda m: m.group(1) + new.strip("\n") + "\n" + m.group(2), text)


# ---------------------------------------------------------------- terms
class Term:
    def __init__(self, path):
        self.path, self.slug = path, path.stem
        self.text = path.read_text(encoding="utf-8")
        self.title = self.text.split("\n", 1)[0].lstrip("# ").strip()
        found = re.search(r"<!-- find: (.*?) -->", self.text)
        words = [w.strip() for w in found.group(1).split("|")] if found else [re.sub(r"\s*\(.*\)", "", self.title)]
        self.pattern = re.compile(r"(?<![\w/-])(" + "|".join(re.escape(w).replace(r"\ ", r"\s+") + "(?:s|es)?" for w in words) + r")(?![\w/-])",
                                  0 if any(w.isupper() for w in words) else re.I)


TERMS = sorted((Term(p) for p in (ROOT / "docs/terms").glob("*.md")), key=lambda t: t.title.lower())
SKIP = re.compile(r"```.*?```|\$\$.*?\$\$|\$[^$\n]*\$|`[^`\n]*`|!?\[[^\]]*\]\([^)]*\)|<[^>]+>|^[ \t]*\|[^\n]*$|^#[^\n]*$|^\*Source:[^\n]*$|(?<!\*)\*[^*\n]+\*(?!\*)", re.S | re.M)


def link_terms(text, folder="../terms/"):
    "Link the first use of each term in the running text."
    for term in sorted(TERMS, key=lambda t: -len(t.title)):
        blocked = [m.span() for m in SKIP.finditer(text)]
        for m in term.pattern.finditer(text):
            if not any(a < m.end() and m.start() < b for a, b in blocked):
                text = text[: m.start()] + f"[{m.group(1)}]({folder}{term.slug}.md)" + text[m.end():]
                break
    return text


# ---------------------------------------------------------------- topic pages
PAPERS = {p["doi"].lower(): p for p in course.rows("papers/catalogue.tsv") if p["doi"]}
DATA = course.rows("data/datasets.tsv")


def source(doi):
    p = PAPERS.get(doi.lower())
    if not p:
        return None
    names = [a.strip().rstrip(".") for a in p["authors"].split(",") if a.strip()]
    who = ", ".join(names) if len(names) <= 5 else names[0] + ", et al."
    where = f"*{p['journal']}*" + (f" {p['volume']}" if p["volume"] else "") + (f":{p['pages']}" if p["pages"] else "")
    return (names[0].lower() if names else "", f"{who} ({p['year']}). {p['title'].rstrip('.')}. {where}. [doi](https://doi.org/{doi})")


def move_links(text, module):
    "A lesson lives in modules/NN/, a topic page in docs/topics/."
    def fix(m):
        target = m.group(2)
        if re.match(r"^([a-z]+:|#)", target):
            return m.group(0)
        path = posixpath.normpath(posixpath.join("modules", module.folder.name, target))
        return f"{m.group(1)}({posixpath.relpath(path, 'docs/topics')})"
    return re.sub(r"(!?\[[^\]]*\])\(([^)\s]+)\)", fix, text)


def demote(text, by=1):
    return re.sub(r"^(#{3,5}) ", lambda m: "#" * (len(m.group(1)) + by) + " ", text, flags=re.M)


def first_figure(module):
    "The first figure of the biology section, with its description, message and source."
    for lesson in module.lessons:
        text = lesson.section("The biology", "The idea")
        m = re.search(r"(!\[[^\]]*\]\([^)]+\)\s*\n+\*\*Figure.*?\*Source:.*?\*(?=\n|\Z))", text, re.S)
        if m:
            return move_links(m.group(1), module)
    return ""


def topic_page(i, m):
    several = len(m.lessons) > 1
    out = [f"# {m.heading}", ""]
    out.append("**Notebook:** " + ", ".join(f"`{l.key}` [{LANG[l.lang]}](../../{l.repo})" for l in m.lessons)
               + f", step {i + 1} of {len(MODULES)} in the [reading order](../guide/reading-order.md).")
    out += ["", "## The question", ""]
    out += [f"- **{l.key}, {l.title}{'' if l.title.endswith('?') else '.'}** {l.question}" if several else l.question for l in m.lessons]
    figure = first_figure(m)
    if figure:
        out += ["", "## The biology in one picture", "", figure]
    parts, number = [], 0
    for l in m.lessons:
        text = l.section("The mathematics")
        if not text:
            continue
        def tag(found):
            nonlocal number
            body = found.group(1).strip()
            if "\\tag" in body or "\\\\" in body:
                return f"$${body}$$"
            number += 1
            return f"$${body} \\tag{{{int(m.key)}.{number}}}$$"
        text = move_links(demote(re.sub(r"\$\$(.+?)\$\$", tag, text, flags=re.S)), m)
        parts += ([f"### {l.key}: {l.title}", ""] if several else []) + [text, ""]
    if parts:
        out += ["", "## Key equations", ""] + parts
    flow = [(l, l.section("The workflow")) for l in m.lessons]
    if any(t for _, t in flow):
        out += ["", "## The steps, and where they come from", ""]
        for l, t in flow:
            if t:
                out += ([f"### {l.key}: {l.title}", ""] if several else []) + [move_links(demote(t), m), ""]
    for heading, starts in (("## Diagnostics", ("Checklist",)), ("## What goes wrong", ("Pitfalls",))):
        got = [(l, l.section(*starts)) for l in m.lessons]
        if any(t for _, t in got):
            out += ["", heading, ""]
            for l, t in got:
                if t:
                    out += ([f"### {l.key}: {l.title}", ""] if several else []) + [move_links(demote(t), m), ""]
    data = [d for d in DATA if m.key in d["modules"].split(",")]
    if data:
        out += ["", "## Real data to try", "", "The lessons download these open data themselves.", "",
                "| Data | Where from | Licence |", "|---|---|---|"]
        out += [f"| {d['what'].replace('|', '/')} | {d['accession'].replace('|', '/')} | {d['licence'].replace('|', '/')} |" for d in data]
    dois = dict.fromkeys(d.rstrip(").,") for l in m.lessons for d in re.findall(r"https://doi\.org/([^\s\]>]+?)\)", l.text))
    found = sorted(filter(None, (source(d) for d in dois)))
    if found:
        out += ["", "## Sources", ""] + [f"- {s}" for _, s in found]
    text = link_terms(re.sub(r"\n{3,}", "\n\n", "\n".join(out)))
    before = f"Previous: [{MODULES[i - 1].heading}]({MODULES[i - 1].topic}.md) | " if i else ""
    after = f"Next: [{MODULES[i + 1].heading}]({MODULES[i + 1].topic}.md) | " if i + 1 < len(MODULES) else ""
    nav = f"---\n\n{before}{after}[All topics](../../README.md#topics)"
    return text.rstrip() + f"\n\n<!-- BEGIN crossref:nav -->\n{nav}\n<!-- END crossref:nav -->\n"


# ---------------------------------------------------------------- lists
def by_stage(line):
    out = []
    names = list(dict.fromkeys(m.stage for m in MODULES))
    for n, stage in enumerate(names, 1):
        out += [f"**{n}. {stage}**", ""] + [line(m) for m in MODULES if m.stage == stage] + [""]
    return out


def readme():
    text = (ROOT / "README.md").read_text(encoding="utf-8")
    topics = by_stage(lambda m: f"- [{m.heading}](docs/topics/{m.topic}.md)")
    topics += ["**Reference**", "", "- [Notation](docs/guide/notation.md)", "- [Module map](docs/guide/module-map.md)",
               "- [References](docs/guide/references.md)"]
    text = between(text, "readme-topics", "\n".join(topics), "README.md")
    letters = {}
    for t in TERMS:
        first = t.title[0].upper()
        letters.setdefault(first if first.isalpha() else "#", []).append(t)
    terms = []
    for letter in sorted(letters):
        terms += [f"<details><summary><b>{letter}</b></summary>", ""] + [f"- [{t.title}](docs/terms/{t.slug}.md)" for t in letters[letter]] + ["", "</details>"]
    write("README.md", between(text, "readme-terms", "\n".join(terms), "README.md"))


def terms():
    texts = {l.key: re.sub(r"```.*?```", " ", l.text, flags=re.S) for l in LESSONS}
    unused = []
    for t in TERMS:
        used = sorted(((len(t.pattern.findall(x)), k) for k, x in texts.items()), reverse=True)
        used = [k for n, k in used if n][:6]
        if not used:
            unused.append(t.slug)
        links = {}
        for k in sorted(used):
            links.setdefault(MODULE_OF[k].key, []).append(k)
        text = "; ".join(f"[{MODULE_OF[ks[0]].heading}](../topics/{MODULE_OF[ks[0]].topic}.md), lesson{'s' if len(ks) > 1 else ''} "
                         + ", ".join(f"`{k}`" for k in ks) for ks in links.values())
        write(t.path.relative_to(ROOT), between(t.text, "where", f"**Where it appears.** {text}.", t.path.name))
    if unused:
        raise SystemExit(f"terms that no lesson uses: {unused}")


def guide():
    def put(page, blocks):
        path = f"docs/guide/{page}.md"
        text = (ROOT / path).read_text(encoding="utf-8")
        for name, new in blocks.items():
            text = between(text, name, new, path)
        write(path, text)

    stages = list(dict.fromkeys(m.stage for m in MODULES))
    put("reading-order", {"reading-order": "| Stage | Lessons, in order |\n|---|---|\n" + "\n".join(
        f"| {s} | " + " ".join(f"`{l.key}`" for m in MODULES if m.stage == s for l in m.lessons) + " |" for s in stages)})
    weeks, now = [], []
    for m in MODULES:                                   # three lessons a week, a module is not split if it fits
        if now and len(now) + len(m.lessons) > 3:
            weeks.append(now)
            now = []
        now = now + [(m, l) for l in m.lessons]
        while len(now) >= 3:
            weeks.append(now[:3])
            now = now[3:]
    weeks += [now] if now else []
    put("weekly-plan", {"weeks": "| Week | Lessons, in order | Topics |\n|---|---|---|\n" + "\n".join(
        f"| {n} | " + ", ".join(l.key for _, l in w) + " | " + ", ".join(dict.fromkeys(m.title for m, _ in w)) + " |" for n, w in enumerate(weeks, 1))})
    put("module-map", {"concordance": "| Topic | Title | Lessons |\n|---|---|---|\n" + "\n".join(
        f"| {int(m.key)} | [{m.title}](../topics/{m.topic}.md) | " + "<br>".join(f"[`{l.key}`](../../{l.repo}) {l.title} ({LANG[l.lang]})" for l in m.lessons) + " |"
        for m in sorted(MODULES, key=lambda m: m.key))})
    planned = [f"| {int(k)} | {t} |" for k, t in sorted(course.titles().items()) if k not in {m.key for m in MODULES}]
    equations = sum(len(re.findall(r"\\tag\{", topic_page(i, m))) for i, m in enumerate(MODULES))
    put("whats-in-the-course", {
        "facts": "\n".join(["| What | Count |", "|---|---|", f"| topics with finished lessons | {len(MODULES)} |", f"| lessons | {len(LESSONS)} |",
                            f"| Python lessons (Jupyter) | {sum(l.lang == 'python' for l in LESSONS)} |", f"| R lessons (R Markdown) | {sum(l.lang == 'r' for l in LESSONS)} |",
                            f"| numbered equations on the topic pages | {equations} |", f"| term pages | {len(TERMS)} |", f"| papers in the list | {len(PAPERS)} |"]),
        "planned": "| Topic | Title |\n|---|---|\n" + "\n".join(planned)})
    put("real-data", {"data": "| Data | Used in topic | Where from | Licence |\n|---|---|---|---|\n" + "\n".join(
        f"| {d['what'].replace('|', '/')} | " + ", ".join(str(int(k)) for k in d["modules"].split(",") if k.isdigit()) + f" | {d['accession'].replace('|', '/')} | {d['licence'].replace('|', '/')} |"
        for d in DATA if any(m.key in d["modules"].split(",") for m in MODULES))})
    blocks = []
    for m in sorted(MODULES, key=lambda m: m.key):
        dois = dict.fromkeys(d.rstrip(").,") for l in m.lessons for d in re.findall(r"https://doi\.org/([^\s\]>]+?)\)", l.text))
        blocks += [f"## [{m.heading}](../topics/{m.topic}.md)", ""] + [f"- {s}" for _, s in sorted(filter(None, (source(d) for d in dois)))] + [""]
    put("references", {"references": "\n".join(blocks)})


def main():
    wanted = set()
    for i, m in enumerate(MODULES):
        write(f"docs/topics/{m.topic}.md", topic_page(i, m))
        wanted.add(f"{m.topic}.md")
    for old in (ROOT / "docs/topics").glob("*.md"):
        if old.name not in wanted:
            stale.append(f"docs/topics/{old.name} (no longer needed)")
            if not CHECK:
                old.unlink()
    terms()
    guide()
    readme()
    if CHECK and stale:
        print("out of date, run  python3 tools/build_docs.py :", *stale, sep="\n  ")
        raise SystemExit(1)
    print(f"docs: {len(MODULES)} topics, {len(LESSONS)} lessons, {len(TERMS)} terms; {len(stale)} files " + ("out of date" if CHECK else "changed"))


if __name__ == "__main__":
    main()
