"""Exact identities used by the audit-derived conservative network bound.

This checks finite polynomial equalities, not the theorem's analytic norm and
source-factorization premises. Cross-party commutation and dichotomic squares
are declared relations; there is no assumed commutation within a party.
"""
from collections import defaultdict
from pathlib import Path
import hashlib
import json
import sympy as sp

HERE = Path(__file__).resolve().parent
rt = sp.sqrt(2)

def reduced(word):
    stack = []
    for letter in word:
        if stack and stack[-1] == letter:
            stack.pop()
        else:
            stack.append(letter)
    return "".join(stack)

def clean(poly):
    return {k: sp.simplify(v) for k, v in poly.items() if sp.simplify(v) != 0}

def add(*polys):
    result = defaultdict(lambda: sp.Integer(0))
    for p in polys:
        for key, value in p.items():
            result[key] += value
    return clean(result)

def scale(p, c):
    return clean({key: c*value for key, value in p.items()})

def mul(p, q):
    result = defaultdict(lambda: sp.Integer(0))
    for (al, cl), v in p.items():
        for (ar, cr), w in q.items():
            result[reduced(al+ar), reduced(cl+cr)] += v*w
    return clean(result)

def sq(p):
    return mul(p, p)

I = {("", ""): sp.Integer(1)}
A = {("A", ""): sp.Integer(1)}
B = {("B", ""): sp.Integer(1)}
C = {("", "C"): sp.Integer(1)}
D = {("", "D"): sp.Integer(1)}
F = scale(add(C, D), 1/rt)
G = scale(add(C, scale(D, -1)), 1/rt)
rA = add(A, scale(F, -1))
rB = add(B, scale(G, -1))
checks = []

def require(name, condition):
    checks.append({"name": name, "pass": bool(condition)})
    assert condition, name

require("within-party noncommutation retained", mul(A, B) != mul(B, A))
require("cross-party commutation declared", mul(A, C) == mul(C, A))
require("F_squared_plus_G_squared", add(sq(F), sq(G)) == scale(I, 2))
require("F_G_anticommutation", add(mul(F, G), mul(G, F)) == {})
lhs = add(scale(I, 2*rt), scale(add(mul(A, F), mul(B, G)), -rt))
rhs = scale(add(sq(rA), sq(rB)), 1/rt)
require("pair_CHSH_SOS_identity", lhs == rhs)
anti = add(mul(A, B), mul(B, A))
residual_form = add(mul(add(A, F), rB), mul(add(B, G), rA))
require("anticommutator_residual_identity", anti == residual_form)
require("wrong_residual_sign_detected", anti != add(mul(add(A, F), rB), scale(mul(add(B, G), rA), -1)))

# This triple identity is in the free algebra, even without involution relations.
X, Y, Z = sp.symbols("X Y Z", commutative=False)
triple_rhs = (X*Y+Y*X)*Z - Y*(X*Z+Z*X) + (Y*Z+Z*Y)*X
require("free_noncommutative_triple_identity", sp.expand(X*Y*Z+Z*Y*X-triple_rhs) == 0)
require("wrong_triple_middle_sign_detected", sp.expand(X*Y*Z+Z*Y*X-(triple_rhs+2*Y*(X*Z+Z*X))) != 0)

a = 2*(1+rt)
r = (2*(rt*a+2)+a)/2
q = 2+rt+1
constant = 2*r+q
require("transport_and_product_constants", sp.simplify(r-(7+3*rt)) == 0 and sp.simplify(constant-(17+7*rt)) == 0)
require("gap_denominator_identity", sp.simplify(rt*constant**2-(476+387*rt)) == 0)
# sqrt(2)<3/2 gives denominator<2113/2=1056.5<1100.
require("rational_positive_gap_bound", sp.Rational(476)+387*sp.Rational(3,2) < 1100)

result = {
    "status": "PASS", "checks": checks, "predicate_count": len(checks),
    "scope": "Exact finite symbolic equalities and scalar constants only; norm inequalities and unconditional real separability are proved in analytic_network_bound.md",
    "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
}
(HERE / "bound_algebra.json").write_text(json.dumps(result, indent=2)+"\n")
print(json.dumps(result, indent=2))
