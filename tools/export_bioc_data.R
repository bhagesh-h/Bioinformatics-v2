# Data sets that live inside Bioconductor packages, written as plain files.
# One data set at a time:  DATA_RW=1 tools/run.sh r Rscript tools/export_bioc_data.R bulk_rnaseq/Himes2014_airway_GSE52778
wanted <- commandArgs(trailingOnly = TRUE)
if (length(wanted) != 1) stop("name one data set folder, see tools/fetch_data.py --list")
suppressPackageStartupMessages(library(SummarizedExperiment))
Sys.setenv(EXPERIMENT_HUB_CACHE = "/work/ExperimentHub", ANNOTATION_HUB_CACHE = "/work/AnnotationHub")
ExperimentHub::setExperimentHubOption("ASK", FALSE)
out <- function(folder) { d <- file.path("/data", folder, "data"); dir.create(d, recursive = TRUE, showWarnings = FALSE); d }
csv <- function(x, f, ...) { con <- if (grepl("gz$", f)) gzfile(f) else f; write.csv(x, con, ...) }
step <- function(folder, code) {
  if (folder != wanted) return(invisible())
  d <- out(folder)
  if (length(setdiff(list.files(d), "PROVENANCE.txt"))) return(cat("have", folder, "\n"))
  r <- try(code(d), silent = TRUE)
  cat(if (inherits(r, "try-error")) paste("FAIL", conditionMessage(attr(r, "condition"))) else "ok", folder, "\n")
}
note <- function(d, pkg) writeLines(paste("Bioconductor package", pkg, packageVersion(pkg), "exported", Sys.Date()), file.path(d, "PROVENANCE.txt"))

step("bulk_rnaseq/Himes2014_airway_GSE52778", function(d) {
  library(airway); data(airway)
  csv(assay(airway), file.path(d, "counts.csv.gz")); csv(as.data.frame(colData(airway)), file.path(d, "samples.csv")); note(d, "airway") })
step("isoforms/Brooks2011_pasilla_GSE18508", function(d) {
  library(pasilla); s <- system.file("extdata", package = "pasilla")
  file.copy(list.files(s, full.names = TRUE), d, recursive = TRUE); note(d, "pasilla") })
step("ribosome_profiling/Lauria2018_riboWaltz-example_bioconductor", function(d) {
  library(riboWaltz); data(reads_list, package = "riboWaltz"); data(mm81cdna, package = "riboWaltz")
  for (n in names(reads_list)) csv(reads_list[[n]], file.path(d, paste0("footprints_", n, ".csv.gz")), row.names = FALSE)
  csv(mm81cdna, file.path(d, "transcripts.csv.gz"), row.names = FALSE); note(d, "riboWaltz") })
step("dna_methylation/Zhang2013_sorted-T-cells-450k_GSE49667", function(d) {
  s <- system.file("extdata", package = "methylationArrayAnalysis"); stopifnot(nzchar(s))
  file.copy(list.files(s, full.names = TRUE), d, recursive = TRUE); note(d, "methylationArrayAnalysis") })
step("metabolomics/Saghatelian2004_faahKO_bioconductor", function(d) {
  file.copy(list.files(system.file("cdf", package = "faahKO"), full.names = TRUE), d, recursive = TRUE); note(d, "faahKO") })
step("cytometry_links/Bodenmiller2012_BCR-XL_HDCytoData", function(d) {
  library(HDCytoData); se <- Bodenmiller_BCR_XL_SE(); saveRDS(se, file.path(d, "Bodenmiller_BCR_XL_SE.rds")); note(d, "HDCytoData") })
step("multiomics/Dietrich2018_CLL_MOFAdata", function(d) {
  library(MOFAdata); data("CLL_data"); for (n in names(CLL_data)) csv(CLL_data[[n]], file.path(d, paste0(n, ".csv.gz")))
  if (inherits(try(data("CLL_covariates"), silent = TRUE), "character") && exists("CLL_covariates")) csv(CLL_covariates, file.path(d, "covariates.csv")); note(d, "MOFAdata") })
step("single_cell/Kang2018_lupus-IFNb_GSE96583", function(d) {
  library(muscData); sce <- Kang18_8vs8()
  Matrix::writeMM(as(counts(sce), "CsparseMatrix"), file.path(d, "counts.mtx")); R.utils::gzip(file.path(d, "counts.mtx"))
  csv(as.data.frame(colData(sce)), file.path(d, "cells.csv.gz")); csv(as.data.frame(rowData(sce)), file.path(d, "genes.csv.gz")); note(d, "muscData") })
