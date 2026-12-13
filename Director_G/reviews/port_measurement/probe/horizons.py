"""Rank certificates in finite fields for short support schedules.
If the real weights annihilate all conjugate pairs, the indicated columns
are dependent over C. Every maximal minor thus vanishes at a primitive
40th root, hence modulo every good prime at every primitive 40th root.
"""
from itertools import combinations,permutations
from flint import arb,acb,ctx
import numpy as np
import sympy as s
from pathlib import Path
import json
def full(A,p):
    a=A.copy()
    size,rows,k=a.shape
    index=np.arange(size)
    ok=np.ones(size,bool)
    for i in range(k):
        pivots=np.argmax(a[:,i:,i]!=0,axis=1)+i
        v=a[index,pivots].copy()
        a[index,pivots]=a[:,i]
        a[:,i]=v
        ok &= (v[:,i]!=0)
        a[:,i+1:,i+1:]=(a[:,i+1:,i+1:]*v[:,None,i,None]-a[:,i+1:,i,None]*v[:,None,i+1:])%p
    return ok
def inspect(k,span):
    # Translate minimum to zero and enumerate every set of k distinct delays.
    T=np.array([(0,)+x for x in combinations(range(1,span+1),k-1)])
    report=dict(k=k,span=span,total=len(T),steps=[])
    for p in [241,401,641,881]:
        if not len(T):break
        r=pow(int(s.primitive_root(p)),(p-1)//40,p)
        if not s.isprime(p) or s.n_order(r,p)!=40:raise RuntimeError(p)
        A=np.array([[pow(r,int(n*q),p) for n in range(40)] for q in [12,13,14,26,27,28]],dtype=np.int64)
        T=T[~full(A[:,T].transpose(1,0,2),p)]
        report['steps'].append([p,r,len(T)])
    report['unresolved']=T.tolist()
    return report
def cofactors(cols):
    # Exact integer-polynomial determinant modulo Phi_40, with independently
    # bounded real signs for the normalized kernel by complex ball arithmetic.
    ctx.prec=160
    z=s.Symbol('z')
    root=(acb(0,1)*arb.pi()/20).exp()
    def det(c):
        n=len(c);coeff=[0]*40
        for perm in permutations(c):
            k=sum(i*j for i,j in zip(perm,[12,13,14,26,27,28]))%40
            sign=(-1)**sum(a>b for a,b in combinations(perm,2))
            coeff[k]+=sign
        poly=sum(a*z**k for k,a in enumerate(coeff))
        return s.rem(poly,s.cyclotomic_poly(40,z),z)
    if det(cols)!=0:raise RuntimeError('full rank')
    def val(f):
        return sum(int(a)*root**j for (j,),a in s.Poly(f,z).terms())
    vec=[(-1)**i*val(det(cols[:i]+cols[i+1:])) for i in range(6)]
    if not abs(vec[0])>0:raise RuntimeError('rank 5 not established')
    # Conjugating the six rows permutes them. Uniqueness after normalization
    # therefore forces the kernel ratios to be real.
    ratios=[(v/vec[0]).real for v in vec]
    if not all(r<0 or r>0 for r in ratios):raise RuntimeError('ambiguous signs')
    positive=all(r>0 for r in ratios)
    return dict(columns=cols,ratios=list(map(str,ratios)),positive=positive,
                weights=[str(r/sum(ratios)) for r in ratios] if positive else [])
out=[inspect(4,39),inspect(5,32),inspect(6,21)]
if out[0]['unresolved'] or out[1]['unresolved']!=[[0,8,16,24,32]]:raise RuntimeError(out[:2])
exceptions=[cofactors(c) for c in out[2]['unresolved']]
if any(a['positive'] for a in exceptions):raise RuntimeError('shorter solution')
example=cofactors([0,2,4,12,20,22])
if not example['positive']:raise RuntimeError('six tap example')
print([(r['steps'],r['unresolved'][:4]) for r in out],example)
out=dict(ranks=out,exceptions=exceptions,example=example)
Path('horizons.json').write_text(json.dumps(out,indent=2)+'\n')
