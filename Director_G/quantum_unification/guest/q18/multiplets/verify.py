"""Q18.C. Offline exact replay with Python 3.10+ from any directory."""
from collections import Counter
from hashlib import sha256
from itertools import combinations_with_replacement, product
from math import comb, prod
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent
NAME = "Q18C_Multiplets"
PINS = {
    "loader": "835c0c6ad6a1d65286ca1ec90ff4035637ae539d3cde1eace2b391c3b6e31d4b",
    "disk": "3bb422053c4a5265e5bfdc8e191d8080234c77220bbfa1936af13b2ee599cf65",
    "kernel": "52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550",
    "elf": "28e593b22a1548cfe1c7aae98dc821d11c2bbce75b5756e932deddf4ea7b42a6",
}


def need(ok, msg):
    if not ok:
        raise ValueError(msg)


def indicator(p, q):
    # Frobenius-Schur average on the group of signed even basis monomials.
    # Each square is a scalar. The two overall signs give identical squares.
    total = sum(comb(p, a)*comb(q, b)*(-1)**((a+b)//2+b)
                for a in range(p+1) for b in range(q+1) if (a+b)%2 == 0)
    need(abs(total) == 128, ("indicator", p, q))
    return total//128


def signatures():
    for successor, reverse in product((0, 1), repeat=2):
        tangent = [-1, 1, 1, 1]
        signs = [(-1)**reverse*s for s in tangent + [(-1)**successor]*10]
        p, q = signs.count(1), signs.count(-1)
        fs = indicator(p, q)
        need(fs == (-1, 1)[successor], "candidate type")
        m = sum(s != (-1)**i for i, s in enumerate(signs))
        # J exchanges the two 32-complex-dimensional summands on S+.
        plus = 64*(1+fs)
        minus = 64*(1-fs)
        yield (1, successor, reverse, p, q, m, plus, minus,
               128*comb(15, 2), 128*14, 32, 32, 128)


# Independent input: color triality, weak dimension, 6Y, conventional name.
FAMILY = ((1, 2, 1, "Q"), (-1, 1, -4, "u^c"), (-1, 1, 2, "d^c"),
          (0, 2, -3, "L"), (0, 1, 6, "e^c"), (0, 1, 0, "nu^c"))


def charges():
    # Cartan weights with an even number of occupied slots have product -1.
    weights = [w for w in product((-1, 1), repeat=5) if prod(w) == -1]
    actual, target = Counter(), Counter()
    mixed, cubic, color, ccy, wwy, doublets = [0]*6
    for rep, weak, y, name in FAMILY:
        d = 3 if rep else 1
        mixed += d*weak*y
        cubic += d*weak*y**3
        color += rep*weak
        ccy += abs(rep)*weak*y
        wwy += (weak-1)*d*y
        doublets += (weak-1)*d
        for t in ((0,) if weak == 1 else (-1, 1)):
            need((y+3*t)%2 == 0, ("electric charge", name))
            target[rep, t, y, (y+3*t)//2] += d
    need((mixed, cubic, color, ccy, wwy, doublets) == (0, 0, 0, 0, 0, 4), "family")
    need(sum(d for d in target.values()) == 16, "size")
    # Central element with phases exp(2pi i a/3), (-1)^b, exp(2pi i c/6).
    kernel = {(a, b, c) for a, b, c in product(range(3), range(2), range(6))
              if all((2*a*r + 3*b*(w-1) + c*y)%6 == 0 for r,w,y,_ in FAMILY)}
    need(kernel == {(c%3, c%2, c) for c in range(6)}, "SM central kernel")
    need(not any(all((2*a*r + 3*b*(w-1) + c*y)%6 == 3 for r,w,y,_ in FAMILY)
                 for a,b,c in product(range(3), range(2), range(6))), "spin center")

    def index(w):
        return sum(1 << j for j,x in enumerate(w) if x > 0)

    for w in sorted(weights, key=index):
        y = sum(s*u for s,u in zip(w, (-2,-2,-2,3,3)))//2
        t = (w[3]-w[4])//2
        triality = {0:0, 1:1, 2:-1, 3:0}[w[:3].count(1)]
        actual[triality, t, y, (y+3*t)//2] += 1
        yield (2, index(w), triality, t, y, (y+3*t)//2, w[0])
    need(actual == target, ("branch", actual-target, target-actual))
    yield (3, mixed, cubic, color, ccy, wwy, doublets, 8, 8)

    for i in range(5):
        need(sum(w[i] for w in weights) == 0, "linear")
        yield (4, i, 0)
        for j,k in combinations_with_replacement(range(i, 5), 2):
            need(sum(w[i]*w[j]*w[k] for w in weights) == 0, "cubic")
            yield (5, i, j, k, 0)
    # D5 adjoint weights: roots +/- e_i +/- e_j at i<j plus five zeros.
    root = Counter([0]*5)
    for i in range(5):
        for j in range(i+1, 5):
            for a,b in product((-1,1), repeat=2):
                root[a*(i == 0) + b*(j == 0)] += 1
    yield (6, 1, 8, 1, root[-1], root[0], root[1])


def read_guest():
    base = ROOT/"logs"/NAME
    raw = base.with_suffix(".serial").read_bytes()
    meta = json.loads(base.with_suffix(".json").read_text(encoding="utf8"))
    need(meta["application"] == NAME and meta["qemu_reaped"] is True, "receipt")
    need(all(meta[k] == v for k,v in PINS.items()), "guest inputs")
    need(sha256((ROOT/(NAME+".c")).read_bytes()).hexdigest() == meta["source"], "source")
    need(sha256(raw).hexdigest() == meta["serial"], "serial")
    s = raw.decode()
    need(s.count(meta["kernel"]+" (measured; equal") == 1, "kernel")
    need(s.count("starting Research (9352 bytes, SHA-256 "+meta["elf"]+")") == 1, "ELF")
    need(s.count("Research ended DONE: exit 0 ") == 1 and
         "ended FAULT" not in s and "KERNEL STOPPED:" not in s, "exit")
    payload = [t for t in s.splitlines() if t.startswith("Q18C ")]
    need(payload == meta["payload"], "metadata disagreement")
    return payload


def compare(rows, expected):
    need(len(rows) == len(expected), "row count")
    for i,(actual, want) in enumerate(zip(rows, expected)):
        need(actual == want, ("guest mismatch", i, actual, want))


def main():
    expected = ["Q18C "+" ".join(map(str,row)) for row in [*signatures(), *charges()]]
    expected.append("Q18C fail 0")
    rows = read_guest()
    compare(rows, expected)
    changes = [rows[:-1], rows+[rows[0]], rows[::-1]]
    for i,row in enumerate(rows):
        for j,token in enumerate(row.split()):
            if token.lstrip("-").isdigit():
                fields = row.split()
                fields[j] = str(int(token)+1)
                changes.append(rows[:i]+[" ".join(fields)]+rows[i+1:])
    for seq in changes:
        try:
            compare(seq, expected)
        except ValueError:
            continue
        raise ValueError("unrecognized mutation")
    print("Reality signs", [indicator(p,14-p) for p in (13,1,3,11)])
    print("16 states, 6 central kernel elements, 4 weak doublets, 5 linear and 35 cubic traces zero")
    print(f"Matched {len(rows)-1} guest data rows and clean exit. Rejected {len(changes)} mutations.")


if __name__ == "__main__":
    main()
