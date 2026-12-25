# Broad metagenome screening — execution checkpoint

## Decision
The user requests broad first-pass screening across acquired datasets before selecting candidates by habitat or depth. Process each sequencing run separately; carry sample/run/study identity into every result. Biological sample mapping, sequencing paired-read relationships, contamination controls and shared-run overlap must be verified separately; do not equate run count with independent sample count.

## Pilot
Run full-read feasibility pilots on normalized SRA ERR5545376 (Ross ice shelf) and SRR22098112 (Palmer). Independently retrieve our published Release parts, verify part SHA-256 and reconstructed source SHA-256, vdb-validate, convert reads with fasterq-dump, and create one combined-within-run sourmash DNA sketch for k=21 and k=31 at scaled=1000 with abundance. Do not merge independent runs or samples. Retain input checksums, run accession, tool versions, signature, timings and logs. Capture failures.

The sketch is a lossy deterministic subsample of k-mer hashes, not a complete unique-sequence index; abundant hashes do not directly measure organism abundance and low-abundance DNA may be missed. Raw SRA remains authoritative. No removal of low-frequency reads and no conclusion that missing sketch hashes imply absence. Evaluate resources and false-negative sensitivity before full rollout. Different library protocols / read lengths / sequencing depth bias comparisons.

## Pilot acceptance
Each input is restored and validated, both mate files are incorporated if present, nonempty signatures have the expected k/scaled/abundance parameters, and logs record time/disk/memory. Assess first full sample against a realistic GitHub runner disk limit; failure is diagnostic, not biological. Two runs do not establish a representative estimate.

## Following stages
1. Enumerate all acquired sources by run and release, reconcile distinct sample/library relationships and identify controls / metadata gaps; do not assume 316 runs cover all existing datasets or habitats.
2. Plan resource-bounded per-run sketches with no input truncation; keep rare-signal sensitivity tests and quality controls before relying on rankings. Record per-run incomplete states rather than excluding failed samples silently.
3. Pin a current, documented genome reference and use compatible sourmash references to estimate matches and unmatched signatures. Compare against Song's 186 MAGs plus broader references, record reference coverage/date and taxon bias. Unmatched sketches are exploratory only; errors, contamination and missing databases have alternative explanations.
4. Select candidates for read-level validation, assembly/binning, quality and independent comparisons. New genomic candidates are not confirmed species.

## Execution checkpoint — 2026-12-26 JST

- SRA census v2 completed: https://github.com/Johnny-Kao/antarctic-metagenome-research/releases/tag/broad-sra-census-v2-20261226 . It identifies 360 published normalized-SRA runs with source labels and BioSample accessions, 4,530,101,351,103 bytes of parts, none lacking a part or part-checksum asset. This is an asset inventory, not independent restoration of 360 inputs; BioSample accession does not guarantee distinct biological samples. Existing Tara FASTQ and other formats are not covered.
- The 186 Song baseline genomes were checked against recorded archive SHA-256, yielding 186 signatures at each of k=21 and k=31. The first run failed at GitHub Release creation HTTP 403 after computation; the exact generated output was recovered from its Actions artifact, checksum verified and published at https://github.com/Johnny-Kao/antarctic-metagenome-research/releases/tag/broad-song-186-sketches-20261226 . This is a limited baseline, not a comprehensive reference.
- Full-read sketch pilots: https://github.com/Johnny-Kao/antarctic-metagenome-research/actions/runs/51816692673 . At checkpoint, both restored input and passed vdb-validate; Ross sketching and Palmer FASTQ conversion were in progress. No completion or biological discovery is asserted.
- On successful completion of both pilots, the Song comparison and the streaming-versus-full-split equivalence test are configured as workflow_run jobs. Their triggering and results must be independently checked. The streaming test is a single-run validation, not proof it works for all layouts.
- Broad full-corpus indexing, broad-reference classification, comparison and candidate validation remain NOT DONE. Resolve resource sizing and rare-signal sensitivity, then continue without silently dropping large or low-abundance samples. Previous study publication data and downloaded Tara FASTQ are separately scoped.

## Automated continuation configured

- After both full-read pilots finish successfully, workflows are configured to compare both sketches against the 186 Song MAG sketches and to test streaming versus full split FASTQ on ERR5545376. Both triggers and their results are NOT YET VERIFIED.
- If the streaming-equivalence workflow succeeds, `broad-screen-all-sra-20261226.yml` is configured to verify the 360-run census and index the remaining 358 SRA runs, at up to four concurrent jobs. Each input is reconstructed sequentially from individually verified release parts, source SHA-256 checked and vdb-validated; complete split-spot reads are streamed into per-run k=21/k=31 scaled abundance sketches. Existing pilots are excluded and existing drafts held. The two groups use fail-fast on individual failures, so unscheduled / cancelled samples must be audited and retried; matrix launch is not proof of completion. Disk or runtime constraints are explicit failures.
- The same gate also triggers `broad-screen-tara-20261226.yml` for three acquired Tara runs from six author-submitted cleaned FASTQ files, separately preserving source identity and MD5. This is a different input type and not equivalent to instrument raw data.
- Preliminary sample/BioSample mapping improved from 16 unknown to zero in the v2 census using existing ENA crosswalks; shared BioSample IDs and uncertain sample independence remain unresolved.
- Full screening output is lossy sketch-only. A future comprehensive-reference search, control / rare signal sensitivity assessment, metadata deduplication, candidate validation and coverage audit are still required. Indexing completion would not itself mean novelty assessment or species discovery.

## First pilot result
- ERR5545376 full-read pilot PASS: input release parts were independently downloaded, reassembled and checked with SHA-256 and vdb-validate; both split FASTQ files contained 19,751,212 records each (39,502,424 total). Both raw-read abundance sketches were nonempty: k21 retained 2,039,906 hashes; k31 retained 2,040,031 hashes. These are sampled k-mer hash counts, not numbers of genes, taxa or new organisms. https://github.com/Johnny-Kao/antarctic-metagenome-research/releases/tag/broad-sketch-pilot-ERR5545376-v1
- Palmer SRR22098112 remains in progress as of this checkpoint. The automatic streaming-equivalence, Song comparison and broad indexing gates are not yet verified as triggered or complete.

## Follow-up — broad execution failures and recovery

- Both full-read SRA sketch pilots passed; streaming-vs-split equivalence also passed for ERR5545376. All three acquired Tara cleaned FASTQ pairs produced per-run sketches. These five run sketches are indexing results, not species findings.
- First broad SRA matrix https://github.com/Johnny-Kao/antarctic-metagenome-research/actions/runs/51821787274 FAILED. ERR12075128 and ERR12075129 were independently restored and validated, but `fasterq-dump --split-spot --stdout` immediately exited with a disk-limit error; the two other running jobs were cancelled by fail-fast. Do not mark remaining runs as indexed. The successful smaller-sample streaming equivalence is insufficient to prove large-run feasibility.
- Two-sample comparison https://github.com/Johnny-Kao/antarctic-metagenome-research/actions/runs/51819417605 FAILED because `sourmash gather` does not accept `--csv`; fixed to `-o` and restarted: https://github.com/Johnny-Kao/antarctic-metagenome-research/actions/runs/51836881194 . No comparison or novelty results are claimed until it succeeds.
- A lower-disk `fastq-dump --split-spot --skip-technical --stdout` equivalence test is running: https://github.com/Johnny-Kao/antarctic-metagenome-research/actions/runs/51836912494 . It must match the independently validated split FASTQ baseline before use.
- Only after low-disk equivalence succeeds, `broad-lowdisk-large-canary-20261226.yml` will try previously failed ERR12075129; only after that larger job succeeds is `broad-screen-all-sra-20261226.yml` set to schedule remaining missing SRA sketches. Both triggers and future jobs remain unverified. Do not assume one success proves all sizes and layouts; preserve failures and rerun only missing items.
