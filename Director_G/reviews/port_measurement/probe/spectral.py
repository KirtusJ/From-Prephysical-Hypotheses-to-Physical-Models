"""Exact three-level repair, cyclotomic checks, and six-level numerical audit."""
import json
from pathlib import Path
from itertools import combinations
import sympy as s
import numpy as np
from scipy.linalg import expm,block_diag
from audit import pos,norm,need,adj
z,F=s.symbols('z F')
u=s.Rational(37,100);t=s.Rational(3,5)
H=s.diag(0,2*u,2)
a=s.sqrt(u*t);b=s.sqrt(1-t);c=-s.sqrt(t*(1-u))
Q=s.Matrix([[0,a,b],[a,0,c],[b,c,0]])
q=2*s.sqrt(u*(1-u)*(1-t))
def remainder(B):
    p=(z*s.eye(3)-H+F*B).det()
    return s.rem(p,z*z-2*z-F*F,z)
bad=remainder(Q)
need(s.simplify(bad)!=0,'bad alias')
fixed=Q+s.diag(0,q,0)
Y=Q.copy();Y[1,2]=s.I*c;Y[2,1]=-s.I*c
need(remainder(fixed)==0 and remainder(Y)==0,'spectral repair')
need(s.simplify(1-t-q**2)>0,'pinching maximum')
def numeric(A):return np.array(A,complex)
def rotate(A,B,n):
    U=expm(-1j*np.pi*n*A)
    return adj(U)@B@U
def filt(A,B,weights):
    return sum(p*rotate(A,B,n) for n,p in weights.items())
def weights(f):
    w=np.array([1.])
    for x in f:
        a=-2*np.cos(np.pi*x)
        need(a>0,'positive')
        w=np.convolve(w,np.array([1,a,1])/(2+a))
    return dict(enumerate(w,1))
H3=numeric(H);Q3=numeric(fixed)
pinch=np.array([[0,0,float(b)],[0,float(q),0],[float(b),0,0]])
e3=norm(filt(H3,Q3,weights([.74]))-pinch)
need(e3<1.e-13,'pinching equality')
out=dict(submitted_remainder=str(bad),middle_diagonal=float(q),
    energies=[float(np.linalg.eigvalsh(H3-numeric(A))[0]) for A in [Q,fixed,Y]],
    norm_pinch=norm(pinch),pinch_error=e3)
# The six required roots are indexed by 12,13,14 and their negatives modulo 40.
P=s.cyclotomic_poly(40,z)
indices=[12,13,14,26,27,28]
for k in indices:
    need(s.rem(sum(z**(n*k) for n in [1,9,17,25,33]),P,z)==0,'fifths')
need(all((26*n)%40!=0 for n in range(1,40) if n!=20),'relative residues')
# Cross-check the rank obstruction independently by exhaustive singular values.
# Translation makes one occupied residue zero. Testing all four-column sets
# also covers smaller supports by extending a subset with zero weights.
nodes=np.exp(1j*np.pi*np.outer(indices,np.arange(40))/20)
cols=np.array([(0,)+a for a in combinations(range(1,40),3)])
mins=np.linalg.svd(nodes[:,cols].transpose(1,0,2),compute_uv=False)[:,-1]
need(mins.min()>1.e-6,'rank')
def mix(a,b,c):return expm(np.array([[0,a,b],[-a,0,c],[-b,-c,0]]))
U=mix(.4,-.3,.5);V=mix(-.6,.25,.35)
H6=block_diag(U@np.diag([0.,2.,4.])@U.T,V@np.diag([.7,1.35,2.6])@V.T)
Q6=np.kron([[0.,1.],[1.,0.]],np.eye(3))
kmin=float(abs(U.T@V).min())
need(kmin>.001,'connectivity')
g=np.r_[U[:,0],np.zeros(3)]
# Independent direct Fourier instrument, in the original (unrotated) coordinates.
pair=pos(H6,Q6,.001,128,True)
M=sum((1-2*i)*(adj(K)@K).sum(0) for i,K in enumerate(pair))
r=sum((1-2*i)*(K@np.outer(g,g)@adj(K)).sum(0) for i,K in enumerate(pair))
need(norm(M[:3,:3])+norm(M[3:,3:])<1.e-12,'odd detector')
W=expm(-2j*np.pi*H6)
ceilings=[norm((np.eye(6)+s0*Q6)@W@(np.eye(6)+s0*Q6)/4)**2 for s0 in [-1,1]]
analytic=max(np.cos(np.pi*x)**2 for x in [.6,.65,.7])
need(max(abs(v-analytic) for v in ceilings)<1.e-12,'ceilings')
tests={}
for name,w in [('short',weights([.6,.65,.7])),('sparse',{n:.2 for n in [1,9,17,25,33]})]:
    eff=filt(H6,M,w)
    op=norm(filt(H6,Q6,w))
    need(max(op,norm(eff))<2.e-12,'annihilation')
    tests[name]=dict(weights={str(n):v for n,v in w.items()},ideal=op,finite=norm(eff),
                     agreement=float((1+np.trace(r@eff).real)/2))
out.update(norm_ceilings=ceilings,min_overlap=kmin,checked=len(cols),min_sv=float(mins.min()),schedules=tests)
# Test an absolute-tolerance merge of distinct frequencies on a diagonal system.
B=block_diag(*[np.array([[0.,1.],[1.,0.]])]*2)
D=np.diag([0.,.6,0.,.600000005])
out['merged_frequency_residual']=norm(filt(D,B,weights([.6])))
need(out['merged_frequency_residual']>1.e-9,'merge control')
print(out)
Path('spectral.json').write_text(json.dumps(out,indent=2)+'\n')
