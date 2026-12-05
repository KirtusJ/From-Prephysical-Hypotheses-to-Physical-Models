"""Encode the four inner position marginals from complete seven-step histories."""
from collections import defaultdict
from itertools import combinations, product
import sys
import z3

groups=defaultdict(list)
by_vertex=defaultdict(list)
tags={}
prefix_sites=defaultdict(list)
for path in product((-1,1),repeat=7):
    sites=[0]
    for step in path: sites.append(sites[-1]+step)
    prefix=path[:-1]
    if prefix not in tags:
        tags[prefix]=z3.BitVec('label_'+''.join('R' if s==1 else 'L' for s in prefix),3)
        prefix_sites[sites[-2]].append(prefix)
    if abs(sites[-1]) in (1,3):
        visits=tuple(sites[:-1].count(x) for x in range(-6,7))
        sign=(-1)**sum(pair==(-1,-1) for pair in zip(path,path[1:]))
        by_vertex[sites[-1],path[-1]].append((prefix,visits,sign))
for (site,rail),paths in by_vertex.items():
    for (p,v,a),(q,w,b) in combinations(paths,2):
        delta=tuple(x-y for x,y in zip(v,w))
        freq=min(delta,tuple(-x for x in delta))
        groups[site,freq].append((tags[p]==tags[q],a*b))
goal=z3.Goal()
for prefixes in prefix_sites.values():
    for i,p in enumerate(prefixes[:7]): goal.add(z3.ULE(tags[p],i))
for terms in groups.values():
    positives=[e for e,s in terms if s==1]
    negatives=[e for e,s in terms if s==-1]
    # Exactly len(negatives) true literals encodes equality of the two counts.
    literals=positives+[z3.Not(e) for e in negatives]
    goal.add(z3.PbEq([(lit,1) for lit in literals],len(negatives)))
cnf,=z3.Then('simplify','bit-blast','pb2bv','bit-blast','tseitin-cnf')(goal)
with open(sys.argv[1],'w',encoding='ascii',newline='\n') as out:
    for line in cnf.dimacs().splitlines():
        if not line.startswith('c '): print(line,file=out)
print('Coefficient equations:',len(groups))
