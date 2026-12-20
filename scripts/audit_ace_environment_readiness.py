#!/usr/bin/env python3
"""Collect ACE published environmental metadata and audit the exploratory cast."""
import csv,hashlib,io,json,time,urllib.request,zipfile
from pathlib import Path
out=Path("work/results");out.mkdir(parents=True,exist_ok=True)
sources=[
 ("ace-ctd-deployment-summary.csv","https://zenodo.org/api/records/3813646/files/ace_ctd_deployment_summary.csv/content","90542dfc6f5feff84a1a6477d815b700"),
 ("ace-ctd-water-sampling.csv","https://zenodo.org/api/records/3813646/files/ace_ctd_water_sampling.csv/content","7d5f6d8d2cac4056ea0c60ff12363fab"),
 ("ace-ctd-bottle.zip","https://zenodo.org/api/records/3813646/files/ace_bottle_BOTTLE20200406CURRSGCMR.zip/content","a87d3a6b2bf76c6429225a167e18fcbc"),
 ("ace-ctd-readme.txt","https://zenodo.org/api/records/3813646/files/README.txt/content","fde8e815b091a582eef35703dedda6fe"),
 ("ace-environment-figshare.csv","https://ndownloader.figshare.com/files/54747014","e45b3e983ecda5779f26f79860917bde"),
]
for name,url,md5 in sources:
    for i in range(5):
        try:
            req=urllib.request.Request(url,headers={"User-Agent":"AntarcticResearchMetadata/1.0"})
            with urllib.request.urlopen(req,timeout=90) as f: data=f.read()
            if hashlib.md5(data).hexdigest()!=md5: raise ValueError(f"Published MD5 mismatch: {name}")
            (out/name).write_bytes(data)
            print(f"PASS {name} {len(data)} bytes",flush=True)
            break
        except Exception as e:
            print(f"FAIL attempt {i+1}: {name}: {e}",flush=True);time.sleep(2*(i+1))
    else: raise RuntimeError(f"Could not fetch and verify {name}")
with zipfile.ZipFile(out/"ace-ctd-bottle.zip") as z:
    if z.testzip() is not None: raise ValueError("corrupt bottle zip")
    entries=[{"name":x.filename,"size":x.file_size} for x in z.infolist()]
(out/"ace-ctd-bottle-contents.json").write_text(json.dumps(entries,indent=2)+"\n")
def read_csv(path,sep):
    with open(path,encoding="utf-8-sig",newline="") as f: return list(csv.DictReader(f,delimiter=sep))
cross=read_csv("work/sheet-1.tsv","\t")
env=read_csv(out/"ace-environment-figshare.csv",";")
groups={}
for x in env: groups.setdefault(x.get("ACE_seq_name",""),[]).append(x)
keep=["Event_number","CTD_cast_number","ACE_station_number","ACE_seq_name","Size_fraction","Depth_m",
      "Event_start_date","Event_end_date","Latitude","Longitude","Temperature_ITS90","Salinity_PSS78",
      "dO2_µmol.kg","Fluorescence_mg.m3","POC_µM","Water_mass"]
rows=[]
for x in cross:
    name=x["ACE_seq_name"];matches=groups.get(name,[])
    base={"sample":x["Sample"],"ace_seq_name":name,"biosample":x["BioSample_Code"],
          "run":x["ENA_Run_Code"],"environment_match_count":len(matches)}
    if len(matches)==1:
        for k in keep: base[k]=matches[0].get(k,"")
    else:
        for k in keep: base[k]=""
    base["environment_provenance"]="processed published metadata; per-cell measured vs imputed not independently established"
    rows.append(base)
fields=list(rows[0])
with open(out/"ace-environment-match.tsv","w",newline="",encoding="utf8") as f:
    w=csv.DictWriter(f,fieldnames=fields,delimiter="\t",lineterminator="\n");w.writeheader();w.writerows(rows)
dep=read_csv(out/"ace-ctd-deployment-summary.csv",",")
sampling=read_csv(out/"ace-ctd-water-sampling.csv",",")
event=[r for r in dep if r.get("SECT_ID")=="ACE02" and r.get("CASTNO")=="26" and r.get("ace_event_number")=="1465"]
if len(event)!=1: raise ValueError("Expected one independently identified ACE02 cast 26 deployment")
bottles=[r for r in sampling if r.get("SECT_ID")=="ACE02" and r.get("ctd_cast_number")=="26" and r.get("ace_event_number")=="1465"]
if not bottles: raise ValueError("No matching cast 26 sampling records")
with open(out/"ace2-1465-water-sampling.tsv","w",newline="",encoding="utf8") as f:
    w=csv.DictWriter(f,fieldnames=list(bottles[0]),delimiter="\t",lineterminator="\n");w.writeheader();w.writerows(bottles)
summary={"crosswalk_samples":len(cross),"matched_exactly_once":sum(r["environment_match_count"]==1 for r in rows),
         "unmatched":sum(r["environment_match_count"]==0 for r in rows),
         "ambiguous":sum(r["environment_match_count"]>1 for r in rows),
         "cast26_event":event[0],"cast26_water_sampling_records":len(bottles),
         "limitations":["Figshare values are processed; measured versus imputed is not established cell by cell.",
           "CTD cast recorded loss of communication and bottles 3 and 14 leaking.",
           "Deep genetics samples list bottles 3 through 7; individual DNA library to bottle/pooling not established.",
           "CTD README says oxygen uncalibrated and backscatter sensor absent on leg 2.",
           "Water-sampling parameter list is not itself a measured flux or proof of usable measurement.",
           "Same cast does not establish vertical transport or biological replication."]}
(out/"ace-readiness-summary.json").write_text(json.dumps(summary,indent=2,ensure_ascii=False)+"\n")
with open(out/"SHA256SUMS.txt","w") as f:
    for p in sorted(out.iterdir()):
        if p.is_file() and p.name!="SHA256SUMS.txt":
            f.write(hashlib.sha256(p.read_bytes()).hexdigest()+"  "+p.name+"\n")
print(json.dumps(summary,indent=2,ensure_ascii=False))
