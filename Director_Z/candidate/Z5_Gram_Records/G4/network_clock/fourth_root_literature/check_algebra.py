"""Exact scope checks for the incoming fourth-root literature note.

Uses SymPy for finite matrix and polynomial identities.  These identities do
not certify a literature theorem or a laboratory premise.  In particular, an
irrational eigenphase proves infinite order, not gate-set universality.
"""
import json
from pathlib import Path
import sympy as s


def zero_matrix(m):
    return all(s.simplify(e) == 0 for e in m)


checks = {}
H = s.Matrix([[1, 1], [1, -1]]) / s.sqrt(2)
CS = s.diag(1, 1, 1, s.I)
U = (s.kronecker_product(H, H) * CS) ** 2
x = s.symbols("x")
target = (x - 1) ** 2 * (x**2 - s.Rational(3, 2) * s.I * x - 1)
checks["eigenphase_characteristic_polynomial"] = s.expand(U.charpoly(x).as_expr() - target) == 0
checks["eigenphase_trace_nonintegral_gaussian"] = s.simplify(s.trace(U) - (2 + s.Rational(3, 2) * s.I)) == 0
mu = (s.sqrt(7) + 3 * s.I) / 4
checks["eigenphase_unit_modulus"] = s.simplify(mu * s.conjugate(mu) - 1) == 0
checks["eigenphase_nonintegral_sine_identity"] = s.simplify((mu - 1 / mu) / s.I - s.Rational(3, 2)) == 0
checks["eigenphase_finite_order_control"] = U**2 != s.eye(4)

# The flag map used in PRL136240202, Eq.(1), in data-first order.
# T(O) = Re(O) tensor I + Im(O) tensor J; every such effect commutes
# with flag rotations, irrespective of whether the matrices are PSD.
a, b, c, d, r, t, p, q = s.symbols("a b c d r t p q", real=True)
J = s.Matrix([[0, -1], [1, 0]])
R = r * s.eye(2) + t * J
O_re = s.Matrix([[a, c], [c, b]])
O_im = s.Matrix([[0, -d], [d, 0]])
T_O = s.kronecker_product(O_re, s.eye(2)) + s.kronecker_product(O_im, J)
R_flag = s.kronecker_product(s.eye(2), R)
checks["allowed_effect_commutes_with_flag_rotation"] = zero_matrix(T_O * R_flag - R_flag * T_O)
psi_real = s.Matrix([p, 0, q, 0])
phase_mapped = s.Matrix([r*p, t*p, r*q, t*q])
checks["phase_representatives_related_by_flag_rotation"] = zero_matrix(R_flag * psi_real - phase_mapped)
diff = s.expand((phase_mapped.T*T_O*phase_mapped)[0] - (r*r+t*t)*(psi_real.T*T_O*psi_real)[0])
checks["same_allowed_effect_predictions_when_rotation_unit"] = diff == 0
unallowed_flag_effect = s.kronecker_product(s.eye(2), s.diag(1, 0))
checks["unallowed_direct_flag_read_control"] = not zero_matrix(unallowed_flag_effect*R_flag - R_flag*unallowed_flag_effect)

m, n = s.symbols("m n", real=True)
omega = (-1+s.sqrt(3)*s.I)/2
checks["gaussian_norm_integer_polynomial"] = s.expand((m+n*s.I)*(m-n*s.I)) == m*m+n*n
checks["eisenstein_norm_integer_polynomial"] = s.simplify((m+n*omega)*(m+n*s.conjugate(omega)) - (m*m-m*n+n*n)) == 0
checks["eighth_root_rationality_countercontrol"] = s.simplify((1+(1+s.I)/s.sqrt(2))*(1+(1-s.I)/s.sqrt(2))-(2+s.sqrt(2))) == 0

out = {
    "all_pass": all(checks.values()),
    "checks": checks,
    "eigenphase_charpoly": str(s.factor(target)),
    "nontrivial_eigenvalues": [str(mu), str((-s.sqrt(7)+3*s.I)/4)],
    "angle_over_pi": str(s.N(s.asin(s.Rational(3,4))/s.pi, 50)),
    "scope": "Exact algebra only. Infinite order is not universality. Finite-read rationality also requires a sharp start, integer normalization degree and an ordinary vertex/coarse-grained square read.",
}
Path(__file__).with_name("algebra_results.json").write_text(json.dumps(out, indent=2)+"\n")
print(json.dumps(out, indent=2))
assert out["all_pass"]
