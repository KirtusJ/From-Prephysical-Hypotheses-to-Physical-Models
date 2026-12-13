"""Replay the signed B5 bytes, two Delft experiments and four finite model checks."""

import argparse
import csv
import hashlib
from fractions import Fraction
from io import TextIOWrapper
import json
import math
from pathlib import Path
import subprocess
from zipfile import ZipFile

if not __debug__:
    raise SystemExit("Run without -O or -OO.")

import pymupdf
import sympy


STAGING = "02c0829298a9a4379e28081641fe96deb82ac878"
PAPER = "Director_Z/papers/write_only_records/"
PDF = "When_does_a_finite_record_reproduce_classical_counting_in_a_quantum_walk.pdf"
FILES = {
    PDF: "975e912ea6989b44603ab70dc84193aa2cf8c5807aa790f3bed0b5710893232e",
    "submission/SI.pdf": "704df632e897e126e9bfe388ddb05936f6344ddad60df65b436787571babd209",
    "submission/checks.zip": "ca9359b4edc9a08f023e75bbc9bc7cee0124bc43dc0b6ebf954e9629d2a99f7d",
    "figure_alt_text.txt": "bbe79c126a805c902c34217944fa0cd7e3c4ff6ba3eb4f49dc6d35b222c78daf",
}
RUN_MD5 = ["342f29f8288c46575818acd2acebd535", "de565fc8e550cdd6684b4182d4235d1f"]
RUN_SHA256 = [
    "c28eb0f075759aef620a0b2e00a70fd675ce712bc8214d11c103f5a3d29492c0",
    "876967e1cbe402b775d25392b773386325499b2343b18bf401d1825f2008a176",
]
# Keys are the herald labels; each list follows the setting order 00, 01, 10, 11.
EXPECTED = [
    {"minus": ([53, 79, 62, 51], [46, 63, 46, 41])},
    {"minus": ([52, 54, 59, 63], [42, 48, 42, 47]),
     "plus": ([17, 15, 19, 21], [14, 12, 17, 15])},
]


def equal(observed, expected, label):
    if observed != expected:
        raise ValueError(f"{label}: expected {expected!r}, observed {observed!r}")


def archive(repo):
    def blob(path):
        return subprocess.check_output(["git", "-C", str(repo), "show", f"{STAGING}:{path}"])

    result = {}
    for path, expected in FILES.items():
        content = blob(PAPER + path)
        digest = hashlib.sha256(content).hexdigest()
        equal(digest, expected, path)
        result[path] = {"sha256": digest}
        if path.endswith(".pdf"):
            pages = 14 if path == PDF else 4
            with pymupdf.open(stream=content, filetype="pdf") as doc:
                equal(len(doc), pages, path + " page count")
                for page in doc:
                    equal(tuple(page.rect), (0, 0, 612, 792), path + " page dimensions in points")
            result[path]["pages"] = pages
    gate_map = json.loads(blob("edition/PROGRAM/registers/ONTOLOGY_GATE_MAP.json"))
    states = {g["id"]: g["state"] for g in gate_map["gates"]}
    equal(set(states), {f"P{i}" for i in range(13)}, "physical gate IDs")
    equal(all(s.startswith("OPEN") for s in states.values()), True, "gate status")
    result["gate_states"] = states
    return result


def score_table(rows, run, channel_starts, totals, wins):
    width = 52450 if run == 1 else 50000
    for row in rows:
        _, _, t1, ch1, t2, ch2, a, b, _, _, ra, rb, exa, exb, inva, invb = map(int, row[1:])
        same_channel = ch1 == ch2
        if (run == 1 and same_channel) or exa or exb or 0 < inva <= 250 or 0 < invb <= 250:
            continue
        # Second-run same-detector heralds had shorter second windows to limit afterpulsing.
        second_width = (4000, 2500)[ch2] if same_channel else width
        if not 0 <= t1 - channel_starts[ch1] < width:
            continue
        if not 0 <= t2 - channel_starts[ch2] - 250000 < second_width:
            continue
        disparity = (10620 < ra <= 14320) != (10620 < rb <= 14320)
        label = "plus" if same_channel else "minus"
        position = 2*a + b
        totals[label][position] += 1
        wins[label][position] += disparity == (a & (b ^ same_channel))


def bell_data(path, run):
    data = path.read_bytes()
    idx = run - 1
    equal(hashlib.md5(data).hexdigest(), RUN_MD5[idx], "4TU MD5")
    equal(hashlib.sha256(data).hexdigest(), RUN_SHA256[idx], "archive SHA-256")
    totals = {k: [0]*4 for k in EXPECTED[idx]}
    wins = {k: [0]*4 for k in EXPECTED[idx]}
    members = (
        {"bell_open_data.txt": (5426350, 5425700)} if run == 1 else
        {"bell_open_data_2_old_detector.txt": (5426000, 5425100),
         "bell_open_data_2_new_detector.txt": (5425300, 5425100)}
    )
    with ZipFile(path) as zip_file:
        for member, starts in members.items():
            with zip_file.open(member) as source, TextIOWrapper(source, encoding="ascii") as text:
                score_table(csv.reader(text), run, starts, totals, wins)
    equal({k: (totals[k], wins[k]) for k in totals}, EXPECTED[idx], "per-setting totals and wins")
    n = sum(map(sum, totals.values()))
    k = sum(map(sum, wins.values()))
    equal((k,n), [(196,245),(237,300)][idx], "all herald classes")
    # Average cell correlations within each herald class, then weight by the class frequency.
    score = sum(Fraction(sum(totals[g]),n) * sum(
        2*Fraction(kg,ng)-1 for kg,ng in zip(wins[g],totals[g])
    ) for g in totals)
    tau = 2*5.4e-6
    local_win = .75 + 3*(tau + tau**2)
    tail = math.fsum(math.comb(n,i)*local_win**i*(1-local_win)**(n-i) for i in range(k,n+1))
    equal(round(float(score), 6), [2.422500, 2.346431][idx], "CHSH estimator")
    equal(round(tail, 6), [.039175, .060728][idx], "bounded-bias tail")
    return {"trials_by_setting":totals, "wins_by_setting":wins, "wins":k, "trials":n,
            "S":float(score), "complete_analysis_p":tail}


def analytic_models():
    x,y = sympy.symbols("x y", real=True)
    determinants = []
    for coupling in [sympy.Rational(1,4), sympy.Rational(1,2)]:
        potential = (x**2+y**2)/2 + coupling*x*y**2
        hessian = sympy.hessian(potential,(x,y))
        equal(hessian[0,0],1,"first Hessian minor")
        determinants.append(hessian.det())
    equal(determinants, [1+x/2-y**2/4, 1+x-y**2], "Hessian determinants")
    z = sympy.Symbol("z")
    transform = lambda v: 1/(v-sympy.I)
    equal(sympy.simplify(transform(transform(transform(z)))-z),0,"rational identity T^3")
    fixed = {(sympy.I+s*sympy.sqrt(3))/2 for s in [-1,1]}
    equal(set(sympy.solve(transform(z)-z,z)),fixed,"fixed points")
    eps = Fraction(1,10**6)
    def chi(p,t):
        return 4*p*(1-p)*t/(p*t+1-p)**2
    expected = Fraction(239999280000480000000,16000072000008999838000081)
    for t in [Fraction(1,4),Fraction(4)]:
        equal(abs(chi(eps,t)-chi(1-eps,t)),expected,"susceptibility gap")
    D = 1 / (Fraction(1,4)+Fraction(1,16))
    fields = [D/s for s in [2,8]]
    energy = sum(f*f*s/4 for f,s in zip(fields,[2,8]))
    field_error = sum((f-1)**2/2 for f in fields)
    equal((D, energy, Fraction(2+8,2), field_error),
          (Fraction(16,5), Fraction(8,5), 5, Fraction(9,25)),"two-phase slab")
    # Integrate at each interface, where the extrema of the piecewise-linear potential occur.
    for n in range(1,10):
        for j in range(37):
            phase = Fraction(j,37)
            edges = {(Fraction(k,2)-phase)/n for k in range(2*n+3)}
            edges = sorted({Fraction(0),Fraction(1)} | {v for v in edges if 0<v<1})
            current = maximum = 0
            for left,right in zip(edges,edges[1:]):
                second = (n*(left+right)/2+phase)%1 >= Fraction(1,2)
                current += (right-left)*(1-fields[second])
                maximum = max(maximum,abs(current))
            r = min(phase,1-phase)
            equal((current, maximum), (0,Fraction(3,5*n)*max(r,Fraction(1,2)-r)), "shifted slab")
    return {"susceptibility_supremum": str(expected),
            "Hessian_determinants": [str(v) for v in determinants],
            "laminate_exact_phase_checks": 9*37, "LC_T_cubed": "identity as rational map"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("run1", type=Path, help="2015 Delft data.zip")
    parser.add_argument("run2", type=Path, help="2016 Delft data.zip")
    parser.add_argument("--repo", type=Path, help="Git checkout containing the pinned #321 commit")
    args = parser.parse_args()
    repo = args.repo or Path(subprocess.check_output(
        ["git", "-C", str(Path(__file__).resolve().parent), "rev-parse", "--show-toplevel"],
        text=True).strip())
    print(json.dumps({"B5":archive(repo), "models":analytic_models(),
                      "Delft_2015":bell_data(args.run1, 1),
                      "Delft_2016":bell_data(args.run2, 2)}, indent=2))


if __name__ == "__main__":
    main()
