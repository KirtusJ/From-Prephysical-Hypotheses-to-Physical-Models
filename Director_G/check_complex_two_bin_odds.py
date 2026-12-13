"""Check same-bin walk odds and the Robens et al. mode-power comparison.

Run with a cesium_negative_read.json produced by check_cesium_negative_read.py.
Requires SymPy. The conditional count tails use exact integer weights.
"""
import argparse
import json
from fractions import Fraction
from math import log
from pathlib import Path

import sympy as sp

from check_cesium_count_fraction import EVIDENCE, FIGURE_COUNTS, PDF_SHA256, FixedMargins
from check_cesium_spatial_weight import upper_limit


def walk_amplitudes(coin, start, launch, clocks, plate=1, size=None, origin_rail_plate=1):
    state = {(launch if size is None else launch % size, start): 1}
    for clock in range(clocks):
        out = {}
        for (site, rail), amplitude in state.items():
            for next_rail, delta in enumerate((1, -1)):
                target = site + delta
                if size is not None:
                    target %= size
                key = target, next_rail
                term = coin[next_rail][rail] * amplitude
                if clock == 0 and target == 1:
                    term *= plate
                if clock == 1 and target == 0 and next_rail == 0:
                    term *= origin_rail_plate
                out[key] = out.get(key, 0) + term
        state = out
    return state


def check_paths():
    a,b,c,d,z = sp.symbols("a b c d z")
    coin = ((a,c), (b,d))
    for size in (None, 3, 4, 5, 6, 7):
        acq = walk_amplitudes(coin, 0, 0, 3, z, size)
        control = walk_amplitudes(coin, 1, -1, 2, size=size)
        left = -1 if size is None else -1 % size
        selected = (acq[1,0], acq[left,0], control[1,0], control[left,0])
        expected = (a*b*c*(1+z), b*c*d + (a**3*z if size==4 else 0), a*c, c*d)
        assert all(sp.expand(p-q)==0 for p,q in zip(selected, expected, strict=True))
    flat = walk_amplitudes(coin, 0, 0, 3, size=4)
    marked = walk_amplitudes(coin, 0, 0, 3, size=4, origin_rail_plate=z)
    assert sp.expand(2*marked[1,0] - (1+z)*flat[1,0]) == 0
    assert sp.expand(marked[3,0] - flat[3,0]) == 0
    first = walk_amplitudes(coin, 0, 1, 3)
    second = walk_amplitudes(coin, 1, -1, 3)
    assert sp.cancel(first[2,0]/second[2,0] - 2*b/a) == 0
    assert sp.cancel(second[-2,1]/first[-2,1] - 2*c/d) == 0
    print("Line and periodic path amplitudes verified, including the four-site alias.")


def blurred_odds_bound(power, min_u, error):
    """Lower odds allowing unknown stable gains per reported (well,spin).

    A row's four singleton modes have unit weight. Its bright and dark
    interference modes have weights E_*[4^r u^r] and E_*[4^r (1-u)^r].
    Both arms may have different phase distributions.
    """
    maximum = 2**power
    bright_lo = maximum * min_u**(power/2)
    dark_hi = maximum * (1-min_u)

    def arm(start, sign, upper):
        paths = walk_amplitudes(((1,1),(1,-1)),start,sign,3)
        out = {}
        for (site,rail),amplitude in paths.items():
            well = -site//2
            value = abs(amplitude)
            if value == 2:
                value = maximum if upper else bright_lo
            if amplitude == 0:
                value = dark_hi if upper else 0
            for change,prob in ((-1,error/2),(0,1-error),(1,error/2)):
                key = well+change,rail
                out[key] = out.get(key,0) + value*prob
        return out

    def factor(start, sign, well):
        numerator = arm(start,sign,False)
        denominator = arm(1-start,-sign,True)
        return min(numerator.get((well,j),0)/denominator[well,j] for j in (0,1)
                   if denominator.get((well,j),0)>0)
    return factor(0,1,-1)*factor(1,-1,1)


def cesium(records):
    doc = json.loads(records.read_text(encoding="utf8"))
    assert doc["source_sha256"] == PDF_SHA256 and doc["figure"] == 3
    counts = [[panel["counts"][str(x)] for x in range(-8,9)] for panel in doc["digitized"]]
    assert counts == list(FIGURE_COUNTS.values())
    table = [[row[7],row[9]] for row in counts[1:]]
    assert table == [[107,31],[27,115]]
    # Independently enumerate signs of the three continuing steps from each first arm.
    for start,shift in ((0,1),(1,-1)):
        psi = walk_amplitudes(((1,1),(1,-1)),start,shift,3)
        # Convert the full four-step coordinate to the paper's plotted well j.
        by_well = {(-site//2,rail):value for (site,rail),value in psi.items()}
        bright, tail, primary = (-1,1,0) if start==0 else (1,-1,1)
        assert abs(by_well[bright,primary]) == 2
        assert abs(by_well[bright,1-primary]) == 1
        assert abs(by_well[tail,1-primary]) == 1 and not by_well.get((tail,primary),0)
    reverse = FixedMargins([row[::-1] for row in table])
    def lower_tail(theta):
        return reverse.upper_tail(Fraction(1, theta))
    print("Observed odds",Fraction(107*115,31*27))
    for size in (20,1200):
        limit = upper_limit(lower_tail,Fraction(1,size))
        print("Odds limit",float(limit),"mode-power limit",log(float(limit),4))
    for p in (2,3,4):
        print("Ideal p, minimum odds and conditional lower tail",p,4**p,float(lower_tail(4**p)))
    # Random phase and per-realization terminal normalization. Equal single-path magnitudes.
    for p in (3,4):
        r = p/2
        m = (1+0.94**2)/2
        spread = (4+4**r)/(4+2**(r+1))
        u_min = max(0,1-spread*(1-m))
        theta_min = (4**r * u_min**r)**2
        assert abs(blurred_odds_bound(p,u_min,0) - theta_min) < 1e-8
        conservative_odds = int(theta_min*1000)/1000
        print("Random-phase sensitivity p, odds bound and tail", p, conservative_odds,
              float(lower_tail(Fraction(str(conservative_odds)))))
        blurred = int(blurred_odds_bound(p,u_min,0.04)*1000)/1000
        print("Same phase sensitivity with 4% adjacent-well error",p,blurred,
              float(lower_tail(Fraction(str(blurred)))))
    for p in (3,4):
        required = float(upper_limit(lower_tail, Fraction(1,1200)))**(1/p)/4
        print("Coherent coin calibration, threshold on |bc/ad| for p", p, required)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("records", type=Path, nargs="?", default=EVIDENCE)
    args = parser.parse_args()
    check_paths()
    cesium(args.records)
