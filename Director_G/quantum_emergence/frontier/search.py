"""Two equal weights. Exact linear programs for the finite one-drift bound.

All variables w_r are unrestricted. The feasible origin gives a slack basis.
No external solver is used. This search is distinct from certificate replay.
"""
from math import comb,gcd
from fractions import Fraction as F


def constraints(n):
    """All unordered pairs (a,b), using the coefficients of t^(2r)."""
    k=n//2
    def row(a,b):
        return [sum((-1)**j*comb(b,j)*comb(a-b,2*r-2*j)
                    for j in range(min(b,r)+1))
                for r in range(1,k+1)]
    return [(m-b,b,row(m-b,b)) for m in range(1,n+1) for b in range(1+m//2)]


def test(q,why):
    if not q:
        raise ArithmeticError(why)


def solve(n,diag=False):
    test(n>=2,'range')
    tab=constraints(n)
    d=n//2
    # Each basic v_i = (R[i][d] - sum_j R[i][j] u_j) / D.
    # The last row is the objective w_1.
    R=[r+[a+b] for a,b,r in tab]+[[-1]+[0]*d]
    m=len(tab)
    D=1
    U=list(range(d))
    V=list(range(d,m+d))
    lengths=[]
    seen=set()
    while True:
        test(tuple(U) not in seen,'cycling')
        seen.add(tuple(U))
        red=R[m]
        enter=[(u,j) for j,u in enumerate(U)
               if red[j]<0 or (u<d and red[j]>0)]
        if not enter:
            break
        u,j=min(enter)
        s=1 if red[j]<0 else -1
        # Free variables never leave. Once no free variable enters, use Bland.
        finite=[(F(R[i][d],s*R[i][j]),v,i) for i,v in enumerate(V)
                if v>=d and s*R[i][j]>0]
        test(finite,'unbounded')
        ratio,v,i=min(finite)
        test(ratio>=0,'infeasible')
        A=R[i]
        delta=s*A[j]
        test(delta>0,'negative denominator')
        for l,B in enumerate(R):
            if i!=l:
                c=s*B[j]
                for t in range(d+1):
                    q,y=divmod(delta*B[t]-c*A[t],D)
                    test(not y,'division')
                    B[t]=q
                B[j]=-c
        R[i]=[s*x for x in A]
        R[i][j]=s*D
        D=delta
        U[j],V[i]=v,u
        if diag:
            lengths.append((i,j,max(abs(x).bit_length() for B in R for x in B)))
        else:
            lengths.append((i,j,D.bit_length()))
    w=[0]*d
    for i,v in enumerate(V):
        if v<d:
            w[v]=R[i][d]
    dual={u-d:R[m][j] for j,u in enumerate(U) if u>=d and R[m][j]}
    test(w[0]==R[m][d],'objective')
    tight=[]
    for i,(a,b,A) in enumerate(tab):
        g=(a+b)*D-sum(x*y for x,y in zip(A,w))
        test(g>=0,'primal')
        if not g:
            tight.append((a,b))
        test(dual.get(i,0)>=0 and not g*dual.get(i,0),'dual signs')
    test(sum((tab[i][0]+tab[i][1])*y for i,y in dual.items())==w[0],'dual objective')
    for j in range(d):
        test(sum(tab[i][2][j]*y for i,y in dual.items())==D*(j==0),'dual identity')
    factor=gcd(D,*w,*dual.values())
    y=[[tab[i][0],tab[i][1],dual[i]//factor] for i in sorted(dual)]
    return dict(depth=n,den=D//factor,w=[z//factor for z in w],dual=y),tight,lengths


if __name__=='__main__':
    from pathlib import Path
    import json
    rows=[solve(n)[0] for n in range(2,41)]
    src=json.dumps(rows,separators=(',',':'))+'\n'
    if src!=(Path(__file__).resolve().with_name('host.json')).read_text(encoding='ascii'):
        raise ValueError('coefficient search changed')
    print(len(rows),'complete finite programs reproduced')
