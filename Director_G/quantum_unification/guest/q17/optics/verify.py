"""Replay the PCP-OS optical shells by integration along imaginary rays."""
from hashlib import sha256
import json
from math import cos, exp, fsum, log, pi, sin
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
NAME = "Q17A_Optics"
KERNEL = "52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550"
DISK = "3bb422053c4a5265e5bfdc8e191d8080234c77220bbfa1936af13b2ee599cf65"
SCALE = 1 << 60
LIMIT = 64


def need(ok, what):
    if not ok:
        raise ValueError(what)


def gauss(order):
    """Gauss-Legendre points for exp(-s) ds on the 40 unit intervals."""
    points = []
    for i in range(order):
        x = cos(pi * (i + 0.75) / (order + 0.5))
        for _ in range(10):
            p, q = 1.0, 0.0
            for k in range(1, order + 1):
                p, q = ((2*k-1)*x*p - (k-1)*q) / k, p
            dp = order * (q-x*p) / (1-x*x)
            if abs(p/dp) < 2e-16:
                break
            x -= p/dp
        need(abs(p/dp) < 2e-16, "Legendre root")
        w = 1 / ((1-x*x)*dp*dp)
        for j in range(40):
            s = j + (1+x)/2
            points.append((s*s, w*exp(-s)))
    need(abs(fsum(w for _, w in points) - 1) < 1e-14, "weights")
    return points


def reference(order):
    nodes = gauss(order)

    def ray(a, m):
        factor = m / (2*pi*a*a)
        return fsum(w*sin(factor*s2) for s2, w in nodes) / (pi*a)

    shells = [[0.0, 0.0] for _ in range(LIMIT)]
    for n in range(1, LIMIT+1):
        for m in range(1, LIMIT+1):
            p = (n+m) % 2
            f = ray(n+m/2, m) - (-1)**p * ray(n+3*m/2, m)
            shells[max(n,m)-1][p] += n**3 * f*f / m
    return shells


def relative(actual, expected):
    errors = []
    for ab, cd in zip(actual, expected, strict=True):
        for a, b in zip(ab, cd, strict=True):
            if b:
                errors.append(abs(a-b)/b)
            else:
                need(a == 0, "empty parity sector")
    return max(errors)


def lines(serial):
    return [r for r in serial.decode(errors="replace").splitlines() if r.startswith("Q17A")]


def verify(d, serial, ref):
    need(d["application"] == NAME and d["qemu_reaped"] is True, "guest")
    need(d["source"] == sha256((HERE / (NAME+".c")).read_bytes()).hexdigest(), "source")
    need(d["serial"] == sha256(serial).hexdigest(), "serial digest")
    need(d["disk"] == DISK and d["kernel"] == KERNEL, "base")
    s = serial.decode(errors="replace")
    need("UEFI v" in s and KERNEL+" (measured; equal" in s, "kernel")
    need(re.fullmatch("[0-9a-f]{64}", d["elf"]) and
         re.search(r"starting Research \(\d+ bytes, SHA-256 "+d["elf"]+r"\)", s), "ELF")
    need(s.count("Research ended") == 1 and "Research ended DONE: exit 0 " in s
         and "ended FAULT" not in s and "KERNEL STOPPED:" not in s, "status")
    payload = lines(serial)
    need(d["payload"] == payload and len(payload) == LIMIT+1
         and payload[-1] == "Q17A fail 0", "payload")
    shells = []
    for k, row in enumerate(payload[:-1], 1):
        match = re.fullmatch(rf"Q17A {k} ([0-9]+) ([0-9]+)", row)
        need(match, "shell number or format")
        shells.append(tuple(int(v)/SCALE for v in match.groups()))
    need(relative(shells, ref) < 0.0001, "parity contribution")
    return shells

def challenge(d, serial, ref):
    """Synchronize the local hash and JSON payload after each perturbation."""
    changes = []
    for row in d["payload"][:-1]:
        for i in (2, 3):
            words = row.split()
            value = int(words[i])
            words[i] = str(value + max(1, value//100))
            changes.append((row, " ".join(words)))
    changes.extend([("Q17A fail 0", "Q17A fail 1"),
                    ("DONE: exit 0 ", "DONE: exit 1 "),
                    (KERNEL+" (measured", "0"*64+" (measured"),
                    (d["elf"], "1"*64)])
    for before, after in changes:
        need(serial.count(before.encode()) == 1, "ambiguous mutation")
        altered = serial.replace(before.encode(), after.encode())
        fresh = dict(d, serial=sha256(altered).hexdigest(), payload=lines(altered))
        try:
            verify(fresh, altered, ref)
        except ValueError:
            continue
        raise ValueError("accepted mutation of " + before)
    return len(changes)


def main():
    path = HERE / "logs" / NAME
    d = json.loads(path.with_suffix(".json").read_bytes())
    serial = path.with_suffix(".serial").read_bytes()
    ref = reference(12)
    shift = relative(reference(8), ref)
    need(shift < 1e-10, "quadrature refinement")
    shells = verify(d, serial, ref)
    count = challenge(d, serial, ref)
    mixed = 5 - 4.5*log(3)
    target = [(1/9 - mixed)/pi**4, (1/9 + mixed)/pi**4]
    need(abs(sum(target)-2/(9*pi**4)) < 1e-16, "coefficient")
    print(f"{LIMIT**2} pairs, {2*LIMIT} parity sums, {count} mutations rejected")
    print(f"max rel. differences: host refinement {shift:.4g}, guest vs host {relative(shells, ref):.4g}")
    print("k       even*k        odd*k         total*k")
    for k in (8, 16, 32, 64):
        pair = [k*v for v in shells[k-1]]
        print(f"{k:2}  {pair[0]:.10f}  {pair[1]:.10f}  {sum(pair):.10f}")
    print(f"lim {target[0]:.10f}  {target[1]:.10f}  {sum(target):.10f}")
    need(relative([pair], [target]) < 0.005, "last shell vs asymptote")
    print("PASS Q17A")


if __name__ == "__main__":
    main()
