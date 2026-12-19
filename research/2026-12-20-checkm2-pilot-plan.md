# CheckM2 genome-quality pilot — pre-analysis plan

Date: 2026-12-20 Asia/Tokyo. Status before execution: NOT RUN.

## Question and decision

Can a reproducible, independent CheckM2 v1.1.0 quality assessment be run on a small, cross-source subset of the 186 dsMDAO MAGs, with its official bundled testrun passing first? The immediate goal is to validate the assessment workflow and obtain preliminary estimated completeness/contamination; this is not a test of new species or proof of biological truth.

## Selection

Six author MAGs selected before running, covering the three new Prydz Bay samples, previously published sediment and seawater:
- sample1_bin_5.fasta
- sample2_bin_2.fasta
- sample3_bin_2.fasta
- SRR10156263_bin_1.fasta
- SRR10912856_bin_1.fasta
- SRR10912858_bin_4.fasta

This is a convenient, non-random pilot, not representative inference across 186 MAGs. Inputs are from source-dsmdao-v1 author archive SHA-256 6d2f8c8ddbcea87bc9a9664f848f986578fc6e8ca259af24178e26992dd89278.

## Methods and controls

- CheckM2 1.1.0 BioContainers image; record resolved image digest, tool versions, runner resources and exact commands.
- Reference DB v3: https://doi.org/10.5281/zenodo.14897628 ; expected archive size 1,735,095,710 bytes and MD5 07c10655620843b517d0df0c160d911f. The database record specifies DIAMOND 2.1.11 compatibility; do not silently use an incompatible version.
- Run the tool's bundled testrun using the same database before project input; fail/stop if setup or control fails.
- Run low-memory mode on six MAGs and preserve raw quality report, logs, versions, checksums, parameters and exact selected IDs.
- Check output has six unique rows, estimates are present and within [0,100]. Such checks validate execution, not scientific correctness.
- Author used CheckM v1, so estimates from CheckM2 are not interchangeable or an automatic refutation. Compare only if author per-genome quality table can be retrieved and filenames reconciled; this is currently NOT AVAILABLE.

## Alternatives and limits

CheckM2 relies on training/reference datasets and may have uncertainty for novel lineages or unusual genome features. Different quality estimates can arise from method bias, true assembly issues or missing reference features. A high estimate does not prove species novelty or purity; a low estimate does not by itself disprove a candidate.

## Stop conditions

Database checksum mismatch, incompatible DIAMOND, test-run failure, image error, memory/disk exhaustion, missing input, or incomplete/nonfinite output: mark FAILED/BLOCKED, retain logs and do not report quality results. No local M5 compute.
