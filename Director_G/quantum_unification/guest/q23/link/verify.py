"""Q23.B. Exact spectral moments, spin action and defect profile. Standard library."""
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from pathlib import Path
import json
import re

HERE = Path(__file__).resolve().parent
APP = "Q23B_Link"
PINS = {
    "disk": "3bb422053c4a5265e5bfdc8e191d8080234c77220bbfa1936af13b2ee599cf65",
    "loader": "835c0c6ad6a1d65286ca1ec90ff4035637ae539d3cde1eace2b391c3b6e31d4b",
    "kernel": "52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550",
    "layout": "9237f5eac7b83a99fb2d20fe7becb4d7e960effc92959cd98bc493efc181443b",
}


def need(ok, why):
    if not ok:
        raise RuntimeError(why)


def moments(a, p, b, q):
    return [p*a**k+q*b**k for k in range(1, 7)]


def spectrum(actual, a, p, b, q):
    # Trace of [X(X-aI)(X-bI)]^2. A symmetric X with zero trace here
    # has no eigenvalues outside 0,a,b. The first two moments fix the counts.
    s1, s2, s3, s4, s5, s6 = actual
    need(s6-2*(a+b)*s5+((a+b)**2+2*a*b)*s4-2*a*b*(a+b)*s3+(a*b)**2*s2 == 0,
         "spectral support")
    if a != b:
        need(s2-b*s1 == p*a*(a-b) and s2-a*s1 == q*b*(b-a), "multiplicities")
    else:
        need(s1 == (p+q)*a, "coincident eigenvalues")


def spin_test():
    # Five tensor-product Pauli pairs. Return the basis image and phase in i^Z4.
    def gamma(j, state):
        axis, odd = divmod(j, 2)
        bit = 1 << axis
        sign = ((state & (bit-1)).bit_count()+odd*int(bool(state & bit))) % 2
        return state ^ bit, (2*sign+odd) % 4

    def word(factors, state):
        phase = 0
        for j in reversed(factors):
            state, a = gamma(j, state)
            phase += a
        return state, phase % 4

    for j, k, state in product(range(10), range(10), range(32)):
        v, a = word((j, k), state)
        w, b = word((k, j), state)
        if j == k:
            need(v == state and not a, "gamma square")
        else:
            need(v == w and (a-b) % 4 == 2, "Clifford relation")

    phases = [word(range(10), state) for state in range(32)]
    need(all(j == state for state, (j, _) in enumerate(phases)), "volume diagonal")
    need(sum(a == 1 for _, a in phases) == sum(a == 3 for _, a in phases) == 16,
         "half-spin spaces")
    need(all((2*a) % 4 == 2 for _, a in phases), "central sign")
    # In spacetime sign and right-center powers, jointly trivial on link and family.
    trivial = [(h, k) for h, k in product(range(2), range(4))
               if not k % 2 and (2*h+k) % 4 == 0]
    need(trivial == [(0, 0), (1, 2)], "joint sign")
    positive = [a for state, a in phases if state.bit_count() % 2 == 0]
    need(len(positive) == 16 and all(a == 1 for a in positive), "chosen chirality")
    need(all((a+b) % 4 == 2 for a, b in product(positive, repeat=2)), "spinor bilinear")


def defect_test():
    # Densities divided by their prefactors on dimensionless radius rho.
    # Parametrize rho=(1-z^2)/(2z) to keep sqrt(1+rho^2) rational.
    for n in range(1, 32):
        z = F(n, 32)
        r, w = (1-z*z)/(2*z), (1+z*z)/(2*z)
        p, b = r/w, r*r/w**2
        dp, db = 1/w-r*r/w**3, 2*r/w**2-2*r**3/w**4
        need((dp**2+(p*(1-b)/r)**2)/2 == (1+r*r)**-3, "link gradients")
        need((db/r)**2/2 == 2*(1+r*r)**-4, "flux density")
        need((p*p-1)**2 == (1+r*r)**-2, "potential density")


def expected():
    rows = []
    for f, (u, v) in product((1, 2), ((-1, 12), (0, 3), (1, 2))):
        w = 10*u+v
        a, b = 8*w*f*f, 8*v*f*f
        outputs = [-10*w*f**4, 8*f*f*u, 4*f*f*v, 0, *moments(a, 1, b, 54)]
        rows.append("Q23B link "+" ".join(map(str, (f, u, v, *outputs))))
        for l, r in ((1, 1), (3, 4), (4, 3), (1, 5)):
            h, t = 2*f*f*(l*l+r*r), f*f*l*l
            aa, ab, bb = 2*t, -2*f*f*l*r, 2*f*f*r*r
            need(aa*r+ab*l == 0 and ab*r+bb*l == 0, "light eigenstate")
            need(F(1, l*l)+F(1, r*r) == F(l*l+r*r, l*l*r*r), "inverse coupling")
            outputs = [aa, ab, bb, t, *moments(h, 45, t, 10)]
            rows.append("Q23B gauge "+" ".join(map(str, (f, u, v, l, r, *outputs))))
    return rows + ["Q23B blade 0 1 0", "Q23B blade 1023 -1 10", "Q23B fail 0"]


def digest(data):
    return sha256(data).hexdigest()


def payload(data):
    return [line.decode("ascii") for line in data.splitlines() if line.startswith(b"Q23B ")]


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
    for row in rows:
        fields = row.split()
        if fields[1] in ("link", "gauge"):
            f, u, v = map(int, fields[2:5])
            if fields[1] == "link":
                spectrum(list(map(int, fields[-6:])), 8*f*f*(10*u+v), 1, 8*f*f*v, 54)
            else:
                l, r = map(int, fields[5:7])
                spectrum(list(map(int, fields[-6:])), 2*f*f*(l*l+r*r), 45, f*f*l*l, 10)
    need(rows == reference, "matrix entries or Clifford test")


def changes(rows, elf):
    for row in rows[:-1]:
        for i in range({"link": 5, "gauge": 7, "blade": 2}[row.split()[1]], len(row.split())):
            fields = row.split()
            fields[i] = str(int(fields[i])+1)
            yield row, " ".join(fields)
        if " gauge " in row:
            # Reverse the mixing sign while preserving all six moments.
            fields = row.split()
            fields[8] = str(-int(fields[8]))
            yield row, " ".join(fields)
    yield "Q23B fail 0", "Q23B fail 1"
    yield "DONE: exit 0", "DONE: exit 1"
    yield elf, "0"*64


def main():
    base = HERE / "logs" / APP
    receipt = json.loads(base.with_suffix(".json").read_bytes())
    data = base.with_suffix(".serial").read_bytes()
    source = digest((HERE / (APP+".c")).read_bytes())
    spin_test()
    defect_test()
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
    print(f"PASS Q23.B | 30 mass spectra | spin action | 31 radial controls | {rejected} mutations rejected")


if __name__ == "__main__":
    main()
