"""Arb enclosure of a 5 by 5 score operator. No spectral decomposition or y compression."""
from tight import audit,U,Path,json,check
from flint import ctx,arb,acb,arb_mat,acb_mat
ctx.prec=124
M=4
D=68+2*M
def adj(x):return x.conjugate().transpose()
def sign(n):
    # <i| -erf(p / sqrt(2 V)) |j>. Vacuum variance is 1/2.
    V=arb(11)/80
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
def evolution():
    # theta = 19/20. Group by E = n+2m, using n=2k+(E mod 2).
    Ue=[]
    for E in range(D):
        n=E//2+1
        g=arb_mat(n,n)
        for k in range(n-1):
            r=2*k+E%2
            g[k+1,k]=arb((r+1)*(r+2)*(E//2-k)).sqrt()*19/40
            g[k,k+1]=-g[k+1,k]
        Ue.append(g.exp())
    return Ue
def matrices(c,h):
    prob=[]
    Ue=evolution()
    A=sign(D)
    f=arb(99)/100
    b=[1-4*f*((arb(3)/5)**n-f*(arb(1)/5)**n) for n in range(D)]
    XX=acb_mat(5,5);ZZ=acb_mat(5,5)
    for q in range(D//2): # trace pump output q
        n=D-2*q
        w=[]
        for t in range(5):
            v=acb_mat(n,48)
            for l in range(n):
                i=l+2*(q-t)
                if 0<=i<68:
                    a=Ue[l+2*q][l//2,i//2]
                    for y in range(48):v[l,y]=c[i][y]*a
            w.append(v)
        a=acb_mat([[A[i,j] for j in range(n)] for i in range(n)])
        F=acb_mat([list(v) for v in w])
        prob.append(quad(F.conjugate()*F.transpose(),h))
        X=acb_mat([list(a*v) for v in w])
        Z=acb_mat([[v[i,y]*b[i]*(-1)**(i+y) for i in range(n) for y in range(48)] for v in w])
        XX+=F.conjugate()*X.transpose()
        ZZ+=F.conjugate()*Z.transpose()
    return XX,ZZ,prob
def quad(A,h):
    v=acb_mat([[x] for x in h])
    return (adj(v)*A*v)[0,0].real/(adj(v)*v)[0,0].real
def pinched(A,h):
    v=[abs(acb(x))**2 for x in h]
    return sum(v[i]*A[i,i].real for i in range(5))/sum(v)
def upper(A,indices,x):
    # Prove -x I < A_I < x I by Sylvester tests in both signs.
    rows=[]
    for s in [1,-1]:
        minors=[]
        for k in range(1,len(indices)+1):
            I=indices[:k]
            m=acb_mat([[(x if i==j else 0)+s*A[i,j] for j in I] for i in I]).det()
            check(m.real>0 and m.imag.contains(0),'Sylvester')
            minors.append(str(m.real))
        rows.append(minors)
    return rows
def run():
    last,cert=audit()
    c=[[acb(int(x),int(y))/U for x,y in row] for row in last]
    h=[41,-20-1j,19,-8,6-1j]
    X,Z,prob=matrices(c,h)
    W=(X*3+Z)*2/arb(10).sqrt()
    for v in W-adj(W):check(v.real.contains(0) and v.imag.contains(0),'adjoint')
    e=arb(cert['cost'])/cert['denominator']
    cost=4*e*(2+e)
    s=quad(W,h);p=pinched(W,h)
    ok=arb('1.981')
    cuts=[upper(W,[j for j in range(5) if j!=i],ok-cost) for i in range(5)]
    full=upper(W,list(range(5)),arb('2.00343')-cost)
    check(s-cost>arb('2.00321') and s+cost<arb('2.00324') and p+cost<arb('1.439'),'score')
    print(s,p,cost,flush=True)
    def val(x):return dict(dyadic=str(x),lower=str((x-cost).lower()),upper=str((x+cost).upper()))
    coeff=[2*sum((acb(h[i]).conjugate()*W[i,i+k]*acb(h[i+k])).real for i in range(5-k))/2544 for k in range(1,5)]
    check((sum(coeff)+p-s).contains(0),'jitter polynomial')
    # z = exp(-sigma^2/2), exponents 1,4,9,16. Lower-bound derivative on [0,1].
    # Uniform error for each Fourier pair follows from the operator norm.
    rad=[2*cost*sum(abs(acb(h[i]))*abs(acb(h[i+k])) for i in range(5-k))/2544 for k in range(1,5)]
    lower=coeff[0]-rad[0]+sum(k*k*min(arb(0),a-b) for k,(a,b) in enumerate(zip(coeff[1:],rad[1:]),2))
    check(lower>arb('0.25'),'monotone')
    def jitter(deg):
        z=(-(arb(deg)*arb.pi()/180)**2/2).exp()
        return p+sum(a*z**(k*k) for k,a in enumerate(coeff,1))
    left=jitter('4.42')
    right=jitter('4.45')
    check(left-cost>2 and right+cost<2,'bracket')
    nb=sum(i*v for i,v in enumerate(prob))
    above=sum(prob[5:])
    check(nb-37*cost/4>arb('5.34395') and above-cost/4>arb('.64911'),'population')
    data=dict(pump_capped_at_37=str(nb),pump_capped_error=str(37*cost/4),above_four=str(above),
              above_four_error=str(cost/4),jitter=dict(coeff=list(map(str,coeff)),radii=list(map(str,rad)),
               derivative_floor=str(lower),deg442=val(left),deg445=val(right)),state=[[int(a.real),int(a.imag)] for a in h],norm2=2544,
              A=str(quad(X,h)),B=str(quad(Z,h)),W=[[str(W[i,j]) for j in range(5)] for i in range(5)],
              score=val(s),no_phase=val(p),transfer=str(cost),four_upper='1.981',all_upper='2.00343',
              omit_minors=cuts,full_minors=full)
    Path('pump_bound.json').write_text(json.dumps(data,indent=2)+'\n')
if __name__=='__main__':run()
