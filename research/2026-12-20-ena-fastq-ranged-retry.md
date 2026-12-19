# ENA FASTQ bounded-range retry — 2026-12-20

Repository Johnny-Kao/antarctic-metagenome-research, main. The current master plan and previous checkpoint describe acquisition of all 34 normalized SRA files; ENA FASTQ acquisition remains separate.

## Observed prior failure

[First ENA pilot retry 50470531811](https://github.com/Johnny-Kao/antarctic-metagenome-research/actions/runs/50470531811), job 155730357749, attempted SRR10912861 using HTTPS with resume. It repeatedly received TLS unexpected EOF, plus connection failures, timeout and a truncated response; twenty attempts exhausted. One message indicated 399,785,703 bytes remained, but partial data were on an ephemeral runner and are gone. No full ENA FASTQ or published FASTQ release was recorded. Do not treat this as an error in the underlying biological data.

## New pilot

User requested continued download. [Bounded-range pilot 50539862693](https://github.com/Johnny-Kao/antarctic-metagenome-research/actions/runs/50539862693) dispatched at workflow HEAD 5a2801e6344b9b5fa7488ee880fbbedc427fb88e for SRR10912861 and SRR10912860, two independent jobs. At dispatch both jobs were QUEUED; success is not yet known. Each job requests 64 MiB ranges with up to 8 bounded retries per range, checks Content-Range and length, reconstructs the ENA file, checks recorded ENA MD5, SHA-256 and gzip integrity, splits under GitHub release asset limits, verifies uploaded chunk SHA-256 using GitHub release metadata, and only then publishes ena-fastq-<run>. Jobs use isolated GitHub-hosted runners, not the user's Mac.

This is a pilot, not all 34 runs. Current ENA FASTQ complete = 0 until workflow and published releases are independently read back. Publishing checks only the GitHub API digest, not an independent redownload/reconstruction. The pilot has no cross-run read-pair check. Job interruption before upload loses runner-local partial ranges; a partially published draft release must be inspected before retry. ENA FASTQ is not assumed byte-identical to originally submitted author data. Do not infer biological outcomes.

## Resume

1. Inspect both job statuses and logs at the above run, plus draft and published ena-fastq releases before retries. Confirm MD5/gzip and all parts by actual log and release evidence.
2. If success, independently re-download/reconstruct and verify MD5, then scale method with manifest-driven controlled batches and recorded per-file status. If failure, inspect precise failed range/transport; investigate alternate legitimate ENA endpoint or protocol. Avoid repeated identical long runs without a diagnosis.
3. Update master plan and checkpoint with verified results; preserve limits, remaining files and exact HEAD.


## Update — pilot outcome and full batch launched

[Run 50539862693](https://github.com/Johnny-Kao/antarctic-metagenome-research/actions/runs/50539862693) completed with one success and one failure. SRR10912861 (3,906,238,224 bytes) passed ENA MD5 and gzip checks and its three uploaded chunk SHA-256 values matched GitHub API; published [release](https://github.com/Johnny-Kao/antarctic-metagenome-research/releases/tag/ena-fastq-SRR10912861). Initial acquisition of 1 of 50 ENA FASTQ files is complete; not yet independently reconstructed. SRR10912860 failed at range 1,073,741,824–1,140,850,687 after eight TLS EOF errors; previously downloaded runner-local chunks were lost. No successful release for SRR10912860 observed.

The three ENA manifests list 34 run accessions and **50 FASTQ files**: 6 + 26 + 18; a run may have multiple FASTQ files. Do not confuse file count with run count.

[Manifest batch 50548477345](https://github.com/Johnny-Kao/antarctic-metagenome-research/actions/runs/50548477345), workflow commit 02ca854ec296ee0cb36da0c39f1f66821c7518d7, selected the other 49 FASTQ files from the committed manifests (inventory job PASS). It requests 16 MiB ranges, up to 15 retries per range, max 2 concurrent download jobs; checks exact Content-Range, file length, ENA MD5 and gzip before GitHub upload, then compares uploaded part SHA-256 to the GitHub API. At dispatch download jobs were queued; check all pages of the job API (49 plus inventory) and each corresponding release before reporting or retrying. A failure may leave a draft release; incomplete runner-local download ranges do not survive. Bulk downloads have not yet been independently re-downloaded and reconstructed.

[Independent pilot re-download 50548520482](https://github.com/Johnny-Kao/antarctic-metagenome-research/actions/runs/50548520482), workflow commit 364958be07741b02265f08b3b1955d612cf7ff4b, queued at dispatch; it verifies part SHA-256, reconstructed SHA-256, ENA MD5 and gzip for SRR10912861. Read actual status and evidence release before calling it successful.

Next: inspect live batch jobs across pages and independent verification, preserve successes and failure causes; retry missing files only after checking releases and identifying transport/root cause. Data acquisition does not identify new species.

## Update — independent pilot verification passed

[Independent pilot verification 50548520482](https://github.com/Johnny-Kao/antarctic-metagenome-research/actions/runs/50548520482) completed successfully: it re-downloaded the GitHub release parts of SRR10912861, checked part SHA-256, reconstructed SHA-256, ENA MD5 and gzip integrity. This verifies the preserved ENA FASTQ; it does not validate mate pairing or equivalence to the originally submitted author file. Batch run 50548477345 last observed: inventory PASS; two download jobs in progress and 47 queued; live results may differ.
