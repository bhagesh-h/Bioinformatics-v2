# Pixel size and sampling

<!-- find: pixel size|abbe limit|nyquist|numerical aperture|undersampl\w*|resolution limit|physical size -->

**In words.** Two different numbers. The resolution limit is what the objective can separate, set by the wavelength and the numerical aperture. The pixel size is what the camera recorded. To keep the detail the lens delivered, the pixel must be at most half the resolution limit. A coarser pixel is undersampling, which is often the right choice and is always a decision. Areas carry the square of any error in the pixel size.

**Formula.** $d = \lambda / (2\,\mathrm{NA})$, and the pixel must be at most $d/2$

**Example.** A 20x NA 0.45 objective resolves 512 nanometres at an emission of 461, so it needs pixels of 256 nanometres. The camera, binned two by two, gave 645, which is two and a half times coarser. Counting nuclei and summing their intensity survive that; measuring anything inside the nucleus does not. See [[image-metadata]].

<!-- BEGIN crossref:where -->
**Where it appears.** [Topic 43: Microscopy and bioimage analysis](../topics/topic-43-microscopy-and-bioimage-analysis.md), lessons `43c`, `43d`.
<!-- END crossref:where -->
