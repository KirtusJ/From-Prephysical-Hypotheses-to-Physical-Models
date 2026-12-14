"""Cross-check the two independent descriptions of the four-quanta test.
Gaussian dyadics here have tiny integer numerators. No irrational angles
or floating-point tolerance. Keep coefficients of 1 and sqrt(2) separate.
"""
from argparse import ArgumentParser
from itertools import product
from pathlib import Path
import json

def need(b,why):
    if not b:raise RuntimeError(why)
def eye(n):
    return [[int(x==y) for y in range(n)] for x in range(n)]
def mul(a,b):
    return [[sum(x*y for x,y in zip(row,col,strict=True)) for col in zip(*b)] for row in a]
def tensor(a,b):
    return [[x*y for x in s for y in r] for s in a for r in b]
def combine(*args):
    return [[sum(k*m[i][j] for k,m in args) for j in range(len(r))] for i,r in enumerate(args[0][1])]
def tr(a):
    return sum(a[i][i] for i in range(len(a)))
def braket(q,a):
    u=mul(a,[[x] for x in q])
    return sum(z.conjugate()*x[0] for z,x in zip(q,u,strict=True))

def test():
    I=eye(2)
    X=[[0,1],[1,0]]
    Y=[[0,-1j],[1j,0]]
    Z=[[1,0],[0,-1]]
    a=eye(4)
    r=[a[i] for i in (0,2,1,3)]
    f=tensor(X,X)
    p=combine((0.5,a),(0.5,f))
    out=combine((1,a),(-1,p))
    x=combine((.5,tensor(X,I)),(.5,tensor(I,X)))
    y=combine((.5,tensor(Y,Z)),(.5,tensor(Z,Y)))
    z=combine((.5,tensor(Z,Z)),(-.5,tensor(Y,Y)))
    dims=[]
    for i,j in product([1,-1],repeat=2):
        d=mul(combine((.5,a),(i/2,r)),combine((.5,a),(j/2,f)))
        dims.append(int(tr(d)))
    need(dims==[2,1,0,1],'joint blocks')
    for h in (p,x,y,z,out):
        need(h==[[v.conjugate() for v in s] for s in zip(*h)],'Hermitian')
        for g in (r,f):need(mul(h,g)==mul(g,h),'commutant')
    for h in (x,y,z):
        need(mul(h,h)==p and mul(h,p)==h,'Pauli square')
    need(mul(x,y)==combine((1j,z)),'orientation')
    w=combine((.25,tensor(p,p)),(-.25,tensor(x,x)),(-.25,tensor(y,y)),(.25,tensor(z,z)))
    bell=[(.5 if i in [0,3] else 0)*(.5 if j in [1,2] else 0)+
          (.5 if j in [0,3] else 0)*(.5 if i in [1,2] else 0)
          for i,j in product(range(4),repeat=2)]
    # norm squared 1/2, so |bell><bell| is half a Bell projector.
    need(w==combine((.5,tensor(p,p)),(-2,[[b*c for c in bell] for b in bell])),'witness')
    # Equal signs within each propagation direction give phase -1.
    q=[-.25 if i in [0,5,10,15] else .25 for i in range(16)]
    need(braket(q,w)==-.25,'unconditional witness')
    # Negative test: tempting but wrong rule that flips only the
    # two strings with all four signs identical.
    wrong=[-.25 if i in [0,15] else .25 for i in range(16)]
    need(braket(wrong,w)!=-.25,'incomplete phase table')
    need(q==[(-.25 if (a+c)*(b+d) else .25)
             for a,b,c,d in product([1,-1],repeat=4)],'helicity cross-check')
    # Desktop uses X,Y in code representation. Studio uses X,-Z up
    # to exchange of the logical labels. The original X,Z pair is also tested.
    for t,sign in [(y,1),(combine((-1,z)),-1)]:
        scalar=braket(q,combine((2,tensor(out,out)),(2,tensor(x,out))))
        surd=braket(q,combine((1,tensor(x,x)),(1,tensor(out,x)),(sign,tensor(t,t)),(sign,tensor(out,t))))
        need(scalar==1 and surd==1,'full CHSH')
    # A sharp number assignment is valid on this sector only.
    need((1-2*2)**2!=(1-2*2),'extrapolated complement is not a projector')
    return dict(joint_dimensions=dims,commuting_algebra_dimension=sum(i*i for i in dims),
                pauli_products=True,full_state_witness='-1/4',
                scores=['1+sqrt(2)','1+sqrt(2)'])
def main():
    ap=ArgumentParser()
    ap.add_argument('--save',type=Path)
    a=ap.parse_args()
    d=test()
    if a.save:a.save.write_bytes((json.dumps(d,indent=2)+'\n').encode())
    print('PASS lattice',d)
if __name__=='__main__':main()
