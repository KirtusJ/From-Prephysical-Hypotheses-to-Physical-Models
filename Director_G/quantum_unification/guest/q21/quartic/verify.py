"""Q21.A. Exact comparison to the reduced spectral blocks and profile checks."""
import hashlib
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
APP = "Q21A_Quartic"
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


def quartic_cases():
    for j in range(18):
        t = 2 if j else 0
        k = 1+j%2 if j%5 else 0
        if j < 8:
            coeff = [int(j == q) for q in range(2, 8)]
        else:
            coeff = [((5+i)*j+3*i) % 7 - 3 for i in range(6)]
        a, b, c, d, f, h = coeff
        spectator = (4*(b+d)-k*k)*t*t
        symmetric = 8*(b+d)*t*t
        trace = (16*a+8*b)*t*t
        skew = (16*c+8*d-2*k*k)*t*t
        mixed = -(8*f+4*h)*t*t
        need(symmetric-2*spectator == 2*k*k*t*t, "cubic obstruction")
        need(3*max(abs(symmetric),abs(spectator)) >= 2*k*k*t*t, "gap")
        if k*t:
            need(spectator < 0 or symmetric >= 2*k*k*t*t, "disjunction")
        need(not (spectator % 2 or symmetric % 2), "integral probes")
        for i, sigma in enumerate([0,-1,spectator//2,symmetric//2]):
            yield (j,i,t,k,sigma,-k*t,spectator-2*sigma,symmetric-2*sigma,
                   trace-2*sigma,skew-2*sigma,mixed)


def wave_checks():
    # Laurent coefficients of exp(M*r), one axis r and its color.
    # t=2*M, 8*pi*G=1, B_{u,perp}=exp(M*r)+exp(-M*r).
    def square(p):
        ans = {}
        for i, u in p.items():
            for j, v in p.items():
                ans[i+j] = ans.get(i+j,0) + u*v
        return ans

    for mass in range(1, 9):
        def diff(p):
            return {n:mass*n*v for n, v in p.items() if n and v}

        b = {-1:1, 1:1}
        metric = {-2:-1, 0:2, 2:-1}
        mass2 = mass*mass
        need(diff(diff(b)) == {n:mass2 for n in b}, "massive equation")
        need(sum(metric.values()) == sum(diff(b).values()) == 0, "axis")
        h2, b2, lap = square(diff(b)), square(b), diff(diff(metric))
        for n in h2.keys() | b2.keys() | lap.keys():
            stress = h2.get(n,0) + mass2*b2.get(n,0)
            need(2*stress == -lap.get(n,0), "Einstein equation")
        need(mass2*b2[0] != -h2[0]*2, "factor-of-two control")


def payload(data):
    return [s for s in data.decode(errors="replace").splitlines() if s.startswith("Q21A ")]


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
    changes = [("Q21A fail 0", "Q21A fail 1"), ("DONE: exit 0", "DONE: exit 1"),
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
    wave_checks()
    rows = ["Q21A " + " ".join(map(str,r)) for r in quartic_cases()]
    need(len(rows) == 72, "coverage")
    rows.append("Q21A fail 0")
    check(meta, data, rows)
    count = mutations(meta, data, rows)
    print(f"PASS Q21.A | 72 Hessians, 8 wave controls | {count} mutations rejected")


if __name__ == "__main__":
    main()
