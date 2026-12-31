#!/usr/bin/env python3
"""Restore one index release in a format sourmash can read.

For canonical and FASTA releases, outputs the original combined signature.
For sharded releases, restores the requested k-specific signature. Use -k
when calling sourmash in both cases. Requires gh authentication.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

REPO = "Johnny-Kao/antarctic-metagenome-research"
PILOTS = {"ERR5545376", "SRR22098112"}
FASTA = {"SRR22098103", "SRR22098104", "SRR22098108"}
SHARDED = {"SRR22098113", "SRR22098114"}

def sha(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(8 * 1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()

def download(tag, directory, patterns, repo):
    cmd = ["gh", "release", "download", tag, "-R", repo, "--dir", str(directory)]
    for pattern in patterns:
        cmd += ["--pattern", pattern]
    subprocess.run(cmd, check=True)

def restore(run, k, output, repo):
    if not re.fullmatch(r"(ERR|SRR)[0-9]+", run):
        raise ValueError("invalid run accession")
    output = Path(output).absolute()
    if output.exists():
        raise FileExistsError(str(output))
    output.parent.mkdir(parents=True, exist_ok=True)
    # Keep temporary files on the destination filesystem so rename is atomic.
    with tempfile.TemporaryDirectory(prefix=".index-restore-", dir=output.parent) as tmp:
        d = Path(tmp)
        if run in SHARDED:
            tag = f"broad-sharded-sketch-{run}-v1"
            download(tag, d, [f"k{k}.sig.part*", f"k{k}-original-sha256.txt", "parts-sha256.txt"], repo)
            entries = {}
            for line in (d / "parts-sha256.txt").read_text().splitlines():
                digest, filename = line.split(maxsplit=1)
                name = Path(filename.strip().lstrip("*")).name
                if not re.fullmatch(r"k(21|31)\.sig\.part[0-9]{3}", name) or name in entries:
                    raise ValueError("invalid parts manifest")
                entries[name] = digest
            selected = sorted(n for n in entries if n.startswith(f"k{k}.sig.part"))
            if not selected or selected != [f"k{k}.sig.part{i:03d}" for i in range(len(selected))]:
                raise ValueError("incomplete or non-contiguous parts")
            with (d / "restored.sig").open("wb") as out:
                for name in selected:
                    p = d / name
                    if not p.is_file() or sha(p) != entries[name]:
                        raise ValueError(f"part checksum mismatch: {name}")
                    with p.open("rb") as f:
                        shutil.copyfileobj(f, out, 8 * 1024 * 1024)
            expected = (d / f"k{k}-original-sha256.txt").read_text().split()[0]
            source = d / "restored.sig"
        else:
            tag = (f"broad-sketch-pilot-{run}-v1" if run in PILOTS else
                   f"fast-fasta-sketch-{run}-v1" if run in FASTA else
                   f"broad-sketch-{run}-v1")
            download(tag, d, [run + ".sig", "sketch-sha256.txt"], repo)
            expected = (d / "sketch-sha256.txt").read_text().split()[0]
            source = d / (run + ".sig")
        if not re.fullmatch(r"[0-9a-f]{64}", expected) or sha(source) != expected:
            raise ValueError("restored signature checksum mismatch")
        source.rename(output)
    print(json.dumps({"run": run, "k": k, "release": tag, "sha256": expected,
                      "output": str(output), "format": "k-specific" if run in SHARDED else "combined"}))

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--run", required=True)
    parser.add_argument("--k", required=True, type=int, choices=[21, 31])
    parser.add_argument("--out", required=True)
    parser.add_argument("--repo", default=os.environ.get("GH_REPO", REPO))
    args = parser.parse_args()
    restore(args.run, args.k, args.out, args.repo)

if __name__ == "__main__":
    main()
