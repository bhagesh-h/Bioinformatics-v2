# Topic 20: Trajectories and RNA velocity

**Notebook:** `20` [Python](../../modules/20_trajectories_and_velocity/20_trajectories_and_velocity.ipynb), step 23 of 31 in the [reading order](../guide/reading-order.md).

## The question

We kill the cells to measure them. So we see each cell only once. Can we still say in which order things happen, and in which direction?

## The biology in one picture

![Development of the mouse pancreas](../../modules/20_trajectories_and_velocity/figures/Wu2021pancreas_fig1.jpg)

**Figure 1. How the mouse pancreas develops.** (A) Time runs from top to bottom, in days of the embryo (E8.5 is day 8.5). Next to each cell are its important genes. At the top one kind of cell (Pdx1). Then the ways part. To the right, "tip" cells become acinar cells, which make digestive enzymes. Straight down, "trunk" cells become ductal cells (green, Sox9). To the lower right, some trunk cells switch on **Ngn3** and become endocrine progenitors, and these become hormone cells (purple). (B) The shape of the tissue before and after day 13, and where proteins of the Hippo pathway are found. We do not need part B.

**What to take from it:** our cells were taken on day 15.5, in the middle of the "secondary transition". At this moment **all stages exist side by side**: ductal cells, progenitors, and finished hormone cells. This is why one snapshot can show a whole path.

*Source: Fig. 1 of Wu et al. (2021), Frontiers in Cell and Developmental Biology 9:663906, [10.3389/fcell.2021.663906](https://doi.org/10.3389/fcell.2021.663906). CC BY.*

## Key equations

**1. Diffusion [pseudotime](../terms/pseudotime.md).** Imagine a random walker that jumps from cell to similar cell. $T_{xy}$ is the chance to jump from $x$ to $y$. Two cells are close if walkers that start from them visit the same places, over walks of **all** lengths. Adding up all walks gives, with the eigenvalues $\lambda_i$ and eigenvectors $\psi_i$ of $T$,

$$\operatorname{dpt}(x, y) = \sqrt{\sum_{i \ge 1} \left(\frac{\lambda_i}{1 - \lambda_i}\right)^2 \big(\psi_i(x) - \psi_i(y)\big)^2} \tag{20.1}$$

The factor comes from the geometric series $\lambda + \lambda^2 + \lambda^3 + \dots = \lambda / (1 - \lambda)$. A slow component ($\lambda$ near 1) counts most: for $\lambda = 0.99$ the factor is 99, for $\lambda = 0.5$ it is 1. The slow components describe the long path, the fast ones the noise.

**2. [RNA velocity](../terms/rna-velocity.md).** For one gene,

$$\frac{du}{dt} = \alpha - \beta u, \qquad \frac{ds}{dt} = \beta u - \gamma s \tag{20.2}$$

The velocity is $v = ds/dt$. When nothing changes any more, $\beta u = \gamma s$. We measure time in units of the [splicing](../terms/splicing.md) time ($\beta = 1$). Then resting cells lie on the line $u = \gamma s$, and

$$v = u - \gamma s \tag{20.3}$$

is the height of a cell above this line. We find $\gamma$ from the cells at the two ends of the plot, which are assumed to rest.

*Example.* $\gamma = 0.3$, $s = 10$. A resting cell has $u = 3$. With $u = 4$ the velocity is $+1$, the gene goes up. With $u = 2$ it is $-1$.

**3. From genes to an arrow.** Each cell now has a list of velocities $v_i$, one per gene. For each neighbour $j$ we ask how well the step to it, $\delta_{ij} = x_j - x_i$, agrees with $v_i$. That is the cosine of the angle between the two. A large cosine becomes a large chance to move:

$$p_{ij} = \frac{e^{\sigma \cos(v_i, \delta_{ij})}}{\sum_k e^{\sigma \cos(v_i, \delta_{ik})}} \tag{20.4}$$

**The arrow can only point to cells that were measured.** This is important for step 7.

**4. Fate.** Now we have a chain of chances. Some cells are ends: once there, a walker stays. Let $Q$ hold the chances between the other cells and $R$ the chances to step into an end. The chance $F$ to finish in each end follows from "one step, then go on": $F = R + QF$, so

$$F = (I - Q)^{-1} R \tag{20.5}$$

*Example.* Two cells between end A and end B: A, 1, 2, B. Each step goes right with chance 0.7 and left with 0.3. For B we get $f_1 = 0.7 f_2$ and $f_2 = 0.7 + 0.3 f_1$. The solution is $f_1 = 0.62$ and $f_2 = 0.89$.

![CellRank](../../modules/20_trajectories_and_velocity/figures/Lange2022_fig1.jpg)

**Figure 4. From arrows to fates.** (a) Simulated cells with their velocities. (b) One cell $i$ and its [neighbours](../terms/neighbour-graph.md). The angle between velocity and step becomes a chance (formula 3; the paper uses the correlation). (c) The large table of chances is summarised to a few groups. Groups that are hardly ever left are ends (yellow). (d) Each cell gets its chance to reach end A or end B. (e, f) Genes along the way to each end.

**What to take from it:** the arrows of a velocity plot are not the result. They are input for a calculation that can be checked.

*Source: Fig. 1 of Lange et al. (2022), Nature Methods 19:159, [10.1038/s41592-021-01346-6](https://doi.org/10.1038/s41592-021-01346-6). CC BY.*

## The steps, and where they come from

| Step | Tool | Why this one | Setting that matters | Source |
|---|---|---|---|---|
| Which groups are connected | PAGA | works for branches and for separate groups | the clusters | Wolf 2019 |
| Order of the cells | diffusion pseudotime | uses all paths between cells, not one | **the start cell** | Haghverdi 2016 |
| Genes along the order | smooth curves (GAM) | no fixed shape | which genes made the order | Van den Berge 2020 |
| Direction | RNA velocity, scVelo | needs no start cell | the model, the genes | La Manno 2018, Bergen 2020 |
| Limits | simulation, spoiled velocities | shows what the picture hides | | Bergen 2021, Gorin 2022 |
| Fate | CellRank | combines arrows and similarity | number of groups | Lange 2022 |

**Which method should I take?** Saelens *et al.* (2019) compared 45 methods on 110 real and 229 simulated data sets. No method was best everywhere. The choice should depend mostly on the size of the data and on the **shape** of the path: a line, a tree, a circle, or separate pieces.

One of them, Slingshot, is easy to draw. It is an R package, so we only look at it here:

![The steps of Slingshot](../../modules/20_trajectories_and_velocity/figures/Street2018_fig1.jpg)

**Figure 3. A pseudotime you can draw by hand.** (a) From left to right: cells in [clusters](../terms/clustering.md) (colours); the shortest tree that connects the cluster centres; smooth curves through the cells; each cell is moved to the nearest point of its curve. The distance along the curve is the pseudotime. (b) The same for real cells of the nose with three branches, in three dimensions.

**What to take from it:** pseudotime is a **distance**, not a time. It says how far a cell is from the start, in units of gene expression. It does not know hours, and it does not know which end is the start.

*Source: Fig. 1 of Street et al. (2018), BMC Genomics 19:477, [10.1186/s12864-018-4772-0](https://doi.org/10.1186/s12864-018-4772-0). CC BY.*

## Diagnostics

- [ ] I know from biology that the cells are on a path, and where it starts.
- [ ] The groups on the path are connected (PAGA).
- [ ] I removed [doublets](../terms/doublet.md). They look like steps between two types (module 19).
- [ ] I repeated the order with other start cells and other numbers of neighbours.
- [ ] I looked at unspliced against spliced for the most important genes.
- [ ] I compared the arrows with something I know, and with spoiled velocities.
- [ ] I have a second source for the direction: time points or a label for ancestors.

## What goes wrong

* **Pseudotime [read](../terms/read.md) as time.** It is a distance. Hours need samples from different days.
* **The start cell not reported.** With the other end as start, the same data tell the opposite story.
* **An order through groups that are not connected**, or through dividing cells.
* **[p-values](../terms/p-value.md) along an order made from the same genes.**
* **Arrows on a map taken as proof.** They look smooth even when they are wrong.
* **"Confidence" taken as truth.** It only says that neighbours agree.
* **Key genes without unspliced molecules.** Look at the counts of the genes you care about.
* **One model, one setting.** Try others. Believe what stays.

## Real data to try

The lessons download these open data themselves.

| Data | Where from | Licence |
|---|---|---|
| Mouse pancreas development with spliced and unspliced counts | GEO GSE132188 (scVelo notebooks) | open (GEO) |

## Sources

- Bastidas-Ponce A, et al. (2019). Comprehensive single cell mRNA profiling reveals a detailed roadmap for pancreatic endocrinogenesis. *Development (Cambridge, England)* 146:dev173849. [doi](https://doi.org/10.1242/dev.173849)
- Bergen V, Lange M, Peidli S, Wolf FA, Theis FJ (2020). Generalizing RNA velocity to transient cell states through dynamical modeling. *Nature biotechnology* 38:1408-1414. [doi](https://doi.org/10.1038/s41587-020-0591-3)
- Bergen V, Soldatov RA, Kharchenko PV, Theis FJ (2021). RNA velocity-current challenges and future perspectives. *Molecular systems biology* 17:e10282. [doi](https://doi.org/10.15252/msb.202110282)
- Gorin G, Fang M, Chari T, Pachter L (2022). RNA velocity unraveled. *PLoS computational biology* 18:e1010492. [doi](https://doi.org/10.1371/journal.pcbi.1010492)
- Haghverdi L, Büttner M, Wolf FA, Buettner F, Theis FJ (2016). Diffusion pseudotime robustly reconstructs lineage branching. *Nature methods* 13:845-848. [doi](https://doi.org/10.1038/nmeth.3971)
- La Manno G, et al. (2018). RNA velocity of single cells. *Nature* 560:494-498. [doi](https://doi.org/10.1038/s41586-018-0414-6)
- Lange M, et al. (2022). CellRank for directed single-cell fate mapping. *Nature methods* 19:159-170. [doi](https://doi.org/10.1038/s41592-021-01346-6)
- Saelens W, Cannoodt R, Todorov H, Saeys Y (2019). A comparison of single-cell trajectory inference methods. *Nature biotechnology* 37:547-554. [doi](https://doi.org/10.1038/s41587-019-0071-9)
- Street K, et al. (2018). Slingshot: cell lineage and pseudotime inference for single-cell transcriptomics. *BMC genomics* 19:477. [doi](https://doi.org/10.1186/s12864-018-4772-0)
- Van den Berge K, et al. (2020). Trajectory-based [differential expression](../terms/differential-expression.md) analysis for single-cell sequencing data. *Nature communications* 11:1201. [doi](https://doi.org/10.1038/s41467-020-14766-3)
- Wolf FA, et al. (2019). PAGA: graph abstraction reconciles clustering with trajectory inference through a topology preserving map of single cells. *Genome biology* 20:59. [doi](https://doi.org/10.1186/s13059-019-1663-x)
- Wu Y, et al. (2021). Hippo Signaling Pathway in Pancreas Development. *Frontiers in cell and developmental biology* 9:663906. [doi](https://doi.org/10.3389/fcell.2021.663906)

<!-- BEGIN crossref:nav -->
---

Previous: [Topic 19: Single-cell RNA-seq](topic-19-single-cell-rna-seq.md) | Next: [Topic 21: Single-cell multimodal data](topic-21-single-cell-multimodal-data.md) | [All topics](../../README.md#topics)
<!-- END crossref:nav -->
