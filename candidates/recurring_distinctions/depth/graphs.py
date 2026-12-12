"""Second enumeration. Build the quotient first and lift its Euler tours.
No calls into census.py. Only compare at the end.
"""
from itertools import combinations
from pathlib import Path
from collections import Counter
import json


def require(ok, msg):
    if not ok:
        raise RuntimeError(msg)


def graphs(h):
    # Number vertices by discovery. For each pair of newly discovered
    # vertices label them in either order, since later rows are still free.
    m=2**h
    rows=[]
    deg=[0]*m
    def generate(found):
        if len(rows)==m:
            yield tuple(rows)
            return
        if len(rows)>=found:
            return
        old=[x for x in range(found) if deg[x]<2]
        for fresh in range(min(m-found,2)+1):
            for choice in combinations(old,2-fresh):
                nxt=choice+tuple(range(found,found+fresh))
                rows.append(nxt)
                for v in nxt:
                    deg[v]+=1
                if no_collision():
                    yield from generate(found+fresh)
                for v in nxt:
                    deg[v]-=1
                rows.pop()
    def no_collision():
        # Partial walks on assigned rows. A collision cannot be undone.
        for row in rows:
            reached=row
            for _ in range(h-1):
                reached=[y for v in reached if v<len(rows) for y in rows[v]]
                if len(reached)!=len(set(reached)):
                    return False
        return True
    yield from generate(1)


def tours(rows):
    # Fix the first directed edge to quotient out the choice of start.
    used={(0,rows[0][0])}
    vertices=[0]
    def grow(x):
        if len(used)==2*len(rows):
            require(x==0, 'Euler circuit')
            yield tuple(vertices)
            return
        vertices.append(x)
        for y in rows[x]:
            if (x,y) not in used:
                used.add((x,y))
                yield from grow(y)
                used.remove((x,y))
        vertices.pop()
    yield from grow(rows[0][0])


def signature(visits):
    # The lexicographically least vertex trace over rotations and
    # first-appearance renamings is invariant under digraph relabelling.
    words=[]
    for k in range(len(visits)):
        lab={}
        words.append(tuple(lab.setdefault(x,len(lab)) for x in visits[k:]+visits[:k]))
    return min(words)


def lift(rows,d):
    # At depth d−1 the endpoint set is the union of the pairs reached
    # after d−2 edges from the pair of Sx.
    n=2*len(rows)
    reps={}
    count=0
    for seq in tours(rows):
        count+=1
        t=signature(seq)
        j=tuple(t.index(v,i+1) if t.index(v)==i else t.index(v) for i,v in enumerate(t))
        nexts=[{t[(i+1)%n] for i,x in enumerate(t) if x==v} for v in range(len(rows))]
        powers=[frozenset([v]) for v in range(len(rows))]
        for _ in range(d-2):
            powers=[powers[x] | powers[y] for x,y in nexts]
        r=[powers[t[(i+1)%n]] for i in range(n)]
        bits=''.join('1' if r[(i+1)%n]==r[(j[i]+1)%n] else '0' for i in range(n))
        reps[t]=(bits,len(set(r)))
    require(count>0,'no tour')
    return min(reps),reps,count


def graph_test(d):
    types={}
    count=0
    for rows in graphs(d-1):
        count+=1
        key,props,total=lift(rows,d)
        if key in types:
            require(types[key]==(props,total),'relabeling')
        types[key]=(props,total)
    independent={}
    data=[]
    for key,(props,total) in sorted(types.items()):
        require(independent.keys().isdisjoint(props.keys()),'overlap')
        independent.update(props)
        wins=Counter(len({(s+s)[i:i+d] for i in range(len(s))}) for s,_ in props.values())
        data.append(dict(canonical_trace=''.join(map(str,key)), rooted_edge_tours=total,
                         classes=len(props),addresses=dict(sorted(wins.items()))))
    print('depth',d,'graph types',len(types),'classes',len(independent),data,flush=True)
    return independent,dict(depth=d,discovery_presentations=count,types=data)


def compare(results,record):
    d=record['d']
    observed={}
    for row in record['representatives']:
        j=row['J']
        seq=tuple(min(i,x) for i,x in enumerate(j))
        # Rotate the mark string by the same amount as the vertex trace.
        t=signature(seq)
        offsets=[]
        for k in range(len(seq)):
            lab={}
            if tuple(lab.setdefault(x,len(lab)) for x in seq[k:]+seq[:k])==t:
                offsets.append(k)
        s=row['D']
        require(len(seq)//len(offsets)==row['rotations'],'stabilizer')
        require(len({(s+s)[i:i+d] for i in range(len(s))})==row['addresses'],'window count')
        require(t not in observed,'duplicate representative')
        for k in offsets:
            require(results[t]==(s[k:]+s[:k],row['row_types']),'mark or type')
        observed[t]=True
    require(observed.keys()==results.keys() and len(results)==record['classes'],'class set')
    require(sum(r['rotations'] for r in record['representatives'])==record['passing'],'label count')


if __name__=='__main__':
    runs=[graph_test(d) for d in (2,3,4)]
    records=json.loads(Path('census.json').read_text())
    require([r['d'] for r in records]==[2,3,4],'depths')
    for (results,_),rec in zip(runs,records):
        compare(results,rec)
    Path('graphs.json').write_text(json.dumps([r for _,r in runs],indent=2)+'\n')
    print('PASS independent class sets, marks, rotations, row counts and decoder counts')
