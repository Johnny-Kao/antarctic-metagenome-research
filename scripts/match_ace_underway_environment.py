#!/usr/bin/env python3
"""Metadata-only, candidate joins between ACE underway DNA and ship sensors.

All original date/time, difference and source QC fields are retained.
A nearby sensor record is not an observation of the exact DNA aliquot.
"""
import csv, datetime, hashlib, json, math
from collections import Counter, defaultdict
from pathlib import Path

root = Path("work")
output = root / "results"
output.mkdir(exist_ok=True, parents=True)

def rows(path, delimiter=","):
    with open(path, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f, delimiter=delimiter))

def timestamp(value):
    # ENA records in this scoped set carry the unusual suffix Z+00.
    value = value.strip()
    if value.endswith("Z+00"):
        value = value[:-4] + "+00:00"
    dt = datetime.datetime.fromisoformat(value.replace("Z", "+00:00"))
    if dt.tzinfo is None:
        raise ValueError("Timestamp lacks a timezone: " + value)
    return dt.astimezone(datetime.timezone.utc)

def distance(lat1, lon1, lat2, lon2):
    try:
        a,b,c,d = map(float,(lat1,lon1,lat2,lon2))
        if not (-90 <= a <= 90 and -90 <= c <= 90 and -180 <= b <= 180 and -180 <= d <= 180):
            return None
        p1,p2=map(math.radians,(a,c)); dp=p2-p1; dl=math.radians(d-b)
        z=math.sin(dp/2)**2 + math.cos(p1)*math.cos(p2)*math.sin(dl/2)**2
        return round(12742*math.asin(min(1,math.sqrt(z))),3)
    except (ValueError,TypeError):
        return None

dna=rows("data/manifests/ace-11-environment-unmatched-ena-20261220.tsv","\t")
if len(dna)!=11 or any(x["device"]!="underway seawater flow-through system" for x in dna):
    raise ValueError("Unexpected DNA sample scope")
sensors=rows(root/"ace_ferrybox_data_1min.csv")
salinity=rows(root/"ace_18_data_salinity_uw_20200820.csv")
sensor_data=[]
for x in sensors:
    try: sensor_data.append((timestamp(x["datetime [YYYY-MM-DDTHH:MM:SS+00:00]"]),x))
    except (ValueError,KeyError): continue
sensor_data.sort(key=lambda z:z[0])
sal_by_event=defaultdict(list)
for x in salinity: sal_by_event[x["ACEID_EVENT [-]"].strip()].append(x)
from bisect import bisect_left
times=[z[0] for z in sensor_data]
result=[]
for x in dna:
    target=timestamp(x["date"]); pos=bisect_left(times,target)
    options=[sensor_data[i] for i in (pos-1,pos) if 0<=i<len(times)]
    st,sensor=min(options,key=lambda q:abs((q[0]-target).total_seconds()))
    delta=round((st-target).total_seconds()/60,3)
    event=x["ace_seq_name"].split("_")[1]
    hits=sal_by_event.get(event,[])
    # Preserve all exact-event observations, including QC flags; do not select by rank.
    for sal in (hits or [{}]):
        sal_time=sal.get("DATETIME [YYYY-MM-DDThh:mm:ss+00:00]","")
        sal_delta=round((timestamp(sal_time)-target).total_seconds()/60,3) if sal_time else ""
        d=distance(x["latitude"],x["longitude"],sensor.get("latitude [degree_north]",""),sensor.get("longitude [degree_east]",""))
        result.append({
            "biosample":x["biosample"], "run":x["run"], "dna_event":event,
            "dna_time_reported":x["date"], "dna_lat":x["latitude"], "dna_lon":x["longitude"],
            "sensor_time":st.isoformat(), "sensor_minus_dna_min":delta, "sensor_distance_km":d,
            "sensor_candidate_within_15min":str(abs(delta)<=15).lower(),
            "sensor_temperature_c":sensor.get("sea_water_temperature [degree_celsius]",""),
            "sensor_salinity":sensor.get("sea_water_practical_salinity [-]",""),
            "sensor_chlorophyll":sensor.get("concentration_of_chlorophyll_a_in_sea_water [ug L-1]",""),
            "salinity_event":sal.get("ACEID_EVENT [-]","").strip(),
            "salinity_time":sal_time, "salinity_minus_dna_min":sal_delta,
            "salinity_lat":sal.get("LATITUDE [DEG_N]",""),"salinity_lon":sal.get("LONGITUDE [DEG_E]",""),
            "salinity_value":sal.get("SALNTY [PSS-78]",""),
            "salinity_flag":sal.get("SALNTY_FLAG_W [-]",""),
            "salinity_uncertainty":sal.get("SALNTYERR [PSS-78]",""),
            "limitation":"Candidates based on recorded time / event only; collection timing, uncertainty, spatial offsets and shared plumbing require review"
        })
with (output/"ace-underway-environment-candidates.tsv").open("w",encoding="utf8",newline="") as f:
    w=csv.DictWriter(f,fieldnames=list(result[0]),delimiter="\t",lineterminator="\n")
    w.writeheader();w.writerows(result)
summary={"dna_samples":len(dna),"output_rows":len(result),
         "dna_with_sensor_candidate_15min":len({x["biosample"] for x in result if x["sensor_candidate_within_15min"]=="true"}),
         "dna_with_matching_salinity_event":len({x["biosample"] for x in result if x["salinity_event"]}),
         "salinity_qc_flag_counts":dict(Counter(x["salinity_flag"] for x in result if x["salinity_flag"])),
         "limits":["15 minutes is a candidate matching window, not validation or a proven water travel-time correction",
                   "underway data are 15-minute running means; instrument/sampling uncertainty and missing data apply",
                   "event-label match does not establish same sampled aliquot",
                   "salinity QC flags are preserved; no automatic substitution",
                   "no biological or sequence analysis performed"]}
(output/"summary.json").write_text(json.dumps(summary,indent=2)+"\n",encoding="utf8")
with (output/"SHA256SUMS.txt").open("w",encoding="utf8") as f:
    for p in sorted(output.iterdir()):
        if p.is_file() and p.name!="SHA256SUMS.txt":f.write(hashlib.sha256(p.read_bytes()).hexdigest()+"  "+p.name+"\n")
print(json.dumps(summary))
