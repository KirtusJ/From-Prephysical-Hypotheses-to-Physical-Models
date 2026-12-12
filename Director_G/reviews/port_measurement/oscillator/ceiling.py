"""Upper-bound *all* binary readouts after throwing away y, prior to either setting.
Float64 suggests dual witnesses. Arb checks their actual quality, with no
trust in small eigenvectors, matrix inversions or qudit measurement searches.
"""
import math
from flint import arb,acb,acb_mat,ctx
from tight import audit
from ramp import np,M,N,U,json,Path,check
ctx.prec=160

def adj(A):return A.conjugate().transpose()
def tr(A):return sum(A[i,i] for i in range(A.nrows()))
def ip(A,B):return sum((a.conjugate()*b).real for a,b in zip(A,B))
def fro(A):return sum(a.real.abs_upper()**2+a.imag.abs_upper()**2 for a in A).sqrt()
def as_np(A):
    return np.array([complex(z) for z in A]).reshape(M,M)
def as_ball(A):
    return acb_mat([[acb(float(x.real),float(x.imag)) for x in row] for row in A])
def reduce_x(last):
    def block(s):
        return acb_mat([[acb(int(a),int(b))/U if (i+j)%2==s else 0 for j,(a,b) in enumerate(row)] for i,row in enumerate(last)])
    a,b=block(0),block(1)
    return a*adj(a),b*adj(b),a*adj(b)
def channel(mats,eta):
    # Pure vacuum loss in the number basis. Input amplitudes above the
    # input cutoff are handled by the state distance bound.
    w=[[arb(math.comb(i+l,l)).sqrt()*eta.sqrt()**i*(1-eta).sqrt()**l
        for i in range(M-l)] for l in range(M)]
    out=[]
    for A in mats:
        rows=[[acb(0) for j in range(M)] for i in range(M)]
        for l in range(M):
            for i in range(M-l):
                for j in range(M-l):
                    if not A[i+l,j+l].is_zero():
                        rows[i][j]+=w[l][i]*w[l][j]*A[i+l,j+l]
        out.append(acb_mat(rows))
    u,v,x=out
    return u+v,[x+adj(x),(x-adj(x))*acb(0,1),u-v]
def evaluate(mats,eta,eps,rcut):
    rho,A=channel(mats,eta)
    check(abs(tr(rho).real-1)<eps*(2+eps),'trace preservation')
    # Auxiliary Hermitian linear solves. Dropped eigenvalues enter the defect.
    eig,V=np.linalg.eigh(as_np(rho))
    d=eig[:,None]+eig
    def dual(a):
        y=V.conj().T@as_np(a)@V
        x=V@np.divide(2*y,d,out=np.zeros_like(y),where=d>1e-13)@V.conj().T
        b=as_ball(x)
        return (b+adj(b))/2
    L=list(map(dual,A))
    W=[rho*b for b in L]
    # Real Gram entries Tr(L_i rho L_j). Upper-bound trace-norm error by sqrt(rank) Frobenius.
    R=[a-(w+adj(w))/2 for a,w in zip(A,W)]
    err=arb(M).sqrt()*sum(fro(r)**2 for r in R).sqrt()
    G=[[ip(l,w) for w in W] for l in L]
    t=tr(rho).real
    # Sylvester criterion avoids eigenvalue routines in verification.
    r=arb(rcut)
    x,y,z=[G[i][i]-r for i in range(3)]
    a,b,c=G[0][1],G[0][2],G[1][2]
    minors=[x,x*y-a*a,x*y*z+2*a*b*c-x*c*c-y*b*b-z*a*a]
    check(min(v.lower() for v in minors)>0,'not a certified lower eigenvalue')
    L2=sum(G[i][i] for i in range(3))-r
    C=2*(t*L2).sqrt()+2*arb(2).sqrt()*err+4*eps*(2+eps)
    print('enclosure', C,err,t,L2,flush=True)
    check(C<2,'not excluded')
    print(eta,float(err),float(C),flush=True)
    return dict(eta=str(eta),G=[[str(v) for v in row] for row in G],
                norm_error=str(err),trace=str(t),lambda_floor=str(r),minors=list(map(str,minors)),
                spin_projective_upper=str(C),binary_POVM_upper=2)
if __name__=='__main__':
    last,budget=audit()
    eps=arb(budget['cost'])/budget['denominator']
    m=reduce_x(last)
    p=evaluate(m,arb(4)/5,eps,'0.00040')
    Path('ceiling.json').write_text(json.dumps(p,indent=2)+'\n')
