"""Positive finite Gaussian comparator for the Q13.A guest tables.
Fill the diagonals to force strict positive definiteness. Compute all
ordinary moments by Gaussian integration by parts, combine independent
species, then remove set partitions recursively. No determinant inverse
or explicit path/cycle sum is used here. These are auxiliary vectors.
"""
from pathlib import Path
from functools import lru_cache
from itertools import product
import json
root=Path(__file__).resolve().parents[1]
def need(b,t):
    if not b:raise RuntimeError(t)

def law(case):
    last=2 if case%2==0 else -2
    edges={(0,1):2,(1,2):-1,(2,3):3,(3,4):1,(4,5):-2}
    m=[[1,0,0,0,0,last]]
    if case in (2,3):
        m=[[0]*6,[0]*6]
        edges[0,5]=last//2
    if case in (4,5):
        d=[1]*6 if case==4 else [1,-1,1,1,-1,-1]
        m=[[u*v for u,v in zip(d,w)] for w in
           ([-1,0,1,-1,0,1],[-3,-2,-1,0,1,2],[1]*6)]
        edges={(i,j):((i*j+2*i+2*j+1)%7-3)*d[i]*d[j]
               for i,j in product(range(6),repeat=2) if i<j}
    if case in (6,7):del edges[2,3]
    if case in (8,9):
        edges={(0,1):1 if case==8 else 3}
        m=[[1,last,0,0,0,0],[0]*6]
    return m,edges

def below(s):
    t=s
    while True:
        yield t
        if t==0:break
        t=(t-1)&s

def one(m,C,n):
    @lru_cache(None)
    def moment(b):
        if not any(b):return 1
        i=next(j for j,c in enumerate(b) if c)
        d=list(b)
        d[i]-=1
        s=m[i]*moment(tuple(d))
        for j,bj in enumerate(d):
            if bj and C[i][j]:
                d[j]-=1
                s+=bj*C[i][j]*moment(tuple(d))
                d[j]+=1
        return s
    values=[moment(tuple(2*((s>>j)&1) for j in range(n))) for s in range(1<<n)]
    moment.cache_clear()
    return values

def ordinary(means,edges,extra,diag):
    ids=list(range(6))+([extra] if extra is not None else [])
    n=len(ids)
    C=[[edges.get(tuple(sorted((a,b))),0) for b in ids] for a in ids]
    for j in range(n):
        need(C[j][j]==0 and sum(map(abs,C[j]))<diag+j,'strictly positive completion')
        C[j][j]=diag+j
    allm=[1]+[0]*((1<<n)-1)
    for mu in means:
        new=one([mu[j] for j in ids],C,n)
        allm=[sum(new[t]*allm[t^s] for t in below(s)) for s in range(1<<n)]
    cumulants=[0]*(1<<n)
    for s in range(1,1<<n):
        first=s & -s
        cumulants[s]=allm[s]-sum(cumulants[t]*allm[s^t] for t in below(s) if first&t and t!=s)
    return cumulants

def main():
    source=(root/'guest/logs/Q13_Chains.serial').read_bytes()
    payload=[tuple(map(int,s[4:].split())) for s in source.splitlines()
             if s.startswith(b'Q13 ') and not s.startswith(b'Q13 fail ')]
    need(payload[-1]==(570,2430,626100),'receipt')
    values={(j,s):v for j,s,*v in payload[:-1]}
    need(len(values)==len(payload)-1==570,'rows')
    total=0
    for diag in (21,53):
        for k in range(10):
            m,e=law(k)
            for a in [None,0,1,2,3,4,5]:
                f=ordinary(m,e,a,diag)
                for s in range(1,64):
                    if s.bit_count()<2 or (a is not None and not (s>>a)&1):continue
                    row=values[k,s]
                    need(len(row)==s.bit_count()+1,'arity')
                    if a is None:
                        u,t=s,row[0]
                    else:
                        u,t=s+64,row[1+(s % (1<<a)).bit_count()]
                    need(f[u]==t*(1<<(u.bit_count()-1)),(diag,k,a,s,t,f[u]))
                    total+=1
    need(total==4860,'cases')
    print('PASS Gaussian integration by parts, 140 positive completions,',total,'comparisons')
if __name__=='__main__':main()
