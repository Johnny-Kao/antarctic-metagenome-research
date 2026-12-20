# Metadata reconciliation and first comparison shortlist — 2026-12-20 Asia/Tokyo

Status: **DATA PREPARATION PARTIAL / SPECIES ANALYSIS HOLD.** Repository Johnny-Kao/antarctic-metagenome-research, main; input HEAD before shortlist cd7bd20e1e72496c4a1b8b52d99d95ddd1dbad57. The user instructed uninterrupted execution of source and readiness work. No biological sequence analysis was performed.

## ACE underway environmental data

ACE Ferrybox primary record https://doi.org/10.5281/zenodo.3660852 (v1.0) and underway salinity https://doi.org/10.5281/zenodo.1494924 acquired by [workflow 50603472681](https://github.com/Johnny-Kao/antarctic-metagenome-research/actions/runs/50603472681), PASS. Four input files (Ferrybox 1-min CSV, salinity underway CSV, and the two READMEs) matched provider MD5. Source and results are in [ace-underway-environment-v1](https://github.com/Johnny-Kao/antarctic-metagenome-research/releases/tag/ace-underway-environment-v1); resulting file digests recorded; independent re-download not performed. Code scripts/match_ace_underway_environment.py.

All 11 previously unmatched ACE underway DNA records have a Ferrybox record at exactly the same recorded minute, with recorded GPS differences 0.017–0.822 km; this is a candidate temporal/spatial join, not evidence of the same aliquot. Records include paired size fractions and represent six DNA event IDs, not 11 independent collection events. The source is the **v1.0** processed dataset; README version note limits post-processed sensor columns to temperature, salinity, pressure, density. All 11 candidate chlorophyll values are NaN, not zero. Sensor temperatures/salinities are postprocessed (15-minute running mean; manufacturer calibration and ship-dependent bias correction) and were not independently verified.

Exact event-number matching identified 6 DNA rows in 3 event IDs. Event 1349 (2 DNA fractions) has a separate salinity observation at -10 min with WOCE flag 2; event 1350 (2 fractions) at +15 min with flag 3; event 1352 (2 fractions) at +44 min with flag 2. The latter lies outside the 15-min sensor-candidate threshold; all matches are event associations rather than confirmed same water aliquots. Remaining 5 DNA rows / 3 events have no exact match in the underway salinity CSV. Source README indicates a salinity bottle associated with event 1354 leaked; that does not prove the DNA filter sample leaked or was contaminated, and event 1354 has no exact row in the chosen underway CSV. Preserve this distinction.

## Ross ice shelf: replicates and controls

Primary paper https://doi.org/10.1038/s41467-021-27769-5 Methods describe 0.22µm in-situ filtration of ~200 L at each depth over ~2h, subsequent filter sectioning, and triplicate DNA extractions per depth. Therefore the 9 records are **not nine independent geographic stations or nine independently established casts**; they include within-depth extraction replication and cannot be treated as independent spatial/temporal ecological replicates without more provenance. The paper describes sampling nearby snow, drilling water, and englacial debris as possible contamination controls and checking temperature and salinity to investigate drilling-water intrusion. Such controls reduce specific concerns but do not prove all possible contamination absent.

The paper names NCBI PRJNA593264 for 16S. An ENA filereport for this project returns 15 AMPLICON runs titled Antarctica; all 15 associated BioSample XML records state New Zealand, 2016-05, 35.78 S 175.17 E, and nickel/cobalt/manganese/mixed shelf experiment descriptions. See [full 15-run conflict manifest](../data/manifests/ross-16s-prjna593264-conflict-20261220.tsv). Direct NCBI BioSample XML for SAMN10392700 independently reports the same New Zealand metadata and links PRJNA504304. This is a reproducible **archive/metadata inconsistency**, not evidence which labels or scientific results are wrong. Do not use these 15 as Ross control or sample amplicons until reconciled. Ross DNA metagenome PRJEB35712 samples SAMEA6374071–79 are a separate set; do not infer that their provenance is affected by this 16S metadata conflict.

## First shortlist (provisional; not final selected analysis input)

[First comparison shortlist](../data/manifests/first-comparison-shortlist-provisional-20261220.tsv) is a concrete 9-row sample-level plan with all corresponding run accessions, ENA file locations, provider hashes, and sizes:
- Cao A3 and A5: 0, 300, 3500 m at each station, six original sample labels / 12 associated run IDs. Source paper table reports coordinates and depth, but no sampling date, cast or independent replication; archive uses one region-level BioSample for multiple groups. Six records are not six proven independent casts.
- Tara 085: 5, 90, 790 m, three BioSamples / six associated runs. ENA records demonstrate samples span 2011-01-06–07 and different coordinates and sampling events; 085 is not a simultaneous cast. Inter-run independence is not implied.
- Cao A4 is excluded from primary shortlist because reported paper raw-read values for 0/300m are reversed relative to ENA run counts; cause and underlying correct association remain unknown. Ross is a different habitat and could provide supporting contextual contrast after quality/provenance review, not an open-ocean depth replicate.

The full candidate data remain NOT DOWNLOADED in this step (Song already has a separate ongoing acquisition), no author FASTQ byte identity asserted, no file MD5/read-pair/quality check on these new candidates. Do not equate a zero depth with photic production or water mass transport; source latitude, time, weather, seasons, size fractions and controls can confound contrasts. No single set has adequate demonstrated controls for making a new-species claim.

## Next execution dependencies

1. Trace Cao exact field dates/casts and physical properties, resolve A4 metadata conflict, examine blank/control availability and paired read structure.
2. Verify Tara 085 fraction, dates and field conditions against author original publication; recover blank/control accessions, determine whether two runs per BioSample are sequencing technical replicates, and verify those source files.
3. Evaluate candidate sample plan against realistic environment-control and read quality requirements; compare prior published MAG references before novelty claims.
4. Inspect ACE 3460m bottle/pooling and the 15-min sensor/source-QC caveats, confirm access to independent field data. Ross 16S metadata mismatch remains explicit HOLD on those amplicon records.
5. Track Song downloads and verify released FASTQ independently. Updated progress comes from the live Actions run and release assets, not this checkpoint.

The user did not authorize treating conflicting provenance as resolved, skipping independent QA, or claiming a novel species. File access is not download completion.

## Tara raw candidate acquisition — initiated, NOT complete

Three preliminary Tara 085 runs were selected for acquiring one sequencing run per depth: ERR599176 (5m), ERR599104 (90m), ERR599125 (790m), 6 ENA FASTQ files totaling 17,539,863,786 source-reported bytes. [Run 50603902825](https://github.com/Johnny-Kao/antarctic-metagenome-research/actions/runs/50603902825) is executing with bounded range downloads; each file must pass source ENA MD5, gzip test and uploaded-part digest checks before publication as a GitHub Release. This is data acquisition and functional integrity testing, not species analysis; exact original submitter-file byte identity and independent re-download validation are separate. Selection remains provisional due to dates, locations, controls and QA.

First [run 50603836941](https://github.com/Johnny-Kao/antarctic-metagenome-research/actions/runs/50603836941) was cancelled after identifying an incorrectly escaped range-header regex before any release was created. Source corrected at 76590a716be54e061550abbd19179d683460d025 by matching the existing validated workflow pattern; initial inventory in corrected run succeeded. Check live Actions and release tags before retrying; do not infer completion from a queued/running run. Track any failures/partial drafts separately.

## Kerguelen source cross-check

ENA PRJEB37465 reported positive latitudes for M2/M3/M4; independent MOBYDICK cruise map in Hunt et al. J Mar Systems 224 (2021) 103625 https://cebc.cnrs.fr/wp-content/uploads/publipdf/2021/HJMS224_2021.pdf shows all three south of the equator near 50.5S, 50.7S, 52.6S respectively, consistent with the geographical setting. This supports a likely missing minus sign in archive latitude, but does not independently verify exact DNA filter locations: retain original and explicitly flagged record; use field station coordinates only with separate provenance. Exact filter-to-event associations remain to check.
