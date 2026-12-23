"""Verify that seven specified mismatches with the published cases are detected."""
from pathlib import Path
from tempfile import TemporaryDirectory
from subprocess import run
import sys

HERE = Path(__file__).resolve().parent
CASES = [
    ("witness", "Q(-840, 1679)", "Q(-839, 1679)", 2, "exact factorization"),
    ("witness", "GAMMA = 3", "GAMMA = 1", 1, "positive K"),
    ("witness", "SIZE = 2400", "SIZE = 2300", 1, "admissible and strictly ordered states"),
    ("controls", "p, d = 2**24, 2**20", "p, d = 2**24, 2**19", 1, "J2 published value"),
    ("controls", "P, Q1, R = -15, 10, 24", "P, Q1, R = -15, -10, 24", 1, "J3 translated product"),
    ("master", "(a+a.T-tr(a)*mp.eye(3))/4", "(a+a.T-tr(a)*mp.eye(3))/2", 1,
     "factorized prediction versus master equation"),
    ("margins", "L = 2**18", "L = 1", 1, "4K congruence leading minor 3"),
]


def trial(name, old, new, count, why):
    with TemporaryDirectory() as d:
        path = Path(d)/(name+".py")
        if name != "witness":
            (Path(d)/"witness.py").write_bytes((HERE/"witness.py").read_bytes())
        text = (HERE/path.name).read_text(encoding="utf8")
        if text.count(old) != count:
            raise ValueError("mutation pattern changed in "+name)
        path.write_text(text.replace(old, new), encoding="utf8")
        proc = run([sys.executable, "-IB", "-O", str(path)], capture_output=True,
                   timeout=60, cwd=d)
        exc = "ArithmeticError" if name == "margins" else "ValueError"
        if proc.returncode != 1 or not proc.stderr.decode("utf8").strip().endswith(exc+": "+why):
            raise ValueError("missing or unexpected failure in "+name+" for "+old)
        print("Rejected", name, old, "->", new, "for", why)


if __name__ == "__main__":
    for row in CASES:
        trial(*row)
    print("PASS", len(CASES), "targeted rejections")
