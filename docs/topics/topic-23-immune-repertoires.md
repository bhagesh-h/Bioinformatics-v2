# Topic 23: Immune repertoires

**Notebook:** `23a` [Python](../../modules/23_immune_repertoire/23a_chains_to_clones.ipynb), `23b` [Python](../../modules/23_immune_repertoire/23b_receptors_that_look_alike.ipynb), step 28 of 44 in the [reading order](../guide/reading-order.md).

## The question

- **23a, From receptor chains to clones.** Every T cell carries its own receptor, built by cutting and joining gene pieces. Cells that come from the same mother cell carry the same receptor. How do we group cells into such families, and what do the families tell us about a tumour?
- **23b, Receptors that look alike.** Two T cells of different people can recognise the same antigen with receptors that are not equal but similar. Can we find such pairs in a small dataset, and how do we know that a resemblance is more than chance?

## The biology in one picture

![A T cell meets an antigen, and how its receptor is built](../../modules/23_immune_repertoire/figures/Rosati2017_fig1.jpg)

**Figure 1. The receptor and where it comes from.** (a) An antigen-presenting cell (green) shows a piece of protein (Ag, yellow) in an MHC molecule. The T cell receptor, with its alpha and beta chain, touches both. (b) The beta chain, above: the chromosome holds about 52 V pieces, two D pieces and 13 J pieces. First D joins J, then V joins DJ, and the rest is cut out as RNA. The alpha chain, below, is built the same way without a D piece. The arrows mark where CDR1, CDR2 and [CDR3](../terms/cdr3.md) lie.

**What to take from it:** the cell writes its receptor into its own DNA, and all its daughters inherit it. The receptor is therefore a label that marks a family of cells, which is called a clone.

*Source: Fig. 1 of Rosati et al. (2017), BMC Biotechnol 17:61, [10.1186/s12896-017-0379-9](https://doi.org/10.1186/s12896-017-0379-9). CC BY.*

## Key equations

### 23a: From receptor chains to clones

**A clone is a group, and the rule makes the group.** Two cells belong together if their receptors are the same. "The same" can mean:

1. the same letters of the DNA in the join of both chains. Strictest, and it separates two cells that reached the same protein by different DNA;
2. the same letters of the protein. One step looser;
3. the protein with at most one change allowed. Looser still, and it also joins cells that differ by a sequencing error.

A rule that allows differences does not give groups by itself, because "close to" is not passed on: A can be close to B and B to C while A and C are far apart. The usual way out is [single linkage](../terms/single-linkage.md): draw a line between every pair that is close enough and take the connected pieces of the graph.

**[Hill numbers](../terms/hill-number.md).** A repertoire with many equally large clones is diverse; one with a single huge clone is not. Let $p_i$ be the share of the cells that carry clone $i$. The Hill number of order $q$ is

$$D_q = \left(\sum_i p_i^{\,q}\right)^{\frac{1}{1-q}}, \qquad D_1 = \exp\left(-\sum_i p_i \ln p_i\right) \tag{23.1}$$

$D_0$ is simply the number of clones. $D_1$ is the exponential of the Shannon entropy and counts the clones with their share. $D_2$ gives the large clones even more weight. All three are in the unit "number of clones": if the answer is 20, the sample is as diverse as 20 equally large clones.

**Why we have to draw.** Every new cell can bring a new clone, so the number of clones grows with the number of cells measured, and so does $D_1$. Two samples can only be compared at the same number of cells. We therefore draw, say, 25 cells at random from each sample, many times, and take the mean. This is called [rarefaction](../terms/rarefaction.md).

### 23b: Receptors that look alike

**A distance between two CDR3.** TCRdist (Dash *et al.* 2017) compares the sequences letter by letter and charges for every difference. The charge comes from [BLOSUM62](../terms/substitution-matrix.md), the same table as in lesson 04: letters that often replace each other in proteins are cheap, letters that do not are dear.

$$d(a, b) = \min\bigl(4,\; \max(0,\; 4 - S_{ab})\bigr) \tag{23.2}$$

$S_{ab}$ is the BLOSUM62 score. Equal letters cost 0, isoleucine against valine costs 1, lysine against arginine 2, and anything distant 4. A gap costs 4.

Two sequences of different length are made equal by putting gaps in the middle of the shorter one. The ends come from the V and the J piece, and the middle is the free part. The first three and the last two letters are the same in nearly every receptor, so they are dropped. The sum over all places is multiplied by 3, the weight that TCRdist gives the CDR3:

$$D = 3 \sum_{k} d(a_k, b_k) \tag{23.3}$$

**How close is close enough?** The sum has no natural limit. We make a control: inside every CDR3 we mix up the letters. Length, letter composition and the ends stay the same, and only the order is lost. Every pair that is still close in the control is close by chance. The limit is then the distance at which the control gives almost nothing.

**Single linkage, and what it does.** With a limit we draw a line between every pair that is close enough and take the connected pieces. This has a known weakness: A close to B and B close to C puts A and C in one group, however far apart they are. With a loose limit everything flows into one lump. Step 5 shows this happening.

## The steps, and where they come from

### 23a: From receptor chains to clones

| step | what happens | source |
|---|---|---|
| 1 read the receptors | one table of chains per cell, in the AIRR format | Vander Heiden *et al.* 2018 |
| 2 which cells can be used | productive chains, alpha and beta pairing | Sturm *et al.* 2020 |
| 3 group into clones | same receptor by three rules | Sturm *et al.* 2020, Gupta *et al.* 2015 |
| 4 clone sizes | by tissue, and against the cell states | this lesson |
| 5 blood and tumour | clones that are in both | this lesson |
| 6 diversity | Hill numbers, with the same number of cells everywhere | Yaari *et al.* 2015 |

The chains in our file were already assigned to their V, D and J pieces. Programs that do this from raw [reads](../terms/read.md) are IgBLAST (Ye *et al.* 2013) and MiXCR (Bolotin *et al.* 2015). Bulk data need pRESTO and Change-O on top (Vander Heiden *et al.* 2014, Gupta *et al.* 2015).

### 23b: Receptors that look alike

| step | what happens | source |
|---|---|---|
| 1 the chains | V piece, J piece and CDR3 per cell | Sturm *et al.* 2020 |
| 2 what is normal | how often each V piece is used, how long the CDR3 are | Rosati *et al.* 2017 |
| 3 a distance | our own tcrdist, compared with the one of scirpy | Dash *et al.* 2017 |
| 4 how close is close | the same sequences with the letters mixed up | this lesson |
| 5 groups | single linkage, and what it does when the limit is loose | Glanville *et al.* 2017, Zhang *et al.* 2021 |
| 6 public sequences | CDR3 found in more than one patient | this lesson |

![How a program groups similar receptors](../../modules/23_immune_repertoire/figures/ZhangH2021_fig1.jpg)

**Figure 1. The steps of a grouping program, here GIANA.** From the left: the repertoire of CDR3 sequences. Each sequence becomes a point in space, so that the distance between points is the distance between the sequences. [Nearest neighbours](../terms/neighbour-graph.md) give first groups, with the shared letters in red. A last [alignment](../terms/alignment.md) step cleans the groups up. Receptors of a group can use different V pieces, which are written next to the sequences.

**What to take from it:** the programs in use differ in how they make the search fast, not in the idea. We build the idea by hand in step 3 and use the full table of distances, which is possible because our dataset is small.

*Source: Fig. 1 of Zhang et al. (2021), Nat Commun 12:4699, [10.1038/s41467-021-25006-7](https://doi.org/10.1038/s41467-021-25006-7). CC BY.*

## Real data to try

The lessons download these open data themselves.

| Data | Where from | Licence |
|---|---|---|
| 3,000 T cells of 14 patients with cancer: gene expression, cell state, tissue and the receptor chains | GEO GSE139555 (scirpy example) | open (GEO) |

## Sources

- Bolotin DA, et al. (2015). MiXCR: software for comprehensive adaptive immunity profiling. *Nature methods* 12:380-381. [doi](https://doi.org/10.1038/nmeth.3364)
- Dash P, et al. (2017). Quantifiable predictive features define epitope-specific T cell receptor repertoires. *Nature* 547:89-93. [doi](https://doi.org/10.1038/nature22383)
- Glanville J, et al. (2017). Identifying specificity groups in the T cell receptor repertoire. *Nature* 547:94-98. [doi](https://doi.org/10.1038/nature22976)
- Gupta NT, et al. (2015). Change-O: a toolkit for analyzing large-scale B cell immunoglobulin repertoire sequencing data. *Bioinformatics (Oxford, England)* 31:3356-3358. [doi](https://doi.org/10.1093/bioinformatics/btv359)
- Henikoff S, Henikoff JG (1992). Amino acid substitution matrices from protein blocks. *Proceedings of the National Academy of Sciences of the United States of America* 89:10915-10919. [doi](https://doi.org/10.1073/pnas.89.22.10915)
- Rosati E, et al. (2017). Overview of methodologies for T-cell receptor repertoire analysis. *BMC biotechnology* 17:61. [doi](https://doi.org/10.1186/s12896-017-0379-9)
- Sturm G, et al. (2020). Scirpy: a Scanpy extension for analyzing single-cell T-cell receptor-sequencing data. *Bioinformatics (Oxford, England)* 36:4817-4818. [doi](https://doi.org/10.1093/bioinformatics/btaa611)
- Vander Heiden JA, et al. (2014). pRESTO: a toolkit for processing high-throughput sequencing raw reads of lymphocyte receptor repertoires. *Bioinformatics (Oxford, England)* 30:1930-1932. [doi](https://doi.org/10.1093/bioinformatics/btu138)
- Vander Heiden JA, et al. (2018). AIRR Community Standardized Representations for Annotated Immune Repertoires. *Frontiers in immunology* 9:2206. [doi](https://doi.org/10.3389/fimmu.2018.02206)
- Wu TD, et al. (2020). Peripheral T [cell expansion](../terms/nucleus-is-not-the-cell.md) predicts tumour infiltration and clinical response. *Nature* 579:274-278. [doi](https://doi.org/10.1038/s41586-020-2056-8)
- Yaari G, Kleinstein SH (2015). Practical guidelines for B-cell receptor repertoire sequencing analysis. *Genome medicine* 7:121. [doi](https://doi.org/10.1186/s13073-015-0243-2)
- Ye J, Ma N, Madden TL, Ostell JM (2013). IgBLAST: an immunoglobulin variable domain sequence analysis tool. *Nucleic acids research* 41:W34-40. [doi](https://doi.org/10.1093/nar/gkt382)
- Zhang H, Zhan X, Li B (2021). GIANA allows computationally-efficient TCR [clustering](../terms/clustering.md) and multi-disease repertoire classification by isometric transformation. *Nature communications* 12:4699. [doi](https://doi.org/10.1038/s41467-021-25006-7)

<!-- BEGIN crossref:nav -->
---

Previous: [Topic 22: Spatial transcriptomics](topic-22-spatial-transcriptomics.md) | Next: [Topic 24: ChIP-seq, CUT&RUN and CUT&Tag](topic-24-chip-seq-cutandrun-and-cutandtag.md) | [All topics](../../README.md#topics)
<!-- END crossref:nav -->
