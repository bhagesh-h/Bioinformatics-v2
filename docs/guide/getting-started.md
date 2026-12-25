# Getting started

You need to know a little Python or R to change the code. You do not need it to
read the lessons.

**Read it online:** <https://bhagesh-h.github.io/Bioinformatics-v2/>. Every
lesson is there, already run, with nothing to install. To run and change the
code yourself, follow the three steps below.

## Three steps

1. **Install Docker**: Docker Desktop from <https://www.docker.com/products/docker-desktop/>,
   or Docker Engine on Linux. It is the only thing you install.
2. **Download this course**: on GitHub press **Code**, then **Download ZIP**,
   and unzip it.
3. **Open a terminal in the course folder and run a lesson:**

   ```bash
   bash start.sh          # the list of all lessons
   bash start.sh 14b      # run lesson 14b and open its page
   ```

The first start of a lesson takes longer, because the software is set up and the
data are downloaded. The data go into the folder `course_data` in your home
folder. To use another folder, set `GOLDSTANDARD_DATA`.

## Opening a terminal in the course folder

| System | How |
|---|---|
| macOS | Open **Terminal**, type `cd ` (with a space), drag the course folder onto the window, press Enter |
| Linux | Right-click the course folder and choose **Open in Terminal** |
| Windows | Open the **Ubuntu** app (Docker Desktop uses it) and type `cd /mnt/c/Users/YOUR-NAME/Downloads/Bioinformatics-v2-main` |

The lessons were written and tested on Linux with an Intel or AMD processor.

## Using a lesson

- A lesson is a page of text, code and results. Every result is already there,
  so you can read it like a book.
- Python lessons are Jupyter notebooks (`.ipynb`), R lessons are R Markdown
  files (`.Rmd`). Each lesson uses one language, the one in which its main tools
  are written.
- The top of each lesson says how long it runs, how much memory it needs, and
  which lessons you should know before.

## Where to begin

| If you are... | Start with |
|---|---|
| new to sequencing data | [Topic 2](../topics/topic-2-sequencing-technologies.md), then 3 and 4 |
| here for gene expression | [Topic 14](../topics/topic-14-bulk-rna-seq.md), then 35 and 19 |
| here for variants | [Topic 4](../topics/topic-4-sequence-alignment.md), then 5, 6 and 7 |
| here for chromatin | [Topic 24](../topics/topic-24-chip-seq-cutandrun-and-cutandtag.md), then 25, 26 and 27 |
| here for microbes | [Topic 28](../topics/topic-28-amplicon-microbiome-16s.md), then 29 |
| here for proteins | [Topic 31](../topics/topic-31-proteomics.md), then 48 |
| new to statistics | the course [Statistics for Bioinformatics](https://bhagesh-h.github.io/Bioinformatics/) |

Next: [how to study](how-to-study.md).
