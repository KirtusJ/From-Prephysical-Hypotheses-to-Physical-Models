"""Run with an extracted packet and a second directory of fresh results."""
import sys,hashlib,json
from pathlib import Path as P
from countercheck import difference,check
def audit(d,b):
    manifest={name:digest for digest,name in (line.split('  ',1) for line in (d/'SHA256SUMS.txt').read_text().splitlines())}
    names={f.relative_to(d).as_posix() for f in d.rglob('*') if f.is_file()}
    check(set(manifest)|{'SHA256SUMS.txt'}==names and len(manifest)==31)
    check(not any(name.endswith('.pyc') or '__pycache__' in name for name in names))
    for name,val in manifest.items():check(hashlib.sha256((d/name).read_bytes()).hexdigest()==val)
    out={'papers':{k:v for k,v in manifest.items() if k.endswith('pdf') and '/' not in k},'fresh':{}}
    for f in sorted((d/'results').glob('*.json')):
        a=json.loads(f.read_bytes());c=json.loads((b/f.name).read_bytes())
        diff=difference(a,c)
        out['fresh'][f.name]=dict(count=len(diff),max_scaled=max(diff))
    check(len(out['fresh'])==9)
    print(out)
    P('revision.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':audit(*map(P,sys.argv[1:]))
