#!/usr/bin/env python3
"""Build an auditable ACE/Palmer sample map from public ENA metadata."""
import csv, hashlib, io, json, os, re, sys, time
import urllib.parse, urllib.request
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict
from pathlib import Path

OUT = Path("work/results")
OUT.mkdir(parents=True, exist_ok=True)

def get(url):
    error = None
    for i in range(6):
        try:
            req = urllib.request.Request(url, headers={"User-Agent":"AntarcticResearchMetadata/1.0"})
            with urllib.request.urlopen(req, timeout=90) as r:
                return r.read()
        except Exception as e:
            error = e
            print(f"request failed attempt {i+1}: {type(e).__name__}: {e}", flush=True)
            time.sleep(2 * (i+1))
    raise RuntimeError(f"Request failed: {url}: {error}")

def write_tsv(path, rows, fields):
    with open(path, "w", encoding="utf8", newline="") as f:
        w=csv.DictWriter(f, fieldnames=fields, delimiter="\t", lineterminator="\n", extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)

def filereport(project):
    params={"accession":project, "result":"read_run",
        "fields":"run_accession,sample_accession,experiment_accession,fastq_ftp,fastq_md5,fastq_bytes,read_count,base_count",
        "format":"tsv", "download":"false"}
    url="https://www.ebi.ac.uk/ena/portal/api/filereport?"+urllib.parse.urlencode(params)
    data=get(url)
    (OUT / f"{project}-ena-run-report.tsv").write_bytes(data)
    rows=list(csv.DictReader(io.StringIO(data.decode("utf8")), delimiter="\t"))
    if not rows or not all(r.get("run_accession") and r.get("sample_accession") for r in rows):
        raise RuntimeError(f"Invalid run report for {project}")
    return rows

def sample_xml(accessions, name):
    rows={}
    unique=sorted(set(accessions))
    for start in range(0,len(unique),20):
        ids=unique[start:start+20]
        url="https://www.ebi.ac.uk/ena/browser/api/xml/"+",".join(ids)
        data=get(url)
        root=ET.fromstring(data)
        for el in root.findall(".//SAMPLE"):
            acc=el.attrib.get("accession","")
            if not acc or acc in rows:
                raise RuntimeError(f"Missing or duplicate sample accession {acc}")
            attrs=defaultdict(list)
            for a in el.findall("./SAMPLE_ATTRIBUTES/SAMPLE_ATTRIBUTE"):
                tag=(a.findtext("TAG") or "").strip().lower().replace("_"," ")
                value=(a.findtext("VALUE") or "").strip()
                unit=(a.findtext("UNITS") or "").strip()
                attrs[tag].append({"value":value, "unit":unit})
            rows[acc]={"alias":el.attrib.get("alias",""),"attributes":dict(attrs)}
        print(f"{name} metadata batch {start//20+1}: requested {len(ids)}, accumulated {len(rows)}",flush=True)
    missing=sorted(set(unique)-set(rows))
    extra=sorted(set(rows)-set(unique))
    (OUT / f"{name}-sample-attributes.json").write_text(json.dumps(rows,indent=2,sort_keys=True,ensure_ascii=False)+"\n")
    if missing or extra:
        raise RuntimeError(f"{name}: missing {missing}; extra {extra}")
    return rows

def attr(attrs,*names):
    for n in names:
        for x in attrs.get(n,[]):
            if x["value"]: return x["value"]
    return ""

def coords(attrs):
    lat=attr(attrs,"geographic location (latitude)","latitude","lat")
    lon=attr(attrs,"geographic location (longitude)","longitude","lon")
    raw=attr(attrs,"lat lon")
    if raw and (not lat or not lon):
        m=re.fullmatch(r"\s*(\d+(?:\.\d+)?)\s*([NS])\s+(\d+(?:\.\d+)?)\s*([EW])\s*",raw,re.I)
        if m:
            lat=str(float(m[1])*(-1 if m[2].upper()=="S" else 1))
            lon=str(float(m[3])*(-1 if m[4].upper()=="W" else 1))
    return lat,lon,raw

def depth_class(value):
    try: n=float(value)
    except ValueError: return "UNKNOWN"
    if n<0: return "UNKNOWN"
    if n<=200: return "0-200m"
    if n<=1000: return "200-1000m"
    return ">1000m"

with open("work/sheet-1.tsv", encoding="utf8", newline="") as f:
    cross=list(csv.DictReader(f,delimiter="\t"))
if len(cross)!=218: raise RuntimeError(f"Unexpected ACE crosswalk row count {len(cross)}")
ace_runs=filereport("PRJEB83083")
pal_runs=filereport("PRJNA894514")
a_meta=sample_xml([r["BioSample_Code"] for r in cross],"ACE")
p_meta=sample_xml([r["sample_accession"] for r in pal_runs],"Palmer")
ace_cross={r["ENA_Run_Code"]:r for r in cross}
if len(ace_cross)!=len(cross): raise RuntimeError("Duplicate ACE run ID in crosswalk")
ace_missing=sorted(set(ace_cross)-{r["run_accession"] for r in ace_runs})
ace_extra=sorted({r["run_accession"] for r in ace_runs}-set(ace_cross))
if ace_missing or ace_extra: raise RuntimeError(f"ACE crosswalk mismatch missing={ace_missing} extra={ace_extra}")

fields=["dataset","sample_accession","sample_alias","run_accession","experiment_accession",
        "collection_date_as_recorded","latitude","longitude","lat_lon_as_recorded","depth_m_as_recorded",
        "depth_band_approx","station_label","event_label","cast_label","size_min_um_as_recorded",
        "size_max_um_as_recorded","read_count_as_reported","base_count_as_reported","fastq_ftp",
        "fastq_md5","fastq_bytes","biosample_url","run_metadata_url","notes"]
rows=[]
for project, runrows, meta in [("ACE",ace_runs,a_meta),("Palmer",pal_runs,p_meta)]:
    for run in runrows:
        sid=run["sample_accession"]
        if sid not in meta: raise RuntimeError(f"Run references unavailable sample {sid}")
        if project=="ACE" and ace_cross[run["run_accession"]]["BioSample_Code"]!=sid:
            raise RuntimeError(f"ACE sample mismatch for {run['run_accession']}")
        sample=meta[sid]; attrs=sample["attributes"]
        lat,lon,raw=coords(attrs)
        dep=attr(attrs,"depth")
        rows.append({"dataset":project,"sample_accession":sid,"sample_alias":sample["alias"],
            "run_accession":run["run_accession"],"experiment_accession":run["experiment_accession"],
            "collection_date_as_recorded":attr(attrs,"collection date"),
            "latitude":lat,"longitude":lon,"lat_lon_as_recorded":raw,
            "depth_m_as_recorded":dep,"depth_band_approx":depth_class(dep),
            "station_label":attr(attrs,"station label","station"),
            "event_label":attr(attrs,"event label","event"),
            "cast_label":attr(attrs,"ctd cast label","cast label"),
            "size_min_um_as_recorded":attr(attrs,"size-fraction lower threshold","size fraction lower threshold"),
            "size_max_um_as_recorded":attr(attrs,"size-fraction upper threshold","size fraction upper threshold"),
            "read_count_as_reported":run["read_count"],"base_count_as_reported":run["base_count"],
            "fastq_ftp":run["fastq_ftp"],"fastq_md5":run["fastq_md5"],"fastq_bytes":run["fastq_bytes"],
            "biosample_url":"https://www.ebi.ac.uk/ena/browser/view/"+sid,
            "run_metadata_url":"https://www.ebi.ac.uk/ena/browser/view/"+run["run_accession"],
            "notes":"source metadata only; actual files, sample QC and experimental pairing not independently verified"})
rows.sort(key=lambda r:(r["dataset"],r["sample_accession"],r["run_accession"]))
write_tsv(OUT/"ace-palmer-sample-map.tsv",rows,fields)
groups=defaultdict(list)
for r in rows:
    if r["dataset"]=="ACE" and r["event_label"] and r["cast_label"] and r["station_label"] and r["collection_date_as_recorded"] and r["depth_m_as_recorded"]:
        groups[(r["station_label"],r["event_label"],r["cast_label"])].append(r)
contrast=[]
for key,rr in sorted(groups.items()):
    try: depths=sorted({float(r["depth_m_as_recorded"]) for r in rr})
    except ValueError: continue
    if len(depths)<2: continue
    contrast.append({"station":key[0],"event":key[1],"cast":key[2],
        "depths_m":";".join(str(x) for x in depths),"sample_count":len(rr),
        "dates":";".join(sorted({r["collection_date_as_recorded"] for r in rr})),
        "biosamples":";".join(r["sample_accession"] for r in rr),
        "runs":";".join(r["run_accession"] for r in rr),
        "scope":"candidate same station/event/cast; check actual sampling time, depth, filters and other controls"})
write_tsv(OUT/"ace-candidate-depth-groups.tsv",contrast,
          ["station","event","cast","depths_m","sample_count","dates","biosamples","runs","scope"])
summary={"rows":len(rows),"dataset_rows":dict(Counter(r["dataset"] for r in rows)),
    "metadata_complete":{p:{field:sum(bool(r[field]) for r in rows if r["dataset"]==p)
        for field in ["collection_date_as_recorded","latitude","longitude","depth_m_as_recorded","station_label","event_label","cast_label","fastq_ftp"]}
        for p in ["ACE","Palmer"]},
    "depth_bands":{p:dict(Counter(r["depth_band_approx"] for r in rows if r["dataset"]==p)) for p in ["ACE","Palmer"]},
    "candidate_ace_same_event_cast_depth_groups":len(contrast),
    "limitations":["Original ENA metadata as retrieved; not verified with independent source or field measurements.",
       "0-200m boundary is an approximate convenience, not a universal euphotic-depth limit.",
       "Same-event groups are candidate comparisons, not proven vertical transport.",
       "Palmer sample-level MAG attribution and independent replication not resolved.",
       "FASTQ locations are metadata, not downloaded or validated sequencing data."]}
(OUT/"sample-map-summary.json").write_text(json.dumps(summary,indent=2)+"\n")
with open(OUT/"SHA256SUMS.txt","w") as f:
    for path in sorted(OUT.iterdir()):
        if path.name=="SHA256SUMS.txt" or not path.is_file(): continue
        digest=hashlib.sha256(path.read_bytes()).hexdigest()
        f.write(f"{digest}  {path.name}\n")
print(json.dumps(summary,indent=2),flush=True)
