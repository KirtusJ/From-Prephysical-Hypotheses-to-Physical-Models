"""Direct best periodic binary predictor by residue-class majority."""
from math import gcd
from collections import Counter
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from drive import tables, native, states, check, pulses


def errors(n, table):
    q = 0
    defects = []
    for i in range(2*n):
        j = i%n
        q = table[q, native[j%8] ^ int(j in pulses)]
        if i >= n and q//4 != states[(j+1)%8]//4:
            defects.append(j)
    return defects


def best(n, r, defects):
    # A script repeats after 8*r ticks. Given a fixed script residue,
    # all target residues with the same residue modulo g occur equally.
    g = gcd(8*r, n)
    d = Counter(t % g for t in defects)
    return sum(min(v, n//g-v) for v in d.values())


def audit():
    cost = Counter()
    for table in tables:
        defects = errors(512,table)
        cost[len(defects)] += 1
        check(all(best(512,r,defects) == len(defects) for r in range(1,64)), "short clock")
        check(best(512,64,defects) == 0, "sufficient clock")
    check(min(cost) == 4 and max(cost) == 27, "range")
    short = errors(64,tables[2])
    check(short == [16,25,27,38,48,49] and best(64,4,short) == 4, "short adverse case")
    print("PASS 512 ticks: 255 x 63 period tests and 255 exact reconstructions.")
    print("64 ticks, mask 2: a 32-period script improves 6 errors to 4.")


if __name__ == "__main__":
    audit()
