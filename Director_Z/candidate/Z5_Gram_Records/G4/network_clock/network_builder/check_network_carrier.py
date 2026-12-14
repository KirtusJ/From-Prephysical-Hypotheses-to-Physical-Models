"""Explicit finite homogeneous eighth-root carrier for the Renou ideal network.

The carrier has four local seven-state clocks, four data qubits, four private
padding qubits, and conserved external-setting labels x in 1..3, z in 1..6.
All 288 observable probabilities are propagated directly on its arc rule in
Z[zeta_8], with exact integer amplitudes. No repository executable is imported.
"""
from collections import defaultdict
from itertools import product
from fractions import Fraction
from pathlib import Path
import hashlib
import json
import time

import sympy as sp

HERE = Path(__file__).resolve().parent
LENGTH = 7
END_TICK = 6
DEGREE = 16
QUBITS = ("A", "B1", "B2", "C")
# Words are chronological. Pe = diag(1,zeta_8**e), H is the Hadamard.
ALICE = {1: (), 2: ("H",), 3: (6, "H")}
CHARLIE = {
    1: (6, "H", 7, "H"),       # (Z+X)/sqrt(2)
    2: (2, "H", 7, "H"),       # (Z-X)/sqrt(2)
    3: (4, "H", 7, "H"),       # (Z+Y)/sqrt(2)
    4: ("H", 7, "H"),          # (Z-Y)/sqrt(2)
    5: (7, "H"),               # (X+Y)/sqrt(2)
    6: (1, "H"),               # (X-Y)/sqrt(2)
}
ZERO = (0, 0, 0, 0)
ONE = (1, 0, 0, 0)
checks = []


def require(name, condition, details=None):
    record = {"name": name, "pass": bool(condition)}
    if details is not None:
        record["details"] = details
    checks.append(record)
    if not record["pass"]:
        raise ValueError(name)


def plus(a, b):
    return tuple(x + y for x, y in zip(a, b))


def times_phase(a, exponent):
    """Multiply a polynomial of degree<4 by zeta_8**exponent, zeta_8**4=-1."""
    result = [0, 0, 0, 0]
    for i, coefficient in enumerate(a):
        power = (i + exponent) % 8
        result[power % 4] += coefficient * (1 if power < 4 else -1)
    return tuple(result)


def times(a, b):
    result = ZERO
    for j, coefficient in enumerate(b):
        result = plus(result, tuple(coefficient * v for v in times_phase(a, j)))
    return result


def conjugate(a):
    return a[0], -a[3], -a[2], -a[1]


def abs_square(a):
    value = times(a, conjugate(a))
    if value[2] != 0 or value[3] != -value[1]:
        raise ValueError("modulus square was not in Q(sqrt(2))")
    return value[0], value[1]


def real_add(a, b):
    return a[0] + b[0], a[1] + b[1]


def real_scale(a, b):
    return a[0] * b, a[1] * b


def real_json(value):
    rational, radical = map(Fraction, value)
    return {"rational": str(rational), "sqrt2": str(radical),
            "expression": str(sp.Rational(rational.numerator, rational.denominator)
                              + sp.Rational(radical.numerator, radical.denominator) * sp.sqrt(2))}


def bit(value, j):
    return (value >> (3 - j)) & 1


def set_bit(value, j, new):
    mask = 1 << (3 - j)
    return (value | mask) if new else (value & ~mask)


def cnot(value, control, target):
    return value ^ ((1 << (3 - target)) if bit(value, control) else 0)


def gate_at(j, clock, x, z):
    if (j == 0 or j == 2) and clock == 0:
        return "H"  # Independent left and right source splits.
    if j == 1 and clock == 3:
        return "H"  # Bob's inverse Bell read after his CNOT.
    word = ALICE[x] if j == 0 else CHARLIE[z] if j == 3 else ()
    if 2 <= clock < 2 + len(word):
        return word[clock - 2]
    return 0


def post_permutation(data, clocks, omit_source=False, cross_source=False):
    # Fixed order also defines all off-schedule clock configurations.
    if clocks[0] == 1:
        data = cnot(data, 0, 1)
    if clocks[2] == 1 and not omit_source:
        data = cnot(data, 2, 3)
    if clocks[1] == 2:
        data = cnot(data, 1, 2)
    if cross_source and clocks == (1, 1, 1, 1):
        data = cnot(data, 0, 2)
    return data


def edges(vertex, omit_source=False, remove_eighth_phases=False, cross_source=False):
    """All 16 outgoing arcs (destination, eighth-root exponent), no amplitudes."""
    x, z, clocks, data, dummy = vertex
    gates = [gate_at(j, clocks[j], x, z) for j in range(4)]
    if remove_eighth_phases:
        gates = [0 if gate in (1, 7) else gate for gate in gates]
    shifted = tuple((q + 1) % LENGTH for q in clocks)
    answer = []
    for branch in range(16):
        new_data, new_dummy, gain = data, dummy, 0
        for j, gate in enumerate(gates):
            output = bit(branch, j)
            if gate == "H":
                gain += 4 * bit(data, j) * output
                new_data = set_bit(new_data, j, output)
            else:
                gain += gate * bit(data, j) + 4 * bit(dummy, j) * output
                new_dummy = set_bit(new_dummy, j, output)
        new_data = post_permutation(new_data, clocks, omit_source, cross_source)
        answer.append(((x, z, shifted, new_data, new_dummy), gain % 8))
    return answer


def evolve(x, z, ticks=END_TICK, **controls):
    start = x, z, (0, 0, 0, 0), 0, 0
    state = {start: ONE}
    for _ in range(ticks):
        new = defaultdict(lambda: ZERO)
        for vertex, amplitude in state.items():
            for dest, exponent in edges(vertex, **controls):
                new[dest] = plus(new[dest], times_phase(amplitude, exponent))
        state = {v: a for v, a in new.items() if a != ZERO}
    return state


def probabilities(state, ticks):
    values = [(Fraction(0), Fraction(0)) for _ in range(16)]
    divisor = DEGREE ** ticks
    for (_, _, _, data, _), amplitude in state.items():
        pair = abs_square(amplitude)
        values[data] = real_add(values[data], (Fraction(pair[0], divisor), Fraction(pair[1], divisor)))
    return values


def target_probability(x, z, outcome):
    """Full ideal distribution, not postselected Bob correlations."""
    a, b1, b2, c = [bit(outcome, j) for j in range(4)]
    axis = {1: "Z", 2: "X", 3: "Y"}[x]
    first, second, sign = {
        1: ("Z", "X", 1), 2: ("Z", "X", -1),
        3: ("Z", "Y", 1), 4: ("Z", "Y", -1),
        5: ("X", "Y", 1), 6: ("X", "Y", -1),
    }[z]
    overlap = (1 if axis == first else sign if axis == second else 0)
    bell_sign = {"Z": (-1) ** b2, "X": (-1) ** b1,
                 "Y": -((-1) ** (b1 + b2))}[axis]
    # Correlation = bell_sign * overlap / sqrt(2).
    return Fraction(1, 16), Fraction(((-1) ** (a + c)) * bell_sign * overlap, 32)


def functional(distributions):
    correlations = {}
    for (x, z), values in distributions.items():
        for b1, b2 in product((0, 1), repeat=2):
            total = Fraction(0), Fraction(0)
            for a, c in product((0, 1), repeat=2):
                outcome = (a << 3) | (b1 << 2) | (b2 << 1) | c
                total = real_add(total, real_scale(values[outcome], (-1) ** (a + c)))
            correlations[x, z, b1, b2] = total
    contributions = {}
    for b1, b2 in product((0, 1), repeat=2):
        row = Fraction(0), Fraction(0)
        def add(x, z, coefficient):
            nonlocal row
            row = real_add(row, real_scale(correlations[x, z, b1, b2], coefficient))
        sZ, sX, sY = (-1)**b2, (-1)**b1, -((-1)**(b1+b2))
        for x, z, coefficient in [(1,1,sZ),(1,2,sZ),(2,1,sX),(2,2,-sX),
                                   (1,3,sZ),(1,4,sZ),(3,3,sY),(3,4,-sY),
                                   (2,5,sX),(2,6,sX),(3,5,sY),(3,6,-sY)]:
            add(x, z, coefficient)
        contributions[b1, b2] = row
    total = Fraction(0), Fraction(0)
    for row in contributions.values():
        total = real_add(total, row)
    return total, contributions


def gate_controls():
    root = (1 + sp.I) / sp.sqrt(2)
    H = sp.Matrix([[1, 1], [1, -1]]) / sp.sqrt(2)
    X = sp.Matrix([[0, 1], [1, 0]])
    Y = sp.Matrix([[0, -sp.I], [sp.I, 0]])
    Z = sp.diag(1, -1)
    def phase(e):
        return sp.diag(1, sp.simplify(root ** e))
    def matrix(word):
        value = sp.eye(2)
        for g in word:
            value = (H if g == "H" else phase(g)) * value
        return value.applyfunc(sp.simplify)
    require("Hadamard squared is identity", H * H == sp.eye(2))
    require("eighth root has order eight", sp.simplify(root**8) == 1 and all(sp.simplify(root**k) != 1 for k in range(1,8)))
    targets_A = {1: Z, 2: X, 3: Y}
    targets_C = {1:(Z+X)/sp.sqrt(2),2:(Z-X)/sp.sqrt(2),3:(Z+Y)/sp.sqrt(2),
                 4:(Z-Y)/sp.sqrt(2),5:(X+Y)/sp.sqrt(2),6:(X-Y)/sp.sqrt(2)}
    require("all three chronological Alice read words", all((matrix(word).H*Z*matrix(word)-targets_A[x]).applyfunc(sp.simplify) == sp.zeros(2) for x,word in ALICE.items()))
    require("all six chronological Charlie read words", all((matrix(word).H*Z*matrix(word)-targets_C[z]).applyfunc(sp.simplify) == sp.zeros(2) for z,word in CHARLIE.items()))
    local_cases = {gate_at(j, clock, x, z) for j,clock,x,z in product(range(4),range(7),range(1,4),range(1,7))}
    memberships = []
    for gate in local_cases:
        normalized = sp.kronecker_product(H, sp.eye(2)) if gate == "H" else sp.kronecker_product(phase(gate), H)
        gain_matrix = (sp.sqrt(2) * normalized).applyfunc(sp.simplify)
        degree_ok = all(sum(v != 0 for v in gain_matrix[:,j]) == 2 for j in range(4)) and all(sum(v != 0 for v in gain_matrix[j,:]) == 2 for j in range(4))
        root_ok = all(v == 0 or sp.simplify(v**8) == 1 for v in gain_matrix)
        memberships.append(degree_ok and root_ok and (gain_matrix.H*gain_matrix-2*sp.eye(4)).applyfunc(sp.simplify) == sp.zeros(4))
    require("every used local padded block has exact degree two and eighth-root gains", all(memberships), {"local_gate_types": sorted(map(str, local_cases))})
    unpadded = sp.diag(1, root)
    require("omitting required Hadamard padding fails degree-two normalization", unpadded.H*unpadded != 2*sp.eye(2))


def combinatorial_controls():
    clock_states = list(product(range(7), repeat=4))
    images = {tuple((q+1)%7 for q in clocks) for clocks in clock_states}
    require("full four-local-clock shift is a bijection", len(images) == len(clock_states) == 2401)
    # The three possible CNOT flags are independent; each ordered product is a permutation.
    permutations = []
    for left, right, bob in product((0,1), repeat=3):
        clocks = (1 if left else 0, 2 if bob else 0, 1 if right else 0, 0)
        permutations.append(len({post_permutation(d, clocks) for d in range(16)}) == 16)
    require("all eight post-layer CNOT products are permutations", all(permutations))
    # Actual outgoing arc rule on synchronized and deliberately unsynchronized layers.
    contexts = [(q,q,q,q) for q in range(7)] + [(1,2,1,5),(0,3,6,2),(6,0,1,4)]
    no_duplicates = all(len({dest for dest,e in edges((x,z,q,data,dummy))}) == 16
                        for x,z,q,data,dummy in product(range(1,4),range(1,7),contexts,range(16),range(16)))
    require("arc implementation has sixteen distinct outgoing endpoints in exercised layers", no_duplicates,
            {"contexts": len(contexts), "checked_columns": 18*len(contexts)*256,
             "universal_membership": "proved from local block, permutation and clock lemmas; this is an implementation control"})


def source_controls():
    target_data = {0,3,12,15}
    target_dummy = {0,2,8,10}
    expected = {(data,dummy): (4,0,0,0) for data,dummy in product(target_data,target_dummy)}
    all_sources = []
    for x,z in product(range(1,4),range(1,7)):
        state = evolve(x,z,ticks=2)
        require(f"source clocks are deterministic and local at x{x}z{z}", all(v[2] == (2,2,2,2) for v in state))
        all_sources.append({(v[3],v[4]):a for v,a in state.items()} == expected)
    require("all eighteen settings give exactly two independent Bell sources and product local auxiliaries", all(all_sources))
    require("independent Bell-pair and auxiliary norm is exactly one", sum(abs_square(a)[0] for a in expected.values()) == DEGREE**2)
    def rank_across_sources(state):
        matrix = sp.zeros(16)
        for (_,_,_,data,dummy),a in state.items():
            if a[1:] != (0,0,0):
                raise ValueError("rank control expected integral amplitudes")
            left = ((data >> 2) << 2) | (dummy >> 2)
            right = ((data & 3) << 2) | (dummy & 3)
            matrix[left,right] += a[0]
        return matrix.rank()
    require("source-cut Schmidt rank across complete left/right source factors is one", rank_across_sources(evolve(1,1,ticks=2)) == 1)
    crossed = rank_across_sources(evolve(1,1,ticks=2,cross_source=True))
    require("cross-source CNOT adverse control breaks source independence", crossed > 1, {"rank": crossed})


def main():
    started = time.monotonic()
    gate_controls()
    combinatorial_controls()
    source_controls()
    distributions = {}
    largest_support = 0
    for x,z in product(range(1,4),range(1,7)):
        state = evolve(x,z)
        largest_support = max(largest_support, len(state))
        require(f"every history reaches the declared end-clock tuple x{x}z{z}", all(v[2] == (6,6,6,6) for v in state))
        probs = probabilities(state,END_TICK)
        require(f"all sixteen end outcomes equal the ideal distribution x{x}z{z}", probs == [target_probability(x,z,d) for d in range(16)])
        norm = (Fraction(0),Fraction(0))
        for p in probs:
            norm = real_add(norm,p)
        require(f"complete unpostselected normalization x{x}z{z}", norm == (1,0))
        distributions[x,z] = probs
    bob_ok = True
    for values in distributions.values():
        for b1,b2 in product((0,1),repeat=2):
            marginal = (Fraction(0),Fraction(0))
            for a,c in product((0,1),repeat=2):
                marginal = real_add(marginal,values[(a<<3)|(b1<<2)|(b2<<1)|c])
            bob_ok &= marginal == (Fraction(1,4),0)
    require("every Bob outcome has probability one-quarter in every setting", bob_ok)
    total, contributions = functional(distributions)
    require("four unnormalized E3 contributions are 3sqrt2/2 each", all(v == (0,Fraction(3,2)) for v in contributions.values()))
    require("full network functional is exactly 6sqrt2", total == (0,6))
    require("multiplying by Bob probability twice fails ideal functional", real_scale(total,Fraction(1,4)) != (0,6))
    omitted = {(x,z):probabilities(evolve(x,z,omit_source=True),END_TICK) for x,z in product(range(1,4),range(1,7))}
    omitted_T,_ = functional(omitted)
    require("omitting the right source CNOT changes full ideal distribution and score", omitted != distributions and omitted_T != total)
    no_T = {(x,z):probabilities(evolve(x,z,remove_eighth_phases=True),END_TICK) for x,z in product(range(1,4),range(1,7))}
    no_T_score,_ = functional(no_T)
    require("removing eighth-root rotations changes full ideal distribution and score", no_T != distributions and no_T_score != total)
    output_rows = []
    for (x,z), values in sorted(distributions.items()):
        for outcome,value in enumerate(values):
            a,b1,b2,c = (bit(outcome,j) for j in range(4))
            output_rows.append({"x":x,"z":z,"a":1-2*a,"b1":b1,"b2":b2,"c":1-2*c,"p":real_json(value)})
    distribution_path = HERE / "all_288_probabilities.json"
    distribution_path.write_text(json.dumps(output_rows,indent=2)+"\n")
    result = {
        "status":"PASS", "checks":checks, "predicate_count":len(checks),
        "carrier":{"clock_lengths":[7,7,7,7],"data_qubits":4,"private_padding_qubits":4,
                   "external_settings":[3,6],"vertices_per_setting":7**4*2**8,"vertices_one_fixed_operator_all_settings":18*7**4*2**8,
                   "in_degree":DEGREE,"out_degree":DEGREE,"gain_roots":8,"end_tick":END_TICK,
                   "operator":"A=4U; A_dagger A=16 I by proved block construction",
                   "edge_definition":"edges(vertex), including every off-schedule clock tuple; settings are unchanged",
                   "clock_period_is_not_claimed_full_unitary_period":True},
        "alice_chronological_words":{str(k):list(v) for k,v in ALICE.items()},
        "charlie_chronological_words":{str(k):list(v) for k,v in CHARLIE.items()},
        "T":real_json(total),"T_b":{f"{b1}{b2}":real_json(v) for (b1,b2),v in contributions.items()},
        "adverse_scores":{"right_source_CNOT_omitted":real_json(omitted_T),"eighth_root_phases_removed":real_json(no_T_score)},
        "all_probability_entries":len(output_rows),"max_terminal_support_on_full_carrier":largest_support,
        "wall_seconds":round(time.monotonic()-started,3),
        "script_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "distribution_sha256":hashlib.sha256(distribution_path.read_bytes()).hexdigest(),
        "limits":["Square rule is stipulated, not derived.","Source factorization and measurement independence are explicit network premises.",
                  "This realizes the ideal complex distribution; comparison with real networks uses the separately reviewed Renou Proposition1.",
                  "No laboratory correspondence, minimality, connectedness, or exact full-unitary period is asserted.",
                  "Finite tests corroborate the general equal-degree clock proof; they do not replace it."],
    }
    (HERE/"results.json").write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({k:v for k,v in result.items() if k not in ("checks",)},indent=2))


if __name__ == "__main__":
    main()
