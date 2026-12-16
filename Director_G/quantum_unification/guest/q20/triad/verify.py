"""Q20.A. Compare unreduced components to the locked scalar Hamiltonian."""
import hashlib
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
APP = "Q20A_Triad"
PINS = {
    "disk": "3bb422053c4a5265e5bfdc8e191d8080234c77220bbfa1936af13b2ee599cf65",
    "loader": "835c0c6ad6a1d65286ca1ec90ff4035637ae539d3cde1eace2b391c3b6e31d4b",
    "kernel": "52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550",
    "layout": "9237f5eac7b83a99fb2d20fe7becb4d7e960effc92959cd98bc493efc181443b",
}


def need(test, why):
    if not test:
        raise RuntimeError(why)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def cases():
    for j in range(48):
        yield 0, 1+j%2, 2+j%5, j%7-3, (j//3)%5-2, (j//5)%5-2, (7*j)%11-5, (3*j)%7-3
    for k in range(1, 6):
        for sign in (-1, 1):
            w, x = k**3, sign*k
            yield 1, 1, 2*(w*w+3*x*x), w, x, 0, 1, 2*sign+2*w*x


def reduction(case):
    fold, g, m, w, x, y, u, v = case
    b = g*(w*w+x*x-y*y)
    e, p = u-2*g*x*y, v-2*g*w*x
    d = m-2*g*g*(w*w-y*y)
    j = 2*g*(y*e+w*p)
    residual = d*x-2*g*g*x**3-j
    schur = d-6*g*g*x*x
    hw, hy = 2*g*(w*b+x*p), m*y-2*g*y*b+2*g*x*e

    def energy2(z):
        zmag = g*(w*w+z*z-y*y)
        return e*e+p*p+zmag**2+m*(y*y-z*z)+2*z*j

    density = 2*(u*e+v*p) - energy2(x)
    need(density == e*e-b*b+p*p+m*(x*x-y*y), "Legendre transform")
    # Affine in the Hubble parameter, so two values check both coefficients.
    for h in (0, -1):
        dw, dy = u-h*w, v-2*h*y
        de, dp = -hw-2*h*e, -hy-h*p
        dd = -4*g*g*(w*dw-y*dy)
        dj = 2*g*(dy*e+y*de+dw*p+w*dp)
        need(dd == -4*g*g*(w*e-y*p-h*(w*w-2*y*y)), "D derivative")
        need(dj == 2*g*(2*e*p-m*w*y-4*h*y*e-2*h*w*p), "J derivative")
        need(hw*dw+hy*dy+u*de+v*dp == -h*(w*hw+2*y*hy+2*e*u+p*v), "work")
        if fold:
            need(dj-x*dd == 4*g*(e-h*w)*(p+g*x*w), "fold derivative")
            need(x*(dj-x*dd) > 0, "time maximum")
    if fold:
        need(not residual and not schur and energy2(x) > 0, "double root")
        need(d*(-2*x)-2*g*g*(-2*x)**3 == j, "other root")
        need(energy2(-2*x)-energy2(x) == -27*g*g*x**4, "energy gap")
        need(2*g*g*w*w < m, "bare matrix")
    return density, -hw, e, residual, -hy, p, schur


def payload(data):
    return [s for s in data.decode(errors="replace").splitlines() if s.startswith("Q20A ")]


def check(meta, data, rows):
    need(all(meta[k] == v for k, v in PINS.items()), "configuration")
    need(meta["application"] == APP and meta["qemu_reaped"] is True, "run")
    need(meta["source"] == digest((HERE/(APP+".c")).read_bytes()), "source")
    need(meta["serial"] == digest(data), "serial")
    serial = data.decode(errors="replace")
    need("UEFI v" in serial and "display: Bochs, 1920x1080" in serial, "display")
    need(meta["kernel"]+" (measured; equal" in serial, "kernel")
    need(re.fullmatch("[0-9a-f]{64}", meta["elf"]) and
         re.search(r"starting Research \(\d+ bytes, SHA-256 "+meta["elf"]+r"\)", serial),
         "program")
    need(serial.count("Research ended") == 1 and "Research ended DONE: exit 0 " in serial
         and "ended FAULT" not in serial and "KERNEL STOPPED:" not in serial, "exit")
    need(payload(data) == meta["payload"] == rows, "component mismatch")


def mutations(meta, data, rows):
    changes = [("Q20A fail 0", "Q20A fail 1"), ("DONE: exit 0", "DONE: exit 1"),
               (meta["elf"], "0"*64)]
    for row in rows[:-1]:
        for j in range(1, len(row.split())):
            fields = row.split()
            fields[j] = str(int(fields[j])+1)
            changes.append((row, " ".join(fields)))
    for old, new in changes:
        need(data.count(old.encode()) == 1, "ambiguity")
        changed = data.replace(old.encode(), new.encode(), 1)
        revised = dict(meta, serial=digest(changed), payload=payload(changed))
        try:
            check(revised, changed, rows)
        except RuntimeError:
            continue
        raise RuntimeError("mutation accepted")
    return len(changes)


def main():
    stem = HERE / "logs" / APP
    meta = json.loads(stem.with_suffix(".json").read_bytes())
    data = stem.with_suffix(".serial").read_bytes()
    records = ["Q20A " + " ".join(map(str, (*c, *reduction(c)))) for c in cases()]
    need(len(records) == 58, "coverage")
    records.append("Q20A fail 0")
    check(meta, data, records)
    count = mutations(meta, data, records)
    print(f"PASS Q20.A | 48 generic and 10 fold states | {count} mutations rejected")


if __name__ == "__main__":
    main()
