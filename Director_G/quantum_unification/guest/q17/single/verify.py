"""Exact rational check of the first-output vacuum probability for Q17.G."""
from fractions import Fraction as F
from hashlib import sha256
from math import isqrt
from pathlib import Path
import json
import re

HERE = Path(__file__).resolve().parent
NAME = "Q17G_Single"
Q, K = 1 << 59, 16384
PINS = {
    "disk": "3bb422053c4a5265e5bfdc8e191d8080234c77220bbfa1936af13b2ee599cf65",
    "loader": "835c0c6ad6a1d65286ca1ec90ff4035637ae539d3cde1eace2b391c3b6e31d4b",
    "kernel": "52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550",
    "layout": "9237f5eac7b83a99fb2d20fe7becb4d7e960effc92959cd98bc493efc181443b",
}


def need(ok, detail):
    if not ok:
        raise RuntimeError(detail)


def atan_inverse(d):
    # Alternating bounds for atan(1/d).
    lo = sum(F((-1)**k, (2*k+1)*d**(2*k+1)) for k in range(24))
    return lo, lo + F(1, 49*d**49)


def pi_squared():
    a, b = atan_inverse(5)
    c, d = atan_inverse(239)
    return (16*a - 4*d)**2, (16*b - 4*c)**2


def amplitude(m, sign):
    # Integrate the two arcs separately, removing the common 1/(i*pi*sqrt(m)).
    # m=2 on the resonant branch is handled outside the loop.
    real, imag = ((-1, 0), (0, 1), (1, 0), (0, -1))[m % 4]
    u, v = m + 2*sign, 3*m + 2*sign
    return (F(1-real, u) + F(real-1, v), F(-imag, u) + F(imag, v))


def partials():
    n = neg_m = a = 0
    result = []
    for j in range(1, K+1):
        if j != 2:
            ar, ai = amplitude(j, -1)
            br, bi = amplitude(j, +1)
            need(ai*br == ar*bi, "phase")
            n += (br**2 + bi**2)*Q // j
            a += (ar**2 + ai**2)*Q // j
            dot = ar*br + ai*bi
            neg_m -= int(dot*Q / j)  # towards zero, including the first term
        if j == 3 or j & (j-1) == 0:
            result.append((j, n, neg_m, a))
    return result


def floor(x):
    return x.numerator // x.denominator


def bounds():
    """Tail of each pi-squared-scaled sum, using grouped and Abel bounds."""
    u, v = F(2, K), F(2, 3*K)
    low = F(4, 9*(K+4)**2) / ((1+u)*(1+v))**2
    high = F(4, 9*K**2) / ((1-u)*(1-v))**2
    center = F(4, 9*K**2)
    need(center*F(1023, 1024) < low < high < center*F(1025, 1024), "tail")
    need(floor(Q*center*F(1023, 1024)) == 953505109 and
         floor(Q*center*F(1025, 1024))+1 == 955369245, "guest tail constants")
    return low, high


def vacuum(n, m):
    """Bounds on the determinant, m denotes the absolute anomalous moment."""
    return (1+n[0])**2 - m[1]**2, (1+n[1])**2 - m[0]**2


def probability(det, places=16):
    low, high = det
    need(1 <= low <= high, "probability domain")
    scale = 10**places
    return (F(isqrt(floor(scale**2 / high)), scale),
            F(isqrt(floor(scale**2 / low))+1, scale))


def reference(rows):
    lpi, upi = pi_squared()
    need(floor(Q*lpi) == floor(Q*upi) == 5689439577989151081, "pi squared")
    lo, hi = bounds()
    j, n, m, a = rows[-1]
    need(j == K and a + K < 16*Q, "range")

    def enclose(z, sign):
        left, right = (lo, hi) if sign > 0 else (-hi, -lo)
        return (F(z-K, Q)+left)/upi, (F(z+K, Q)+right)/lpi

    normal, anomalous, positive = enclose(n, 1), enclose(m, -1), enclose(a, 1)
    need(positive[0] + F(1, 8) - normal[1] < 1 <
         positive[1] + F(1, 8) - normal[0], "canonical normalization")
    need(0 < anomalous[0] and anomalous[1]**2 < normal[0]*(1+normal[0]), "mixed mode")
    full = probability(vacuum(normal, anomalous))
    need(F("0.994569511912") < full[0] < full[1] < F("0.994569511913"), "benchmark")

    n1, m1 = (F(8, 225)/upi, F(8, 225)/lpi), (F(8, 15)/upi, F(8, 15)/lpi)
    need(224*n1[1] < 1, "square block")
    added = probability(vacuum(n1, m1))
    pure = probability((1+n1[0], 1+n1[1]))
    for pair, low, high in ((added, 6055, 6056), (pure, 6691, 6692)):
        miss_lo = 1 - (1-pair[0])/(1-full[1])
        miss_hi = 1 - (1-pair[1])/(1-full[0])
        need(F(low, 10000) < miss_lo <= miss_hi < F(high, 10000), "missed fraction")
    return normal, anomalous, full, added, pure


def payload(serial):
    return [x for x in serial.decode(errors="replace").splitlines() if x.startswith("Q17G ")]


def check(meta, serial, rows, ref):
    need(meta["application"] == NAME and meta["qemu_reaped"] is True, "guest")
    need(all(meta[k] == v for k, v in PINS.items()), "configuration")
    need(meta["source"] == sha256((HERE/(NAME+".c")).read_bytes()).hexdigest(), "source")
    need(meta["serial"] == sha256(serial).hexdigest(), "serial")
    s = serial.decode(errors="replace")
    need("UEFI v" in s and "display: Bochs, 1920x1080" in s, "display")
    need(PINS["kernel"]+" (measured; equal" in s, "kernel")
    need(re.fullmatch("[0-9a-f]{64}", meta["elf"]) and
         re.search(r"starting Research \(\d+ bytes, SHA-256 "+meta["elf"]+r"\)", s), "elf")
    need(s.count("Research ended") == 1 and "Research ended DONE: exit 0 " in s
         and "ended FAULT" not in s and "KERNEL STOPPED:" not in s, "exit")
    lines = payload(serial)
    need(lines == meta["payload"] and lines[-1] == "Q17G fail 0", "payload")
    need(lines[:-2] == ["Q17G partial "+" ".join(map(str, r)) for r in rows], "columns")
    need(re.fullmatch(r"Q17G enclosure(?: \d+){6}", lines[-2]), "bounds row")
    values = [F(int(x), Q) for x in lines[-2].split()[2:]]
    for i, (a, b) in enumerate(ref[:3]):
        left, right = values[2*i:2*i+2]
        need(0 < left <= a <= b <= right and right-left < F(1, 10**12), "enclosure")
    return values


def mutations(meta, serial, rows, ref):
    changes = [("Q17G fail 0", "Q17G fail 1"), ("DONE: exit 0", "DONE: exit 1"),
               (meta["elf"], "0"*64)]
    for line in meta["payload"][:-1]:
        for i in range(2, len(line.split())):
            parts = line.split()
            parts[i] = str(int(parts[i]) + (1 if parts[1] == "partial" else 10**7))
            changes.append((line, " ".join(parts)))
    for old, new in changes:
        need(serial.count(old.encode()) == 1, "mutation ambiguous")
        changed = serial.replace(old.encode(), new.encode(), 1)
        revised = dict(meta, serial=sha256(changed).hexdigest(), payload=payload(changed))
        try:
            check(revised, changed, rows, ref)
        except RuntimeError:
            continue
        raise RuntimeError("undetected mutation")
    return len(changes)


def main():
    stem = HERE / "logs" / NAME
    serial = stem.with_suffix(".serial").read_bytes()
    meta = json.loads(stem.with_suffix(".json").read_bytes())
    rows = partials()
    ref = reference(rows)
    guest = check(meta, serial, rows, ref)
    rejected = mutations(meta, serial, rows, ref)
    print(f"PASS Q17.G | {len(rows)} prefixes | {K} inputs plus tail | {rejected} mutations rejected")
    for name, pair in zip(("guest P0", "N", "|M|", "P0", "vacuum completion", "pure formula"),
                          [guest[-2:], *ref]):
        print(name, *(f"{float(x):.16f}" for x in pair), "(rounded)")


if __name__ == "__main__":
    main()
