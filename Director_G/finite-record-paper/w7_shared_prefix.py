"""Check the two final rails together at the seventh step."""
from collections import defaultdict
from itertools import combinations, product
from w7_partition_certificate import search

def shared_groups():
    prefixes=[]
    for word in product((-1,1),repeat=6):
        if sum(word):
            continue
        x=0
        visits=[0]*13
        for a in word:
            visits[x+6]+=1
            x+=a
        visits[6]+=1
        sign=(-1)**sum(a==b==-1 for a,b in zip(word,word[1:]))
        prefixes.append((word[-1],visits,sign))
    groups=defaultdict(list)
    for i,j in combinations(range(len(prefixes)),2):
        a,u,s=prefixes[i]
        b,v,r=prefixes[j]
        d=tuple(x-y for x,y in zip(u,v))
        freq=min(d,tuple(-x for x in d))
        groups[freq,a==b].append((i,j,s*r))
    return list(groups.values())

if __name__=='__main__':
    for n in (8,9,10):
        if search('both',n,shared_groups()):
            break
