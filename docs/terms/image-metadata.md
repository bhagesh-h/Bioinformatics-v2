# Image metadata

<!-- find: ome-tiff|ome-zarr|rembi|metadata|image metadata|quarep|provenance -->

**In words.** The numbers that make pixels mean something: the pixel size, the objective, the channel and filter, the exposure, the binning and the bit depth, plus the processing steps and software versions a person added afterwards. Most of the first group is written into the file by the microscope, often in a vendor tag that standard readers ignore. None of the second group is, unless someone writes it. OME-TIFF and OME-Zarr are the formats that carry both in standard places.

**Example.** One field of a public collection held its objective, numerical aperture, filter, exposure, binning, bit depth, chip temperature, plate barcode and well, all inside a MetaMorph tag. The one standard field for the pixel size held 72 dots per inch, which taken literally means 353 micrometres per pixel. See [[pixel-size-and-sampling]].

<!-- BEGIN crossref:where -->
**Where it appears.** [Topic 43: Microscopy and bioimage analysis](../topics/topic-43-microscopy-and-bioimage-analysis.md), lesson `43c`.
<!-- END crossref:where -->
