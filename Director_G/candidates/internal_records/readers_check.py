"""Read timing at the two physical cuts, independently of the C search.
Use immutable permutation tables, projections and complete return orbits.
Requires Python 3.10+ standard library only. Checks stay active under -O.
"""
from itertools import product, permutations, combinations
from functools import lru_cache
from math import lcm
from pathlib import Path
import sys


def require(b, msg):
    if not b:
        raise ValueError(msg)


def permutation(n, *cycles):
    p = list(range(n))
    for c in cycles:
        for x, y in zip(c, c[1:]+c[:1]):
            p[x] = y
    require(sorted(p) == list(range(n)), "permutation")
    return tuple(p)


def five():
    a, b, c, d = [permutation(5, *p) for p in
                  [[(0,4)], [(0,1)], [(0,3),(1,4)], [(1,2)]]]
    return table(a,b,c,d), (2,2,0,1,1)


def table(a,b,c,d):
    e = tuple(range(len(a)))
    return {(i,j):tuple(y[x[z]] for z in e)
            for i,x in enumerate([a,b,e]) for j,y in enumerate([c,d,e])}


@lru_cache(None)
def general(n):
    m = 3*n+1
    a = permutation(m,(0,2*n+1))
    b = permutation(m,tuple(range(n+1)))
    c = permutation(m,*[(j,2*n+j) for j in range(1,n+1)])
    d = permutation(m,*[(j,n+j) for j in range(1,n+1)])
    return table(a,b,c,d), tuple([2]*(n+1)+[0]*n+[1]*n)


def bound_check():
    # Detect an unsafe transition or any reachable all-silent cycle
    # under the run constraint, independently of the proof.
    for n in range(1,33):
        t,read = general(n)
        for x,y in product(range(2),repeat=2):
            goal=1-x*y
            start=(0,0,0)
            todo=[start]
            seen={start}
            adj={}
            for s,last,k in todo:
                outs=[]
                for side,letter in enumerate([(x,2),(2,y)]):
                    run=k+1 if side==last else 1
                    if run>n:
                        continue
                    nxt=t[letter][s]
                    require(read[nxt]!=1-goal,"unsafe stream")
                    z=(nxt,side,run)
                    if z not in seen:
                        seen.add(z)
                        todo.append(z)
                    if read[nxt]==2:
                        outs.append(z)
                adj[s,last,k]=outs
            deg=dict.fromkeys(todo,0)
            for outs in adj.values():
                for z in outs:
                    deg[z]+=1
            order=[z for z in todo if not deg[z]]
            length=dict.fromkeys(todo,0)
            for z in order:
                for w in adj[z]:
                    length[w]=max(length[w],length[z]+1)
                    deg[w]-=1
                    if not deg[w]:
                        order.append(w)
            require(len(order)==len(todo) and max(length.values())<=3*n+1,
                    "silent path")


def physical(tape, probe=(0,3)):
    # Apply whole point permutations to both endpoints.
    actions=[permutation(5,e) for e in tape]
    p=probe
    events=[]
    while True:
        for i,op in enumerate(actions):
            out=2
            if i==2 and p in ((0,1),(1,2)):
                out=int(p==(1,2))
            events.append(out)
            p=tuple(sorted(op[a] for a in p))
        if p==probe:
            return events
        require(len(events)<300,"orbit")


def tape(i):
    code=((0,1),(1,2))
    return (code[i//2],(2,3),code[i%2],(2,3),(3,4))


def sources():
    rows=[]
    for i in range(4):
        events=physical(tape(i))
        single,=[(k,v) for k,v in enumerate(events) if v!=2]
        k,v=single
        require(v==int(i!=3),"source")
        rows.append(("SOURCE",i,k,v,len(events)))
    return rows


def local():
    table5,r=five()
    original = physical(tape(1))
    changed = physical(tape(1),(0,1))
    require(original[:4]==[2,2,1,2] and changed[:4]==[2,2,0,2],"preparation")
    copy=[permutation(3,(0,2)),permutation(3,(1,2)),(0,1,2)]
    for op in table5.values():
        require(len({(op[s],copy[r[s]][d]) for s,d in product(range(5),range(3))})==15,
                "inverse")
    yield "INVERSE",135
    count=0
    for n in range(1,65):
        for op in general(n)[0].values():
            require(len(set(op))==len(op),"joint inverse")
            count+=len(op)
    yield "FAMILY",64,count
    for disable,i in product(range(2),repeat=2):
        s,d=0,2
        row=["LOCAL",disable,i]
        for x,y in zip((original,changed)[i][:4],original[:4]):
            d=copy[r[s]][d]
            s=table5[2 if disable else x,y][s]
            row.extend((r[s],d))
        require(d==(2 if disable else i),"cut")
        yield row


def inputs(u,v,i,j):
    # Phase i means i steps through the source trajectory before launch.
    _,_,a,x,m=u
    _,_,b,y,n=v
    return tuple((x if (t+i)%m==a else 2, y if (t+j)%n==b else 2)
                 for t in range(lcm(m,n)))


def run(word, model):
    ops,r=model
    s=0
    emitted=[]
    states=[]
    while True:
        for pair in word:
            s=ops[pair][s]
            states.append(s)
            emitted.append(r[s])
        if not s:
            break
        require(len(states)<len(word)*len(r),"recurrence")
    return states,emitted


def timing(out,goal):
    require(set(out)<={2,goal} and goal in out,"safety or silence")
    at=[k+1 for k,v in enumerate(out) if v==goal]
    gap=max(j-i for i,j in zip(at,at[1:]+[len(out)+at[0]]))
    return at[0],gap,len(at)


def merge(u,v):
    goal=1-u[3]*v[3]
    total=wrong=missX=missY=first=gap=period=0
    h=1
    model=five()
    for i,j in product(range(u[-1]),range(v[-1])):
        w=inputs(u,v,i,j)
        state,out=run(w,model)
        start,mx,count=timing(out,goal)
        first=max(first,start)
        gap=max(gap,mx)
        total+=count
        period=max(period,len(out))
        d=2
        for k,s in enumerate(state):
            if k and out[k-1]!=2:
                d=out[k-1] if d==2 else 2
            h=(131*h+7*s+d)%65521
        for side in range(2):
            changed=tuple(tuple(1-z if j==side and z!=2 else z
                                for j,z in enumerate(p)) for p in w)
            target=1-(u[3]^int(side==0))*(v[3]^side)
            _,r=run(changed,model)
            _,g=run(changed,general(3))
            timing(g,target)
            wrong+=int(1-target in r)
            missX+=int(side==0 and target not in r)
            missY+=int(side==1 and target not in r)
    return "MERGE",u[1],v[1],u[-1]*v[-1],goal,first,gap,period,total,wrong,missX,missY,h

def tree(src):
    # Independently form periodic outputs of the two inner readers.
    words={}
    for a,b in product(range(4),repeat=2):
        _,r=run(inputs(src[a],src[b],0,0),five())
        words[a,b]=r
    most=gap=count=0
    h=1
    root=general(61)
    for d,c,b,a in product(range(4),repeat=4):
        u,v=words[a,b],words[c,d]
        word=tuple((u[k%len(u)],v[k%len(v)]) for k in range(lcm(60,len(u),len(v))))
        states,out=run(word,root)
        target=1-(1-int(a!=3)*int(b!=3))*(1-int(c!=3)*int(d!=3))
        _,g,k=timing(out,target)
        gap=max(gap,g)
        count+=k
        most=max(most,len(states))
        for s in states:
            h=(131*h+s)%65521
    require(gap<=183,"gap")
    return "TREE",256,most,gap,count,h


def small(src):
    from json import loads
    import re
    text=Path(__file__).with_name("PortReader.lean").read_text()
    model,_=five()
    for name,pair in [("x0",(0,2)),("x1",(1,2)),("y0",(2,0)),("y1",(2,1))]:
        found=re.search(rf"def {name} : Perm := (\[.*\])",text)
        require(found and tuple(loads(found[1]))==model[pair],"Lean permutation mismatch")
    words={(i,j):set() for i,j in product(range(2),repeat=2)}
    for u,v in product(src,repeat=2):
        for i,j in product(range(u[-1]),range(v[-1])):
            w=inputs(u,v,i,j)
            word=tuple((x!=2)+2*(y!=2) for x,y in w if (x,y)!=(2,2))
            words[u[3],v[3]].add(word)
    for (x,y),group in words.items():
        listed=loads(re.search(rf"def phases{x}{y} .* := (\[.*\])",text)[1])
        require(sorted(group)==sorted(map(tuple,listed)), "Lean schedule coverage")
    require(sum(map(len,words.values()))==48,"joint schedules")
    def accepts(P,R,x,y,substeps):
        wanted=2 if x*y else 3
        wrong=5-wanted
        for word in words[x,y]:
            s=0
            seen=False
            for _ in range(4):
                for i in word:
                    if i&1:
                        s=P[s]
                        if substeps:
                            if s==wrong:
                                return False
                            seen |= s==wanted
                    if i&2:
                        s=R[s]
                    if s==wrong:
                        return False
                    seen |= s==wanted
                if s==0:
                    break
            if not seen:
                return False
        return True
    perms=list(permutations(range(4)))
    for sub in (False,True):
        count=0
        for p,r in product(perms, repeat=2):
            if accepts(p,r,1,1,sub):
                left=[g for g in perms if accepts(g,r,0,1,sub)]
                right=[g for g in perms if accepts(p,g,1,0,sub)]
                count+=sum(accepts(a,b,0,0,sub) for a,b in product(left,right))
        require(count==(4 if sub else 0),"observation phase")
        print("four-state candidates", "substeps" if sub else "tick ends",count)


def main():
    source=sources()
    small(source)
    bound_check()
    merged=[merge(u,v) for u,v in product(source,repeat=2)]
    require([sum(row[j] for row in merged) for j in (3,9,10,11)]==[4900,0,0,200],"counts")
    require(max(row[6] for row in merged)==61,"source bound")
    expected=source+list(local())+merged+[tree(source)]
    output=[" ".join(map(str,row)) for row in expected]
    for row in output:
        print(row)
    if len(sys.argv)>1:
        lines=Path(sys.argv[1]).read_text(encoding="utf8",errors="replace").splitlines()
        records=("SOURCE ","INVERSE ","FAMILY ","LOCAL ","MERGE ","TREE ")
        require(output==[s for s in lines if s.startswith(records)],"guest rows")
        require(sum("Research ended DONE: exit 0 " in s for s in lines)==1 and
                not any(s.startswith(("FAIL ","Research ended FAILED","Research ended FAULT",
                                      "KERNEL STOPPED:")) for s in lines),"guest status")
        print("PASS 27 guest rows")
    print("PASS 4900 phases, 9800 substitutions, 256 trees, bounded runs 1..32")


if __name__=="__main__":
    main()
