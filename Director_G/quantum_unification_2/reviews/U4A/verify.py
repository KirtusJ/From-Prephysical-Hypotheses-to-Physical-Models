"""U4A. Independent exact outer bounds, realizations and guest comparison. Python 3.10+."""
from hashlib import sha256
from itertools import combinations, permutations, product
from math import isqrt, factorial
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
APP = "U4A_Finiteness"
PINS = {
    "loader": "9e0046b0f9c083a8f7151af7ebf61f726531fc85b20c8d2897dc22a21496e76c",
    "disk": "3bb422053c4a5265e5bfdc8e191d8080234c77220bbfa1936af13b2ee599cf65",
    "kernel": "52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550",
    "elf": "401f77a97355788a2fb307cdc3f96456077ab262e8f7401fe3eedf233071f05f",
    "source": "42a97048133cbebd3d4d4e19c82a4e8ddfad2d208762bf42e65e75a6a896c6f2",
}


def need(ok, why):
    if not ok:
        raise ValueError(why)


def dot(x, y):
    return sum(i*j for i, j in zip(x, y, strict=True))


def grams():
    """Choose a before r. Then isolate c by completing the PSD square."""
    for p in range(0, 13, 2):
        for q in range(p, 25-p, 2):
            if p+q == 24 and p < 12:
                continue
            for a in range(-isqrt(p*q), isqrt(p*q)+1):
                U = p+q+2*a
                mx = 12+2*p if not U else 24-p+(24-p-q)*(12-p)//U
                if p+q == 24:
                    mx = 12
                minor = p*q-a*a
                for r in range(q, mx+1, 2):
                    for b in range(-isqrt(p*r), isqrt(p*r)+1):
                        radius = isqrt(q*r)
                        lo, hi = max(-radius, -12-a-b), radius
                        if p:
                            width = isqrt(minor*(p*r-b*b))
                            lo = max(lo, (a*b-width+p-1)//p)
                            hi = min(hi, (a*b+width)//p)
                        for c in range(lo, hi+1):
                            yield p, q, r, a, b, c


def det(g):
    p, q, r, a, b, c = g
    return (p*q-a*a)*r + 2*a*b*c - p*c*c - q*b*b


def apex(g, delta):
    """Original column coordinates of w with denominator 2*delta."""
    p, q, r, a, b, c = g
    x, y, z = 12+a+b-c, 12+a+c-b, 12+b+c-a
    u = (q*r-c*c)*x + (b*c-a*r)*y + (a*c-q*b)*z
    v = (b*c-a*r)*x + (p*r-b*b)*y + (a*b-p*c)*z
    w = (a*c-q*b)*x + (a*b-p*c)*y + (p*q-a*a)*z
    return (u*x+v*y+w*z)//(4*delta), (u, v, w)


def cone(g):
    p, q, r, a, b, c = g
    s = a+b+c
    i, j, k = p+q+2*a, p+r+2*b, q+r+2*c
    x, y, z = p+s, q+s, r+s
    return ((i, x, y), (x, j, z), (y, z, k)), (12+a, 12+b, 12+c)


def upper(g, delta):
    """Return Gram rank and integer upper bound on d."""
    p, q, r, a, b, c = g
    if delta > 0:
        cap, x = apex(g, delta)
        depth = sum(x)-2*max(x)
        if depth >= 2*delta:
            return 3, cap
        if depth >= 0:
            return 3, cap+r
    elif max(p*q-a*a, p*r-b*b, q*r-c*c) == 0:
        return (1, 72) if r else (0, 0)
    K, h = cone(g)
    best = 0
    for i in range(3):
        u = K[i][i]
        if u and h[i] > 0:
            best = max(best, h[i]*h[i]//u)
        for j in range(i):
            v, s = K[j][j], K[i][j]
            minor = u*v-s*s
            if minor <= 0:
                continue
            x, y = v*h[i]-s*h[j], u*h[j]-s*h[i]
            if x < 0 or y < 0:
                continue
            k = 3-i-j
            if delta == 0 and K[i][k]*x+K[j][k]*y > h[k]*minor:
                continue
            best = max(best, (h[i]*x+h[j]*y)//minor)
    return (3 if delta else 2), best+r


def wedge(a, b):
    return a[0]*b[1]-a[1]*b[0]


def strict(P, Q, R, Y):
    """Rank two. Solve Bx=Y with a free coordinate and intersect open intervals."""
    B = P, Q, R
    i, j, k = next((i,j,3-i-j) for i,j in combinations(range(3),2) if wedge(B[i], B[j]))
    h = wedge(B[i], B[j])
    x, z = wedge(Y, B[j]), wedge(B[i], Y)
    u, v = wedge(B[k], B[j]), wedge(B[i], B[k])
    if h < 0:
        h, x, z, u, v = -h, -x, -z, -u, -v
    a, b = x+z, h-u-v
    # Each (t,s) requires t+s*lambda>0. Components scale as (x-u*l,z-v*l,h*l,h).
    cond = ((0,1), (x,-u), (z,-v), (a-h,b), (a+h-2*x,b+2*u), (a+h-2*z,b+2*v), (a+h,b-2*h))
    return (all(t>0 for t,s in cond if s == 0) and
            all(t*g < r*s for t,s in cond if s>0 for r,g in cond if g<0))


def a2(n):
    m = isqrt(2*n//3)
    return [(a,b,-a-b) for a in range(-m,m+1) for b in range(-m,m+1) if 2*(a*a+a*b+b*b) == n]


def rank_two_tail(g, limit):
    p, q, r, a, b, c = g
    if any(t % 3 for t in (p*q-a*a,p*r-b*b,q*r-c*c)):
        return
    candidates = [(n,y) for n in range(1784,limit+1,2) for y in a2(n)]
    for P,Q,R in product(a2(p),a2(q),a2(r)):
        if (dot(P,Q),dot(P,R),dot(Q,R)) != (a,b,c):
            continue
        for n,y in candidates:
            x, z, t = dot(P,y), dot(Q,y), dot(R,y)
            if x+z > 12+a or x+t > 12+b or z+t > 12+c or not strict(P,Q,R,y):
                continue
            even = all(sum(row) % 2 == 0 for row in zip(P,Q,R,y))
            yield n, max(map(abs,y)), even


def canonical(t):
    p,q,r,d,a,b,c = t
    M = ((p,a,b,c),(a,q,c,b),(b,c,r,a),(c,b,a,d))
    return min(tuple(M[i][i] for i in ix)+tuple(M[ix[0]][j] for j in ix[1:])
               for ix in permutations(range(4)))


def equality(g, rank, delta):
    """All four caps tight. Opposite pair products agree."""
    p,q,r,a,b,c = g
    if not p or a+b+c != -12:
        return
    u = (-c,-b,-a)
    m = ((p,a,b),(a,q,c),(b,c,r))
    if rank == 3:
        _, x = apex(g,delta)
        den = 2*delta
        if min(x) <= 0 or sum(x) <= den or 2*max(x) >= den+sum(x):
            return
        d, rem = divmod(dot(u,x),den)
    elif rank == 2:
        i,j = next((i,j) for i,j in combinations(range(3),2) if m[i][i]*m[j][j] > m[i][j]**2)
        M = m[i][i]*m[j][j]-m[i][j]**2
        U, V = u[i]*m[j][j]-u[j]*m[i][j], u[j]*m[i][i]-u[i]*m[i][j]
        if any(U*m[i][l]+V*m[j][l] != u[l]*M for l in range(3)):
            return
        d, rem = divmod(U*u[i]+V*u[j],M)
        if not strict(*zip(m[i],m[j]),(u[i],u[j])):
            return
    else:
        if any(u[i]*p != u[0]*m[0][i] for i in range(3)):
            return
        d, rem = divmod(u[0]**2,p)
        ps = [i+j for i,j in combinations((p,a,b,-u[0]),2)]
        if min(ps)>=0 or max(ps)<=0:
            return
    if not rem and d>=r and d%2 == 0:
        return canonical((p,q,r,d,a,b,c))


def adjugate(g):
    p,q,r,a,b,c = g
    return ((q*r-c*c,b*c-a*r,a*c-q*b),
            (b*c-a*r,p*r-b*b,a*b-p*c),
            (a*c-q*b,a*b-p*c,p*q-a*a))


def hole_test(g):
    """Single-row outer bound when all c_i=24 and d>=1482."""
    A = adjugate(g)
    denominator = det(g)
    need(denominator > 0,"rank-three equality tail")
    x = tuple(dot(t, tuple(-v for v in g[3:][::-1])) for t in A)
    for z in product(*(range(-isqrt(n),isqrt(n)+1) for n in g[:3])):
        if dot(z,tuple(dot(row,z) for row in A)) < denominator:
            entry, rem = divmod(-dot(z,x),denominator)
            if not rem:
                yield abs(entry)


def slack(g):
    """Even row sums, d>2762. Enumerate under the polar slack budget."""
    p,q,r,a,b,c = g
    G = ((p,a,b),(a,q,c),(b,c,r))
    adj, k = adjugate(g), det(g)
    need(k==4,"support four")

    def solve(D):
        ell = [sum(D)-2*z for z in D[::-1]]
        x = tuple(dot(t,ell) for t in adj)
        return x,dot(x,ell)

    D = cone(g)[1]
    x, nd = solve(D)
    coeff = [sum(x)-2*j-2*k for j in x[::-1]]
    budget = nd-4*k*2762
    need(min(coeff)>0 and budget>0,"depth")
    rsum = [sum(t) for t in G]
    parity = [(di-sum(rsum)+v)%2 for di,v in zip(D,rsum[::-1])]
    for s in product(*(range(h,(budget-1)//v+1,2) for h,v in zip(parity,coeff))):
        if dot(s,coeff) >= budget:
            continue
        z, n = solve(tuple(v-e for v,e in zip(D,s)))
        yield s, n, all(t%(4*k) == 2*k for t in z)


def chern(B):
    return tuple(-2*sum(dot(B[j],B[k]) for j,k in combinations(range(4),2) if i!=j and i!=k)
                 for i in range(4))


def data(B, h, C=12):
    need(len(B) == len(h) == 4 and min(h)>0 and 2*max(h)<sum(h),"interior")
    need(all(sum(v)==0 for v in B),"column sums")
    need(all(dot(t,h)==0 for t in zip(*B,strict=True)),"common ray")
    norms, caps = tuple(dot(v,v) for v in B), chern(B)
    need(max(caps) <= 2*C,"caps")
    need(4*dot(norms,h)==dot(caps,tuple(sum(h)-2*v for v in h)),"slope budget")
    return (len(B[0]), max(norms), max(abs(v) for u in B for v in u),
            sum(sum(t)%2 for t in zip(*B)), *caps)


def witnesses():
    yield data(((-1,1),(0,0),(1,-1),(6,-6)), (7,7,1,1))
    first = ((1,0,-1),(-1,1,0),(0,-5,5))
    yield data((*first,(-37,13,24)),(209,172,37,1))
    yield data((*first,(-34,12,22)),(192,158,34,1))
    first = ((1,-1,0,0),(0,1,-1,0),(-6,0,5,1))
    yield data((*first,(10,15,21,-46)),(266,251,46,1))
    yield data((*first,(9,16,20,-45)),(261,245,45,1))
    yield data(((1,-1,0,0),(-1,2,-1,0),(0,-4,5,-1),(-24,-11,-2,37)),(207,183,37,1))


def newton(values):
    v = list(values)
    while v:
        yield v[0]
        v = [b-a for a,b in zip(v,v[1:])]


def family(k):
    """Recover S by successive differences. Degrees in n at most 5 for S and 8 for x."""
    n = 1+8*k
    P = (0,n,1-n,-1)
    Q = (1,-1-n,n-1,1)
    R = (-n*n,n*n-1,1,0)
    a,b,c = dot(P,Q),dot(P,R),dot(Q,R)
    C = 4*n*n-n+1
    need(a+b+c == -C and det((dot(P,P),dot(Q,Q),dot(R,R),a,b,c)) == 4,"family Gram")
    A = b+c
    B = -a-n*n*A
    D = c-n*B
    first, rem = divmod(3*A+2*B+D,4)
    need(not rem,"fourth column")
    S = (first,first-A,first-A-B,first-A-B-D)
    diff = S[3]
    x3 = 2*first-A+n*diff
    x2 = n*n*x3-first
    weights = (x2+diff,x2,x3,1)
    row = data((P,Q,R,S),weights,C)
    need(row[3:] == (0,2*C,2*C,2*C,2*C),"growth parity and equality")
    return (*weights,*(sum(weights)-2*z for z in weights),diff,x3,x2,dot(S,S))


def controls():
    # Fixed degree <=10 gives complete interpolation with 11 values.
    differences = [list(newton(v)) for v in zip(*(family(k) for k in range(11)))]
    for v in differences[:8]:
        need(v[0]>0 and min(v)>=0,"Newton positivity")
    for v in differences[:4]:
        need([x%2 for x in v]==[1]+[0]*10,"Newton oddness")
    for v,degree,twice in zip(differences[8:],(5,6,8,10),(3,3,3,6)):
        need(not any(v[degree+1:]) and 2*v[degree]==twice*factorial(degree)*8**degree,
             "exact leading coefficient")
    for n in (1,2,7,113):
        m = 2*n
        col = lambda u: (u,-u)
        V = tuple(map(col,(-1,0,1,m)))
        w = (m+1,m+1,1,1)
        need(data(V,w,2*m)[1:] == (2*m*m,m,0,-4*m,4,4*m,4),"two rows")
        if m>6:
            need(sum(c>24 for c in chern(V))==1,"one missing cap")
        s,u,z = m+(m*m//2-1),m-(m*m//2-1),m*m-1
        T = ((1,-1,0),(0,1,-1),(-m,0,m),(-s,s-u,u))
        result = data(T,(m*z+s,m*z+u,z,1),2*m+1)
        need(result[3]==0 and result[1]==2*m*m+6*(m*m//2-1)**2,"three rows")
        # Same C=12. Every line has its own interior ray, no shared one.
        a, b = (2*m,2*m,0,-m), (1,1,3,4)
        plus = [a[i:]+a[:i] for i in range(4)]
        rays = [b[i:]+b[:i] for i in range(4)]
        rows = plus + [tuple(-v for v in t) for t in plus]
        need(all(dot(t,h)==0 and 2*max(h)<sum(h) and sum(t)%2==0
                 for t,h in zip(rows,rays+rays)),"individual rays")
        need(chern(tuple(zip(*rows)))==(0,0,0,0) and all(sum(t)==0 for t in zip(*rows))
             and min(map(sum,zip(*plus)))>0,"no common ray")
        for u,h in (((0,0,0,m),(1,1,1,0)), ((2*m,2*m,2*m,-m),(1,1,1,6))):
            need(dot(u,h)==0 and max(chern(tuple(map(col,u))))<=0,"forbidden ray")


def verify_tails(tails, orbits):
    # A charge of 46 or more entails d>=2162 in the fourth column (r<=156).
    for k,g,delta,cap in tails:
        if cap < 2162:
            continue
        p,q,r,a,b,c = g
        support = delta if k==3 else p*q-a*a
        need(support in (3,4,6) and cap*(support-1)<47*47*support,"charge 47")
        need(min(cap,2762)*(support-1)<46*46*support,"even charge 46")
    near = [(g,list(slack(g))) for k,g,_,cap in tails if cap>2762]
    need(sorted(len(s) for g,s in near)==[0,6,6],"parity cases")
    need(all(n<=4*det(g)*2762 for g,seq in near for s,n,odd in seq if odd),"parity bound")
    hits = [v for k,g,_,cap in tails if k==2 for v in rank_two_tail(g,cap)]
    even = [v for v in hits if v[2]]
    for seq,count,maxd,maxq in ((hits,120,2114,37),(even,24,1784,34)):
        need(len(seq)==count and max(t[0] for t in seq)==maxd and max(t[1] for t in seq)==maxq,
             "rank-three bundle")
    filt = [{t for t in group if sum(t[:4])%8 == 0} for group in orbits]
    need(list(map(len,orbits)) == [0,1,49,991], "equality counts")
    need(list(map(len,filt)) == [0,1,29,353],"trace congruence")
    large = sorted(t for group in filt for t in group if t[3]>=1482)
    need(large == [(2,6,42,2070,-3,4,-13),(6,6,18,1674,-4,-7,-1)],"equality tail")
    need([sorted(set(hole_test(t[:3]+t[4:]))) for t in large]==[[0,2,11,24,37],[0,8,12,25,29]],
         "one-row charges")
    print("Checked parity slack cases 6+6+0, A2 tail 120 (24 even), equality orbits 383.")


def expected():
    count, total, mx, kept = [[0]*4 for _ in range(4)]
    orbits = [set() for _ in range(4)]
    tails = []
    for g in grams():
        delta = det(g)
        need(delta>=0,"PSD")
        k, bound = upper(g,delta)
        count[k] += 1
        total[k] += bound
        mx[k] = max(mx[k],bound)
        if (k==2 and bound>=1784) or (k==3 and bound>=2162):
            kept[k] += 1
            tails.append((k,g,delta,bound))
        t = equality(g,k,delta)
        if t:
            orbits[k].add(t)
    need(count==[1,101,13989,757860] and mx==[0,72,2238,2882] and kept==[0,0,5,11],"tails")
    print(f"Scanned {sum(count)} triples. Maxima of outer bounds by Gram rank {mx}.")
    verify_tails(tails, orbits)
    seq = []
    line = lambda tag,*v: " ".join(map(str,("U4A",tag,*v)))
    for k,g,delta,bound in sorted(tails,key=lambda t:t[1]):
        seq.append(line("G",k,*g,delta,bound))
    for k in range(4):
        seq.append(line("T",k,count[k],total[k],mx[k],kept[k]))
    ws = list(witnesses())
    need([w[1:4] for w in ws]==[(72,6,0),(2114,37,2),(1784,34,0),(2882,46,4),(2762,45,0),(2070,37,0)],
         "attainment")
    need(ws[-1][4:]==(24,24,24,24),"tight example")
    return seq+[line("W",*w) for w in ws]+["U4A fail 0"]


def read_guest():
    base = ROOT/"logs"/APP
    raw = base.with_suffix(".serial").read_bytes()
    meta = json.loads(base.with_suffix(".json").read_text(encoding="utf8"))
    need(meta["application"] == APP and meta["qemu_reaped"] is True, "receipt")
    need(all(meta[k] == v for k,v in PINS.items()), "guest inputs")
    need(sha256((ROOT/(APP+".c")).read_bytes()).hexdigest() == meta["source"], "source")
    need(sha256(raw).hexdigest() == meta["serial"], "serial")
    s = raw.decode()
    need(s.count(meta["kernel"]+" (measured; equal") == 1, "kernel")
    need(s.count("starting Research (13544 bytes, SHA-256 "+meta["elf"]+")") == 1, "ELF")
    need(s.count("Research ended ") == 1 and s.count("Research ended DONE: exit 0 ") == 1 and
         "ended FAULT" not in s and "KERNEL STOPPED:" not in s, "exit")
    payload = [t for t in s.splitlines() if t.startswith("U4A ")]
    need(payload == meta["payload"], "metadata disagreement")
    return payload


def compare(rows, want):
    need(len(rows) == len(want), "row count")
    for i,(actual, expected_row) in enumerate(zip(rows,want)):
        need(actual == expected_row, ("guest mismatch", i, actual, expected_row))


def mutations(rows):
    yield rows[:-1]
    yield rows+[rows[0]]
    yield rows[::-1]
    for i,row in enumerate(rows):
        for j,token in enumerate(row.split()):
            if token.lstrip("-").isdigit():
                fields = row.split()
                fields[j] = str(int(token)+1)
                yield rows[:i]+[" ".join(fields)]+rows[i+1:]


def main():
    controls()
    want = expected()
    rows = read_guest()
    compare(rows,want)
    rejected = 0
    for seq in mutations(rows):
        try:
            compare(seq,want)
        except ValueError:
            rejected += 1
            continue
        raise ValueError("mutation accepted")
    print(f"Matched {len(rows)-1} component rows and clean exit. Rejected {rejected} mutations.")
    print("PASS U4A. Sharp cap pairs, growth identities, adverse rays and transcript.")


if __name__=="__main__":
    main()
