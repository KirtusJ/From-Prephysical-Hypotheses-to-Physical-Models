"""Independent cycle, graph and permutation replay for P80. Python 3.10+."""
from graphlib import TopologicalSorter
from itertools import permutations, product
from functools import lru_cache
from pathlib import Path
import sys


def need(test, what):
    if not test:
        raise ValueError(what)


def gate(k, b):
    q, a, f, t = [list(range(k))]+[list(range(i,i+b)) for i in (k,k+b,k+2*b)]
    def cycles(*parts):
        p = list(range(k+3*b))
        for c in parts:
            for i, j in zip(c,c[1:]+c[:1]):
                p[i] = j
        need(sorted(p)==list(range(len(p))), "permutation")
        return tuple(p)
    return ((cycles(q+t[:1]), cycles(q+a)),
            (cycles(*map(list,zip(a,t))), cycles(*map(list,zip(a,f)))),
            (2,)*(k+b)+(0,)*b+(1,)*b)


def graph(k,b):
    left,right,say = gate(k,b)
    count = arcs = first = gap = 0
    for x,y in product(range(2),repeat=2):
        init = [(i,None,0) for i in range(k)]
        todo = init.copy()
        edges = {}
        while todo:
            v = todo.pop()
            if v in edges:
                continue
            i,last,r = v
            need(say[i] != x*y, "wrong answer")
            edges[v] = []
            for side,action in enumerate((left[x],right[y])):
                d = 1 if last!=side else r+1
                if d<=b:
                    w = action[i],side,d
                    edges[v].append(w)
                    todo.append(w)
        count += len(edges)
        arcs += sum(map(len,edges.values()))
        # Cut every edge leading to an answer. Cycles now mean infinite silence.
        dep = {v:[w for w in ws if say[w[0]]==2] for v,ws in edges.items()}
        length = {}
        for v in TopologicalSorter(dep).static_order():
            length[v] = 1+max((length[w] for w in dep[v]),default=0)
        first = max(first,max(length[v] for v in init))
        gap = max(gap,max(length[v] for v in edges if say[v[0]]!=2))
    need((first,gap)==(k*(b+1)+b,(k+2)*(b+1)-1), "waits")
    return ("RUN",k,b,len(say),count,arcs,first,max(first,gap))


def relative(k,b):
    left,right,say = gate(k,b)
    n = len(say)
    allpairs = set(product(range(n),repeat=2))
    good = {(u,(u+i)%n) for u in range(n) for i in range(k)}
    for p in left+right:
        image = {(u,v):(u,(u+p[(v-u)%n])%n) for u,v in allpairs}
        need(set(image.values())==allpairs,"joint inverse")
        dest = [image[key] for key in good]
        for col in zip(*dest):
            need(all(col.count(j)==k for j in range(n)), "marginals")
    wrong = {(u,v) for u,v in allpairs if say[right[1][(v-u)%n]]==0}
    need(wrong.isdisjoint(good) and len(wrong)==n*b,"forbidden launch")
    return ("PAIR",k,b,n,len(allpairs)*4,len(good)*4,len(wrong))


def chain():
    left,right,say = gate(3,1)
    xl,yr,show = gate(27,9)
    cases = visits = worst = gap = period = hidden = check = 0
    # Compose leaf phase and root permutations before following the orbits.
    for raw in range(16):
        bits = [int(v) for v in f"{raw:04b}"[::-1]]
        answer = int(any(all(b) for b in (bits[:2],bits[2:])))
        @lru_cache(None)
        def step(a,b,c,p):
            i = (left[bits[0]] if p&1 else right[bits[1]])[a]
            j = (left[bits[2]] if p&2 else right[bits[3]])[b]
            mid = c if say[i]==2 else xl[say[i]][c]
            end = mid if say[j]==2 else yr[say[j]][mid]
            flash = say[i]!=2 and say[j]!=2 and show[mid]!=2 and show[end]==2
            return (i,j,end,3-p),flash
        for phase,l,r,m in product(range(4),range(3),range(3),range(27)):
            start = l,r,m,phase
            w = start
            hits = []
            for t in range(1,3889):
                w,flash = step(*w)
                hidden += flash
                a,b,c,_ = w
                check = (131*check+a+6*b+36*c)%65521
                if show[c]!=2:
                    need(show[c]==answer,"tree answer")
                    hits.append(t)
                if w==start:
                    break
            need(w==start and hits,"missing return")
            period = max(period,t)
            cases += 1
            visits += t
            worst = max(worst,hits[0])
            gap = max(gap,max(v-u for u,v in zip(hits,hits[1:]+[hits[0]+t])))
    need(max(worst,gap)<=270,"gap")
    return ("TREE",cases,visits,worst,gap,period,hidden,check)


def small(k):
    # Normal form for B=1 at equality, all K labels retained. The true and
    # false letters use k+2 and k+1 respectively. Last two symbols are unique.
    ps = list(permutations(range(k+3)))
    def delay(x,y,good):
        mx = 0
        for u in range(k):
            for a,b in ((x,y),(y,x)):
                s,hit = u,0
                for i in range(1,k+4):
                    mid = a[s]
                    s = b[mid]
                    if 2*k+3-good in (mid,s):
                        return 0
                    if not hit:
                        if mid==good:
                            hit = 2*i-1
                        elif s==good:
                            hit = 2*i
                    if s==u:
                        break
                if not hit:
                    return 0
                mx = max(mx,hit)
        return mx
    oks = {}
    masks = {}
    for x in ps:
        oks[x] = {y:w for y in ps if (w:=delay(x,y,k+2))}
        masks[x] = sum(1<<i for i,y in enumerate(ps) if y in oks[x])
    possible = [p for p in ps if max(p[:k])<=k]
    pairs = solutions = 0
    for x,y in product(possible,repeat=2):
        w = delay(x,y,k+1)
        if not w:
            continue
        compatible = sum((masks[x]&masks[z]).bit_count() for z in oks[y])
        if compatible:
            pairs += 1
            solutions += compatible
            need(w>=2*k+1 and (max(x[:k])<k or max(y[:k])<k),"rigidity")
    need(solutions,"empty small census")
    print("B=1, k, feasible (X1,Y1), feasible quadruples",k,pairs,solutions)


def main():
    rows = []
    for k,b in product(range(1,17),range(1,9)):
        rows.extend((graph(k,b),relative(k,b)))
    rows.append(chain())
    print(*rows[-1])
    if len(sys.argv)>1:
        txt = Path(sys.argv[1]).read_text(encoding="utf8",errors="replace").splitlines()
        expect = [" ".join(map(str,r)) for r in rows]
        need([v for v in txt if v.startswith(("RUN ","PAIR ","TREE "))]==expect,"guest rows")
        need(sum("Research ended DONE: exit 0 " in s for s in txt)==1 and
             not any(s.startswith(("FAIL ","Research ended FAILED","Research ended FAULT",
                                   "KERNEL STOPPED:")) for s in txt),"guest status")
        print("PASS",len(rows),"guest rows")
    for k in range(1,4):
        small(k)
    print("PASS 128 graphs, 128 relative lifts, 15552 tree preparations")


if __name__=="__main__":
    main()
