# Packages for goldstandard/r, on top of the Bioconductor 3.24 image.
pkgs <- c("DESeq2","edgeR","limma","airway","apeglm","ashr","IHW","tximport","tximeta","DEXSeq","DRIMSeq","stageR","pasilla",
  "org.Hs.eg.db","org.Mm.eg.db","org.Dm.eg.db","oligo","affy","pd.hugene.1.0.st.v1","hugene10sttranscriptcluster.db","sva",
  "clusterProfiler","fgsea","msigdbr","goseq","ReactomePA","GSEABase",
  "minfi","minfiData","missMethyl","DMRcate","IlluminaHumanMethylation450kmanifest","IlluminaHumanMethylation450kanno.ilmn12.hg19","methylationArrayAnalysis","FlowSorted.Blood.450k","bsseq",
  "dada2","phyloseq","decontam","ANCOMBC","DECIPHER","phangorn","vegan",
  "xcms","faahKO","msdata","MsExperiment","Spectra","pcaMethods","MSstats","msqrob2","QFeatures","DEP","msdata",
  "CATALYST","diffcyt","HDCytoData","FlowSOM","flowCore",
  "WGCNA","MOFA2","MOFAdata","mixOmics","SNFtool","GENIE3",
  "susieR","coloc","LDlinkR","ieugwasr","MendelianRandomization","data.table","R.utils",
  "slingshot","tradeSeq","SingleCellExperiment","scater","scran","scDblFinder","DropletUtils","muscat","muscData","glmGamPoi","batchelor",
  "DiffBind","csaw","ChIPseeker","TxDb.Hsapiens.UCSC.hg38.knownGene","chromVAR","motifmatchr","JASPAR2020","TFBSTools","BSgenome.Hsapiens.UCSC.hg38",
  "riboWaltz","spatialLIBD","BayesSpace","SpatialExperiment","maftools","MutationalPatterns","BSgenome.Hsapiens.UCSC.hg19","optparse","jsonlite","powsimR","RNASeqPower","immunarch")
BiocManager::install(setdiff(unique(pkgs), rownames(installed.packages())), Ncpus = 16, ask = FALSE, update = FALSE)
missing <- setdiff(unique(pkgs), rownames(installed.packages()))
cat("NOT INSTALLED:", missing, "\n")
ip <- installed.packages()[, c("Package", "Version")]
write.table(ip, "/versions.txt", quote = FALSE, row.names = FALSE, sep = "\t")
