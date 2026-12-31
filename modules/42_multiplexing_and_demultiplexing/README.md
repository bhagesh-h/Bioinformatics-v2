# Topic 42: Multiplexing and demultiplexing

**Status: 3 lessons written and run.** Summary with the equations and sources: [topic page](../../docs/topics/topic-42-multiplexing-and-demultiplexing.md).

## Lessons

| lesson | the question | source | page |
|---|---|---|---|
| **42a** How a read finds its sample | Six libraries share one sequencing run. Nothing in a read says which library it came from, except eight bases of index sequence that the machine reads separately. How are those eight bases chosen, what happens when the machine misreads one of them, and how many reads does that cost? | [Jupyter notebook](42a_how_a_read_finds_its_sample.ipynb) | [HTML](42a_how_a_read_finds_its_sample.html) |
| **42b** When a read finds the wrong sample | Lesson 42a built a demultiplexer that never put a read in the wrong file. Real runs put between 0.2 and 6 per cent of their reads in the wrong file. Where does that come from, which samples pay for it, what stops it, and can the rate be measured from the run itself? | [Jupyter notebook](42b_when_a_read_finds_the_wrong_sample.ipynb) | [HTML](42b_when_a_read_finds_the_wrong_sample.html) |
| **42c** What it does to the answer | Lesson 42b moved about one read in a hundred into the wrong file and nothing in the data showed it. Those reads come from genes. What does one per cent of the wrong sample do to a measured fold change, which genes feel it, and how much of it can be taken back out afterwards? | [Jupyter notebook](42c_what_it_does_to_the_answer.ipynb) | [HTML](42c_what_it_does_to_the_answer.html) |

## How to run them

From the top folder of the repository:

```bash
env/build.sh reads                                                               # the tools, once
docker build -t goldstandard/m42-reads:1.0 modules/42_multiplexing_and_demultiplexing
DATA_RW=1 tools/render.sh m42-reads modules/42_multiplexing_and_demultiplexing/42a_how_a_read_finds_its_sample.ipynb
DATA_RW=1 tools/render.sh m42-reads modules/42_multiplexing_and_demultiplexing/42b_when_a_read_finds_the_wrong_sample.ipynb
DATA_RW=1 tools/render.sh m42-reads modules/42_multiplexing_and_demultiplexing/42c_what_it_does_to_the_answer.ipynb
```

## Data

The lessons download what they need.

| data | from | licence |
|---|---|---|
| Two reference RNAs with spike-ins of known amounts, three replicates each, reads of chr22 | genomedata.org rnaseq-tutorial | open, see source |

---

[All topics](../../README.md#topics) | [Module map](../../docs/guide/module-map.md)
