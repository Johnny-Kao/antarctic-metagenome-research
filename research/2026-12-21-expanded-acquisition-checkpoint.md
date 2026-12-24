# Expanded acquisition checkpoint — 2026-12-21

## Goal and rationale

Expand beyond the 186 published Song MAGs and their source samples. A unique sequence is not by itself a unique species. Any later deduplication must retain sample identity, counts, paired-read relationships, quality and unmodified raw data. Do not discard low-frequency reads merely because they are rare. Novel species claims require additional independent evidence.

## Existing inventory

The ACE and Palmer ENA raw FASTQ inventory has 218 and 48 run records respectively, with links, file sizes and source MD5 values in `data/manifests/ace-palmer-ena-raw-inventory-20261221.tsv`. Their listed FASTQ files total 5,925,659,884,887 bytes; this is not the size of the alternative normalized SRA downloads.

## Acquisition runs

- ACE: https://github.com/Johnny-Kao/antarctic-metagenome-research/actions/runs/50805118264
- Palmer: https://github.com/Johnny-Kao/antarctic-metagenome-research/actions/runs/50805121845
- Additional Southern Ocean sources: https://github.com/Johnny-Kao/antarctic-metagenome-research/actions/runs/50805303180

The additional inventory selects 14 Ross/Weddell runs, 24 Cao runs outside the Song overlap, and 12 Kerguelen, SCALE and sponge runs. Its workflow checks counts and overlap before starting. These counts are intended scope until the Actions inventory step succeeds.

At checkpoint creation, ACE and Palmer inventory validation passed and some jobs had reached their download step. No newly downloaded, validated and published release is claimed here. Inspect live workflow jobs and releases for current state.

Each workflow schedules at most three acquisitions concurrently. Each acquisition checks NCBI metadata and disk space, downloads NCBI normalized SRA, checks provider MD5 and vdb-validate, then splits into release assets and checks uploaded SHA-256. This is an alternative representation of sequence data, not a byte-identical copy of author-submitted FASTQ. Verify quality, pairing and independent release restoration as required before analysis. A failed or draft release must be investigated before rerunning.

## Metadata limitations

Retain unresolved depth-reference conflicts for Ross ice-shelf data, a Weddell date conflict, Kerguelen coordinate-sign conflicts, and Cao sample/read-count discrepancies. Downloading does not resolve these or make samples independently comparable. Sponge samples are a different habitat from water-column samples. Do not infer ecosystem-wide coverage from the archive selection.

## Next checkpoint

Confirm each inventory step, monitor jobs to completion, inspect failures and release assets, independently reconstruct/check selected downloads, and record a source-by-source completed/missing table. Research comparisons require a separate metadata-based sample selection.

## Status update — 2026-12-22

- ACE first attempt: 218 acquisition jobs failed. Palmer first attempt: 48 acquisition jobs failed. Representative files downloaded from NCBI, passed source MD5 and vdb-validate, but the subsequent GitHub release creation returned HTTP 403 "Resource not accessible by integration". The runner filesystem was ephemeral; these examples are not preserved as completed data. Logs report contents:write, so do not assume the precise cause of the 403 without more evidence.
- Second attempts were still progressing through failures and were requested cancelled to avoid redundant transfer while the release problem remains unresolved. Check cancellation status on GitHub.
- Other collection: 49/50 acquisition jobs succeeded, with normalized-SRA releases published and the workflow's upload digest checks passed. ERR4234200 failed the disk-space guard: source size 43,824,249,141 bytes, free 91,123,404,800, requirement 92,648,498,282. No independent restoration is asserted.
- Example Palmer SRR22098114 failed disk guard before download, source size 69,071,603,019 bytes. Disk constraints are separate from the GitHub 403.
- Direct source accessibility was tested via HTTP HEAD on 2026-12-22: ENA ERR14025305_1 FASTQ and SRR22098084_1 FASTQ returned 200 and Accept-Ranges: bytes; the NCBI ERR14025305 SRA URL did likewise. HEAD is not a full-download integrity test.
- Source inventory: `data/manifests/ace-palmer-ena-raw-inventory-20261221.tsv`. ENA links can be read as HTTPS by replacing the ftp.sra.ebi.ac.uk prefix with https://ftp.sra.ebi.ac.uk. Do not assume availability of every link from these two checks.
- Next: diagnose GitHub 403 before launching another full batch; assess a storage backend appropriate for multi-terabyte datasets, and use a method that handles large files without requiring two full copies on the runner. Preserve the original checksum contract.

## Recovery — 2026-12-23

- Empty draft-release create/delete preflight passed: https://github.com/Johnny-Kao/antarctic-metagenome-research/actions/runs/51182644938 . This establishes current basic release permissions only; it does not explain the earlier 403 or guarantee large uploads.
- Reusable acquisition now checks for source size plus 8 GB free, and writes/uploads one 1.9 GB part at a time rather than keeping two full copies. Source MD5, vdb-validate and release-asset SHA-256 checks remain required. A failed upload may leave a draft release requiring inspection before retry.
- ERR4234200 recovery: https://github.com/Johnny-Kao/antarctic-metagenome-research/actions/runs/51182787017 .
- ACE ERR14025305 and Palmer SRR22098078 recovery pilots: https://github.com/Johnny-Kao/antarctic-metagenome-research/actions/runs/51182820965 .
- At this checkpoint these three acquisitions are running; no success is asserted until upload and checks complete. If both ACE/Palmer pilots succeed, workflow `resume-after-recovery-pilot-20261223.yml` automatically schedules the remaining 217 ACE and 47 Palmer runs with at most two concurrent jobs per dataset and fail-fast enabled. Check that the workflow-run trigger actually fires; a configured trigger is not proof of completed download.

## Retry checkpoint — 2026-12-24 JST

- ERR4234200 and both ACE/Palmer recovery pilots completed successfully; the two pilot releases were published after workflow validation. Automatic ACE/Palmer acquisition resumed in run https://github.com/Johnny-Kao/antarctic-metagenome-research/actions/runs/51186166813 .
- At inspection ACE had 105 additional successful jobs plus its pilot; Palmer had 27 additional successful jobs plus its pilot. ACE was still running. Palmer stopped after SRR22098112 failed with NCBI run metadata mismatch; a later direct NCBI query returned the matching run. The response guard remains in place and now retries semantic mismatch.
- Retry remaining 19 missing Palmer runs: https://github.com/Johnny-Kao/antarctic-metagenome-research/actions/runs/51363855633 . Inventory confirmed 28 published, 19 missing, and one draft. No successful completion of the retry batch is asserted yet.
- SRR22098106 had nine parts in a draft release after its job was cancelled. Resume job https://github.com/Johnny-Kao/antarctic-metagenome-research/actions/runs/51364088258 redownloads and validates the source, checks existing part hashes before reuse, then uploads any missing parts; publication remains conditional on all checks passing. This is in progress, not yet verified complete.

## Progress checkpoint — 2026-12-24 JST

- Palmer: 48 matching published normalized-SRA releases observed, and both the 19-run retry and SRR22098106 draft-resumption workflows completed successfully. Independent restore of every release is not claimed.
- ACE: 108 matching published normalized-SRA releases observed out of 218 planned at the time of inspection. Automatic run 51186166813 stopped following HTTP 403 when creating the ERR14025394 release; an additional ACE job was cancelled. GitHub did not provide a precise root cause.
- Targeted retry of ERR14025394: https://github.com/Johnny-Kao/antarctic-metagenome-research/actions/runs/51593887087 . It was in progress when recorded, not yet a success.
- On successful completion of that specific retry, `resume-missing-ace-20261224.yml` is set to identify missing releases from the 218-run manifest, skip existing published releases and drafts, and run with at most two jobs and fail-fast enabled. Verify the workflow-run trigger and its actual results; this configuration does not imply completion.
