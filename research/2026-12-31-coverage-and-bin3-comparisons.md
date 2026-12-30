# Exploratory comparisons: target contig and bin.3 — 2026-12-31

Hypotheses: (1) some other contigs in the verified WA.075 assembly may have a cross-run read-depth pattern similar to k141_5185, warranting further checks for shared genomic context; (2) coverage bin.3 (CheckM2 estimate 67.04% completeness, 0.26% contamination) may match a previously published Song MAG or a GTDB representative.

Depth: reuse the previously persisted per-contig depth tables from source SRR10156263 and three whole-assembly mappings SRR10912851, SRR10912829 and ERR5545376. Verify each published SHA-256 and contig IDs/lengths. For contigs >=2500 bp, rank by closeness of per-sample log relative-depth profiles to target, with pseudocount 0.1; retain distances, per-run depths, target depths, bin membership and caveats. Sampling depth differs, so profiles are scaled within sample relative to target. This is an exploratory ranking, not proof of co-occurrence or a species. Two SRR runs share a BioSample, so not independent replication. One assembly, different library protocols, low coverage, strain differences, repeats, uneven depth and mapping bias limit interpretation. Do not form a MAG merely from correlation.

Bin.3: restore bin archive and verify checksum and CheckM2 bin identity against existing recorded summary. Sketch k31 scaled=1000; compare separately with verified Song 186 MAG reference and GTDB RS226 representatives using sourmash search, reporting parameter, database digest, nearest query-containment and identifiers. Sequence sketch similarity alone does not establish species, ANI, exact closest genome or novelty. GTDB covers bacteria and archaea only; missing hit can reflect incompleteness and method sensitivity. Detailed nearest-genome sequence comparisons (ANI with coverage), contamination/chimerism, phylogeny and literature verification remain necessary. Bin.3 does not contain target k141_5185: do not conflate their results. All source IDs and methods are retained.


## Execution checkpoint

Started [run 52844410038](https://github.com/Johnny-Kao/antarctic-metagenome-research/actions/runs/52844410038), workflow commit 4003418a582bb9c8b0fab07c529feb866ad687b4. Two jobs run independently; no findings are assumed until files and logs are inspected. A similar depth profile alone is not genome membership; sketch containment is not genome-wide ANI. The four input depth tables include two runs from the same BioSample. Preserve all results and unresolved alternatives.


## Preliminary depth ranking and recovery

Depth ranking run 52844410038 computed successfully on 1,890 contigs of at least 2,500 bp; top five are k141_384513 (4,523 bp), k141_261116 (4,634 bp), k141_271323 (5,333 bp), k141_183 (4,246 bp), k141_78524 (3,937 bp). Ranked on dispersion of relative log-depth across four runs including two that share one BioSample. This is a heuristic, not evidence of shared genome; small independent sample count and mapping bias severely limit discrimination. Do not form a bin based on ranking alone. The job failed after calculation on release creation HTTP 500; exact result artifact 18278303586 is saved; recovery run 52844540910 republishes it, no recomputation. Bin.3 reference comparison is still in progress at observation; do not treat as a result.


Recovery [52844540910](https://github.com/Johnny-Kao/antarctic-metagenome-research/actions/runs/52844540910) completed successfully; exact full ranking and summary durably published as [candidate-k141-depth-ranking-recovered-52844410038](https://github.com/Johnny-Kao/antarctic-metagenome-research/releases/tag/candidate-k141-depth-ranking-recovered-52844410038). Bin.3 job remains in progress; no reference comparison conclusion yet.


## External evidence and sequence-level follow-up

The sourmash k31 comparison completed: bin.3 shares ~74.35% of its sampled hashes with Song SRR10156263_bin_1 and ~70.52% with SRR10156271_bin_2; source mapping verified by reference-description.txt and signature MD5. This is sketch query containment, not 74% genome identity, and bin.3 originates in the same sample as the strongest Song bin. GTDB comparison has one low-containment hit. To test whether bin.3 represents rediscovery, compare its verified FASTA directly in both directions with the two matching Song MAG FASTAs using FastANI 1.33, record mapped and total fragments, source checksums, parameters and explicitly report no-output as inconclusive. Original Song archive checksum 6d2f8c8ddbcea87bc9a9664f848f986578fc6e8ca259af24178e26992dd89278. Similarity in aligned fragments plus coverage and contamination checks, and broader references, not any single threshold, are needed for taxonomy.

External cross-check: NCBI states WGS assemblies are in a separate WGS search database (https://www.ncbi.nlm.nih.gov/genbank/wgs/); previous five no-hit windows used core_nt, not WGS, and megablast is close-homology oriented. geNomad combines marker profiles and a classifier for viruses and plasmids (https://www.nature.com/articles/s41587-023-01953-y); a score is not proof and this alternative origin is untested. Paired-read links and assembly graph can supplement depth similarity (https://doi.org/10.1186/s12859-021-04284-4), but repeats, contaminations, mobile DNA and shared BioSample remain confounders. Thus target and bin.3 remain separate and neither is an established new species.


## FastANI result — bin.3 vs Song MAGs

[Run 52847683630](https://github.com/Johnny-Kao/antarctic-metagenome-research/actions/runs/52847683630) passed and saved [results](https://github.com/Johnny-Kao/antarctic-metagenome-research/releases/tag/candidate-bin3-song-ani-52847683630). Bin.3 versus Song SRR10156263_bin_1: FastANI 98.8534%, 387/510 query fragments mapped (75.88%); reciprocal 98.519%, 387/516 (75.00%). Bin.3 versus SRR10156271_bin_2: 98.0055%, 402/510 (78.82%); reciprocal 97.733%, 414/718 (57.66%). These closely related genomic matches support that bin.3 likely overlaps the previously published Song MAGs rather than representing a previously unrecorded species cluster; quality, fragmented assembly and matching coverage remain limitations. Crucially bin.3 does not include target k141_5185; this result neither identifies nor disproves novelty of the target contig. Formal taxonomic claims require broader references, taxonomy and robust validation.


## Target validation follow-up — 2026-12-31

Submit the same five overlapping target windows separately via NCBI Common URL API with requested database wgs and megablast; record request IDs as durable release assets and explicitly verify actual database and response, errors and hits. This is close-sequence search only, subject to NCBI coverage and compute limits; no hit is not proof of novelty. Try geNomad classification on target and five depth-ranked contigs with verified source hashes; save database identity, software version, scores and markers and limitations. Classification is a prediction; genome or species status remains unproven. Separately assess cross-contig paired-read links using the source sample's verified full paired reads mapped to the whole assembly, including primary alignments and MAPQ filters. Repeats, cross-mapping and chimeras are controls/alternative explanations, not proof of same organism. The two SRR runs share BioSample; do not count as independent validation.
