"""Necessary tag distinctions from signed visit differences at a single vertex."""
from collections import defaultdict
from itertools import combinations, product
import networkx as nx
import z3

def study(t, labels=8):
    bins=defaultdict(list)
    for w in product('RL',repeat=t):
        x=0
        v=[0]*(2*t-1)
        for a in w:
            v[x+t-1]+=1
            x+=1 if a=='R' else -1
        s=(-1)**sum(a==b=='L' for a,b in zip(w,w[1:]))
        bins[x,w[-1]].append((''.join(w),v,s))
    best=(0,None,[])
    for end, group in bins.items():
        frequencies=defaultdict(list)
        for (u,a,s),(v,b,r) in combinations(group,2):
            d=tuple(i-j for i,j in zip(a,b))
            key=min(d,tuple(-i for i in d))
            frequencies[key].append((u,v,s*r))
        graph=nx.Graph()
        graph.add_nodes_from(u for u,_,_ in group)
        for pairs in frequencies.values():
            if len({s for _,_,s in pairs})==1:
                graph.add_edges_from((u,v) for u,v,_ in pairs)
        clique=max(nx.find_cliques(graph),key=len)
        if t==7:
            tags={u:z3.BitVec(u,3) for u,_,_ in group}
            solver=z3.Solver()
            solver.set(timeout=12000)
            if labels < 8:
                solver.add(*[z3.ULT(tag,labels) for tag in tags.values()])
            for i,u in enumerate(sorted(clique)):
                solver.add(tags[u]==i)
            for pairs in frequencies.values():
                if len({s for _,_,s in pairs})==1:
                    solver.add(*[tags[u]!=tags[v] for u,v,_ in pairs])
                else:
                    solver.add(z3.Sum([z3.If(tags[u]==tags[v],s,0)
                                       for u,v,s in pairs])==0)
            result=solver.check()
            print('vertex',end,'unrestricted labels',labels,result,flush=True)
            if result==z3.sat:
                model=solver.model()
                assignment={u:model.eval(tag,model_completion=True).as_long()
                            for u,tag in tags.items()}
                assert all(sum(s for u,v,s in pairs if assignment[u]==assignment[v])==0
                           for pairs in frequencies.values())
        if len(clique)>best[0]:
            best=(len(clique),end,sorted(clique))
    print(t,best)

if __name__=='__main__':
    for labels in (6,7,8): study(7, labels)
