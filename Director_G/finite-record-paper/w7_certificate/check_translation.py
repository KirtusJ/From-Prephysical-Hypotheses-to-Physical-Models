"""Compare every pair-indicator column of the deposited reduction with a walk recurrence."""
from collections import Counter, defaultdict
from hashlib import sha256
from itertools import combinations
from math import comb
from pathlib import Path
import runpy
import sys
import tempfile

with tempfile.TemporaryDirectory() as tmp:
    destination = Path(tmp)/"walk.cnf"
    sys.argv = ["w7_cnf.py", str(destination)]
    encoder = runpy.run_path(str(Path(__file__).with_name("w7_cnf.py")))
    digest = sha256(destination.read_bytes()).hexdigest()
    assert digest == "c69021b8fe7fc8720a3b9acde84c859badfb7297eff4de27e6f9ab6d0b1b0503"

# Integer exponents encode visits without collisions (signed digits bounded
# by seven, base 15). Keep rail, site, and six-step prefix until final readout.
states = [(0, 1, "", 0, 1)]
for tick in range(1,8):
    following = []
    for x,rail,word,power,amp in states:
        for step,letter in ((1,"R"),(-1,"L")):
            prefix = word+letter if tick<=6 else word
            following.append((x+step,step,prefix,power+15**(x+6),
                              -amp if step==rail==-1 else amp))
    states = following

def position_coefficients(labels):
    amplitudes = defaultdict(Counter)
    for x,rail,word,power,amp in states:
        if abs(x) in (1,3):
            amplitudes[x,rail,labels[word]][power] += amp
    coeff = Counter()
    for (x,rail,tag),poly in amplitudes.items():
        for u,a in poly.items():
            for v,b in poly.items():
                coeff[x,u-v] += a*b
    for x in (-3,-1,1,3):
        coeff[x,0] -= comb(7,(7+x)//2)
    return {key:c for key,c in coeff.items() if c}

columns = defaultdict(Counter)
for (site,difference),terms in encoder["groups"].items():
    exponent = sum(v*15**j for j,v in enumerate(difference))
    for eq,sign in terms:
        key = tuple(sorted(str(t).removeprefix("label_") for t in eq.children()))
        for power in (exponent,-exponent):
            columns[key][site,power] += sign

words = sorted({w for _,_,w,_,_ in states})
baseline = {w:i for i,w in enumerate(words)}
assert position_coefficients(baseline) == {}
assert all(u in baseline and v in baseline and u != v and u.count("R")==v.count("R")
           for u,v in columns)
count = 0
for u,v in combinations(words,2):
    if u.count("R") != v.count("R"):
        continue
    labels = baseline.copy()
    labels[v] = labels[u]
    assert position_coefficients(labels) == {k:c for k,c in columns[u,v].items() if c}
    count += 1

def four_bit(w):
    mixed = w[0]!=w[1]
    v = (mixed and w[1]=="R") ^ (w[2]=="L" and not mixed)
    return 2*int(mixed)+int(v)+4*(w[4]=="L")+8*(w[5]=="L")

assert position_coefficients({w:four_bit(w) for w in words}) == {}
print(f"Matched {count} pair columns, the constant baseline, four-bit control, and archived CNF hash.")
