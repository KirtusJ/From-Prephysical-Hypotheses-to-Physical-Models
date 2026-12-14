"""Fresh ACR15 finite network checks. No repository research code is imported.

Predicates are fixed in this file before execution. Construct every joint probability
from a four-qubit source ket and Bell projections, then evaluate Renou E3 with its
UNNORMALIZED joint correlators. Verify ideal distribution, the pinned 24th-root
witness, real-part and double-weighting adverse controls, and a conservative
rational majorant for the Appendix-G robustness criterion. This is not an SDP
certificate, a full search, a clock implementation, or an empirical experiment.
"""
from pathlib import Path
import hashlib
import itertools
import json
import sympy as s

OUT = Path(__file__).resolve().parent
I = s.I
r2 = s.sqrt(2)
eye = s.eye(2)
X = s.Matrix([[0, 1], [1, 0]])
Y = s.Matrix([[0, -I], [I, 0]])
Z = s.diag(1, -1)
H = (X + Z) / r2
T = s.diag(1, (1 + I) / r2)
checks = []


def simp(x):
    return s.simplify(s.expand_complex(x))


def same(a, b):
    if isinstance(a, s.MatrixBase):
        return all(simp(x) == 0 for x in a - b)
    return simp(a - b) == 0


def check(name, predicate):
    ok = bool(predicate)
    checks.append({"name": name, "pass": ok})
    if not ok:
        (OUT / "failed_checks.json").write_text(json.dumps(checks, indent=2) + "\n")
        raise RuntimeError(name)


def tensor(*values):
    return s.kronecker_product(*values)


e0, e1 = s.eye(2)[:, 0], s.eye(2)[:, 1]
phip = (tensor(e0, e0) + tensor(e1, e1)) / r2
# Paper labels: 00=phi+, 01=psi+, 10=phi-, 11=psi-.
bells = [
    phip,
    (tensor(e1, e0) + tensor(e0, e1)) / r2,
    (tensor(e0, e0) - tensor(e1, e1)) / r2,
    (tensor(e1, e0) - tensor(e0, e1)) / r2,
]
labels = list(itertools.product((0, 1), repeat=2))


def conditional_kets(VA, VC):
    # Source cut is AB1 | B2C. No setting enters either source.
    left = tensor(VA, eye) * phip
    right = tensor(eye, VC) * phip
    state = tensor(left, right)
    conditional = []
    for beta in bells:
        ket = s.zeros(4, 1)
        for a, c in itertools.product((0, 1), repeat=2):
            ket[2 * a + c] = simp(sum(
                s.conjugate(beta[2 * b1 + b2]) * state[8 * a + 4 * b1 + 2 * b2 + c]
                for b1, b2 in labels
            ))
        conditional.append(ket)
    return state, conditional


def scores_from_correlators(corr):
    values = []
    for b, (b1, b2) in enumerate(labels):
        c = corr[b]
        val = ((-1) ** b2) * (c[0, 0] + c[0, 1] + c[0, 2] + c[0, 3])
        val += ((-1) ** b1) * (c[1, 0] - c[1, 1] + c[1, 4] + c[1, 5])
        val -= ((-1) ** (b1 + b2)) * (c[2, 2] - c[2, 3] + c[2, 4] - c[2, 5])
        values.append(simp(val))
    return values


def joint_records(conditional, alice, charlie):
    records = {}
    corr = [s.zeros(3, 6) for _ in labels]
    for x, z in itertools.product(range(3), range(6)):
        for b, ket in enumerate(conditional):
            for a, c in itertools.product((-1, 1), repeat=2):
                effect = tensor((eye + a * alice[x]) / 2, (eye + c * charlie[z]) / 2)
                p = simp((ket.H * effect * ket)[0])
                records[x, z, b, a, c] = p
                corr[b][x, z] += a * c * p
    return records, [matrix.applyfunc(simp) for matrix in corr]


ideal_A = [Z, X, Y]
ideal_C = [(Z + X) / r2, (Z - X) / r2,
           (Z + Y) / r2, (Z - Y) / r2,
           (X + Y) / r2, (X - Y) / r2]
psi, cond = conditional_kets(eye, eye)
check("source_is_exact_product_of_two_normalized_bell_kets", same(psi, tensor(phip, phip)) and same((psi.H * psi)[0], 1))
check("all_four_unconditional_bob_weights_are_quarter", all(same((v.H * v)[0], s.Rational(1, 4)) for v in cond))
prob, corr = joint_records(cond, ideal_A, ideal_C)
check("all_288_joint_probabilities_are_real_nonnegative", len(prob) == 288 and all(v.is_real and v.is_nonnegative for v in prob.values()))
check("every_setting_pair_normalizes_without_postselection", all(same(sum(v for key, v in prob.items() if key[:2] == (x, z)), 1) for x, z in itertools.product(range(3), range(6))))
check("bob_marginals_independent_of_both_settings", all(same(sum(v for key, v in prob.items() if key[:3] == (x, z, b)), s.Rational(1, 4)) for x, z, b in itertools.product(range(3), range(6), range(4))))
check("alice_marginal_unbiased_for_all_settings", all(same(sum(v for key, v in prob.items() if key[:2] == (x, z) and key[3] == a), s.Rational(1, 2)) for x, z, a in itertools.product(range(3), range(6), (-1, 1))))
check("charlie_marginal_unbiased_for_all_settings", all(same(sum(v for key, v in prob.items() if key[:2] == (x, z) and key[4] == c), s.Rational(1, 2)) for x, z, c in itertools.product(range(3), range(6), (-1, 1))))
Tb = scores_from_correlators(corr)
check("each_bell_label_has_unnormalized_score_3sqrt2_over2", all(same(v, 3 * r2 / 2) for v in Tb))
check("ideal_full_functional_is_6sqrt2", same(sum(Tb), 6 * r2))
double_weighted = simp(sum(Tb) / 4)
check("double_probability_weight_control_changes_functional", same(double_weighted, 3 * r2 / 2) and not same(double_weighted, 6 * r2))
real_A = [m.applyfunc(s.re) for m in ideal_A]
real_C = [m.applyfunc(s.re) for m in ideal_C]
_, real_corr = joint_records(cond, real_A, real_C)
real_score = simp(sum(scores_from_correlators(real_corr)))
check("taking_real_parts_of_all_local_effects_loses_ideal_score", same(real_score, 4 * r2))

# Pinned 24th-root source family. Discover discrete choices by floating evaluation,
# but certify every chosen maximum with exact algebraic inequalities afterward.
_, cond24 = conditional_kets(H, H * T)
A24 = [X, Z, Y]
candidates = [Z, -Z, s.zeros(2)] + [s.cos(s.pi * k / 12) * X + s.sin(s.pi * k / 12) * Y for k in range(24)]
chosen = []
all_exact_maxima = True
for z in range(6):
    candidates_values = []
    for C in candidates:
        trial = [s.zeros(6, 3) for _ in labels]
        small_corr = [s.zeros(3, 6) for _ in labels]
        for b, ket in enumerate(cond24):
            for x, A in enumerate(A24):
                small_corr[b][x, z] = simp((ket.H * tensor(A, C) * ket)[0])
        candidates_values.append(simp(sum(scores_from_correlators(small_corr))))
    winner = max(range(len(candidates_values)), key=lambda n: float(candidates_values[n].evalf(25)))
    chosen.append(winner)
    all_exact_maxima &= all(simp(candidates_values[winner] - v).is_nonnegative for v in candidates_values)
check("24th_root_each_chosen_read_is_exact_discrete_maximum", all_exact_maxima)
prob24, corr24 = joint_records(cond24, A24, [candidates[i] for i in chosen])
score24 = simp(sum(scores_from_correlators(corr24)))
target24 = s.sqrt(30 + 12 * s.sqrt(6))
check("24th_root_witness_score_squared_exact", same(score24 ** 2, 30 + 12 * s.sqrt(6)) and score24.is_positive)
check("24th_root_witness_probabilities_are_normalized", all(same(sum(v for key, v in prob24.items() if key[:2] == (x, z)), 1) for x, z in itertools.product(range(3), range(6))))
decimal_bound = s.Rational(76605, 10000)
c0 = decimal_bound ** 2 - 30
check("24th_root_exceeds_reported_decimal_by_integer_comparison", c0 > 0 and c0 ** 2 < 864)

# Conservative Appendix-G robust sufficient case. Lemma 1 uses e1=sqrt(sqrt2 e),
# e2=(15+13sqrt2)e1; Lemma 2 uses a=(3+sqrt2)e1. G31+G33 <1 is sufficient.
e = s.Rational(1, 10 ** 6)
upper_e1 = s.Rational(3, 2500)
upper_a = s.Rational(27, 5000)
upper_e2 = s.Rational(207, 5000)
check("rational_majorants_for_sqrt2_and_fourthroot2", s.Rational(3, 2) ** 2 > 2 and s.Rational(6, 5) ** 4 > 2)
check("robust_overlap_lower_bound_remains_positive", 1 - (upper_a + upper_e2 ** 2) / 2 > 0)
radicand_upper = (1 + upper_a / 2) ** 2 - (1 - (upper_a + upper_e2 ** 2) / 2) ** 2
check("G31_majorant_below_9_over40", 0 < radicand_upper < s.Rational(9, 80) ** 2)
g33_upper = s.Rational(23, 2) * upper_e1 + 4 * (1 + upper_a) * e
check("G33_majorant_below_7_over500", g33_upper < s.Rational(7, 500))
check("analytic_robust_error_sum_below_one", s.Rational(9, 40) + s.Rational(7, 500) == s.Rational(239, 1000) < 1)

# Real locally invisible source correlation: no local symmetric-product read can
# distinguish this state from I/4, though it is not a product or real separable.
J = s.Matrix([[0, -1], [1, 0]])
omega = (s.eye(4) - tensor(J, J)) / 4
check("shared_real_flag_state_is_positive_trace_one", same(s.trace(omega), 1) and sorted(omega.eigenvals().keys()) == [0, s.Rational(1, 2)])
basis = [eye, X, Z]
check("all_real_local_symmetric_product_effects_miss_flag_correlation", all(same(s.trace((omega - s.eye(4)/4) * tensor(A, C)), 0) for A, C in itertools.product(basis, repeat=2)))
check("shared_real_flag_is_not_product_of_its_marginals", not same(omega, s.eye(4) / 4))
check("joint_read_detects_shared_real_flag", same(s.trace(omega * tensor(J, J)), -1))

result = {
    "status": "PASS", "predicates": len(checks), "checks": checks,
    "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    "ideal": {"joint_probabilities": len(prob), "bob_weights": ["1/4"] * 4,
              "Tb": [str(v) for v in Tb], "T": str(simp(sum(Tb))),
              "double_weighted_control": str(double_weighted), "all_real_effects_control": str(real_score)},
    "24th_root": {"charlie_candidate_indices": chosen, "T_expression": str(score24),
                   "T_squared": str(simp(score24 ** 2)), "T_decimal": str(score24.evalf(25)),
                   "reported_bound_comparison": "Exact score comparison only; SDP upper bound not validated"},
    "robustness": {"epsilon": str(e), "G31_bound": "9/40", "G33_bound": "7/500",
                   "sum_bound": "239/1000", "radicand_upper": str(radicand_upper),
                   "G33_upper": str(g33_upper),
                   "scope": "Invokes inspected source Lemmas 1-2 and G31/G33; per-Bob outcome conditions, not total-score-only threshold"},
    "provenance": "Fresh exact finite matrices and rational arithmetic; no author/repository code imported; same-family source-aware audit"
}
(OUT / "checks.json").write_text(json.dumps(result, indent=2) + "\n")
(OUT / "ideal_joint_probabilities.json").write_text(json.dumps({','.join(map(str,k)): str(v) for k,v in prob.items()}, indent=2) + "\n")
print(json.dumps({"status": result['status'], "predicates": len(checks), "ideal_T": result['ideal']['T'], "T24": result['24th_root']['T_decimal'], "charlie_indices": chosen, "robust_sum_bound": "0.239"}))
