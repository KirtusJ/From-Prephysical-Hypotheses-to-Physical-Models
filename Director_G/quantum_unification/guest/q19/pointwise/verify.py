"""Exact Q19.B checks from the pointwise Schur complements. Python stdlib."""
from collections import Counter
from hashlib import sha256
from pathlib import Path
import json
import re

HERE = Path(__file__).resolve().parent
APP = "Q19B_Pointwise"
PINS = {
    "disk": "3bb422053c4a5265e5bfdc8e191d8080234c77220bbfa1936af13b2ee599cf65",
    "loader": "835c0c6ad6a1d65286ca1ec90ff4035637ae539d3cde1eace2b391c3b6e31d4b",
    "kernel": "52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550",
    "layout": "9237f5eac7b83a99fb2d20fe7becb4d7e960effc92959cd98bc493efc181443b",
}


def need(ok, why):
    if not ok:
        raise RuntimeError(why)


def grid():
    for d in (5, 6):
        for b in range(-2*d, 2*d+1):
            for e in range(-2*d, 2*d+1, d):
                yield 0, d, e, b
        for mode in (1, 2):
            for b in range(-d, d+1):
                for e in range(-3, 4):
                    yield mode, d, e, b


def skew(*pairs):
    out = [[0]*4 for i in range(4)]
    for i, j in pairs:
        out[i][j], out[j][i] = 1, -1
    return out


J = [skew((0, 1), (2, 3)), skew((0, 2), (3, 1)), skew((0, 3), (1, 2))]
O = skew()


def blocks(mode, d, e, b):
    # All four blocks are multiplied by d^2. Field matrices below omit e/d or b/d.
    if mode == 0:
        E, B = [skew((0, 1), (3, 2)), O, O], [O, O, J[0]]
    else:
        E, B = (J if mode == 1 else J[1:]+J[:1]), J

    def rot(F, i, j):
        a, u = divmod(i, 4)
        h, v = divmod(j, 4)
        return (0, 1, -1)[(h-a) % 3]*F[3-a-h][u][v] if a != h else 0

    def pair(X, Y, i, j):
        return sum(X[i//4][t][i % 4]*Y[j//4][t][j % 4] for t in range(4))

    def mat(fn):
        return [[fn(i, j) for j in range(12)] for i in range(12)]

    H = mat(lambda i, j: d*d*(i == j)+d*b*rot(B, i, j))
    S = mat(lambda i, j: H[i][j]+e*e*pair(E, E, i, j))
    C = mat(lambda i, j: H[i][j]-b*b*pair(B, B, i, j))
    D = mat(lambda i, j: d*e*rot(E, i, j)-e*b*pair(E, B, i, j))
    return S, C, D, H


def inertia(A):
    """Trace recurrence for det(tI-A). Descartes is exact with all roots real."""
    n = len(A)
    rows = [[(j, a) for j, a in enumerate(row) if a] for row in A]
    X = [[int(i == j) for j in range(n)] for i in range(n)]
    poly = [1]
    for k in range(1, n+1):
        X = [[sum(a*X[j][h] for j, a in row) for h in range(n)] for row in rows]
        c, rem = divmod(-sum(X[i][i] for i in range(n)), k)
        need(rem == 0, "non-integral characteristic polynomial")
        poly.append(c)
        for i in range(n):
            X[i][i] += c
    need(not any(map(any, X)), "Cayley-Hamilton")
    signs = [x > 0 for x in poly if x]
    pos = sum(a != b for a, b in zip(signs, signs[1:]))
    null = next(i for i, a in enumerate(reversed(poly)) if a)
    return (pos, n-pos-null, null), poly[-1]


def directional(S, C, D, frame, determinant):
    """Block form in longitudinal x and transverse y. Check the inertia via pivots."""
    scale = sum(x*x for x in frame[0])
    axes = [[[(4*i+t, v) for i, v in enumerate(axis) if v] for t in range(4)]
            for axis in frame]
    basis = axes[0]+axes[1]+axes[2]

    def entry(i, j):
        if i >= 4 > j:
            return entry(j, i)
        M = C if i >= 4 else S if j < 4 else D
        return (1 if i >= 4 else -1)*sum(a*b*M[u][v] for u, a in basis[i] for v, b in basis[j])

    A = [[entry(i, j) for j in range(12)] for i in range(12)]
    last = 1
    for h in range(12):
        pivot = A[h][h]
        need(last*pivot*(-1 if h < 4 else 1) > 0, "longitudinal/transverse sign")
        for i in range(h+1, 12):
            for j in range(h+1, 12):
                A[i][j], rem = divmod(pivot*A[i][j]-A[i][h]*A[h][j], last)
                need(rem == 0, "non-integral condensation")
        last = pivot
    need(last == determinant*scale**12, "directional determinant")


FRAMES = [((1, 0, 0), (0, 1, 0), (0, 0, 1)),
          ((0, 0, 1), (1, 0, 0), (0, 1, 0)),
          ((1, 2, 2), (2, 1, -2), (-2, 2, -1))]


def expected():
    rows = []
    counts = Counter()
    for p in grid():
        S, C, D, H = blocks(*p)
        (a, b, c), det = inertia(S)
        (u, v, w), _ = inertia(C)
        h, _ = inertia(H)
        row = (*p, a, b+4, c, u+4, v, w, *h)
        rows.append("Q19B "+" ".join(map(str, row)))
        if a == 12:
            for frame in FRAMES:
                directional(S, C, D, frame, det)
            counts["vacuum component"] += 1
            counts["negative C within"] += bool(v)
            counts["singular C within"] += bool(w)
            counts["negative H within"] += bool(h[1])
        elif c:
            counts["singular L"] += 1
        else:
            counts["other regular"] += 1
        if p == (0, 5, 10, 10):
            need((a, v, h[1]) == (12, 8, 4), "opposite null pairs")
        if p == (1, 5, 0, -2):
            need((a, v, h[1]) == (12, 4, 0), "pure quaternionic field")
    print(dict(counts))
    return rows + ["Q19B fail 0"]


def digest(data):
    return sha256(data).hexdigest()


def payload(data):
    return [line.decode("ascii") for line in data.splitlines() if line.startswith(b"Q19B ")]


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
    need(payload(data) == receipt["payload"] == reference, "numeric record")


def changes(rows, elf):
    # Move two positive signs to negative in one block, preserving determinant sign.
    for i, row in enumerate(rows[:-1]):
        words = row.split()
        pos = 5+3*(i % 3)
        need(int(words[pos]) >= 2, "adverse test")
        words[pos] = str(int(words[pos])-2)
        words[pos+1] = str(int(words[pos+1])+2)
        yield row, " ".join(words)
    yield "Q19B fail 0", "Q19B fail 1"
    yield "DONE: exit 0", "DONE: exit 1"
    yield elf, "0"*64


def main():
    base = HERE / "logs" / APP
    receipt = json.loads(base.with_suffix(".json").read_bytes())
    data = base.with_suffix(".serial").read_bytes()
    source = digest((HERE / (APP+".c")).read_bytes())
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
    print(f"PASS Q19.B | {len(rows)-1} cases | {rejected} mutations rejected")


if __name__ == "__main__":
    main()
