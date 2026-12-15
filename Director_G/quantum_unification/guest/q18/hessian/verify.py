"""Q18.B. Exact checks of the two Cartan-pair projections. Stdlib only."""
from collections import Counter
from hashlib import sha256
from itertools import product
from pathlib import Path
import json
import re

HERE = Path(__file__).resolve().parent
APP = "Q18B_Hessian"
PINS = {
    "disk": "3bb422053c4a5265e5bfdc8e191d8080234c77220bbfa1936af13b2ee599cf65",
    "loader": "835c0c6ad6a1d65286ca1ec90ff4035637ae539d3cde1eace2b391c3b6e31d4b",
    "kernel": "52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550",
    "layout": "9237f5eac7b83a99fb2d20fe7becb4d7e960effc92959cd98bc493efc181443b",
}
GRID = list(product((1, -1), (2, 4, 6, 8), range(3), range(-5, 6)))


def need(ok, why):
    if not ok:
        raise RuntimeError(why)


def kinetic(s, m, g, f):
    """Evaluate |D0 y-curl x|^2 - |div y|^2 in triples."""
    def jet(t, i, a, b):
        return (b-a)*((t+1)*(i**3+1) + i**2*(f+(a+b)*g) + a*b*(s+m*i**2))

    result = 0
    for u in range(2):
        divergence = 0
        for i, j, k in ((1, 2, 3), (2, 3, 1), (3, 1, 2)):
            dy = jet(u, 0, j, k)
            curl = jet(u, j, 0, k) - jet(u, k, 0, j)
            divergence += jet(u, i, j, k)
            result += (dy-curl)**2
        result -= divergence**2
    return result


def T(i, j):
    """J tensor R in the orientation J12=R12=1."""
    u, a = divmod(i, 3)
    v, b = divmod(j, 3)
    return (v-u)*(b-a) if max(a, b) < 2 else 0


def expected(s, m, g, f, reverse=False):
    q = g*f
    mu = -s*q if reverse else s*q
    delta = m*m-q*q
    fields = [s, m, g, f]
    for i in range(12):
        for j in range(i, 12):
            value = 0
            if i//6 == j//6:
                value = (1 if i < 6 else -1)*(m*(i == j)-mu*T(i%6, j%6))
            fields.append(value)
    fields.extend([4 if delta == 0 else 6, (m*delta)**2])
    # Adjugate times (1,...,6), continued as a polynomial to singular S.
    for i in range(6):
        if i%3 == 2:
            value = m*delta**2*(i+1)
        else:
            tr = sum(T(i, j)*(j+1) for j in range(6))
            value = m*m*delta*(m*(i+1)+mu*tr)
        fields.append(value)
    for i, j in product(range(6), repeat=2):
        fields.append(f*f*(i == j and i%3 < 2)-q*T(i, j))
    fields.append(kinetic(s, m, g, f))
    need(len(fields) == 127, "record width")
    return "Q18B "+" ".join(map(str, fields))


def digest(data):
    return sha256(data).hexdigest()


def payload(data):
    return [line.decode("ascii") for line in data.splitlines() if line.startswith(b"Q18B ")]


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
    for i, params in enumerate(GRID):
        row = rows[i]
        parts = row.split()
        column = 5 + i % 123
        parts[column] = str(int(parts[column])+1)
        yield row, " ".join(parts)
        if params[2]*params[3]:
            # Change both algebraic blocks and the Cramer numerators coherently.
            # Determinant, rank, derivative data and the input label stay fixed.
            yield row, expected(*params, reverse=True)
    yield "Q18B fail 0", "Q18B fail 1"
    yield "DONE: exit 0", "DONE: exit 1"
    yield elf, "0"*64


def main():
    base = HERE / "logs" / APP
    receipt = json.loads(base.with_suffix(".json").read_bytes())
    data = base.with_suffix(".serial").read_bytes()
    source = digest((HERE / (APP+".c")).read_bytes())
    rows = [expected(*p) for p in GRID] + ["Q18B fail 0"]
    check(receipt, data, rows, source)
    hist = Counter("regular-positive" if abs(g*f) < m else "singular" if abs(g*f) == m
                   else "indefinite" for s, m, g, f in GRID)
    for s in (-1, 1):
        vals = {kinetic(*p) for p in GRID if p[0] == s}
        need(len(vals) > 10, "insufficient variation in the first jet")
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
    print(f"PASS Q18.B | {len(GRID)} cases | {dict(hist)} | {rejected} mutations rejected")


if __name__ == "__main__":
    main()
