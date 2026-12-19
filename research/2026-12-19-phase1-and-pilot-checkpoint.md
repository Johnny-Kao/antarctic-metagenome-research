# Phase 1 and raw acquisition checkpoint — 2026-12-19

Repository: Johnny-Kao/antarctic-metagenome-research, branch main. This checkpoint is a snapshot; always re-read main HEAD and Actions status before resuming.

## Done

- Compared all 34 listed run identifiers and 25 sample labels against ENA read-run metadata and the paper. Detailed evidence and limits: [phase 1 source/layout audit](2026-12-19-phase1-source-layout-audit.md).
- For each of nine seawater labels, matching experiment title, original submitter file prefix with complementary R1/R2 suffixes, and equal reported read/base counts support a mate relationship. These are separate archived experiments; actual FASTQ ID/order validation is NOT DONE.
- Three Prydz Bay sample identifiers and coordinates match paper versus BioSample metadata. Paper reports NovaSeq 6000, while ENA says HiSeq 2000 for all three; actual platform UNKNOWN.
- All 13 sediment sample aliases match ENA; ENA sample records report 2013-12. Prydz Bay BioSample records report 2021-12.
- Broad seawater BioSample labels and reported coordinates are geographically inconsistent. Do not assign those two BioSample coordinate fields to individual sampled stations.
- Original archived MAG listing contains 186 unique FASTA filenames and one directory, matching the paper's count. This is a filename inventory, not a genome-quality validation.
- ENA source records and layout details persisted under data/manifests/. These are metadata, not raw reads.

## Pilot raw data acquisition

- First attempt https://github.com/Johnny-Kao/antarctic-metagenome-research/actions/runs/50470274888 on e4084c5e5b203fe67435a60d322cbae70521c3de: FAILED in initial download, curl error 56 TLS unexpected EOF after approximately 67 MiB of the first 3.63 GiB file. Checksums, pairing checks and upload SKIPPED; no complete original FASTQ acquired.
- Confirmed no pilot release existed before retry. Updated workflow b46eb27836f5101c7b5283affaebf079db86bcff with up to 20 resumable attempts within the same GitHub runner, speed timeout, end-to-end source MD5, a first-10,000-pair ID check, chunk SHA-256 and upload digest checks. It is not resumable across runner loss; partial bytes on a failed runner are ephemeral.
- Retry https://github.com/Johnny-Kao/antarctic-metagenome-research/actions/runs/50470531811 on b46eb27836f5101c7b5283affaebf079db86bcff: IN PROGRESS at this checkpoint. Check live run and release pilot-raw-a3-09-300m before any retry. A release draft could be partially populated after a later failure; inspect actual state first. The first-10,000 check is not a full-file pairing verification.
- No candidate species or new scientific finding. Hypotheses H1–H3 NOT TESTED.

## Next

Poll retry to completion; inspect jobs/logs and release assets/digests. Record actual outcome. On success, validate stored chunk reassembly against original digest before calling the mirror complete; on failure identify root cause, preserve evidence and repair without assuming a blank release or durable partial data. Continue independent source metadata and redistribution review as feasible.
