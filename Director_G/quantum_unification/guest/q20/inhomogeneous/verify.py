"""Q20.B. Replay the finite event, using the scalar and axial subspaces."""
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
import json
import re

HERE = Path(__file__).resolve().parent
APP = "Q20B_Inhomogeneous"
PINS = {
    "disk": "3bb422053c4a5265e5bfdc8e191d8080234c77220bbfa1936af13b2ee599cf65",
    "loader": "835c0c6ad6a1d65286ca1ec90ff4035637ae539d3cde1eace2b391c3b6e31d4b",
    "kernel": "52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550",
    "layout": "9237f5eac7b83a99fb2d20fe7becb4d7e960effc92959cd98bc493efc181443b",
}


def need(ok, why):
    if not ok:
        raise RuntimeError(why)


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def expected(v, k):
    # One real axial sector, with the orthogonal basis
    # (diag(1,1,0) cos, diag(0,0,1) cos, -T_3 sin), weights 2,1,2.
    h, m, e = 2, 2, F(v, 8)
    p = (1, 1, 0)
    curl = [(h, h, k), (2*h, 0, 0), (k, 0, h)]
    V = [dot(row, p) for row in curl]+[-2*m*e*z for z in p]
    L = [-2*V[3], -V[4], -2*V[5], 2*V[0], V[1], 2*V[2]]
    need(dot(L, V) == 0, "nilpotence")
    need(dot(L, (0, 0, 0, 0, 0, 1)) == 2*k, "pure gradient coupling")
    need(dot(L, (0, 0, 0, 1, -2, 0)) == 0, "traceless control")
    # Norms include the real sine/cosine partner. Project back onto unit entries.
    a, b, c = 16*V[0], 16*V[2], 16*V[3]
    d, f = 8*L[0], 8*L[5]
    size = 256*dot(V, (2*V[0], V[1], 2*V[2], 2*V[3], V[4], 2*V[5]))
    mass = [0]+[96]*5+[64*(F(1, 2)+2*e*e)]*3
    row = [v, k, sum(mass), dot(mass, mass), a, b, c, d, f,
           a*f, b*f, c*f, a**4, 0, 2*size**2]
    need(all(int(x) == x for x in row), "integer scale")
    return "Q20B "+" ".join(str(int(x)) for x in row)


def event_check():
    # At the example v=3, lambda' is in conformal time. The traceful
    # cosine pair and the axial sine component fix the full residue.
    m, h, e, k = 2, 2, F(3, 8), 1
    slope = -4*F(1, 2)*(F(3, 2)+F(5, 2))
    V = (2*h, 2*h, k, -2*m*e, -2*m*e, 0)
    L = (4*m*e, 2*m*e, 0, 4*h, 2*h, 2*k)
    R = [[a*b/(3*m*slope) for b in L] for a in V]
    seed = (0, 0, 0, 0, 0, 1)
    response = [dot(row, seed) for row in R]
    need(response == [F(-1, 6), F(-1, 6), F(-1, 24), F(1, 16), F(1, 16), 0],
         "conformal residue")
    need(not any(dot(row, response) for row in R), "log squared term")
    need(dot(L, seed)/(3*m*slope) == F(-1, 24), "pole coefficient")


def digest(data):
    return sha256(data).hexdigest()


def payload(data):
    return [line.decode("ascii") for line in data.splitlines() if line.startswith(b"Q20B ")]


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
    for row in rows[:-1]:
        for i in range(3, 16):
            fields = row.split()
            fields[i] = str(int(fields[i])+1)
            yield row, " ".join(fields)
        # Omitting the ordinary spatial derivative leaves the diagonal minor unchanged.
        _, v, k, *_ = row.split()
        yield row, expected(int(v), 0).replace(f"Q20B {v} 0 ", f"Q20B {v} {k} ", 1)
    yield "Q20B fail 0", "Q20B fail 1"
    yield "DONE: exit 0", "DONE: exit 1"
    yield elf, "0"*64


def main():
    base = HERE / "logs" / APP
    receipt = json.loads(base.with_suffix(".json").read_bytes())
    data = base.with_suffix(".serial").read_bytes()
    source = digest((HERE / (APP+".c")).read_bytes())
    event_check()
    rows = [expected(v, k) for v in range(-4, 5) for k in range(1, 13)]+["Q20B fail 0"]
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
    print(f"PASS Q20.B | {len(rows)-1} modes | exact residue | {rejected} mutations rejected")


if __name__ == "__main__":
    main()
