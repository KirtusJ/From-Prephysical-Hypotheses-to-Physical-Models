"""Construct a finite signed carrier for the five-tick stopping-record read."""
from collections import defaultdict
from fractions import Fraction
from itertools import combinations


def next_vertices(v, phase):
    tag, coordinate, rail = v
    if tag == "line":
        right = ("line",coordinate+1,"+")
        left = ("line",coordinate-1,"-") if coordinate>1 else tree("")
        return [(right,1),(left,-1 if rail=="-" else 1)]
    if coordinate=="100":
        return [(tree("00"),phase),(tree("01"),-phase)]
    return [(tree(coordinate+"0"),1),(tree(coordinate+"1"),1)]


def tree(word):
    return ("tree",word,"")


def finite_completion(phase, horizon=5):
    start=("line",1,"+")
    active={start}
    columns={}
    for _ in range(horizon):
        for v in active:
            columns[v]=next_vertices(v,phase)
        active={w for v in active for w,_ in columns[v]}
    vertices=set(columns)|active
    if len(vertices)%2:
        vertices.add(("aux",0,""))
    missing=iter(sorted(vertices-set(columns)))
    pairs=defaultdict(list)
    for col in list(columns.values()):
        pairs[tuple(sorted(w for w,_ in col))].append(dict(col))
    outputs=set()
    for pair,group in sorted(pairs.items()):
        assert not outputs.intersection(pair)
        outputs.update(pair)
        if len(group)==1:
            x,y=pair
            columns[next(missing)]=[(x,group[0][x]),(y,-group[0][y])]
        else:
            assert len(group)==2
    free=iter(sorted(vertices-outputs))
    for x,y in zip(free,free,strict=True):
        columns[next(missing)]=[(x,1),(y,1)]
        columns[next(missing)]=[(x,1),(y,-1)]
    assert set(columns)==vertices
    assert all(len({w for w,_ in col})==2 for col in columns.values())
    for c,d in combinations(columns.values(),2):
        assert sum(v*dict(d).get(w,0) for w,v in c)==0
    return columns


def trials(columns, tag_time):
    state={(("line",1,"+"),0):1}
    saved={}
    for clock in range(1,6):
        out=defaultdict(int)
        for (v,label),x in state.items():
            for w,gain in columns[v]:
                lab=clock if tag_time and v[0]=="line" and w[0]=="tree" else label
                out[w,lab]+=x*gain
        state=out
        mass=defaultdict(Fraction)
        for (v,_),x in state.items():
            mass[v]+=Fraction(x*x,2**clock)
        assert sum(mass.values())==1
        saved[clock]=mass
    return saved


if __name__=="__main__":
    for phase in (1,-1):
        cols=finite_completion(phase)
        plain,marked=[trials(cols,tagged) for tagged in (False,True)]
        def ports(r,clock):
            return [r[clock][tree(word)] for word in ("00","01")]
        for r in (plain,marked):
            assert r[1][tree("")]==Fraction(1,2) and r[3][tree("")]==Fraction(1,8)
            assert ports(r,3)==[Fraction(1,8)]*2
        assert ports(plain,5)==([0,Fraction(1,8)] if phase==1 else [Fraction(1,8),0])
        assert ports(marked,5)==[Fraction(1,16)]*2
        for v in cols:
            if v not in (tree("00"),tree("01")):
                assert plain[5][v]==marked[5][v]
        print(len(cols),"vertices, degree two; phase",phase,"coherent",ports(plain,5),"tagged",ports(marked,5))
