"""Exact fourth-order two-quadrature audit, symbolic plus full three-spin recursion."""
from sympy import I, Matrix, Rational as Q, conjugate, diag, expand, eye, symbols, zeros

def symbolic():
    x,y,r,s,u,v,beta=symbols("x y r s u v beta",real=True)
    omega=symbols("omega",positive=True)
    # r+i s = <a|b>. u+i v = <aa|H2^-1|bb>. beta=<ab|H2^-1|ab>.
    # Terms carrying x^4,x^3y,xy^3,y^4 in the second contraction cannot contribute.
    phase_scores=[]
    for phase in [1,I]:
        cross=expand((phase*(r+I*s)).as_real_imag()[0])
        double=expand((phase**2*(u+I*v)).as_real_imag()[0])
        energy=(x*x+y*y+2*x*y*cross)**2/omega**3-(4*beta+2*double)*x*x*y*y/omega**2
        phase_scores.append(-4*expand(energy).coeff(x,2).coeff(y,2))
    predicted=-8*(1+r*r+s*s)/omega**3+16*beta/omega**2
    assert expand(sum(phase_scores)/2-predicted)==0
    print("symbolic average:",predicted)

def raise_op(profile):
    result=zeros(8)
    for column in range(8):
        for i,val in enumerate(profile):
            if not column&(1<<i):
                result[column|(1<<i),column]=val
    return result

def rerun():
    # Independent full eight-state series recursion with intermediate normalization.
    # All coupling strengths, phases and H2 entries are exact Gaussian rationals.
    omega=3
    vacuum=eye(8)[:,0]
    a=Matrix([1,2*I,2])/3
    b=Matrix([2,2,I])/3
    A,B=raise_op(a),raise_op(b)
    one=[1,2,4]; two=[3,5,6]
    H2=Matrix([[7,1+I,0],[1-I,9,2],[0,2,8]])
    assert all(H2[:n,:n].det()>0 for n in (1,2,3))
    resolvent=diag(0,*[Q(1,omega)]*7)
    resolvent[7,7]=Q(1,13)
    for i,k in enumerate(two):
        for j,l in enumerate(two):
            resolvent[k,l]=H2.inv()[i,j]
    def energy4(x,y,phase):
        up=x*A+y*phase*B
        field=up+up.H
        vectors=[vacuum]
        energies=[0]
        for m in range(1,5):
            e=(vacuum.H*field*vectors[-1])[0].expand()
            energies.append(e)
            correction=sum((energies[k]*vectors[m-k] for k in range(1,m)),zeros(8,1))
            vectors.append((resolvent*(correction-field*vectors[-1])).applyfunc(expand))
        return energies[4]
    scores=[]
    for phase in [1,I]:
        # Quartic homogeneous E4; this symmetric polarization removes all but x²y².
        coef=(energy4(1,1,phase)+energy4(1,-1,phase))/2-energy4(1,0,phase)-energy4(0,1,phase)
        scores.append(-4*coef)
    overlap=(a.H*b)[0]
    ab=(A*B*vacuum).extract(two,[0])
    beta=expand((ab.H*H2.inv()*ab)[0])
    expected=expand(-8*(1+overlap*conjugate(overlap))/omega**3+16*beta/omega**2)
    assert scores[0]!=scores[1] and sum(scores)/2==expected
    print("complex overlap, pair resolvent:",overlap,beta)
    print("quadratures, exact mean:",scores,expected)

if __name__=="__main__":
    symbolic()
    rerun()
