"""Exhaust signed pair constraints by splitting partitions, without a SAT solver."""
from collections import defaultdict
from itertools import combinations, product

def constraints(end):
    paths=[]
    for w in product((-1,1),repeat=7):
        x=0
        visits=[0]*13
        for step in w:
            visits[x+6]+=1
            x+=step
        if (x,w[-1])==end:
            sign=(-1)**sum(a==b==-1 for a,b in zip(w,w[1:]))
            paths.append((visits,sign))
    groups=defaultdict(list)
    for i,j in combinations(range(len(paths)),2):
        a,s=paths[i]
        b,t=paths[j]
        d=tuple(x-y for x,y in zip(a,b))
        groups[min(d,tuple(-x for x in d))].append((i,j,s*t))
    return list(groups.values())

def search(end,limit,groups=None):
    if groups is None:
        groups=constraints(end)
    forb=[set() for _ in range(20)]
    mixed=[]
    for group in groups:
        if len({s for i,j,s in group})==1:
            for i,j,s in group:
                forb[i].add(j)
                forb[j].add(i)
        else:
            mixed.append(group)
    order=[]
    while len(order)<20:
        v=max(set(range(20))-set(order),key=lambda i:(len(forb[i]&set(order)),len(forb[i]),-i))
        order.append(v)
    # Relabel histories in branching order. At depth d all pairs ending at
    # history d have known equality; unassigned pairs can only add their sign.
    rank={v:i for i,v in enumerate(order)}
    pairs=[[] for _ in order]
    lower=[0]*len(mixed)
    upper=lower.copy()
    for g,group in enumerate(mixed):
        for i,j,s in group:
            a,b=sorted((rank[i],rank[j]))
            pairs[b].append((a,g,s))
            lower[g]+=min(s,0)
            upper[g]+=max(s,0)
    excluded=[[rank[j] for j in forb[i] if rank[j]<k] for k,i in enumerate(order)]
    tags=[-1]*20
    nodes=0
    def visit(k,used):
        nonlocal nodes
        nodes+=1
        if k==20: return True
        banned={tags[i] for i in excluded[k]}
        for a,g,s in pairs[k]:
            lower[g]-=min(s,0)
            upper[g]-=max(s,0)
        labels=range(min(used+1,limit))
        for label in (reversed(labels) if limit>=8 else labels):
            if label in banned: continue
            tags[k]=label
            for a,g,s in pairs[k]:
                if tags[a]==label:
                    lower[g]+=s
                    upper[g]+=s
            possible=all(lo<=0<=hi for lo,hi in zip(lower,upper))
            if possible and visit(k+1,max(used,label+1)): return True
            for a,g,s in pairs[k]:
                if tags[a]==label:
                    lower[g]-=s
                    upper[g]-=s
        for a,g,s in pairs[k]:
            lower[g]+=min(s,0)
            upper[g]+=max(s,0)
        return False
    possible=visit(0,0)
    print(end,limit,possible,nodes,flush=True)
    return possible

if __name__=='__main__':
    for end in ((1,1),(-1,-1)):
        assert not search(end,7)
        assert search(end,8)
