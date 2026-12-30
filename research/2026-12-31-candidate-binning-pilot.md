# Candidate binning pilot — 2026-12-31

Objective: use the existing full WA.075 SRR10156263 MEGAHIT assembly to test whether contig k141_5185 is grouped into a genome-like bin and produce a reproducible input for later quality/novelty assessment. Contig-based binning is an exploratory approach; no new species inference.

Inputs: GitHub release pilot-wa075-megahit-monitor-v1 final.contigs.fa.gz, compare uncompressed SHA-256 with release contigs-sha256.txt and prior recorded hash 57546c966edf3eb76ffb2e4c2fecb824c70079881a3b74de209a75a5882b1f97. Existing WA.075 raw reads and assembly source remain authoritative.

Method: MetaBAT2 v2.15, default minimum contig size 2500 bp, without per-contig coverage data (composition only), on the entire assembly with fixed random seed and record full command, versions, resource use, bin checksums and whether candidate was assigned. This choice is a rapid preliminary test, not a replacement for coverage-informed binning. No bin assignment is not biological absence. Candidate bin alone is not a species or a validated MAG. No depth covariates, CheckM2, contamination/chimerism checks, reference classification, ANI, independent reads verification or phylogeny have yet been performed. Next if a candidate bin exists: quality estimation, coverage and read support, reference screening. A no-bin result should trigger coverage-informed or other binning/alternative viral and plasmid analyses, not conclude candidate is uninteresting.

Publish all produced bins and summary as durable GitHub release, no hidden exclusions; keep failed diagnostics.
