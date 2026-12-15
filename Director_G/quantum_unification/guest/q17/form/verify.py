"""Q17.D. Compare the PCP-OS minors with bounded trigonometric eigenvalues."""
from fractions import Fraction as F
from hashlib import sha256
from math import isqrt
from pathlib import Path
import json
import re

HERE = Path(__file__).resolve().parent
APP = "Q17D_Form"
PINS = {
    "disk": "3bb422053c4a5265e5bfdc8e191d8080234c77220bbfa1936af13b2ee599cf65",
    "loader": "835c0c6ad6a1d65286ca1ec90ff4035637ae539d3cde1eace2b391c3b6e31d4b",
    "kernel": "52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550",
    "layout": "9237f5eac7b83a99fb2d20fe7becb4d7e960effc92959cd98bc493efc181443b",
}
SYMBOLS = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz+-"
SCALE = 1 << 64


def need(ok, message):
    if not ok:
        raise RuntimeError(message)


def cosine(k, n):
    """Integer enclosure of SCALE*cos(k*pi/n) by nested half angles."""
    if 2*k == n:
        return 0, 0
    if 2*k > n:
        a, b = cosine(n-k, n)
        return -b, -a
    a, b = cosine(k, n//2)
    return isqrt(SCALE*(SCALE+a)//2), isqrt(SCALE*(SCALE+b)//2)+1


def inertia(width, n, z, angles):
    # On a sine vector the stiffness factor is 2(1-c)/h, mass h(2+c)/3.
    def scaled(c):
        return 24*n*n*(10000-z*z)*(SCALE-c) - z*z*width*width*(2*SCALE+c)

    neg = null = 0
    for a, b in angles:
        lo, hi = scaled(b), scaled(a)
        if hi < 0:
            neg += 1
        elif hi == lo == 0:
            null += 1
        else:
            need(lo > 0, "unresolved eigenvalue")
    need(null <= 1, "multiple zero")
    return neg, null


def pi_bounds():
    # Machin formula with alternating series bounds.
    def partial(q, count):
        return sum(F((-1)**j, (2*j+1)*q**(2*j+1)) for j in range(count))

    return (16*partial(5, 12)-4*partial(239, 13),
            16*partial(5, 13)-4*partial(239, 12))


def witness():
    # Exact monomial integrals on t in [0,1], dx = 5 dt.
    mass = 5*(F(1, 3)-F(2, 4)+F(1, 5))
    stiff = (1-2+F(4, 3))/5
    s = F(4, 5)**2
    form = (1-s)*stiff-s*mass/4
    energy = ((1+s)*stiff+s*mass/4)/2
    other = (1-s)*stiff+s*mass/4
    need(form+s*stiff/64 == -F(1, 500), "smoothed upper bound")
    need(energy == F(17, 250), "physical energy bound")
    ca, wa, ell = F(9, 16), F(3, 4), F(5, 16)
    wr = F(5, 3)*ca
    need(wr > wa and wr**2-wa**2 == ca**2 and (wr+ell)**2-wa**2 == 1,
         "inner jump")
    need(ca*(1-energy) > F(1, 2) and ca*(1-energy)/3-F(1, 8) > F(1, 24),
         "outer jump")
    scale = 11520000
    vals = [F(1), form, 2*energy, other]
    need(all((scale*x).denominator == 1 for x in vals), "witness scale")
    return "Q17D witness " + " ".join(str(scale*x) for x in vals)


def expected():
    rows = []
    pl, ph = pi_bounds()
    nulls, negatives, missed = [], 0, {}
    for width in (*range(1, 17), 24):
        for n in (2, 4, 8, 16, 32):
            angles = [cosine(k, n) for k in range(1, n)]
            row = f"Q17D grid {width} {n} "
            for z in range(100):
                neg, null = inertia(width, n, z, angles)
                row += SYMBOLS[neg+32*null]
                if null:
                    nulls.append((width, n, z))
                negatives += int(neg > 0)
                cutoff = F((width*z)**2, 4*(10000-z*z))
                need(cutoff < pl*pl or cutoff > ph*ph, "unresolved continuum")
                need(not neg or cutoff > ph*ph, "variational bound")
                missed[n] = missed.get(n, 0) + int(not neg and cutoff > ph*ph)
            rows.append(row)
    rows += [witness(), "Q17D fail 0"]
    print(f"negative cases {negatives}, singular cases {nulls}, missed negatives {missed}")
    return rows


def digest(data):
    return sha256(data).hexdigest()


def payload(data):
    return [s.decode("ascii") for s in data.splitlines() if s.startswith(b"Q17D ")]


def check(meta, data, reference, source):
    need(all(meta[k] == v for k, v in PINS.items()), "configuration")
    need(meta["application"] == APP and meta["qemu_reaped"] is True, "application")
    need(meta["source"] == source and meta["serial"] == digest(data), "digests")
    text = data.decode(errors="replace")
    need("UEFI v" in text and "display: Bochs, 1920x1080" in text, "boot")
    need(meta["kernel"]+" (measured; equal" in text, "kernel")
    starts = re.findall(r"starting Research \(\d+ bytes, SHA-256 ([0-9a-f]{64})\)", text)
    need(starts == [meta["elf"]], "ELF")
    need(text.count("Research ended") == 1 and "Research ended DONE: exit 0 " in text
         and "ended FAULT" not in text and "KERNEL STOPPED:" not in text, "exit")
    need(payload(data) == meta["payload"] == reference, "computation")


def changes(rows, elf):
    for row in rows[:-2]:
        for i in range(len(row)-100, len(row)):
            ch = SYMBOLS[SYMBOLS.index(row[i]) ^ 1]
            yield row, row[:i]+ch+row[i+1:]
    for pos in range(2, 6):
        tokens = rows[-2].split()
        tokens[pos] = str(int(tokens[pos])+1)
        yield rows[-2], " ".join(tokens)
    yield "Q17D fail 0", "Q17D fail 1"
    yield "DONE: exit 0", "DONE: exit 1"
    yield elf, "0"*64


def main():
    path = HERE / "logs" / APP
    meta = json.loads(path.with_suffix(".json").read_bytes())
    data = path.with_suffix(".serial").read_bytes()
    source = digest((HERE / (APP+".c")).read_bytes())
    reference = expected()
    check(meta, data, reference, source)
    rejected = 0
    for before, after in changes(reference, meta["elf"]):
        need(data.count(before.encode()) == 1, "ambiguous mutation")
        altered = data.replace(before.encode(), after.encode(), 1)
        edited = dict(meta, serial=digest(altered), payload=payload(altered))
        try:
            check(edited, altered, reference, source)
        except RuntimeError:
            rejected += 1
        else:
            raise RuntimeError("mutation accepted")
    print(f"PASS Q17.D | {100*(len(reference)-2)} sections | witness | {rejected} mutations rejected")


if __name__ == "__main__":
    main()
