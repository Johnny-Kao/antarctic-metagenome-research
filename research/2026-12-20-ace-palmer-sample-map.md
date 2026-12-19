# ACE and Palmer sample map checkpoint — 2026-12-20

Repository Johnny-Kao/antarctic-metagenome-research, main. Source metadata snapshot from [sample map workflow 50553975996](https://github.com/Johnny-Kao/antarctic-metagenome-research/actions/runs/50553975996), workflow HEAD 5b203a60842fa89120da2edc1b79b37acfe64a92, SUCCESS. [Evidence release](https://github.com/Johnny-Kao/antarctic-metagenome-research/releases/tag/ace-palmer-sample-map-v1), SHA-256-listed source snapshots and derived tables. Independently downloaded summary and selected records for inspection; full asset re-download/checksum not yet done.

## Observed metadata mapping

- `ace-palmer-sample-map.tsv`: 266 run rows, 218 distinct ACE BioSamples/runs and 48 distinct Palmer BioSamples/runs. Crosswalk ACE BioSample–run IDs validated against ENA report. Each row contains original sample label, collection date as stored, latitude, longitude, reported depth, sample accession, experiment, run, ENA FASTQ paths, file sizes, MD5 and reported read/base counts. These fields are source metadata, not evidence downloaded FASTQ or independent verification.
- ACE: 218/218 nonempty dates, coordinates, depths and ENA FASTQ links; 206/218 nonempty station/event/cast labels. Palmer: 48/48 nonempty dates, coordinates, depths and ENA FASTQ links; none of 48 has populated ENA station/event/cast label fields in this export. Missing does not mean no station exists; use published Supplement S1 and original records.
- Coordinate range sanity check on all 266 returned 0 outside latitude ±90° / longitude ±180°. This does NOT verify geographic correctness or measurement quality. ENA 218 ACE date strings contain a `Z+` suffix; examples include `Z+00`, but some end in `Z+01` through `Z+05`. These do not safely establish a standard timezone meaning; original strings have been preserved, no normalization attempted. Check author records before sub-day matching.
- Reported depth categories: ACE 199 at 0–200 m, 18 at >200–1000 m, 1 at >1000 m. Palmer 45 at 0–200 m, 3 at >200–1000 m. These are sample/run counts, not unique independent stations and not observed organism counts. The 200 m boundary is a convenience, not a physically verified photic boundary.
- `ace-candidate-depth-groups.tsv` reports 38 ACE station+event+cast group labels with >=2 distinct reported depths. These are candidates for controls, not 38 independent replicates of a single experiment, and metadata cannot establish water-column transport or causal relationships.

## Concrete ACE candidate group — not yet sequenced by us

ENA records list station ACE2-55, event ACE2-1465, cast ACE2-26, lat -70.1966 / lon -159.059 and the same recorded date string 2017-02-08T18:30:00Z+00. These three have nominally matching 0.2–40 µm size fraction:

| Depth | BioSample | Run |
|---|---|---|
| 15 m | SAMEA117376917 | ERR14025297 |
| 150 m | SAMEA117376914 | ERR14025294 |
| 3460 m | SAMEA117376919 | ERR14025298 |

A 4 m sample (SAMEA117376911, ERR14025424) has 0.2–3 µm fraction, not the same 0.2–40 fraction. Additional 15 and 150 m fraction variants exist. Reported time may be a shared cast timestamp, not independently measured collection times. Verify CTD/author metadata, actual fraction protocol, data quality, read depth, and appropriateness of matched controls. The sole >1000 m ACE sample cannot establish statistical replication for abyssal environment. The authors report one exceptional 3460 m Antarctic Bottom Water sample; plausible crosswalk match, but verify paper figure/source before identity assertion. Song seabed samples are separate expeditions and not automatically paired.

## Previously published Palmer MAG provenance

[Palmer provenance workflow 50554215191](https://github.com/Johnny-Kao/antarctic-metagenome-research/actions/runs/50554215191), HEAD e9147ad2f519c2acf64067d603db226c2de57212, SUCCESS. [Published metadata and source snapshots](https://github.com/Johnny-Kao/antarctic-metagenome-research/releases/tag/palmer-published-mag-provenance-v1): NCBI assembly and BioSample records link all 137 previously published assemblies by their derived-from source ID text to ENA raw run records; 35 distinct source samples have at least one linked assembly. Source text/ID linkage is not independent confirmation of biological identity or reference-based novelty assessment. Other 13 samples lacking a link in this set are NOT evidence of absent MAGs or taxa; the reference set is restricted to this project's 137 records.

Dutta et al. selected 48 samples based in part on prior 16S unclassified abundance, depth and latitude (https://doi.org/10.3389/fmicb.2023.1168507). This intentional enrichment can help discovery but prevents treating the 48 as a random census. Their 137 MAGs and other studies are prior art, not our discoveries. Current map does not establish independent discovery across ACE/Palmer or match actual corresponding taxa.

## Remaining work / limitations

- Obtain and cross-check ACE CTD, sample timing, relevant environmental variables and fraction controls. Track measured/missing/imputed values. Also obtain Palmer Supplement S1 to reconcile station labels and metadata.
- Evaluate ACE candidate/control design across comparable fractions and depth; document one bottom-water sample and confounding, no unsupported probability or discovery claim.
- Track Song existing independent FASTQ work separately via live [batch 50548477345](https://github.com/Johnny-Kao/antarctic-metagenome-research/actions/runs/50548477345).
- Compare candidate genomes to Palmer/Song/GTDB/NCBI and independent samples only when appropriate DNA analysis is performed. No ACE/Palmer DNA sequence downloaded or analyzed in this mapping stage, no new species candidate identified.


## Palmer candidate depth groups

Using the published sample-map TSV, grouping solely by identical recorded calendar date plus exact parsed latitude/longitude yields six groups with more than one reported depth. The resulting [Palmer candidate groups](../data/manifests/palmer-candidate-depth-groups-20261220.tsv) enumerate associated sample/run IDs. This simple grouping does not prove same cast, contemporaneous sampling, sample independence, comparability or movement of matter; original authors' Supplement S1 and primary records still need review. Grouping calculation filtered Palmer rows with nonempty date, latitude, longitude and depth; the distinct depth criterion is >1. One example 2020-01-12 at -64.609283, -68.293367 contains recorded depths 0, 18, 38, 50, 65, 100 and 275 m. Differing sequencing depths or associated methods require adjustment before comparison. No new samples or DNA have been downloaded.
