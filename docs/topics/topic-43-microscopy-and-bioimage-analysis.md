# Topic 43: Microscopy and bioimage analysis

**Notebook:** `43a` [Python](../../modules/43_microscopy_and_bioimage_analysis/43a_from_a_picture_to_a_count.ipynb), step 44 of 44 in the [reading order](../guide/reading-order.md).

## The question

A microscope image of stained nuclei is a grid of numbers. Counting the cells in it means deciding, for every pixel, whether it belongs to a nucleus and to which one. How is that decision made, how close does it come to what an expert drew by hand, and how much does the count depend on the numbers we picked along the way?

## The biology in one picture

![A five panel figure showing the CellProfiler interface, a pipeline diagram, illumination correction and outlined cells](../../modules/43_microscopy_and_bioimage_analysis/figures/Carpenter2006_fig1.jpg)

**Figure 1. What an image analysis pipeline does.** Panel (a) is the CellProfiler window with a list of modules on the left, run in order from top to bottom. Panel (b) is the same pipeline as a diagram. Original images go through image processing modules, then illumination correction modules, then object identification modules. Those turn the grey picture into coloured objects, one colour per nucleus or cell. Measurement modules come last, and turn each object into a row of numbers. Panel (c) shows four raw fields on the left, visibly brighter in the middle than at the edges, and the same fields on the right after illumination correction, now even. Panel (d) shows three histograms of DNA content on a log scale, from raw images, from images corrected by CellProfiler, and from images corrected with a white reference. The raw histogram is a broad smear, and both corrected ones are a sharp [peak](../terms/peak.md). Panel (e) shows a human cell field and a Drosophila cell field, each as the original DNA and actin images and as the outlines the software drew.

**What to take from it:** the picture becomes a number in a fixed order of steps, and each step is a decision taken by software, not a measurement [read](../terms/read.md) off the microscope. Panel (d) is the warning. The same cells, the same stain and the same camera gave a smear or a peak depending on a processing step taken before anything was counted.

*Source: Figure 1 of Carpenter et al. (2006), Genome Biology 7:R100, [10.1186/gb-2006-7-10-r100](https://doi.org/10.1186/gb-2006-7-10-r100), CC BY.*

## Key equations

**An image is a matrix.** A grey image is a function $I(y, x)$ from pixel positions to numbers. Here the numbers are 16 bit integers from a 12 bit camera, so they run from 0 to 4095. There is no unit attached. A value of 300 means the camera counted enough photons at that pixel to reach level 300, and nothing more.

**Blurring is a [convolution](../terms/convolution.md).** Replacing every pixel by a weighted average of its neighbours is

$$(I * g)(y, x) \;=\; \sum_{j}\sum_{i} I(y-j,\; x-i)\, g(j, i) \tag{43.1}$$

where $g$ is a small matrix of weights, the kernel. With Gaussian weights

$$g(j, i) \;\propto\; \exp\!\left(-\frac{j^2 + i^2}{2\sigma^2}\right) \tag{43.2}$$

the result is a smoothed image: camera noise, which is independent from pixel to pixel, is averaged away, while a nucleus, which is tens of pixels wide, is barely touched. The price is that edges move. A blur of $\sigma$ pixels makes every boundary about $\sigma$ pixels less certain.

**Otsu's threshold.** To split the pixels into [background](../terms/background.md) and foreground we need one number $t$. Otsu's method picks the $t$ that makes the two groups as different as possible. Let $\omega_0(t)$ and $\omega_1(t)$ be the fraction of pixels below and above $t$, and $\mu_0(t)$, $\mu_1(t)$ their mean values. The between class variance is

$$\sigma_b^2(t) \;=\; \omega_0(t)\,\omega_1(t)\,\bigl(\mu_1(t) - \mu_0(t)\bigr)^2 \tag{43.3}$$

and the threshold is the $t$ that makes it largest. It needs no parameter and no training, which is why it has been the default for forty years. It assumes the histogram has two humps. When a field is mostly background with a few faint cells, that assumption fails, and step 8 shows what happens then.

**The distance transform and the watershed.** For every foreground pixel, the distance transform gives the distance to the nearest background pixel. Inside a round nucleus it has a single high point in the middle. Inside two touching nuclei it has two high points with a dip between them. Turning it upside down makes a surface with a basin per nucleus. The watershed fills those basins from their lowest points and builds a wall where two filling basins meet, which is the line we could not see in the picture.

**Intersection over union.** Two objects, a true one $T$ and a predicted one $P$, overlap by

$$\mathrm{IoU}(T, P) \;=\; \frac{|T \cap P|}{|T \cup P|} \tag{43.4}$$

which is 1 for a perfect match and 0 for no overlap at all. A predicted object counts as correct when its IoU with a true object is above a threshold, usually 0.5. Above 0.5 the match is unique. Two predicted objects cannot both cover more than half of the same true object, so each true object has at most one match, and the matching needs no tie breaking.

**[Precision](../terms/precision-and-recall.md), recall and $F_1$.** With $tp$ matched pairs, $fp$ predicted objects left over and $fn$ true objects left over,

$$\text{precision} = \frac{tp}{tp+fp}, \qquad \text{recall} = \frac{tp}{tp+fn}, \qquad F_1 = \frac{2\,tp}{2\,tp + fp + fn} \tag{43.5}$$

$F_1$ counts whole objects, not pixels. That is the point of using it here. A pipeline that covers 95 per cent of the stained pixels but merges every touching pair looks excellent by pixel overlap and is useless for counting cells.

## The steps, and where they come from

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

## Real data to try

The lessons download these open data themselves.

| Data | Where from | Licence |
|---|---|---|
| 200 fields of stained nuclei with hand-drawn masks: the truth for segmentation | Broad Bioimage Benchmark Collection BBBC039 | CC0 / open, see source |

## Sources

- Caicedo JC, et al. (2019). Evaluation of Deep Learning Strategies for Nucleus Segmentation in Fluorescence Images. *Cytometry. Part A : the journal of the International Society for Analytical Cytology* 95:952-965. [doi](https://doi.org/10.1002/cyto.a.23863)
- Carpenter AE, et al. (2006). CellProfiler: image analysis software for identifying and quantifying cell phenotypes. *Genome biology* 7:R100. [doi](https://doi.org/10.1186/gb-2006-7-10-r100)
- Ljosa V, Sokolnicki KL, Carpenter AE (2012). Annotated high-throughput microscopy image sets for validation. *Nature methods* 9:637. [doi](https://doi.org/10.1038/nmeth.2083)
- Stirling DR, et al. (2021). CellProfiler 4: improvements in speed, utility and usability. *BMC bioinformatics* 22:433. [doi](https://doi.org/10.1186/s12859-021-04344-9)

<!-- BEGIN crossref:nav -->
---

Previous: [Topic 41: PacBio HiFi sequencing](topic-41-pacbio-hifi-sequencing.md) | [All topics](../../README.md#topics)
<!-- END crossref:nav -->
