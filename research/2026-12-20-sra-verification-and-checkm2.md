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
