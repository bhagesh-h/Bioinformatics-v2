#!/usr/bin/env python3
"""Build the course web site in html/: the same site CI publishes.

    html/index.html                   the course map (design in docs/_template.html)
    html/python/<track>/<lesson>.html every Python lesson, already run
    html/r/<track>/<lesson>.html      every R lesson, already run
    html/python/index.html, html/r/index.html   lists of the lessons
    html/contents.html                the README: every topic, term and guide page by title
    html/topics/, html/terms/, html/guide/   every page under docs/, as a web page
    html/figures/, html/logo/         images used by the pages

Every page opens in any browser and needs nothing installed. Links between
pages are rewritten to point at the other pages of the site; links to files
that are not pages (a script, the licence) point at the file on GitHub.

The lesson pages are the finished pages next to each lesson in modules/. The
reading pages are made by pandoc: the one on this computer, or else the one in
the shared R image.

    python3 tools/build_html.py
"""
import html
import os
import posixpath
import re
import shutil
import subprocess

import build_site
import course
from course import ROOT

OUT = ROOT / "html"
REPO_URL = course.REPO + "blob/main/"
PAGE_FOLDERS = ("topics", "terms", "guide")
MODULES = course.modules()
SITE_PAGE = {l.repo: f"{l.lang}/{m.track}/{l.id}.html" for m in MODULES for l in m.lessons}


def reading_pages():
    """(markdown file in the repository, page on the site) for every reading page."""
    out = [("README.md", "contents.html")]
    for folder in PAGE_FOLDERS:
        for md in sorted((ROOT / "docs" / folder).glob("*.md")):
            out.append((f"docs/{folder}/{md.name}", f"{folder}/{md.stem}.html"))
    return out


# ---------------------------------------------------------------- links
def site_path(p):
    """Where a repository file lives on the site, or None if it is not a page."""
    if p in SITE_PAGE:
        return SITE_PAGE[p]
    for ending in (".ipynb", ".Rmd"):
        if p.endswith(".html") and p[:-5] + ending in SITE_PAGE:
            return SITE_PAGE[p[:-5] + ending]
    if p == "README.md":
        return "contents.html"
    m = re.match(r"docs/(topics|terms|guide)/(.+)\.md$", p)
    if m:
        return f"{m.group(1)}/{m.group(2)}.html"
    m = re.match(r"modules/[^/]+/figures/(.+)$", p)
    if m:
        return "figures/" + m.group(1)
    return p[len("docs/"):] if p.startswith("docs/logo/") else None


def rewrite_links(text, source, page):
    """Point every relative href/src in `text` at the right place on the site.

    source: the file's path in the repository (links are relative to it).
    page:   the page's path on the site (new links are made relative to it).
    """
    src_dir = posixpath.dirname(source)
    page_dir = posixpath.dirname(page)

    def fix(m):
        attr, target = m.group(1), m.group(2)
        # skip absolute links, anchors, and pieces of JavaScript ('...'+x+'...')
        if not target or re.match(r"^([a-z]+:|#|//|data:)", target) or re.search(r"['+${}]", target):
            return m.group(0)
        path, _, anchor = target.partition("#")
        repo = posixpath.normpath(posixpath.join(src_dir, path))
        if repo.startswith(".."):
            return m.group(0)
        dest = site_path(repo)
        if dest is None:
            new = REPO_URL + repo
        else:
            new = posixpath.relpath(dest, page_dir or ".")
        if anchor:
            new += "#" + anchor
        return f'{attr}="{new}"'

    return re.sub(r'\b(href|src)="([^"]*)"', fix, text)


# ---------------------------------------------------------------- page chrome
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">\n'
         '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
         '<link href="https://fonts.googleapis.com/css2?family=Courier+Prime:ital,wght@0,400;0,700;1,400'
         '&family=Special+Elite&display=swap" rel="stylesheet">')

# The bar on top of every notebook page: back to the map, the same notebook in
# the other language, and the reading material. Same look as the course map.
BAR_CSS = """<style>
.course-bar{font-family:'Courier Prime','Courier New',monospace; font-size:14px;
  background:#fcfcf9; color:#141414; border-bottom:2px solid #141414;
  padding:10px 16px; display:flex; flex-wrap:wrap; gap:6px 18px; align-items:center;
  position:relative; z-index:10}
.course-bar a{color:#141414; text-decoration:none; border-bottom:1px solid transparent}
.course-bar a:hover{border-bottom-color:#141414}
.course-bar .home{font-family:'Special Elite','Courier Prime',monospace; font-size:16px}
.course-bar .here{background:#141414; color:#fcfcf9; padding:1px 6px}
</style>"""


def bar(page, lesson, module):
    """Links for the bar on a lesson page (all relative to `page`)."""
    rel = lambda p: posixpath.relpath(p, posixpath.dirname(page))
    order = [(l, m) for m in MODULES for l in m.lessons]
    i = [l.key for l, _ in order].index(lesson.key)
    near = [f'<a href="{rel(SITE_PAGE[order[j][0].repo])}">{word} {order[j][0].key}</a>'
            for j, word in ((i - 1, "Previous:"), (i + 1, "Next:")) if 0 <= j < len(order)]
    return (f'<nav class="course-bar" aria-label="Course">'
            f'<a class="home" href="{rel("index.html")}">Bioinformatics, one method at a time</a>'
            f'<span class="here">{lesson.key} / {"R" if lesson.lang == "r" else "Python"}</span>'
            f'<a href="{rel("topics/" + module.topic + ".html")}">The topic in short</a>'
            f'<a href="{rel("contents.html")}">All topics and terms</a>' + "".join(near) + "</nav>")


# A plain page (reading material, notebook lists) in the course map's design.
PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} | Bioinformatics, one method at a time</title>
<link rel="icon" type="image/png" href="{base}logo/favicon.png">
{fonts}
{mathjax}
<style>
:root{{--paper:#fcfcf9; --ink:#141414; --ink2:#3c3c3a; --grey:#7c7c78; --hair:rgba(20,20,20,.28);
  color-scheme:light}}
*{{box-sizing:border-box}}
html,body{{margin:0;padding:0}}
body{{color:var(--ink); background:var(--paper);
  font-family:'Courier Prime','Courier New',ui-monospace,monospace; line-height:1.6}}
.wrap{{max-width:900px; margin:0 auto; padding:0 16px}}
header{{display:flex; flex-wrap:wrap; align-items:center; gap:10px 22px; padding:22px 0 14px;
  border-bottom:2px solid var(--ink)}}
header .home{{display:flex; align-items:center; gap:12px; color:var(--ink); text-decoration:none;
  font-family:'Special Elite','Courier Prime',monospace; font-size:22px; line-height:1.1}}
header img{{width:46px; height:auto; transform:rotate(-2.2deg); mix-blend-mode:multiply}}
header nav{{display:flex; flex-wrap:wrap; gap:4px 16px; font-size:14px}}
header nav a{{color:var(--ink); text-decoration:none; border-bottom:1px solid transparent}}
header nav a:hover, header nav a[aria-current]{{border-bottom-color:var(--ink)}}
main{{padding:10px 0 60px; overflow-wrap:break-word}}
h1{{font-family:'Special Elite','Courier Prime',monospace; font-weight:400; font-size:34px;
  line-height:1.1; margin:26px 0 12px}}
h2{{font-size:21px; margin:38px 0 10px; padding-bottom:4px; border-bottom:1.5px solid var(--ink)}}
h3{{font-size:17px; margin:28px 0 8px}}
h4{{font-size:15px; margin:22px 0 6px}}
a{{color:var(--ink)}}
code{{font-family:inherit; background:rgba(0,0,0,.07); padding:0 4px}}
pre{{background:#fff; border:1px solid var(--hair); padding:10px 12px; overflow-x:auto}}
pre code{{background:none; padding:0}}
blockquote{{margin:14px 0; padding:2px 16px; border-left:3px solid var(--ink); color:var(--ink2)}}
img{{max-width:100%; height:auto; background:#fff}}
.table-wrap{{overflow-x:auto}}
table{{border-collapse:collapse; margin:14px 0; font-size:14px}}
th,td{{border-bottom:1px solid var(--hair); padding:5px 10px 5px 0; text-align:left; vertical-align:top}}
th{{border-bottom:1.5px solid var(--ink)}}
mjx-container[display="true"]{{overflow-x:auto; overflow-y:hidden}}
ol.nbs{{list-style:none; margin:0; padding:0}}
ol.nbs li{{display:flex; gap:14px; padding:7px 0; border-bottom:1px solid var(--hair)}}
ol.nbs .key{{min-width:2.8em; font-weight:700}}
ol.nbs a{{text-decoration:none}}
ol.nbs a:hover{{text-decoration:underline; text-underline-offset:3px}}
footer{{border-top:2px solid var(--ink); padding:16px 0 50px; font-size:13.5px; color:var(--ink2)}}
</style>
</head>
<body>
<div class="wrap">
<header>
  <a class="home" href="{base}index.html"><img src="{base}logo/logo-photocopy.png" alt="">Bioinformatics, one method at a time</a>
  <nav aria-label="Course">{nav}</nav>
</header>
<main>
{body}
</main>
<footer>Released under the GNU General Public License v3.0.
  <a href="https://github.com/bhagesh-h/Bioinformatics-v2/">Source on GitHub</a></footer>
</div>
</body>
</html>
"""

MATHJAX = """<script>window.MathJax={tex:{inlineMath:[['$','$'],['\\\\(','\\\\)']],
displayMath:[['$$','$$'],['\\\\[','\\\\]']]}};</script>
<script defer src="https://cdn.jsdelivr.net/npm/mathjax@3.2.2/es5/tex-chtml.js"></script>"""


def plain_page(page, title, body, math=False):
    base = posixpath.relpath(".", posixpath.dirname(page) or ".") + "/"
    base = "" if base == "./" else base
    items = [("index.html", "Home"), ("contents.html", "All topics and terms"),
             ("python/index.html", "Python lessons"), ("r/index.html", "R lessons"),
             ("guide/how-to-study.html", "How to study")]
    nav = " ".join(f'<a href="{base}{href}"' + (' aria-current="page"' if href == page else "")
                   + f">{name}</a>" for href, name in items)
    out = OUT / page
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(PAGE.format(title=html.escape(title), base=base, fonts=FONTS,
                               mathjax=MATHJAX if math else "", nav=nav, body=body),
                   encoding="utf-8")


# ---------------------------------------------------------------- lessons
def build_lessons():
    "Copy every finished lesson page and put the course bar on top."
    for m in MODULES:
        for l in m.lessons:
            page = SITE_PAGE[l.repo]
            text = l.page.read_text(encoding="utf-8")
            text = text.replace("</head>", FONTS + "\n" + BAR_CSS + "\n</head>", 1)
            text = re.sub(r"(<body[^>]*>)", lambda found: found.group(1) + bar(page, l, m), text, count=1)
            (OUT / page).parent.mkdir(parents=True, exist_ok=True)
            (OUT / page).write_text(text, encoding="utf-8")


def write_list(lang):
    name = "Python" if lang == "python" else "R"
    parts, count = [], 0
    for track, heading in course.TRACKS:
        found = [l for m in MODULES if m.track == track for l in m.lessons if l.lang == lang]
        count += len(found)
        if found:
            parts.append(f'<h2>{html.escape(heading)}</h2>\n<ol class="nbs">\n' + "\n".join(
                f'<li><span class="key">{l.key}</span><a href="{track}/{l.id}.html">{html.escape(l.title)}</a></li>' for l in found) + "\n</ol>")
    body = (f"<h1>{name} lessons</h1>\n<p>Every lesson of the course in {name}, already run: the full text, code, tables "
            f'and figures. {count} lessons, listed by track. The <a href="../index.html">course map</a> gives the reading order.</p>\n' + "\n".join(parts))
    plain_page(f"{lang}/index.html", f"{name} lessons", body)
    return count


# ---------------------------------------------------------------- reading
def pandoc(pages, folder):
    command = "while IFS=$'\\t' read -r md out; do pandoc -f gfm+tex_math_dollars+footnotes -t html --mathjax --wrap=none -o \"$out\" \"$md\"; done < html/.pandoc/list.txt"
    (folder / "list.txt").write_text("".join(f"{md}\thtml/.pandoc/{i}.html\n" for i, (md, _) in enumerate(pages)))
    if shutil.which("pandoc"):
        subprocess.run(["bash", "-c", command], cwd=ROOT, check=True)
    else:
        subprocess.run(["docker", "run", "--rm", "--cpus", "1", "--memory", "2g", "--user", f"{os.getuid()}:{os.getgid()}", "-e", "HOME=/tmp",
                        "-v", f"{ROOT}:/course", "-w", "/course", "goldstandard/r:1.0", "bash", "-c", command], check=True)


def build_reading():
    """Render the README and every docs/ page with pandoc."""
    folder = OUT / ".pandoc"
    folder.mkdir(parents=True, exist_ok=True)
    pages = reading_pages()
    pandoc(pages, folder)
    figures = set()
    for i, (md, page) in enumerate(pages):
        body = (folder / f"{i}.html").read_text(encoding="utf-8")
        figures |= {posixpath.normpath(posixpath.join(posixpath.dirname(md), f)) for f in re.findall(r'src="([^"]*/figures/[^"]+)"', body)}
        body = rewrite_links(body, md, page)
        body = body.replace("<table>", '<div class="table-wrap"><table>').replace("</table>", "</table></div>")
        title = (ROOT / md).read_text(encoding="utf-8").split("\n", 1)[0].lstrip("# ").strip()
        if md == "README.md":
            title = "All topics and terms"
            body = re.sub(r"<h1[^>]*>.*?</h1>", "<h1>All topics and terms</h1>", body, count=1, flags=re.S)
        plain_page(page, re.sub(r"<[^>]+>", "", title), body, math=True)
    shutil.rmtree(folder)
    for figure in figures:
        (OUT / site_path(figure)).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(ROOT / figure, OUT / site_path(figure))
    return len(pages)


def main():
    shutil.rmtree(OUT, ignore_errors=True)
    OUT.mkdir()
    build_lessons()
    print(f"lessons: {write_list('python')} Python, {write_list('r')} R")
    shutil.copytree(ROOT / "docs/logo", OUT / "logo")
    print(f"reading: {build_reading()} pages")
    build_site.write(OUT / "index.html")
    (OUT / ".nojekyll").write_text("")
    print("Open html/index.html in your browser.")


if __name__ == "__main__":
    main()
