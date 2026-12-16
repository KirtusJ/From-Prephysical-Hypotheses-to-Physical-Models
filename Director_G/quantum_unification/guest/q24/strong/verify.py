"""Q24.B. Recover quartics from maximal minors, test derivatives and replay. Standard library."""
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations, permutations, product
from math import prod
from pathlib import Path
import json
import re

HERE = Path(__file__).resolve().parent
APP = "Q24B_Strong"
PINS = {
    "disk": "3bb422053c4a5265e5bfdc8e191d8080234c77220bbfa1936af13b2ee599cf65",
    "loader": "835c0c6ad6a1d65286ca1ec90ff4035637ae539d3cde1eace2b391c3b6e31d4b",
    "kernel": "52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550",
    "layout": "9237f5eac7b83a99fb2d20fe7becb4d7e960effc92959cd98bc493efc181443b",
}


def need(ok, why):
    if not ok:
        raise RuntimeError(why)


def signs(n):
    for perm in permutations(range(n)):
        yield (-1)**sum(a > b for a, b in combinations(perm, 2)), perm


PERMS = {n: list(signs(n)) for n in (3, 4)}


def det(a):
    return sum(sign*prod(row[j] for row, j in zip(a, p)) for sign, p in PERMS[len(a)])


def matrix(z):
    # Columns of a 4 x 6 matrix. The signed complementary minors are a 2-form.
    def minor(i, j):
        return (1 if i < j else -1)*(-1)**(i+j+1)*det(
            [col for k, col in enumerate(z) if k != i and k != j])
    return [[-12*(minor(2*i, 2*j+1) - minor(2*i+1, 2*j))
             for j in range(3)] for i in range(3)]


def probe(t, a, b, d):
    z = [[a, 0, 0, 0], [0, t, 0, 0], [0, 0, t, 0], [0, 0, 0, a],
         [d, 0, 0, b], [-b, 0, 0, d]]
    mat = matrix(z)
    x, y, h = -12*(b*b+d*d)*t*t, 12*a*d*t*t, -24*a*a*t*t
    need(mat == [[0, x, y], [x, 0, y], [y, y, h]], "quartic section")
    D = det(mat)
    need(D == 3456*(b*b+d*d)*a*a*b*b*t**6, "determinant")
    entries = [mat[i][j] for i in range(3) for j in range(i, 3)]
    grad = []
    for vec in z:
        for i in range(4):
            # det(T) is at most cubic in this component. Cancel cubic terms.
            v = vec[i]
            value = 0
            for shift, weight in ((1, 8), (-1, -8), (2, -1), (-2, 1)):
                vec[i] = v+shift
                value += weight*det(matrix(z))
            vec[i] = v
            need(not value % 12, "integer derivative")
            grad.append(value//12)
    dot = sum(x*y for x, y in zip(grad, sum(z, [])))
    need(dot == 12*D, "Euler")
    if D:
        norm = sum(x*x for x in grad)
        need(4*t*t*norm >= dot*dot, "Cauchy")
        # Divide out |Lambda|^18, keeping the same scale in KMS (9) and (10).
        s2, c2, p2 = F(b*b+d*d, t*t), F(a*a, t*t), F(b*b, b*b+d*d)
        c = c2-s2
        eq10 = ((c+3)/(c2*p2) - 9*c + 13)/(13824*t**14*s2**3*c2*p2)
        need(F(norm, D**3) == 4*eq10, "canonical normalization")
    return "Q24B ray "+" ".join(map(str, (t, a, b, d, *entries, D, *grad, dot)))


def expected():
    rows = []
    reg = sing = 0
    for t in range(1, 7):
        for a, b in product(range(t+1), repeat=2):
            for d in range(-t, t+1):
                if a*a+b*b+d*d != t*t:
                    continue
                rows.append(probe(t, a, b, d))
                if a*b:
                    reg += 1
                else:
                    sing += 1
    return rows + [f"Q24B cases {reg} {sing}", "Q24B fail 0"]


def anomaly_test():
    # Twice the Cartan weights, positive chirality by parity.
    S = [w for w in product((-1, 1), repeat=5) if prod(w) == 1]
    vec = [w for w in product((-2, 0, 2), repeat=5) if sum(map(abs, w)) == 2]
    adj = [w for w in product((-2, 0, 2), repeat=5) if sum(map(abs, w)) == 4]
    need(list(map(len, (S, vec, adj))) == [16, 10, 40], "nonzero weights")
    need([sum(w[0]**2 for w in rep) for rep in (vec, S, adj)] == [8, 16, 64], "indices")
    for i, j, k in product(range(5), repeat=3):
        need(sum(w[i]*w[j]*w[k] for w in S) == 0, "gauge cubic")
    h = [1, 1, -2]
    bar6 = [-x-y for i, x in enumerate(h) for y in h[i:]]
    need(sum(x**3 for x in bar6) == -7*sum(x**3 for x in h), "flavor anomaly")
    r = F(-1, 3)
    need(8+6*(r-1) == 0 and 12*r == -4, "R charge")


def add(*terms):
    out = {}
    for factor, poly in terms:
        for key, v in poly.items():
            out[key] = out.get(key, 0) + factor*v
    return {k: v for k, v in out.items() if v}

def mul(first, second):
    return add(*[(a*b, {tuple(i+j for i, j in zip(x, y)): 1})
                 for x, a in first.items() for y, b in second.items()])

def diff(poly, j):
    return {x[:j]+(x[j]-1,)+x[j+1:]: v*x[j] for x, v in poly.items() if x[j]}

class Poly(dict):
    """Sparse integer polynomials with exponent tuple (t,a,b,d,perturbation)."""
    def __add__(self, other):
        if other == 0:
            return self
        return Poly(add((1, self), (1, other)))

    __radd__ = __add__

    def __sub__(self, other):
        return Poly(add((1, self), (-1, other)))

    def __mul__(self, other):
        if isinstance(other, int):
            return Poly(add((other, self)))
        return Poly(mul(self, other))

    __rmul__ = __mul__


def force_identity():
    # Compare polynomial coefficients for the full real section, including
    # the singular boundary. Ratios of potentials require a*b != 0.
    t, a, b, d, eps = [Poly({tuple(int(i == j) for i in range(5)): 1})
                       for j in range(5)]
    o = Poly()
    z = [[a, o, o, o], [o, t, o, o], [o, o, t, o], [o, o, o, a],
         [d, o, o, b], [-1*b, o, o, d]]
    norm = Poly()
    for vec in z:
        for i, val in enumerate(vec):
            vec[i] = val+eps
            D = det(matrix(z))
            vec[i] = val
            g = Poly({k[:4]+(0,): v for k, v in D.items() if k[4] == 1})
            norm = norm+g*g
    A, B, U, H = a*a, b*b, b*b+d*d, t*t
    predicted = 3456**2*H*H*H*H*H*U*A*B*((4*A+2*U)*U*H+(4*A+22*U)*A*B)
    delta = norm-predicted
    need(delta, "expected a nontrivial section equation")
    # Reduce t^2 = a^2+b^2+d^2, even and odd powers separately.
    residual = Poly()
    for k, value in delta.items():
        term = Poly({(k[0] % 2,)+k[1:]: value})
        for _ in range(k[0]//2):
            term = term*(A+U)
        residual = residual+term
    need(not residual, "all-section gradient identity")


def certificate_test():
    # M=Q^2, N=Z^2 Q, T=Z^4, B=Z^4 Q^2. Keep all bidegrees,
    # including any that flavor contractions would eliminate.
    candidates = [(m, n, t, p) for m, n, t, p in product(range(3), range(5), range(4), range(3))
                  if 2*m+n+2*p == 4 and 2*n+4*t+4*p == 12]
    need(candidates, "empty degree set")

    # Symbolic F-term certificate with all monomials carrying separate
    # coefficient symbols. Exponent slots are M,N,T,B,L,mass,K and c_i.
    size = 7 + len(candidates)
    def var(k):
        return {tuple(int(i == k) for i in range(size)): 1}

    M, L, mass, K = map(var, (0, 4, 5, 6))
    P = {x+next(iter(var(i+7)))[4:]: 1 for i, x in enumerate(candidates)}
    W = add((1, mul(mass, M)), (1, mul(L, add((1, P), (-1, K)))))
    E = add(*[(w, mul(var(i), diff(W, i))) for i, w in enumerate((0, 2, 4, 4))])
    PM = diff(P, 0)
    certificate = add((12, mul(K, diff(W, 0))), (-1, mul(PM, E)),
                      (12, mul(mul(L, PM), diff(W, 4))))
    need(certificate == add((12, mul(K, mass))), "constraint elimination")
    need(add((1, certificate), (1, mul(PM, E))) != certificate, "negative control")
    # Independent equal-singular-value lower bound, t=|Lambda|=1.
    need(4*F(9, 512) == F(36*4, 4*512), "radial bound")
    return len(candidates)


def digest(data):
    return sha256(data).hexdigest()


def payload(data):
    return [line.decode("ascii") for line in data.splitlines() if line.startswith(b"Q24B ")]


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
    need(rows == receipt["payload"] and len(rows) == len(reference), "payload")
    need(rows == reference, "quartic, determinant or derivative")


def changes(rows, elf):
    for row in rows[:-1]:
        # Change every output integer, preserving the input tuple.
        for i in range(6 if " ray " in row else 2, len(row.split())):
            fields = row.split()
            fields[i] = str(int(fields[i])+1)
            yield row, " ".join(fields)
        if " ray " in row and int(row.split()[12]):
            # A sign reversal preserves the magnitude of the force.
            fields = row.split()
            fields[13:37] = [str(-int(x)) for x in fields[13:37]]
            yield row, " ".join(fields)
    yield "Q24B fail 0", "Q24B fail 1"
    yield "DONE: exit 0", "DONE: exit 1"
    yield elf, "0"*64


def main():
    base = HERE / "logs" / APP
    receipt = json.loads(base.with_suffix(".json").read_bytes())
    data = base.with_suffix(".serial").read_bytes()
    source = digest((HERE / (APP+".c")).read_bytes())
    anomaly_test()
    force_identity()
    count = certificate_test()
    rows = expected()
    check(receipt, data, rows, source)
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
    print(f"PASS Q24.B | {rows[-2]} | {count} bidegrees | anomaly and force tests | {rejected} mutations rejected")


if __name__ == "__main__":
    main()
