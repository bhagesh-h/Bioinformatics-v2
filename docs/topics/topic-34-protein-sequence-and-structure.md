# Topic 34: Protein sequence and structure

**Notebook:** `34a` [Python](../../modules/34_protein_sequence_and_structure/34a_finding_the_family.ipynb), `34b` [Python](../../modules/34_protein_sequence_and_structure/34b_predicted_and_measured_shape.ipynb), `34c` [Python](../../modules/34_protein_sequence_and_structure/34c_searching_with_a_shape.ipynb), step 36 of 41 in the [reading order](../guide/reading-order.md).

## The question

- **34a, Finding the family of a protein.** Two proteins can do the same job with the same shape and still share fewer than one letter in five. A search with one sequence misses such relatives. Can a search with a whole family find them?
- **34b, A predicted shape against a measured one.** AlphaFold gives a shape for nearly every known protein. How close is such a model to a crystal, and can the model tell us itself which parts to trust?
- **34c, Searching with a shape.** In lesson 34a one sequence was not enough to find all globins, and the lupin globin found none of the human ones. Is one *shape* enough? And can shapes settle the open case of androglobin, whose parts stand in another order?

## The biology in one picture

![The structure of neuroglobin](../../modules/34_protein_sequence_and_structure/figures/DeSimone2021_fig1.jpg)

**Figure 1. A globin, here human neuroglobin.** Panel A shows the whole protein. The helices have letters: A in green, B in salmon, E in purple, F in cyan, G in blue and H in orange. The haem is the dark red ring in the middle. Panel B is a close view of the haem. It sits between two histidines, HisF8 on the left and HisE7 on the right. The name F8 means the eighth place in helix F. The red mesh marks hollow spaces and the yellow sticks are cysteines.

**What to take from it:** HisF8 holds the iron, and a globin cannot do without it. A good search should care about this place more than about others. [BLAST](../terms/blast.md) with one sequence cannot know that.

*Source: Fig. 1 of De Simone et al. (2021), Cells 10:3366, [10.3390/cells10123366](https://doi.org/10.3390/cells10123366). CC BY.*

## Key equations

### 34a: Finding the family of a protein

**[A profile is](../terms/sequence-profile.md) a table.** It has one row for each place of the family and one column for each of the 20 amino acids. The entry says how much a letter speaks for the family at this place:

$$s_k(a) = \log_2 \frac{p_k(a)}{f(a)} \tag{34.1}$$

$p_k(a)$ is how often letter $a$ stands at place $k$ in the family, and $f(a)$ how often it stands anywhere. A score of 1 bit means twice as often as by chance. BLAST uses one table for all places. A profile has its own scores for each place.

**Weights.** Many of the 73 proteins are haemoglobins, and they would outvote the rest. So each protein gets a weight. In each column, the $r$ different letters share one vote equally, and the $n_a$ proteins with the same letter share its part. A protein gets $1/(r\,n_a)$ from the column. Close relatives share their votes and lonely proteins keep theirs.

**Letters that were not seen.** 73 proteins cannot show every letter that would be allowed. If a place has isoleucine and valine, then leucine is likely too. [BLOSUM62](../terms/substitution-matrix.md) knows such exchanges. We mix what we saw with what BLOSUM62 expects:

$$p_k(a) = \frac{(\bar r - 1)\,\text{seen}_k(a) + B\,\text{expected}_k(a)}{(\bar r - 1) + B} \tag{34.2}$$

$\bar r$ is the average number of different letters in a column. The more varied the family, the more we trust what we saw. $B = 10$ is our trust in BLOSUM62. This is the rule of PSI-BLAST, and its authors found 11 to work best on their own test proteins (Altschul *et al.* 2009). Step 9 tries other values of $B$.

**The search.** It is the local [alignment](../terms/alignment.md) of lesson 04, with the profile in place of the second sequence. The best score that ends at place $k$ of the profile and letter $i$ of the protein is

$$M_{i,k} = \max\bigl(0,\; M_{i-1,k-1} + s_k(x_i),\; \text{a gap in the protein},\; \text{a gap in the profile}\bigr) \tag{34.3}$$

A gap costs 5.5 bits, and 0.5 bits for each further place. These are the usual costs of BLAST with BLOSUM62, 11 and 1, written in bits.

![The model behind HMMER](../../modules/34_protein_sequence_and_structure/figures/Eddy2011_fig1.jpg)

**Figure 2. The same idea as a [hidden Markov](../terms/hidden-markov-model.md) model.** Panel A shows the model of HMMER with five places. Each place has a square M for a letter that fits, a circle D for a place that is skipped, and a diamond I for extra letters. Arrows carry probabilities. The orange states around them stand for parts of the protein that do not belong to the family. Panel B is a simplified model without gaps, which HMMER uses as a fast first filter. Panel C shows one path: two diagonal pieces, each one a part of the protein that fits the profile.

**What to take from it:** our table of scores is the row of squares. What HMMER adds is that a gap can cost more at one place than at another. It also adds up all possible paths instead of taking the best one.

*Source: Fig. 1 of Eddy (2011), PLoS Computational Biology 7:e1002195, [10.1371/journal.pcbi.1002195](https://doi.org/10.1371/journal.pcbi.1002195). CC BY.*

**When is a score high?** Every protein has a best score, also without any relation. The highest score of many tries follows a **Gumbel distribution**. For a protein of length $L$ in a search through $N$ proteins:

$$E = N \left(1 - e^{-e^{-\lambda (S - \log_2 L - \mu)}}\right) \tag{34.4}$$

$E$ is the number of proteins that reach the score $S$ by chance. We learn $\lambda$ and $\mu$ from proteins that are [read](../terms/read.md) backwards. They have the same letters and the same lengths, but no family.

### 34b: A predicted shape against a measured one

**Laying one shape on the other.** Two files show the same protein at different places in space and turned differently. First we move both so that their centres are at zero. Then we need the best rotation. Let $X$ and $Y$ be tables with one row per amino acid and the three coordinates as columns. We take the table $X^T Y$, which is only 3 by 3, and split it by singular value decomposition:

$$X^T Y = U S V^T, \qquad R = U \,\mathrm{diag}(1, 1, s)\, V^T, \qquad s = \pm 1 \tag{34.5}$$

$U$ and $V$ are rotations and $S$ holds three sizes. Leaving out $S$ gives the rotation that brings $X$ closest to $Y$. The sign $s$ is there because the best answer may be a mirror image. Proteins cannot be mirrored, so $s$ turns it back. Kabsch solved this problem in 1976, with another way of computing the same rotation.

**[RMSD](../terms/rmsd.md), the root mean square deviation.** After the best rotation, amino acid $i$ of one shape is $d_i$ away from its partner:

$$\mathrm{RMSD} = \sqrt{\tfrac{1}{n} \sum_i d_i^2} \tag{34.6}$$

The unit is the ångström, Å. One Å is 0.1 nanometre. The distance between neighbours in the chain is 3.8 Å. The square has a side effect: one amino acid that is 10 Å away counts as much as 100 that are 1 Å away.

**lDDT, a score without laying on.** Take one amino acid and all others within 15 Å of it in the crystal. Look at these distances in the model. How many are the same within 0.5 Å? Within 1, 2 and 4 Å? The average of the four shares is the lDDT, from 0 to 100. A loop at the other end of the protein cannot spoil it.

**[pLDDT](../terms/plddt-and-pae.md) and PAE, what the model says about itself.** The pLDDT is AlphaFold's guess of its own lDDT, for each amino acid. The database calls 90 or more very high, 70 to 90 confident, 50 to 70 low and below 50 very low (Varadi *et al.* 2022). The PAE is a guess for each pair. If the model is laid on the truth at amino acid $x$, how many Å is amino acid $y$ away from its true place?

**Attention, the main step inside AlphaFold.** Every element asks a question $q$, and every element offers a key $k$ and a value $v$. The better key and question fit, the more of the value is taken:

$$\text{result} = \sum_j w_j v_j, \qquad w_j = \frac{e^{\,q \cdot k_j / \sqrt{d}}}{\sum_m e^{\,q \cdot k_m / \sqrt{d}}} \tag{34.7}$$

$d$ is the length of the key. The weights are positive and add up to 1, so the result is a weighted average. We compute a small one in step 8.

### 34c: Searching with a shape

**The [TM-score](../terms/tm-score.md).** Lesson 34b showed the weak point of the RMSD: one loose end can spoil it. The TM-score turns this around. Every pair of amino acids gives between 0 and 1 point:

$$\mathrm{TM} = \frac{1}{L} \sum_{\text{pairs}} \frac{1}{1 + (d_i/d_0)^2}, \qquad d_0 = 1.24\,\sqrt[3]{L - 15} - 1.8 \tag{34.8}$$

$d_i$ is the distance of the pair after the rotation and $L$ the length of the protein we search with. A perfect pair gives 1 point, a pair at the distance $d_0$ gives a half, and a pair far away gives nearly nothing. A loose end only loses its own points.

$d_0$ grows with the length, because two long proteins have larger distances by chance than two short ones. With this scale, two random proteins have about 0.17, whatever their length (Zhang and Skolnick 2005). **Above 0.5 two proteins mostly have the same fold, below 0.5 mostly not** (Xu and Zhang 2010).

**Which amino acids belong together?** In lesson 34b both files showed the same protein, so the numbers told us. Now we do not know. We have a circle: to rotate we need the pairs, and to find the pairs we need the rotation. TM-align goes round the circle:

1. Take a short piece of one protein and lay it on a short piece of the other. This gives a first rotation.
2. Give each possible pair its points, $1/(1 + (d/d_0)^2)$. Find the best path through this table, with the same method as the alignment of letters in lesson 04.
3. Compute the rotation again from these pairs. Go back to 2 until nothing changes.

We start with many pieces and keep the best end. Our gaps cost nothing, and TM-align charges a little for them.

**A path goes only forwards.** If A comes before B in one protein, it must come before B in the other. So this method cannot see a [circular permutation](../terms/circular-permutation.md). We come back to this in step 6.

## The steps, and where they come from

### 34a: Finding the family of a protein

| step | what happens | source |
|---|---|---|
| 1 the family | 73 aligned globins from many species | Pfam, Mistry *et al.* 2021 |
| 2 the profile | weights, expected letters, scores for each place | Altschul *et al.* 1997, Henikoff and Henikoff 1992 |
| 3 our own search | all human proteins against the profile | this lesson |
| 4 the real program | `hmmbuild` and `hmmsearch` | Eddy 2011 |
| 5 one sequence instead | BLAST with each globin | this lesson |
| 6 how many sequences | profiles from 1 to 73 proteins | this lesson |
| 7 are the E-values right | searches in shuffled proteins | Eddy 2011 |
| 8 the missing globin | androglobin, with its parts in another order | Reeder *et al.* 2024 |
| 9 other settings | trust in BLOSUM62, no weights | this lesson |

### 34b: A predicted shape against a measured one

| step | what happens | source |
|---|---|---|
| 1 the files | crystals 1TUP and 1C26, model of the AlphaFold database | Cho *et al.* 1994, Jeffrey *et al.* 1995, Varadi *et al.* 2022 |
| 2 where the model is sure | pLDDT along the protein | Jumper *et al.* 2021 |
| 3 lay one shape on the other | best rotation, RMSD | Kabsch 1976 |
| 4 where they differ | distance for each amino acid | this lesson |
| 5 is the confidence right | lDDT against pLDDT | Mariani *et al.* 2013 |
| 6 how the parts stand to each other | PAE | Varadi *et al.* 2022 |
| 7 what the model leaves out | DNA, zinc, the mutated places | Cho *et al.* 1994, Uversky 2016 |
| 8 how AlphaFold works | attention by hand | Jumper *et al.* 2021 |

### 34c: Searching with a shape

| step | what happens | source |
|---|---|---|
| 1 the shapes | two crystals and 213 models | AlphaFold database, Varadi *et al.* 2022 |
| 2 align two shapes | rotate, find pairs, rotate again | Zhang and Skolnick 2004 and 2005 |
| 3 search | whale myoglobin against all, compared with TM-align and BLAST | this lesson |
| 4 the fast way | shapes written as letters | Foldseek, van Kempen *et al.* 2024 |
| 5 letters against shape | all pairs of globins, and random pairs | Xu and Zhang 2010 |
| 6 androglobin | the pieces swapped, with controls | Reeder *et al.* 2024 |
| 7 the haem pocket | which amino acids stand at the important places | Reeder *et al.* 2024 |

## Real data to try

The lessons download these open data themselves.

| Data | Where from | Licence |
|---|---|---|
| Human proteins, globin family alignment, crystals 1TUP, 1C26, 1MBN and 1A3N, and 213 AlphaFold models | UniProt, PDB, AlphaFold DB | CC BY 4.0 / CC0 |

## Sources

- Abramson J, et al. (2024). Accurate structure prediction of biomolecular interactions with AlphaFold 3. *Nature* 630:493-500. [doi](https://doi.org/10.1038/s41586-024-07487-w)
- Altschul SF, Gertz EM, Agarwala R, Schäffer AA, Yu YK (2009). PSI-BLAST pseudocounts and the minimum description length principle. *Nucleic acids research* 37:815-824. [doi](https://doi.org/10.1093/nar/gkn981)
- Altschul SF, et al. (1997). Gapped BLAST and PSI-BLAST: a new generation of protein database search programs. *Nucleic acids research* 25:3389-3402. [doi](https://doi.org/10.1093/nar/25.17.3389)
- Cho Y, Gorina S, Jeffrey PD, Pavletich NP (1994). Crystal structure of a p53 tumor suppressor-DNA complex: understanding tumorigenic mutations. *Science (New York, N.Y.)* 265:346-355. [doi](https://doi.org/10.1126/science.8023157)
- De Simone G, et al. (2021). Structural and (Pseudo-)Enzymatic Properties of Neuroglobin: Its Possible Role in Neuroprotection. *Cells* 10:3366. [doi](https://doi.org/10.3390/cells10123366)
- Eberhardt J, Santos-Martins D, Tillack AF, Forli S (2021). AutoDock Vina 1.2.0: New Docking Methods, Expanded Force Field, and Python Bindings. *Journal of chemical information and modeling* 61:3891-3898. [doi](https://doi.org/10.1021/acs.jcim.1c00203)
- Eddy SR (2011). Accelerated Profile HMM Searches. *PLoS computational biology* 7:e1002195. [doi](https://doi.org/10.1371/journal.pcbi.1002195)
- Henikoff S, Henikoff JG (1992). Amino acid substitution matrices from protein blocks. *Proceedings of the National Academy of Sciences of the United States of America* 89:10915-10919. [doi](https://doi.org/10.1073/pnas.89.22.10915)
- Jeffrey PD, Gorina S, Pavletich NP (1995). Crystal structure of the tetramerization domain of the p53 tumor suppressor at 1.7 angstroms. *Science (New York, N.Y.)* 267:1498-1502. [doi](https://doi.org/10.1126/science.7878469)
- Jones P, et al. (2014). InterProScan 5: genome-scale protein function classification. *Bioinformatics (Oxford, England)* 30:1236-1240. [doi](https://doi.org/10.1093/bioinformatics/btu031)
- Jumper J, et al. (2021). Highly accurate protein structure prediction with AlphaFold. *Nature* 596:583-589. [doi](https://doi.org/10.1038/s41586-021-03819-2)
- Kabsch W (1976). A solution for the best rotation to relate two sets of vectors. *Acta Crystallographica Section A* 32:922-923. [doi](https://doi.org/10.1107/S0567739476001873)
- Lin Z, et al. (2023). Evolutionary-scale prediction of atomic-level protein structure with a language model. *Science (New York, N.Y.)* 379:1123-1130. [doi](https://doi.org/10.1126/science.ade2574)
- Mariani V, Biasini M, Barbato A, Schwede T (2013). lDDT: a local superposition-free score for comparing protein structures and models using distance difference tests. *Bioinformatics (Oxford, England)* 29:2722-2728. [doi](https://doi.org/10.1093/bioinformatics/btt473)
- Mirdita M, et al. (2022). ColabFold: making protein folding accessible to all. *Nature methods* 19:679-682. [doi](https://doi.org/10.1038/s41592-022-01488-1)
- Mistry J, et al. (2021). Pfam: The protein families database in 2021. *Nucleic acids research* 49:D412-D419. [doi](https://doi.org/10.1093/nar/gkaa913)
- Reeder BJ, et al. (2024). The circularly permuted globin domain of androglobin exhibits atypical heme stabilization and nitric oxide interaction. *Chemical science* 15:6738-6751. [doi](https://doi.org/10.1039/d4sc00953c)
- Steinegger M, Söding J (2017). MMseqs2 enables sensitive protein sequence searching for the analysis of massive data sets. *Nature biotechnology* 35:1026-1028. [doi](https://doi.org/10.1038/nbt.3988)
- UniProt Consortium (2023). UniProt: the Universal Protein Knowledgebase in 2023. *Nucleic acids research* 51:D523-D531. [doi](https://doi.org/10.1093/nar/gkac1052)
- Uversky VN (2016). p53 Proteoforms and Intrinsic Disorder: An Illustration of the Protein Structure-Function Continuum Concept. *International journal of molecular sciences* 17:E1874. [doi](https://doi.org/10.3390/ijms17111874)
- van Kempen M, et al. (2024). Fast and accurate protein structure search with Foldseek. *Nature biotechnology* 42:243-246. [doi](https://doi.org/10.1038/s41587-023-01773-0)
- Varadi M, et al. (2022). AlphaFold Protein Structure Database: massively expanding the structural [coverage](../terms/coverage.md) of protein-sequence space with high-accuracy models. *Nucleic acids research* 50:D439-D444. [doi](https://doi.org/10.1093/nar/gkab1061)
- Xu J, Zhang Y (2010). How significant is a protein structure similarity with TM-score = 0.5?. *Bioinformatics (Oxford, England)* 26:889-895. [doi](https://doi.org/10.1093/bioinformatics/btq066)
- Zhang Y, Skolnick J (2004). Scoring function for automated assessment of protein structure template quality. *Proteins* 57:702-710. [doi](https://doi.org/10.1002/prot.20264)
- Zhang Y, Skolnick J (2005). TM-align: a protein structure alignment algorithm based on the TM-score. *Nucleic acids research* 33:2302-2309. [doi](https://doi.org/10.1093/nar/gki524)

<!-- BEGIN crossref:nav -->
---

Previous: [Topic 32: Metabolomics](topic-32-metabolomics.md) | Next: [Topic 33: Cytometry](topic-33-cytometry.md) | [All topics](../../README.md#topics)
<!-- END crossref:nav -->
