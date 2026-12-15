"""Integer replay and independent checks of the two Q17.I controls."""
import hashlib
import json
import math
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
APP = "Q17I_Variance"
Q = 1 << 54
PINS = {
    "disk": "3bb422053c4a5265e5bfdc8e191d8080234c77220bbfa1936af13b2ee599cf65",
    "loader": "835c0c6ad6a1d65286ca1ec90ff4035637ae539d3cde1eace2b391c3b6e31d4b",
    "kernel": "52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550",
    "layout": "9237f5eac7b83a99fb2d20fe7becb4d7e960effc92959cd98bc493efc181443b",
}


def need(ok, reason):
    if not ok:
        raise RuntimeError(reason)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def weak(k):
    # Directly enumerate pairs for s <= 2K. The remaining diagonal sums
    # are linear in s and use two integer accumulators.
    large = square = anomalous = 0
    for s in range(3, 2*k, 2):
        t = u = v = 0
        for n in range(1, min(k, s-1)+1):
            m = s-n
            z = n**3*m
            t += z
            if m <= k:
                u += z
                v += (n*m)**2
        den = s**6
        large += 4*Q*t // den
        square += 4*Q*u // den
        anomalous += 4*Q*v // den
    a = sum(n**3 for n in range(1, k+1))
    b = sum(n**4 for n in range(1, k+1))
    large += sum(4*Q*(s*a-b) // s**6 for s in range(2*k+1, 64*k, 2))
    return k, large, square, anomalous


def phase(n):
    # Discrete first differences, including both zeros outside the support.
    a = [0]
    for m in range(1, 64*n+1):
        x = (m*Q) // (n + m//2)**3 if m % 2 == 0 else (8*m*Q) // (2*n+m)**3
        y = (8*m*Q) // (2*n+3*m)**3
        a.append(x - (-1)**(n+m)*y)
    a.append(0)
    norm = sum(x*x for x in a)
    diff = sum((x-y)**2 for x, y in zip(a, a[1:]))
    return (n, (2*norm+diff)*n**3 // (4*Q), (6*norm-diff)*n**3 // (4*Q))


def payload(data):
    return [t for t in data.decode(errors="replace").splitlines() if t.startswith("Q17I ")]


def check(meta, data, rows):
    need(all(meta[k] == v for k, v in PINS.items()), "installation")
    need(meta["application"] == APP and meta["qemu_reaped"] is True, "run")
    need(meta["source"] == digest((HERE/(APP+".c")).read_bytes()), "source")
    need(meta["serial"] == digest(data), "serial")
    s = data.decode(errors="replace")
    need("UEFI v" in s and "display: Bochs, 1920x1080" in s, "configuration")
    need(meta["kernel"] + " (measured; equal" in s, "kernel")
    need(re.fullmatch("[0-9a-f]{64}", meta["elf"]) and
         re.search(r"starting Research \(\d+ bytes, SHA-256 " + meta["elf"] + r"\)", s),
         "program")
    need(s.count("Research ended") == 1 and "Research ended DONE: exit 0 " in s
         and "ended FAULT" not in s and "KERNEL STOPPED:" not in s, "exit")
    need(payload(data) == meta["payload"] == rows, "numerical mismatch")


def mutations(meta, data, rows):
    changes = [("Q17I fail 0", "Q17I fail 1"), ("DONE: exit 0", "DONE: exit 1"),
               (meta["elf"], "0"*64)]
    for row in rows[:-1]:
        for i in range(2, len(row.split())):
            tokens = row.split()
            tokens[i] = str(int(tokens[i])+1)
            changes.append((row, " ".join(tokens)))
    for old, new in changes:
        need(data.count(old.encode()) == 1, "ambiguous mutation")
        modified = data.replace(old.encode(), new.encode(), 1)
        revised = dict(meta, serial=digest(modified), payload=payload(modified))
        try:
            check(revised, modified, rows)
        except RuntimeError:
            continue
        raise RuntimeError("mutation escaped")
    return len(changes)


def main():
    stem = HERE/"logs"/APP
    data = stem.with_suffix(".serial").read_bytes()
    meta = json.loads(stem.with_suffix(".json").read_bytes())
    w = [weak(2**j) for j in range(2, 12)]
    p = [phase(2**j) for j in range(2, 11)]
    rows = [f"Q17I {tag} " + " ".join(map(str, row))
            for tag, series in (("weak", w), ("phase", p)) for row in series]
    rows.append("Q17I fail 0")
    check(meta, data, rows)
    rejected = mutations(meta, data, rows)
    k, t, s, a = w[-1]
    tail = (k*(k+1)//2)**2/(64*k)**4
    dt, da = [(w[-1][i]-w[-2][i])/(Q*math.log(2)) for i in (1, 3)]
    left, right = p[-1][1]/Q, p[-1][2]/Q
    need(tail + (32*k+1)/Q < 1.5e-8, "weak truncation")
    need(abs(dt+da-1/6) < 0.0001 and abs(da-1/15) < 0.0001, "slopes")
    need(abs((t-s)/Q - (math.log(2)/10-29/480)) < 1.5e-8, "tail control")
    need(abs(left-4/27) < .0002 and abs(right-164/405) < .0002, "phase control")
    print(f"PASS Q17.I | {len(rows)-1} rows | {rejected} mutations rejected")
    print(f"weak slopes {dt:.9f}, {da:.9f}, total {dt+da:.9f}, gap {(t-s)/Q:.9f}")
    print(f"phase control {left:.9f}, {right:.9f}")


if __name__ == "__main__":
    main()
