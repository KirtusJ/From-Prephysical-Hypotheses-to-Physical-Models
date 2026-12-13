"""Optional replay of the exact parent release. Usage: baseline.py archive.zip mathlib"""
from pathlib import Path
from hashlib import sha256
from zipfile import ZipFile
import subprocess, json, sys, tempfile


def check(ok, msg):
    if not ok:
        raise RuntimeError(msg)


def main(archive, ml):
    digest = sha256(Path(archive).read_bytes()).hexdigest()
    check(digest == '76ef8eb51b0b2188ffe8f17f6f46a7af3fdd7b8a6a8bf32966821a37ba327a98', 'archive pin')
    with ZipFile(archive) as z, tempfile.TemporaryDirectory() as td:
        check(z.testzip() is None, 'CRC')
        m = 'SHA256SUMS.txt'
        entries = {k: v for v,k in (line.split() for line in z.read(m).decode().splitlines())}
        check(len(entries)==12 and sorted(z.namelist())==sorted([m,*entries]), 'inventory')
        for k,h in entries.items():
            check(sha256(z.read(k)).hexdigest()==h and Path(k).name==k, k)
        print('PASS archive, CRC and 12 digests', flush=True)
        z.extractall(td)
        for script, result, args in [('verify','checks',[]),('controls','controls',[]),
                                     ('check_lean','check_lean',[str(Path(ml).resolve())])]:
            target = Path(td)/(result+'.json')
            target.unlink()
            subprocess.run([sys.executable, '-X', 'utf8', '-IBO', script+'.py', *args],
                           cwd=td,check=True)
            check(json.loads(target.read_bytes())==json.loads(z.read(target.name)), result)
            print('Reproduced', result, flush=True)


if __name__ == '__main__':
    main(*sys.argv[1:])
