"""Exact Q10 fourth-order comparison. Polynomial basis X_i=a_i†/sqrt(2n).
One z or p at x=0 is multiplication or scaled differentiation. Keep every
intermediate state and impose resonance only after both factors have acted.
"""
from argparse import ArgumentParser
from collections import Counter,defaultdict
from itertools import combinations_with_replacement as tuples
from math import lcm
from pathlib import Path
import json

def need(b,msg):
    if not b:raise RuntimeError(msg)

def matrices(K,degree):
    # For all signs of energy and momentum record a two-letter operator
    # in each current, with the overall factor i and 1/length removed.
    modes=[(n,d,j) for n in range(1,2*K,2) for d in (1,-1) for j in (0,1)]
    base=range(len(modes))
    D=lcm(*(2*n for n,d,j in modes))**2
    ops=defaultdict(list)
    for i in base[::2]:
        n,d,_=modes[i]
        for j in base[1::2]:
            m,e,_=modes[j]
            for a in (-1,1):
                for b in (-1,1):
                    # Differentiation coefficient includes occupation later.
                    f=D//((2*n if a<0 else 1)*(2*m if b<0 else 1))
                    change=(a*n+b*m,a*n*d+b*m*e)
                    ops[change].append((i,j,a,b,f*(b*m-a*n),f*(b*m*e-a*n*d)))
    def apply(ket,op):
        i,j,a,b,t,s=op
        if (a<0 and i not in ket) or (b<0 and j not in ket):return
        k=list(ket)
        f=1
        for r,v in ((i,a),(j,b)):
            if v==1:k.append(r)
            else:
                f*=k.count(r)
                k.remove(r)
        return tuple(sorted(k)),f*t,f*s
    def charge(ket,d):
        # -i J for just one chirality in the linear polarization basis.
        for r,i in enumerate(ket):
            if modes[i][1]!=d:continue
            yield tuple(sorted(ket[:r]+ket[r+1:]+(i^1,))),1-2*(i%2)
    columns=physical=entries=terms=bad=0
    for count in range(degree+1):
        for initial in tuples(base,count):
            columns+=1
            if sum(modes[i][0]*modes[i][1] for i in initial)==0:physical+=1
            q=Counter()
            clipped=Counter()
            for (dt,dx),row in ops.items():
                rev=ops.get((-dt,-dx),())
                if not rev:continue
                for op in row:
                    u=apply(initial,op)
                    if not u:continue
                    mid,t,s=u
                    for v in rev:
                        z=apply(mid,v)
                        if not z:continue
                        end,f,g=z
                        terms+=1
                        q[end]+=t*f-s*g
                        if len(mid)<=degree:clipped[end]+=t*f-s*g
            want=Counter({initial:2*K*K*D*D})
            for mid,t in charge(initial,1):
                for end,s in charge(mid,-1):want[end]+=6*t*s*D*D
            need(q==want,('ordering',K,initial))
            entries+=sum(v!=0 for v in want.values())
            if clipped!=want:bad+=1
    need(0<bad<columns,'adverse truncation')
    return dict(labels=K,max_occupation=degree,columns=columns,
                zero_momentum=physical,terms=terms,nonzero=entries,
                bad_intermediate_cutoff=bad)
def main():
    p=ArgumentParser()
    p.add_argument('--save',type=Path)
    a=p.parse_args()
    d={'checks':[matrices(k,j) for k,j in [(1,6),(2,4),(3,3),(4,2)]]}
    if a.save:a.save.write_bytes((json.dumps(d,indent=2)+'\n').encode())
    print('PASS currents',d)
if __name__=='__main__':main()
