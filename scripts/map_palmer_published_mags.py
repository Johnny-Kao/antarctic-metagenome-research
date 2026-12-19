#!/usr/bin/env python3
"""Trace published Palmer MAG assemblies to source BioSamples and DNA runs."""
import csv,hashlib,io,json,re,time,urllib.parse,urllib.request
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path
out=Path("work/results");out.mkdir(parents=True,exist_ok=True)

def get(url):
    for i in range(6):
        try:
            req=urllib.request.Request(url,headers={"User-Agent":"AntarcticResearchMetadata/1.0"})
            with urllib.request.urlopen(req,timeout=90) as f: return f.read()
        except Exception as e:
            print(f"fetch attempt {i+1}: {type(e).__name__}: {e}",flush=True)
            time.sleep(2*(i+1))
    raise RuntimeError("fetch failed: "+url)

p={"accession":"PRJNA894514","result":"read_run","fields":"run_accession,sample_accession,experiment_accession","format":"tsv","download":"false"}
runs_raw=get("https://www.ebi.ac.uk/ena/portal/api/filereport?"+urllib.parse.urlencode(p))
(out/"palmer-run-source.tsv").write_bytes(runs_raw)
runs=list(csv.DictReader(io.StringIO(runs_raw.decode()),delimiter="\t"))
by_sample={}
for r in runs: by_sample.setdefault(r["sample_accession"],[]).append(r["run_accession"])
if not runs or len(by_sample)!=48: raise ValueError("Expected 48 raw BioSamples; inspect ENA output")
elink=get("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/elink.fcgi?dbfrom=bioproject&db=assembly&id=894514&retmode=json")
(out/"palmer-project-assembly-links.json").write_bytes(elink)
obj=json.loads(elink)
sets=obj["linksets"][0]["linksetdbs"]
ids=next(x["links"] for x in sets if x["linkname"]=="bioproject_assembly")
if len(ids)!=137: raise ValueError(f"Expected 137 assembly IDs, got {len(ids)}")
assemblies=[]
for start in range(0,len(ids),30):
    p={"db":"assembly","id":",".join(ids[start:start+30]),"retmode":"json"}
    raw=get("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?"+urllib.parse.urlencode(p))
    (out/f"palmer-assembly-summary-{start//30+1}.json").write_bytes(raw)
    obj=json.loads(raw)["result"]
    assemblies.extend(obj[str(i)] for i in ids[start:start+30])
biosample_ids=[str(x["biosampleid"]) for x in assemblies]
if len(set(biosample_ids))!=137: raise ValueError("Duplicate assembly BioSample IDs require review")
records={}
for start in range(0,len(biosample_ids),35):
    p={"db":"biosample","id":",".join(biosample_ids[start:start+35]),"retmode":"xml"}
    raw=get("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?"+urllib.parse.urlencode(p))
    (out/f"palmer-mag-biosamples-{start//35+1}.xml").write_bytes(raw)
    root=ET.fromstring(raw)
    for el in root.findall(".//BioSample"):
        acc=el.attrib.get("accession","")
        attrs={a.attrib.get("attribute_name",""):(a.text or "") for a in el.findall("./Attributes/Attribute")}
        records[acc]=attrs
    print(f"Retrieved {len(records)}/137 MAG BioSample records",flush=True)
if len(records)!=137: raise ValueError(f"Missing MAG BioSamples: {len(records)}")
rows=[]
for a in assemblies:
    mag=a["biosampleaccn"]
    derived=records[mag].get("derived-from","")
    source_ids=sorted(set(re.findall(r"SAM[ND][0-9]{8}",derived)))
    matched=[s for s in source_ids if s in by_sample]
    runs_found=sorted({r for s in matched for r in by_sample[s]})
    if not derived: status="UNKNOWN_NO_DERIVATION"
    elif not source_ids: status="UNKNOWN_NO_SOURCE_ID"
    elif not matched: status="UNMATCHED_SOURCE_ID"
    elif len(matched)!=len(source_ids): status="PARTIAL_MATCH"
    else: status="SOURCE_ID_MATCH"
    rows.append({"assembly_accession":a["assemblyaccession"],"mag_biosample":mag,
       "isolate":records[mag].get("isolate",""),"organism_as_reported":a["organism"],
       "source_biosample_ids":";".join(source_ids),"matched_source_biosamples":";".join(matched),
       "source_run_ids":";".join(runs_found),"link_status":status,
       "derived_from_verbatim":derived,
       "assembly_url":"https://www.ncbi.nlm.nih.gov/assembly/"+a["assemblyaccession"],
       "limitations":"existing published MAG; attribution based on recorded BioSample derived-from text, not independent biological validation"})
fields=list(rows[0])
with open(out/"palmer-mag-to-source-runs.tsv","w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=fields,delimiter="\t",lineterminator="\n")
    w.writeheader();w.writerows(rows)
summary={"assemblies":len(rows),"raw_sample_count":len(by_sample),
         "link_status":dict(Counter(r["link_status"] for r in rows)),
         "distinct_source_samples_with_link":len({s for r in rows for s in r["matched_source_biosamples"].split(";") if s}),
         "limitations":["MAG/sample links reflect public metadata text, not independent validation.","Pre-existing MAGs are prior art, not novel discoveries.","Unmatched or ambiguous entries must not be silently assigned."]}
(out/"palmer-mag-link-summary.json").write_text(json.dumps(summary,indent=2)+"\n")
with open(out/"SHA256SUMS.txt","w") as f:
    for x in sorted(out.iterdir()):
        if x.name!="SHA256SUMS.txt" and x.is_file():
            f.write(hashlib.sha256(x.read_bytes()).hexdigest()+"  "+x.name+"\n")
print(json.dumps(summary,indent=2))
