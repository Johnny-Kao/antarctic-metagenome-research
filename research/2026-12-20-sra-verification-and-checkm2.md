# SRA verification and CheckM2 pilot — 2026-12-20

Snapshot: 2026-12-20, Asia/Tokyo. Repository Johnny-Kao/antarctic-metagenome-research, branch main. Main HEAD immediately before this checkpoint: 9168f7a4204f9b4d55c525c6ccb94f9e32c14dc0. Check current Actions, releases and HEAD when resuming; results below are snapshots.

## Normalized SRA acquisition: 34/34 initial PASS

The first six acquisition jobs and all 28 jobs in [bulk run 50478950566](https://github.com/Johnny-Kao/antarctic-metagenome-research/actions/runs/50478950566) succeeded. Each workflow downloaded an NCBI normalized SRA object, ran vdb-validate, verified local chunk reconstruction and compared uploaded chunk SHA-256 with GitHub asset digests. All 34 accession-specific releases were observed published. [Release asset inventory](../data/manifests/normalized-sra-releases-20261220.tsv) records accession, URL, chunk names, sizes and GitHub SHA-256 digests. These are normalized SRA files, not byte-identical copies of the original ENA FASTQ; original FASTQ and its original MD5 validation remain NOT DOWNLOADED / NOT TESTED.

The first six were independently redownloaded, reconstructed and vdb-validated earlier; for three paired samples the first 10,000 headers matched, which is not a full paired-read audit. [Independent remaining-28 workflow 50531078675](https://github.com/Johnny-Kao/antarctic-metagenome-research/actions/runs/50531078675) is IN PROGRESS: 5 succeeded, 1 running, 22 queued as of this snapshot; no failures observed. Therefore 11/34 had independent verification at snapshot time. It verifies re-downloaded chunks, reconstructed SHA-256 and vdb-validate, and stores per-run evidence under independent-verify-SRR... releases; it does not compare paired FASTQ headers. Inspect job and release states before retrying or claiming full completion.

## Supplement: BLOCKED

[First audit 50479085605](https://github.com/Johnny-Kao/antarctic-metagenome-research/actions/runs/50479085605) failed with Europe PMC HTTP 503; [fallback 50479254906](https://github.com/Johnny-Kao/antarctic-metagenome-research/actions/runs/50479254906) also failed: the direct PMC response was HTML rather than the workbook, and Europe PMC returned HTTP/2 error 92 or 503. Publisher access returned 403. No supplementary workbook was acquired or audited. This is an access failure, not evidence of an error in the paper.

## MAG quality pilot: IN PROGRESS

A six-MAG pilot, selection, controls, provenance and limitations were specified before execution in [pilot plan](2026-12-20-checkm2-pilot-plan.md). [CheckM2 pilot 50531273477](https://github.com/Johnny-Kao/antarctic-metagenome-research/actions/runs/50531273477), workflow commit 6d4b79d569bd766c7b9b24f5cf521eeea52eaa8b, was in input/reference preparation at snapshot time. Its intended checks include source MAG archive SHA-256, CheckM2 reference database MD5 and SHA-256, container digest and DIAMOND version, then three built-in controls and six MAG quality estimates. None of these checks or estimates should be reported as passed until workflow logs and outputs are read. CheckM2 estimates do not identify a novel species and are not directly equivalent to the authors' CheckM estimates.

The existing [186-MAG inventory](https://github.com/Johnny-Kao/antarctic-metagenome-research/releases/tag/baseline-mag-inventory-v1) is descriptive only. H1–H3 NOT TESTED; no new species candidate identified.

## Resume

1. Read live jobs for both workflows, inspect failure logs and existing releases before any retry. Record validation results, reference/container identities and all exceptions.
2. If pilot succeeds, inspect the three control results and six actual quality estimates and preserve interpretation with limitations; if it fails, diagnose and record before repair.
3. Obtain author supplementary tables from legitimate accessible sources and reconcile sample identities and reported quality; do not infer unavailable content.
4. Design reproducible comparative taxonomy/novelty screening with dated references and explicit limits; absence of a reference match is not proof of a new species.


## Update — both workflows completed and pilot results read back

[Independent validation 50531078675](https://github.com/Johnny-Kao/antarctic-metagenome-research/actions/runs/50531078675) finished successfully: all 28 matrix jobs passed. Together with the earlier six, **34/34 normalized SRA files independently passed re-download, part SHA-256, reconstruction SHA-256 and vdb-validate**. This validates the saved normalized SRA representations against their release manifests, not byte equality or complete sequence/quality equivalence with original ENA FASTQ. Only the earlier three pairs had a 10,000-header prefix comparison; full pair audit NOT TESTED.

[CheckM2 pilot 50531273477](https://github.com/Johnny-Kao/antarctic-metagenome-research/actions/runs/50531273477) succeeded on six predefined, nonrandom author MAGs. Source archive SHA-256 and reference database published MD5 matched; CheckM2 1.1.0, DIAMOND 2.1.11. The three built-in test controls were within the prespecified 3 percentage point tolerance (TEST1 100.00/0.76, TEST2 98.96/0.21, TEST3 98.76/0.50: completeness/contamination percentages). Results, control log, input hashes, DB hash and container digest are in [pilot release](https://github.com/Johnny-Kao/antarctic-metagenome-research/releases/tag/checkm2-six-mag-pilot-v1); quality_report.tsv SHA-256 7772d777b6318faa7e934b2075c6135496ddde4bb3cbb623e73ed5336b1d4337.

| MAG | Estimated completeness % | Estimated contamination % |
|---|---:|---:|
| SRR10156263_bin_1 | 85.16 | 2.59 |
| SRR10912856_bin_1 | 99.99 | 0.02 |
| SRR10912858_bin_4 | 76.35 | 3.90 |
| sample1_bin_5 | 86.47 | 1.04 |
| sample2_bin_2 | 96.15 | 1.01 |
| sample3_bin_2 | 86.00 | 0.18 |

These are software estimates, not measured ground truth; controls verify the test environment and do not validate estimates for every Antarctic lineage. The six are not a representative sample of all 186 MAGs. Neither high estimated completeness nor low contamination establishes taxonomic identity or novelty; comparison against the authors' quality results remains BLOCKED pending supplementary workbook. Original FASTQ, full pair verification, read mapping, reference-based taxonomy and species novelty NOT TESTED. H1–H3 remain NOT TESTED, no new-species candidate identified.

Next: inspect and reconcile author supplementary tables; prepare a justified, versioned taxonomy/reference comparison and full-set quality analysis, with explicit resource and database provenance. Read current HEAD, releases and workflow status on resumption.
