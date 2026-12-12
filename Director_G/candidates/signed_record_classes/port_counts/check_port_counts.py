"""G6 candidate ontology — givens and stipulations. Three threshold-counter read."""
import argparse
from fractions import Fraction
from itertools import product
import json
import math
from pathlib import Path


def score(pattern):
    a, b, minus = pattern
    return -3 if minus else int(a or b)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def envelope(coincidence, balance_ratio=1):
    kappa = 4 / (balance_ratio + 2 + 1/balance_ratio)
    return min(1.0, 2 * math.sqrt(coincidence / kappa) - coincidence)


def summarize(rows, alpha=0.05, balance_ratio=1):
    """Two shift rows; columns 000,001,...,111 in A,B,D bit order."""
    require(len(rows) == 2 and all(len(row) == 8 for row in rows), "Supply two eight-bin rows")
    require(all(type(n) is int and n >= 0 for row in rows for n in row), "Counts must be nonnegative integers")
    require(0 < alpha < 1 and math.isfinite(balance_ratio) and balance_ratio >= 1, "Invalid coverage or optical balance")
    counts = [a+b for a,b in zip(*rows)]
    trials = sum(counts)
    require(all(sum(row) for row in rows), "Both random settings need observed trials")
    bits = list(product((0, 1), repeat=3))
    mean = sum(score(pattern)*count for pattern,count in zip(bits,counts)) / trials
    doubles = sum(count for (a,b,_),count in zip(bits,counts) if a and b)
    # One-sided Hoeffding bounds, with exact iid zero-count inversion if applicable.
    log_tail = math.log(2) - math.log(alpha)
    lower_mean = max(-3.0, mean - math.sqrt(8 * log_tail / trials))
    upper_c = (min(1.0, doubles/trials + math.sqrt(log_tail / (2*trials))) if doubles
               else -math.expm1(-log_tail / trials))
    upper_null = envelope(upper_c, balance_ratio)
    return {"trials": trials, "per_shift": [sum(row) for row in rows], "F": mean,
            "C": doubles/trials, "AB_including_triples": doubles,
            "confidence": 1-alpha, "F_lower": lower_mean, "C_upper": upper_c,
            "null_upper": upper_null, "lower_minus_null": lower_mean-upper_null}


def check_model():
    patterns = list(product((0,1), repeat=3))
    # Every possible pair of hard and field records, including triple clicks.
    for hard, field in product(patterns, repeat=2):
        observed = tuple(h or c for h,c in zip(hard,field))
        require(score(observed) <= score(hard) + int(field[0] or field[1]), "OR bound")
        require(field[0]*field[1] <= observed[0]*observed[1], "Masked field coincidence")
    # Nonempty batches have a named representative. Others can produce arbitrary extra clicks.
    for representative_plus, other in product((0,1),patterns):
        representative = (representative_plus, 0, 1-representative_plus)
        mixed = tuple(a or b for a,b in zip(representative,other))
        require(score(mixed) <= 4 * representative_plus - 3, "Representative bound")
    for a,b,sign in product(range(3),range(3),(-1,1)):
        plus = [Fraction(1 + sign * ((a+k)%3 == b),2) for k in (1,2)]
        require(sum(plus)/2 <= Fraction(3,4), "Elementary shift ceiling")
    # All pairs of two conditional coherent pulse types on a rational click grid.
    grid = [Fraction(i,8) for i in range(9)]
    tested = 0
    for ratio in (1,2,4):
        kappa = Fraction(4*ratio,(1+ratio)**2)
        pairs = [(a,b) for a,b in product(grid,repeat=2) if max(a,b) <= ratio*min(a,b)]
        for first,second in product(pairs,repeat=2):
            for weight in (Fraction(1,4),Fraction(1,2),Fraction(3,4)):
                a,b = first
                c,d = second
                singles_sum = weight*(a+b) + (1-weight)*(c+d)
                coincidence = weight*a*b + (1-weight)*c*d
                require(kappa*singles_sum**2 <= 4*coincidence, "Coherent mixture inequality")
                tested += 1
    # A common phase for each isolated gate is invisible to gate-channel tomography.
    for first,second in product((-1,1),repeat=2):
        for vector in product((-1,0,1),repeat=3):
            for k,phase in ((1,first),(2,second)):
                shift = vector[-k:]+vector[:-k]
                require(all((phase*i)*(phase*j) == i*j for i,j in product(shift,repeat=2)), "Gate projector")
    q = (1+1/math.sqrt(2))/2
    require(math.isclose(4*q-3,math.sqrt(2)-1), "Coherent one-excitation score")
    for shift in (0,1,2):
        left = [math.sqrt(2) if label == shift else 0 for label in range(3)]
        right = [0,1,1]
        plus = sum((a+b)**2 for a,b in zip(left,right))
        minus = sum((a-b)**2 for a,b in zip(left,right))
        require(math.isclose(plus+minus,8) and math.isclose(plus/8, q if shift else 0.5),
                "Refined signed arms and terminal sampling disagree")
    # Counterfeit with the correct two-arm optical powers, but an unbalanced accepted mode.
    minus_to_plus = (1-q)/q
    minus_quiet = 2**(-minus_to_plus)
    fake = 0.5*minus_quiet - 3*(1-minus_quiet)
    require(fake > 0.1 and envelope(0) == 0, "Pooled calibration should produce a false violation")
    # A differential loss of one per cent on minus alone also fakes a violation.
    require(Fraction(3,4) - 3*Fraction(1,4)*Fraction(99,100) == Fraction(3,400), "Loss control")
    synthetic = [[45000,732,2134,0,2134,0,0,0] for _ in range(2)]
    demonstration = summarize(synthetic)
    require(demonstration["lower_minus_null"] > 0, "Declared design illustration")
    counter = [row.copy() for row in synthetic]
    counter[0][0] -= 500
    counter[0][7] += 500
    damaged = summarize(counter)
    require(damaged["AB_including_triples"] == 500 and damaged["lower_minus_null"] < 0, "Triple must be counted")
    return {"rational_mixtures_checked":tested,"ideal_port":q,"ideal_score_per_unit_efficiency":4*q-3,
            "uncalibrated_mode_false_score":fake,"design_only_never_measured":demonstration,
            "after_500_blank_to_triple_changes":damaged}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("histogram", type=Path, nargs="?", help="JSON array of +1 and +2 shift rows")
    parser.add_argument("--alpha", type=float, default=0.05)
    parser.add_argument("--balance-ratio", type=float, default=1)
    args = parser.parse_args()
    result = (summarize(json.loads(args.histogram.read_text(encoding="utf-8")), args.alpha, args.balance_ratio)
              if args.histogram else check_model())
    print(json.dumps(result,indent=2))
