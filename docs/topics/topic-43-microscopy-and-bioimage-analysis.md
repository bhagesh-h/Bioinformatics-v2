# Topic 43: Microscopy and bioimage analysis

**Notebook:** `43a` [Python](../../modules/43_microscopy_and_bioimage_analysis/43a_from_a_picture_to_a_count.ipynb), `43b` [Python](../../modules/43_microscopy_and_bioimage_analysis/43b_teaching_a_computer_what_a_nucleus_looks_like.ipynb), `43c` [Python](../../modules/43_microscopy_and_bioimage_analysis/43c_the_number_you_report.ipynb), `43d` [Python](../../modules/43_microscopy_and_bioimage_analysis/43d_when_the_nucleus_is_not_in_the_middle.ipynb), step 44 of 44 in the [reading order](../guide/reading-order.md).

## The question

- **43a, From a picture to a count.** A microscope image of stained nuclei is a grid of numbers. Counting the cells in it means deciding, for every pixel, whether it belongs to a nucleus and to which one. How is that decision made, how close does it come to what an expert drew by hand, and how much does the count depend on the numbers we picked along the way?
- **43b, Teaching a computer what a nucleus looks like.** The pipeline in lesson 43a needed four numbers chosen by eye, and it still missed 878 of the 5,720 nuclei in the test fields. Two networks trained on other people's images have never seen this screen. Point them at the same 50 fields: how much better are they, where exactly do they get better, and what have we handed over in exchange?
- **43c, The number you report.** Two lessons found the nuclei. A screen does not report nuclei, it reports numbers: how many cells, how big they are, how much DNA they hold. What is in those numbers besides biology, and what has to be written down for anyone, including you next year, to get them again?
- **43d, When the [nucleus is not](../terms/nucleus-is-not-the-cell.md) in the middle.** The three lessons before this one found nuclei and treated one nucleus as one cell. That rule holds for a monolayer of cultured cells. It fails completely for fat. A mature adipocyte is a droplet of lipid 50 micrometres across with a thin rim of cytoplasm. Its nucleus is flattened against the outside of that droplet, sometimes against a neighbouring cell. What do you count, and how, when the nucleus is not in the middle of the cell?

## The biology in one picture

![A five panel figure showing the CellProfiler interface, a pipeline diagram, illumination correction and outlined cells](../../modules/43_microscopy_and_bioimage_analysis/figures/Carpenter2006_fig1.jpg)

**Figure 1. What an image analysis pipeline does.** Panel (a) is the CellProfiler window with a list of modules on the left, run in order from top to bottom. Panel (b) is the same pipeline as a diagram. Original images go through image processing modules, then illumination correction modules, then object identification modules. Those turn the grey picture into coloured objects, one colour per nucleus or cell. Measurement modules come last, and turn each object into a row of numbers. Panel (c) shows four raw fields on the left, visibly brighter in the middle than at the edges, and the same fields on the right after illumination correction, now even. Panel (d) shows three histograms of [DNA content](../terms/integrated-intensity.md) on a log scale, from raw images, from images corrected by CellProfiler, and from images corrected with a white reference. The raw histogram is a broad smear, and both corrected ones are a sharp [peak](../terms/peak.md). Panel (e) shows a human cell field and a Drosophila cell field, each as the original DNA and actin images and as the outlines the software drew.

**What to take from it:** the picture becomes a number in a fixed order of steps, and each step is a decision taken by software, not a measurement [read](../terms/read.md) off the microscope. Panel (d) is the warning. The same cells, the same stain and the same camera gave a smear or a peak depending on a processing step taken before anything was counted.

*Source: Figure 1 of Carpenter et al. (2006), Genome Biology 7:R100, [10.1186/gb-2006-7-10-r100](https://doi.org/10.1186/gb-2006-7-10-r100), CC BY.*

## Key equations

### 43a: From a picture to a count

**An image is a matrix.** A grey image is a function $I(y, x)$ from pixel positions to numbers. Here the numbers are 16 bit integers from a 12 bit camera, so they run from 0 to 4095. There is no unit attached. A value of 300 means the camera counted enough photons at that pixel to reach level 300, and nothing more.

**Blurring is a [convolution](../terms/convolution.md).** Replacing every pixel by a weighted average of its neighbours is

$$(I * g)(y, x) \;=\; \sum_{j}\sum_{i} I(y-j,\; x-i)\, g(j, i) \tag{43.1}$$

where $g$ is a small matrix of weights, the kernel. With Gaussian weights

$$g(j, i) \;\propto\; \exp\!\left(-\frac{j^2 + i^2}{2\sigma^2}\right) \tag{43.2}$$

the result is a smoothed image: camera noise, which is independent from pixel to pixel, is averaged away, while a nucleus, which is tens of pixels wide, is barely touched. The price is that edges move. A blur of $\sigma$ pixels makes every boundary about $\sigma$ pixels less certain.

**Otsu's threshold.** To split the pixels into [background](../terms/background.md) and foreground we need one number $t$. Otsu's method picks the $t$ that makes the two groups as different as possible. Let $\omega_0(t)$ and $\omega_1(t)$ be the fraction of pixels below and above $t$, and $\mu_0(t)$, $\mu_1(t)$ their mean values. The between class variance is

$$\sigma_b^2(t) \;=\; \omega_0(t)\,\omega_1(t)\,\bigl(\mu_1(t) - \mu_0(t)\bigr)^2 \tag{43.3}$$

and the threshold is the $t$ that makes it largest. It needs no parameter and no training, which is why it has been the default for forty years. It assumes the histogram has two humps. When a field is mostly background with a few faint cells, that assumption fails, and step 8 shows what happens then.

**The [distance transform](../terms/watershed-and-the-distance-transform.md) and the watershed.** For every foreground pixel, the distance transform gives the distance to the nearest background pixel. Inside a round nucleus it has a single high point in the middle. Inside two touching nuclei it has two high points with a dip between them. Turning it upside down makes a surface with a basin per nucleus. The watershed fills those basins from their lowest points and builds a wall where two filling basins meet, which is the line we could not see in the picture.

**[Intersection over union](../terms/segmentation-and-iou.md).** Two objects, a true one $T$ and a predicted one $P$, overlap by

$$\mathrm{IoU}(T, P) \;=\; \frac{|T \cap P|}{|T \cup P|} \tag{43.4}$$

which is 1 for a perfect match and 0 for no overlap at all. A predicted object counts as correct when its IoU with a true object is above a threshold, usually 0.5. Above 0.5 the match is unique. Two predicted objects cannot both cover more than half of the same true object, so each true object has at most one match, and the matching needs no tie breaking.

**[Precision](../terms/precision-and-recall.md), recall and $F_1$.** With $tp$ matched pairs, $fp$ predicted objects left over and $fn$ true objects left over,

$$\text{precision} = \frac{tp}{tp+fp}, \qquad \text{recall} = \frac{tp}{tp+fn}, \qquad F_1 = \frac{2\,tp}{2\,tp + fp + fn} \tag{43.5}$$

$F_1$ counts whole objects, not pixels. That is the point of using it here. A pipeline that covers 95 per cent of the stained pixels but merges every touching pair looks excellent by pixel overlap and is useless for counting cells.

### 43b: Teaching a computer what a nucleus looks like

**A convolution layer.** A network for images is built from the same convolution that blurred the picture in lesson 43a, except that the weights are learned and there are many of them. A layer takes $C$ input maps and produces $C'$ output maps,

$$y_{c'}(y, x) \;=\; \phi\!\left(b_{c'} + \sum_{c=1}^{C} \sum_{j,i} w_{c'c}(j, i)\; x_c(y - j,\; x - i)\right) \tag{43.6}$$

with $\phi$ a simple nonlinear function. Stacking these layers, with the image shrunk between some of them and grown again later, gives the U-net, the shape almost every segmentation network has used since 2015. The number of pixels that can influence one output pixel is the receptive field. It has to be at least as large as the object: the network in Caicedo's comparison used 61 by 61 pixels, which is about the size of one cell in these images.

**StarDist: an object is a polygon.** For every pixel the network predicts an object probability $p$ and $n$ radial distances $r_1, \dots, r_n$ to the object boundary along $n$ fixed directions, here $n = 32$. A pixel with high $p$ therefore comes with a complete candidate shape, the star-convex polygon through those $n$ points. Candidates are sorted by $p$ and taken greedily: the best one is kept, every candidate overlapping it too much is dropped, and the process repeats. This is non-maximum suppression, and it is where the objects are separated. Star-convex means the whole polygon can be seen from its centre, which fits a nucleus and does not fit a neuron.

**Cellpose: an object is a basin of a flow.** The network predicts two numbers per pixel. Together they are a vector pointing towards the centre of the cell that pixel belongs to. A third number gives the probability that the pixel is inside a cell at all. Following the vectors step by step,

$$\mathbf{z}_{k+1} \;=\; \mathbf{z}_k + \mathbf{v}(\mathbf{z}_k) \tag{43.7}$$

every pixel of one cell ends up at the same point, and pixels that arrive at the same point are collected into one object. The idea is the watershed of lesson 43a with the surface predicted instead of computed, which is why it survives nuclei that are not round.

**Average precision and $F_1$.** The segmentation literature reports two numbers built from the same counts. With $tp$ matched objects, $fp$ extra and $fn$ missed,

$$\mathrm{AP} \;=\; \frac{tp}{tp + fp + fn}, \qquad F_1 \;=\; \frac{2\,tp}{2\,tp + fp + fn}, \qquad F_1 = \frac{2\,\mathrm{AP}}{1 + \mathrm{AP}} \tag{43.8}$$

They are the same ranking in different clothes, and AP is always the smaller of the two. We report $F_1$, as lesson 43a did, and the formula above converts it whenever a paper quotes AP.

**Four kinds of error.** A score of 0.9 does not say what went wrong. Following Caicedo and colleagues we also count two things at a loose overlap of 0.1. Predicted objects that cover more than one true nucleus are merges. True nuclei covered by more than one predicted object are splits. The remaining mistakes are objects with no partner at all: missed nuclei and invented ones.

### 43c: The number you report

**Integrated intensity.** For a nucleus with pixel set $S$, an image $I$ and a background estimate $b$,

$$T \;=\; \sum_{(y,x) \in S} \bigl(I(y,x) - b\bigr) \tag{43.9}$$

is the integrated intensity, and $T / |S|$ is the mean. $T$ tracks the amount of stain, which tracks the amount of DNA. The mean does not: a nucleus that spreads out while keeping its DNA has the same $T$ and a lower mean.

**Area in real units.** With a pixel of side $p$ micrometres, an object of $n$ pixels covers $n p^2$ square micrometres, and its equivalent diameter is $2\sqrt{n p^2 / \pi}$. Areas carry the square of any error in $p$. Mistaking 0.645 for 0.656 micrometres, a difference of 1.7 per cent, moves every area by 3.4 per cent.

**What the objective can resolve.** For emission wavelength $\lambda$ and [numerical aperture](../terms/pixel-size-and-sampling.md) $\mathrm{NA}$, two points are separable when they are further apart than about

$$d \;=\; \frac{\lambda}{2\,\mathrm{NA}} \tag{43.10}$$

To record that detail the pixel must be at most half of $d$, which is the Nyquist condition. Step 2 computes both from the numbers in the file and compares them with the pixel the camera actually had.

**Why a histogram of DNA content has two peaks.** Let $T_1$ be the mean integrated intensity of a G1 nucleus. G2 and mitotic nuclei hold two genomes, so they sit near $2T_1$, and S phase nuclei fill the space between. On a $\log_2$ axis the two peaks are one unit apart, whatever the exposure, because multiplying every intensity by a constant shifts the whole axis and does not stretch it. That is why step 4 works on $\log_2$ of each nucleus divided by the median of its own field.

**What a merge does to that histogram.** Two touching nuclei counted as one object have about twice the area and twice the integrated intensity of a single nucleus. They land exactly where a G2 cell lands. A segmentation that merges one pair in fifty therefore adds two per cent of false G2 cells, and no amount of statistics downstream can tell them apart.

### 43d: When the nucleus is not in the middle

**Optical density.** A brightfield image records transmitted light. Stain absorbs it, so the useful quantity is not the grey value $I$ but how much light was removed,

$$\mathrm{OD} \;=\; -\log_{10}\!\left(\frac{I}{I_0}\right) \tag{43.11}$$

with $I_0$ the intensity with no sample, taken here as the top of the range. Empty space has $\mathrm{OD} = 0$, and stained tissue has $\mathrm{OD}$ above zero. Working in optical density rather than in grey values makes a threshold mean the same thing at different exposures. A change in lamp brightness multiplies $I$, and so only adds a constant to $\mathrm{OD}$.

**Holes, not objects.** The adipocyte is the hole. If $T$ is the set of tissue pixels, the candidates are the connected components of

$$H \;=\; \mathrm{fill}(T) \setminus T \tag{43.12}$$

where $\mathrm{fill}$ closes every hole in $T$. A component of $H$ is a piece of empty space completely surrounded by tissue. The border of the image has to be treated as tissue, or every patch is one enormous hole opening onto the edge.

**Why a nucleus cannot be grown into an adipocyte.** Growing a cell from a nucleus assigns each pixel to its nearest nucleus, within some radius $r$. For that to recover the cell, the nucleus must lie inside the cell and roughly at its centre. Write $d$ for the distance from a nucleus to the centre of its cell and $R$ for the cell's equivalent radius. A monolayer has $d/R$ near zero. Step 3 measures $d/R$ for this tissue, and the answer decides whether step 4 can work at all.

**A test that does not depend on shape.** An adipocyte is an empty region. So for a candidate object with pixel set $S$, the mean optical density inside it,

$$\bar{o} \;=\; \frac{1}{|S|}\sum_{(y,x)\in S}\mathrm{OD}(y,x) \tag{43.13}$$

should be near zero, while a blood-forming cell, a red blood cell or a lump of stroma has a filled, stained interior. Step 7 uses $\bar{o}$ as a filter, and it is the single change that turns a poor segmentation into a usable one.

## The steps, and where they come from

### 43a: From a picture to a count

| step | what happens | source |
|---|---|---|
| 1 the image | a field as a matrix of numbers, and what its histogram shows | Caicedo *et al.* 2019 |
| 2 the truth | decoding the hand-drawn masks, and counting what is in them | Caicedo *et al.* 2019 |
| 3 blur and threshold | separating foreground from background with Otsu's method | Otsu 1979 |
| 4 clean up | filling holes and dropping specks, and what that costs | Carpenter *et al.* 2006 |
| 5 splitting | the distance transform and the seeded watershed | Beucher and Meyer 1993 |
| 6 scoring | matching objects to the truth by intersection over union | Caicedo *et al.* 2019 |
| 7 the whole curve | the score at stricter and stricter overlap | Caicedo *et al.* 2019 |
| 8 the parameters | how far the count moves when we move each dial | Stirling *et al.* 2021 |

### 43b: Teaching a computer what a nucleus looks like

| step | what happens | source |
|---|---|---|
| 1 the models | loading two published networks, and what they weigh | Schmidt *et al.* 2018, Pachitariu *et al.* 2026 |
| 2 one field | the same crop, segmented three ways | Caicedo *et al.* 2019 |
| 3 the test set | all 50 fields, same rule, same score | Caicedo *et al.* 2019 |
| 4 the curve | the score as the overlap required gets stricter | Caicedo *et al.* 2019 |
| 5 four kinds of error | missed, extra, merged and split objects | Caicedo *et al.* 2019 |
| 6 the hard field | the one the hand-built pipeline could not do | Ma *et al.* 2024 |
| 7 what you still choose | the diameter, and the probability threshold | Pachitariu *et al.* 2026 |
| 8 noise | the same fields with fewer photons | Stringer *et al.* 2025 |

### 43c: The number you report

| step | what happens | source |
|---|---|---|
| 1 what the file says | reading the acquisition settings out of the TIFF | Rigano *et al.* 2021 |
| 2 resolution and sampling | what the objective can resolve, and what the pixel keeps | Nelson *et al.* 2021 |
| 3 one table per nucleus | area, shape and intensity, in micrometres | Carpenter *et al.* 2006 |
| 4 DNA content | the cell cycle, read off a histogram | Carpenter *et al.* 2006 |
| 5 the segmentation moves it | the same measurements from three sets of objects | Caicedo *et al.* 2019 |
| 6 background and illumination | what the subtraction decides | Carpenter *et al.* 2006 |
| 7 the screen's answer | per field summaries, and what a hit would look like | Caicedo *et al.* 2019 |
| 8 writing it down | OME-TIFF, OME-Zarr and what belongs beside the pixels | Moore *et al.* 2023, Sarkans *et al.* 2021 |

### 43d: When the nucleus is not in the middle

| step | what happens | source |
|---|---|---|
| 1 the tissue and the duplicates | reading the patches, the pixel size and the hand-drawn adipocytes | Sarkis *et al.* 2023 |
| 2 what a nucleus model finds | a model trained on haematoxylin and eosin, run on this tissue | Schmidt *et al.* 2018 |
| 3 where the nucleus actually sits | the position of each nucleus relative to its nearest adipocyte | Tratwal *et al.* 2020 |
| 4 growing cells out of nuclei | the standard rescue, and why it cannot work here | Bankhead *et al.* 2017 |
| 5 segmenting the compartment instead | optical density, holes in the tissue, watershed | Tratwal *et al.* 2020 |
| 6 a general model on an inverted image | Cellpose, asked for the hole rather than the cell | Pachitariu *et al.* 2026 |
| 7 the test that fixes it | keeping an object only if its inside is empty | Sarkis *et al.* 2023 |
| 8 the size distribution | what the measurement was for | Tratwal *et al.* 2020 |

## Real data to try

The lessons download these open data themselves.

| Data | Where from | Licence |
|---|---|---|
| 200 fields of stained nuclei with hand-drawn masks: the truth for segmentation | Broad Bioimage Benchmark Collection BBBC039 | CC0 / open, see source |
| 292 patches of human bone marrow stained with haematoxylin and eosin, with every adipocyte outlined by hand | Zenodo 7003909, the training data of MarrowQuant 2.0 | CC BY 4.0 |

## Sources

- Archit A, et al. (2025). Segment Anything for Microscopy. *Nature methods* 22:579-591. [doi](https://doi.org/10.1038/s41592-024-02580-4)
- Bankhead P, et al. (2017). QuPath: Open source software for digital pathology image analysis. *Scientific reports* 7:16878. [doi](https://doi.org/10.1038/s41598-017-17204-5)
- Caicedo JC, et al. (2019). Evaluation of Deep Learning Strategies for Nucleus Segmentation in Fluorescence Images. *Cytometry. Part A : the journal of the International Society for Analytical Cytology* 95:952-965. [doi](https://doi.org/10.1002/cyto.a.23863)
- Carpenter AE, et al. (2006). CellProfiler: image analysis software for identifying and quantifying cell phenotypes. *Genome biology* 7:R100. [doi](https://doi.org/10.1186/gb-2006-7-10-r100)
- Greenwald NF, et al. (2022). Whole-cell segmentation of tissue images with human-level performance using large-scale data annotation and deep learning. *Nature biotechnology* 40:555-565. [doi](https://doi.org/10.1038/s41587-021-01094-0)
- Ljosa V, Sokolnicki KL, Carpenter AE (2012). Annotated high-throughput microscopy image sets for validation. *Nature methods* 9:637. [doi](https://doi.org/10.1038/nmeth.2083)
- Ma J, et al. (2024). The multimodality cell segmentation challenge: toward universal solutions. *Nature methods* 21:1103-1113. [doi](https://doi.org/10.1038/s41592-024-02233-6)
- Moore J, et al. (2023). [OME-Zarr](../terms/image-metadata.md): a cloud-optimized bioimaging file format with international community support. *Histochemistry and cell biology* 160:223-251. [doi](https://doi.org/10.1007/s00418-023-02209-1)
- Nelson G, et al. (2021). QUAREP-LiMi: A community-driven initiative to establish guidelines for quality assessment and [reproducibility](../terms/reproducibility.md) for instruments and images in light microscopy. *Journal of microscopy* 284:56-73. [doi](https://doi.org/10.1111/jmi.13041)
- Pachitariu M, Rariden M, Stringer C (2026). Cellpose4: improved generalization for biological segmentation. *Nature methods*. [doi](https://doi.org/10.1038/s41592-026-03283-8)
- Pachitariu M, Stringer C (2022). Cellpose 2.0: how to train your own model. *Nature methods* 19:1634-1641. [doi](https://doi.org/10.1038/s41592-022-01663-4)
- Rigano A, et al. (2021). Micro-Meta App: an interactive tool for collecting microscopy metadata based on community specifications. *Nature methods* 18:1489-1495. [doi](https://doi.org/10.1038/s41592-021-01315-z)
- Sarkans U, et al. (2021). REMBI: Recommended Metadata for Biological Images-enabling reuse of microscopy data in biology. *Nature methods* 18:1418-1422. [doi](https://doi.org/10.1038/s41592-021-01166-8)
- Schmidt U, Weigert M, Broaddus C, Myers G (2018). Cell Detection with Star-Convex Polygons. *Lecture Notes in Computer Science Medical Image Computing and Computer Assisted Intervention – MICCAI 2018*:265-273. [doi](https://doi.org/10.1007/978-3-030-00934-2_30)
- Stirling DR, et al. (2021). CellProfiler 4: improvements in speed, utility and usability. *BMC bioinformatics* 22:433. [doi](https://doi.org/10.1186/s12859-021-04344-9)
- Stringer C, Pachitariu M (2025). Cellpose3: one-click image restoration for improved cellular segmentation. *Nature methods* 22:592-599. [doi](https://doi.org/10.1038/s41592-025-02595-5)
- Tratwal J, et al. (2020). MarrowQuant Across Aging and Aplasia: A Digital Pathology [Workflow](../terms/workflow.md) for Quantification of Bone Marrow Compartments in Histological Sections. *Frontiers in endocrinology* 11:480. [doi](https://doi.org/10.3389/fendo.2020.00480)
- Waisman A, Norris AM, Elías Costa M, Kopinke D (2021). Automatic and unbiased segmentation and quantification of myofibers in skeletal muscle. *Scientific reports* 11:11793. [doi](https://doi.org/10.1038/s41598-021-91191-6)

<!-- BEGIN crossref:nav -->
---

Previous: [Topic 41: PacBio HiFi sequencing](topic-41-pacbio-hifi-sequencing.md) | [All topics](../../README.md#topics)
<!-- END crossref:nav -->
