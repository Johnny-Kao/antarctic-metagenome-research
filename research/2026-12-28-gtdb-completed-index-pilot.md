# GTDB RS226 first-pass comparison pilot

The user requests useful analysis of completed sketches without waiting for all inputs. Existing full-corpus sketching continues independently.

## Pilot scope
- ERR5545376, Ross Ice Shelf, independently restored full-read pilot signature.
- SRR22098112, Palmer water-column, independently restored full-read pilot signature.
- ERR14025320, ACE, completed broad-screen run.

Compare independently, not pooled, against the sourmash GTDB RS226 representative genomes k=31, scaled=1000 database (https://sourmash.readthedocs.io/en/stable/databases-md/gtdb226.html). Record source URL, date, computed SHA-256 (not an independently supplied expected checksum), sourmash version, sample signature checksums, command, threshold, resource use, complete CSV and logs.

## Interpretation safeguards
- GTDB RS226 representative genomes cover bacteria and archaea; they do not cover all organisms or all public genomes. Existing raw sketches include sequencing errors and have not had a separately assessed quality-filtering policy.
- Low matches, unassigned hashes, and any abundance-weighted percentages are not counts of organisms, proportions of unknown species, or proof of new species. Scaled sketches sample k-mers and can miss rare signals.
- A positive reference match is sequence similarity, not confirmed presence of a named organism; validate by reads and genomic context.
- Compare index-level signals, decide whether the broader database yields a useful improvement over the 186 Song MAG baseline, and measure resource/time. Investigate promising signals later with sequence context, assembly, genome quality, independent sampling and appropriate negative controls. No candidate species claim at pilot stage.
