import csv,json,os,re,pathlib,importlib.util,xml.etree.ElementTree as ET
from collections import Counter,defaultdict
R=pathlib.Path('/home/bhagesh/Documents/code/learn_2'); os.chdir(R)
STORE='../../sync_laptop/2026/ReadingList/Personal/GoldStandard'; DATA=pathlib.Path('/home/bhagesh/Documents/data/OpenAccess')
T=lambda p:list(csv.DictReader(open(p),delimiter='\t'))
cat={r['key']:r for r in T('papers/catalogue.tsv')}
enc=lambda d:d.replace('(','%28').replace(')','%29'); fil={r['key']:r for r in T('papers/files.tsv')}; sets=T('data/datasets.tsv')
REUSE={'CC BY','CC0','CC BY-NC'}
src=open('tools/paper_figure.py').read().rsplit('main()',1)[0]; ns={'__file__':str(R/'tools/paper_figure.py')}; exec(compile(src,'pf','exec'),ns)
mods=[];cur=None
for l in open('papers/plan.txt'):
    l=l.rstrip('\n')
    if not l or l[0]=='#': continue
    if l[0]=='@':
        n,rest=l[1:].split(' ',1); t,img=rest.split('|'); cur=dict(n=n,t=t,img=img,S=[],R=[],F=[]); mods.append(cur); continue
    k,v=l.split(' ',1)
    if k=='S': a,b=v.split('|'); cur['S'].append((a,b.split()))
    elif k in('R!','R?'): a,b=v.split('|'); cur['R'].append((k=='R!',a,b))
    elif k=='F': cur['F']+=v.split()
    elif k=='N': cur.setdefault('N',[]).append(v)
    else: cur[k]=v
err=[];folder=dict(l.rstrip('\n').split('\t') for l in open('papers/modules.tsv'))
for m in mods:
    for _,ks in m['S']: err+=[f"{m['n']} unknown {k}" for k in ks if k not in cat]
    err+=[f"{m['n']} unknown rule {k}" for _,_,k in m['R'] if k not in cat]
    err+=[f"{m['n']} rule marked checked but no text: {k}" for c,_,k in m['R'] if c and not (R/f'papers/text/{k}.txt').exists()]
    figs=[]
    for f in m['F']:
        k,i=f.split(':')
        try:
            lic,fs=ns['figures'](k); h=next((x for x in fs if re.search(rf'(?<![\dS]){i}\b',x['label'])),None)
            if lic not in REUSE: err.append(f"{m['n']} fig {f}: licence {lic}")
            elif not h or not h['url']: err.append(f"{m['n']} fig {f}: no image")
            else: figs.append((k,i,lic,re.sub(r'\s+',' ',h['caption'])))
        except Exception as e: err.append(f"{m['n']} fig {f}: {e}")
    m['figs']=figs
used={k for m in mods for _,ks in m['S'] for k in ks}|{k for m in mods for _,_,k in m['R']}
unused=[k for k in cat if k not in used]
print('errors:',*err,sep='\n  '); print('in catalogue, not in any step:',unused)
done={d.name[:2] for d in pathlib.Path('modules').iterdir() if any(d.glob('*.ipynb')) or any(d.glob('*.Rmd'))}      # a module counts as written once its notebooks are there
shared='| Data set | Modules |\n|---|---|\n'+'\n'.join(f"| `{x['folder']}` | {x['modules'].replace(',',', ')} |" for x in sorted(sets,key=lambda x:-x['modules'].count(',')) if ',' in x['modules'])
def link(k): 
    f=fil[k]
    return f"[{k}]({STORE}/{f['pdf']})" if f['pdf'] else f"[{k}](https://doi.org/{enc(cat[k]['doi'])})\\*"
def short(s,n): 
    s=re.sub(r'\\documentclass.*','',s); s=s if len(s)<=n else s[:n].rsplit(' ',1)[0]+' ...'
    return s.replace('|','/')
c=Counter(f['status'] for f in fil.values()); have=c['pdf']+c['rendered']
reuse=sum(f['licence'] in REUSE and (R/f'papers/xml/{k}.json').exists() for k,f in fil.items())
images=set(p.stem for p in (R/'env/versions').glob('*.txt'))
NOTE={'Klaus2018_Palmieri-IBD_E-MTAB-2967':'; the download step still has to be written','Bismark-test_github':'; the registered address no longer works, find a new one'}
def ondisk(s):
    d=DATA/s['folder']/'data'; fs=[p for p in d.rglob('*') if p.is_file()] if d.exists() else []
    reg=[f for f in T('data/files.tsv') if f['folder']==s['folder']]; got={p.name for p in fs}
    size=sum(p.stat().st_size for p in fs)/1e6; miss=[f['file'] for f in reg if f['file'] not in got]
    slices={'05','06','07','08','24'}&set(s['modules'].split(','))
    extra=s['folder'].split('/')[-1] in('Zook2019_HG002-GIAB_v4.2.1','Zook2020_HG002-HiFi_T2TQ100-v1.1','Fang2021_HCC1395-SEQC2_v1.2.1')
    if not fs: return 'not fetched'+NOTE.get(s['folder'].split('/')[-1],'')
    if miss: return f'partly on disk ({size:.0f} MB), missing: '+', '.join(miss)+(' (the registered address no longer works, find a new one)' if 'barcode_level_layer_map.tsv' in miss else '')
    if extra: return f'truth set on disk ({size:.0f} MB), reads still to be cut from the public BAM'
    return f'on disk ({size:.1f} MB)'
o=[]; w=o.append
nr=sum(1 for m in mods for r in m['R'] if r[0]); nq=sum(1 for m in mods for r in m['R'] if not r[0]); nf=sum(len(m['figs']) for m in mods)
w(f'''# TODO: one learning resource for all bioinformatics methods

State of 2026-12-24. **{len(done)} of {len(mods)} modules written: {', '.join(sorted(done))}.** The others are planned only. This file is generated: edit `papers/plan.txt` or `tools/make_todo.py`, then run `python3 tools/make_todo.py`.

**Goal.** One course that takes each sequencing and bioinformatics method from the biology and the mathematics to a tested analysis on real open data. Every tool and every step rests on its original paper or a gold-standard protocol. Figures come from the papers. Style and layout follow [the statistics course](../learn/README.md), which stays the place for statistics; this course links to it.

## Contents

1. [Where things are](#where-things-are)
2. [State](#state)
3. [Rules for every module](#rules-for-every-module)
4. [Decisions for you](#decisions-for-you)
5. [Order of work](#order-of-work)
6. [The course page](#the-course-page)
7. [Shared data](#shared-data)
8. [Modules](#modules)
9. [Papers to download by hand](#papers-to-download-by-hand)
10. [Not covered yet](#not-covered-yet)

## Where things are

| What | Where |
|---|---|
| Paper PDFs, one folder per module | [GoldStandard]({STORE}/) |
| Paper list with DOI, PMID, PMC | [papers/catalogue.tsv](papers/catalogue.tsv), [papers/references.bib](papers/references.bib) |
| Licence, source and SHA-256 of each PDF | [papers/files.tsv](papers/files.tsv) |
| Data, one folder per data set | `/home/bhagesh/Documents/data/OpenAccess/<technique>/<Author year_content_accession>/` |
| Data register | [data/datasets.tsv](data/datasets.tsv), [data/files.tsv](data/files.tsv) |
| Software, one image per tool family | [env/](env/) |
| Lessons: Jupyter (Python) or R Markdown (R), each with an HTML page | [modules/](modules/) |

## State

| Part | Done | Open |
|---|---|---|
| Papers found and checked (title, first author, year) | {len(cat)} | |
| Papers stored as PDF | {have} ({c['pdf']} original or open copies, {c['rendered']} made from PMC text, without figures) | {c['manual']} need your library access, [listed below](#papers-to-download-by-hand) |
| Papers whose figures may be reused | {reuse} | |
| Figures chosen, licence and image checked | {nf} | placing them |
| Rules read in the paper itself | {nr} | {nq} marked "to check", and every number written later |
| Data sets chosen | {len(sets)} | fetched one module at a time; a first part (1.8 GB) is already on disk |
| Software images built | {len(images)}: {', '.join(sorted(images))} | the others, when their module is built; `reads` and `r` were tested by module 14 |
| Modules written | {len(done)} | {len(mods)-len(done)} |

## Rules for every module

**Steps, in this order.** Finish and test one module before the next one starts.

1. Read the papers of the module. Fetch the missing ones from the list below.
2. **One language per lesson.** Python at the core: Jupyter notebook. R at the core: R Markdown. Never both in one file; a module that needs both gets one lesson for each.
3. **The lesson downloads its own data, in a code cell near the top.** Address and SHA-256 stand in the cell. It skips files that are already there, writes to `/data/<folder>/data/`, and records the source in `provenance.tsv`. No external download script. Ask before anything above 2 GB.
4. **Look at [Shared data](#shared-data) first.** If a data set is already used by another module, use the same folder, the same address and the same checksum.
5. Write `modules/NN_*/Dockerfile` on top of an image from `env/`. `DATA_RW=1 tools/render.sh mNN-<image> <lesson>` runs the lesson in it and writes the HTML page next to it. Nothing is installed on the host. It must run from an empty work folder without manual steps.
6. Write the lesson around the results that were really obtained. **Go easy on the computer:** `tools/run.sh` allows 4 cores and 12 GB, gives way to other programs, and runs at most two course jobs at the same time. Look at the free memory before a larger job, and choose data that fits.
7. Copy the figures: `python3 tools/paper_figure.py get NN <paper> <figure number>`.
8. Check, then tick the boxes.
9. Free the space: `python3 tools/clean_data.py --delete` removes a data set once every module that uses it is finished. It also clears the test results of finished modules in `work/`. **Never clear anything in `OpenAccess/cytometry` or `OpenAccess/Olink`.** The script refuses these two folders.
10. **Push to [GitHub](https://github.com/bhagesh-h/Bioinformatics-v2).** All work goes to the branch `dev`: `tools/push_dev.sh "what is new"`. No other branches. One single pull request from `dev` to `main` is made only when the user asks for it. Large files, data, paper PDFs and paper texts stay in `.gitignore`; the script stops at files above 10 MB. Commit messages and pull requests describe the lesson only: no `Co-Authored-By` line, no mention of an assistant.
11. **README, `docs/` and the web site follow [the statistics course](../learn/README.md) exactly**: README as contents page, topic pages, term pages, guide pages, home page and lesson bar in the same design. After each lesson: `python3 tools/build_docs.py` (topic pages, tables, README lists), new words get a page in `docs/terms/`, `python3 tools/check_docs.py`, and `python3 tools/build_html.py` to look at the site in `html/`. `tools/push_dev.sh` runs the first and the check by itself.

`tools/fetch_data.py`, `tools/slice_data.sh` and `tools/export_bioc_data.R` are not used by any lesson. They only keep addresses and cutting commands that move into the notebooks one by one, and they go when the last one has moved.

**Fixed rules for the form**

- **Every lesson has an HTML page** next to its source, written by `tools/render.sh`, with all figures inside the file. After any change, render it again and look at it.
- **All pages look the same, whether Jupyter or R Markdown:** theme Cosmo, contents floating on the left with the current section marked, code in grey boxes, results in white boxes, no cell numbers. For Jupyter this comes from the template `tools/nbconvert/lesson/`, which `tools/render.sh` applies by itself. For R Markdown it comes from the header of the file: copy it from `modules/14_bulk_rnaseq/14b_counts_to_results.Rmd`. Change one side only together with the other.
- **Headings:** one `#` title, then `##` for each section. The contents are built from the `##` headings.
- **Every figure from a paper has a description, not only a citation.** Three parts: what it shows, panel by panel, with symbols and colours explained; **What to take from it**, in one or two sentences; the source with DOI and licence. Read the full original caption and look at the image before writing. Number the figures within the lesson.
- **The biology section has at least one figure that explains the concept** (the mechanism, the molecule, or how the experiment works), taken from an openly licensed paper. If the module's papers have none, look for a review under CC BY and add it to the collection.
- **Our own plots get a short "What you see".**
- **No notes about our own filing in a lesson.** Do not say where the PDFs are stored or name `papers/catalogue.tsv`. The reference table with DOI links is enough.

**Fixed rules for the language**

- **Simple words, short sentences.** One idea per sentence. Explain a technical term the first time it appears. After a formula, give a small example with numbers.
- **No em dashes.** Use a full stop, a comma, a colon or brackets. Write ranges as "10 to 20". `tools/render.sh` stops if it finds a dash of this kind in a lesson.
- **No AI slop.** No dramatic openings, no praise for the method, no filler ("it is worth noting", "crucially"), no clever closing lines, no "not X, but Y" for effect. If a sentence teaches nothing, delete it.
- **Check the language before a lesson is pushed:** `python3 tools/check_language.py modules/NN_name/lesson.ipynb`. It lists filler words, sentences with more than 32 words, and dashes. Rewrite what it finds, unless it is a technical term ("robust" in statistics) or a list. The script checks only the style. Whether a statement is true is checked against its source.
- **Nothing made up.** Every fact comes from a source that was opened (paper, manual, data page) and is named beside it, or was measured in the lesson itself. If it cannot be checked, leave it out. If only the abstract was read, say so. This also holds for numbers, figure descriptions and reasons ("this is because").

**Each lesson contains**

- Where we are: the question and why it matters
- The biology, in plain words, with at least one explaining figure
- The mathematics: each symbol explained, one small example by hand
- The gold-standard workflow as a table: step, tool, why, main settings, paper
- The analysis with real data, and after each output "What you see"
- What goes wrong: one mistake made on purpose, with its effect
- Best practice and a reporting checklist
- Exercises with solutions
- References with DOI links

**Quality**

- A statement with a number, a threshold or "best" needs a paper that was opened and searched, not remembered. Use `papers/text/` for this.
- Where good papers disagree, say so (for example trimming, module 03; rarefying, module 28).
- Prefer data with a known truth: reference samples, spike-ins, mock communities, simulation.
- State the version of every tool, and the date when a recommendation was checked. Look for newer benchmarks when a module is written.
- Figures: only CC BY, CC0 or CC BY-NC, unchanged, with source and licence below. Author manuscripts (licence "TDM") are for reading only.
- Stored PDFs stay out of the repository. The repository links to the DOI for other readers.

## Decisions for you

- [x] **Format of the lessons.** Jupyter for Python, R Markdown for R, both rendered as HTML. They download their own data.
- [ ] **Languages.** Proposal: the language of the gold-standard tool (R for DESeq2, Python for scanpy), not everything twice.
- [ ] **CC BY-NC figures.** Fine as long as the course is free. If it may ever be sold, they have to go.
- [ ] **Paywalled papers.** {c['manual']} papers need your login at the university library.
- [ ] **Large downloads.** Module 24 about 1 GB of alignments (cut to three chromosomes afterwards).
- [ ] **Order.** See the next section.

## Order of work

- [x] **Pilot: module 14, bulk RNA-seq.** Written and run: 14a reads to counts ([notebook](modules/14_bulk_rnaseq/14a_reads_to_counts.ipynb), [HTML](modules/14_bulk_rnaseq/14a_reads_to_counts.html)), 14b counts to results ([R Markdown](modules/14_bulk_rnaseq/14b_counts_to_results.Rmd), [HTML](modules/14_bulk_rnaseq/14b_counts_to_results.html)). Please say whether form and length suit you.
- [ ] **Wave 1, the base:** 01, 02, 03, 04
- [ ] **Wave 2, expression:** 18, 15, 35, 19, 20, 21, 22
- [ ] **Wave 3, DNA variants:** 05, 06, 07, 12, 13, 11
- [ ] **Next, proteomics first (decided 25 December 2026, right after 13, 11 and 10):** 31, 48
- [ ] **Wave 4, regulation:** 24, 25, 26, 27, 16, 17
- [ ] **Wave 5, genomes and microbes:** 08, 09, 10, 28, 29, 30
- [ ] **Aging clocks (added 26 December 2026), right after module 30:** lesson 26e (DNA methylation), lesson 48c (Olink), and one step in module 49 (nanopore)
- [ ] **Wave 6, small molecules, cells, protein structure, screens:** 32, 33, 34, 23, 37
- [ ] **Wave 7, joining everything:** 36, 38
- [ ] **Wave 8, platforms, imaging, editing:** 39, 40, 49, 41, 42, 43, 44, 45, 46, 47
- [ ] **At the end:** README with reading order, glossary linked to the statistics course, table "which method for which question", link and citation check
- [ ] **Last of all:** the last checks of [the course page](#the-course-page), once every lesson is rendered and tested

Modules that need others first: 35 after 14; 49 after 40; 38 after 24; 09 after 08; 25 is better after 24; 13 after 12; 20 to 22 after 19.

## The course page

The README, `docs/` and the web site exist and grow with every lesson. They follow [the statistics course](../learn/README.md) in structure and design (rule 11).

**What exists**

- [x] Home page with a search field and a switch between reading order and kind of data, written by `tools/build_site.py` from `tools/course.py`.
- [x] A topic page for each module that has a lesson, written by `tools/build_docs.py` from the lessons; term pages in `docs/terms/`; guide pages in `docs/guide/`.
- [x] Lesson pages with links to the home page and to the previous and next lesson, the same for Jupyter and R Markdown.
- [x] `tools/check_docs.py` checks the links and the course map.

**Last checks, once every lesson is done**

- [ ] Every lesson has been run from an empty work folder in its image, without errors.
- [ ] Every module of the plan is on the home page, and the search finds it.
- [ ] The pages are readable on a phone.
- [ ] No paper PDFs and no raw data in `html/`; source and licence below every figure.
- [ ] One pull request from `dev` to `main`, only when the user asks. The site is published from `main` with GitHub Pages (repository setting Pages, source "GitHub Actions").

## Shared data

One folder on disk serves all modules in the row.

{shared}

## Modules

In the lists: a link opens the stored PDF; **\\*** means not stored, the link goes to the publisher. "Checked" means that the statement was found in the text of the paper.
''')
w('| Module | Papers | Stored | Data | Image |\n|---|---|---|---|---|')
prim=defaultdict(list)
for k,r in cat.items(): prim[r['modules'].split(',')[0]].append(k)
allm=defaultdict(list)
for k,r in cat.items():
    for x in r['modules'].split(','): allm[x].append(k)
anchor=lambda s:re.sub(r'[^\w\- ]','',s.lower()).replace(' ','-')
for m in mods:
    ds=[s for s in sets if m['n'] in s['modules'].split(',')]; st=[ondisk(s) for s in ds]
    d='none needed' if not ds else f"{sum(x.startswith('on disk') for x in st)} of {len(ds)} on disk"
    ks=prim[m['n']]
    w(f"| [{m['n']} {m['t']}](#{anchor(m['n']+' '+m['t'])}) | {len(ks)} | {sum(bool(fil[k]['pdf']) for k in ks)} | {d} | {m['img']}{'' if m['img'] in images else ' (to build)'} |")
w('')
for m in mods:
    n=m['n']; w(f"### {n} {m['t']}\n"); w(f"**Question.** {m['Q']}\n"); w(f"**Biology.** {m['B']}\n"); w(f"**Mathematics.** {m['M']}\n")
    w('**Workflow and its sources**\n'); w('| Step | Papers |\n|---|---|')
    for a,ks in m['S']: w(f"| {a} | {', '.join(link(k) for k in ks)} |")
    w('')
    if m['R']:
        w('**Rules to teach**\n')
        for chk,a,k in m['R']: w(f"- {a} ({link(k)}, {'checked' if chk else 'to check'})")
        w('')
    if m['figs']:
        w('**Figures to reuse**\n')
        for k,i,lic,cap in m['figs']: w(f"- {k}, Figure {i} ({lic}): {short(cap,110)}")
        w('')
    ds=[s for s in sets if n in s['modules'].split(',')]
    w('**Data**\n')
    for s in ds: w(f"- `{s['folder']}`: {s['what']}. Source: {s['accession']}. *{ondisk(s)}*")
    if not ds: w('- None of its own.' if n!='01' else '- None of its own; uses the reads of module 03.')
    w('')
    if m.get('N'): w('**Notes**\n'); [w('- '+x) for x in m['N']]; w('')
    w('**To do**\n')
    man=[k for k in prim[n] if not fil[k]['pdf']]
    if man: w(f"- [ ] Fetch by hand: {', '.join(man)}")
    B='- [x]' if n in done else '- [ ]'
    if ds: w(B+' Cell that downloads the data and checks the checksums')
    w(f"{B} {'Test' if m['img'] in images else 'Build and test'} the image `{m['img']}`, module Dockerfile on top")
    w(f"{B} Analysis: {m['X']}")
    w(B+' Lesson: biology with a figure, mathematics, workflow, results, pitfalls, checklist, exercises')
    if any(not r[0] for r in m['R']): w('- [ ] Check the rules marked "to check"')
    w(B+' Figures described, with source and licence; HTML page rendered and looked at; claims checked; clean run from the start\n')
    w(f"<details><summary>All {len(prim[n])} papers of module {n}</summary>\n"); w('| Paper | Title | Journal, year | Role | Stored |\n|---|---|---|---|---|')
    for k in prim[n]:
        r,f=cat[k],fil[k]; stt={'pdf':'PDF','rendered':'text PDF, no figures','manual':'no','xml':'article XML only'}[f['status']]
        lic=f['licence'] if f['licence'] in REUSE else ''
        w(f"| {link(k)} | [{r['title'].replace('|','/')}](https://doi.org/{enc(r['doi'])}) | {r['journal']}, {r['year']} | {r['role']} | {stt}{', '+lic if lic else ''} |")
    oth=[k for k in allm[n] if k not in prim[n]]
    if oth: w(f"\nStored with another module: {', '.join(link(k) for k in oth)}")
    w('\n</details>\n')
w(f'''## Papers to download by hand

These {c['manual']} papers have no open PDF that a program may download. Open the DOI with your library access; where a PMC number is given, the paper can be read free of charge there. Save the file as `<key>.pdf` in the module folder under GoldStandard. A small script to register them (size, checksum, title check) is still to be written.
''')
w('| Key | Module | Title | DOI | Free in PMC |\n|---|---|---|---|---|')
for k,f in fil.items():
    if f['status']=='manual':
        r=cat[k]; pm=f"[{r['pmcid']}](https://pmc.ncbi.nlm.nih.gov/articles/{r['pmcid']}/)" if r['pmcid'] else ''
        w(f"| {k} | {r['modules']} | {r['title'].replace('|','/')} | [{r['doi']}](https://doi.org/{enc(r['doi'])}) | {pm} |")
w(f'''
- [ ] Download the papers above
- [ ] Write `tools/register_pdf.py` for them

Some stored copies are not the final published version: Bray2016, Melsted2021 and Bergen2020 are preprints, Smyth2004 is the author's own copy. Cite the published version and compare any number with it.

## Not covered yet

Candidates for later modules, without papers so far:

- [ ] Ancient DNA
- [ ] Cell-free DNA and minimal residual disease
- [ ] eQTL mapping from raw data (module 13 only uses finished results)
- [ ] Rare-variant burden tests
- [ ] Phosphoproteomics
- [ ] Metatranscriptomics and viromics
- [ ] Imaging-based spatial data (Xenium, MERFISH, CosMx) and spatial proteomics
- [ ] Massively parallel reporter assays and deep mutational scanning
- [ ] Lineage tracing and clonal haematopoiesis
- [ ] Pangenome graphs as a reference
- [ ] Direct RNA sequencing and RNA modifications by nanopore
- [ ] RNA structure (SHAPE)
''')
open('todo.md','w').write('\n'.join(o))
tex=lambda s:re.sub(r'([&%$#_])',r'\\\1',s)
with open('papers/references.bib','w') as b:
    for k,r in cat.items():
        au=' and '.join(x.strip().rstrip('.') for x in r['authors'].split(',') if x.strip())
        b.write(f"@article{{{k},\n  title = {{{{{tex(r['title'])}}}}},\n  author = {{{tex(au)}}},\n  journal = {{{tex(r['journal'])}}},\n  year = {{{r['year']}}},\n  volume = {{{r['volume']}}},\n  pages = {{{r['pages']}}},\n  doi = {{{r['doi']}}}\n}}\n\n")
print(len(o),'blocks',os.path.getsize('todo.md')/1e3,'kB', have, c, reuse, nf, nr, nq)
