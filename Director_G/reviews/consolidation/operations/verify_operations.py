"""Verify installed method and this guest receipt using standard Python plus NumPy."""
from pathlib import Path
import csv, hashlib, json, re, runpy, subprocess, sys
here=Path(__file__).resolve().parent
pkg=Path(sys.argv[1]).resolve()
method=pkg/"skills/acr-review/references/method"
def digest(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def read(path):return json.loads(path.read_bytes())
manifest=read(method/"MANIFEST.json")
for row in manifest["files"]:
    f=method/row["path"]
    assert f.stat().st_size==row["bytes"] and digest(f)==row["sha256"]
catalog=method/"REFERENCE/Module_Catalog.csv"
assert digest(catalog)=="ddf49a8ac821259aadabf189e1748872910b7ee2d46669dcf7976e8807e9d632"
selected={"acr.core":"5","acr.science":"6","acr.mathematics":"6","acr.statistics":"2","acr.cryptography":"4","acr.quality_assurance":"3"}
mod=[]
for row in csv.DictReader(catalog.read_text(encoding="utf-8-sig").splitlines()):
    cid=row["component_id"]; spec=method/row["specification_path"]
    assert digest(spec)==row["specification_sha256"]
    if cid in selected:
        lines=subprocess.check_output([sys.executable,"-I",str(pkg/"skills/acr-os/scripts/released_clause.py"),cid,selected[cid]], encoding="utf-8").splitlines()
        assert digest(spec) in lines[0]
        mod.append(dict(component=cid,version=row["component_version"],specification=row["specification_path"],sha256=digest(spec),lookup=lines[1],heading=lines[3]))
log=Path(sys.argv[2]) if len(sys.argv)>2 else here/"guest_readouts.txt"
serial=log.read_text(encoding="utf-8",errors="replace")
track=here.parents[1]/"neon_s3/frame_filter"
table={f"{i},{j}":int(p) for i,j,p in re.findall(r"PPM (\d+) (\d+) (\d+)",serial)}
expected=runpy.run_path(str(track/"reference.py"))["replay"]()
assert set(table)==set(expected) and len(table)==98
err=max(abs(expected[k]-table[k]) for k in table)
assert err<=1 and "Research ended DONE: exit 0" in serial
kernel=re.search(r"SHA-256: ([a-f0-9]{64}) \(measured; equal",serial)[1]
elf=re.search(r"starting Research \(\d+ bytes, SHA-256 ([a-f0-9]{64})",serial)[1]
baseline=read(track/"verification.json")
assert kernel==baseline["kernel"] and elf==baseline["elf"] and table==baseline["guest_ppm"]
report=dict(method_package="pcp-acr-os-enterprise/1.0.18",manifest_sha256=digest(method/"MANIFEST.json"),listed_payloads_verified=len(manifest["files"]),catalog_sha256=digest(catalog),catalog_component_count=7,inspected=mod,guest=dict(kernel=kernel,elf=elf,input_sha256=digest(log),frame="1920x1080" if "display: Bochs, 1920x1080" in serial else None,source_sha256=digest(track/"guest.c"),reference_sha256=digest(track/"reference.py"),matched_points=len(table),max_error_ppm=err))
print(json.dumps(report,indent=2))
