#!/usr/bin/env python3
"""Inventory FASTA sequences inside the verified dsMDAO MAG archive."""
import csv
import hashlib
import json
import sys
import tarfile
from collections import Counter
from pathlib import Path

archive = Path(sys.argv[1])
outdir = Path(sys.argv[2])
outdir.mkdir(parents=True, exist_ok=True)
rows = []
with tarfile.open(archive, "r:gz") as tar:
    for member in tar:
        if not member.isfile() or not member.name.endswith((".fasta", ".fa", ".fna")):
            continue
        stream = tar.extractfile(member)
        if stream is None:
            raise RuntimeError(f"Cannot open {member.name}")
        filehash = hashlib.sha256()
        lengths = []
        current = None
        bases = Counter()
        for line in stream:
            filehash.update(line)
            line = line.strip()
            if not line:
                continue
            if line.startswith(b">"):
                if current is not None:
                    lengths.append(current)
                current = 0
            else:
                if current is None:
                    raise ValueError(f"Sequence before header: {member.name}")
                seq = line.upper()
                if any(base not in b"ACGTNRYKMSWBDHV" for base in seq):
                    raise ValueError(f"Unexpected sequence character in {member.name}")
                bases.update(seq)
                current += len(seq)
        if current is not None:
            lengths.append(current)
        if not lengths or not sum(lengths):
            raise ValueError(f"No sequence: {member.name}")
        lengths.sort(reverse=True)
        total = sum(lengths)
        acc = 0
        n50 = None
        for length in lengths:
            acc += length
            if acc * 2 >= total:
                n50 = length
                break
        name = Path(member.name).name
        sample_prefix = name.split("_bin_", 1)[0]
        acgt = sum(bases[x] for x in b"ACGT")
        gc_pct = 100 * (bases[ord("G")] + bases[ord("C")]) / acgt if acgt else None
        rows.append(dict(filename=name, archive_path=member.name, source_prefix=sample_prefix,
                         contig_count=len(lengths), bases=total, n50=n50, longest=lengths[0],
                         gc_percent=f"{gc_pct:.5f}" if gc_pct is not None else "",
                         ambiguous_bases=total-acgt, fasta_sha256=filehash.hexdigest()))
if len(rows) != 186 or len({r["archive_path"] for r in rows}) != len(rows):
    raise ValueError(f"Expected 186 unique FASTA files; found {len(rows)}")
rows.sort(key=lambda row: row["filename"])
with (outdir / "mag_sequence_inventory.tsv").open("w", newline="") as handle:
    writer = csv.DictWriter(handle, delimiter="\t", fieldnames=list(rows[0]))
    writer.writeheader()
    writer.writerows(rows)
counts = Counter(row["source_prefix"] for row in rows)
summary = {"archive":archive.name, "fasta_count":len(rows), "prefix_counts":dict(sorted(counts.items())),
           "fasta_sha256_duplicate_groups": [h for h, n in Counter(r["fasta_sha256"] for r in rows).items() if n > 1],
           "interpretation":"Sequence inventory only. No taxonomic novelty or genome completeness assessment."}
(outdir / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
print(json.dumps(summary, indent=2))
