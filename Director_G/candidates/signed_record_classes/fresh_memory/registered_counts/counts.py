"""Restore physical circuits from the pinned Giarmatzi et al. Pauli count files."""
from argparse import ArgumentParser
from collections import defaultdict
from hashlib import sha256
from itertools import combinations
import json
from fractions import Fraction as F
from math import exp, isqrt, log, sqrt
from pathlib import Path
from urllib.request import urlopen

ROOT = "https://raw.githubusercontent.com/Christina-Giar/NMN-tomo/154235f8bbf5e70eb71c325370a67b1894490452/"
UQ = "NMN_lab_rslts.json"
IBM = "NMN_tomog_rerun.json"
HASHES = {UQ: "b52afa57cced174839059e6438e17dc49ead33ae6687c44f58f6f2c664dcdc43",
          IBM: "450db9360fbd162fd12e5be13655e45e1d19f29049f96c9fdb2ab6616b00c657"}
BITS = ("00","01","10","11")
BREAD = ((964,86),(36,914))
CREAD = ((945,88),(55,912))
REGISTERED = 9216
NOMINAL = 16384


def directory():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--data-dir", type=Path, help="Read the pinned files from this directory")
    return parser.parse_args().data_dir


def load(name, folder):
    if folder is None:
        with urlopen(ROOT+name,timeout=45) as response:
            data = response.read()
    else:
        data = (folder / name).read_bytes()
    if sha256(data).hexdigest() != HASHES[name]:
        raise ValueError(f"Unexpected digest for {name}")
    return json.loads(data)


def opposite(s):
    return s[0] + {"p":"m","m":"p"}[s[1]]


def physical_rows(assigned):
    rows = {}
    for label, counts in assigned.items():
        a,b,r,c = label.split(",")
        other = assigned[",".join((a,b,opposite(r),c))]
        rows[a,b,r,c] = (counts["00"],counts["01"],other["10"],other["11"])
    assert len(rows) == 324
    assert sum(map(sum, rows.values())) == sum(sum(v.values()) for v in assigned.values())
    for (a,b,r,c), values in rows.items():
        original = assigned[",".join((a,b,r,c))]
        assert values[:2]+rows[a,b,opposite(r),c][2:] == tuple(original[o] for o in BITS)
    return rows


def inspect(rows, size):
    from scipy.stats import chi2_contingency, fisher_exact
    from math import comb
    assert {sum(y) for y in rows.values()} == {size}
    groups = defaultdict(list)
    for label, count in rows.items():
        groups[label[:3]].append((sum(count[:2]),label))
    pairs = sum(comb(len(group),2) for group in groups.values())
    assert (len(groups),pairs) == (108,324)
    violations = 0
    worst_p = 1.
    largest = (0,(),())
    for group in groups.values():
        cells = [[b,size-b] for b,_ in group]
        if chi2_contingency(cells,correction=False).pvalue < .05/len(groups):
            violations += 1
        for (p,k),(q,l) in combinations(sorted(group),2):
            prob = fisher_exact([[p,size-p],[q,size-q]]).pvalue
            worst_p = min(worst_p,prob)
            largest = max(largest,(q-p,k,l))
    return violations, min(1.,pairs*worst_p), largest


def ideal_controls(assigned, rows):
    # A common positive ideal process induces a positive operator on B_in
    # after fixing A=X-, B_out=Z+ and the C=Z- effect. Its expectation in
    # the Bloch direction (2,2,1)/3 must be nonnegative.
    counts, weights = [], []
    for axis,coeff in zip("xyz",(2,2,1)):
        row = assigned[f"xm,{axis},zp,z"]
        counts.extend((row["01"],row["11"]))
        weights.extend((1+coeff,1-coeff))
    assert counts == [100,1474,164,1545,260,952]
    def ceil_root(n):
        return isqrt(n-1)+1
    # Two one-sided bounds for all 1296 cells, with total failure <=2592 exp(-11).
    upper = [c+11+ceil_root(121+22*c) for c in counts]
    lower = [max(0,c-ceil_root(22*c)) for c in counts]
    estimate = F(sum(w*c for w,c in zip(weights,counts)),6*REGISTERED)
    limit = F(sum(w*(hi if w>=0 else lo) for w,hi,lo in zip(weights,upper,lower)),6*REGISTERED)
    assert limit < 0 and 2592*exp(-11)<.05
    print("Ideal five-cell positivity test, estimate and simultaneous upper bound:",estimate,limit)
    # Independently, fixed final reporting gives a C-minus floor even after
    # conditioning on reported B-plus (assuming readout conditional independence).
    from scipy.stats import binom
    c00,c01,_,_ = rows["zp","z","zp","z"]
    tail = binom.cdf(c01,c00+c01,.055)
    print("Final-report floor: observed",F(c01,c00+c01),"vs",F(55,1000),
          "adjusted one-sided p bound",1296*tail)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    folder = directory()
    assigned = load(UQ,folder)["97,97"]
    rows = physical_rows(assigned)
    bplus = [sum(rows["xp","y","yp",axis][:2]) for axis in "xyz"]
    assert bplus == [6879,5808,5508]
    print("UQ first plus, final X/Y/Z:",bplus,"out of",REGISTERED)
    print("Final-axis controls (Bonferroni chi-square failures, adjusted Fisher minimum, widest pair):")
    print("UQ",inspect(rows,REGISTERED))
    ideal_controls(assigned,rows)
    radius = sqrt(log(2*324/.05)/(2*REGISTERED))
    print("Simultaneous 95% per-setting radius",radius,"minimum common-rate error",
          (max(bplus)-min(bplus))/(2*REGISTERED)-radius)
    for timing, run in load(IBM,folder).items():
        print("IBM",timing,inspect(physical_rows(run),8000)[:2])
