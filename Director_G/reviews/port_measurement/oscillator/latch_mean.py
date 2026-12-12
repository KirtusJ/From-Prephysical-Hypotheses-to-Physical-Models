"""Exact time-integrated transient density. Rational sparse equations solved by FLINT."""
from latch import make,D,diagn,check,Path,json,np
from flint import fmpz_mat
from fractions import Fraction as Q

def mean(g,d=0,den=1):
    G=make(g,d,0,den)
    # Only the invariant transient sector reached from the initial diagonal is needed.
    # With g>0 the full transient system decays, hence this restriction is invertible.
    idx={0}
    V=G.tocsc()
    todo=[0]
    while todo:
        i=todo.pop()
        for k in V.indices[V.indptr[i]:V.indptr[i+1]]:
            if k%D!=D-1 and int(k) not in idx:
                todo.append(int(k));idx.add(int(k))
    j=sorted(idx);n=len(j)
    A=fmpz_mat((-G[j,:][:,j]).toarray().tolist())
    b=fmpz_mat(n,1,[2*den]+[0]*(n-1))
    v=A.solve(b)
    check(A*v==b,'exact occupation solve')
    t=[Q(str(v[i,0])) for i,k in enumerate(j) if k<D and diagn[k]]
    tau=sum(t)
    check(len(t)==25 and min(t)>0,'transient diagonal')
    # Adjoint lifetime observable, bounded above by its trace via positivity.
    check(n in (379,758),'sector size')
    c=fmpz_mat(n,1,[2*den*int(k<D and diagn[k]) for k in j])
    B=A.transpose()
    y=B.solve(c)
    check(B*y==c and Q(str(y[0,0]))==tau,'adjoint')
    diag=[Q(str(y[i,0])) for i,k in enumerate(j) if k<D and diagn[k]]
    bound=sum(diag)
    check(min(diag)>0 and len(diag)==25,'trace bound')
    print(g,d,den,n,float(tau),float(bound),float(tau/bound),flush=True)
    return dict(g=g,shift=d,den=den,n=n,mean=str(tau),value=float(tau),
                trace_bound=str(bound),initial_fraction=float(tau/bound),at_start=str(t[0]),occupations=list(map(str,t)))
if __name__=='__main__':
    rows=[mean(g,d) for g,d in [(1,0),(2,0),(8,0),(32,0),(1,1),(1,2),(1,4),(1,6),(2,6),(1,10)]]
    Path('latch_mean.json').write_text(json.dumps(rows,indent=2)+'\n')
