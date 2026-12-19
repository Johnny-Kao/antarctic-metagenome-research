# Research log

## 2026-12-19 — project initiation

Status: INITIAL INVESTIGATION. No reads or genomes have been downloaded or analyzed. No species discovery is claimed.

### Goal

Identify and independently validate candidate previously uncharacterized microbial species in public Antarctic marine metagenomic data. Use Song et al. as a reference baseline, not an unquestioned ground truth. Preserve alternative hypotheses and rejected or unclassified material where feasible. A MAG or divergent sequence is a candidate, not proof of a formally described species.

### Primary sources

- Song et al., Deep-sea Microbial Dataset of the Antarctic Ocean, Microbial Genomics (2026), DOI: https://doi.org/10.1099/mgen.0.001847
- Paper and sample table: https://pmc.ncbi.nlm.nih.gov/articles/PMC13638183/
- Newly generated reads (three experiments): https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1267735/
- Authors' MAGs and annotations: https://github.com/xielisos567/dsMDAO_MAGs/releases/tag/v1.0.0
- Authors state custom scripts available on reasonable request; exact workflow, database snapshots and run-level correspondence remain unverified.

### Baseline data inventory

The paper reports 25 samples: 3 new Prydz Bay sediment samples, 13 previously public sediment samples and 9 previously public seawater samples. It reports 186 dereplicated MAGs. NCBI lists 3 experiments and 3 BioSamples in PRJNA1267735, 60 Gbases and 19,698 MB; actual files, checksums and download have not been verified.

Public seawater sample SRA pairs as printed in paper, one pair per sample:
- SRR10912860 / SRR10912861
- SRR10912878 / SRR10912879
- SRR10912869 / SRR10912870
- SRR10912858 / SRR10912859
- SRR10912876 / SRR10912877
- SRR10912867 / SRR10912868
- SRR10912874 / SRR10912875
- SRR10912856 / SRR10912857
- SRR10912865 / SRR10912866

Public sediment runs as printed in paper: SRR10156275, SRR10156274, SRR10156270, SRR10156269, SRR10156268, SRR10156267, SRR10156266, SRR10156265, SRR10156264, SRR10156263, SRR10156273, SRR10156272, SRR10156271. Run-to-sample identity and metadata require verification against primary records.

GitHub release API lists the following files; listing and published digests are not proof of downloaded/verified bytes:
- dereplicated_genomes_50_10.tar.gz, 166579201 bytes, sha256:6d2f8c8ddbcea87bc9a9664f848f986578fc6e8ca259af24178e26992dd89278
- eggnog.tar.gz, 101097211 bytes, sha256:470968de6b3b61cb7cc4585243412c8e55f130c4af04ee83490c9c00c7e5e53f
- kofam.tar.gz, 334789847 bytes, sha256:2479900ccc5b154d3f5aea219bacc161fa93ebcf473765f3be1e27800e36af6d
- abricate_vfdb.tar.gz, 32045 bytes, sha256:7f980a11a79614c68e2f8b73137c97071f97a6bd515b17445aa3785e5d320185
- result_dbcan.tar.gz, 316428 bytes, sha256:2d419fe64428813acf0a2b723b319795ae6a2175c4965a661078b05075dcc801

### Method observations and hypotheses

1. Paper mentions Trimmomatic as well as fastp/Cutadapt and BMTagger before assembly, without an unambiguous complete execution order and contamination reference in the text. Different tools may have been used sequentially. Hypothesis: reasonable filtering choices can affect recovery of poorly represented lineages. UNTESTED; no erroneous exclusion established.
2. Reported average 86.28 million raw reads and 72.00 million retained reads give 83.45% if same units and aggregation; paper also reports 95.15%. Different definitions/aggregation or a reporting error could explain this. Investigate per-run counts; not proof of data corruption.
3. Methods name PHASTER for prophage identification; figure caption mentions PhiSpy. Both may have been used; exact pipeline requires clarification. Not evidence that MAGs are invalid.
4. Individual samples were assembled independently and MAGs were retained at >50% estimated completeness and <10% contamination. Hypothesis: alternative assembly/binning may recover additional high-quality candidate lineages. Competing explanations include low read coverage, repeat ambiguity, contamination and strain mixing. Compare original baseline and independent methods, trace read support, retain exclusions and check quality.
5. Unmatched geography, depth and incomplete metadata limit causal interpretation of habitat differences. The paper acknowledges this limitation.

### Evidence and validation requirements

- Capture source accessions, provenance, sample metadata, dates, licenses, reference database versions, checksums and download verification.
- Preserve raw data and classify what was excluded/unclassified; do not assume every unknown sequence represents a new organism.
- Compare candidate MAGs against current reference genomes and relevant literature, inspect estimated completeness, contamination, assembly/read support and phylogeny. Sequence distance alone does not constitute formal species description.
- Track competing explanations, falsifiers, null results, limitations, pipeline versions and outputs. Reference-free or alternative algorithms also encode assumptions.
- Computational processing in GitHub Actions or isolated remote infrastructure; no unapproved local Mac compute.
- Large data location and storage architecture unresolved; avoid representing links or pointers as acquired files. GitHub ordinary Git file-size limits must be checked before upload.

### Next actions

1. Verify NCBI experiment/run/sample mappings and metadata for all 25 samples.
2. Obtain and checksum original MAG archive and available supplementary tables in a suitable remote environment; inspect content and licenses.
3. Confirm raw-read download location, integrity checks and reproducible retrieval; obtain complete methods/scripts where available.
4. Develop falsifiable candidate-recovery and classification evaluation, preserving baseline and alternatives before experiments.

No upstream communications are authorized by repository creation.
