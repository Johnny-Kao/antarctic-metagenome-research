# Initial input readiness preflight — 2026-12-21

Purpose: test that three independently archived Song normalized SRA inputs can be reassembled and a first 10,000-spot prefix exported to FASTQ, before configuring the full go/no-go pipeline. This is an input-readiness test, not species analysis, not the registered S1.5 go/no-go result, and not a representative comparison.

Frozen convenience inputs:
- SRR33709164: Prydz Bay sediment sample2, SAMN48728867, water depth 2700 m (not sediment depth), 2021-12.
- SRR10156263: Ross Sea sediment WA.075, SAMN12799100, water depth 531 m (not sediment depth).
- SRR10912856: A3 3500 m open seawater, SAMN13674977 is shared regional BioSample, not proof of independent cast; ENA reports paired library but one FASTQ per run, so read layout must be observed rather than presumed.

All three are listed in data/manifests/normalized-sra-releases-20261220.tsv; earlier all 34 releases passed independent reassembly and vdb validation. The three samples are not matched ecological replicates.

Checks: re-download release part checksum manifest and its attested GitHub SHA-256; verify all parts; reconstruct and compare original SHA-256; run vdb-validate; record SRA toolkit and runner resource/version; export first 10,000 spots via fastq-dump --split-files and report number of FASTQ files, records, first-header syntax, and sequence/quality-length mismatches. Fail on corruption or absent reads. Prefix evidence is not full dataset QC, pair matching, adapter assessment, genome assembly, or proof of species novelty. Processing happens on GitHub-hosted runner with runtime tool version recorded; this preflight does not establish the version-pinned scientific pipeline. Scientific workflow configuration and resource feasibility remain to be fixed before the S1.5 biological pilot.

Execution: [run 50727137287](https://github.com/Johnny-Kao/antarctic-metagenome-research/actions/runs/50727137287), workflow commit 1d883407f7d525f3a19a71384249e7031dff11a3. At submission all three jobs queued; no result asserted. Inspect individual jobs and published evidence releases before reporting success. Sample IDs are pinned for this input preflight only; full S1.5 plan and thresholds remain to be finalized before running species-novelty research.


Update: [run 50727137287](https://github.com/Johnny-Kao/antarctic-metagenome-research/actions/runs/50727137287) completed successfully for all three inputs. Each job passed source manifest hash, part hash, reconstructed SRA SHA-256, vdb-validate, and prefix extraction/FASTQ structure checks as implemented. Evidence is in input-preflight-20261221-<run> releases. This is a prefix-only input preflight; biological analysis and independent paired-end equivalence are not established.

Read-back: SRR33709164 and SRR10156263 each emitted _1 and _2 FASTQ with 10,000 records per file and zero sequence/quality length mismatches in the prefix. SRR10912856 emitted only _2 FASTQ with 10,000 records, despite paired-library metadata. Do not treat it alone as paired-end input; trace related SRR10912857 and verify spot/order and read identity before pairing, without assuming equivalence. Prefix headers alone do not prove complete pairing or biological independence.
