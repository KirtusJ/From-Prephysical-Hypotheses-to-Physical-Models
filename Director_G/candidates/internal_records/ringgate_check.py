"""Independent replay. Invert each prefix on all probe values at once."""
from itertools import combinations, product
from pathlib import Path
from math import comb
import sys


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


def build(q):
    if q == 4:
        # F4 labels 0, 1, u+1, u for u^2+u+1=0.
        mul = (0,3,1,2)
        return [tuple(mul[p ^ c] ^ c for p in range(4)) for c in range(4)]
    pts = range(5)
    perms = [tuple(y if i==x else x if i==y else i for i in pts)
             for x,y in combinations(pts,2)]
    return [tuple(perms.index(tuple(c[p[c[i]]] for i in pts)) for p in perms)
            for c in perms]


def extended():
    t = [(*r,4) for r in build(4)] + [tuple(range(5))]
    for a,b,c in product(range(5), repeat=3):
        require(t[c][t[b][a]] == t[t[c][b]][t[c][a]], "rack")
    def step(s, p):
        return tuple(t[s[i]][p[i]] for i in (-1,0,1))
    labels = list(product(range(5), repeat=3))
    require(all({step(s,p) for p in labels} == set(labels) for s in labels), "inverse")
    yield "RING", len(labels)**2, len(labels)
    for x,y in product(range(2), repeat=2):
        s, p = (x,y,0), (2,4,4)
        states,mask=[],0
        for i in range(6):
            p = step(s,p)
            require(x*y not in p, "incorrect event")
            states.append(100*p[0]+10*p[1]+p[2])
            mask |= int(1-x*y in p)<<i
        require(p==(2,4,4) and mask, "recurrence")
        yield "TRACE", 2*x+y, *states, mask


def census(q,b,n):
    t = build(q)
    domain = tuple(range(q))
    inv = [tuple(row.index(i) for i in domain) for row in t]
    clocks = (1<<(60*n))-1
    counters = [0]*6
    best = [None,None]
    count = 0
    allcuts = (1<<n)-1
    for i,j in combinations(range(n),2):
        for cs in product(domain, repeat=n-2):
            count += q
            times, cuts, quiet = [clocks]*q, [allcuts]*q, [True]*q
            quiet[0]=quiet[b]=False
            unsafe = [False]*q
            live = [True]*q
            earliest = [60*n+1]*q
            word=list(cs)
            word.insert(i,0)
            word.insert(j,0)
            for x,y in product((0,b),repeat=2):
                word[i],word[j]=x,y
                wanted, wrong = (0,b) if x==b==y else (b,0)
                yes,no,when=[0]*q,[0]*q,[0]*q
                back=domain
                tick=0
                while True:
                    for k,c in enumerate(word):
                        back = tuple(map(back.__getitem__,inv[c]))
                        good, bad = back[wanted], back[wrong]
                        yes[good] |= 1<<k
                        no[bad] |= 1<<k
                        when[good] |= 1<<tick
                        tick+=1
                        if tick<earliest[good]:
                            earliest[good]=tick
                        if tick<earliest[bad]:
                            earliest[bad]=tick
                    if back==domain:
                        break
                    require(tick<60*n, "period")
                require((60*n)%tick==0, "common period")
                repeat = clocks//((1<<tick)-1)
                for p in domain:
                    times[p] &= when[p]*repeat
                    cuts[p] &= yes[p] & ~no[p]
                    unsafe[p] |= bool(no[p])
                    live[p] &= bool(yes[p])
            for p in domain:
                good=live[p] and not unsafe[p]
                common=bool(times[p])
                first=(times[p] & -times[p]).bit_length()
                quiet[p] &= common and first==earliest[p]
                counters[0]+=common
                counters[1]+=quiet[p]
                counters[2]+=good
                counters[3]+=good and bool(cuts[p])
                counters[4]+=good and common
                counters[5]+=bool(cuts[p])
                for idx,take in enumerate((common,quiet[p])):
                    if take and (best[idx] is None or first<best[idx]):
                        best[idx]=first
    require(count==comb(n,2)*q**(n-1), "case count")
    return "LOOP",q,b,n,count,*counters,*(k or -1 for k in best)

def classify():
    from itertools import permutations
    for q in range(2,5):
        labels=range(q)
        perms=list(permutations(labels))
        conj={(c,b):tuple(c[b[c.index(i)]] for i in labels) for c,b in product(perms, repeat=2)}
        total,active=0,set()
        for t in product(perms, repeat=q):
            if any(t[c[i]]!=conj[c,t[i]] for c in t for i in labels):
                continue
            total+=1
            full={0}
            for _ in labels:
                full|={c[i] for i in full for c in t}
            if len(full)==q and t[0]!=t[1]:
                active.add(t)
        print("Racks, connected and query-sensitive",q,total,len(active))
        if q==4:
            p=(0,1,3,2)
            r=tuple(build(4))
            variants={r,tuple(conj[p,r[p[i]]] for i in labels)}
            require(active==variants,"four symbols")
        elif q==3:
            require(active=={((0,2,1),(2,1,0),(1,0,2))},"three symbols")
        else:
            require(not active,"two symbols")


def witnesses():
    def events(q,b,w,p):
        records=[]
        t=build(q)
        for x,y in product((0,b),repeat=2):
            a=p
            h=[]
            for k in range(1,60*len(w)+1):
                c=w[(k-1)%len(w)]
                a=t[x if c=='x' else y if c=='y' else c][a]
                if a in (0,b):
                    h.append((k,int(a==b)))
                if k%len(w)==0 and a==p:
                    break
            require(k%len(w)==0 and a==p,"period")
            records.append((k,h))
        return records
    four=events(4,1,['x','y',0],2)
    require(four==[(3,[(1,1)]),(6,[(1,1),(2,1)]),(6,[(3,1),(4,1)]),
                   (6,[(2,0),(3,0)])],"four-symbol example")
    relaxed=events(4,1,['x','y',0,2],2)
    for i,(_,L) in enumerate(relaxed):
        require({bit for t,bit in L if t%4==1}=={int(i!=3)},"cut-only")
    require((4,0) in relaxed[2][1],"other cuts")
    early=events(10,4,['x',5,'y',7,9],3)
    stable=events(10,4,['x',7,'y',7,9],2)
    require(early==[(10,[(7,1)]),(30,[(7,1),(8,1),(27,0)]),
                    (10,[(7,1)]),(10,[(7,0)])],"early event")
    require(stable==[(10,[(2,1)]),(10,[(2,1),(3,1)]),(30,[(3,1),(12,1)]),
                     (20,[(3,0),(4,0),(5,0),(11,0),(12,0)])],"stable events")
    for i,(d,L) in enumerate(stable):
        require((1+11%d,int(i!=3)) in L,"common step")
    for title,r in [("four",four),("restricted",relaxed),("fast",early),("stable",stable)]:
        print(title,r)

def main():
    classify()
    witnesses()
    rows=list(extended())
    for q,b,limit in [(4,1,6),(10,4,5),(10,7,5)]:
        for n in range(2,limit+1):
            rows.append(census(q,b,n))
    results=[" ".join(map(str,r)) for r in rows]
    for line in results:
        print(line)
    if len(sys.argv)>1:
        lines = Path(sys.argv[1]).read_text(encoding="utf8",errors="replace").splitlines()
        observed=[s for s in lines if s.startswith(("RING ","TRACE ","LOOP "))]
        require(results==observed,"guest rows")
        require(sum("Research ended DONE: exit 0 " in s for s in lines)==1 and
                not any(s.startswith(("FAIL ","Research ended FAILED","Research ended FAULT",
                                      "KERNEL STOPPED:")) for s in lines),"guest status")
        print("PASS 18 guest rows")
    print("PASS",sum(r[4] for r in rows if r[0]=="LOOP"),"preparations")


if __name__=="__main__":
    main()
