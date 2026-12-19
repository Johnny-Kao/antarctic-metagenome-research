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
