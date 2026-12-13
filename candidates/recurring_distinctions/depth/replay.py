"""Check inputs and regenerate the recorded results in an empty directory."""
from pathlib import Path
import hashlib
import json
import subprocess
import sys
import tempfile


def require(ok,msg):
    if not ok:
        raise RuntimeError(msg)


def digest(path):
    return hashlib.sha256(path.read_bytes().replace(b'\r\n',b'\n')).hexdigest()


def run(ml=None):
    root=Path(__file__).resolve().parent
    manifest=root/'SHA256SUMS.txt'
    want={name:value for value,name in (line.split() for line in manifest.read_text().splitlines())}
    names={f.name for f in root.iterdir() if f.is_file() and f!=manifest}
    require(set(want)==names,'file inventory')
    for name in sorted(want):
        require(digest(root/name)==want[name], 'digest '+name)
    print('PASS',len(want),'LF-normalized digests',flush=True)
    jobs=['census','graphs','audit']
    if ml:
        jobs.append('check_lean')
    with tempfile.TemporaryDirectory() as tmp:
        work=Path(tmp)
        for item in ('Basis.md','Depth.lean'):
            (work/item).write_bytes((root/item).read_bytes())
        for job in jobs:
            cmd=[sys.executable,'-X','utf8','-IBO',str(root/(job+'.py'))]
            if job=='check_lean':
                cmd.append(str(Path(ml).resolve()))
            subprocess.run(cmd,cwd=work,check=True)
            got=json.loads((work/(job+'.json')).read_bytes())
            expected=json.loads((root/(job+'.json')).read_bytes())
            if job=='check_lean':
                # Version checked by the compiler driver. Ignore the platform in the banner.
                got.pop('lean')
                expected.pop('lean')
            require(got==expected, job+' replay mismatch')
            print('PASS',job,'reproduced',flush=True)
    if ml is None:
        print('Lean rebuild omitted. Supply a Mathlib checkout argument to include it.')


if __name__=='__main__':
    run(*sys.argv[1:])
