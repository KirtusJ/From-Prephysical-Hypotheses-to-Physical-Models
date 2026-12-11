"""Check the finite-bias reconstruction and the two-site comparator.

Run with ordinary Python (assertions enabled), SymPy, NumPy and SciPy.
"""
from fractions import Fraction as F
from itertools import product
from math import ceil, isqrt, log, prod

import numpy as np
import sympy as sp
from scipy.linalg import expm
from scipy.optimize import linprog


def rational_sqrt(x):
    if x <= 0:
        raise ValueError("An edge ratio requires two positive susceptibilities")
    y = F(isqrt(x.numerator), isqrt(x.denominator))
    assert y*y == x
    return y


def class_data(law, t):
    """Direct sums over the unknown microstates, used only to generate mock measurements."""
    observations, masses = {}, {}
    for sign in law:
        row = {s: p*prod(1+t*a*b for a,b in zip(sign,s)) for s,p in law.items()}
        total = sum(row.values())
        masses[sign] = total/len(law)
        for j in range(len(sign)):
            mean = sum(w*s[j] for s,w in row.items())/total
            observations[sign,j] = 1-mean**2
    return observations, masses


def infer(signs, readings, t, reverse):
    """Use only diagonal slope readings, including no measured mean or partition sum."""
    relative = {signs[0]: F(1)}
    for sign in signs[1:]:
        candidates = [j for j,v in enumerate(sign) if v==1]
        j = candidates[-1] if reverse else candidates[0]
        parent = sign[:j]+(-1,)+sign[j+1:]
        if readings[sign,j] <= 0 or readings[parent,j] <= 0:
            raise ValueError("Selected edge has a frozen spin")
        relative[sign] = relative[parent]*rational_sqrt(readings[parent,j]/readings[sign,j])
    mass = {s:v/sum(relative.values()) for s,v in relative.items()}
    n = len(signs[0])
    moments = {}
    for subset in product((0,1), repeat=n):
        def parity(s):
            return prod(v for v,selected in zip(s,subset) if selected)
        moments[subset] = sum(p*parity(s) for s,p in mass.items())/t**sum(subset)
    law = {s:sum(m*prod(v for v,bit in zip(s,k) if bit) for k,m in moments.items())/2**n for s in signs}
    return law,mass


def classical_checks():
    count = 0
    for n in range(1,6):
        states = list(product((-1,1),repeat=n))
        t = F(1,2)
        # Index- and parity-dependent weights break exchange and global sign symmetries.
        for kind in range(3):
            weights = [(i+1)**2+3*(prod(s)+1) if kind==0 else
                       (2+prod(s) if kind==1 else 1) for i,s in enumerate(states)]
            law = {s:F(w,sum(weights)) for s,w in zip(states,weights)}
            measured,direct = class_data(law,t)
            for order in (False,True):
                recovered,observed_mass = infer(states,measured,t,order)
                assert recovered==law and observed_mass==direct
            for s in states:
                for j in range(n):
                    other=s[:j]+(-s[j],)+s[j+1:]
                    assert measured[s,j]*direct[s]**2==measured[other,j]*direct[other]**2
            if n<=3:
                kernel=sp.Matrix([[prod(1+t*a*b for a,b in zip(u,v))/2**n for v in states] for u in states])
                assert kernel.inv()*sp.Matrix(list(direct.values()))==sp.Matrix(list(law.values()))
            count+=1
        plus={s:(1+F(1,2)*prod(s))/2**n for s in states}
        minus={s:(1-F(1,2)*prod(s))/2**n for s in states}
        _,qp=class_data(plus,t)
        _,qm=class_data(minus,t)
        assert sum(abs(qp[s]-qm[s]) for s in states)==t**n*sum(abs(plus[s]-minus[s]) for s in states)
    frozen={(-1,):F(1),(1,):F(0)}
    slopes,_=class_data(frozen,F(1,2))
    try:
        infer(list(frozen),slopes,F(1,2),False)
    except ValueError:
        pass
    else:
        raise AssertionError("Frozen-spin input should be rejected")
    _,identical_plus=class_data(plus,F(0))
    _,identical_minus=class_data(minus,F(0))
    assert identical_plus==identical_minus
    # The reconciliation's two almost-deterministic, opposite one-spin laws.
    epsilon=F(1,10**6)
    p={(-1,):epsilon,(1,):1-epsilon}
    q={s:1-v for s,v in p.items()}
    assert sum(abs(p[s]-q[s]) for s in p)/2==F(999998,10**6)
    bound=16*epsilon/(1-epsilon)
    assert bound==F(16,999999)
    for bias in (F(-3,5),F(-1,3),F(0),F(1,3),F(3,5)):
        # tanh(log 2)=3/5.
        cp,_=class_data(p,bias)
        cq,_=class_data(q,bias)
        assert max(abs(cp[k]-cq[k]) for k in cp)<bound
    # Consistently perturb the corner weights, so the square roots stay rational.
    n=3
    states=list(product((-1,1),repeat=n))
    law={s:(2+prod(s))/F(2*len(states)) for s in states}
    slopes,_=class_data(law,F(1,2))
    distorted={key:v/(1+F(prod(key[0]),3000))**2 for key,v in slopes.items()}
    delta=F(1,1000)
    assert all(abs(distorted[k]/v-1)<=delta for k,v in slopes.items())
    est,_=infer(states,distorted,F(1,2),False)
    tv=sum(abs(law[s]-est[s]) for s in states)/2
    assert 0<tv<=2**(n-1)*(((1+delta)/(1-delta))**n-1)
    print(f"Classical: {count} laws, dimensions 1 to 5; both trees, every edge and parity attenuation pass.")
    print("Direct matrix inverses through dimension 3; zero bias and frozen-spin controls pass.")
    print(f"Audit 05 absolute-error boundary reproduced. Relative-error control TV = {tv}.")


def symbolic_pair():
    eye=sp.eye(2)
    X=sp.Matrix([[0,1],[1,0]])
    Z=sp.diag(1,-1)
    kron=sp.kronecker_product
    x1,x2=kron(X,eye),kron(eye,X)
    z1,z2=kron(Z,eye),kron(eye,Z)
    U=sp.diag(1,1,1,-1)
    J,h,k=sp.symbols("J h k",real=True)
    A=-J*(x1+x2)-h*z1-k*z2
    B=-J*(x1*z2+z1*x2)-h*z1-k*z2
    assert U*A*U==B and U*z1*U==z1 and U*z2*U==z2
    t=sp.symbols("t",real=True)
    ra=(sp.eye(4)+t*x1)*(sp.eye(4)+t*x2)/4
    rb=(sp.eye(4)+t*x1*z2)*(sp.eye(4)+t*z1*x2)/4
    assert (U*ra*U-rb).applyfunc(sp.expand)==sp.zeros(4)
    # Direct index transpose on site 2 in basis 00,01,10,11.
    def pt(r):
        return sp.Matrix(4,4,lambda i,j:r[(i//2)*2+j%2,(j//2)*2+i%2])
    for sx,sz in product((-1,1),repeat=2):
        projector=(sp.eye(4)+sx*x1*z2)*(sp.eye(4)+sz*z1*x2)/4
        eig=(1+sx*t+sz*t-sx*sz*t*t)/4
        assert (pt(rb)*projector-eig*projector).applyfunc(sp.expand)==sp.zeros(4)
    ra,rb=[r.subs(t,sp.Rational(1,2)) for r in (ra,rb)]
    assert min(pt(ra).eigenvals())==sp.Rational(1,16)
    assert min(pt(rb).eigenvals())==-sp.Rational(1,16)
    plus=(sp.eye(4)+x1*z2)/2
    assert [(r*plus).trace() for r in (ra,rb)]==[sp.Rational(1,2),sp.Rational(3,4)]
    graph=U*sp.ones(4,1)/2
    assert (graph.T*rb*graph)[0]==sp.Rational(9,16)
    # A separable mixture matches *all four* outcomes in each of the first two settings.
    Y=sp.Matrix([[0,-sp.I],[sp.I,0]])
    yy=kron(Y,Y)
    axes=((x1,z2),(z1,x2))
    impostor=(2*sp.eye(4)+x1*z2+z1*x2)/8
    for left,right in axes:
        for a,b in product((-1,1),repeat=2):
            P=(sp.eye(4)+a*left)*(sp.eye(4)+b*right)/4
            assert ((rb-impostor)*P).trace()==0
    witness=x1*z2+z1*x2+yy
    assert witness==4*graph*graph.T-sp.eye(4)
    assert [(r*witness).trace() for r in (impostor,rb)]==[1,sp.Rational(5,4)]
    assert ceil(6*log(20)/.25**2)==288
    for a,b in product((eye,X,Z),repeat=2):
        assert ((rb-impostor)*kron(a,b)).trace()==0
    # Tensor ordering A1,B1,A2,B2. Each party's two-copy observable is real.
    ay=kron(Y,eye,Y,eye)
    by=kron(eye,Y,eye,Y)
    assert ay.conjugate()==ay and by.conjugate()==by
    assert ay*ay==sp.eye(16) and by*by==sp.eye(16) and ay*by==by*ay
    pair_read=ay*by
    assert [(kron(r,r)*pair_read).trace() for r in (rb,impostor)]==[sp.Rational(1,16),0]
    # Share a graph-basis label across the pair while preserving each marginal.
    correlated=sp.zeros(16)
    marginal=sp.zeros(4)
    for s,r in product((-1,1),repeat=2):
        P=(sp.eye(4)+s*x1*z2)*(sp.eye(4)+r*z1*x2)/4
        w=(impostor*P).trace()
        assert w>=0
        correlated+=w*kron(P,P)
        marginal+=w*P
    assert marginal==impostor
    bad_pair=(15*kron(impostor,impostor)+correlated)/16
    assert (bad_pair*pair_read).trace()==sp.Rational(1,16)
    # A second construction attains the trace-distance lower bound exactly.
    base=kron(impostor,impostor)
    tight_pair=base*(sp.eye(16)+pair_read/16)
    assert base*pair_read==pair_read*base
    assert (tight_pair*pair_read).trace()==sp.Rational(1,16)
    def marginal_first(pair):
        return sp.Matrix(4,4,lambda i,j:sum(pair[4*i+a,4*j+a] for a in range(4)))
    def marginal_second(pair):
        return sp.Matrix(4,4,lambda i,j:sum(pair[4*a+i,4*a+j] for a in range(4)))
    assert marginal_first(tight_pair)==marginal_second(tight_pair)==impostor
    assert min(tight_pair.eigenvals())>=0 and tight_pair.trace()==1
    half_trace=sum(abs(v)*m for v,m in (tight_pair-base).eigenvals().items())/2
    assert half_trace==sp.Rational(1,32)
    # Extra real measurements exclude separable marginals without a product-copy premise.
    D=x1*z2+z1*x2
    I4=sp.eye(4)
    P=(I4-D+yy)/4
    assert P*P==P and P.trace()==1
    V=kron(D-I4,D-I4)
    deficit=4*(kron(P,I4)+kron(I4,P))-(pair_read-V)
    manifest_psd=4*(kron(P,I4-yy)+kron(I4-yy,P))+16*kron(P,P)
    assert deficit==manifest_psd and min(deficit.eigenvals())>=0
    W=pair_read-V+2*(kron(D,I4)+kron(I4,D))-4*sp.eye(16)
    assert [(r*W).trace() for r in (kron(rb,rb),tight_pair,bad_pair,base)]==[sp.Rational(1,16),0,0,0]
    assert (tight_pair*V).trace()==sp.Rational(1,16) and (kron(rb,rb)*V).trace()==0
    # Assemble V from the actual randomized product-outcome effects.
    assembled=sp.zeros(16)
    normalization=sp.zeros(16)
    for axis1,axis2 in product((x1*z2,z1*x2),repeat=2):
        for r1,r2 in product((-1,1),repeat=2):
            weighted_effect=kron(I4+r1*axis1,I4+r2*axis2)/16
            normalization+=weighted_effect
            assembled+=(2*r1-1)*(2*r2-1)*weighted_effect
    assert assembled==V and normalization==sp.eye(16)
    # Independent representation: signed graph labels and a linear optimization
    # over all joint label laws with each marginal Bell fidelity at most 1/2.
    labels=list(product((-1,1),repeat=2))
    pairs=list(product(range(4),repeat=2))
    scores=[]
    for i,j in pairs:
        a,b=labels[i]
        c,d=labels[j]
        scores.append(a*b*c*d-(a+b-1)*(c+d-1)+2*(a+b+c+d)-4)
    bounds=[[int(pair[k]==i) for pair in pairs] for k in range(2) for i in range(4)]
    lp=linprog(-np.array(scores),A_ub=bounds,b_ub=[.5]*8,A_eq=[[1]*16],b_eq=[1],bounds=(0,None),method="highs")
    assert lp.success and abs(lp.fun)<1e-12
    # A within-site real Bell analyzer can read local YY via the simultaneous ZZ and XX signs.
    cnot=sp.Matrix([[1,0,0,0],[0,1,0,0],[0,0,0,1],[0,0,1,0]])
    had=(X+Z)/sp.sqrt(2)
    analyzer=kron(had,eye)*cnot
    assert analyzer.T*(-kron(Z,Z))*analyzer==yy
    print("Quantum: symbolic all-field conjugacy and partial transpose; exact XZ + probabilities 1/2 and 3/4.")
    print("Min partial transpose eigenvalues +1/16, -1/16. Graph-state fidelity 9/16.")
    print("Separable rival matches both full XZ and ZX distributions. Three-setting scores: 1 and 5/4.")
    print("All real local one-copy effects coincide; iid two-copy parity separates 1/16 from 0.")
    print("Shared-label countercontrol recovers 1/16 with a separable single-copy marginal.")
    print("Minimum copy correlation in trace distance for that counterfeit: exactly 1/32.")
    print("Extra real settings: independent graph source score 1/16; both correlated rivals score 0.")
    print("Universal operator inequality and graph-label LP give separable-marginal ceiling 0; real Bell analyzer verified.")


def numerical_checks():
    # Build B from interaction terms directly, independently of conjugating A.
    X=np.array([[0,1],[1,0]])
    Z=np.diag([1.,-1.])
    e=np.eye(2)
    z1,z2=np.kron(Z,e),np.kron(e,Z)
    A=-(np.kron(X,e)+np.kron(e,X))
    B=-(np.kron(X,Z)+np.kron(Z,X))
    residual=0.
    points=0
    for beta,h,k in product((.37,np.arctanh(.5),1.2),(-.9,0,.6),(-.4,.25,.8)):
        rhos=[]
        for drift in (A,B):
            m=expm(-beta*(drift-h*z1-k*z2))
            rhos.append(m/np.trace(m))
            expected=4*np.cosh(beta*np.hypot(1,h))*np.cosh(beta*np.hypot(1,k))
            residual=max(residual,float(abs(np.trace(m)-expected)/expected))
        residual=max(residual,float(np.max(np.abs(np.diag(rhos[0])-np.diag(rhos[1])))))
        points+=1
    assert residual<1e-12
    # Adaptive longitudinal projectors after two noncommuting-in-time drives.
    proj=[(np.eye(4)+s*z1)/2 for s in (1,-1)]
    def record(drift):
        m=expm(-.73*(drift-.45*z2))
        rho=m/np.trace(m)
        first=expm(-.39j*(drift-.27*z1))
        out=[]
        for sign,P in zip((1,-1),proj):
            branch=P@first@rho@first.conj().T@P
            nxt=expm(-.51j*(drift-sign*.8*z2))
            for s in (1,-1):
                q=(np.eye(4)+s*z2)/2
                out.append(float(np.trace(q@nxt@branch@nxt.conj().T).real))
        return np.array(out)
    np.testing.assert_allclose(record(A),record(B),rtol=0,atol=1e-12)
    assert abs(sum(record(A))-1)<1e-12
    V=np.kron((X+Z)/np.sqrt(2),e)
    assert np.linalg.norm(V@z1@V.T-z1)>1
    bad=V@A@V.T
    state=expm(-.7*bad); state/=np.trace(state)
    assert abs(np.trace(state@z1)-np.tanh(.7))<1e-12
    original=expm(-.7*A); original/=np.trace(original)
    assert abs(np.trace(original@z1))<1e-12
    print(f"Numerical: {points} thermal settings; maximum relative trace or absolute diagonal error {residual:.2e}.")
    print("Adaptive two-read probabilities match; changing to a noncommuting basis produces a detectable Z mean.")


if __name__=="__main__":
    classical_checks()
    symbolic_pair()
    numerical_checks()
