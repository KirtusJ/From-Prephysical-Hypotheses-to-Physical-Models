"""Exact controls for finite recurrence versus finite period.

The all-time nonreturn proof is in proof.md; finite iterates do not prove it.
Predicates are declared before execution. This checker uses only SymPy exact
arithmetic for decisions and refuses -O. It does not overwrite result files.
"""
import argparse
import json
from pathlib import Path
import sympy as s

def main():
    if not __debug__:
        raise SystemExit('Assertions must be enabled')
    ap=argparse.ArgumentParser(); ap.add_argument('output'); args=ap.parse_args()
    z=(1+s.I)/s.sqrt(2)
    H=s.Matrix([[1,1],[1,-1]])/s.sqrt(2)
    U=H*s.diag(1,z)
    simp=lambda m: m.applyfunc(s.simplify)
    q=s.simplify(s.trace(U)**2/U.det())
    x=s.Symbol('x')
    p=s.Poly(2*x*x-4*x+1,x,domain=s.QQ)
    checks={
        'unitarity':simp(U.H*U)==s.eye(2),
        'allowed_eighth_root_gains':all(s.simplify((s.sqrt(2)*a)**8-1)==0 for a in U),
        'two_nonzero_arcs_each_column':all(sum(U[i,j]!=0 for i in range(2))==2 for j in range(2)),
        'projective_trace_invariant':s.simplify(q-(1-s.sqrt(2)/2))==0,
        'minimal_polynomial_zero':s.simplify(p.as_expr().subs(x,q))==0,
        'minimal_polynomial_irreducible':p.is_irreducible,
        'monic_minimal_polynomial_not_integral':p.monic().all_coeffs()==[1,-2,s.Rational(1,2)],
        'distinct_eigenvalues':s.simplify(s.trace(U)**2-4*U.det())!=0,
        'sharp_start_not_eigenvector':U[1,0]!=0,
        'finite_period_positive_control':simp(H**2)==s.eye(2),
    }
    # This is a diagnostic finite prefix only. The all-time proof uses algebraic integrality.
    v=s.Matrix([1,0]); diagnostic=[]
    for n in range(1,17):
        v=simp(U*v)
        diagnostic.append({'tick':n,'exact_return':v[1]==0})
    checks['first_sixteen_no_exact_return']=not any(r['exact_return'] for r in diagnostic)
    result={'claim':'Finite constant-modulus root-of-unity gains need not give an exact finite period.',
            'checks':checks,'all_pass':all(checks.values()),'finite_prefix':diagnostic,
            'q':str(q),'minimal_polynomial':str(p.as_expr()),
            'limits':'The finite prefix is not used for the universal quantifier; no record-lifetime or laboratory claim.'}
    with Path(args.output).open('x') as f: json.dump(result,f,indent=2);f.write('\n')
    print(json.dumps({'checks':len(checks),'all_pass':result['all_pass']},sort_keys=True))
    if not result['all_pass']:raise SystemExit(1)

if __name__=='__main__': main()
