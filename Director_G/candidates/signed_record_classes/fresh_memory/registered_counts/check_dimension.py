"""Exact box exclusion of a one-dimensional private memory in the nominal-launch case."""
from itertools import product
from math import isqrt
import numpy as np

from counts import BREAD, CREAD, NOMINAL, UQ, directory, load, physical_rows

AXES = "xyz"
DEN = 32  # normalized Bloch coordinate endpoints -32/32 to +32/32
MASS_DEN = 4 * DEN**2 * 1000**2


def lower_numerator(c):
    # For a retained count c <= the unobserved complete count, keep m unless
    # c > N*m and (c-N*m)^2 > 21*c. Use denominator MASS_DEN for m.
    diff = c*MASS_DEN-isqrt(21*c*MASS_DEN**2)
    return max(0,-(-diff//NOMINAL))


def corner_probability(x, y, sign_a, sign_r, report_b, report_c):
    total = 0
    for b,c in product(range(2),repeat=2):
        first = DEN + (-1)**b*sign_a*x
        second = DEN + (-1)**(b+c)*sign_r*y
        total += first*second*BREAD[report_b][b]*CREAD[report_c][c]
    return total


def box_cover(rows, control=False, probability_slack=0):
    endpoints = np.arange(-DEN,DEN+1,dtype=np.int64)
    n = len(endpoints)-1
    max_sq = np.maximum(endpoints[:-1]**2,endpoints[1:]**2).tolist()
    min_sq = np.minimum(endpoints[:-1]**2,endpoints[1:]**2).tolist()
    # Zero is an actual grid endpoint. Bilinear extrema occur at box corners.
    allowed = np.ones((3,3,n,n),dtype=bool)
    for (a,b,r,c), hist in rows.items():
        if a[0] != "y" or r[0] != "z":
            continue
        j,l = AXES.index(b),AXES.index(c)
        sa, sr = (1 if a[1]=="p" else -1),(1 if r[1]=="p" else -1)
        for offset,(rb,rc) in enumerate(product(range(2),repeat=2)):
            num = corner_probability(endpoints[:,None],endpoints[None,:],sa,sr,rb,rc)
            biggest = np.maximum.reduce((num[:-1,:-1],num[1:,:-1],num[:-1,1:],num[1:,1:]))
            count = hist[offset]
            if control:
                # Identity on both intervals, every individual full cell
                # rounded down. The corresponding axes must survive the cover.
                expected = corner_probability(DEN*int(b=="y"),DEN*int(c=="z"),sa,sr,rb,rc)
                count = NOMINAL*expected//MASS_DEN
            allowed[j,l] &= biggest + probability_slack >= lower_numerator(int(count))
    masks = [[[sum(int(flag)<<m for m,flag in enumerate(row)) for row in allowed[j,l]]
              for l in range(3)] for j in range(3)]
    on_sphere = 0
    retained = []
    for x in product(range(n),repeat=3):
        if sum(min_sq[h] for h in x)>DEN**2 or sum(max_sq[h] for h in x)<DEN**2:
            continue
        on_sphere += 1
        y_masks = [masks[0][l][x[0]] & masks[1][l][x[1]] & masks[2][l][x[2]] for l in range(3)]
        if any(w==0 for w in y_masks):
            continue
        # A conservative outer bound for the squared norm of any allowed y.
        largest = sum(max(max_sq[(w & -w).bit_length()-1],max_sq[w.bit_length()-1]) for w in y_masks)
        if largest >= DEN**2:
            retained.append(x)
    if control:
        assert (DEN,2*DEN-1,DEN) in retained
    return on_sphere,len(retained)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    rows = physical_rows(load(UQ,directory())["97,97"])
    assert all(sum(v)==9216 for v in rows.values())
    tested,remaining = box_cover(rows)
    print("First-axis boxes covering the unit sphere:",tested,"remaining:",remaining)
    assert remaining == 0
    assert MASS_DEN % 1000 == 0
    assert box_cover(rows,probability_slack=MASS_DEN//1000)[1] == 0
    print("The exclusion survives an absolute 0.001 allowance per reported cell.")
    print("Identity control:",box_cover(rows,control=True))
    # The ground-ground state is invariant under Eq. 8's exchange Hamiltonian.
    # Include this B marginal in addition to the 1296 individual cell tests.
    bad = sum(rows["zp","z","zp","x"][2:])
    assert bad == 1191
    assert bad*1000 > NOMINAL*36
    assert (bad*1000-NOMINAL*36)**2 > 21*bad*1000**2
    print("Ground-preserving model: retained B-minus",bad,"vs nominal expected",NOMINAL*.036)
