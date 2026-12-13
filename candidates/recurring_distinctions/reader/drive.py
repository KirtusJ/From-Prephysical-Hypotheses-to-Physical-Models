"""Reference search using pulse gaps, native phase and whole response traces."""
from functools import cache
from itertools import combinations
from math import comb
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from lock import check, states, succ, table

tables = tuple(table(m) for m in range(255))
native = tuple(succ[q] & 1 for q in states)
pulses = (14,25,36,47,58)


@cache
def segment(m, q, phase, length):
    # One changed input followed by unmodified input until the next change.
    t = tables[m]
    trace = 0
    for j in range(length):
        bit = native[(phase+j)%8] ^ int(j == 0)
        q = t[q, bit]
        trace = 8*trace + q
    return q, trace


def tie(pattern):
    # Rotate the experiment to start just after its longest quiet interval.
    gaps = [y-x for x,y in zip(pattern,pattern[1:]+(pattern[0]+64,))]
    j = (gaps.index(max(gaps))+1) % len(gaps)
    check(gaps[j-1] > 10, "preparation gap")
    start = states[pattern[j]%8]
    chunks = tuple(zip(tuple(x%8 for x in pattern[j:]+pattern[:j]),gaps[j:]+gaps[:j]))
    found = {}
    for m in range(255):
        q = start
        trace = 0
        for s,d in chunks:
            q, word = segment(m,q,s,d)
            trace = (trace << (3*d)) | word
        check(q == start, "periodic state")
        if trace in found:
            return found[trace], m
        found[trace] = m
    return None


def upper(pattern):
    inputs = [native[i%8] ^ int(i in pattern) for i in range(64)]
    words = set()
    labels = {}
    for m,t in enumerate(tables):
        # All starts reach a common state at 14, then close to a unique cycle.
        starts = set(states)
        for u in inputs[:14]:
            starts = {t[q,u] for q in starts}
        check(starts == {states[14%8]}, "not locked")
        q, log, seen = states[14%8], [], set()
        for u in inputs[14:]+inputs[:14]:
            if u != succ[q]%2:
                seen.add(q)
            q = t[q,u]
            log.append(q//4)
        check(q == states[14%8], "not a cycle")
        check(len(seen) == 8, "missing row")
        words.add(tuple(log))
        # log starts just after applying the input at phase 14.
        for i in range(64):
            word = tuple(log[i:]+log[:i])
            check(word not in labels, "time or table ambiguity")
            labels[word] = (m, (i+14)%64)
    check(len(words) == 255, "oldest-bit traces tied")
    check(len(labels) == 16320, "one-bit inventory")
    inverse = {v:k for k,v in labels.items()}
    x, y = inverse[0,40], inverse[1,40]
    check(x[:63] == y[:63] and (x[63],y[63]) == (0,1), "short window")
    print("64-bit words:", len(labels), "63-bit tie:", (0,40), (1,40))
    check(tie(pattern) is None, "full traces tied")
    check(all(inputs != inputs[k:]+inputs[:k] for k in range(1,64)), "phase ambiguity")


def lower():
    # Every orbit of rotation by 8 has one representative whose pulse
    # at a chosen location is in 0..7. Count all translates, including
    # cases of shorter orbits. No pulse gives the passive trajectory.
    for k in range(1,5):
        total = tested = 0
        for first in range(8):
            for later in combinations(range(first+1,64),k-1):
                pat = (first,)+later
                orbit = {tuple(sorted((t+i)%64 for t in pat)) for i in range(0,64,8)}
                if pat != min(orbit):
                    continue
                check(tie(pat) is not None, f"discriminator {pat}")
                total += len(orbit)
                tested += 1
        check(total == comb(64,k), "coverage")
        print(k, tested, total, flush=True)


if __name__ == "__main__":
    upper(pulses)
    for dropped in pulses:
        check(tie(tuple(t for t in pulses if t != dropped)) is not None, "deletion")
    lower()
    print("PASS five sufficient, four insufficient")
