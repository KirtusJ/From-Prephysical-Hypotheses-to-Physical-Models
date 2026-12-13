import csv
from fractions import Fraction
from pathlib import Path
from reference import compare
def verify():
    with Path(__file__).with_name("observations.csv").open(newline="") as f:
        rows=list(csv.DictReader(f))
    vals={(int(r["gap_index"]),int(r["quantity"])):Fraction(int(r["numerator"]),int(r["denominator"])) for r in rows}
    if len(rows)!=205 or len(vals)!=205:raise ValueError("Unexpected observation grid")
    return max(compare(j,[vals[j,k] for k in range(5)]) for j in range(41))
if __name__=="__main__":print("205 rational comparisons; maximum spectral curvature discrepancy",verify())
