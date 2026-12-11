"""CONTROL. Predicates fixed before first run: none (a value is reported).
Compute by explicit enumeration of all 2^3 histories of length 3 in D('--') from (1,+1):
 N = number ending on tree vertices; W = sum over tree y of v(y)^2 / 2^3 (exact Fraction).
Usage: python3 p0_control.py   (no arguments)"""
import itertools, sys
from fractions import Fraction
from carrier import succ
m, s, t = '--', ('L', 1, +1), 3
ends = {}; N = 0
for choice in itertools.product((0, 1), repeat=t):
    v, g = s, 1
    for c in choice:
        v, gg = succ(v, m)[c]; g *= gg
    print(choice, v, g)
    if v[0] == 'T': N += 1
    ends[v] = ends.get(v, 0) + g
W = sum(Fraction(val*val, 2**t) for y, val in ends.items() if y[0] == 'T')
out = f"control: histories on tree = {N} of {2**t}; square weight on tree = {W}\n"
print(out)
open('p0_control.result.txt', 'x').write(out)
