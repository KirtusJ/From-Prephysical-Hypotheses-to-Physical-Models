"""U74. Independent adverse controls on the two host-only algebra checks."""
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory
import sys

ROOT = Path(__file__).resolve().parents[1] / "reviews"

# The expected failure must be the designated mathematical assertion.
# Labels refer to the source at this checkpoint.
TESTS = {
    "U75": [
        ("mass2=25*eps*eps/k", "mass2=25*eps*eps/g0", "static contact"),
        ("kappa=K[g]/K", "kappa=K[g]*2/K", "Breit magnetic"),
        ("u=1-h", "u=h-1", "hypercharge inverse"),
        ("Q(-5,6),Q(y,2)", "Q(-5,6),Q(-y,2)", "electric projections"),
        ("B[i]+2*C[i]", "B[i]+C[i]", "radial recovery"),
        ('dx=2*K["X"]', 'dx=K["X"]', "two-pole recovery"),
        ("k0+t,1,0,0,-Q(1,5)", "k0+t,1,0,0,Q(1,5)", "invisible change"),
    ],
    "U78": [
        ("C = sing + trip", "C = sing", "both exchanges"),
        ("2*Ah-Bs", "2*Ah+Bs", "component soft quartic"),
        ("3*m*m/(1+L)", "3*m*m", "full SUGRA bracket"),
        ("s = p = -z/(10*M)", "p = 0*z\n    s = -z/(10*M)", "full SUGRA bracket"),
        ("stop = T-H/2", "stop = T+H/2", "top log"),
        ("d8 = 8-", "d8 = 7-", "outer endpoint"),
        ("c1 = 3*y*(ly-1)", "c1 = 0*y*(ly-1)", "finite pair"),
    ],
}


def check(directory, name):
    original = (ROOT/name/"verify.py").read_text(encoding="utf8")
    path = directory/(name+".py")

    def test(src):
        path.write_text(src, encoding="utf8")
        return run([sys.executable, "-IBO", "-X", "utf8", str(path)],
                   cwd=directory, capture_output=True, encoding="utf8", timeout=300)

    clean=test(original)
    success="U75 PASS" if name=="U75" else "F finite signs:"
    if clean.returncode or success not in clean.stdout:
        raise RuntimeError((name, "clean", clean.stderr[-240:]))
    for a,b,reason in TESTS[name]:
        if original.count(a)!=1:
            raise RuntimeError((name,"source drift",a))
        result=test(original.replace(a,b))
        if not result.returncode or not result.stderr.strip().endswith("ArithmeticError: "+reason):
            raise RuntimeError((name,a,reason,result.stderr[-240:]))
    print("PASS",name,len(TESTS[name]),"specific rejections",flush=True)


if __name__=="__main__":
    with TemporaryDirectory() as directory:
        for case in TESTS:
            check(Path(directory),case)
