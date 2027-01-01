#!/usr/bin/env python3
"""Screen one existing viral-like contig against one deterministic tenth-run shard.

A zero sketch overlap is not evidence of absence. Each run is processed in a
separate process to release signature memory. Failures are recorded explicitly.
"""
import argparse
import csv
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

TARGET = Path("research/results/2026-12-28-candidate-followup/samples/k141_5185.fa")
EXPECTED = "91a834171309d73a60294365a706dac01e50121848f4d3e9f606546ec7b69f5d"

def target_hashes():
    from sourmash import MinHash
    lines = TARGET.read_text().splitlines()
    seq = "".join(x.strip() for x in lines if not x.startswith(">"))
    if len(seq) != 10003 or hashlib.sha256(seq.encode()).hexdigest() != EXPECTED:
        raise ValueError("target sequence checksum/length mismatch")
    mh = MinHash(n=0, ksize=31, scaled=1000)
    mh.add_sequence(seq, force=True)
    hashes = set(mh.hashes)
    if len(hashes) != 13:
        raise ValueError("unexpected target hash count")
    return hashes

def worker(path):
    from sourmash import load_file_as_signatures
    target = target_hashes()
    signatures = [s for s in load_file_as_signatures(path)
                  if s.minhash.ksize == 31 and s.minhash.scaled == 1000
                  and s.minhash.moltype == "DNA"]
    if len(signatures) != 1:
        raise ValueError("expected exactly one k31 scaled1000 DNA signature")
    shared = len(target.intersection(signatures[0].minhash.hashes))
    print(json.dumps({"query_hashes": len(target), "shared_hashes": shared,
                      "fraction": shared / len(target)}))

def main(shard):
    rows = list(csv.DictReader(open("input/index-manifest.tsv"), delimiter="\t"))
    rows.sort(key=lambda row: row["run"])
    if len(rows) != 360 or len({r["run"] for r in rows}) != 360:
        raise ValueError("expected 360 distinct runs")
    selected = [r for i, r in enumerate(rows) if i % 36 == shard]
    if len(selected) != 10:
        raise ValueError("unexpected shard size")
    out = Path("results/screen.tsv")
    fields = ["run", "sample_accessions", "sources", "release", "state",
              "query_hashes", "shared_hashes", "fraction", "error"]
    def write():
        with out.open("w", newline="") as f:
            w = csv.DictWriter(f, fields, delimiter="\t")
            w.writeheader()
            w.writerows(records)
    records = [{k: r.get(k, "") for k in fields} for r in selected]
    for r in records:
        r.update(state="NOT_ATTEMPTED", query_hashes="", shared_hashes="",
                 fraction="", error="")
    write()
    Path("results/LIMITATIONS.txt").write_text(
        "One 10003-bp candidate, not a complete genome or a species. "
        "k31 scaled=1000 samples only 13 target hashes. A match is a lead; "
        "zero overlap does not establish absence. Indexes, not independent "
        "biological samples. Confirm positives by read mapping and provenance.\n")
    for rec in records:
        run = rec["run"]
        path = Path("input") / (run + ".sig")
        print("Screening", run, flush=True)
        try:
            if next(x for x in selected if x["run"] == run)["state"] != "AVAILABLE":
                raise ValueError("manifest asset unavailable")
            restore = subprocess.run(
                [sys.executable, "scripts/restore_index.py", "--run", run,
                 "--k", "31", "--out", str(path)],
                capture_output=True, text=True, timeout=1800)
            if restore.returncode:
                raise RuntimeError("restore failed: " + restore.stderr[-400:])
            result = subprocess.run([sys.executable, __file__, "--worker", str(path)],
                                    capture_output=True, text=True, timeout=1200)
            if result.returncode:
                raise RuntimeError("comparison failed: " + result.stderr[-400:])
            data = json.loads(result.stdout.strip().splitlines()[-1])
            rec.update(data)
            rec["state"] = "VERIFIED"
        except Exception as e:
            rec["state"] = "ERROR"
            rec["error"] = (type(e).__name__ + ": " + str(e)).replace("\t", " ").replace("\n", " ")[:500]
        finally:
            path.unlink(missing_ok=True)
            write()
    failures = sum(r["state"] != "VERIFIED" for r in records)
    print(json.dumps({"shard": shard, "runs": len(records), "failures": failures}), flush=True)
    if failures:
        raise SystemExit(1)

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--worker")
    p.add_argument("--shard", type=int, choices=range(36))
    args = p.parse_args()
    if args.worker:
        worker(args.worker)
    elif args.shard is not None:
        main(args.shard)
    else:
        p.error("expected --shard or --worker")
