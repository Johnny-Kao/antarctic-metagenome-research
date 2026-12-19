# Source transfer and baseline MAG inventory — 2026-12-19

Repository: Johnny-Kao/antarctic-metagenome-research, main. All run states below are snapshots; re-read Actions, release assets and current HEAD before resuming.

## Raw data transfer diagnosis

- [ENA FASTQ retry 50470531811](https://github.com/Johnny-Kao/antarctic-metagenome-research/actions/runs/50470531811) FAILED after 20 attempts on SRR10912861. Logs show repeated TLS unexpected EOF, one truncated response and connection failures. Pair check and release upload were skipped; no full FASTQ persisted. Partial download was on an ephemeral runner and is no longer available. Do not treat this as a data or sequencing error.
- [Endpoint probe 50477291262](https://github.com/Johnny-Kao/antarctic-metagenome-research/actions/runs/50477291262), job 155751443437: ENA FTP HTTPS failed to connect; NCBI public AWS S3 normalized objects for SRR10912861 and SRR10912860 each returned HTTP 206 and 1,048,576 bytes. This tests access to small ranges only, not full downloads or integrity.
- NCBI describes sra-pub-run-odp as public normalized SRA data (https://www.ncbi.nlm.nih.gov/sra/docs/sra-aws-download/). A normalized SRA file is a different representation from ENA's FASTQ; the ENA FASTQ MD5 cannot be applied to SRA bytes. Full semantic equivalence, FASTQ conversion, and paired-read IDs remain NOT TESTED.
- [Normalized SRA pilot 50477488398](https://github.com/Johnny-Kao/antarctic-metagenome-research/actions/runs/50477488398), run HEAD 8816b1a980e101ee394ceaef6387a8533d9ceb00, was started for both run accessions. Latest observed state at this checkpoint: SRR10912861 download IN PROGRESS; SRR10912860 QUEUED. Check both jobs and each `normalized-sra-SRR...` release, including draft releases, before retry. Workflow performs vdb-validate, local split/reassembly SHA-256, GitHub upload digest checks; no FASTQ conversion or pair-ID check is included.
- Source data attribution: Cao et al. 2020, DOI 10.1186/s40168-020-00826-9; PRJNA588686. Normalized SRA object is not the original submitted file. Preservation is provisional until files and release digests are verified.

## MAG baseline inventory

- [Inventory workflow 50477291262](https://github.com/Johnny-Kao/antarctic-metagenome-research/actions/runs/50477291262) on HEAD 4bc1af5c1cf90dac840f64c2dcea19c123dab88d: PASS. Source archive SHA-256 verified; 186 non-empty FASTA files parsed with the committed script `scripts/inventory_mags.py`.
- [Baseline results release](https://github.com/Johnny-Kao/antarctic-metagenome-research/releases/tag/baseline-mag-inventory-v1): `mag_sequence_inventory.tsv` SHA-256 7c564c66cdaf42a97a61c3c6d92c66d85bdfcd60f824a8a86979a200ac669836; `summary.json` SHA-256 84a6f8b84e840a089dedc4bc2c602c191948d28f4ffb1c60f148e8375d95910c; both assets read back via GitHub release API.
- Observed 186 FASTA files, 4–1508 contigs, assembled sequence length 666,147–6,625,234 bp and N50 2,317–1,146,998 bp; median assembled length 2,872,454 bp, median N50 13,667 bp. Sequence bytes had no identical whole-file SHA-256 duplicates; this is not a genome dereplication or species novelty test.
- N50, GC and sequence length are descriptive; they do not measure completeness, contamination or taxonomic identity. No candidate new species identified. H1–H3 NOT TESTED.

## Next

Read live status/logs of both normalized SRA jobs and inspect release assets/digests. Independently reconstruct the uploaded parts and verify the source SHA-256 and vdb-validate output before declaring a mirror complete. If either job fails, inspect partial draft releases before any retry. Establish actual FASTQ conversion and mate-ID correspondence separately. Continue novelty assessment with appropriate validated reference databases and controls.

## Update — pilot SRA acquisitions completed

Both jobs of [run 50477488398](https://github.com/Johnny-Kao/antarctic-metagenome-research/actions/runs/50477488398) completed successfully. Each downloaded the NCBI normalized SRA, passed vdb-validate, reconstructed the local chunks to the original computed SHA-256 before upload, and compared uploaded chunk digests to the GitHub API. Releases were read back as published:

- [SRR10912861](https://github.com/Johnny-Kao/antarctic-metagenome-research/releases/tag/normalized-sra-SRR10912861): 2,749,077,936 bytes in two SRA chunks.
- [SRR10912860](https://github.com/Johnny-Kao/antarctic-metagenome-research/releases/tag/normalized-sra-SRR10912860): 3,142,686,597 bytes in two SRA chunks.

Independent post-upload re-download, reconstruction, second vdb-validate and comparison of the first 10,000 original-format headers are underway in [run 50477981813](https://github.com/Johnny-Kao/antarctic-metagenome-research/actions/runs/50477981813), HEAD 729cfaa494378adc07915c952e46816311cd14e4. Check actual status and output; it does not perform a full paired-read audit or establish identity to the original ENA FASTQ files. These are two of 34 runs; remaining raw archives have not been acquired.

## Update — independent pilot verification passed; second batch started

[Independent run 50477981813](https://github.com/Johnny-Kao/antarctic-metagenome-research/actions/runs/50477981813), HEAD 729cfaa494378adc07915c952e46816311cd14e4, completed successfully. On a fresh runner it downloaded the uploaded chunks for SRR10912861 and SRR10912860, verified each part's SHA-256, reconstructed both SRA files, verified the reconstructed SHA-256 against each release manifest, and ran vdb-validate again. Evidence: [validation release](https://github.com/Johnny-Kao/antarctic-metagenome-research/releases/tag/pilot-sra-reassembly-validation-v1).

fastq-dump --origfmt yielded 10,000 preview records per run; all 10,000 corresponding header identifiers matched after removing optional /1 or /2 suffixes. This is a bounded preview of normalized SRA, not a full read-order check and not byte equality with ENA's original FASTQ. Full sequence and quality equality to original FASTQ remains NOT TESTED.

After confirming no existing same-name releases, launched [second-batch run 50478339723](https://github.com/Johnny-Kao/antarctic-metagenome-research/actions/runs/50478339723) on HEAD 6cb2160826c2241161bb6860ea2b7a1dc1e3ca77 for four normalized SRA runs SRR10912878/79 and SRR10912869/70, maximum two jobs in parallel. Each is designed to download NCBI normalized SRA, run vdb-validate, check local split/reassembly and verify uploaded part hashes; results are pending and must be read back. Independent re-download/reassembly and paired-ID preview will still be required for these newly acquired runs. Before retrying, inspect each release including drafts and job state; retries may not overwrite existing assets. None of the remaining 28 runs was launched as part of this batch.

Current decision: the pilot's source path is operational at two-run scope; this does not establish that all other SRA runs will succeed or that the original ENA FASTQ bytes have been archived. No new species candidate identified.

## Update — second batch acquired, independent validation running

[Second-batch acquisition 50478339723](https://github.com/Johnny-Kao/antarctic-metagenome-research/actions/runs/50478339723) completed successfully for SRR10912878, SRR10912879, SRR10912869 and SRR10912870. Each job reports successful download, vdb-validate, local split/reassembly SHA-256 and uploaded part digest checks. Thus six normalized SRA runs have passed initial acquisition including the two independently validated pilot runs. This is not acquisition of original ENA FASTQ files.

[Second-batch independent validation 50478787518](https://github.com/Johnny-Kao/antarctic-metagenome-research/actions/runs/50478787518) has been dispatched using `.github/workflows/validate-second-batch.yml`, code HEAD 1f2cc3bf011b2ec6eadfe14ff177f284f98eefd9 or later. It will independently redownload and reconstruct four runs, validate SRA objects and compare the first 10,000 original-format FASTQ headers for each sample. Check actual job state, head SHA and release outputs before claiming success. This bounded preview does not prove all read pairs or equality with original ENA FASTQ.

Next action: inspect all jobs and published releases from 50478787518, record outcomes, then continue staged acquisition for the remaining 28 runs with the same integrity controls.

## Update — all six pilot/batch archives independently verified; remaining runs dispatched

[Second-batch independent validation 50478787518](https://github.com/Johnny-Kao/antarctic-metagenome-research/actions/runs/50478787518), HEAD 1f2cc3bf011b2ec6eadfe14ff177f284f98eefd9, finished successfully for A4-07-300m and A5-10-300m. Each job redownloaded uploaded chunks, verified part SHA-256 and reassembled SHA-256, and ran vdb-validate. Each sample's first 10,000 original-format FASTQ headers matched, 0 mismatches: [A4 evidence](https://github.com/Johnny-Kao/antarctic-metagenome-research/releases/tag/second-batch-validation-A4-07-300m), [A5 evidence](https://github.com/Johnny-Kao/antarctic-metagenome-research/releases/tag/second-batch-validation-A5-10-300m). This is a prefix sample, not whole-file mate order or ENA FASTQ byte equality.

The initial three sample pairs, six runs total, have completed both initial and independent reconstruction verification. Remaining 28 normalized SRA runs were dispatched in [run 50478950566](https://github.com/Johnny-Kao/antarctic-metagenome-research/actions/runs/50478950566) on HEAD fa81271083744ecbec628ec96abf3d552ce44bfa, with max-parallel 2 within that workflow. Source attribution is selected by accession prefix (Cao, Garber, Song); each job attempts vdb-validate, local reconstruction, and GitHub part-digest verification. At dispatch, all 28 jobs were queued. Do not infer results; inspect each job and each draft/published release on resumption. This workflow does not independently redownload the remaining archives and does not check FASTQ pair IDs.

Next: read current status of run 50478950566; inventory each completed/failed/missing run and validate saved parts on fresh runners. Do not rerun an existing release without checking its draft/published state. H1–H3 NOT TESTED; no species candidate identified.

## Update — author supplementary workbook inspection dispatched

[Supplementary workbook audit 50479085605](https://github.com/Johnny-Kao/antarctic-metagenome-research/actions/runs/50479085605), workflow commit 35520200cd7bb9cd83003b6a134fe05ee49a2168, was dispatched to retrieve the published Song et al. supplementary archive from Europe PMC, extract the author workbook and inventory sheet names/preview rows. It was queued when checked. The workbook, sheet content and classification/quality claims are NOT YET verified; check workflow and actual release before reuse. The repository must not represent author-reported quality/classification as independently validated.

## Update — supplementary workbook retry

[Supplementary workbook audit 50479085605](https://github.com/Johnny-Kao/antarctic-metagenome-research/actions/runs/50479085605) FAILED because Europe PMC returned HTTP 503 for each attempt. No workbook or analysis was saved. No supplement release existed at the subsequent readback. Workflow was modified to validate direct PMC XLSX file structure before falling back to Europe PMC; [retry 50479254906](https://github.com/Johnny-Kao/antarctic-metagenome-research/actions/runs/50479254906) on HEAD 4a828c531f225468214c878b1d9809c03cb36808 has been dispatched. Inspect status and release before concluding it worked. It inventories reported sheet structure only; does not independently validate author quality/taxonomy.
