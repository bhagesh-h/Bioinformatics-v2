#!/usr/bin/env python3
"""Build the course web site in html/: the same site CI publishes.

    html/index.html                   the course map (design in docs/_template.html)
    html/python/<track>/<lesson>.html every Python lesson, already run
    html/r/<track>/<lesson>.html      every R lesson, already run
    html/python/index.html, html/r/index.html   lists of the lessons
    html/contents.html                the README: every topic, term and guide page by title
    html/topics/, html/terms/, html/guide/   every page under docs/, as a web page
    html/vendor/                      the fonts and MathJax, downloaded once
    html/figures/, html/logo/         images used by the pages

Every page opens in any browser and needs nothing installed. Links between
pages are rewritten to point at the other pages of the site; links to files
that are not pages (a script, the licence) point at the file on GitHub.

The lesson pages come from the finished pages next to each lesson in modules/:
tools/render_lessons.py turns both languages into the same plain HTML, and
docs/_site.css gives every page one look. The reading pages are made by pandoc:
the one on this computer, or else the one in the shared R image.

    python3 tools/build_html.py
"""
import base64
import collections
import hashlib
import html
import io
import json
import os
import posixpath
import re
import shutil
import subprocess
import tarfile
import unicodedata
import urllib.request

import build_site
import course
import render_lessons
from build_docs import TERMS
from course import NAME, ROOT, SITE

OUT = ROOT / "html"
REPO_URL = course.REPO + "blob/main/"
PAGE_FOLDERS = ("topics", "terms", "guide")
MODULES = course.modules()
LESSONS = {l.id: l for m in MODULES for l in m.lessons}
SITE_PAGE = {l.repo: f"{l.lang}/{m.track}/{l.id}.html" for m in MODULES for l in m.lessons}
LANGS = {"python": "Python", "r": "R"}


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
        if attr == "src" and re.fullmatch(r"\w+/\d+\.(png|jpg|gif)", target):
            return m.group(0)                       # a figure of a lesson, saved next to its page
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
# The fonts and the formula program (MathJax) are part of the site, so a page asks
# no other server for anything. They are downloaded once, at these versions, and
# compared with the checksum the npm registry gives for each package.
NPM = "https://registry.npmjs.org/"
VENDOR = [
    ("mathjax", "mathjax/-/mathjax-3.2.2.tgz",
     "Bt+SSVU8eBG27zChVewOicYs7Xsdt40qm4+UpHyX7k0/O9NliPc+x77k1/FEsPsjKPZGJvtRZM1vO+geW0OhGw==",
     r"LICENSE|es5/tex-chtml\.js|es5/input/tex/extensions/\w+\.js|es5/output/chtml/fonts/woff-v2/\w+(-\w+)?\.woff"),
    ("courier-prime", "@fontsource/courier-prime/-/courier-prime-5.2.5.tgz",
     "je73pcLzFavKXNPBZP07paiTqK3DS5wUl3JDpcsxrBbVGtznK975WwEIZ+Bd8zC2eCebPJVkddJAY8qQMv2TBQ==",
     r"LICENSE|(400|400-italic|700)\.css|files/[\w-]+-(400-normal|400-italic|700-normal)\.woff2"),
    ("special-elite", "@fontsource/special-elite/-/special-elite-5.2.5.tgz",
     "QsRlePOb2e6JEwuqZMv76TXiV0nkiCNgiy8LmOTAnhQ2ni5eC1BtTpvsyKeVQ3PZr7ib1N6TsIqAuNc+V9gILQ==",
     r"LICENSE|400\.css|files/[\w-]+\.woff2"),
]


def build_vendor():
    """html/vendor/: MathJax, the two fonts, and fonts.css. Kept between builds."""
    done, versions = OUT / "vendor" / "versions.txt", "".join(f"{path}\n" for _, path, _, _ in VENDOR)
    if done.exists() and done.read_text() == versions:
        return
    shutil.rmtree(OUT / "vendor", ignore_errors=True)
    css = ""
    for name, path, checksum, wanted in VENDOR:
        with urllib.request.urlopen(NPM + path, timeout=120) as answer:
            data = answer.read()
        if base64.b64encode(hashlib.sha512(data).digest()).decode() != checksum:
            raise SystemExit(f"{path}: the download does not match its checksum")
        with tarfile.open(fileobj=io.BytesIO(data)) as package:
            for member in package:
                inside = member.name.removeprefix("package/")
                if not member.isfile() or not re.fullmatch(wanted, inside):
                    continue
                content = package.extractfile(member).read()
                if inside.endswith(".css"):         # the .woff copies are for very old browsers
                    text = re.sub(r",\s*url\([^)]*\.woff\) format\('woff'\)", "", content.decode())
                    css += text.replace("url(./", f"url({name}/") + "\n"
                    continue
                file = OUT / "vendor" / name / inside
                file.parent.mkdir(parents=True, exist_ok=True)
                file.write_bytes(content)
    (OUT / "vendor" / "fonts.css").write_text(css, encoding="utf-8")
    done.write_text(versions)


NODES = {n["id"]: n for n in build_site.collect()["nodes"]}
NODE_OF = {n["key"]: n for n in NODES.values()}


# A plain page (reading material, notebook lists) in the course map's design.
PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} | Bioinformatics, one method at a time</title>
{about}
<link rel="icon" type="image/png" href="{base}logo/favicon.png">
<link rel="stylesheet" href="{base}vendor/fonts.css">
{mathjax}
<link rel="stylesheet" href="{base}site.css">
<script defer src="{base}site.js"></script>
</head>
<body{data}>
<div class="wrap">
<header>
  <a class="home" href="{base}index.html"><img src="{base}logo/logo-photocopy.png" alt="">Bioinformatics, one method at a time</a>
  <nav aria-label="Course">{nav}</nav>
  <form class="search" action="{base}index.html" role="search"><input type="search" name="q"
    placeholder="Search the course..." aria-label="Search the course"></form>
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

# Formulas are sized to match the text, so they wait until the text font is there.
MATHJAX = """<script>window.MathJax={tex:{inlineMath:[['$','$'],['\\\\(','\\\\)']],
displayMath:[['$$','$$'],['\\\\[','\\\\]']]},
startup:{pageReady:()=>document.fonts.load('16px "Courier Prime"').catch(()=>0)
.then(()=>MathJax.startup.defaultPageReady())}};</script>
<script defer src="BASEvendor/mathjax/es5/tex-chtml.js"></script>"""


ABOUT = "The analysis of sequencing, proteomics and imaging data, in Python and R: every lesson can be read or run."


def first_words(body, limit=170):
    """The first real paragraph of a page as plain text, for search engines and link previews."""
    for p in re.findall(r"<p>(.*?)</p>", body, flags=re.S):
        text = re.sub(r"<[^>]+>", "", re.sub(r"^\s*<strong>In words\.</strong>|<sup>.*?</sup>", "", p))
        text = re.sub(r"\\\((.+?)\\\)|\$([^$]+)\$", lambda m: build_site.plain_math(m.group(1) or m.group(2)),
                      html.unescape(text), flags=re.S)
        text = " ".join(text.split())
        whole = text.endswith((".", "?", "!", ")")) and not re.search(r"\\|\^[a-z]", text)
        if len(text) > 40 and whole and not text.startswith(("Notebook", "Previous:", "All lessons in one list")):
            return text if len(text) <= limit else text[:limit].rsplit(" ", 1)[0].rstrip(",;:.") + " ..."
    return ABOUT


def head_about(page, title, text):
    """Description, address and link preview of a page."""
    title, text = html.escape(title), html.escape(text)
    return (f'<meta name="description" content="{text}">\n<link rel="canonical" href="{SITE}{page}">\n'
            f'<meta property="og:title" content="{title}">\n<meta property="og:description" content="{text}">\n'
            f'<meta property="og:type" content="article">\n<meta property="og:url" content="{SITE}{page}">\n'
            f'<meta property="og:site_name" content="{NAME}">\n'
            f'<meta property="og:image" content="{SITE}logo/logo-photocopy.png">\n'
            '<meta name="twitter:card" content="summary">')


def plain_page(page, title, body, math=False, section=None, data="", about=None):
    """Write one page. `section` is the menu entry to mark when it is not the page itself;
    `data` is extra attributes of <body> for docs/_site.js; `about` describes the page."""
    base = posixpath.relpath(".", posixpath.dirname(page) or ".") + "/"
    base = "" if base == "./" else base
    if page == "404.html":                  # shown at any address, so its links start at the top
        base = SITE.split("github.io")[1]
        about = '<meta name="robots" content="noindex">'
    else:
        about = head_about(page, title, about or first_words(body))
    items = [("index.html", "Lessons"), ("contents.html", "Topics and terms"),
             ("guide/how-to-study.html", "How to study")]
    nav = " ".join(f'<a href="{base}{href}"' + (' aria-current="page"' if href == (section or page) else "")
                   + f">{name}</a>" for href, name in items)
    out = OUT / page
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(PAGE.format(title=html.escape(title), about=about, base=base,
                               mathjax=MATHJAX.replace("BASE", base) if math else "", nav=nav, body=body, data=data),
                   encoding="utf-8")


# ---------------------------------------------------------------- links to lessons and terms
def link_lessons(body, address):
    """Turn "lesson 36a" and "lessons 13a and 13b" in the running text into links.

    address(node) gives the link for a lesson, relative to the page."""
    def one(m):
        node = NODE_OF.get(m.group(0))
        return f'<a href="{address(node)}" title="{html.escape(node["title"])}">{m.group(0)}</a>' if node else m.group(0)

    def mention(m):
        return m.group(1) + re.sub(r"\d\d[a-z]?\b", one, m.group(2))

    def code(m):                            # a lesson named by its file: 14b_counts_to_results.Rmd
        node = NODES.get(m.group(1))
        return f'<a href="{address(node)}">{node["key"]} \u00b7 {node["title"]}</a>' if node else m.group(0)

    out, inside = [], 0
    for piece in re.split(r"(<[^>]+>)", re.sub(r"<code>(\d\d[a-z]?_\w+)(?:\.(?:Rmd|ipynb))?</code>", code, body)):
        if piece.startswith("<"):
            tag = re.match(r"</?(\w+)", piece)
            if tag and tag.group(1) in ("a", "code", "pre", "h1", "h2", "h3"):
                inside += -1 if piece.startswith("</") else 1
        elif not inside:
            piece = re.sub(r"\b([Ll]essons?\s+)(\d\d[a-z]?\b(?:(?:,| and|, and| or| to)\s+\d\d[a-z]\b)*)", mention, piece)
        out.append(piece)
    return "".join(out)


# Words that also have an everyday meaning: a lesson links them only in these forms, or not at all.
NARROW = {
    "read": [], "library": [], "peak": [], "background": [], "enrichment": [], "gate": [], "workflow": [], "reproducibility": [],
    "identification-confidence": [], "distance-matrix": ["distance matrix"], "sequence-profile": ["sequence profile", "profile HMM"],
    "base-quality": ["base quality", "base qualities"], "batch-effect": ["batch effect"], "k-mer": ["k-mer"], "bam-and-sam": ["BAM file"],
    "cell-type-annotation": ["cell type annotation"], "permutation-test": ["permutation test"], "neighbour-graph": ["neighbour graph"],
    "fasta-and-fastq": ["FASTQ"], "isotope-pattern": ["isotope pattern"], "phosphorylation": ["phosphorylation"],
    "epigenetic-clock": ["epigenetic clock"], "mutational-signature": ["mutational signature"], "variant-calling": ["variant calling", "variant caller"],
    "strand-bias": ["strand bias"], "transitions-and-transversions": ["transitions and transversions"], "random-forest": ["random forest"],
}


def term_pattern(term):
    if term.slug not in NARROW:
        return term.pattern
    words = "|".join(re.escape(w).replace(r"\ ", r"\s+") for w in NARROW[term.slug])
    return re.compile(rf"(?<![\w/-])((?:{words})s?)(?![\w/-])", re.I) if words else None


def link_terms(body, folder):
    """Link the first use of every term in the running text to its page."""
    skip = ("a", "code", "pre", "h1", "h2", "h3", "h4", "em", "summary", "table", "span")
    pieces, plain, depth = re.split(r"(<[^>]+>)", body), [], 0
    for i, piece in enumerate(pieces):
        if piece.startswith("<"):
            tag = re.match(r"</?(\w+)", piece)
            if tag and tag.group(1) in skip:
                depth += -1 if piece.startswith("</") else 1
        elif not depth and piece.strip():
            plain.append(i)
    for term in sorted(TERMS, key=lambda t: -len(t.title)):
        pattern = term_pattern(term)
        for i in plain if pattern else ():
            formulas = [m.span() for m in re.finditer(r"\$\$.*?\$\$|\$[^$\n]*\$|\x01.*?\x02", pieces[i], re.S)]
            m = next((m for m in pattern.finditer(pieces[i]) if not any(a < m.end() and m.start() < b for a, b in formulas)), None)
            if m:                           # \x01 and \x02 mark links made here, so that no link lands in another
                pieces[i] = f'{pieces[i][:m.start()]}\x01<a href="{folder}{term.slug}.html">{m.group(1)}</a>\x02{pieces[i][m.end():]}'
                break
    return re.sub("[\x01\x02]", "", "".join(pieces))


# ---------------------------------------------------------------- lessons
def add_contents(body):
    """Give every section an address and return (body, "On this page" list)."""
    used, entries = set(), []

    def number(m):
        level, inner = m.group(1), m.group(3)
        text = html.unescape(re.sub(r"<[^>]+>", "", inner)).strip()
        name = base = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-") or "section"
        n = 2
        while name in used:
            name, n = f"{base}-{n}", n + 1
        used.add(name)
        entries.append((level, name, re.sub(r"</?a\b[^>]*>", "", inner).strip()))
        return f'<h{level} id="{name}">{inner}</h{level}>'

    body = re.sub(r"<h([23])\b([^>]*)>(.*?)</h\1>", number, body, flags=re.S)
    rows = "".join(f'<li class="l{level}"><a href="#{name}">{text}</a></li>' for level, name, text in entries)
    return body, (f'<details class="toc" id="toc"><summary>On this page</summary>'
                  f'<nav aria-label="On this page"><ol>{rows}</ol></nav></details>\n')


def lesson_page(module, lesson):
    """One lesson: its text and results, the list of its sections, and the links around it."""
    page = SITE_PAGE[lesson.repo]
    body = render_lessons.body(lesson.page, (OUT / page).with_suffix(""))
    body = rewrite_links(body, lesson.repo, page)
    # one main title per page
    first, *rest = re.split(r"(?=<h1)", body)[1:]
    body = first + "".join(re.sub(r"(</?)h1", r"\1h2", part) for part in rest)
    body = link_lessons(body, lambda n: posixpath.relpath(f'{n["lang"]}/{n["track"]}/{n["id"]}.html', posixpath.dirname(page)))
    body = link_terms(body, "../../terms/")
    body, contents = add_contents(body)
    body = body.replace("</h1>", "</h1>\n" + contents, 1)
    name = LANGS[lesson.lang]
    bar = (f'<div class="nbbar"><span class="lang"><span aria-current="page">{name}</span></span>'
           f'<a href="../../topics/{module.topic}.html">The maths</a>'
           '<button type="button" id="toggle-code" hidden>Hide the code</button></div>\n')
    about = f"A worked lesson in {name}"
    for i, item in enumerate(NODES[lesson.id]["learn"]):        # as many steps as fit
        item = html.unescape(item)
        if len(about) + len(item) > 170:
            break
        about += (": " if i == 0 else " " if about.endswith("?") else "; ") + item
    done = ('\n<p class="done" id="done" hidden><span aria-live="polite"></span>'
            '<button type="button">Mark as read</button>'
            f'<a href="{REPO_URL}{lesson.repo}">The {"notebook" if lesson.lang == "python" else "R Markdown"} file</a></p>')
    plain_page(page, f"{lesson.key} {lesson.title} ({name})", bar + body + done, math=True, section="index.html",
               data=f' data-module="{lesson.id}" data-lang="{lesson.lang}"', about=about + ("" if about.endswith("?") else "."))


def build_lessons():
    for lang in LANGS:
        shutil.rmtree(OUT / lang, ignore_errors=True)
    for module in MODULES:
        for lesson in module.lessons:
            lesson_page(module, lesson)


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
    plain_page(f"{lang}/index.html", f"{name} lessons", body, section="index.html")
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
    for old in PAGE_FOLDERS + ("figures",):         # no pages left over from an older build
        shutil.rmtree(OUT / old, ignore_errors=True)
    pages = reading_pages()
    pandoc(pages, folder)
    figures = set()
    for i, (md, page) in enumerate(pages):
        body = (folder / f"{i}.html").read_text(encoding="utf-8")
        figures |= {posixpath.normpath(posixpath.join(posixpath.dirname(md), f)) for f in re.findall(r'src="([^"]*/figures/[^"]+)"', body)}
        body = rewrite_links(body, md, page)
        if page.startswith("terms/"):               # "lesson `36a`" leads to the lesson in the list of the home page
            body = re.sub(r"<code>(\d\d[a-z]?)</code>", lambda m: f'<a href="../index.html#{m.group(1)}" title="{html.escape(NODE_OF[m.group(1)]["title"])}">{m.group(1)}</a>' if m.group(1) in NODE_OF else m.group(0), body)
        body = body.replace("<table>", '<div class="table-wrap"><table>').replace("</table>", "</table></div>")
        title = (ROOT / md).read_text(encoding="utf-8").split("\n", 1)[0].lstrip("# ").strip()
        if md == "README.md":
            title = "All topics and terms"
            body = re.sub(r"<h1[^>]*>.*?</h1>", "<h1>All topics and terms</h1>", body, count=1, flags=re.S)
            # the README tells GitHub readers where the site is; here they are on it
            body = body.replace("</h1>", '</h1>\n<p>All lessons in one list: <a href="python/index.html">Python</a>, '
                                '<a href="r/index.html">R</a>.</p>', 1)
            body = re.sub(r'\s*<strong>Read it online:</strong>.*?(?=</p>)', "", body, count=1, flags=re.S)
        plain_page(page, re.sub(r"<[^>]+>", "", title), body, math=True)
    shutil.rmtree(folder)
    for figure in figures:
        (OUT / site_path(figure)).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(ROOT / figure, OUT / site_path(figure))
    return len(pages)


# ---------------------------------------------------------------- search
def simple(text):
    """Text as the search compares it: small letters, no accents or signs, one
    spelling for -ise/-ize, no plural s. docs/_template.html does the same to
    what the reader types; keep the two in step."""
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode().lower()
    words = re.sub(r"[^a-z0-9]+", " ", text).split()
    words = [re.sub(r"is(ation|ed|e|ing|er)$", r"iz\1", w) for w in words]
    return " ".join(re.sub(r"(?<=[a-z]{3})(?<!s)s$", "", w) for w in words)


def page_text(page):
    """(headings, all words) of a finished page, without its code, menus and formulas."""
    text = (OUT / page).read_text(encoding="utf-8").split("<main>")[1].split("</main>")[0]
    text = re.sub(r'<div class="code">.*?</div>|<pre class="out">.*?</pre>|<details class="toc".*?</details>'
                  r'|<div class="nbbar">.*?</div>|\$\$.*?\$\$|\\\[.*?\\\]', " ", text, flags=re.S)
    # short formulas as words, so that a search for EC50 or R2 finds them
    text = re.sub(r"\$([^$<]{1,60})\$|\\\((.{1,60}?)\\\)",
                  lambda m: build_site.plain_math(html.unescape(m.group(1) or m.group(2))), text)
    strip = lambda h: html.unescape(re.sub(r"<[^>]+>", " ", h))
    heads = " ".join(strip(h) for h in re.findall(r"<h[23]\b[^>]*>(.*?)</h[23]>", text, flags=re.S))
    return heads, strip(re.split('<h2 id="(?:sources|references)">', text)[0])


def build_search():
    """html/search.js: the words of every term, topic, guide page and lesson."""
    entries = []
    for md, page in reading_pages():
        if page == "contents.html":
            continue
        title = (ROOT / md).read_text(encoding="utf-8").split("\n", 1)[0].lstrip("# ").strip()
        heads, words = page_text(page)
        if not page.startswith("terms/"):
            entries.append(["page", title, page, simple(heads), simple(words)])
        else:
            entries.append(["term", title, page, "", simple(words)])
    for n in NODES.values():
        heads, words = page_text(f'{n["lang"]}/{n["track"]}/{n["id"]}.html')
        entries.append(["module", html.unescape(n["title"]), n["id"], simple(heads), simple(words)])
    # keep each word once per page, and drop words that are on most pages
    count = collections.Counter(w for e in entries for w in set(e[4].split()))
    common = {w for w, c in count.items() if c > 0.6 * len(entries)}
    for e in entries:
        e[3] = " ".join(dict.fromkeys(e[3].split())) if e[0] == "module" else e[3]
        e[4] = " ".join(sorted(w for w in set(e[4].split()) - common if len(w) > 1 and not w.isdigit()))
    (OUT / "search.js").write_text("window.SEARCH=" + json.dumps(entries, separators=(",", ":")) + ";\n",
                                   encoding="utf-8")
    print(f"search: {len(entries)} pages, {(OUT / 'search.js').stat().st_size // 1024} KB")


# ---------------------------------------------------------------- the rest
def build_extras():
    """The page for a wrong address, and the list of all pages for search engines."""
    base = SITE.split("github.io")[1]
    plain_page("404.html", "Page not found", f"""<h1>This page does not exist</h1>
<p>The link may be old, or the address may have a typing error. Search for the topic above, or go to
<a href="{base}index.html">all lessons</a> or <a href="{base}contents.html">all topics and terms</a>.</p>""")
    pages = sorted(p.relative_to(OUT).as_posix() for p in OUT.rglob("*.html") if p.name != "404.html")
    rows = "".join(f"<url><loc>{SITE}{'' if p == 'index.html' else p}</loc></url>\n" for p in pages)
    (OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns='
                                     f'"http://www.sitemaps.org/schemas/sitemap/0.9">\n{rows}</urlset>\n')


def main():
    OUT.mkdir(exist_ok=True)
    build_vendor()
    build_lessons()
    print(f"lessons: {write_list('python')} Python, {write_list('r')} R")
    print(f"reading: {build_reading()} pages")
    shutil.rmtree(OUT / "logo", ignore_errors=True)
    shutil.copytree(ROOT / "docs/logo", OUT / "logo")
    for name in ("site.css", "site.js"):
        shutil.copyfile(ROOT / "docs" / f"_{name}", OUT / name)
    build_site.write(OUT / "index.html")
    build_search()
    build_extras()
    (OUT / ".nojekyll").write_text("")
    print("Open html/index.html in your browser.")


if __name__ == "__main__":
    main()
