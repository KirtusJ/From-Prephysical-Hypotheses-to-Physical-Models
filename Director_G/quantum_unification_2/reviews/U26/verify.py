"""Independent homogeneous cohomology, line geometry and receipt checks for U26."""
from fractions import Fraction as Q
from hashlib import sha256
from itertools import product
from math import lcm
from pathlib import Path
import json
import re

APP = "U26_Incidence"
HERE = Path(__file__).resolve().parent
PINS = {
    "disk": "3bb422053c4a5265e5bfdc8e191d8080234c77220bbfa1936af13b2ee599cf65",
    "loader": "9e0046b0f9c083a8f7151af7ebf61f726531fc85b20c8d2897dc22a21496e76c",
    "kernel": "52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550",
    "layout": "9237f5eac7b83a99fb2d20fe7becb4d7e960effc92959cd98bc493efc181443b",
}
CORNERS = [5, 2, 4, 7, 4, 1, 2, 2]
P = dict(zip(product((0, 2), repeat=4), CORNERS + CORNERS[::-1]))
V = ((1,0,0,-3), (0,-1,2,1), (0,0,-1,1), (1,-1,-3,3),
     (-1,0,3,0), (-1,2,-1,-2))
H = ((1,0,-1,-2), (-1,0,2,1), (0,0,-1,1))


def need(ok, label):
    if not ok:
        raise RuntimeError(label)


def kernel(rows):
    """Constrain a rational vector space one equation at a time."""
    n = len(rows[0])
    basis = [[Q(i == k) for i in range(n)] for k in range(n)]
    for equation in rows:
        v = [sum(a*b for a,b in zip(u,equation)) for u in basis]
        i = next((j for j,a in enumerate(v) if a), None)
        if i is not None:
            basis = [[a-v[j]*b/v[i] for a,b in zip(u,basis[i])]
                     for j,u in enumerate(basis) if j != i]
    result = []
    for row in basis:
        d = lcm(*(a.denominator for a in row))
        result.append([int(a*d) for a in row])
    return result


def rank(rows, prime):
    pivots = {}
    for r in rows:
        a = [t % prime for t in r]
        while any(a):
            j = next(i for i,t in enumerate(a) if t)
            if j not in pivots:
                s = pow(a[j], -1, prime)
                pivots[j] = [(s*t) % prime for t in a]
                break
            a = [(b-a[j]*c) % prime for b,c in zip(a,pivots[j])]
    return len(pivots)


def orbit(degrees, q, sign):
    return [(q,1), (tuple(d-i for d,i in zip(degrees,q)),sign)]


def expand(groups, coeffs):
    return [(index,a*b) for g,a in zip(groups,coeffs) if a for index,b in g]


def alphas(char):
    # (-5,-4,3) in y,z,w, projected to x-degree 0 or 2
    terms = [orbit((3,2,3),a,(-1)**(char%2))
             for a in product(range(2),range(3),range(4)) if sum(a)%2 == char//2]
    mat = [[sum(s*P.get((i,j-k,n,d-l),0) for (j,n,l),s in term) for term in terms]
           for i,k,d in product(range(3),range(2),range(6))]
    basis = kernel(mat)
    need((len(terms),len(basis)) == (12,6), "4-6 kernel")
    return [expand(terms,u) for u in basis]


def es(char,h):
    # Use j=1,l=2 or 3 and their partners. No other entries of p occur.
    tail = {(2,0):1,(2,2):2,(3,1):3} if h//2 else {(2,1):1,(3,0):2,(3,2):3}
    ps = [((i,l,v),s*t) for a,t in tail.items()
          for (i,l,v),s in orbit((1,3,2),(0,*a),-(-1)**(h%2))]
    terms = [orbit((1,1,3,3),a,-(-1)**((char^h)%2))
             for a in product((1,),range(2),(2,3),range(4)) if (sum(a)+1)%2 == (char^h)//2]
    # Both y rows are retained.
    mat = [[sum(s*t for (j,k,l,v),s in term for (i,b,w),t in ps
                if i+j == 1 and b == l and v+w == d and k == r) for term in terms]
           for r,d in product(range(2),range(6))]
    basis = kernel(mat)
    need((len(terms),len(basis)) == (8,5), "H0 kernel")
    return [expand(terms,u) for u in basis]


def smooth(t, p):
    x,z,w = t
    grad = []
    for y in (0,2):
        row = [(a*c, (i,n,v)) for (i,j,n,v),a in P.items() if j == y
               for c in [x**i*z**n*w**v]]
        need(sum(a for a,_ in row) % p == 0, "point of Z")
        grad.append([sum(a*m[k] for a,m in row) for k in range(3)])
    return rank(grad,p) == 2


def images(t,p):
    return [tuple((s*pow(a,k,p)) % p for a in t) for s,k in ((1,1),(-1,1),(1,-1),(-1,-1))]


def points(p):
    # Eliminate x instead of w.
    squares = {}
    for x in range(1,p):
        squares.setdefault(x*x%p,[]).append(x)
    ans = []
    for Z,W in product(squares,repeat=2):
        a,b,c,d = [sum(v*Z**(k//2)*W**(m//2) for (i,j,k,m),v in P.items() if (j,i)==pair)%p
                   for pair in product((0,2),repeat=2)]
        if (a*d-b*c)%p:
            continue
        need(b or d, "unexpected whole x fibre")
        X = (-a*pow(b,-1,p) if b else -c*pow(d,-1,p))%p
        for t in product(squares.get(X,()),squares[Z],squares[W]):
            if t==min(images(t,p)):
                need(len(set(images(t,p)))==4 and smooth(t,p), "free smooth orbit")
                ans.append(t)
    return sorted(ans)


def beta_value(coeffs,t,p):
    x,z,w=t
    left, right = [0,0],[0,0]
    # Use opposite z charts. Terms in z^-1 vanish by the kernel condition.
    for (j,n,l),a in coeffs:
        k = j%2
        for i,d in product((0,2),repeat=2):
            b = a*x**i*w**(l+d)
            if n:
                right[k] -= b*P[i,j-k,0,d]*pow(z,-1-n,p)
            if n<2:
                left[k] += b*P[i,j-k,2,d]*z**(1-n)
    need(all((a-b)%p == 0 for a,b in zip(left,right)), "chart disagreement")
    return tuple(a%p for a in right)


def e_value(coeffs,t,p):
    x,z,w=t
    return tuple(sum(a*x**j*z**l*w**v for (j,k,l,v),a in coeffs if k==d)%p for d in (0,1))


def forms(h,t,p):
    x,z,w=t
    # Eliminate x from P0 by antisymmetrizing the two y equations.
    E=[0]*5
    for (i,j,k,m),a in P.items():
        if j: continue
        for n,v in product((0,2),repeat=2):
            E[k+n] += (-1)**(i//2)*a*P[2-i,2,n,v]*w**(v+m)
    need(sum(a*z**k for k,a in enumerate(E))%p==0,"eliminant")
    # Negative chart primitive in z.
    u=[-sum(E[k]*pow(z,k-i-1,p) for k in range(i+1)) for i in range(4)]
    aux=[(u[i]*w**j+(-1)**(h%2)*x*u[3-i]*w**(2-j))%p
         for i,j in product(range(4),range(3)) if (i+j+1)%2==h//2]
    G=(z*(1+x*x*w*w),z*(x*x+w*w),w*(1+x*x*z*z),w*(x*x+z*z))
    return aux,sum((i+1)*v for i,v in enumerate(G)),G[0]


def values(c,h,pts,p):
    aa,ee=alphas(c),es(c,h)
    def ev(t):
        a=[beta_value(b,t,p) for b in aa]
        r=[e_value(b,t,p) for b in ee]
        k,g,g0=forms(h,t,p)
        return ([(u*y-v*x)%p for u,v in a for x,y in r]
                +[q*g%p for q in k]+[q*g0%p for q in k])
    rows=[ev(t) for t in pts]
    for t,v in zip(pts[:3],rows):
        x,z,w=t
        _,d,j,_=images(t,p)
        for a,r in ((d,(-1)**((h^3)//2)),(j,(-1)**((h^3)%2)*pow(x**3*z*w**8,-1,p))):
            need(ev(a)==[q*r%p for q in v],"deck action")
    rho = [rank([r[:30] for r in rows],p),
           rank([r[:36] for r in rows],p),
           rank([r[:30]+r[36:] for r in rows],p)]
    need(rho==[14,18,16] and rank([r[30:36] for r in rows],p)==6,"incidence")
    return len(aa),len(ee),*rho

def infinite_order():
    # Eliminate the first square coordinate on the genus-one quotient.
    table = [[0]*3 for _ in range(3)]
    for (i,j,k,m),a in P.items():
        if j: continue
        for n,v in product((0,2), repeat=2):
            table[(k+n)//2][(m+v)//2]+=(-1)**(i//2)*a*P[2-i,2,n,v]
    need(not any(a%3 for row in table for a in row),"content")
    a,b,c=[[t//3 for t in row] for row in table]
    q=[sum(b[i]*b[j]-4*a[i]*c[j] for i,j in product(range(3),repeat=2) if i+j==d)
       for d in range(5)]
    need(q==[28,108,133,108,28],"elliptic discriminant")
    # Sylvester matrix of q and its derivative. Count affine and infinite fibres.
    sylvester=[[0]*k+q+[0]*(2-k) for k in range(3)]
    dq=[i*q[i] for i in range(1,5)]
    sylvester+=[[0]*k+dq+[0]*(3-k) for k in range(4)]
    for p,n in ((11,16),(13,10)):
        need(q[-1]%p and rank(sylvester,p)==7,"bad elliptic reduction")
        vals=[sum(q[j]*w**j for j in range(5)) for w in range(p)] + [q[-1]]
        need(sum((y*y-v)%p==0 for y in range(p) for v in vals)==n,"elliptic points")
    # Koszul on the three squared coordinates for O(-2,-6,8).
    domain=list(product(range(3),range(7),range(7)))
    mat=[[P.get((2*(a-i),y,2*(b-j),2*(l-c)),0) for a,b,c in domain]
         for y,i,j,l in product((0,2),range(2),range(6),range(8))]
    need(len(mat)==192 and len(domain)==rank(mat,157)==147,"square of quotient line")


def geometry():
    def theta(lines,i):
        return tuple(-sum(k[i]*k[j] for k in lines) for j in range(4) if j!=i)
    for i in range(4):
        need(sum(k[i] for k in V)==sum(k[i] for k in H)==0,"traces")
        need(sum(theta(V+H,i))*8==96, "total axis degree")
    pairs=[(i,j) for i in range(4) for j in range(i+1,4)]
    xi=[-4-sum(k[i]*k[j] for k in V+H) for i,j in pairs]
    need(xi==[-1,4,-3,-3,4,-1], "Chow coefficients at split")
    need(all(sum(2*d for pair,d in zip(pairs,xi) if l not in pair)==0
             for l in range(4)), "homological test")
    need(theta(V,1)==(3,1,8) and theta(H,1)==(0,0,0),"y lines")
    need(sum(theta(H,0))*8==48,"hidden x")
    A,B,C,D = [[P[i,j,k,l] for k,l in product((0,2),repeat=2)]
               for i,j in product((0,2),repeat=2)]
    flatten = [[P[i,j,k,l] for i,k in product((0,2),repeat=2)]
               for j,l in product((0,2),repeat=2)]
    def det(mat):
        if not mat:
            return 1
        return sum((-1)**i*v*det([r[:i]+r[i+1:] for r in mat[1:]]) for i,v in enumerate(mat[0]))
    need(det(flatten)==432,"degree-zero discrepancy")
    def fibre(Z,W):
        if W is None:
            return tuple(b+d*Z for a,b,c,d in (A,B,C,D))
        return tuple(a+b*W+c*Z+d*Z*W for a,b,c,d in (A,B,C,D))
    def elim(a,b,c,d):
        return a*c-b*d, a*a+c*c-b*b-d*d
    need(elim(*A)==(6,-12) and elim(*B)==(6,15),"graph resultants")
    need(fibre(1,-1)==(0,3,-3,0) and fibre(-2,0)==(-3,0,0,3)
         and fibre(Q(-1,2),None)==(Q(-3,2),0,0,Q(3,2)), "graph fibres")
    for t in (1,-1):
        a,b,c,d=fibre(t,t)
        need(a*d-b*c!=0,"no simultaneous interior basepoint")
    # No simultaneous zero for the two elementary syzygies on x=0.
    # (W^2+6W+2)=0 is irreducible, hence a nonzero remainder suffices.
    def rem(row):
        while len(row)>2:
            top=row.pop()
            row[-1]-=6*top
            row[-2]-=2*top
        return tuple(row)
    def mul(s,t):
        out=[0]*(len(s)+len(t)-1)
        for j,x in enumerate(s):
            for k,y in enumerate(t):
                out[j+k]+=x*y
        return out
    for num,den in (([4,4,1],[0,9]),([0,1],[9,12,4])):
        total=[a+b for a,b in zip(mul([4,1],den)+[0],mul([2,2],num)+[0])]
        need(rem(total)!=(0,0),"syzygies at x=0")
    for h in range(2):
        # Rank three survives on either single k. This is the complementary
        # graph variation used to preserve the three H0 equations.
        rows = ((0,1,0),(2,0,3)) if h==0 else ((1,0,2),(0,3,0))
        for parity in (0,1):
            cols=[[0]*v+list(row)+[0]*(3-v) for l,row in enumerate(rows)
                  for v in range(4) if (l+v)%2==parity]
            need(len(cols)-len(kernel(list(zip(*cols))))==3,"graph adjustment")


def expected():
    geometry()
    infinite_order()
    rows=[]
    for p,n in ((157,60),(229,64)):
        pts=points(p)
        need(len(pts)==n,"orbit census")
        if p==157:
            rows.append(f"U26 points {p} {n} {n} .")
        for c,h in product(range(4),repeat=2):
            v=values(c,h,pts,p)
            if p==157:
                rows.append("U26 ranks "+" ".join(map(str,(c,h,*v)))+" .")
    return rows+["U26 fail 0"]


def digest(data):
    return sha256(data).hexdigest()


def payload(data):
    return [line.decode("ascii") for line in data.splitlines() if line.startswith(b"U26 ")]


def check(receipt, data, reference, source):
    need(all(receipt[k] == v for k, v in PINS.items()), "configuration")
    need(receipt["application"] == APP and receipt["qemu_reaped"] is True, "run")
    need(receipt["source"] == source and receipt["serial"] == digest(data), "digest")
    text = data.decode(errors="replace")
    need("UEFI v" in text and "display: Bochs, 1920x1080" in text, "boot")
    need(receipt["kernel"]+" (measured; equal" in text, "kernel")
    starts = re.findall(r"starting Research \(\d+ bytes, SHA-256 ([0-9a-f]{64})\)", text)
    need(starts == [receipt["elf"]], "ELF")
    need(text.count("Research ended") == 1 and "Research ended DONE: exit 0 " in text
         and "ended FAULT" not in text and "KERNEL STOPPED:" not in text, "exit")
    rows = payload(data)
    need(rows == receipt["payload"] == reference, "cochain ranks or transcript")


def changes(rows, elf):
    for row in rows[:-1]:
        fields = row.split()
        for i in range(2,len(fields)-1):
            edited = fields.copy()
            edited[i] = str(int(edited[i])+1)
            yield row, " ".join(edited)
    yield "U26 fail 0", "U26 fail 1"
    yield "DONE: exit 0", "DONE: exit 1"
    yield elf, "0"*64


def main():
    rows = expected()
    base = HERE / "logs" / APP
    receipt = json.loads(base.with_suffix(".json").read_bytes())
    data = base.with_suffix(".serial").read_bytes()
    source = digest((HERE / (APP+".c")).read_bytes())
    check(receipt,data,rows,source)
    rejected = 0
    for old, new in changes(rows, receipt["elf"]):
        need(old != new and data.count(old.encode()) == 1, "mutation")
        altered = data.replace(old.encode(), new.encode(), 1)
        edited = dict(receipt, serial=digest(altered), payload=payload(altered))
        try:
            check(edited, altered, rows, source)
        except RuntimeError:
            rejected += 1
        else:
            raise RuntimeError("mutation accepted")
    print(f"PASS U26 | {len(rows)} records | 16 character pairs | ranks 14+6 -> 18 "
          f"| 60 and 64 smooth orbits | {rejected} mutations rejected")


if __name__=="__main__":
    main()
