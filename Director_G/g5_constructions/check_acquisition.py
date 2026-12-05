"""Sharp erasure threshold for finite two-scale flights, per original launch."""
import json
from fractions import Fraction as F
from pathlib import Path


def record(row):
    d = row["denominator"]
    p = [F(n, d) for side in row["numerators"] for n in side]
    p.extend(F(n) for n in row["first_fail"])
    if sum(p) != 1:
        raise ValueError("incomplete original-launch law")
    return p


def least_gap(p, q, floor):
    # Retain the nearest elements of each coordinate interval. Complete the
    # two retained subprobabilities by putting each residual in the no-read bin.
    left, right = [], []
    for a, b in zip(p, q, strict=True):
        common_ceiling = min(a, b)
        left.append(max(floor*a, common_ceiling))
        right.append(max(floor*b, common_ceiling))
    left.append(1-sum(left))
    right.append(1-sum(right))
    achieved = sum(abs(a-b) for a, b in zip(left,right))/2
    forced = max(sum(max(0, floor*a-b) for a,b in zip(p,q)),
                 sum(max(0, floor*b-a) for a,b in zip(p,q)))
    if achieved != forced:
        raise ValueError("attainment failure")
    return achieved


if __name__ == "__main__":
    source = Path(__file__).resolve().parents[1]/"results"/"two_scale_record.json"
    for case in json.loads(source.read_text(encoding="utf-8"))["exact_lift"]:
        p, q = (record(case[name]) for name in ("coherent","site_copied"))
        threshold = min(min(a,b)/max(a,b) for a,b in zip(p,q) if max(a,b))
        if threshold != F(35,39) or p[1] != F(468,16384) or q[1] != F(420,16384):
            raise ValueError("source/control mismatch")
        for e in (F(0), threshold, threshold+F(1,10000), F(9,10), F(1)):
            gap = least_gap(p,q,e)
            if (gap == 0) != (e <= threshold):
                raise ValueError("threshold boundary")
            print(f"M={case['M']}, floor={e}, minimum TV={gap}")
        if least_gap(p,q,F(9,10)) != F(3,40960):
            raise ValueError("90 percent witness")
