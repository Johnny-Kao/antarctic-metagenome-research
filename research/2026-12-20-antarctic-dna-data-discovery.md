# Antarctic marine DNA data discovery — 2026-12-20

Scope: public data discovery and primary source checks. This is not an exhaustive census, downloaded DNA analysis, estimate of discovery probabilities, or proof that any unclassified genome is a new species. Do not add counts across projects without checking underlying samples and overlap.

## ACE — sample-to-DNA mapping found

Faure et al., https://doi.org/10.1038/s41467-026-69584-w ; raw sequencing project https://www.ncbi.nlm.nih.gov/bioproject/PRJEB83083/ . 218 shotgun metagenomes, 34 stations, 4–3800 m, austral summer 2016–17; multiple sample fractions, not 218 independent stations or years.

The authors' Zenodo record https://doi.org/10.5281/zenodo.14181291 explicitly contains `ACEsamples_CorrespondanceTable.xlsx`, 26,438 bytes, published MD5 26e98f83e673ea274d207066cd67403a. It maps sample IDs to BioSamples and ENA experiment/run codes. License as indicated in Zenodo record CC BY 4.0; attribute Faure et al. [Crosswalk retrieval workflow 50553144172](https://github.com/Johnny-Kao/antarctic-metagenome-research/actions/runs/50553144172), workflow HEAD e6644be0ecfe33de40a7e5a873d596b23d4bf3b8, was in progress at this checkpoint. Inspect run and release [ace-sample-crosswalk-v1](https://github.com/Johnny-Kao/antarctic-metagenome-research/releases/tag/ace-sample-crosswalk-v1) before claiming acquisition or content. Workflow verifies Zenodo MD5 and exports sheets; preserve the XLSX because an export may omit notes/formatting.

Concrete verified example, not a selected scientific priority: BioSample https://www.ncbi.nlm.nih.gov/biosample/SAMEA117376800 reports 2017-01-09, 150 m, 0.2–3 µm, station ACE1-19, event ACE1-318, latitude -53.1272, longitude 81.73741. https://www.ncbi.nlm.nih.gov/sra/ERX13428327 links it to experiment ERX13428327 and run ERR14025361, paired metagenomic WGS, 150,695,616 spots. These are source metadata only: the read file has NOT been downloaded or quality checked. Do not conflate this illustrative sample with the paper's 3460 m bottom-water sample or Mertz; independent ecological selection still required.

Other Zenodo objects include ACE_Unigenes_catalog.fa.gz (~16.8 GB), SO-RGC.fa.gz (~12.4 GB) and contig_GTDBlineage_kraken.tsv.gz (~0.916 GB), as catalogued by Zenodo API; they are published processed sequence/annotation results, not automatically raw reads or verified bacterial genomes. No bulk ACE data downloaded by this discovery step.

Environmental metadata and reported code: https://github.com/EmileFaure/ACE_gene_centric_scripts ; https://doi.org/10.1038/s41467-026-69584-w . Paper notes 56 possible measured variables for CTD samples, missing values and imputation; only a subset applies to each sample. Need actual source metadata and identify measured vs imputed. Coordinates, fraction and depth alone do not establish particle sinking, flux or causal links.

## Additional candidate datasets

- Palmer LTER, Dutta et al. (2023), https://doi.org/10.3389/fmicb.2023.1168507 and https://www.ncbi.nlm.nih.gov/bioproject/PRJNA894514/ : 48 selected western Antarctic Peninsula water samples shotgun sequenced and 137 dereplicated published MAGs. The broader Palmer LTER is long-term; this 48-sample study's own date/season/station coverage and repeated sampling must be verified before treating it as a time series. 137 previously published MAGs are prior art, not our discoveries.
- Cao et al. (2020), https://doi.org/10.1186/s40168-020-00826-9 and https://www.ncbi.nlm.nih.gov/bioproject/PRJNA588686/ : 60 polar samples across both poles, including nine Antarctic deep and 12 Antarctic surface in the groupings cited at https://pmc.ncbi.nlm.nih.gov/articles/PMC8520302/. The nine deep samples are already included in Song dataset: avoid double-counting. Surface sample run crosswalk still unknown.
- SCALE winter sea ice and seawater, https://doi.org/10.1128/mra.01298-24 : two ice cores and two surface seawater samples, 7 published MAGs; raw sequencing PRJNA1192238, genome assemblies PRJNA1167212. Complements winter/ice but limited sample count.
- Kerguelen, https://doi.org/10.1186/s40168-023-01600-3 : two stations visited on spring 2016 and late-summer 2018 cruises; metagenome work reported 133 MAGs and 285–339 million reads per metagenome, plus RNA/protein data. Deep reads may help assembly, but sequencing and MAG count are author-reported, and source DNA accession, raw availability, season/station correspondence and overlap must be verified before selection. Kerguelen subantarctic surface water is not Antarctic seabed.
- Existing Song dsMDAO, https://doi.org/10.1099/mgen.0.001847 : 25 combined seawater and seabed samples, 186 published MAGs. We have 34 normalized SRA runs and are separately acquiring 50 ENA FASTQ; live batch state is authoritative. These are not 34 independent biological samples.

## Next selection and quality checks

1. Check retrieval workflow status and verified crosswalk output; inspect actual columns, sheets, IDs and counts before deriving a sample table.
2. Retrieve corresponding ENA metadata and CTD environmental sources, track versions and missing/imputed data, compare IDs. Identify actual same-event depth and size-fraction combinations, and candidate controls; no assumed linkage between surface and seabed.
3. For Palmer and Cao enumerate run mappings, dates, sampling protocol and overlap; avoid treating 48 historic samples as continuous time series without evidence.
4. Make a short list based on ecological contrasts, genome reconstruction potential (coverage/quality), independent validation, and prior literature/database coverage. Include exclusion reasons and uncertainties. Establish budget and no-cost remote computation; no automatic whole ACE download.


## Update — original ACE crosswalk acquired

[Crosswalk run 50553144172](https://github.com/Johnny-Kao/antarctic-metagenome-research/actions/runs/50553144172) completed successfully. Original XLSX matched published Zenodo MD5 26e98f83e673ea274d207066cd67403a; actual SHA-256 d3094d154d79e054f0420d33dc521ffec8eefa1657b175775ebd494e25d3bf53. Original XLSX, TSV export, sheet description and checksums published in [ace-sample-crosswalk-v1](https://github.com/Johnny-Kao/antarctic-metagenome-research/releases/tag/ace-sample-crosswalk-v1). GitHub asset digests read back; not independently redownloaded checksum verification. One sheet has 219 rows including header, 218 data rows; fields Sample, Assembly_Group, DNA_Sequencing_Code, ACE_seq_name, BioSample_Code, ENA_Run_Code, ENA_Experiment_Code. No actual CTD environmental-variable table is included in this seven-column file.

The single row whose ACE_seq_name contains 3460m maps sample_7, ACE2_1465_112C_3460m, SAMEA117376919, ERX13428264, ERR14025298. The paper discusses one 3460 m Antarctic Bottom Water sample; likely the same but verify separate metadata/figures before asserting identity. Other IDs contain ACE2_1465 and 4m, 15m and 150m labels, but crosswalk naming alone does not prove same cast, pairing, simultaneous timing or causal transport. Do not select as a matched set until BioSample and CTD sample information are checked.

Palmer NCBI project https://www.ncbi.nlm.nih.gov/bioproject/PRJNA894514/ now independently confirms 48 experiments and 137 assemblies, a useful set of already published candidate references; 185 BioSamples include assembly records, not 185 independent collection events.

## Additional geographic source discovery — 2026-12-20

Discovery only; no sample-level inventory, deduplication, download or integrity validation has been performed for these newly listed sources. Geographic coverage is point sampling, not a coverage-area estimate.

- Ross Ice Shelf interior, three seawater samples at nominal 400, 550, 700 m: https://www.ncbi.nlm.nih.gov/bioproject/PRJEB35712/ ; paper https://doi.org/10.1038/s41467-021-27769-5 describes shotgun DNA, RNA, assemblies and existing MAGs. Confirm exact run-to-sample mapping and controls; under-ice location is not an open-ocean surface–deep matched profile.
- Weddell Sea surface-water research, https://doi.org/10.1111/1462-2920.16675, accession https://www.ebi.ac.uk/ena/browser/view/PRJEB66330 and https://www.ebi.ac.uk/ena/browser/view/PRJEB66339 ; published MAGs https://doi.io-warnemuende.de/10.12754/data-2023-0011. Check which samples are metagenomic vs other data, original environment vs incubation treatment, sizes, dates and run mapping before use.
- Amundsen Sea polynya 10 m seawater, https://doi.org/10.3389/fmicb.2015.01090 ; quality-filtered overlapping reads MG-RAST ASPIRE 4520502.3 and draft genomes https://www.ncbi.nlm.nih.gov/bioproject/PRJNA276743/ ; paper reports one sampled bloom, not seven independently sampled metagenomes. Check whether full original raw reads remain accessible; processed reads are not original raw data.
- East Antarctic Sabrina Coast / Totten Glacier three stations https://doi.org/10.1029/2022JG007252 : water-column 16S/18S amplicons and sediment ancient DNA shotgun. This provides contextual vertical comparison, but the water samples are not established as shotgun, and ancient sediment DNA does not demonstrate living organisms or sinking pathways. Determine archive accessions and availability.
- Correction to earlier descriptions of Song source sampling: Garber et al. https://doi.org/10.1128/mSphere.00770-21 state their PRJNA573088 shotgun sediment source includes Amundsen, Bellingshausen and Ross Seas. Song uses 13 samples from that project; exact location per selected Song sample remains to be mapped before claiming all three are represented in Song. Do not treat the original source as automatically independent from the Song subset.
- Additional targeted locus winter dataset PRJNA316748 has hundreds of archive experiments; targeted-locus reads are distinct from shotgun genome data, archive experiment counts are not independent samples, and counts/overlap require audit.
