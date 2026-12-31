# Topic 32: Metabolomics

**Notebook:** `32a` [R](../../modules/32_metabolomics/32a_from_raw_files_to_features.Rmd), `32b` [R](../../modules/32_metabolomics/32b_quality_control_and_normalisation.Rmd), `32c` [R](../../modules/32_metabolomics/32c_which_molecules_differ.Rmd), step 35 of 44 in the [reading order](../guide/reading-order.md).

## The question

- **32a, From raw files to a table of features.** Twelve mice, six of them missing one enzyme. Which small molecules pile up when that enzyme is gone, and how do we get from raw instrument files to a table we can count?
- **32b, Quality control and [normalisation](../terms/normalisation.md).** Lesson 32a turned twelve files into a table of 662 features. How much of that table is the mouse, and how much is the run? And what should we divide by before we compare anything?
- **32c, Which molecules differ, and what are they?** Six mice are missing the enzyme FAAH and six are not. Which of the 662 features differ, how sure are we, and can we say what any of them is?

## The biology in one picture

![How FAAH ends a lipid signal](../../modules/32_metabolomics/figures/Ramer2019_fig1.jpg)

**Figure 1. Where FAAH acts.** The drawing follows a lipid signal from the receptor to the enzyme that destroys it. At the top are the membrane receptors CB1 and CB2, GPR55 and TRPV1. In the middle a fatty acid binding protein, FABP, carries the lipid through the watery inside of the cell. On the left MAGL cuts a monoacylglycerol such as 2-AG into glycerol and a free fatty acid. On the right FAAH cuts an N-acylethanolamine such as anandamide into a free fatty acid and ethanolamine. The structures of both reactions are drawn out. At the bottom the same lipids reach PPAR, a receptor that sits on DNA.

**What to take from it:** look at the right-hand reaction. Take FAAH away and the molecule on its left has nowhere to go. That is the prediction this lesson tests.

*Source: Figure 1 of Ramer et al. (2019), Front Pharmacol 10:430, [10.3389/fphar.2019.00430](https://doi.org/10.3389/fphar.2019.00430). CC BY.*

## Key equations

### 32a: From raw files to a table of features

**A mass trace.** Take one ion and follow it across the spectra. Its m/z wobbles a little from scan to scan. The wobble is measured in [parts per million](../terms/parts-per-million.md):

$$\text{ppm} = 10^{6}\,\frac{m_{\text{measured}} - m_{\text{true}}}{m_{\text{true}}} \tag{32.1}$$

A trace is a run of measurements whose m/z stay inside a chosen ppm window. The `ppm` setting of the [peak](../terms/peak.md) finder sets how far members of one trace may drift apart. It does not set how close the measured mass is to the true mass of the compound.

**Finding a peak in a trace.** The intensity along a trace rises and falls. The method used here, centWave, slides a wave across it and asks how well the wave fits at each point. The wave is the second derivative of a Gaussian, known as the Mexican hat:

$$\psi_{s}(t) = \frac{2}{\sqrt{3s}\,\pi^{1/4}}\left(1 - \frac{t^{2}}{s^{2}}\right)e^{-t^{2}/(2s^{2})} \tag{32.2}$$

The width of the wave is set by the scale $s$. A wave much narrower than the peak fits poorly, and so does a wave much wider.

![The Mexican hat at three widths](../../modules/32_metabolomics/figures/Tautenhahn2008_fig5.jpg)

**Figure 3. The shape that is slid along the signal.** Three curves, all the same wave at different scales. The solid line is scale 1, narrow and tall. The dash-dot line is scale 2. The dashed line is scale 8, low and wide. Each has one positive hump in the middle and a negative dip on either side.

**What to take from it:** the dips are the point. A wave with negative sides scores high on a hump that sits on a flat baseline, and low on a slope. That is what separates a peak from drifting [background](../terms/background.md).

*Source: Figure 5 of Tautenhahn et al. (2008), BMC Bioinformatics 9:504, [10.1186/1471-2105-9-504](https://doi.org/10.1186/1471-2105-9-504). CC BY.*

**Choosing the scale.** The wave is run at many scales at once. The result is a grid of numbers, one per time point and scale, called the wavelet coefficients. A real peak shows up as a ridge of high coefficients that survives across several scales. The scale at which the ridge is strongest gives the width of the peak, and the position gives its centre.

![Wavelet coefficients and the peaks they find](../../modules/32_metabolomics/figures/Tautenhahn2008_fig6.jpg)

**Figure 4. From coefficients to peak boundaries.** The lower panel shows one extracted ion chromatogram as a black line, with three peaks of different widths. The green dashed curves are the Gaussian shapes fitted to the three peaks that were found. The upper panel is the grid of wavelet coefficients, time along the bottom and scale up the side, with bright colours for high values. A cross marks the scale at which each peak scored best. The narrow first peak is found at a small scale, the two broad later peaks at larger scales.

**What to take from it:** the crosses sit at three different heights. One fixed peak width would have missed two of these three peaks.

*Source: Figure 6 of Tautenhahn et al. (2008), BMC Bioinformatics 9:504, [10.1186/1471-2105-9-504](https://doi.org/10.1186/1471-2105-9-504). CC BY.*

**Is it tall enough.** Around each peak the software estimates the local noise and the baseline. The signal to noise ratio is the height of the peak above the baseline divided by that noise. The `snthresh` setting is the smallest ratio that is still accepted. The `noise` setting works earlier and more bluntly: measurements below it are not even considered.

**Putting the same peak in different files together.** Each file is searched on its own, so the same compound gives twelve separate peaks. Grouping them is called correspondence. The method used here looks at one narrow m/z slice at a time, takes the [retention times](../terms/retention-time.md) of all peaks in that slice, and smooths them into a density:

$$\hat{f}(t) = \frac{1}{n h}\sum_{i=1}^{n} K\!\left(\frac{t - t_i}{h}\right) \tag{32.3}$$

$K$ is a Gaussian and $h$ is the bandwidth, the `bw` setting. Each hump in the density becomes one feature. A wide bandwidth merges neighbouring peaks into one feature, a narrow one splits them.

**Pulling the files onto a common time axis.** Columns age and pressure drifts, so the same compound comes off a little earlier or later in different runs. The correction used here first finds features that appear exactly once in every file. Those are the anchors. For each file it then takes the differences between that file's times and the median times. A smooth curve is fitted through those differences by local regression, with the `span` setting, and the whole file is shifted by that curve.

**Filling the holes.** After grouping, a feature can be missing in a file for two reasons. The compound may really be absent, or the peak finder may have been a little too strict. Gap filling goes back to the raw data, takes the m/z and time box agreed by the other files, and integrates whatever signal is inside it. The result is an honest number, often a small one, instead of a missing value.

### 32b: Quality control and normalisation

**Relative standard deviation.** For one feature across a set of samples that should be the same, divide the standard deviation by the mean:

$$\text{RSD} = \frac{s}{\bar{x}} \tag{32.4}$$

In [pooled quality control](../terms/pooled-quality-control.md) samples the usual rule is to drop a feature whose RSD is above 0.20 or 0.30. Here there are no such samples, so the closest thing is the spread inside one [genotype](../terms/genotype.md). That number mixes the measurement error with real differences between mice, so it can only be [read](../terms/read.md) as an upper limit.

**The [dispersion](../terms/dispersion.md) ratio.** The better measure, when quality control samples exist, compares the two spreads directly:

$$D = \frac{s_{\text{QC}}}{s_{\text{sample}}} \tag{32.5}$$

$s_{\text{QC}}$ is the standard deviation across the pooled quality control samples and $s_{\text{sample}}$ the standard deviation across the biological samples. Broadhurst et al. 2018 ask for three things before a feature is kept. It is detected in more than 70 per cent of samples. Its RSD in the quality controls is below 20 or 30 per cent, depending on the sample type. And its dispersion ratio is below 50 per cent, preferably much lower. The first of those three can be checked here. The other two cannot.

**Why the logarithm.** Peak areas are multiplicative. A feature measured at ten million varies by hundreds of thousands, and one measured at ten thousand varies by hundreds. Taking the logarithm turns a constant relative error into a constant absolute one, which is what a t test assumes.

**Three ways to divide out a sample factor.** Each one picks a different number for each sample and divides the whole column by it.

* total area: the sum of all features in that sample;
* median: the median feature in that sample;
* [probabilistic quotient normalisation](../terms/probabilistic-quotient-normalisation.md): for each feature, the ratio of that sample to a reference sample, and then the median of those ratios.

The third one is from Dieterle et al. 2006. Write $x_{ij}$ for feature $i$ in sample $j$ and $r_i$ for the reference, which is the median of the samples after a first [pass](../terms/circular-consensus.md) of total area normalisation. The factor for sample $j$ is

$$f_j = \underset{i}{\mathrm{median}}\;\frac{x_{ij}}{r_i} \tag{32.6}$$

and the corrected values are $x_{ij} / f_j$. The idea is that most features do not change between samples, so most of those ratios carry only the dilution. Taking the median ignores the few that do change. The total area does the opposite: a handful of large features that really differ will move the sum, and then every other feature in that sample is pushed the other way.

### 32c: Which molecules differ, and what are they?

**Comparing six against six.** For one feature, take the log2 of the normalised area, and compare the six knockout values with the six wild type values with Welch's t test. The test gives a p value, the chance of seeing a difference at least this large if the two groups came from the same distribution.

**662 tests at once.** With 662 features and a threshold of 0.05, about 33 features would pass by chance alone. The [Benjamini](../terms/benjamini-hochberg.md) and Hochberg procedure fixes this. Sort the p values, and for the one in position $k$ out of $n$ compute

$$q_k = \min_{j \ge k}\; \frac{n\,p_j}{j} \tag{32.7}$$

A cut at $q < 0.05$ promises that about 5 per cent of what is called significant is wrong. Bonferroni is the stricter relative: it multiplies every p value by $n$, and promises that no single false call is likely at all.

**What a mass tells you.** A measured m/z is one number. The formula that produced it is many numbers: a count of carbon, hydrogen, nitrogen, oxygen and sulphur atoms. Each count combination has an exact mass, and the question is how many of them land inside the measurement error. The instrument in this data set reports m/z on a grid of 0.1, so the window is wide and the number of candidate formulas is large. Two rules cut the list a little. Hydrogen cannot be more than $2C + 2 + N$, and the ring plus double bond equivalent

$$\text{RDBE} = C - \frac{H}{2} + \frac{N}{2} + 1 \tag{32.8}$$

cannot be negative.

**What an isotope tells you.** About 1.07 per cent of carbon atoms are [carbon 13](../terms/isotope-pattern.md), which is one mass unit heavier. A molecule with $n$ carbon atoms therefore has a copy at one mass unit higher, and that copy is about $n \times 0.0107$ as tall as the main signal. Turn that around and the height ratio counts the carbon atoms. This works without any database and without fragmentation.

**The five [levels of confidence](../terms/identification-confidence.md).** Schymanski et al. 2014 set out what may be claimed. Level 5 is an exact mass of interest and nothing more. Level 4 is an unequivocal molecular formula. Level 3 is a tentative candidate, where the evidence fits a class of compounds but cannot choose between them. Level 2 is a probable structure, from a [library](../terms/library.md) spectrum or from diagnostic fragments. Level 1 is a confirmed structure, where a pure standard was run on the same instrument and matched in both mass and retention time. The data in this lesson carries no fragmentation at all, so nothing here can go above level 4, and the mass resolution keeps it below that too.

## Real data to try

The lessons download these open data themselves.

| Data | Where from | Licence |
|---|---|---|
| LC-MS of spinal cord, FAAH knock-out and wild-type mice | Bioconductor faahKO | open, see package |

## Sources

- Benjamini Y, Hochberg Y (1995). Controlling the False Discovery Rate: A Practical and Powerful Approach to [Multiple Testing](../terms/multiple-testing.md). *Journal of the Royal Statistical Society Series B: Statistical Methodology* 57:289-300. [doi](https://doi.org/10.1111/j.2517-6161.1995.tb02031.x)
- Blaženović I, Kind T, Ji J, Fiehn O (2018). Software Tools and Approaches for Compound Identification of LC-MS/MS Data in Metabolomics. *Metabolites* 8:E31. [doi](https://doi.org/10.3390/metabo8020031)
- Broadhurst D, et al. (2018). Guidelines and considerations for the use of system suitability and quality control samples in [mass spectrometry](../terms/mass-spectrometry.md) assays applied in untargeted clinical metabolomic studies. *Metabolomics : Official journal of the Metabolomic Society* 14:72. [doi](https://doi.org/10.1007/s11306-018-1367-3)
- Dieterle F, Ross A, Schlotterbeck G, Senn H (2006). Probabilistic quotient normalization as robust method to account for dilution of complex biological mixtures. Application in 1H NMR metabonomics. *Analytical chemistry* 78:4281-4290. [doi](https://doi.org/10.1021/ac051632c)
- Dunn WB, et al. (2011). Procedures for large-scale metabolic profiling of serum and plasma using gas chromatography and liquid chromatography coupled to mass spectrometry. *Nature protocols* 6:1060-1083. [doi](https://doi.org/10.1038/nprot.2011.335)
- Dührkop K, et al. (2019). SIRIUS 4: a rapid tool for turning tandem mass spectra into metabolite structure information. *Nature methods* 16:299-302. [doi](https://doi.org/10.1038/s41592-019-0344-8)
- Ramer R, Schwarz R, Hinz B (2019). Modulation of the Endocannabinoid System as a Potential Anticancer Strategy. *Frontiers in pharmacology* 10:430. [doi](https://doi.org/10.3389/fphar.2019.00430)
- Rankin L, Fowler CJ (2020). The Basal Pharmacology of Palmitoylethanolamide. *International journal of molecular sciences* 21:E7942. [doi](https://doi.org/10.3390/ijms21217942)
- Saghatelian A, et al. (2004). Assignment of endogenous substrates to enzymes by global metabolite profiling. *Biochemistry* 43:14332-14339. [doi](https://doi.org/10.1021/bi0480335)
- Schymanski EL, et al. (2014). Identifying small molecules via high resolution mass spectrometry: communicating confidence. *Environmental science & technology* 48:2097-2098. [doi](https://doi.org/10.1021/es5002105)
- Smith CA, Want EJ, O'Maille G, Abagyan R, Siuzdak G (2006). XCMS: processing mass spectrometry data for metabolite profiling using nonlinear peak [alignment](../terms/alignment.md), matching, and identification. *Analytical chemistry* 78:779-787. [doi](https://doi.org/10.1021/ac051437y)
- Sumner LW, et al. (2007). Proposed minimum reporting standards for chemical analysis Chemical Analysis Working Group (CAWG) Metabolomics Standards Initiative (MSI). *Metabolomics : Official journal of the Metabolomic Society* 3:211-221. [doi](https://doi.org/10.1007/s11306-007-0082-2)
- Tautenhahn R, Böttcher C, Neumann S (2008). Highly sensitive feature detection for high resolution LC/MS. *BMC bioinformatics* 9:504. [doi](https://doi.org/10.1186/1471-2105-9-504)
- Wang M, et al. (2016). Sharing and community curation of mass spectrometry data with Global Natural Products Social Molecular Networking. *Nature biotechnology* 34:828-837. [doi](https://doi.org/10.1038/nbt.3597)

<!-- BEGIN crossref:nav -->
---

Previous: [Topic 48: Affinity proteomics: Olink](topic-48-affinity-proteomics-olink.md) | Next: [Topic 34: Protein sequence and structure](topic-34-protein-sequence-and-structure.md) | [All topics](../../README.md#topics)
<!-- END crossref:nav -->
