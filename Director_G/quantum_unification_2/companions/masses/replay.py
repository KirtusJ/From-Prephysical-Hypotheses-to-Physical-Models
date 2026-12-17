"""Replay the rational calculations independently of the guest evaluator."""

import json
import operator
import re
from fractions import Fraction as Q
from hashlib import sha256
from pathlib import Path

PLAN = ("Indices Again Solve AllA Reindex Recompute Rates RestoreRates "
        "NewIndex Determ Extra SaveC New4 LightStart LightFix").split()
OP = {"+": operator.add, "-": operator.sub, "*": operator.mul,
      "/": operator.truediv, "eq": operator.eq, "lt": operator.lt}
HOME = Path(__file__).resolve().parent


def require(x, why):
    if not x:
        raise ValueError(why)


def solve(expr, bank):
    stack = []
    for t in expr:
        if t in OP:
            require(len(stack) >= 2, "underflow")
            y = stack.pop()
            x = stack.pop()
            z = Q(OP[t](x, y))
        elif t == "sq":
            require(stack, "square")
            z = stack.pop()**2
        elif t in bank:
            z = bank[t]
        else:
            require(re.fullmatch(r"-?[0-9]+", t), "unknown input")
            z = Q(int(t))
        require(max(abs(z.numerator), z.denominator) <= 10**9, "register range")
        stack.append(z)
    require(len(stack) == 1, "excess input")
    return stack[0]


def show(bank):
    return "".join(f"{a}={z.numerator}/{z.denominator}\n" for a, z in bank.items()) or "-\n"


def replay(data):
    require(set(data) == set(PLAN), "operation set")
    bank = {}
    n = 0
    for name in PLAN:
        row = data[name]
        require(set(row) == {"sent", "kind", "received", "expected", "compared"}, "entry")
        require(row["compared"] is True, "comparison")
        if row["kind"] == "EVAL":
            out = {}
            cmd = row["sent"].splitlines()
            require(0 < len(cmd) <= 20, "lines")
            for line in cmd:
                op, k, *expr = line.split()
                require(op == "EVAL" and re.fullmatch("[A-Z]", k) and k not in bank, "destination")
                require(len(expr) <= 72, "input length")
                out[k] = bank[k] = solve(expr, bank)
                n += 1
        else:
            kind = row["kind"]
            require(kind in ("CLEAR", "BANK") and row["sent"] == kind + "\n", "command")
            if kind == "CLEAR":
                bank.clear()
            out = dict(sorted(bank.items()))
        result = show(out)
        require(result == row["received"], "algebra " + name)
        require(sha256(result.encode()).hexdigest() == row["expected"], "digest " + name)
        if name == "AllA":
            require(bank["J"] == Q(34589, 9650) and bank["V"] == Q(9467, 2200), "first scales")
        if name == "RestoreRates":
            require(bank["L"] == Q(26, 5) and bank["M"] == Q(26, 5), "differences")
        if name == "LightFix":
            require(bank["K"] > Q(17, 4) and bank["B"] > 9, "double ratio")
    require(n == 97, "total")
    print(n, "calculations in four banks agree")


if __name__ == "__main__":
    replay(json.loads((HOME/"Registers.json").read_bytes()))
