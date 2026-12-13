"""Exact controls for a balanced pair and a three-position counterexample."""
from sympy import I, Matrix, Rational as Q, eye, ones, sqrt, sympify, symbols


def trace_distance(a, b):
    eigenvalues = (a-b).eigenvals()
    return sum(abs(lam)*multiplicity for lam,multiplicity in eigenvalues.items())/2


def run():
    before = ones(2)/2
    examples = (0, 1, -1, I, -I, Q(3,5)+4*I/5, Q(3,5), -Q(3,5), (1+I)/2)
    for g in map(sympify, examples):
        phi = Matrix([g.conjugate(), sqrt(1-abs(g)**2)])
        first = Matrix([1,0])
        assert (phi.H*first)[0] == g
        d = trace_distance(before, Matrix([[1,g],[g.conjugate(),1]])/2)
        D = trace_distance(first*first.H, phi*phi.H)
        assert (d-abs(1-g)/2).simplify()==0
        assert (D**2-(1-abs(g)**2)).simplify()==0
        gap = (4*d*(1-d)-D**2).simplify()
        assert gap >= 0 and (gap==0) == (g.is_real is True)
    assert trace_distance(ones(3)/3,eye(3)/3)==Q(2,3)
    # With coordinates (-,+), the symmetric launch has bare coherence -i/2.
    a,b = symbols('a b', real=True)
    entry = -I*((a+I*b)-1)/2
    delta = Matrix([[0,entry],[entry.conjugate(),0]])
    real = Matrix([1,1])/sqrt(2)
    phased = Matrix([1,I])/sqrt(2)
    assert (real.H*delta*real)[0].expand() == b/2
    assert (phased.H*delta*phased)[0].expand() == (a-1)/2
    assert delta.applyfunc(lambda z: z.as_real_imag()[0].expand()) == Matrix([[0,b/2],[b/2,0]])
    print("Nine pure-tag controls; three orthogonal tags give global disturbance 2/3.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    run()
