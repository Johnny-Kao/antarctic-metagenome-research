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
