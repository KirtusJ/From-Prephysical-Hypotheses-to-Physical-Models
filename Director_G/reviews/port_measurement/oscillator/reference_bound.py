"""Certify the equal input ladder threshold for the specified invariant readout.
Arb evaluates the source, both response matrices, witnesses and positivity tests.
Double precision only suggests invertible changes of basis.
"""
from pump_bound import audit,U,D,adj,sign,evolution,ctx,arb,acb,acb_mat,check,Path,json
import numpy as np
from fractions import Fraction as F
ctx.prec=128
def source():
    last,cert=audit()
    c=[[acb(int(x),int(y))/U for x,y in row] for row in last]
    h=[acb(v)/arb(2544).sqrt() for v in [41,-20-1j,19,-8,6-1j]]
    Ue=evolution()
    R=acb_mat(D,D);P=acb_mat(D,D)
    for q in range(D//2):
        # Pump output number q is unobserved. Z is determined by i+y.
        n=D-2*q
        v=acb_mat(n,48)
        for i in range(n):
            for t in range(5):
                j=i+2*(q-t)
                if 0<=j<68:
                    u=Ue[i+2*q][i//2,j//2]*h[t]
                    for y in range(48):v[i,y]+=c[j][y]*u
        r=v.conjugate()*v.transpose()
        w=acb_mat([[v[i,y]*(-1)**(i+y) for y in range(48)] for i in range(n)])
        p=w.conjugate()*v.transpose()
        for i in range(n):
            for j in range(n):
                R[i,j]+=r[i,j];P[i,j]+=p[i,j]
    f=arb(99)/100
    B=sum(P[i,i].real*(1-4*f*((arb(3)/5)**i-f*(arb(1)/5)**i)) for i in range(D))
    A=sign(D)
    def coeff(g):
        return [sum((g[i,i+k]*A[i,i+k] for i in range(D-k)),acb(0)) for k in range(D)]
    X=coeff(R);Y=coeff(P*acb(1j))
    check(all(q.is_zero() for q in X[::2]+Y[::2]),'even bands')
    e=arb(cert['cost'])/cert['denominator']
    return X,Y,B,4*e*(2+e),[P[i,i].real for i in range(D)]

def ladder(bands,L):
    return acb_mat([[(bands[i-j] if i>=j else bands[j-i].conjugate())
              if abs(i-j)<D else 0 for j in range(L)] for i in range(L)])
def score(A,B):return 2*(3*A+B)/arb(10).sqrt()
def sine(L,phi):
    v=acb_mat([[((arb(2)/(L+1)).sqrt()*(arb.pi()*(j+1)/(L+1)).sin())*
                acb(0,-phi*j).exp()] for j in range(L)])
    check((adj(v)*v)[0,0].real.contains(1),'normalized')
    return v
def test(L,phi,X,Y,B,cost,offset=False):
    s=sine(L,phi)
    z=sum(s[i+1,0].conjugate()*s[i,0] for i in range(L-1))
    check((z-acb(0,phi).exp()*(arb.pi()/(L+1)).cos()).contains(0),'spin overlap')
    r=sine(L,arb(0))
    if offset:
        r=acb_mat([[(arb.pi()*(2*j+3)/(2*L+4)).sin()] for j in range(L)])
        r=r*(1/(adj(r)*r)[0,0].real.sqrt())
    A=(adj(r)*(ladder(X,L)*z.real+ladder(Y,L)*z.imag)*r)[0,0].real
    val=score(A,B)
    print('lower',L,phi,val-cost,flush=True)
    return dict(size=L,phase=str(phi),signal_offset=offset,A=str(A),lower=str(val-cost),upper=str(val+cost)),val-cost

def conj_test(H):
    # Verify ||L H L* - I||_F < 1. This implies H > 0 by congruence.
    n=H.nrows()
    h=np.array([complex(a) for a in H]).reshape(n,n)
    try: l=np.linalg.inv(np.linalg.cholesky(h))
    except np.linalg.LinAlgError:return None
    L=acb_mat([[acb(float(z.real),float(z.imag)) for z in row] for row in l])
    G=L*H*adj(L)
    for i in range(n):G[i,i]-=1
    defect=sum(a.real.abs_upper()**2+a.imag.abs_upper()**2 for a in G).sqrt()
    return str(defect) if defect<arb(1)/2 else None

def ball(q):return arb(q.numerator)/q.denominator
def exclude(L,X,Y,B,cost,ceiling,real=False):
    t=ladder(X,L);u=ladder(Y,L)
    r=(arb.pi()/(L+1)).cos()
    x=((arb(ceiling)-cost)*arb(10).sqrt()/2-abs(B))/(3*r)
    check(x>0,'positive threshold')
    def verify(a,b):
        h=-(t*a+u*b)
        for i in range(L):h[i,i]+=x
        return conj_test(h)
    if real:
        err=verify(arb(1),arb(0));check(err is not None,'zero-phase failed')
        return dict(size=L,ceiling=ceiling,limit=str(x),defect=err)
    leaves=[]
    def cover(l,r):
        check(r-l>F(1,2**18),'cover cannot close')
        # Tangents to unit circle at stereographic parameters l and r.
        a=(1-l*r)/(1+l*r);b=(l+r)/(1+l*r)
        err=verify(ball(a),ball(b))
        if err is None:
            mid=(l+r)/2
            cover(l,mid);cover(mid,r)
        else:
            leaves.append(dict(l=str(l),r=str(r),x=str(a),y=str(b),defect=err))
    cover(F(-1),F(0));cover(F(0),F(1))
    check(leaves[0]['l']=='-1' and leaves[-1]['r']=='1' and
          all(j['r']==k['l'] for j,k in zip(leaves,leaves[1:])),'coverage')
    print('excluded',L,len(leaves),flush=True)
    return dict(size=L,ceiling=ceiling,limit=str(x),cover=leaves)
def run():
    X,Y,B,cost,_=source()
    check(abs(score(2*sum(X).real,B)-arb('2.003222798393'))<arb('1e-11'),'pump baseline')
    pos=[]
    for L,phase in [(86,'0.0315'),(97,'0'),(128,'0.0315')]:
        result,val=test(L,arb(phase),X,Y,B,cost)
        check(val>2,'construction')
        pos.append(result)
    upper=exclude(85,X,Y,B,cost,'1.999998')
    aligned=exclude(96,X,Y,B,cost,'1.99999',True)
    out=dict(B=str(B),cost=str(cost),X=list(map(str,X)),Y=list(map(str,Y)),
             witnesses=pos,arbitrary=upper,real_spin=aligned)
    Path('reference_bound.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':run()
