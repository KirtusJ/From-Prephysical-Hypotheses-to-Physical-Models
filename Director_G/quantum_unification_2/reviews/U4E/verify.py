"""U4E. Shifted moments, coefficient scaling and adversarial cases. Python 3.10+."""
from hashlib import sha256
from itertools import combinations_with_replacement, product
from fractions import Fraction as F
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
APP = "U4E_Scaling"
PINS = {
    "loader": "9e0046b0f9c083a8f7151af7ebf61f726531fc85b20c8d2897dc22a21496e76c",
    "disk": "3bb422053c4a5265e5bfdc8e191d8080234c77220bbfa1936af13b2ee599cf65",
    "kernel": "52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550",
    "elf": "97502f316cc95266dd2fd691910047fa3adf8e67813b2c84cb3a33130f89a7c8",
    "source": "2fc5b13465bd781f1a45ba7dbe91660204d49c446588dd99f1b1362b5d67106d",
}


def need(ok, why):
    if not ok:
        raise ValueError(why)


# Node order W,D,C,1,2,3,4. Arrow order D->W, W->D, C->W, 1->2, 1->4, 2->3.
B = ((1,-1,1,0,0,0), (-1,1,0,0,0,0), (0,0,-1,0,0,0),
     (0,0,0,-1,-1,0), (0,0,0,1,0,-1), (0,0,0,0,0,1), (0,0,0,0,1,0))
V = ((-1,0,2,-1),(1,1,-2,0),(0,-1,0,1))
H = ((-2,-2,2,2),(0,2,-1,-1),(1,-1,0,0),(1,1,-1,-1))


def dot(x,y):
    return sum(a*b for a,b in zip(x,y,strict=True))


def solve(err, reverse=0):
    # Keep five row equations plus the reverse weight. Inspect both remaining rows.
    M = [list(map(F,(*B[i],-err[i]))) for i in (1,2,3,5,6)]
    M.append(list(map(F,(0,1,0,0,0,0,reverse))))
    for i in range(6):
        j = next(j for j in range(i,6) if M[j][i])
        M[i], M[j] = M[j], M[i]
        M[i] = [v/M[i][i] for v in M[i]]
        for j in range(6):
            if j != i:
                M[j] = [u-M[j][i]*v for u,v in zip(M[j],M[i])]
    x = tuple(r[-1] for r in M)
    if all(dot(row,x)+e == 0 for row,e in zip(B,err)):
        return x
    return None


def cuts():
    # Direct vertex grid in seven node coordinates, independent of the guest's five.
    grid = range(-3,4)
    vis = [v for v in product(grid,repeat=3) if sum(v)==0]
    hid = [h for h in product(grid,repeat=4) if sum(h)==0]
    rows = []
    for v,h in product(vis,hid):
        W,p,q = v
        r,H2,t,l = h
        x = p,0,q,r+l,-l,-t
        need(all(dot(row,x)+e==0 for row,e in zip(B,v+h)), "cut inverse")
        rows.append(x)
    widths = [max(map(abs,col)) for col in zip(*rows)]
    need(widths == [3,0,3,6,3,3], "coordinate widths")
    threshold = solve((2,0,-2,0,0,0,0))
    need(2+threshold[2]==0,"sharp endpoint")
    need(solve((1,0,0,-1,0,0,0)) is None,"separate traces")
    return len(rows), widths[3], 2+threshold[2]


def traces(D,E,u):
    k = tuple(D*x+E*y for x,y in zip((-1,1,0,1),(-9,12,0,22)))
    ans = []
    for blocks,sign in ((V,1),(H,-1)):
        keff = tuple(t+sign*E*u*shift for t,shift in zip(k,(-4,4,-4,-4)))
        ans += [dot(row,keff) for row in blocks]
    need(sum(ans[:3])==sum(ans[3:])==0,"trace identity")
    return ans


def neutral():
    counts = []
    for power in range(1,7):
        n = 0
        for m in combinations_with_replacement(range(12),power):
            q = [m.count(i)-m.count(i+6) for i in range(6)]
            inv = all(dot(row,q)==0 for row in B)
            need(inv == (q[0]==q[1] and not any(q[2:])), "neutral generators")
            n += inv
        counts.append(n)
    need(counts[1]==8 and sum(counts[::2])==0, "opposite quadratic and odd terms")
    print("Neutral monomial counts, degrees 1 through 6",counts)


def controls():
    neutral()
    # Measure normalized shape exponents in powers of n, larger is less suppressed.
    a,delta,epsilon = 8,9,-2
    D,E,h = delta-2*a,epsilon-2*a,-a
    need((D,E,h)==(-7,-18,-8),"path")
    need(a+D>0 and D>E and D<0 and epsilon<0, "necessary curvature and scale test")
    need((2*D-E,3*D-E,h+D-E,2*h+D-E,epsilon+D-E)==(4,-3,3,-5,9),"orders")
    # The classical weak-coupling alternative at fixed a.
    need(2*3>4 and 3<4,"fixed-radius powers")
    for u in (0,1):
        w = solve(traces(1,0,u))
        need(w==(0,0,0,1,1,2),"D-ray")
        w = solve(traces(0,1,u),1)
        need(w==(4+8*u,1,10-8*u,19+8*u,19+8*u,21-8*u),"E-ray")


def test(n,t):
    u = F(t,8)
    a,delta,epsilon = n**8,n**9,F(1,n*n)
    D,E,h = F(delta,a*a),epsilon/(a*a),F(1,a)
    d = D/E
    weights = solve(traces(D,E,u),E)
    need(min(weights)>0, "positive")
    x0,y0 = weights[2:4]
    need(y0==weights[4] and x0/E==10-t and y0/E==d+19+t,"reference")
    # Derivatives of the positive Kähler functions in physical weights.
    rv = lambda x: x*(x+h*h)
    rh = lambda y: y*(y-D+y*y+h*h)
    good = (rv(x0+E)/E,rh(y0+2*E)/E)
    need(0<min(good)<=max(good)<1,"uniform radius")
    need(0<2*(x0+E)+h*h<1 and 0<2*(y0+2*E)-D+3*(y0+2*E)**2+h*h<1,
         "contraction")
    for center,width,f in ((x0,E,rv),(y0,2*E,rh)):
        lo,hi = center-width,center
        need(lo>0 and lo+f(lo)<center<hi+f(hi),"positive bracket")
        for _ in range(30):
            m = (hi+lo)/2
            if m+f(m)<center:
                lo=m
            else:
                hi=m
        need(lo+f(lo)<=center<=hi+f(hi) and hi-lo==width/2**30,"continued root")
    miss = (y0-2*E)**2-2*E
    need(miss>0 and y0-2*E>0,"bad quartic leaves the narrow box")
    # This offset can share the same geometric direction across both sectors.
    profile = tuple(-row[3] for row in V+H)
    need(profile==(1,0,-1,-2,1,0,1),"shared source profile")
    bad = [v+h*D*p for v,p in zip(traces(D,E,u),profile)]
    perturbed = solve(bad,reverse=3*E)
    need(min(perturbed[3:])>0,"hidden correction stays positive")
    c = perturbed[2]
    need(c==x0-h*D and (t<8 or c<0),"bad mixed term")
    need(D*D/E==n**4 and h*D/E==n**3 and epsilon*D/E==n**9,"adverse orders")
    terms = (n,t,1/E,d,good[0]/E,good[1]/(E*E),miss/(E*E),c/E)
    need(all(F(v).denominator==1 for v in terms),"guest scaling")
    return tuple(map(int,terms))


def expected():
    line = lambda label,vals: " ".join(map(str,("U4E",label,*vals)))
    rows = [line("cuts",cuts())]
    for n in (2,3,4,10,101):
        for t in range(9):
            out = test(n,t)
            if n<=3:
                rows.append(line("case",out))
    print("Checked 8547 traceless half-unit errors, 45 exact samples and positive root brackets.")
    return rows+["U4E fail 0"]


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
    need(s.count("starting Research (9192 bytes, SHA-256 "+meta["elf"]+")") == 1, "ELF")
    need(s.count("Research ended ") == 1 and s.count("Research ended DONE: exit 0 ") == 1 and
         "ended FAULT" not in s and "KERNEL STOPPED:" not in s, "exit")
    payload = [t for t in s.splitlines() if t.startswith("U4E ")]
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
    print("PASS U4E. Exact balance, coefficient and residual controls, guest transcript.")


if __name__=="__main__":
    main()
