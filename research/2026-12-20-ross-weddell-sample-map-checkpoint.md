# Ross / Weddell sample-map checkpoint — 2026-12-20 Asia/Tokyo

Status: **PARTIAL / biological analysis HOLD**. Scope: public sample and file metadata, no sequencing read acquisition or biological analysis. Repository Johnny-Kao/antarctic-metagenome-research, branch main. Initial main HEAD at resumption 92e2a31abe7cf132147899616250f4825286919f; sample manifest created at 400d58a90d85d5c9d25ee50e318570e72134ceda and depth-reference flag corrected at c8d2b48f00a4f3f11d16e52cc451e7f3c007189b. Check current HEAD and actions on resumption.

## Delivered

[data/manifests/ross-weddell-shotgun-ena-20261220.tsv](../data/manifests/ross-weddell-shotgun-ena-20261220.tsv) contains 14 ENA BioSample-to-metagenomic-run rows (9 Ross, 5 Weddell), original title, reported date, coordinates, depth, description, FASTQ location, ENA MD5, byte count and flags. ENA filereport result=read_run, individual ENA sample XML; retrieved 2026-12-20. Exactly 9 and 5 rows respectively, each links paired FASTQ. ENA run report enumerated 11 total Ross runs, 9 METAGENOMIC and 2 METATRANSCRIPTOMIC; RNA excluded. Weddell PRJEB66339 is amplicon data and is not included in the shotgun table. FASTQ totals from reported sizes: Ross 18 files 20,961,621,706 bytes; Weddell 10 files 74,976,275,023 bytes. Metadata retrieval, not downloaded files, and neither archive MD5 nor FASTQ quality tested.

## Ross Ice Shelf

Original paper https://doi.org/10.1038/s41467-021-27769-5 ; ENA project PRJEB35712. Nine metagenomes, three archive-labelled replicates at each of three depths, at a single borehole HWD-2; same-location replicates cannot be counted as independent geographic stations and the biological versus technical independence of the three needs further source-level clarification. The authors' paper says 400, 550, 700 m measured from the upper surface of the 370 m ice shelf, corresponding to 30, 180, 330 m below ice-water interface. ENA sample descriptions incorrectly or inconsistently describe 400, 550, 700 m below ice-shelf base. Both are retained; do not merge into 0–200 m sunlight or open-water depth categories without considering the ice cover and reference frame. Water-column data do not contain a surface-ocean or seafloor sample. The paper presents previously recovered genomes; they are prior art to examine, not new discoveries.

## Weddell Sea

Original paper https://doi.org/10.1111/1462-2920.16675 ; ENA PRJEB66330. Five metagenomes: PS111 station 82, 1 and 50 m, 2018-02-18; PS117 station 57, 15 and 75 m, 2019-01-24; PS111 station 40, 2 m, ENA 2018-10-02. The paper says the five samples were collected at the stations when manipulation experiments were being set up; do not confuse with incubated amplicon samples, but exact processing provenance remains to be reviewed. The paper reports 130 high-quality MAGs as prior art. Same station and date do not by themselves prove identical cast or independent replicate.

**Date conflict:** ENA SAMEA114426145 / ERR12075130 states 2018-10-02, but the paper reports the PS111 expedition ran 2018-01-19 to 2018-03-14. Official event list https://www.pangaea.de/expeditions/events/PS111 records PS111_40-3 CTD at 2018-02-10 09:22, location -76.00103,-54.23996 close to the sample's -76,-54.239. The ship station date strongly supports a date-entry issue but an exact event-to-DNA-bottle link remains unverified: preserve the source date, flag it, do not silently replace or claim resolution.

## Song sediment geography and deduplication

Existing 13-record Song PRJNA573088 sediment metadata cross-matches 13 unique BioSamples to its 13 archived runs. Region labels: Amundsen Sea 3; Bellingshausen Sea 3; Ross Sea 2; near Ross Shelf 3; Wrights Gulf 2. Per https://doi.org/10.1128/mSphere.00770-21 this project is the prior Garber dataset used by Song: these are the same samples and cannot be added again as a new independent study. Sample sediment is seafloor habitat, not a deep-water column sample. The existing ENA sample manifest has missing sample-level depths; consult original paper supplement and other field records before mapping seafloor depth. The 14 new ENA IDs do not match those 13 Song sediment BioSamples or runs; this narrow ID comparison does NOT establish no overlap with all ACE, Palmer, Cao or other collections, nor prove physical independence.

## Next steps / limits

1. Reconcile Ross depth reference and cast/filter replicate protocol against primary supplementary records; obtain blanks and published MAG links if available.
2. Verify PS111 station 40 DNA-to-event/bottle provenance; preserve date conflict until resolved. Check Weddell filter sizes, controls, per-sample prior genome provenance.
3. Map PRJNA588686 sample/run-to-original-paper station/depth via original supplemental metadata: BioSample IDs are regional aggregates, not independent sites; nine of its Antarctic deep samples are already in Song. Compare against ACE and Palmer as actual archive accession and event-level matching permits.
4. Complete raw Weddell amplicon inventory separately and East Antarctica / Amundsen source-file mappings; determine accessions and whether shotgun vs marker vs ancient DNA.
5. Do not select final comparison set or start biological sequence analysis before readiness decision. Raw FASTQs from these newly mapped projects remain NOT DOWNLOADED/NOT VERIFIED. Coverage is sample points, not % of ocean area.
