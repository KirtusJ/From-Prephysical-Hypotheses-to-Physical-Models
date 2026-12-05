"""Seven-step position identity, with optional globally additive write masks."""
from collections import defaultdict
from itertools import product, combinations
import argparse
import z3

def build(additive):
    solver=z3.SolverFor('QF_BV')
    words=list(product((-1,1), repeat=6))
    tags=[]
    masks={}
    endings=defaultdict(list)
    for i,w in enumerate(words):
        x=0
        vis=[0]*13
        tag=z3.BitVecVal(0,3)
        for tick,step in enumerate(w,1):
            vis[x+6]+=1
            x+=step
            # Gauge: zero every right edge and the unique all-left edge.
            # These edges form a spanning tree of the layered position graph.
            if additive and step==-1 and x != -tick:
                key=(tick,x)
                masks.setdefault(key,z3.BitVec(f'm{tick}_{x}',3))
                tag=tag^masks[key]
        vis[x+6]+=1
        tags.append(tag if additive else z3.BitVec(f't{i}',3))
        sign=(-1)**sum(a==b==-1 for a,b in zip(w,w[1:]))
        endings[x].append((i,vis,sign,w[-1]))
    constraints=defaultdict(list)
    for x,rows in endings.items():
        if not additive:
            # Labels can be permuted independently at each prefix site.
            for j,(i,*_) in enumerate(rows[:7]):
                solver.add(z3.ULE(tags[i],j))
        for (i,a,s,h),(j,b,t,k) in combinations(rows,2):
            d=tuple(v-w for v,w in zip(a,b))
            freq=min(d,tuple(-v for v in d))
            for step in (-1,1):
                sign=s*t*(-1 if step==-1 and h!=k else 1)
                constraints[x+step,freq].append((i,j,sign))
    for pairs in constraints.values():
        inds=[tags[i]==tags[j] for i,j,s in pairs]
        signs=[s for i,j,s in pairs]
        if len(set(signs))==1:
            solver.add(*[z3.Not(eq) for eq in inds])
        else:
            positive=[(eq if s==1 else z3.Not(eq),1) for eq,s in zip(inds,signs)]
            solver.add(z3.PbEq(positive,signs.count(-1)))
    return solver,tags,constraints,masks

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--additive',action='store_true')
    parser.add_argument('--seconds',type=int,default=30)
    args=parser.parse_args()
    solver,tags,constraints,masks=build(args.additive)
    solver.set(timeout=args.seconds*1000)
    result=solver.check()
    print('additive',args.additive,'result',result,flush=True)
    if result==z3.sat:
        m=solver.model()
        values=[m.eval(t,model_completion=True).as_long() for t in tags]
        assert all(sum(s for i,j,s in pairs if values[i]==values[j])==0
                   for pairs in constraints.values())
        print('Tags in lexicographic L,R prefix order:',values)
        if args.additive:
            print('Masks:',{k:m.eval(v,model_completion=True).as_long() for k,v in masks.items()})
