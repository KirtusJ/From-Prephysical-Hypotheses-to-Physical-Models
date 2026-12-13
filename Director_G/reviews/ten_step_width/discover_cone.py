"""Find a cone multiplier with SciPy, then test it over the integers.

Discovery is optional. Normal replay uses the two archived integer multipliers.
"""
import argparse
from fractions import Fraction
from math import lcm
from pathlib import Path
import json

import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix, eye, hstack

from cancellation import build, peel, check_cone


def discover(law):
    rows, _, _ = build(law=law)
    remaining, _, _ = peel(rows)
    active = [row for row in remaining if row]
    masks = sorted(set().union(*active))
    index = {mask: j for j, mask in enumerate(masks)}
    i, j, entries = zip(*[(i, index[k], a) for i, row in enumerate(active) for k, a in row.items()])
    n, m = len(active), len(masks)
    matrix = coo_matrix((entries, (i, j)), shape=(n, m)).tocsr()
    # Auxiliary s with 0 <= s <= 1 and s <= A^T f. Scaling a feasible
    # multiplier lets every strictly positive coordinate of A^T f reach 1.
    result = linprog(np.r_[np.zeros(n), -np.ones(m)], A_ub=hstack([-matrix.T,eye(m)]),
                     b_ub=np.zeros(m), bounds=[(None,None)]*n+[(0,1)]*m, method="highs")
    if not result.success:
        raise RuntimeError(result.message)
    vector = [Fraction(float(x)).limit_denominator(100000) for x in result.x[:n]]
    denominator = lcm(*(x.denominator for x in vector))
    weights = [[i, int(denominator*x)] for i, x in enumerate(vector) if x]
    positive = check_cone(active,weights)
    print(law, "denominator:", denominator, "nonzero multipliers:", len(weights),
          "positive coefficients:", len(positive))
    return weights


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--law", choices=("vertex", "position"), default="vertex")
    parser.add_argument("--output", type=Path, help="Write sparse (index,integer) pairs to a new file")
    args = parser.parse_args()
    weights = discover(args.law)
    if args.output:
        with args.output.open("x",encoding="ascii") as out:
            json.dump(weights,out,separators=(",",":"))
            out.write("\n")
