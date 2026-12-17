import re,sys,json,hashlib
from pathlib import Path
BASE=Path(__file__).resolve().parent
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def check(x,reason):
    if not x:raise ArithmeticError(reason)
def payload(d):
    out=BASE/d
    facts=json.loads((out/'bounds.json').read_text('utf8'))
    check(facts["application"]=="LINES" and facts["qemu_reaped"] is True,"status")
    for key,name in (("source","guest.c"),("solver","bounds.c"),("cases","cases.h"),("loader","launch.py")):
        check(digest(BASE/name)==facts[key],"bad input")
    sig=(out/'bounds.serial').read_bytes()
    check(hashlib.sha256(sig).hexdigest()==facts['serial'],"bad serial")
    lines=sig.decode('utf8').splitlines()
    check(any(facts["kernel"]+" (measured; equal" in s for s in lines),"kernel")
    check(any("starting Research (" in s and facts["elf"] in s for s in lines),"elf")
    check(len([s for s in lines if s.startswith("Research ended DONE: exit 0 after ")])==1,"failed exit")
    check(not any("ended FAULT" in s or "KERNEL STOPPED:" in s for s in lines),"fault")
    check(facts["kernel"]=="52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550","pinned kernel")
    check(facts["disk"]=="3bb422053c4a5265e5bfdc8e191d8080234c77220bbfa1936af13b2ee599cf65","pinned image")
    data=[s for s in lines if s.startswith("LINES ")]
    check(data==facts["payload"] and data[-1]=="LINES fail 0","payload")
    return [list(map(int,s.split()[1:])) for s in data[:-1]]

from itertools import product
from math import gcd
from collections import Counter

def checkgroup(n):
    def closure(basis):
        S={(0,0)}
        for a,b in basis:
            S={((u+k*a)%n,(v+k*b)%n) for k in range(n) for u,v in S}
        return frozenset(S)
    labels=list(product(range(n),repeat=2))
    def local(u,v):return (u[0]*v[1]-u[1]*v[0])%n==0
    def dual(S):
        return frozenset(v for v in labels if all(local(u,v) for u in S))
    # Grow all isotropic groups, breaking when saturated.
    old={frozenset({(0,0)})}
    marked=set()
    while old:
        u=old.pop()
        if u in marked:continue
        marked.add(u)
        H=dual(u)
        q=next(iter(H-u),None)
        if q is not None:
            # Adjoin one generator at a time.
            for x,y in H-u:
                W=frozenset(((a+k*x)%n,(b+k*y)%n) for k in range(n) for a,b in u)
                if W not in marked:old.add(W)
    sat={h for h in marked if dual(h)==h}
    N=Counter(closure((u,v)) for u in labels for v in labels if local(u,v))
    check(set(N)==marked,"pair coverage")
    sym=0
    result=[]
    for p in range(1,n+1):
        if n%p:continue
        m=n//p
        sym+=gcd(p,m)
        j=len(result)
        for r in range(p):
            H=closure(((p,0),(r,m)))
            check(H in sat,"missing maximal subgroup")
            sat.remove(H)
            R=min(u*u+v*v for u in range(-n,n+1) for v in range(-n,n+1)
                  if (u%n,v%n) in H and (u%n or v%n))
            row=[n,p,r,p,m,n//gcd(p,r),R,N[H],j+(r%gcd(p,m)),m,p]
            if n==6:row.append(sum(1<<(a+n*b) for a,b in H))
            result.append(row)
    check(not sat,"missing HNF image")
    return [[n,len(result),sym,sum(v for h,v in N.items() if len(h)<n),
            sum(v for h,v in N.items() if len(h)==n)],*result]

def verify(data):
    rows=[]
    for n in range(2,13):
        block=checkgroup(n)
        rows+=block
        if n in (4,6,12):print(*block[0])
    check(rows==data,"enumeration")
    print("Receipt and",len(data),"rows verified")
if __name__=="__main__":
    verify(payload(sys.argv[1] if len(sys.argv)>1 else 'Run1'))
