"""Replay the two published Delft Bell trials from the original 4TU ZIP archives."""

import argparse
import csv
import hashlib
import json
from collections import Counter, defaultdict
from fractions import Fraction
from io import BytesIO, TextIOWrapper
from itertools import product
from math import comb, fsum
from pathlib import Path
from zipfile import ZipFile


SHA256 = (
    "c28eb0f075759aef620a0b2e00a70fd675ce712bc8214d11c103f5a3d29492c0",
    "876967e1cbe402b775d25392b773386325499b2343b18bf401d1825f2008a176",
)

# File, first optical window starts for channels 0 and 1 (ps), nominal width.
WINDOWS = (
    (("bell_open_data.txt", (5426350, 5425700), 52450),),
    (("bell_open_data_2_old_detector.txt", (5426000, 5425100), 50000),
     ("bell_open_data_2_new_detector.txt", (5425300, 5425100), 50000)),
)
SETTINGS = tuple(product((0, 1), repeat=2))
OUTCOMES = ((1, 1), (1, 0), (0, 1), (0, 0))  # 1 = bright spin readout


def game_tail(wins, trials, probability):
    return fsum(comb(trials, k) * probability**k * (1-probability)**(trials-k)
                for k in range(wins, trials+1))


def exact_tail(wins, trials, probability):
    """Exact probability under the binomial distribution, including the observed score."""
    num, den = probability.as_integer_ratio()
    ways = sum(comb(trials, k) * num**k * (den-num)**(trials-k)
               for k in range(wins, trials+1))
    return Fraction(ways, den**trials)


def sensitivity(wins, trials):
    # Invert the fixed-n upper-tail test, bracketing on a rational grid.
    at_zero = exact_tail(wins, trials, Fraction(3, 4))
    result = {"wins": wins, "trials": trials, "tail_at_zero": float(at_zero)}
    if at_zero >= Fraction(1, 20):
        result["r_threshold_bracket"] = [0, 0]
        return result
    scale = 10**8
    lo, hi = 0, scale
    while hi-lo > 1:
        mid = (lo+hi)//2
        cap = (3+Fraction(mid, scale))/4
        if exact_tail(wins, trials, cap) < Fraction(1, 20):
            lo = mid
        else:
            hi = mid
    result["r_threshold_bracket"] = [lo/scale, hi/scale]
    return result


def check_alice_filter():
    # A deterministic local strategy can place its unique losing input in any cell.
    # Test both herald-type games, then mix the four single-loss strategies uniformly.
    q = Fraction(1, 4)
    for h in (0, 1):
        single_loss = {}
        for a0, a1, b0, b1 in product((0, 1), repeat=4):
            losses = [(a, b) for a, b in SETTINGS
                      if ((a0, a1)[a] ^ (b0, b1)[b]) != (a & (b ^ h))]
            assert len(losses) in (1, 3)
            if len(losses) == 1:
                single_loss[losses[0]] = (a0, a1, b0, b1)
        assert set(single_loss) == set(SETTINGS)
        for r in (Fraction(0), Fraction(2, 7), Fraction(1)):
            accepted_wins = 0
            for a, b in SETTINGS:
                cell_acceptance = 0
                for (bad_a, _), (a0, a1, b0, b1) in single_loss.items():
                    accept = q*(1-r if a == bad_a else 1+r)
                    assert 0 <= accept <= 1
                    cell_acceptance += accept/4
                    if ((a0, a1)[a] ^ (b0, b1)[b]) == (a & (b ^ h)):
                        accepted_wins += accept/16
                assert cell_acceptance == q
            assert accepted_wins/q == (3+r)/4


def decode(path, run):
    data = path.read_bytes()
    digest = hashlib.sha256(data).hexdigest()
    if digest != SHA256[run-1]:
        raise ValueError(f"Run {run} archive has unexpected SHA-256 {digest}")

    filters = Counter()
    tables = defaultdict(Counter)
    with ZipFile(BytesIO(data)) as archive:
        for filename, starts, length in WINDOWS[run-1]:
            with TextIOWrapper(archive.open(filename), encoding="ascii", newline="") as rows:
                for row in csv.reader(rows):
                    # Columns follow the deposit's ODS header. Clock domains are distinct.
                    (_, _, first, ch1, second, ch2, a, b, _, _, read_a, read_b,
                     excitation_a, excitation_b, marker_a, marker_b) = map(int, row[1:])
                    assert ch1 in (0, 1) and ch2 in (0, 1) and (a, b) in SETTINGS
                    filters["candidate_rows"] += 1
                    plus = ch1 == ch2
                    if plus and run == 1:
                        continue
                    second_length = (4000, 2500)[ch2] if plus else length
                    if not (0 <= first - starts[ch1] < length and
                            0 <= second - starts[ch2] - 250000 < second_length):
                        continue
                    filters["optical_window_and_type"] += 1
                    if 0 < marker_a <= 250 or 0 < marker_b <= 250:
                        continue
                    filters["after_marker_cut"] += 1
                    if excitation_a or excitation_b:
                        continue
                    filters["bell_trials"] += 1
                    # Every surviving row has an outcome at each site. No click is dark.
                    x = int(10620 < read_a <= 14320)
                    y = int(10620 < read_b <= 14320)
                    tables[plus][a, b, x, y] += 1

    subgroup = {}
    wins = wrong_game = bright_trials = bright_wins = 0
    trials = filters["bell_trials"]
    weighted_s = Fraction(0)
    for plus, counts in sorted(tables.items()):
        size = sum(counts.values())
        type_wins = 0
        s = Fraction(0)
        matrix = []
        for a, b in SETTINGS:
            cells = [counts[a, b, x, y] for x, y in OUTCOMES]
            matrix.append(cells)
            equal = cells[0] + cells[3]
            unequal = cells[1] + cells[2]
            expected_parity = a & (b ^ int(plus))
            type_wins += unequal if expected_parity else equal
            s += (-1)**expected_parity * Fraction(equal-unequal, equal+unequal)
            wrong_game += unequal if (a & b) else equal
            bright_trials += cells[0]
            bright_wins += cells[0] * int(expected_parity == 0)
        weighted_s += s * size / trials
        wins += type_wins
        subgroup["psi_plus" if plus else "psi_minus"] = {
            "wins": type_wins, "trials": size, "joint_counts": matrix, "S": str(s),
        }

    observed = (filters["candidate_rows"], filters["optical_window_and_type"],
                filters["after_marker_cut"], trials, wins, wrong_game, bright_wins, bright_trials)
    expected = ((4746, 361, 248, 245, 196, 196, 78, 82),
                (3918, 446, 302, 300, 237, 213, 85, 90))
    assert observed == expected[run-1], observed
    assert weighted_s == (Fraction(16036094, 6619647), Fraction(4577792959, 1950960375))[run-1]
    assert subgroup["psi_minus"]["wins"] == (196, 179)[run-1]
    if run == 2:
        assert (subgroup["psi_plus"]["wins"], subgroup["psi_plus"]["trials"]) == (58, 72)
    tau = 2 * 5.4e-6  # the conservative input-predictability value in the deposit's example
    return {
        "run": run, "sha256": digest, "filters": filters, "by_state": subgroup,
        "wins": wins, "state_weighted_S": str(weighted_s), "S_decimal": float(weighted_s),
        "equal_input_binomial_tail": game_tail(wins, trials, 0.75),
        "deposit_example_binomial_tail": game_tail(wins, trials, 0.75 + 3*(tau + tau*tau)),
        "incorrect_single_state_game_wins": wrong_game,
        "incorrect_both_bright_only": {"wins": bright_wins, "trials": bright_trials},
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("first_zip", type=Path)
    parser.add_argument("second_zip", type=Path)
    args = parser.parse_args()
    if not __debug__:
        parser.error("Keep Python assertions enabled for the replay.")
    runs = [decode(args.first_zip, 1), decode(args.second_zip, 2)]
    check_alice_filter()
    sensitivity_runs = [sensitivity(run["wins"], run["filters"]["bell_trials"]) for run in runs]
    pooled = sensitivity(sum(run["wins"] for run in runs),
                         sum(run["filters"]["bell_trials"] for run in runs))
    assert [s["r_threshold_bracket"] for s in [*sensitivity_runs, pooled]] == [
        [0.01315680, 0.01315681], [0, 0], [0.05578686, 0.05578687],
    ]
    print(json.dumps({"runs": runs, "counterfactual_sensitivity": sensitivity_runs,
                      "pooled_as_one_fixed_test_only": pooled}, indent=2))
