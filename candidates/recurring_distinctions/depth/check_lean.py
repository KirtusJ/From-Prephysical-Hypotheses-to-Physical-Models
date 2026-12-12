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
    src = Path(__file__).with_name('Depth.lean').read_bytes().replace(b'\r\n', b'\n')
    expected = set('pairings distinct reachA reachB marks addressesA addressesB moreRows gate_action scatter_action even_scatter gate_sign odd_mismatches no_balance hit_eq no_dictionary append_one extend_path partial_read reconstruct'.split())
    check(set(re.findall(r'^theorem (\w+)', src.decode(), re.M)) == expected, 'inventory')
    with tempfile.TemporaryDirectory() as td:
        f = Path(td)/'Depth.lean'
        f.write_bytes(src)
        def lean(arg):
            p = subprocess.run(['lake','env','lean',arg], cwd=ml, env=dict(os.environ, LEAN_PATH=td),
                               encoding='utf8', stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
            check(p.returncode == 0 and 'warning:' not in p.stdout, p.stdout[:6500])
            return p.stdout.strip()
        ver = lean('--version')
        check('4.19.0' in ver, 'Lean version')
        report = lean(str(f))
        print(report)
        rows = re.findall(r"'Depth\.(\w+)' depends on axioms: \[([^\]]*)\]", report)
        rows += [(n, "") for n in re.findall(r"'Depth\.(\w+)' does not depend on any axioms", report)]
        check({k for k, _ in rows} == expected and len(rows) == len(expected), 'missing audit')
        ax = {k:(v.split(', ') if v else []) for k,v in rows}
        check(all(set(v) <= {'propext','Classical.choice','Quot.sound'} for v in ax.values()), 'axioms')
        record = dict(mathlib=rev, lean=ver, sha256=hashlib.sha256(src).hexdigest(), axioms=ax)
        Path('check_lean.json').write_text(json.dumps(record, indent=2)+'\n')
        print('PASS', len(rows), 'Lean declarations')


if __name__ == '__main__':
    run(sys.argv[1])
