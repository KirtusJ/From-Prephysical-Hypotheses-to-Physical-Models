"""Q17.H. Exact Fourier and endpoint controls. Python 3.10+ with -IBO."""
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent
APP = "Q17H_Dimension"
PINS = {
    "loader": "835c0c6ad6a1d65286ca1ec90ff4035637ae539d3cde1eace2b391c3b6e31d4b",
    "disk": "3bb422053c4a5265e5bfdc8e191d8080234c77220bbfa1936af13b2ee599cf65",
    "kernel": "52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550",
    "elf": "5eba7d31295ee706243ce22290afe8fc009fe9b0af5157bb607742096ffd89c9",
}


def need(ok, why):
    if not ok:
        raise ValueError(why)


def phases():
    yield from [(1,0,1), (-1,0,1), (0,1,1), (0,-1,1)]
    for a,b,c in ((3,4,5), (5,12,13)):
        for s,t in product((-1,1), repeat=2):
            yield s*a, t*b, c
            yield s*b, t*a, c


def series(n, x, y, d):
    """Return pi times each signed reading, and the deferral probability."""
    u, v = F(x,d), F(y,d)
    need(u*u+v*v == 1, "phase")
    c, s = [F(1), u], [F(0), v]
    for j in range(2, n):
        c.append(2*u*c[-1]-c[-2])
        s.append(2*u*s[-1]-s[-2])

    # Ordinary difference of two independent Fejer errors.
    plain = sum(4*F((n-h)**2, n*n*h)*s[h] for h in range(1, n, 2))
    projected = defer = F(0)
    for ell in range(1, n+1):
        z = F(1 if ell == n else 2, n*n)
        defer += z*(1+2*sum(F(ell-j,ell)*c[j] for j in range(1,ell)))
        for h in range(1,ell,2):
            # Cross terms after centering. Count index differences between
            # the first ell-h and the last h positions in the sector.
            cross = sum(min(j,h,ell-h,ell-j)*s[j] for j in range(1,ell))
            projected += 4*z*((ell-h)*s[h] - F(2,ell)*cross)/h
    need(0 <= defer <= 1, "probability")
    if n == 2:
        need(plain == v and projected == 0 and defer == (3+u)/4, "qubit")
    return plain, projected, defer


def expected_rows():
    for n in range(2,7):
        for x,y,d in phases():
            p,q,f = series(n,x,y,d)
            need(series(n,x,-y,d) == (-p,-q,f), "parity")
            scale = (n*60*d**(n-1))**2
            numerators = [v*scale for v in (p,q,f)]
            need(all(v.denominator == 1 for v in numerators), "denominator")
            yield "Q17H "+" ".join(map(str, [n,x,y,d,scale,*numerators]))
    yield "Q17H fail 0"


def endpoints():
    # Odd grid indices for starts, even for tests. Include both cuts.
    count = 0
    for n in range(2,33):
        for width in range(1,n):
            for s in range(n+1):
                covered = fallback = 0
                for x in range(1,2*n,2):
                    y = x+2*width
                    if y < 2*n:
                        windows = [(x,y)]
                    else:
                        windows = [(x,2*n), (0,y-2*n)]
                    hits = sum(a <= 2*s <= b for a,b in windows)
                    need(hits <= 1 and sum(b-a for a,b in windows) == 2*width,
                         "overlap or wrong total width")
                    covered += hits
                    fallback += all(a > 2*s for a,b in windows)
                    count += 1
                need(covered == width and fallback == max(0,n-width-s),
                     ("arc", n,width,s,covered,fallback))
    return count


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
    need(s.count("starting Research (9120 bytes, SHA-256 "+meta["elf"]+")") == 1, "ELF")
    need(s.count("Research ended DONE: exit 0 ") == 1 and
         "ended FAULT" not in s and "KERNEL STOPPED:" not in s, "exit")
    payload = [t for t in s.splitlines() if t.startswith("Q17H ")]
    need(payload == meta["payload"], "metadata disagreement")
    return payload


def compare(rows, expected):
    need(len(rows) == len(expected), "row count")
    for i,(actual, want) in enumerate(zip(rows, expected)):
        need(actual == want, ("guest mismatch", i, actual, want))


def main():
    expected = list(expected_rows())
    rows = read_guest()
    compare(rows,expected)
    changes = [rows[:-1], rows+[rows[0]], rows[::-1]]
    for i,row in enumerate(rows):
        for j,token in enumerate(row.split()):
            if token.lstrip("-").isdigit():
                fields = row.split()
                fields[j] = str(int(token)+1)
                changes.append(rows[:i]+[" ".join(fields)]+rows[i+1:])
    for seq in changes:
        try:
            compare(seq,expected)
        except ValueError:
            continue
        raise ValueError("mutation accepted")
    print(f"Matched {len(rows)-1} exact phase rows and clean exit. Rejected {len(changes)} mutations.")
    print("Checked", endpoints(), "finite arc configurations with both cut endpoints.")
    print("Qubit at pi/2, pi times ordinary and projected bias, and defer:", series(2,0,1,1))


if __name__ == "__main__":
    main()
