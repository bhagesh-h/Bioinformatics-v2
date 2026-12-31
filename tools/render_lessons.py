#!/usr/bin/env python3
"""Turn a finished lesson page into a plain page body for the web site.

tools/build_html.py calls body() for every lesson. The input is the HTML page
next to the lesson in modules/, which already holds every result, so nothing is
run here and nothing but the standard library is needed. Python and R lessons
get the same HTML, so one style sheet (docs/_site.css) serves both:

    <div class="code">      the code of a cell, highlighted
    <pre class="out">       printed text
    <div class="table-wrap"><table>
    <img class="fig">       a figure, saved as <lesson>/1.png, 2.jpg, ...
"""
import base64
import html
import re
import struct

# pandoc (R lessons) and pygments (Python lessons) name the parts of code differently
PANDOC = {"kw": "k", "cf": "k", "cn": "kc", "st": "s", "ch": "s", "vs": "s", "ss": "s", "sc": "se",
          "dv": "m", "fl": "m", "bn": "m", "co": "c1", "do": "c1", "an": "c1", "wa": "c1", "in": "c1"}

COLOURED = set("k kn kc kr kd ow c1 c cm ch s s1 s2 sd sa se si sb m mi mf mh il".split())      # the names docs/_site.css uses

STRING = r"""f?(["'])((?:(?!\1).)+)\1"""
LABELS = {"title": r"(?:set_title\(|suptitle\(|\btitle\s*=\s*|\bmain\s*=\s*|::title\(|\btitle\()\s*(?:main\s*=\s*)?",
          "across": r"(?:set_xlabel\(|\bxlabel\s*=\s*|\bxlab\s*=\s*|\bxlabel\()\s*",
          "up": r"(?:set_ylabel\(|\bylabel\s*=\s*|\bylab\s*=\s*|\bylabel\()\s*"}


def describe_figure(code):
    """Words for a plot, for readers who cannot see it: its own title and axis labels.

    The text below each figure ("What you see") says what it shows."""
    found = {}
    for part, before in LABELS.items():
        texts = [m[1] for m in re.findall(before + STRING, code)]
        texts = [re.sub(r"\s*[=:(,]?\s*(?:\{[^}]*\}|%[.\d]*[a-z]%?)\)?", "", t) for t in texts]   # numbers filled in later
        texts = [re.sub(r"\s+", " ", t.replace("\\n", " ").replace("$", "")).strip(" .,;:") for t in texts]
        found[part] = list(dict.fromkeys(t for t in texts if len(t) > 1))
    title = "; ".join(found["title"])
    words = [f"Figure: {title}." if title else "Figure @@: plot."]      # @@ is filled in by add_sections()
    for part, label in (("across", "Horizontal axis"), ("up", "Vertical axis")):
        if found[part]:
            words.append(f"{label}: {'; '.join(found[part])}.")
    return " ".join(words)


def size(raw):
    """Width and height of a PNG or JPEG file."""
    if raw[:4] == b"\x89PNG":
        return struct.unpack(">II", raw[16:24])
    at = 2
    while at + 9 < len(raw):
        if raw[at] != 0xFF:
            at += 1
            continue
        kind = raw[at + 1]
        if kind == 0xFF:                                        # padding
            at += 1
            continue
        if 0xC0 <= kind <= 0xCF and kind not in (0xC4, 0xC8, 0xCC):
            height, width = struct.unpack(">HH", raw[at + 5:at + 9])
            return width, height
        at += 2 + struct.unpack(">H", raw[at + 2:at + 4])[0]
    raise ValueError("no size found in the picture")


def code_block(inner, pandoc):
    """The code of one cell, without line anchors and with one set of class names."""
    inner = re.sub(r"<a [^>]*></a>|<span></span>", "", inner)
    out, stack = [], []
    for piece in re.split(r"(<span[^>]*>|</span>)", inner):
        if piece.startswith("<span"):
            name = re.search(r'class="([^"]*)"', piece)
            name = name.group(1).split()[0] if name else ""
            name = PANDOC.get(name, "") if pandoc else name if name in COLOURED else ""
            stack.append(bool(name))
            if name:
                out.append(f'<span class="{name}">')
        elif piece == "</span>":
            if stack.pop():
                out.append(piece)
        else:
            out.append(piece)
    return f'<div class="code"><pre>{"".join(out).strip(chr(10))}</pre></div>\n'


def clean_table(table):
    """A pandas or knitr table without its own styling."""
    table = re.sub(r"<colgroup>.*?</colgroup>", "", table, flags=re.S)
    table = re.sub(r'\s(?:border|class|style|align|data-quarto-table-cell-role)="[^"]*"', "", table)
    return f'<div class="table-wrap">{table}</div>'


def keep_own_divs(body):
    """Drop the <div>s of the notebook tools, keep those made here."""
    out, stack = [], []
    for piece in re.split(r"(<div[^>]*>|</div>)", body):
        if piece.startswith("<div"):
            stack.append(piece in ('<div class="code">', '<div class="table-wrap">'))
            if stack[-1]:
                out.append(piece)
        elif piece == "</div>":
            if stack and stack.pop():
                out.append(piece)
        else:
            out.append(piece)
    return "".join(out)


def add_sections(body):
    """Name the section in the description of every plot that has no title."""
    out, section = [], ""
    for piece in re.split(r"(<h[1-3]\b[^>]*>.*?</h[1-3]>)", body, flags=re.S):
        if re.match(r"<h[1-3]\b", piece):
            section = html.unescape(re.sub(r"<[^>]+>|[$\\]", "", piece))
            section = html.escape(re.sub(r"\s+", " ", section).strip())
        out.append(piece.replace('alt="Figure @@:', f'alt="Figure in section {section}:'))
    return "".join(out)


def save_figures(body, folder):
    """Write every picture next to the page and point the page at the file."""
    count, out, last = 0, [], 0
    for m in re.finditer(r'<img\b[^>]*?src="data:image/(png|jpeg|gif);base64,([^"]+)"[^>]*>', body):
        count += 1
        raw = base64.b64decode(m.group(2))
        name = f"{count}.{'jpg' if m.group(1) == 'jpeg' else m.group(1)}"
        folder.mkdir(parents=True, exist_ok=True)
        (folder / name).write_bytes(raw)
        tag = m.group(0)[:m.start(2) - m.start()] + m.group(0)[m.end(2) - m.start():]
        alt = re.search(r'\balt="([^"]*)"', tag)
        alt = alt.group(1) if alt else ""
        if not alt or alt.lower() in ("no description has been provided for this image", "plot", "png"):
            cells = re.findall(r'<div class="code"><pre>(.*?)</pre></div>', body[:m.start()], flags=re.S)
            alt = html.escape(describe_figure(html.unescape(re.sub(r"<[^>]+>", "", cells[-1])))) if cells else ""
        width, height = size(raw)
        out += [body[last:m.start()], f'<img class="fig" src="{folder.name}/{name}" width="{width}" height="{height}" loading="lazy" alt="{alt}">']
        last = m.end()
    return "".join(out) + body[last:]


def body(page, folder):
    """The body of the finished lesson `page`; its pictures are written to `folder`."""
    text = page.read_text(encoding="utf-8")
    text = text[text.index('<div class="toc-content'):text.rindex("</body>")]
    pandoc = '<div class="sourceCode"' in text
    text = re.sub(r"<!--.*?-->|<script\b.*?</script>|<style\b.*?</style>", "", text, flags=re.S)
    text = re.sub(r'<a class="anchor-link"[^>]*>.*?</a>', "", text, flags=re.S)
    if pandoc:
        text = re.sub(r'<div class="sourceCode"[^>]*><pre\b[^>]*><code\b[^>]*>(.*?)</code></pre></div>', lambda m: code_block(m.group(1), pandoc), text, flags=re.S)
    else:
        text = re.sub(r'<div class="highlight[^"]*"><pre>(.*?)</pre>\s*</div>', lambda m: code_block(m.group(1), pandoc), text, flags=re.S)
    text = re.sub(r"(?<!<div class=\"code\">)<pre>(?:<code>)?(.*?)(?:</code>)?</pre>", lambda m: f'<pre class="out">{m.group(1).strip(chr(10)).rstrip()}</pre>\n' if m.group(1).strip() else "", text, flags=re.S)
    text = save_figures(text, folder)
    text = re.sub(r"<table\b.*?</table>", lambda m: clean_table(re.sub(r"</?div[^>]*>", "", m.group(0))), text, flags=re.S)
    text = keep_own_divs(text)
    text = re.sub(r'<h([1-6])\b[^>]*>', r"<h\1>", text)
    return re.sub(r"\n\s*\n\s*(?:\n\s*)+", "\n\n", add_sections(text)).strip() + "\n"
