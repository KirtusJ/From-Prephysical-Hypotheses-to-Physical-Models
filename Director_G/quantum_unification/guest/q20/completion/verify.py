"""Q20.C. Rational block formulas and companion polynomials vs guest
component contractions and modular interpolation. Python 3.10+, python-flint.
"""
from hashlib import sha256
from pathlib import Path
import json

from flint import fmpq as Q, fmpq_mat as Mat, fmpz_mat as Z

ROOT = Path(__file__).resolve().parent
APP = "Q20C_Completion"
MOD = 1000003
PINS = {
    "loader": "835c0c6ad6a1d65286ca1ec90ff4035637ae539d3cde1eace2b391c3b6e31d4b",
    "disk": "3bb422053c4a5265e5bfdc8e191d8080234c77220bbfa1936af13b2ee599cf65",
    "kernel": "52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550",
    "elf": "6ac70a6f7330dd7a466f53a4b5a1533aa2065395ecb2e987b2d4c5ef84e611cf",
}
DIRECTIONS = ((0,0,1,1), (1,2,2,3), (2,-2,1,3))


def need(ok, why):
    if not ok:
        raise ValueError(why)


def eye(n):
    return Z([[int(i == j) for i in range(n)] for j in range(n)])


def block(rows):
    ty = Mat if any(isinstance(m,Mat) for row in rows for m in row) else Z
    return ty([[v for m in row for v in m.tolist()[i]]
               for row in rows for i in range(row[0].nrows())])


def skew(a,b,c):
    return Z([[0,a,-c],[-a,0,b],[c,-b,0]])


def matrices():
    o = Z(3,3)
    a,b,c = skew(1,0,0), skew(0,1,0), skew(0,0,1)
    need(a*b != b*a, "noncommuting colors")
    yield (o,o,o), (o,o,o)
    yield (o,o,o), (o,o,a)
    yield (17*a,o,o), (o,o,17*a)
    yield (o,o,b), (o,o,a)
    yield (2*a,-2*b,4*c), (-a,c,3*b)


def spin(t):
    a,b,c = t
    o = Z(3,3)
    return block([[o,c,-b],[-c,o,a],[b,-a,o]])


def pieces(e,b):
    # Original 1-form and 2-form symmetric pairings in a 3+1 split.
    E,B = block([list(e)]), block([list(b)])
    u,v,z = eye(9), Z(9,9), Z(3,9)
    r = block([[-E,B]])
    l0 = block([[-eye(3),z],[z.transpose(),u]])
    l1 = block([[Z(3,3),-E],[-E.transpose(),spin(b)]])
    p0 = block([[-u,v],[v,u]])
    p1 = block([[-spin(b),-spin(e)],[-spin(e),spin(b)]])
    p2 = -r.transpose()*r
    return l0,l1,p0,p1,p2


def coeffs(a):
    # det(I-t a) equals the characteristic polynomial with powers reversed.
    c = list(map(int,a.charpoly().coeffs()))[::-1]
    need(c[0:2] == [1,0], "unexpected linear term")
    return c[1:]


def residue(r):
    return int(r.numerator)*pow(int(r.denominator), -1, MOD) % MOD


def symbol(k,omega):
    a,b,c = k
    i = eye(3)
    cross = spin((-a*i,-b*i,-c*i))
    # n wedge potential with time component fixed to zero.
    return Mat(block([[-omega*eye(9)],[cross]]))


def inspect_case(idx,e,b):
    l0,l1,p0,p1,p2 = pieces(e,b)
    lc = coeffs(-l0*l1)
    pc = coeffs(block([[-p0*p1,-p0*p2],[eye(18),Z(18,18)]]))
    for r in (-2,1,3):
        need(1+sum(v*r**j for j,v in enumerate(lc,1)) == -(l0+r*l1).det(), "L polynomial")
        need(1+sum(v*r**j for j,v in enumerate(pc,1)) ==
             -(p0+r*p1+r*r*p2).det(), "M polynomial")
    sl,sp = sum(a*a for a in lc),sum(a*a for a in pc)
    rho = 1+120*(sl+sp)
    t = Q(1,rho)
    L = Mat(l0)+Mat(l1)*t
    P = Mat(p0)+Mat(p1)*t+Mat(p2)*t*t
    A = -Mat([r[:9] for r in P.tolist()[:9]])*rho
    for ratio in (-L.det(),-P.det()):
        need(Q(1,2)<=ratio<=Q(3,2), ("bound", idx))
    need(A.det() == -L.det()*rho**9, "temporal Schur determinant")
    for j in range(1,10):
        need(Mat([r[:j] for r in A.tolist()[:j]]).det()>0, "temporal positivity")
    if idx in (1,3):
        need((l0+l1).det() == 0 and rho > 1, "singular raw input")
    if idx == 2:
        need(rho == 1 and A.inv()[3,3] == 290, "null boost conditioning")
    if idx == 3:
        need(sum(sum(v*v for v in z.entries()) for z in e)==
             sum(sum(v*v for v in z.entries()) for z in b), "first scalar invariant")
        need(sum(sum(x*y for x,y in zip(a.entries(),c.entries()))
                 for a,c in zip(e,b)) == 0, "second scalar invariant")
    rows = [idx, -(l0+l1).det(), -(p0+p1+p2).det(), sl, sp, rho, -L.det(), -P.det(), A.det()]
    swap = Mat(block([[Z(9,9),eye(9)],[eye(9),Z(9,9)]]))
    exact, adverse = [], []
    for variant, pairing in enumerate((P*rho, Mat(p0)*rho+Mat(p1))):
        dual = swap*pairing.inv()*swap
        for a,b,c,w in DIRECTIONS:
            for sign in (-1,1):
                n = symbol((a,b,c),sign*w)
                nullity = 9-(n.transpose()*pairing*n).rank()
                need(nullity == 9-(n.transpose()*dual*n).rank(), "dual nullity")
                (adverse if variant else exact).append(nullity)
                if not variant:
                    nonnull = symbol((a,b,c),2*sign*w)
                    det = (nonnull.transpose()*pairing*nonnull).det()
                    need(det == -A.det()*(2*w)**6*(3*w*w)**6, "quotient determinant")
                    for T in (pairing,dual):
                        need((nonnull.transpose()*T*nonnull).rank()==9, "nonnull radical")
    need(exact == [6]*6, ("null polarizations",idx))
    print("case",idx,"rho",rho,"untuned nullities",adverse)
    return "Q20C "+" ".join(str(residue(v)) for v in rows+exact+adverse), sum(x!=6 for x in adverse)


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
    need(s.count("starting Research (25992 bytes, SHA-256 "+meta["elf"]+")") == 1, "ELF")
    need(s.count("Research ended DONE: exit 0 ") == 1 and
         "ended FAULT" not in s and "KERNEL STOPPED:" not in s, "exit")
    payload = [t for t in s.splitlines() if t.startswith("Q20C ")]
    need(payload == meta["payload"], "metadata disagreement")
    return payload


def compare(rows, want):
    need(len(rows) == len(want), "row count")
    for i,(actual, expected_row) in enumerate(zip(rows,want)):
        need(actual == expected_row, ("guest mismatch", i, actual, expected_row))


def main():
    cases = [inspect_case(i,e,b) for i,(e,b) in enumerate(matrices())]
    adverse = sum(n for _,n in cases)
    need(adverse > 0, "missing negative control")
    want = [row for row,_ in cases]+["Q20C fail 0"]
    rows = read_guest()
    compare(rows,want)
    changes = [rows[:-1], rows+[rows[0]], rows[::-1]]
    for i,row in enumerate(rows):
        for j,token in enumerate(row.split()):
            if token.lstrip("-").isdigit():
                fields = row.split()
                fields[j] = str(int(token)+1)
                changes.append(rows[:i]+[" ".join(fields)]+rows[i+1:])
    for seq in changes:
        try:
            compare(seq,want)
        except ValueError:
            continue
        raise ValueError("mutation accepted")
    print(f"Matched {len(rows)-1} guest rows and clean exit. Rejected {len(changes)} mutations.")
    print("Nullity changed after deleting the tuning term in",adverse,"of 30 signed tests.")


if __name__=="__main__":
    main()
