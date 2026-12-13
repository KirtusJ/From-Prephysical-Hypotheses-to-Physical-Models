"""Verify sparse drives without enumerating long words up to a time cutoff."""
import sys
from pathlib import Path
from collections import Counter
from itertools import product
sys.path.insert(0, str(Path(__file__).resolve().parent))
from drive import tables, native, states, check, pulses, succ


def study():
    # The first 69 ticks do not depend on N >= 512, since the gap
    # before phase zero supplies more than 10 true ticks.
    first, last, patterns = Counter(), Counter(), set()
    for t in tables:
        defects = []
        q = 0
        for i in range(69):
            q = t[q, native[i%8] ^ (i in pulses)]
            if q//4 != states[(i+1)%8]//4:
                defects.append(i)
        check(q == states[69%8] and 14 <= defects[0] <= 16, "alignment")
        first[defects[0]] += 1
        last[defects[-1]] += 1
        patterns.add(tuple(defects))
    check(len(patterns) == 255 and max(last) <= 67, "signature")
    print("first", sorted(first.items()), "last", sorted(last.items()))
    base = [q//4 for q in states]
    check(all(base != base[i:]+base[:i] for i in range(1,8)), "primitive base")

    # Direct rotation checks at N = 512, and a script indexed only
    # by phase and lap number. This script ignores the driven wire.
    seen = set()
    words = []
    for t in tables:
        q = 0
        word = 0
        page = {}
        for i in range(512):
            q = t[q, native[i%8] ^ (i in pulses)]
            page[i//8, i%8] = q//4
            word = 2*word + q//4
        check(q == 0, "return")
        words.append(word)
        lap = 0
        for i in range(512):
            check(word not in seen, "collision")
            seen.add(word)
            p = i%8
            check(page[lap,p] == word >> 511, "script")
            lap = (lap + int(p == 7)) % 64
            word = (word % (1<<511))*2 + (word >> 511)
    check(len(seen) == 130560, "inventory")
    check(words[0]^words[1] == 1 << (511-39), "start 40 control")
    one = sum((x^y).bit_count() == 1 for i,x in enumerate(words) for y in words[:i])
    check(one == 210, "distance-one census")
    print("distinct 512-bit observations", len(seen), "distance-one pairs", one)


def exceptional():
    # The only compressed gap tuple above 64 with sum divisible by eight.
    large = []
    for k in range(1,5):
        for gaps in product(range(1,19), repeat=k):
            if sum(gaps)>64 and sum(gaps)%8 == 0:
                large.append(gaps)
    check(large == [(18,18,18,18)], "gap bound")
    for i in range(8):
        q = r = states[i]
        mask = 1 if i%2 else 128
        seen = set()
        for j in range(72):
            bit = native[(i+j)%8] ^ (j%18 == 0)
            if bit != succ[q]%2:
                seen.add(q)
            q = tables[0][q,bit]
            r = tables[mask][r,bit]
            check(q == r, "exceptional rival")
        check(q == states[i] and seen == set(states)-{0 if i%2 else 7}, "missed row")
    print("exceptional 72-tick pattern tied at all eight offsets")


if __name__ == "__main__":
    study()
    exceptional()
