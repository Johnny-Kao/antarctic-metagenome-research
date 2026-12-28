# Candidate k141_5185: broader reference and completed-index pilot — 2026-12-28

Hypothesis: the existing 10,003-bp WA.075 contig contains a sequence signal shared with further sequencing runs, and/or identifiable in broader GTDB representatives. These observations can prioritize read-level investigation but cannot establish a species.

Input: independently checksum-verified full assembly release pilot-wa075-megahit-monitor-v1, contig k141_5185; sourmash 4.9.4 k31 scaled=1000; published completed broad-sketch releases. Inventory run/accession/tag/size, source and checksums. Select 12 smallest available signature assets at run time, excluding the three previously tested accessions and the WA.075 source accession. This is a cost-bounded technical pilot biased toward small signatures and is not representative; retain selection metadata and failed download/validation attempts. Never treat absent or failed signatures as negative. Per run report number and fraction of the 13 contig sketch hashes shared. This does not demonstrate full-contig presence or independent biological replication.

Broad-reference test: independently checksum-verify the same contig input, compute its k31 scaled=1000 sketch, and search the GTDB RS226 representative genome k31 sketch database used in the earlier pilot. Locally compute and compare reference file SHA-256 with the previously recorded checksum before analysis. Search for references sharing at least one of the 13 hashes; collect rank, names and containment. A single shared 31-mer or a sketch hit is not a species identification, complete sequence alignment, or sequence-to-organism linkage. No hit does not imply novelty; reference database is incomplete and does not include eukaryotes/viruses. Do not compare unweighted per-query kmer fractions with organism counts.

Record all results, versions and limitations. Cross-sample read mapping, low-complexity check, sequence alignment, sample independence, MAG quality, ANI and phylogeny remain NOT RUN. No new-species claim.

## Execution checkpoint

Triggered [run 52246649317](https://github.com/Johnny-Kao/antarctic-metagenome-research/actions/runs/52246649317) on commit 96a66fe262769b15c4783f9af30191a092ecef5a. Two independent GitHub-hosted jobs: 12-sample screening and GTDB search. Both were in progress at observation; no result or biological claim yet. Preserve artifacts in GitHub repository after completion; inspect each job outcome, including any failed sample entries. Other bulk indexing continues independently.

## Results checkpoint

[Run 52246649317](https://github.com/Johnny-Kao/antarctic-metagenome-research/actions/runs/52246649317) succeeded for both jobs. Input full assembly was independently SHA-256 checked and the candidate length is 10,003 bp. Complete outputs including the extracted FASTA, selected sample list, reference checksum and search logs are committed in [results](results/2026-12-28-candidate-followup/).

All 12 selected sample sketches were downloaded and SHA-256 verified; 9 had at least 3 of 13 sampled k31 hashes shared, one had 1, and two had 0. SRR10912851 and SRR10912829 had 13/13; this is sketch containment, not full-contig read mapping, and the source dataset/sample relationships are not yet verified. The 12 smallest eligible files are not representative; sample size, protocol, coverage, shared reads and contamination can all affect results.

GTDB RS226 search loaded 143,384 representative genome signatures. No signature exceeded the 0.07 containment threshold; a single shared query hash of 13 would be about 0.0769, subject to tool comparison semantics. This says only that these sampled k-mers did not yield a reported match against this particular reference under these parameters. It does not establish novelty, rule out known sequences in other databases, or determine organism identity. Query sketch has only 13 sampled hashes. Raw reads mapping, sample independence, gene annotation, full sequence alignment, contamination controls, MAG construction and quality and ANI remain NOT RUN. Research claim: an unvalidated sequence-level lead, not a new species.
