#!/usr/bin/env python3
"""Combine scoped sample records, preserving non-independence and provenance."""
import csv,hashlib,json,re
from collections import Counter,defaultdict
from pathlib import Path

root=Path("data/manifests"); work=Path("work"); out=work/"results";out.mkdir(parents=True,exist_ok=True)
def read(p):
    with open(p,encoding="utf-8-sig",newline="") as f:
        return list(csv.DictReader(f,delimiter="\t"))
def coord(value):
    value=(value or "").strip()
    if not value: return ""
    m=re.fullmatch(r"(-?\d+(?:\.\d+)?)\s*([NSEW])?",value,re.I)
    if not m:return ""
    v=float(m.group(1)); hemi=(m.group(2) or "").upper()
    if hemi in ("S","W"):v=-abs(v)
    return str(v)
records=[]
def add(dataset,id,biosample,runs,lat,lon,depth,reference,habitat,date,flags,source):
    records.append(dict(dataset=dataset,record_id=id,biosample=biosample,runs=runs,
      latitude=lat,longitude=lon,depth_m=depth,depth_reference=reference,habitat=habitat,
      date_as_reported=date,flags=flags,source=source))
ace=read(work/"ace-palmer-sample-map.tsv")
if len(ace)!=266:raise ValueError("Expected 266 ACE/Palmer run rows")
underway_ids={x["biosample"] for x in read(root/"ace-11-environment-unmatched-ena-20261220.tsv")}
for x in ace:
    sample_flag="run unit; field independence not proven"
    if x["sample_accession"] in underway_ids:sample_flag+="; underway environmental candidates available"
    if x["sample_accession"]=="SAMEA117376919":sample_flag+="; leaked bottle in same event; sample bottle association unknown"
    add(x["dataset"],x["sample_accession"],x["sample_accession"],x["run_accession"],
        x["latitude"],x["longitude"],x["depth_m_as_recorded"],"open_ocean_sea_surface",
        "water",x["collection_date_as_recorded"],sample_flag,
        "release:ace-palmer-sample-map-v1")
cao=read(root/"cao-antarctic-paper-run-crosswalk-20261220.tsv")
if len(cao)!=21:raise ValueError("Expected 21 Cao Antarctic title groups")
for x in cao:
    flag="shared_region_biosample; date_cast_unknown"
    if x["in_song"]=="YES":flag+="; reused_in_Song"
    if x["read_count_match_paper"]!="EQUAL":flag+="; paper_ENA_read_count_conflict"
    add("Cao",x["paper_sample"],"SAMN13674977",x["runs"],x["paper_latitude"],
        x["paper_longitude"],x["paper_depth_m"],"open_ocean_sea_surface","water","",flag,
        "doi:10.1186/s40168-020-00826-9 Table S1; ENA")
song=read(root/"song-22-sample-geography-20261220.tsv")
sed=[x for x in song if x["habitat"]=="sediment"]
if len(sed)!=13 or len(song)!=22:raise ValueError("Unexpected Song samples")
song_bios={x["sample_alias"]:x for x in read(root/"PRJNA573088-sample-metadata-20261219.tsv")}
for x in sed:
    b=song_bios.get(x["sample_id"])
    if not b:raise ValueError("Missing Song BioSample for "+x["sample_id"])
    add("Song_Garber",x["sample_id"],b["sample_accession"],x["runs"],x["latitude_song_table"],
        x["longitude_song_table"],x["depth_m_song_table"],"seafloor_water_depth",
        "sediment",b["collection_date"],"source BioSample in PRJNA573088; sediment depth is water depth",
        "doi:10.1099/mgen.0.001847 Table 1")
prydz=read(root/"song-prydz-sample-geography-20261220.tsv")
if len(prydz)!=3:raise ValueError("Unexpected Prydz entries")
for x in prydz:
    add("Song_Prydz",x["sample_id"],x["biosample"],x["run"],x["latitude_song_table"],
        x["longitude_song_table"],x["water_depth_m_song_table"],"seafloor_water_depth",
        "sediment",x["collection_date_as_reported"],"water depth is not sediment core depth",
        "doi:10.1099/mgen.0.001847 Table 1")
ross=read(root/"ross-weddell-shotgun-ena-20261220.tsv")
if len(ross)!=14:raise ValueError("Unexpected Ross/Weddell count")
for x in ross:
    is_ross=x["project"]=="PRJEB35712"
    add("Ross_under_ice" if is_ross else "Weddell",x["biosample"],x["biosample"],x["run"],
        coord(x["latitude_as_reported"]),coord(x["longitude_as_reported"]),
        x["paper_depth_below_ice_base_m"] if is_ross else x["depth_m_as_reported"],
        "below_ice_base_paper" if is_ross else "open_ocean_sea_surface",
        "sub_ice_water" if is_ross else "water",x["collection_date_as_reported"],x["flag"],
        "ENA "+x["project"]+" and original article")
tara=read(root/"tara-084-085-bacterial-shotgun-20261220.tsv")+read(root/"tara-082-bacterial-shotgun-20261220.tsv")
groups=defaultdict(list)
for x in tara:groups[x["biosample"]].append(x)
if len(groups)!=6 or len(tara)!=12:raise ValueError("Unexpected Tara scope")
for id,rr in groups.items():
    x=rr[0]
    if any(z["depth_m"]!=x["depth_m"] or z["latitude_start"]!=x["latitude_start"] for z in rr):
        raise ValueError("Conflicting run metadata for "+id)
    add("Tara",id,id,";".join(sorted(z["run"] for z in rr)),x["latitude_start"],x["longitude_start"],
        x["depth_m"],"open_ocean_sea_surface","water",x["date_time_start"],
        "multiple runs per BioSample; 082 South Atlantic context" if x["station"]=="TARA_082" else
        "multiple runs per BioSample; station 085 samples differ in time and location","ENA PRJEB1787")
other=read(root/"cao-kerguelen-scale-sponge-runs-20261220.tsv")
groups=defaultdict(list)
for x in other:
    if x["project"]!="PRJNA588686":groups[(x["project"],x["biosample"])].append(x)
if len(groups)!=11:raise ValueError("Unexpected Kerguelen/SCALE/sponge count")
for (project,id),rr in groups.items():
    x=rr[0];lat=coord(x["latitude_as_reported"]);lon=coord(x["longitude_as_reported"])
    if x["lat_lon_as_reported"]:
        m=re.fullmatch(r"([\d.]+)\s*([NS])\s+([\d.]+)\s*([EW])",x["lat_lon_as_reported"],re.I)
        if m:lat=coord(m.group(1)+" "+m.group(2));lon=coord(m.group(3)+" "+m.group(4))
    if project=="PRJEB37465":
        dataset="Kerguelen";habitat="water";lat="";flags="ENA latitude sign conflicts with independent south-hemisphere source; excluded from map until reconciled"
    elif project=="PRJNA1192238":
        dataset="SCALE";habitat="ice" if x["environment_as_reported"].lower()=="ice" else "water"
        flags="archive has five samples; original seven-MAG paper used four; exact depth unknown"
    else:
        dataset="Sponge";habitat="host_associated" if x["alias"]!="SW" else "water"
        flags="host-associated vs seawater distinguished; depth unknown"
    depth=x["depth_or_title_hint"] if x["depth_or_title_hint"].replace(".","",1).isdigit() else ""
    add(dataset,id,id,";".join(sorted(y["run"] for y in rr)),lat,lon,depth,
        "open_ocean_sea_surface" if depth else "unknown",habitat,x["date_as_reported"],flags,
        "ENA "+project)
sots=read(root/"sots-sinking-suspended-ena-20261220.tsv")
if len(sots)!=10:raise ValueError("Expected ten SOTS records")
for x in sots:
    m=re.fullmatch(r"([\\d.]+)\\s*([NS])\\s+([\\d.]+)\\s*([EW])",x["lat_lon"],re.I)
    if not m:raise ValueError("Unexpected SOTS coordinate "+x["lat_lon"])
    flag="subantarctic context; station fractions paired not independent field stations; MLD+10m exact depth unknown; "+x["availability_flag"]
    if x["run_accession"]=="SRR24202168":flag+="; NCBI normalized SRA listed with MD5 but not downloaded"
    add("SOTS",x["sample_accession"],x["sample_accession"],x["run_accession"],
        coord(m.group(1)+" "+m.group(2)),coord(m.group(3)+" "+m.group(4)),"","unknown",
        x["fraction"]+"_particles",x["collection_date"],flag,"ENA PRJNA749920; doi:10.1128/msphere.00420-22")
if len(records)!=344:raise ValueError(f"Unexpected integrated record count: {len(records)}")
for x in records:
    if x["latitude"]:
        a,b=float(x["latitude"]),float(x["longitude"])
        if not (-90<=a<=90 and -180<=b<=180):raise ValueError("Invalid coordinate: "+str(x))
unique=set()
for x in records:
    k=(x["dataset"],x["record_id"])
    if k in unique:raise ValueError("Duplicate record ID: "+str(k))
    unique.add(k)
with (out/"integrated-sample-catalog.tsv").open("w",encoding="utf-8",newline="") as f:
    w=csv.DictWriter(f,fieldnames=list(records[0]),delimiter="\t",lineterminator="\n");w.writeheader();w.writerows(records)
depth_bands=Counter()
for x in records:
    if x["habitat"]!="water" or x["depth_reference"]!="open_ocean_sea_surface" or not x["depth_m"]: continue
    try: d=float(x["depth_m"])
    except ValueError: continue
    depth_bands["0–200m" if 0<=d<=200 else "200–1000m" if 200<d<=1000 else ">1000m" if d>1000 else "invalid"]+=1
summary={"numeric_open_water_depth_bands":dict(depth_bands),"record_count":len(records),"records_by_source":dict(Counter(x["dataset"] for x in records)),
         "records_by_habitat":dict(Counter(x["habitat"] for x in records)),
         "records_with_numeric_coordinates":sum(bool(x["latitude"]) for x in records),
         "scope_and_limitations":["Record units differ across studies and are NOT independent biological sample counts.",
            "Cao's nine Song water samples are represented once in Cao; Song 16 sediment samples represented separately.",
            "No comprehensive cross-project physical sample deduplication; catalog includes contexts outside Southern Ocean and host-associated samples.",
            "Ross depth is below ice base per paper; never put directly in open-water sunlight categories.",
            "Kerguelen reported latitude conflict prevents automatic mapping; missing not zero.",
            "Sabrina and Amundsen remain context-only until raw sample-to-FASTQ mapped.",
            "No FASTQ availability or quality is inferred from file locations."]}
(out/"catalog-summary.json").write_text(json.dumps(summary,indent=2)+"\n",encoding="utf8")
with (out/"SHA256SUMS.txt").open("w",encoding="utf8") as f:
    for p in sorted(out.iterdir()):
        if p.is_file() and p.name!="SHA256SUMS.txt": f.write(hashlib.sha256(p.read_bytes()).hexdigest()+"  "+p.name+"\n")
print(json.dumps(summary))
