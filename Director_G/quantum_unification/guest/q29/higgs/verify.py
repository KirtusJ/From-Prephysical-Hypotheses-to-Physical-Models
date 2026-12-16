import hashlib
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
APP = "Q29A_Higgs"
PINS = {
    "disk": "3bb422053c4a5265e5bfdc8e191d8080234c77220bbfa1936af13b2ee599cf65",
    "loader": "835c0c6ad6a1d65286ca1ec90ff4035637ae539d3cde1eace2b391c3b6e31d4b",
    "kernel": "52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550",
    "layout": "9237f5eac7b83a99fb2d20fe7becb4d7e960effc92959cd98bc493efc181443b",
}


def need(test, why):
    if not test:
        raise RuntimeError(why)


def digest(data):
    return hashlib.sha256(data).hexdigest()


from fractions import Fraction
from itertools import product


def roots():
    # Generate all D5 roots by simple reflections in the Dynkin basis.
    nodes = range(5)
    links = [(1,), (0,2), (1,3,4), (2,), (2,)]
    todo = [tuple(int(j==i) for j in nodes) for i in nodes]
    seen = set(todo)
    while todo:
        x = todo.pop()
        for i in nodes:
            y = list(x)
            y[i] = sum(x[j] for j in links[i])-x[i]
            y = tuple(y)
            if y not in seen:
                seen.add(y)
                todo.append(y)
    pos = [r for r in seen if min(r) >= 0]
    need(len(pos)==20 and len(seen)==40,"D5 root orbit")
    return pos


def dimensions():
    positive = roots()
    small = []
    def entry(*places):
        a = tuple(places.count(i) for i in range(5))
        dim = Fraction(1)
        for r in positive:
            dim *= Fraction(sum((x+1)*y for x,y in zip(a,r)), sum(r))
        need(dim.denominator==1,"Weyl dimension")
        if dim <= 77:
            small.append((places,int(dim)))
        return (*a,int(dim))
    for i in range(5):
        yield entry(i)
        for j in range(i,5):
            yield entry(i,j)
    yield entry(0,0,0)
    need(small==[((0,),10),((0,0),54),((1,),45),((3,),16),((4,),16)],
         "small representations")


# Terms are signed colour dimension, weak and right dimensions, and C charge.
# Sign distinguishes conjugates in complex colour representations.
six = [(3,1,1,2),(-3,1,1,-2)]
mixed = [(c,2,2,q) for c,_,_,q in six]
fermion = [(3,2,1,-1),(1,2,1,3),(-3,1,2,1),(1,1,2,-3)]
terms = {
    10: six+[(1,2,2,0)],
    16: fermion,
    -16: [(-c if abs(c)==3 else c,l,r,-q) for c,l,r,q in fermion],
    45: [(8,1,1,0),(3,1,1,-4),(-3,1,1,4),(1,1,1,0),
         (1,3,1,0),(1,1,3,0)]+mixed,
    54: [(6,1,1,4),(-6,1,1,-4),(8,1,1,0),(1,3,3,0),(1,1,1,0)]+mixed,
}


def branch(rep,diag,a,b):
    def restrict(l,r):
        if diag:
            return ((k,0) for k in range(abs(l-r)+1,l+r,2))
        return ((l,m) for m in range(1-r,r,2))
    states = [(c,k,q,a*q+b*m) for c,l,r,q in terms[rep] for k,m in restrict(l,r)]
    size = sum(abs(c)*k for c,k,_,_ in states)
    need(size==abs(rep),"restriction dimension")
    def sums(full):
        qs = [q for c,k,q,y in states if c==k==1 and (not full or not y)]
        return (len(qs),sum(qs),sum(q*q for q in qs))
    def index(full):
        return sum(c//3 for c,k,q,y in states if abs(c)==3 and k==2 and
                   (not full or y==c//3))
    return (1,rep,diag,a,b,size,*sums(False),*sums(True),index(False),index(True))


def expected():
    for a in dimensions():
        yield (0,*a)
    for rep in terms:
        for diag,a,b in ((0,-1,3),(0,-1,-3),(0,-1,2),(0,-1,0),(0,0,1),(1,-1,0)):
            yield branch(rep,diag,a,b)
    for f,b in product((-1,1),range(-3,4)):
        # SO(10) centralizer of the skew form and restriction to its SU(5) frame.
        z = 15 if b==0 else 25 if abs(b)==2 else 13
        yield (2,f,b,3-f*b,24,z,24 if f*b==-2 else 12)


def minima():
    # Necessary representation filters from the proof. Attainment uses the
    # displayed scalar backgrounds, not this integer enumeration.
    fields = (10,16,-16,45,54)
    cases = [[],[],[]]
    for n in product(*(range(1+77//abs(r)) for r in fields)):
        selection = tuple(r for r,k in zip(fields,n) for _ in range(k))
        cost = sum(map(abs,selection))
        if cost>77 or n[3]+n[4]==0:
            continue
        cases[0].append((cost,selection))
        if not n[2]:
            continue
        cases[1].append((cost,selection))
        if n[1]==n[2]:
            cases[2].append((cost,selection))
    winners = list(map(min,cases))
    need(winners==[(45,(45,)),(61,(-16,45)),(77,(16,-16,45))],"lower bounds")
    return winners


def payload(data):
    return [s for s in data.decode(errors="replace").splitlines() if s.startswith("Q29A ")]


def check(meta, data, rows):
    need(all(meta[k] == v for k, v in PINS.items()), "configuration")
    need(meta["application"] == APP and meta["qemu_reaped"] is True, "run")
    need(meta["source"] == digest((HERE/(APP+".c")).read_bytes()), "source")
    need(meta["serial"] == digest(data), "serial")
    serial = data.decode(errors="replace")
    need("UEFI v" in serial and "display: Bochs, 1920x1080" in serial, "display")
    need(meta["kernel"]+" (measured; equal" in serial, "kernel")
    need(re.fullmatch("[0-9a-f]{64}", meta["elf"]) and
         re.search(r"starting Research \(\d+ bytes, SHA-256 "+meta["elf"]+r"\)", serial),
         "program")
    need(serial.count("Research ended") == 1 and "Research ended DONE: exit 0 " in serial
         and "ended FAULT" not in serial and "KERNEL STOPPED:" not in serial, "exit")
    need(payload(data) == meta["payload"] == rows, "component mismatch")


def mutations(meta, data, rows):
    changes = [("Q29A fail 0", "Q29A fail 1"), ("DONE: exit 0", "DONE: exit 1"),
               (meta["elf"], "0"*64)]
    for row in rows[:-1]:
        for j in range(1, len(row.split())):
            fields = row.split()
            fields[j] = str(int(fields[j])+1)
            changes.append((row, " ".join(fields)))
    for old, new in changes:
        need(data.count(old.encode()) == 1, "ambiguity")
        changed = data.replace(old.encode(), new.encode(), 1)
        revised = dict(meta, serial=digest(changed), payload=payload(changed))
        try:
            check(revised, changed, rows)
        except RuntimeError:
            continue
        raise RuntimeError("mutation accepted")
    return len(changes)



def rank(rows):
    # Exact row reduction over Q. Sparse supports usually have size one or two.
    pivots = {}
    for v in rows:
        x = {i:Fraction(c) for i,c in enumerate(v) if c}
        while x:
            i = min(x)
            if i not in pivots:
                pivots[i] = x
                break
            y = pivots[i]
            ratio = x[i]/y[i]
            for j,c in y.items():
                x[j] = x.get(j,0)-ratio*c
                if not x[j]:
                    del x[j]
    return len(pivots)


def higgs():
    # Full holomorphic Hessian, independent of the character computation.
    # Units m=v=M=1. Basis of so(10,C) on C^5 plus its dual consists of
    # X,-X^t and the two skew off-diagonal blocks B,D.
    y = (-2,-2,-2,3,3,2,2,2,-3,-3)
    t = [i for i in range(32) if i.bit_count()%2==0]
    q = [sum(y[j] for j in range(5) if mask>>j&1) for mask in t]
    need(q.count(0)==1,"unique invariant hypercharge weight")
    vec, left, right = [], [], []
    for i,j in product(range(5),repeat=2):
        vec.append({(i,j):1,(5+j,5+i):-1})
        entry = {0:Fraction(-1,2)} if i==j else {}
        left.append(entry)
        right.append(entry)
    for i,j in product(range(5),repeat=2):
        if i<j:
            k = t.index((1<<i)+(1<<j))
            vec.extend([{(i,5+j):1,(j,5+i):-1},{(5+i,j):1,(5+j,i):-1}])
            left.extend([{}, {k:-1}])
            right.extend([{k:1}, {}])
    need(len(vec)==45,"adjoint basis")
    # Orbit tangents [T,A], T p, -b T. Only the vacuum row and column
    # of each spin matrix enter this computation.
    orbit = []
    for j,X in enumerate(vec):
        wt = {y[b]-y[a] for a,b in X}
        need(len(wt)==1,"root weight")
        w = [0]*77
        w[j] = wt.pop()
        for k,z in right[j].items():
            w[45+k] = z
        for k,z in left[j].items():
            w[61+k] = -z
        orbit.append(w)
    need(rank(orbit)==33,"gauge orbit")
    H = [[0]*77 for _ in range(77)]
    for j,X in enumerate(vec):
        for k,Z in enumerate(vec):
            for (a,b),z in X.items():
                # Polarize tr f(A) by differentiating its odd polynomial f'.
                H[j][k] += z*Z.get((b,a),0)*sum(
                    c*y[a]**u*y[b]**(d-1-u)
                    for d,c in ((5,1),(3,-13),(1,36)) for u in range(d))
    for a,b in product((45,61),repeat=2):
        H[a][b] += 2
    results = []
    for h in (0,1,Fraction(1440,19)):
        J = [line.copy() for line in H]
        for k,val in enumerate(q):
            a = {j:col[k] for j,col in enumerate(left) if k in col}
            b = {j:col[k] for j,col in enumerate(right) if k in col}
            a[61+k] = b[45+k] = val
            for i,j in product(a,b):
                J[i][j] += h*a[i]*b[j]
                J[j][i] += h*a[i]*b[j]
        need(all(not sum(line[i]*z for i,z in enumerate(v) if z)
                 for line in J for v in orbit),"gauge nullity")
        results.append(rank(J))
    need(results==[14,44,43],"Higgs Hessian")
    return results


def main():
    base = HERE/"logs"/APP
    meta = json.loads(base.with_suffix(".json").read_bytes())
    data = base.with_suffix(".serial").read_bytes()
    records = list(expected())
    need(len(records)==65,"coverage")
    rows = ["Q29A "+" ".join(map(str,r)) for r in records]+["Q29A fail 0"]
    check(meta,data,rows)
    count = mutations(meta,data,rows)
    print("Minimal additions for the three representation filters",minima())
    print("Auxiliary Higgs Hessian ranks at h=0,1,1440/19",higgs())
    print(f"PASS Q29.A | 21 dimensions, 30 restrictions, 14 stabilizers | {count} mutations rejected")


if __name__ == "__main__":
    main()
