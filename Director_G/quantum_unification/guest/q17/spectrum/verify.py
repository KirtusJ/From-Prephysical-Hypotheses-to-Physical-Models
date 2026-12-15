"""Replay the Q17.C receipt and compare with a symmetric Jacobi eigensolver."""
import hashlib
import json
import math
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
APP = "Q17C_Return"
PINS = {
    "disk": "3bb422053c4a5265e5bfdc8e191d8080234c77220bbfa1936af13b2ee599cf65",
    "loader": "835c0c6ad6a1d65286ca1ec90ff4035637ae539d3cde1eace2b391c3b6e31d4b",
    "kernel": "52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550",
    "layout": "9237f5eac7b83a99fb2d20fe7becb4d7e960effc92959cd98bc493efc181443b",
}
Q = 1 << 50


def need(ok, reason):
    if not ok:
        raise RuntimeError(reason)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def payload(data):
    return [line for line in data.decode(errors="replace").splitlines()
            if line.startswith("Q17C ")]


def compare(meta, data, reference):
    need(all(meta[k] == v for k, v in PINS.items()), "runner or guest installation")
    need(meta["application"] == APP and meta["qemu_reaped"] is True, "run")
    need(meta["source"] == digest((HERE / (APP + ".c")).read_bytes()), "source")
    need(meta["serial"] == digest(data), "serial")
    serial = data.decode(errors="replace")
    need("UEFI v" in serial and "display: Bochs, 1920x1080" in serial, "configuration")
    need(meta["kernel"] + " (measured; equal" in serial, "kernel")
    need(re.fullmatch("[0-9a-f]{64}", meta["elf"]) and
         re.search(r"starting Research \(\d+ bytes, SHA-256 " + meta["elf"] + r"\)", serial),
         "program")
    need(serial.count("Research ended") == 1 and "Research ended DONE: exit 0 " in serial
         and "ended FAULT" not in serial and "KERNEL STOPPED:" not in serial, "exit")
    lines = payload(data)
    need(lines == meta["payload"] and lines[-1] == "Q17C fail 0", "payload")
    need(len(lines) == len(reference) + 1, "length")
    worst = 0
    for line, (case, expected) in zip(lines, reference.items()):
        need(re.fullmatch(r"Q17C(?: [0-9]+){7}", line), "row")
        values = tuple(map(int, line.split()[1:]))
        need(values[:3] == case, "case")
        for observed, target in zip(values[3:], expected):
            error = abs(observed / Q - target)
            need(error <= 2e-12, "evolution mismatch")
            worst = max(worst, error)
    return worst


def diagonalize(h):
    """Columns of v are eigenvectors, h is real symmetric and updated in place."""
    n = len(h)
    v = [[float(i == j) for j in range(n)] for i in range(n)]
    for sweep in range(20):
        done = True
        for i in range(n):
            for j in range(i + 1, n):
                b = h[i][j]
                if abs(b) < 2e-16:
                    continue
                done = False
                z = (h[j][j] - h[i][i]) / (2 * b)
                t = math.copysign(1 / (abs(z) + math.hypot(z, 1)), z)
                c = 1 / math.hypot(1, t)
                s = t * c
                h[i][i] -= t * b
                h[j][j] += t * b
                h[i][j] = h[j][i] = 0
                for k in range(n):
                    x, y = v[k][i], v[k][j]
                    v[k][i], v[k][j] = c * x - s * y, s * x + c * y
                    if k != i and k != j:
                        x, y = h[k][i], h[k][j]
                        h[k][i] = h[i][k] = c * x - s * y
                        h[k][j] = h[j][k] = s * x + c * y
        if done:
            return [math.sqrt(h[i][i]) for i in range(n)], v
    raise RuntimeError("Jacobi convergence")


def potential(a4, points):
    nodes = [(j + .5) / points for j in range(points)]
    u = [1 / (4 * (a4 / 4 + x) ** 2 * points) for x in nodes]
    return [math.fsum(w * math.cos(k * math.pi * x) for w, x in zip(u, nodes))
            for k in range(129)]


def spectral(c, size):
    """Evolve in eigenmodes of D^2-U and project into massless variables."""
    d = [math.pi * (i + 1) for i in range(size)]
    h = [[(d[i] ** 2 if i == j else 0) - c[abs(i-j)] + c[i+j+2]
          for j in range(size)] for i in range(size)]
    w, v = diagonalize(h)
    for twice in (1, 2, 4):
        co = [math.cos(twice * x / 2) for x in w]
        si = [math.sin(twice * x / 2) / x for x in w]
        total = diag = adjacent = shell = 0.0
        for i in range(size):
            for j in range(i + 1):
                prod = d[i] * d[j]
                re = im = 0.0
                for k, freq in enumerate(w):
                    pair = v[i][k] * v[j][k]
                    re += pair * co[k]
                    im += pair * (prod - freq**2) * si[k]
                sq = ((re * (d[i]-d[j]))**2 + im**2) / (4 * prod)
                # The squared modulus is symmetric. Its output weight is not.
                z = (i + 1)**3 * sq
                if i >= size // 2:
                    shell += z
                if i != j:
                    z += (j + 1)**3 * sq
                    if j >= size // 2:
                        shell += (j + 1)**3 * sq
                total += z
                if i == j:
                    diag += z
                if i == j + 1:
                    adjacent += z
        yield twice, (total, diag, adjacent, shell)


def expected(points):
    out = {}
    for a4 in (1, 4):
        c = potential(a4, points)
        for size in (4, 8, 16, 32, 64):
            for twice, values in spectral(c, size):
                out[a4, size, twice] = values
    return out


def test_mutations(meta, data, reference):
    changes = []
    for line in meta["payload"][:-1]:
        for column in range(4, 8):
            fields = line.split()
            fields[column] = str(int(fields[column]) + 10**7)
            changes.append((line, " ".join(fields)))
    changes.extend([("Q17C fail 0", "Q17C fail 1"), ("DONE: exit 0", "DONE: exit 1"),
                    (meta["elf"], "0" * 64)])
    for old, new in changes:
        need(data.count(old.encode()) == 1, "mutation ambiguous")
        altered = data.replace(old.encode(), new.encode(), 1)
        changed = dict(meta, serial=digest(altered), payload=payload(altered))
        try:
            compare(changed, altered, reference)
        except RuntimeError:
            continue
        raise RuntimeError("mutation accepted")
    return len(changes)


def main():
    path = HERE / "logs" / APP
    data = path.with_suffix(".serial").read_bytes()
    meta = json.loads(path.with_suffix(".json").read_bytes())
    reference = expected(1024)
    error = compare(meta, data, reference)
    count = test_mutations(meta, data, reference)
    finer = expected(4096)
    change = max(abs(x - y) for key in reference
                 for x, y in zip(reference[key], finer[key]))
    need(change < 2e-9, "quadrature sensitivity")
    print(f"PASS Q17.C | {len(reference)} rows | max absolute difference {error:.3g}"
          f" | {count} mutations rejected | finer quadrature shift {change:.3g}")


if __name__ == "__main__":
    main()
