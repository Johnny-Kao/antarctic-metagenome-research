# First biological pilot — 2026-12-21

Status: preregistered before execution; Stage A/B NOT RUN until linked job outcomes verified. This begins the S1.5 plan, not the complete go/no-go experiment.

Input: Song WA.075 sediment, SAMN12799100, SRR10156263, sequencing instrument metadata Illumina HiSeq 2500; 531 m is water depth above sediment, not sediment-core depth. It is convenience-selected: the independently archived normalized SRA is verified and 10,000-spot preflight emitted both reads. The full dataset paired layout still must be validated. NCBI normalized SRA does not prove identity to original submitter FASTQ. No geographic or biological replication is asserted.

Stage A: verify SHA-256 of release checksum manifests, verify each archived SRA part and reconstructed source SHA-256, validate SRA; extract full paired reads with SRA Tools; fastp 0.23.4 default quality filters with paired-end adapter detection, no host depletion / taxonomic filtering. Record input/output counts, options, versions, image digests, hashes and reports; release compressed filtered FASTQ as ordered SHA256-verified chunks. Original raw reads are preserved in the prior SRA release. If extraction/pair consistency or tool controls fail, stop and record failure.

Stage B: independently reassemble and verify Stage A FASTQ from GitHub; MEGAHIT 1.2.9 default k-mer settings, per-sample assembly, 2 threads and 75% memory. Save contigs, assembly log, statistics and SHA-256 as a GitHub release. If resource exhaustion, incomplete output or missing hash occurs, stop; never infer a biological negative from computational failure.

Images fixed by registry manifest digest:
- quay.io/biocontainers/sra-tools@sha256:d388f70b57293aaaab21275ebfc7e6bde9f51103561cda9a36cb410375c12179 (3.2.1)
- quay.io/biocontainers/fastp@sha256:e497f7d3518f4ea10ec03d0e6f9f311d5f8a6486e94d6e0e2847b257f3a6aa6c (0.23.4)
- quay.io/biocontainers/megahit@sha256:08798a4ea02e792fcf38286ba6bfa702c6ffe4d809981e3839bf17d306965972 (1.2.9)

Each scientific result is subject to read mapping, binning, quality estimates, GTDB reference-based classification, novelty, contamination/chimerism, comparisons to author outputs, and independent sample testing, all NOT RUN. Assembly of one sediment sample alone cannot establish an unknown or new species, and is not a full multi-habitat S1.5 result. Record progress before continuing. The other pilot samples and all decision thresholds are not yet fully locked; their selection and evidence must be registered before their analysis.

Compute on GitHub-hosted Ubuntu; record memory, CPU, disk, tool versions and logs. Use strict release collision guards. No local M5 compute.

Execution initiated: [run 50736364334](https://github.com/Johnny-Kao/antarctic-metagenome-research/actions/runs/50736364334), workflow commit e43a20699a30761ddca27a076c1dfd374f460feb. At submission, QC input preparation was in progress; assembly is gated on QC success. No read-filtering or assembly result is yet established. The implementation passes MEGAHIT 4,000,000,000 bytes (rather than the proposed 75% memory), with 6 GiB container cap and two CPUs, to avoid ambiguous host/cgroup memory interpretation; this explicit fixed cap supersedes the proposal for this attempt. If the runner has under 16 GB free disk, execution stops before download. Monitor Actions and diagnostics; if either stage fails, examine and record before retrying. Binning, classification, novelty, contamination and independent validation remain NOT RUN.


QC update: [run 50736364334](https://github.com/Johnny-Kao/antarctic-metagenome-research/actions/runs/50736364334) QC job passed and [pilot-wa075-fastp-v1](https://github.com/Johnny-Kao/antarctic-metagenome-research/releases/tag/pilot-wa075-fastp-v1) is published. Direct fastp log: R1 and R2 each had 18,792,479 reads before and 16,614,002 after filtering (33,228,004 total retained reads); detected adapter-trimmed reads 4,189,591; counts are reads not samples or species. fastp 0.23.4 filtered with paired-end adapter detection. R1 Q30 88.4366% before / 92.4374% after, R2 80.7892% before / 88.5639% after. Selection effects and filters remain documented; no ecological inference from retention. MEGAHIT assembly job began, input re-download/reassembly/hash/gzip passed; assembly was executing at observation. No contig or species result yet; verify live job and release. The filtered reads independently reconstructed from GitHub for assembly successfully, but no separate full FASTQ scientific pair-identity audit performed.
