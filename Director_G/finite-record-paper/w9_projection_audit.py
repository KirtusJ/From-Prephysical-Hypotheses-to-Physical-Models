"""Compare every projected totalizer clause block with its signed integer equation."""

from collections import Counter, defaultdict
from functools import cache
from pathlib import Path
import sys
import hashlib
from itertools import product
from math import comb
from w8_walk_equations import check_walk_equations
from w8_cardinality_audit import check_merge_flags


def check_equation(weights, clauses):
    # The two terminal nodes stand for constant false and true.
    variables = {var: index for index, var in enumerate(weights)}
    nodes = [(len(weights), 0, 0), (len(weights), 1, 1)]

    @cache
    def node(index, low, high):
        if low == high:
            return low
        nodes.append((index, low, high))
        return len(nodes) - 1

    @cache
    def negate(a):
        if a < 2:
            return 1 - a
        i, lo, hi = nodes[a]
        return node(i, negate(lo), negate(hi))

    @cache
    def either(a, b):
        if a == 1 or b == 1:
            return 1
        if a == 0 or a == b:
            return b
        if b == 0:
            return a
        i = min(nodes[a][0], nodes[b][0])
        al, ah = nodes[a][1:] if nodes[a][0] == i else (a, a)
        bl, bh = nodes[b][1:] if nodes[b][0] == i else (b, b)
        return node(i, either(al, bl), either(ah, bh))

    def both(a, b):
        return negate(either(negate(a), negate(b)))

    # Conditional on the inputs, all clauses are Horn over the auxiliary
    # variables. The definite clauses force a least assignment. The clauses
    # without a positive auxiliary accept some extension iff they accept it.
    rules = defaultdict(list)
    residual = []
    for clause in clauses:
        heads = [lit for lit in clause if lit > 0 and lit not in variables]
        assert len(heads) <= 1
        if heads:
            (head,) = heads
            rules[head].append([-lit for lit in clause if lit != head])
        else:
            residual.append(clause)

    @cache
    def literal(lit):
        if lit < 0:
            return negate(literal(-lit))
        if lit in variables:
            return node(variables[lit], 0, 1)
        value = 0
        for rule in rules[lit]:
            term = 1
            for arg in rule:
                term = both(term, literal(arg))
            value = either(value, term)
        return value

    projected = 1
    for clause in residual:
        result = 0
        for lit in clause:
            result = either(result, literal(lit))
        projected = both(projected, result)

    coeff = list(weights.values())

    @cache
    def target(i, s):
        if i == len(coeff):
            return int(s == 0)
        return node(i, target(i + 1, s), target(i + 1, s + coeff[i]))

    assert projected == target(0, 0)
    for func in (target, literal, either, negate, node):
        func.cache_clear()


def check_lex_order(data, clauses):
    """Project each comparator onto the input rows using its two-state automaton."""
    pos = 0
    bits = data["kap"]
    allocated = {v for row in bits for v in row}
    for j in range(data["Bb"] - 1):
        previous = None
        # The first component is the true order of the input prefix. The
        # second is the set of all prefix markers compatible with its CNF.
        states = {(0, frozenset({True}))}
        for row in bits:
            left, right = row[j : j + 2]
            block = clauses[pos : pos + 3]
            pos += 3
            (marker,) = {abs(v) for c in block for v in c} - allocated
            allowed = {left, right, previous, marker}
            assert all(abs(v) in allowed for c in block for v in c)
            allocated.add(marker)
            following = set()
            for order, choices in states:
                for a, b in product((0, 1), repeat=2):
                    new_order = order or a - b
                    compatible = set()
                    for old, new in product(choices, (False, True)):
                        values = {left: a, right: b, previous: old, marker: new}
                        if all(
                            any(bool(values[abs(v)]) == (v > 0) for v in c)
                            for c in block
                        ):
                            compatible.add(new)
                    assert bool(compatible) == (new_order >= 0)
                    following.add((new_order, frozenset(compatible)))
            previous, states = marker, following
    assert pos == len(clauses)


def check_vertex_witness(data):
    """Test the explicit six-bit construction before summing over the final rail."""
    histories = data["H"]
    tags = data["et"]
    assert len(histories) == len(tags) == 512
    assert all(0 <= tag < 64 for tag in tags)
    residuals = Counter()
    for i, j, _, (_, phase) in data["pairs"]:
        if tags[i] == tags[j]:
            left, right = histories[i], histories[j]
            assert left["end"] == right["end"]
            residuals[left["end"], phase] += left["sg"] * right["sg"]
    assert not any(residuals.values())
    counts = Counter(history["end"] for history in histories)
    for j in range(10):
        for rail in (-1, 1):
            prefix_rights = j - int(rail == 1)
            expected = comb(8, prefix_rights) if 0 <= prefix_rights <= 8 else 0
            assert counts[2 * j - 9, rail] == expected
    print("Six-bit construction passes the integer test at every final vertex.")


def main(encoder):
    global_data = {}
    source = Path(encoder).read_text().partition("with Cadical153(")[0]
    marker = "for key, coef in EQ.items():"
    assert source.count(marker) == 1
    source = source.replace("m = {}", "lex_end=len(clauses)\nm = {}")
    source = source.replace(
        marker, "offsets=[]\n" + marker + "\n    offsets.append(len(clauses))"
    )
    sys.argv = [encoder, "9", "5", "unused-file", "lex"]
    exec(source, global_data)
    clauses = global_data["clauses"]
    pool = global_data["pool"]
    sig = hashlib.sha256(f"p cnf {pool.top} {len(clauses)}\n".encode())
    for clause in clauses:
        sig.update((" ".join(map(str, clause)) + " 0\n").encode())
    assert (
        sig.hexdigest()
        == "bef301fc3e3acae26b858f5c64108aa307c5b6d7a313382285455316dde4c157"
    )
    offsets = global_data["offsets"] + [len(clauses)]
    check_walk_equations(global_data)
    check_vertex_witness(global_data)
    lex_end = global_data["lex_end"]
    inputs = {v for row in global_data["kap"] for v in row}
    lex_aux = {abs(v) for c in clauses[:lex_end] for v in c} - inputs
    assert lex_aux.isdisjoint(abs(v) for c in clauses[lex_end:] for v in c)
    check_lex_order(global_data, clauses[:lex_end])
    check_merge_flags(global_data, clauses[lex_end : offsets[0]])
    allocated = {abs(l) for c in clauses[: offsets[0]] for l in c}
    total = 0
    for i, terms in enumerate(global_data["EQ"].values()):
        weights = {global_data["m"][k]: w for k, w in terms.items() if w}
        row = clauses[offsets[i] : offsets[i + 1]]
        aux = {abs(l) for c in row for l in c} - weights.keys()
        assert not (allocated & aux)
        allocated.update(aux)
        check_equation(weights, row)
        total += 1 << len(weights)
    print(
        f"All {len(offsets) - 1} projected clause blocks equal their integer predicates ({total} local assignments counted across blocks)."
    )


if __name__ == "__main__":
    main(sys.argv[1])
