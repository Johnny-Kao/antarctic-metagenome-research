# Acquisition checkpoint — 2026-12-19

## Verified results

- Repository: Johnny-Kao/antarctic-metagenome-research, public, independent research repository.
- Source acquisition workflow: https://github.com/Johnny-Kao/antarctic-metagenome-research/actions/runs/50465540610; completed successfully on commit 78063d1a5f506a5b3143cce8ec75ae7e47367c3c.
- All five original dsMDAO release archives were downloaded on GitHub Actions and verified against SHA-256 values from the original release metadata.
- Mirrored release: https://github.com/Johnny-Kao/antarctic-metagenome-research/releases/tag/source-dsmdao-v1. Its five archive asset SHA-256 values were read back from the GitHub release API and matched the original published digests.
- Genome archive listing contains 187 entries; this is not yet a count of FASTA genomes. Contents require inspection.
- Three ENA file reports are recorded under data/manifests. Public data run records cover the 3 new runs, 13 sediment runs and 18 seawater runs identified in the paper; metadata provenance is ENA, and sample identities and pairing require further checking.
- ENA lists 29,823,147,586 compressed FASTQ bytes for the 3 new runs, 87,328,224,093 for the 13 sediment runs and 67,607,427,529 for the 18 seawater runs, approximately 184.76 GB total (decimal), not including working/intermediate data. This is a sum of reported file sizes, not downloaded data.

## Outstanding / unknown

- Raw FASTQ reads have NOT been downloaded or mirrored. ENA source MD5 values have NOT been verified against downloaded bytes.
- Original MAG archive has not been extracted or inspected for genome count, sequence content or quality. No candidate species has been identified.
- Authors' complete execution scripts, parameters, database snapshots and supplementary tables have not been obtained.
- The research paper's seawater run pairs must not be assumed to be read mates: ENA records each as a distinct experiment with an individual FASTQ. Investigate original study sample metadata and library design before assigning biological sample or mate relationships.
- Each release asset must be under 2 GiB; ENA reports source compressed FASTQ files larger than that. Complete raw-data mirroring needs a resumable splitting and checksum/reassembly workflow or another durable storage plan, plus source terms and data integrity checks.
- No new scientific experiments, species calls, or upstream communications.

## Next

Validate the original seawater sample/run mappings and implement resumable raw-read acquisition with end-to-end integrity checks, keeping full provenance. Research hypotheses and methods are in research/2026-12-19-initial-investigation.md.
