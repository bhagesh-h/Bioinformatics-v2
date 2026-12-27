# Topic 10: Phylogenetics

**Notebook:** `10a` [Python](../../modules/10_phylogenetics/10a_from_sequences_to_a_tree.ipynb), `10b` [Python](../../modules/10_phylogenetics/10b_which_tree_is_right.ipynb), step 10 of 37 in the [reading order](../guide/reading-order.md).

## The question

- **10a, From sequences to a tree.** We have the same genes from 16 animals. How do we find out who is related to whom?
- **10b, Which tree is right, and how sure are we?** The same DNA gives two different trees for the turtles, and one of them comes with high support. How do we notice that something is wrong?

## The biology in one picture

![The tree of land animals](../../modules/10_phylogenetics/figures/Chiari2012_fig1.jpg)

**Figure 1. The answer from 248 genes.** Left: the tree from proteins (AA). Right: the tree from the letters of the DNA (NT). The names are the Latin names of the 16 animals, in the middle. Lungfish (*Protopterus*) and frog (*Xenopus*) are the outgroup. Black: mammals. Green: snake and lizards. Purple: birds. Blue: crocodiles. Red: turtles. The numbers at the nodes say how sure the branch is (1 = highest). The boxes show how sure different models are about the place of the turtles. "-" means that the model gave another tree.

**What to take from it:** birds and crocodiles are the closest relatives of each other, and the turtles are the sister of both. But look at the right box: for the DNA three of the six analyses did not find this. So the data are the same and the answer depends on the model. That is the story of part b.

*Source: Fig. 1 of Chiari et al. (2012), BMC Biology 10:65, [10.1186/1741-7007-10-65](https://doi.org/10.1186/1741-7007-10-65). CC BY.*

## Key equations

### 10a: From sequences to a tree

**Hidden changes.** A position can change twice, and we see only the result. In the simplest model (Jukes-Cantor) each letter changes to each other letter equally often. If $d$ is the number of changes per position, the part of positions that look different is

$$p = \tfrac34\left(1 - e^{-4d/3}\right) \qquad\text{so}\qquad d = -\tfrac34 \ln\left(1 - \tfrac43 p\right) \tag{10.1}$$

**Example:** 30 % of the letters differ. $d = -0.75 \cdot \ln(1 - 0.4) = 0.38$ changes per position. The largest possible $p$ is 0.75: two random sequences still agree in one of four letters.

**Better models.** A table $Q$ says how fast each letter turns into each other one. The chances after a branch of length $t$ are $P(t) = e^{Qt}$.

* **JC:** all changes have the same speed;
* **HKY:** the four letters have different frequencies, and changes between A and G or between C and T ([transitions](../terms/transitions-and-transversions.md)) have their own speed;
* **GTR:** each of the six pairs has its own speed;
* **+G:** some positions change fast, others slowly (a gamma distribution).

**Neighbour joining.** Start with all species in a star. For each pair compute

$$Q_{ij} = (n-2)\, d_{ij} - r_i - r_j, \qquad r_i = \sum_k d_{ik} \tag{10.2}$$

Join the pair with the smallest $Q$, treat it as one species, and repeat. The two terms $r$ matter: without them we would simply join the closest pair, and a species that changes slowly would look related to everybody.

**Likelihood.** What is the chance of the data, if this tree and this model are true? Felsenstein's trick goes from the tips to the root. For each node and each possible letter $x$ there, keep the chance $L(x)$ of everything below. With two children $a$ and $b$ on branches $t_a$ and $t_b$:

$$L(x) = \Big[\sum_y P_{xy}(t_a) L_a(y)\Big] \cdot \Big[\sum_z P_{xz}(t_b) L_b(z)\Big] \tag{10.3}$$

At the root we take the mean over the four letters, weighted with their frequencies. We do this for each position, and add up the logarithms.

**Example:** two species, both have an A, both branches have length 0.1 (JC). $P_{AA} = 0.25 + 0.75\, e^{-0.133} = 0.906$ and $P_{xA} = 0.031$ for each other letter $x$. The chance is $0.25 \cdot (0.906^2 + 3 \cdot 0.031^2) = 0.206$.

**BIC** compares models: $-2 \ln L + k \ln n$, with $k$ parameters and $n$ positions. The smallest value wins. The second part is a fine for more parameters.

### 10b: Which tree is right, and how sure are we?

**Partitions.** Instead of one model for all positions, each part of the data gets its own. The log-likelihoods of the parts are added. More parts always give a higher likelihood, so we compare with BIC, which has a fine for each parameter (part a).

**[Bootstrap](../terms/bootstrap.md).** How would the tree look with other data of the same kind? We cannot sequence evolution again. So we draw columns from our [alignment](../terms/alignment.md), with repetition, until we have the same number, and build a new tree. We repeat this 100 times or more. The support of a branch is the percentage of these trees that have it.

**Example:** in an alignment with 10 columns, a certain column is missing in a new sample with a chance of $0.9^{10} = 35\,\%$. If a branch rests on this column alone, it is lost in about 35 % of the samples.

**Important:** the bootstrap measures how much the result depends on the choice of columns. It does **not** notice a wrong model, because all samples have the same problem.

**Site and gene concordance.** The gene concordance factor of a branch is the percentage of gene trees that have it. The site concordance factor is the percentage of informative positions that agree with it. There are three ways to connect four groups, so pure chance gives about 33 %.

**Bayes.** The likelihood says how well a tree explains the data. Multiply it with what we believed before (the prior), and we get the probability after we saw the data (the [posterior](../terms/posterior-probability.md)). It cannot be computed directly, so a program walks through the possible values in small steps. If the posterior is higher after a step, the step is always accepted. If not, it is accepted with a chance equal to the ratio of the two values. After many steps the time spent at each value shows its probability.

## The steps, and where they come from

### 10a: From sequences to a tree

| step | what happens | source |
|---|---|---|
| 1 hidden changes | why we must correct the distances | Jukes-Cantor model |
| 2 alignment | MAFFT and trimAl against a known alignment | Katoh and Standley 2013; Capella-Gutiérrez *et al.* 2009 |
| 3 distance tree | neighbour joining by hand | Saitou and Nei 1987 ‡ |
| 4 likelihood | how likely are the data on a tree? | Felsenstein 1981 ‡; Minh *et al.* 2020 |
| 5 search | how many trees are there? | |
| 6 a trap | long branches attract each other | |

### 10b: Which tree is right, and how sure are we?

| step | what happens | source |
|---|---|---|
| 1 one model | the quick analysis, and a wrong tree | Minh *et al.* 2020 |
| 2 saturation | look at the three codon positions | Chiari *et al.* 2012 |
| 3 better models | genes and positions get their own models | Kalyaanamoorthy *et al.* 2017; Chiari *et al.* 2012 |
| 4 bootstrap | by hand, standard and ultrafast | Felsenstein 1985 ‡; Hoang *et al.* 2018 |
| 5 compare trees | is one tree significantly worse? | Shimodaira 2002 ‡ |
| 6 gene by gene | which genes decide? | Brown and Thomson 2017 ‡ |
| 7 concordance | how many genes and positions agree? | Minh, Hahn and Lanfear 2020 |
| 8 Bayes | a small analysis by hand | Bouckaert *et al.* 2019 |

## Diagnostics

### 10a: From sequences to a tree

- [ ] The genes are [orthologues](../terms/orthologue-and-paralogue.md), and I say how this was tested.
- [ ] I looked at the alignment and report program, version and options.
- [ ] Proteins were used if the DNA is too different.
- [ ] The model was chosen by a criterion such as BIC, not by habit.
- [ ] The search was started more than once.
- [ ] An outgroup is named.
- [ ] Very long branches were looked at, and tested by leaving species out.

### 10b: Which tree is right, and how sure are we?

- [ ] Each gene tree was looked at, and strange genes were tested for paralogues.
- [ ] Saturation was checked for each [codon](../terms/codon.md) position.
- [ ] Several ways to divide the data were compared with BIC.
- [ ] The result was repeated with proteins or without the third positions.
- [ ] The kind of bootstrap and the number of repeats are reported.
- [ ] Gene and site concordance are shown next to the bootstrap.
- [ ] The most interesting other trees were tested, not only the best one shown.
- [ ] Bayesian walks were started at least twice, and looked at.

## What goes wrong

### 10a: From sequences to a tree

* **Paralogues in the data.** The tree is then a tree of gene copies.
* **Counting differences without a correction** (steps 1 and 6).
* **Building a tree on a bad alignment.** Look at the alignment first.
* **Reading the drawing wrong.** Only the branching order counts. Species that stand next to each other on the page are not always close relatives, because each node can be turned.
* **A tree without an outgroup has no root**, also if the drawing seems to show one.
* **"More data" as the answer to everything.** It makes a wrong method more sure of the wrong tree.

### 10b: Which tree is right, and how sure are we?

* **Taking 100 % support as a proof** (step 4).
* **Reading ultrafast bootstrap values like standard ones.** The limit is 95.
* **Not looking at single genes.** Two of 29 were enough (step 6).
* **Using all codon positions with one model** for species that are far apart.
* **Choosing the tree first and the genes later.**
* **Hiding the conflict.** Report the analyses that disagree.

## Real data to try

The lessons download these open data themselves.

| Data | Where from | Licence |
|---|---|---|
| Alignment of 29 genes from 16 vertebrates: where do turtles belong? | IQ-TREE workshop | open, see source |

## Sources

- Bouckaert R, et al. (2019). BEAST 2.5: An advanced software platform for Bayesian evolutionary analysis. *PLoS computational biology* 15:e1006650. [doi](https://doi.org/10.1371/journal.pcbi.1006650)
- Brown JM, Thomson RC (2017). [Bayes Factors](../terms/bayes-factor.md) Unmask Highly Variable Information Content, Bias, and Extreme Influence in Phylogenomic Analyses. *Systematic biology* 66:517-530. [doi](https://doi.org/10.1093/sysbio/syw101)
- Capella-Gutiérrez S, Silla-Martínez JM, Gabaldón T (2009). trimAl: a tool for automated alignment [trimming](../terms/trimming.md) in large-scale phylogenetic analyses. *Bioinformatics (Oxford, England)* 25:1972-1973. [doi](https://doi.org/10.1093/bioinformatics/btp348)
- Chiari Y, Cahais V, Galtier N, Delsuc F (2012). Phylogenomic analyses support the position of turtles as the sister group of birds and crocodiles (Archosauria). *BMC biology* 10:65. [doi](https://doi.org/10.1186/1741-7007-10-65)
- Felsenstein J (1981). Evolutionary trees from DNA sequences: a maximum likelihood approach. *Journal of molecular evolution* 17:368-376. [doi](https://doi.org/10.1007/BF01734359)
- Felsenstein J (1985). CONFIDENCE LIMITS ON PHYLOGENIES: AN APPROACH USING THE BOOTSTRAP. *Evolution; international journal of organic evolution* 39:783-791. [doi](https://doi.org/10.1111/j.1558-5646.1985.tb00420.x)
- Hoang DT, Chernomor O, von Haeseler A, Minh BQ, Vinh LS (2018). UFBoot2: Improving the Ultrafast Bootstrap Approximation. *Molecular biology and evolution* 35:518-522. [doi](https://doi.org/10.1093/molbev/msx281)
- Kalyaanamoorthy S, Minh BQ, Wong TKF, von Haeseler A, Jermiin LS (2017). ModelFinder: fast model selection for accurate phylogenetic estimates. *Nature methods* 14:587-589. [doi](https://doi.org/10.1038/nmeth.4285)
- Katoh K, Standley DM (2013). MAFFT multiple sequence alignment software version 7: improvements in performance and usability. *Molecular biology and evolution* 30:772-780. [doi](https://doi.org/10.1093/molbev/mst010)
- Ly-Trong N, Naser-Khdour S, Lanfear R, Minh BQ (2022). AliSim: A Fast and Versatile Phylogenetic Sequence Simulator for the Genomic Era. *Molecular biology and evolution* 39:msac092. [doi](https://doi.org/10.1093/molbev/msac092)
- Minh BQ, Hahn MW, Lanfear R (2020). New Methods to Calculate Concordance Factors for Phylogenomic Datasets. *Molecular biology and evolution* 37:2727-2733. [doi](https://doi.org/10.1093/molbev/msaa106)
- Minh BQ, et al. (2020). IQ-TREE 2: New Models and Efficient Methods for Phylogenetic Inference in the Genomic Era. *Molecular biology and evolution* 37:1530-1534. [doi](https://doi.org/10.1093/molbev/msaa015)
- Saitou N, Nei M (1987). The neighbor-joining method: a new method for reconstructing phylogenetic trees. *Molecular biology and evolution* 4:406-425. [doi](https://doi.org/10.1093/oxfordjournals.molbev.a040454)
- Shimodaira H (2002). An approximately unbiased test of phylogenetic tree selection. *Systematic biology* 51:492-508. [doi](https://doi.org/10.1080/10635150290069913)

<!-- BEGIN crossref:nav -->
---

Previous: [Topic 9: Genome annotation](topic-9-genome-annotation.md) | Next: [Topic 11: Population genetics](topic-11-population-genetics.md) | [All topics](../../README.md#topics)
<!-- END crossref:nav -->
