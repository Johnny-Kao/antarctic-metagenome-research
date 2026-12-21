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
