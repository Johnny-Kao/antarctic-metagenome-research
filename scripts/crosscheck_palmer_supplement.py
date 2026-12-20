#!/usr/bin/env python3
"""Cross-check published Palmer S1 sample rows with ENA run metadata."""
import csv,hashlib,json
from collections import Counter,defaultdict
from pathlib import Path
p=Path("work");out=p/"results";out.mkdir(parents=True,exist_ok=True)
def rd(path):
    with open(path,encoding="utf8",newline="") as f:return list(csv.DictReader(f,delimiter="\t"))
maprows=[x for x in rd(p/"ace-palmer-sample-map.tsv") if x["dataset"]=="Palmer"]
supp=rd(p/"table_1-sheet-1.tsv")
idx=defaultdict(list)
for s in supp:idx[s["Sample_ID"].strip()].append(s)
rows=[]
for x in maprows:
    candidates=idx.get(x["sample_alias"],[])
    y=candidates[0] if len(candidates)==1 else {}
    def near(a,b):
        try:return abs(float(a)-float(b))<=0.00001
        except (ValueError,TypeError):return None
    def equal_depth(a,b):
        try:return abs(float(a)-float(b))<0.01
        except (ValueError,TypeError):return None
    la=near(x["latitude"],y.get("Latitude",""));lo=near(x["longitude"],y.get("Longitude",""))
    depth=equal_depth(x["depth_m_as_recorded"],y.get("Depth",""))
    d1=x["collection_date_as_recorded"][:10];d2=y.get("Collection Date","")[:10]
    dt=(d1==d2) if d1 and d2 else None
    if not candidates:status="NO_MATCH"
    elif len(candidates)>1:status="DUPLICATE_ALIAS"
    elif all(z is True for z in (la,lo,depth,dt)):status="METADATA_AGREES"
    elif any(z is False for z in (la,lo,depth,dt)):status="METADATA_CONFLICT"
    else:status="INCOMPLETE_COMPARISON"
    rows.append({"sample_alias":x["sample_alias"],"biosample":x["sample_accession"],
       "run":x["run_accession"],"source_s1_match_count":len(candidates),"status":status,
       "ena_date":d1,"paper_date":d2,"ena_depth_m":x["depth_m_as_recorded"],"paper_depth_m":y.get("Depth",""),
       "ena_lat":x["latitude"],"paper_lat":y.get("Latitude",""),"ena_lon":x["longitude"],"paper_lon":y.get("Longitude",""),
       "paper_station":y.get("Station ",""),"paper_region":y.get("Region",""),
       "paper_depth_category":y.get("depth_profile",""),"filtered_reads_author":y.get("Total reads passed filter",""),
       "fastq_ftp":x["fastq_ftp"],"fastq_md5":x["fastq_md5"],"fastq_bytes":x["fastq_bytes"],
       "caveat":"Matching values corroborate records, not independent measurements, same cast or suitability"})
fields=list(rows[0])
with open(out/"palmer-sample-crosscheck.tsv","w",encoding="utf8",newline="") as f:
    w=csv.DictWriter(f,fieldnames=fields,delimiter="\t",lineterminator="\n");w.writeheader();w.writerows(rows)
groups=defaultdict(list)
for x in rows:
    if x["status"]=="METADATA_AGREES" and x["paper_station"] and x["paper_date"]:
        groups[(x["paper_station"],x["paper_date"])].append(x)
contrasts=[]
for (station,date),rr in sorted(groups.items()):
    depths=sorted({float(x["paper_depth_m"]) for x in rr})
    if len(depths)<2:continue
    contrasts.append({"paper_station":station,"date":date,"depths_m":";".join(map(str,depths)),
       "run_accessions":";".join(x["run"] for x in rr),
       "biosamples":";".join(x["biosample"] for x in rr),
       "status":"same paper station and date; cast, timing, sampling independence, filters and QC not confirmed"})
with open(out/"palmer-paper-station-date-groups.tsv","w",encoding="utf8",newline="") as f:
    w=csv.DictWriter(f,fieldnames=["paper_station","date","depths_m","run_accessions","biosamples","status"],delimiter="\t",lineterminator="\n");w.writeheader();w.writerows(contrasts)
summary={"ena_runs":len(maprows),"paper_s1_rows":len(supp),"status":dict(Counter(x["status"] for x in rows)),
         "candidate_same_station_date_groups":len(contrasts),
         "tolerance":"lat/lon 0.00001 degrees; depth 0.01 m; date calendar day only",
         "limitations":["Agreement between paper and archive can reflect shared submission; it is not independent ground truth.",
         "Same station and date does not prove same cast or replicate independence.",
         "Missing values are unknown, not zero; sequence and contamination QC not performed.",
         "Author S1 filtered read counts are reported numbers; not our independently verified counts."]}
(out/"palmer-sample-crosscheck-summary.json").write_text(json.dumps(summary,indent=2)+"\n")
with open(out/"SHA256SUMS.txt","w") as f:
    for x in sorted(out.iterdir()):
        if x.is_file() and x.name!="SHA256SUMS.txt":f.write(hashlib.sha256(x.read_bytes()).hexdigest()+"  "+x.name+"\n")
print(json.dumps(summary,indent=2))
