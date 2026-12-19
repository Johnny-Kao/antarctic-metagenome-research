# Phase 1 source and layout audit — 2026-12-19

## Scope and status

Status: PARTIAL. Compared the 25 sample labels and 34 listed run accessions in Song et al. Table 1 with ENA read-run reports and three Prydz Bay BioSample records. This is a metadata audit, not sequence analysis. No FASTQ has been downloaded or validated. Sample dates and full environmental metadata for the 22 older samples, the actual FASTQ mate content, and individual data reuse terms remain open.

Primary paper: Song et al., 2026, DOI 10.1099/mgen.0.001847, https://pmc.ncbi.nlm.nih.gov/articles/PMC13638183/. Original seawater study: Cao et al., 2020, DOI 10.1186/s40168-020-00826-9, https://link.springer.com/article/10.1186/s40168-020-00826-9. Original sediment study: Garber et al., 2021, DOI 10.1128/msphere.00770-21, https://pmc.ncbi.nlm.nih.gov/articles/PMC8612310/.

ENA read-run metadata retrieved 2026-12-19:
- https://www.ebi.ac.uk/ena/portal/api/filereport?accession=PRJNA588686&result=read_run&fields=run_accession,run_alias,experiment_title,library_name,library_layout,read_count,base_count&format=tsv
- https://www.ebi.ac.uk/ena/portal/api/filereport?accession=PRJNA588686&result=read_run&fields=run_accession,sample_accession,sample_alias,experiment_accession,experiment_title,library_name,library_layout,instrument_model,first_public,fastq_bytes&format=tsv
- https://www.ebi.ac.uk/ena/portal/api/filereport?accession=PRJNA573088&result=read_run&fields=run_accession,sample_accession,sample_alias,experiment_accession,library_name,library_layout,instrument_model,read_count,base_count,fastq_ftp,fastq_md5,fastq_bytes&format=tsv
- https://www.ebi.ac.uk/ena/portal/api/filereport?accession=PRJNA1267735&result=read_run&fields=run_accession,run_alias,sample_accession,sample_alias,experiment_accession,library_name,library_layout,instrument_model,read_count,base_count,fastq_ftp,fastq_md5,fastq_bytes&format=tsv

## 1. Nine seawater sample labels / 18 runs

All 18 selected runs are listed as PAIRED and Illumina HiSeq 2500 under PRJNA588686, all share the broad BioSample SAMN13674977. This BioSample is not a unique identifier for each of the nine sampling labels. ENA lists an individual FASTQ for each run.

For all nine rows below: experiment titles match the sample label, the two original run_alias filenames have the same prefix with complementary R1/R2 suffixes, and each pair has identical ENA read_count and base_count. These are strong metadata indications that the submitted files are complementary mates, despite their being deposited as distinct experiments. This is not proof that FASTQ read IDs, order or sequence integrity match; test actual file content and checksums before pairing or assembly. Do not assume the suffixes denote independent biological replicates.

| Song sample label | R1 run from original filename | R2 run from original filename | ENA read_count per run |
|---|---|---|---:|
| A3-09-300m-34An | SRR10912861 | SRR10912860 | 49,722,298 |
| A4-07-300m-34An | SRR10912879 | SRR10912878 | 40,890,497 |
| A5-10-300m-34An | SRR10912870 | SRR10912869 | 40,979,231 |
| A3-09-1000m-34An | SRR10912859 | SRR10912858 | 39,907,736 |
| A4-07-1000m-34An | SRR10912877 | SRR10912876 | 41,869,527 |
| A5-10-1000m-34An | SRR10912868 | SRR10912867 | 50,335,577 |
| A4-07-3000m-34An | SRR10912875 | SRR10912874 | 40,749,846 |
| A3-09-3500m-34An | SRR10912857 | SRR10912856 | 46,618,494 |
| A5-10-3500m-34An | SRR10912866 | SRR10912865 | 49,438,015 |

Machine-readable run metadata: ../data/manifests/PRJNA588686-selected-run-layout-20261219.tsv. Earlier caution that the two runs should not be assumed to be mates was appropriate before checking aliases; the present conclusion is provisional support for R1/R2, not a completed sequence-level validation. Archive BioSample identifiers alone cannot establish biological independence.

Concrete primary examples: https://www.ebi.ac.uk/ena/browser/api/xml/SRX7580520 and https://www.ebi.ac.uk/ena/browser/api/xml/SRX7580519 show distinct experiments and PAIRED library metadata; https://www.ebi.ac.uk/ena/browser/api/xml/SRR10912860 identifies the originally submitted file as LDR00546_S10_L002_R2_001.fastq.gz.

## 2. New Prydz Bay samples

ENA BioSample alias, recorded coordinates, and 2021-12 collection date:
- sample1: SAMN48728866 → SRX28934580 → SRR33709165; 66.85 S, 72.99 E.
- sample2: SAMN48728867 → SRX28934581 → SRR33709164; 67.49 S, 73 E.
- sample3: SAMN48728868 → SRX28934582 → SRR33709163; 66.8 S, 70.64 E.

The three BioSample coordinates match the corresponding latitude/longitude entries in Song Table 1. Table 1 reports 2,700 m for each; the fetched BioSample XML did not provide an independent water-depth value. ENA reports PAIRED and two FASTQ files per run.

Important unresolved discrepancy: Song methods state Illumina NovaSeq 6000 for metagenomic sequencing, while the ENA experiment/run records for all three newly generated samples say Illumina HiSeq 2000. These describe the same registered accessions but may reflect a metadata or manuscript error; the real instrument is UNKNOWN until corroborated. This is a provenance issue, not evidence of altered reads or wrong study conclusions.

Sources: https://www.ebi.ac.uk/ena/browser/api/xml/SAMN48728866 ; https://www.ebi.ac.uk/ena/browser/api/xml/SAMN48728867 ; https://www.ebi.ac.uk/ena/browser/api/xml/SAMN48728868 ; https://www.ebi.ac.uk/ena/browser/api/xml/SRR33709165. Machine-readable: ../data/manifests/PRJNA1267735-layout-20261219.tsv.

## 3. Thirteen western Antarctic sediments

All 13 labels in Song Table 1 match ENA sample_alias and its linked run among PRJNA573088: WA.009, WA.011, WA.017, WA.021, WA.026, WA.031, WA.057, WA.064, WA.068, WA.075, WA.098, WA.103 and WA.108. ENA reports 13 distinct BioSamples, PAIRED layout, HiSeq 2500 and two FASTQ files per run. Machine-readable: ../data/manifests/PRJNA573088-layout-20261219.tsv.

Garber et al. report 13 sampling locations and 16 high-quality MAGs; check those prior MAGs and other catalogues during novelty assessment. Cao et al. report 214 MAGs from 60 polar seawater samples; this is the total study, not a claim that all 214 derive from the nine selected samples. Reusing the same raw data does not make findings novel by itself.

## 4. Boundaries and next actions

1. Verify actual R1/R2 file integrity, read identifiers, ordering and counts before assembly; investigate the archive export representation if inconsistent.
2. Finish sample metadata crosswalk against Cao supplementary Table S1 and Garber supplementary metadata; preserve uncertainty for unreported collection dates and environmental variables.
3. Check original source data and supplementary materials' redistribution conditions; Cao article identifies CC BY 4.0 and generally CC0 for its data unless otherwise noted. Do not assume this determines all ENA/NCBI file rights.
4. Inspect the mirrored genome archive to count FASTA entries and cross-check against 186 MAGs, then plan verified raw data acquisition. The five mirrored original archives have already passed checksum on https://github.com/Johnny-Kao/antarctic-metagenome-research/actions/runs/50465540610.
5. Hypotheses H1–H3 remain NOT TESTED. No new species or candidate has been identified.

## 5. Baseline MAG archive listing audit

The saved `genome-archive-contents.txt` from source-dsmdao-v1 was inspected as text: 187 entries comprise one directory and 186 distinct `.fasta` paths. This matches the paper's reported count of 186 MAGs by filename; it does not establish FASTA content, sample attribution, completeness or contamination. File-name prefixes comprise 75 new sample1–3 entries, 15 SRR101... sediment entries and 96 SRR109... seawater entries. The 90/96 split by prefix matches the paper's stated sediment/seawater count, subject to validation of provenance. Listing: https://github.com/Johnny-Kao/antarctic-metagenome-research/releases/tag/source-dsmdao-v1 ; SHA-256 of listing 582b7ebff9afdc8e7cc68f9ea89755e47bd2290253095cebff3ecdd78a3b0347. The source archive checksum was validated in workflow run 50465540610.

## 6. BioSample collection dates, coordinates and scope

ENA sample search result records are preserved in ../data/manifests/PRJNA573088-sample-metadata-20261219.tsv, ../data/manifests/PRJNA1267735-sample-metadata-20261219.tsv and ../data/manifests/PRJNA588686-sample-metadata-20261219.tsv.

- All 13 sediment BioSamples report collection_date 2013-12; three Prydz Bay samples report 2021-12. ENA's returned depth field is blank for those 16 records; do not infer a verified water depth from that metadata.
- The two broad BioSamples in PRJNA588686 should not be treated as each of the 60 scientific sampling sites. ENA reports a single 2017-01-01 collection date for both; this date is not independently verified as the date of each of the nine deep Antarctic samples.
- The metadata for `SAMN13674977` labeled Antarctic Polar lists latitude 39.3, longitude 139.65, whereas `SAMN13674978` labeled Arctic Polar lists latitude -67.76, longitude -89.29. These coordinates are inconsistent with their region labels; causes and the correct per-run locations are UNKNOWN. They may be generic or erroneous records; do not assign these values to individual samples. Use Cao et al.'s sample-level supplementary table and Song et al.'s Table 1 for triangulation, subject to independent confirmation.
- Public archive availability and redistribution: https://www.ncbi.nlm.nih.gov/sra/docs/sequence-data-processing/ states that public sequence data may be retrieved and redistributed, and status can change. It does not replace checking dataset-specific rights or attribution. Cao et al. publish their article CC BY 4.0 and state that data in the article normally carry a CC0 waiver unless otherwise stated: https://link.springer.com/article/10.1186/s40168-020-00826-9#rightslink ; application to each archived file remains to be checked.
