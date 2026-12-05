"""Retry P7 (k=8) and P8 (sites +-1,+-3, k=8) with one-hot Boolean encoding, restricted-growth symmetry breaking,
pseudo-Boolean equalities. Predicates as in check.py: expect unsat for both. Timeout -> reported UNKNOWN, not pass."""
import sys, itertools, z3
sys.path.insert(0, sys.argv[1])
import importlib.util
spec=importlib.util.spec_from_file_location('c',sys.argv[1]+'/check_defs.py'); c=importlib.util.module_from_spec(spec); spec.loader.exec_module(c)
def solve(items, eqlist, k, to):
    n=len(items); idx={p:i for i,p in enumerate(items)}
    b=[[z3.Bool('b%d_%d'%(i,j)) for j in range(k)] for i in range(n)]
    s=z3.Solver(); s.set('timeout',to)
    for i in range(n):
        s.add(z3.PbEq([(b[i][j],1) for j in range(k)],1))
        for j in range(min(i+1,k),k): s.add(z3.Not(b[i][j]))
        if i>0:
            for j in range(1,min(i+1,k)): s.add(z3.Implies(b[i][j], z3.Or([b[r][j-1] for r in range(i)])))
    E={}
    def e(p,q):
        key=(idx[p],idx[q])
        if key not in E:
            v=z3.Bool('e%d_%d'%key); E[key]=v
            s.add(v==z3.Or([z3.And(b[key[0]][j],b[key[1]][j]) for j in range(k)]))
        return E[key]
    for terms in eqlist:
        pos=[(e(p,q),1) for p,q,sg in terms if sg>0]; neg=[(e(p,q),1) for p,q,sg in terms if sg<0]
        if not pos and not neg: continue
        s.add(z3.Sum([z3.If(x,1,0) for x,_ in pos]+[z3.If(x,-1,0) for x,_ in neg])==0)
    return s.check()
mode=sys.argv[2]
if mode=='vertex':
    from collections import defaultdict
    eqs=defaultdict(lambda:[[],[]])
    for p,q in itertools.combinations(c.pre,2):
        d=c.dvec(p+(1,),q+(1,)); eqs[d][0 if p[5]==q[5] else 1].append((p,q,c.sigma(p)*c.sigma(q)))
    L=[x for a in eqs.values() for x in a if x]
    print('P7 vertex k=8 equations',len(L),solve(c.pre,L,8,int(sys.argv[3])),flush=True)
else:
    L=[pl for (x,d),pl in c.groups.items() if x in (-3,-1,1,3)]
    print('P8 position k=8 equations',len(L),solve(c.P6,L,8,int(sys.argv[3])),flush=True)
