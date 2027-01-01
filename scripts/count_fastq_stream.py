#!/usr/bin/env python3
"""Pass through FASTQ bytes and record a validated count and visible progress."""
import json,sys,time
nlines=nbytes=0
start=last=time.monotonic()
while True:
    block=sys.stdin.buffer.read(1048576)
    if not block: break
    nlines+=block.count(b'\n'); nbytes+=len(block)
    sys.stdout.buffer.write(block)
    now=time.monotonic()
    if now-last>=30:
        print(f"FASTQ streamed: {nlines//4:,} records; {nbytes/1e9:.2f} GB; {now-start:.0f} s",file=sys.stderr,flush=True)
        last=now
if nlines == 0 or nlines % 4: raise SystemExit("FASTQ line count invalid")
with open("results/records.json","w") as f: json.dump({"records":nlines//4,"bytes":nbytes},f)
print(f"FASTQ complete: {nlines//4:,} records",file=sys.stderr,flush=True)
