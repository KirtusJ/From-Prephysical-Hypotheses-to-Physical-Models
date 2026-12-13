"""Check the exact statement inventory in a fresh build with pinned Mathlib."""
from pathlib import Path
import subprocess, re, tempfile, json, sys, os, hashlib


def check(ok, message):
    if not ok:
        raise RuntimeError(message)


def run(ml):
    ml = Path(ml).resolve()
    rev = subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=ml, text=True).strip()
    check(rev == 'c44e0c8ee63ca166450922a373c7409c5d26b00b', 'mathlib pin')
    src = Path(__file__).with_name('Writing.lean').read_bytes().replace(b'\r\n', b'\n')
    expected = set('votes observerNumbers root_budget majority repeated block decay regional cell gap project ceiling tight parity invisible factor three'.split())
    check(set(re.findall(r'^theorem (\w+)', src.decode(), re.M)) == expected, 'inventory')
    with tempfile.TemporaryDirectory() as td:
        f = Path(td)/'Writing.lean'
        f.write_bytes(src)
        def lean(arg):
            p = subprocess.run(['lake','env','lean',arg], cwd=ml, env=dict(os.environ, LEAN_PATH=td),
                               encoding='utf8', stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
            check(p.returncode == 0 and 'warning:' not in p.stdout, p.stdout[:4000])
            return p.stdout.strip()
        ver = lean('--version')
        check('4.19.0' in ver, 'Lean version')
        rows = re.findall(r"'Writing\.(\w+)' depends on axioms: \[([^\]]*)\]", lean(str(f)))
        check({k for k, _ in rows} == expected and len(rows) == len(expected), 'missing audit')
        ax = {k:v.split(', ') for k,v in rows}
        check(all(set(v) <= {'propext','Classical.choice','Quot.sound'} for v in ax.values()), 'axioms')
        record = dict(mathlib=rev, lean=ver, sha256=hashlib.sha256(src).hexdigest(), axioms=ax)
        Path('check_writing.json').write_text(json.dumps(record, indent=2)+'\n')
        print('PASS', len(rows), 'Lean declarations')


if __name__ == '__main__':
    run(sys.argv[1])
