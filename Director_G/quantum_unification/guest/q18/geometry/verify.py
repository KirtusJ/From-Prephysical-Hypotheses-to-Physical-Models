"""Q18.A. Replay the coordinate calculation using two constant-curvature factors."""
import hashlib
import itertools
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
APP = "Q18A_Geometry"
PINS = {
    "disk": "3bb422053c4a5265e5bfdc8e191d8080234c77220bbfa1936af13b2ee599cf65",
    "loader": "835c0c6ad6a1d65286ca1ec90ff4035637ae539d3cde1eace2b391c3b6e31d4b",
    "kernel": "52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550",
    "layout": "9237f5eac7b83a99fb2d20fe7becb4d7e960effc92959cd98bc493efc181443b",
}


def need(test, reason):
    if not test:
        raise RuntimeError(reason)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def expected():
    cases = itertools.product((-5, -2, 2, 5), (-3, 0, 2), (-4, 0, 3), range(5))
    records = []
    accepted = derivative_only = 0
    for k, x, y, mode in cases:
        s = k*k
        # Einstein tensor of each two-dimensional factor is minus
        # the other factor's sectional curvature times the identity.
        lorentz = 1 if mode == 1 else -1
        sphere = -1 if mode == 2 else 1
        einstein = tuple(-s*c for c in (sphere, lorentz, lorentz, sphere))
        # The Cartan coefficient of du wedge dphi is flux5/5.
        flux5 = 5*(k + int(mode == 3)) + y*int(mode == 4)
        source = tuple(a*flux5**2 for a in (-1, 1, 1, -1))
        current = int(mode == 4)
        balance = tuple(25*e for e in einstein) == source
        on_shell = int(balance and not current)
        need(on_shell == int(mode == 0), "control")
        derivative_only += int(balance and current)
        accepted += on_shell
        data = (k, x, y, mode, *einstein, *source, current, on_shell)
        records.append("Q18A " + " ".join(map(str, data)))
    need((len(records), accepted, derivative_only) == (180, 36, 12), "coverage")
    return records + ["Q18A fail 0"]


def payload(data):
    return [s for s in data.decode(errors="replace").splitlines() if s.startswith("Q18A ")]


def check(meta, data, reference):
    need(all(meta[k] == v for k, v in PINS.items()), "configuration")
    need(meta["application"] == APP and meta["qemu_reaped"] is True, "guest")
    need(meta["source"] == digest((HERE / (APP + ".c")).read_bytes()), "source")
    need(meta["serial"] == digest(data), "serial")
    s = data.decode(errors="replace")
    need("UEFI v" in s and "display: Bochs, 1920x1080" in s, "display")
    need(meta["kernel"] + " (measured; equal" in s, "kernel")
    need(re.fullmatch("[0-9a-f]{64}", meta["elf"]) and
         re.search(r"starting Research \(\d+ bytes, SHA-256 " + meta["elf"] + r"\)", s),
         "program")
    need(s.count("Research ended") == 1 and "Research ended DONE: exit 0 " in s
         and "ended FAULT" not in s and "KERNEL STOPPED:" not in s, "exit status")
    need(payload(data) == meta["payload"] == reference, "coordinate check")


def mutations(meta, data, reference):
    changes = [("Q18A fail 0", "Q18A fail 1"), ("DONE: exit 0", "DONE: exit 1"),
               (meta["elf"], "0"*64)]
    for line in meta["payload"][:-1]:
        for j in range(1, 15):
            fields = line.split()
            fields[j] = str(int(fields[j])+1)
            changes.append((line, " ".join(fields)))
    for old, new in changes:
        need(data.count(old.encode()) == 1, "mutation ambiguous")
        changed = data.replace(old.encode(), new.encode(), 1)
        revised = dict(meta, serial=digest(changed), payload=payload(changed))
        try:
            check(revised, changed, reference)
        except RuntimeError:
            continue
        raise RuntimeError("mutation accepted")
    return len(changes)


def main():
    path = HERE / "logs" / APP
    meta = json.loads(path.with_suffix(".json").read_bytes())
    serial = path.with_suffix(".serial").read_bytes()
    reference = expected()
    check(meta, serial, reference)
    count = mutations(meta, serial, reference)
    print(f"PASS Q18.A | 36 solutions | 144 negative controls "
          f"(12 fail only divergence at sample) | {count} mutations rejected")


if __name__ == "__main__":
    main()
