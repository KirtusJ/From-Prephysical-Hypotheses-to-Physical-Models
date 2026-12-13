"""Independent continued-drive check for Paper 2, Section 7.
Uses the integer residual through 200/64, then Taylor with a unitary remainder.
Kernels generalize the pump_bound and loss recurrences to arbitrary cutoff.
"""
from tight import audit,U,np,Path,json,check
from flint import arb,acb,acb_mat,arb_mat,ctx
from scipy.optimize import brentq
ctx.prec=120
def sign(n,V):
    # <i| -erf(p / sqrt(2 V)) |j>. Vacuum variance is 1/2.

    d=V+arb(1)/2
    p=-1/(2*d);q=1+p
    rt=[arb(i).sqrt() for i in range(n+1)]
    T=arb_mat(n,n);K=arb_mat(n,n)
    T[0,0]=1/(arb.pi()*d).sqrt()
    for j in range(2,n,2):T[0,j]=p*rt[j-1]*T[0,j-2]/rt[j]
    for i in range(1,n):
        for j in range(i%2,n,2):
            T[i,j]=((p*rt[i-1]*T[i-2,j] if i>1 else 0)+(q*rt[j]*T[i-1,j-1] if j else 0))/rt[i]
    for j in range(1,n,2):K[0,j]=T[0,j-1]/rt[j]
    for i in range(1,n):
        for j in range(1-i%2,n,2):
            K[i,j]=(T[i-1,j]+(rt[j]*K[i-1,j-1] if j else 0))/rt[i]
    return acb_mat([[-K[i,j]*acb([1,1j,-1,-1j][(i-j)%4]) for j in range(n)] for i in range(n)])
def matrix(M,u,v,g):
    # Matrix of Pi_x times pulled-back parity (same-parity matrix elements).
    dx=1-v+v*g*g; dp=1-v+v/(g*g)
    a=u*v*g*g/dx; b=u*v/(g*g*dp)
    p=b-a; q=a+b-1
    r=[arb(j).sqrt() for j in range(M+1)]
    F=[[arb(0) for j in range(M)] for i in range(M)]
    F[0][0]=1/(dx*dp).sqrt()
    for j in range(2,M,2):F[0][j]=p*r[j-1]*F[0][j-2]/r[j]
    for i in range(1,M):
        for j in range(i%2,M,2):
            F[i][j]=((p*r[i-1]*F[i-2][j] if i>1 else 0)
                 +(q*r[j]*F[i-1][j-1] if j else 0))/r[i]
    return acb_mat(F)

def midpoint(order=22):
    _,bound=audit()
    start=np.load('path.npz',allow_pickle=False)['coeff'][200,0]
    nx,ny=start.shape[:2]
    a=acb_mat(nx+order,ny+order)
    for i,row in enumerate(start):
        for j,(x,y) in enumerate(row):a[i,j]=acb(int(x),int(y))/U
    z=a
    dt=arb.pi()-arb(25)/8
    vx=[arb(5)/2*(arb(i)/2).sqrt() for i in range(nx+order+1)]
    vy=[arb(16)/5*(arb(j)/2).sqrt() for j in range(ny+order+1)]
    for n in range(1,order+1):
        v=acb_mat(nx+order,ny+order)
        for i in range(nx+n):
            for j in range(ny+n):
                r=-acb(0,i+2*j+2*((i+j)%2))*a[i,j]
                if i:r+=vx[i]*a[i-1,j]
                if i+1<nx+n:r-=vx[i+1]*a[i+1,j]
                if j:r+=vy[j]*a[i,j-1]
                if j+1<ny+n:r-=vy[j+1]*a[i,j+1]
                v[i,j]=r*dt/n
        if n<order:z=z+v
        a=v
    tail=sum(abs(x)**2 for x in a).sqrt()
    check(tail<arb('1e-10'),'Taylor')
    eps=arb(bound['cost'])/bound['denominator']+tail
    return z,eps*(2+eps),tail
def run():
    C,cost,tail=midpoint()
    n,m=C.nrows(),C.ncols()
    def adj(v):return v.conjugate().transpose()
    def mat(k):
        return acb_mat([[C[i,j]*int((i+j)%2==k) for j in range(m)] for i in range(n)])
    plus,minus=mat(0),mat(1)
    z=sum((-1)**(i+j)*abs(C[i,j])**2 for i in range(n) for j in range(m))
    check(abs(z)+cost<arb('.09'),'mixed spin')
    print('Z',z,'remainder',tail,flush=True)
    def row(gamma,r):
        v=1-gamma
        g=r.exp()
        f=sign(n,g*g*gamma/(2*v))
        cross=adj(plus)*f*minus
        A=2*sum(cross[j,j] for j in range(m))
        w=adj(C)*matrix(n,arb(1),v,g)*C
        a=[]
        for eta in [2*v-1,arb(-1)]:
            b=sum(w[j,j].real*eta**j for j in range(m))
            a.extend([b,2*(A.real**2+b*b).sqrt(),2*(abs(A)**2+b*b).sqrt()])
        return [A.real,A.imag]+a
    report=dict(Z=str(z),remainder=str(tail),per_contraction=str(cost),score_error=str(4*cost),
                columns=['X','Y','Bxy','Sxy_XZ','Sxy_spin','Bx','Sx_XZ','Sx_spin'],rows={})
    for r in [0,1]:
        for t in [0,10,20,30,35,50]:
            v=row(arb(t)/100,arb(r))
            print(r,t,*[round(float(x),8) for x in v],flush=True)
            if r==1 and t==35:check(v[3]-4*cost>2 and v[6]+4*cost<2,'35% switch')
            report['rows'][f'r{r}_loss{t}']=list(map(str,v))
    Path('midpoint.json').write_text(json.dumps(report,indent=2)+'\n')
if __name__=='__main__':run()
