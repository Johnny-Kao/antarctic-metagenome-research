# Candidate binning pilot — 2026-12-31

Objective: use the existing full WA.075 SRR10156263 MEGAHIT assembly to test whether contig k141_5185 is grouped into a genome-like bin and produce a reproducible input for later quality/novelty assessment. Contig-based binning is an exploratory approach; no new species inference.

Inputs: GitHub release pilot-wa075-megahit-monitor-v1 final.contigs.fa.gz, compare uncompressed SHA-256 with release contigs-sha256.txt and prior recorded hash 57546c966edf3eb76ffb2e4c2fecb824c70079881a3b74de209a75a5882b1f97. Existing WA.075 raw reads and assembly source remain authoritative.

Method: MetaBAT2 v2.15, default minimum contig size 2500 bp, without per-contig coverage data (composition only), on the entire assembly with fixed random seed and record full command, versions, resource use, bin checksums and whether candidate was assigned. This choice is a rapid preliminary test, not a replacement for coverage-informed binning. No bin assignment is not biological absence. Candidate bin alone is not a species or a validated MAG. No depth covariates, CheckM2, contamination/chimerism checks, reference classification, ANI, independent reads verification or phylogeny have yet been performed. Next if a candidate bin exists: quality estimation, coverage and read support, reference screening. A no-bin result should trigger coverage-informed or other binning/alternative viral and plasmid analyses, not conclude candidate is uninteresting.

Publish all produced bins and summary as durable GitHub release, no hidden exclusions; keep failed diagnostics.

## Broader index screen

Independently screen all 32 contigs >=10,000 bp in the verified WA.075 assembly against 20 additional published per-run k31 scaled=1000 sketches, excluding source and prior comparison runs. Select the 20 smallest eligible assets for this bounded pilot; this is biased and not representative and does not cover all 355 indices. Verify individual sketch hashes, preserve all counts and explicit per-run errors. Shared k-mers are leads, not whole sequence or species. One sample's long contigs do not explore all data. Future wider discovery must consider other samples' assemblies and unassembled reads.

First binning run 52786496890 failed before analysis because Ubuntu MetaBAT2 rejects --version. Workflow fixed to read dpkg version and restarted as 52786860030; inspect actual results before claims.

## Execution and result checkpoint

[Composition-only binning 52786860030](https://github.com/Johnny-Kao/antarctic-metagenome-research/actions/runs/52786860030) succeeded after correcting an unsupported --version argument. Five bins were produced, but contig k141_5185 was not assigned to any bin. [Published bins and diagnostics](https://github.com/Johnny-Kao/antarctic-metagenome-research/releases/tag/candidate-k141-binning-52786860030). No depth covariates or bin quality analysis were used; no bin assignment does not demonstrate absence, or that the sequence is not part of a novel genome. Next test coverage-informed binning and alternative mobile/viral origin, not a biological negative.

[20-sample 32-contig screening 52787018002](https://github.com/Johnny-Kao/antarctic-metagenome-research/actions/runs/52787018002) triggered and was still preparing inputs at last check. Sample selection is biased by signature size, 20 is not 355, and failures must be audited.

## Coverage-informed continuation

To improve on the initial composition-only grouping, restore checksum-verified full WA.075 fastp-filtered paired FASTQ from pilot-wa075-fastp-v1, map all reads to the entire verified WA.075 assembly, calculate per-contig depth from sorted BAM with MetaBAT's jgi_summarize_bam_contig_depths, and run MetaBAT2 with depth input, 4 threads and fixed seed. Preserve commands, software versions, source checksums, depth table, bin FASTAs, candidate assignment, and diagnostics. Verify all source parts and reconstructed files. Resource failure is not a biological negative. Contamination, read misassignment to similar strains, CheckM2 quality, taxonomy and novelty are NOT TESTED, including if the target lands in a bin. Two mates are preserved. This remains one assembly and not all-sample reconstruction.

Started coverage-informed binning [run 52787352759](https://github.com/Johnny-Kao/antarctic-metagenome-research/actions/runs/52787352759) using workflow commit e8b3e966a626947bb0a905ab17b766c640288df3; no result established until job completes. The broad screen remains run 52787018002; inspect all per-run failure entries as job-level success permits partial failures.


### 20-index pilot result

[Run 52787018002](https://github.com/Johnny-Kao/antarctic-metagenome-research/actions/runs/52787018002) completed. All 20 selected signatures passed checksum verification; 640 contig-run rows generated without recorded per-run errors. Under the previously used exploratory threshold of >=2 sampled hashes and >=20% of a contig's sampled hashes, only k141_5185 among the 32 long contigs matched, in 7 of 20 runs. These are 20 smallest eligible indices, not representative samples, and shared hashes do not establish genome identity, full-contig presence or biological independence. One additional run shared 2/13 hashes but did not reach 20%. [Full data](https://github.com/Johnny-Kao/antarctic-metagenome-research/releases/tag/long-contig-20-run-screen-52787018002).

## Candidate proteins, four bin quality, cross-sample coverage

Assess the four coverage-informed MetaBAT bins via the existing CheckM2 1.1.0 workflow and validated reference database/checksum, including bundled controls; these bins do NOT contain k141_5185 and quality is not novelty. In parallel within the job, predict the target contig protein-coding genes using Prodigal metagenomic mode, compare translated proteins with the CheckM2 reference via DIAMOND (evalue 1e-5, top 5). This is a limited protein reference, not comprehensive taxonomy; predictions and matches cannot by themselves determine viral/bacterial/plasmid origin or a new species. Save raw hits and versions.

For related fragments, restore independently verified normalized SRA and map all reads to the complete WA.075 assembly for SRR10912851, SRR10912829 and ERR5545376. Preserve read depth tables, exact run IDs, software and checksum. The two SRR accessions share a BioSample and cannot be treated as independent; Ross is distinct study but provenance/controls need further review. Cross-sample coverage correlation is a prioritization heuristic, not a proof of a shared genome. Overall high sequence similarity and repeat mapping may mislead; coverage of the full assembly improves competing-location comparison but does not capture external references. No candidate MAG, novelty or viability claim until quality, taxonomy and independent checks complete.

### Follow-up execution

[CheckM2 and candidate proteins run 52795266113](https://github.com/Johnny-Kao/antarctic-metagenome-research/actions/runs/52795266113) started and was preparing inputs/reference at observation. [Three-run whole-assembly coverage 52795362347](https://github.com/Johnny-Kao/antarctic-metagenome-research/actions/runs/52795362347) started; three jobs were preparing tools/assembly at observation. No results established. Two SRR runs share one BioSample, coverage correlation remains uncomputed, and the four bins assessed do not contain the target sequence. Inspect all job outcomes and retain artifact outputs before drawing conclusions.


## Candidate proteins and cross-sample depth results

[CheckM2 and proteins 52795266113](https://github.com/Johnny-Kao/antarctic-metagenome-research/actions/runs/52795266113) succeeded; output release candidate-k141-checkm2-52795266113. Four coverage bins, none containing k141_5185, have CheckM2 estimated completeness/contamination respectively bin.1 5.83%/0.08%, bin.2 54.03%/20.7%, bin.3 67.04%/0.26%, bin.4 22.28%/1.24%. These are computational estimates, not validation, and do not establish taxonomic novelty. Bin.3 meets preregistered medium screening thresholds but needs further checks.

Prodigal predicted coding sequences in k141_5185; three predicted proteins had hits within the CheckM2 UniRef/KO reference under evalue 1e-5. The best reported identities were ~48% for gene 2, ~38% for gene 5, and ~28% for gene 10, with different alignment lengths, not whole-contig identity. Protein sequence matches are not species identification, and this limited reference does not establish the organism, function or origin. In particular, the Prodigal model name in the output is a gene prediction model, not organism classification.

[Whole-assembly cross-sample coverage 52795362347](https://github.com/Johnny-Kao/antarctic-metagenome-research/actions/runs/52795362347) succeeded in three runs and saved per-contig depth to releases candidate-full-assembly-depth-RUN-52795362347. Two SRR runs share one BioSample. Depth similarity/correlation, compatible-sequence grouping, independent read validation, reference novelty and ANI remain NOT RUN. Raw depth alone is not a genome reconstruction.
