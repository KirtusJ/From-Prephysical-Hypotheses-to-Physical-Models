"""Q20 checks on recorded outputs. Optional fresh boot(s) require the installation."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import re
from shutil import copyfile
import subprocess
import sys
import tempfile

here = Path(__file__).resolve().parent
runner = here.parent / "run.py"
shared = {
    "loader": "835c0c6ad6a1d65286ca1ec90ff4035637ae539d3cde1eace2b391c3b6e31d4b",
    "emulator": "47d57a6072e0bb3bd98f87926eb129eb1736dfe818c67b3b81ef7ce4edd0b3cd",
    "compiler": "1fc5c404c7f90b517053eae053bb1ca39580d6e9f322302b302ab29c1a238850",
    "linker": "6233fb813c61ea464a1e0259b8c18c0a14308883118257eab1f4c6028d22514b",
    "disk": "3bb422053c4a5265e5bfdc8e191d8080234c77220bbfa1936af13b2ee599cf65",
    "layout": "9237f5eac7b83a99fb2d20fe7becb4d7e960effc92959cd98bc493efc181443b",
    "code": "33090cc07675baa5190d9f1e84bf5176b33bcbfa9bacac522961150cdb6dbb2a",
    "variables": "ed96de34e0c58336a1f6b4b737f47e8b04edf3efd545e4e6d0558d0a88997968",
    "kernel": "52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550"
}
# Per role list the executable name and digests of source, guest ELF and serial.
cases = {
    "triad": [
        "Q20A_Triad",
        "f4b156ce9773f6a055cf6c0a0c786975ac0213c2d70fe4ed783a45752894ae9d",
        "8e89b32dfdf60b846fc5c51c077abefe7af6c230bd00b6aec88c1e16cb4e4c7d",
        "efd8e87f5deb11f90c78d2d7d961f44a04daf4bcee8e0d26a63dc77d10bf26e7"
    ],
    "inhomogeneous": [
        "Q20B_Inhomogeneous",
        "34b760de6099641f93e674bcf6a3021c78aae4155efeba4710eeb7303af13758",
        "b723ab008e0737d8f5f1c67c377e14e6f8194bd7d20afcefcdfa0113c8d62937",
        "7a234b748306b697de29bac7e11135c2751777a23ec000e0e06b3137e2f15a9d"
    ],
    "completion": [
        "Q20C_Completion",
        "1f55ea50b28411899391f6008b61ffdeb8da0c97d2cb9941fa981821e4bf2131",
        "6ac70a6f7330dd7a466f53a4b5a1533aa2065395ecb2e987b2d4c5ef84e611cf",
        "16f125415e36b3d9f754fa1bd3f217393b7df5fe44de2b93e4453f813d328413"
    ],
    "waves": [
        "Q20D_Waves",
        "df5ca2c77dc6a6431bc4b316874e38831414f7e11d975cc018ee0675f202a1bf",
        "55a6a89a88d53c1c67525962bc4284f943517554304638f13628eb7ae5970f74",
        "f395a07e9c30f7d7f64066fc3f6304e3b64e1636d16ec47eb20a3d12572bda88"
    ]
}


def need(test, cause):
    if not test:
        raise RuntimeError(cause)


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def evidence(folder, role, original=True):
    app, src, elf, archive = cases[role]
    tag = app.split("_")[0]
    need(digest(folder / (app + ".c")) == src, (role, "source"))
    receipt = json.loads((folder / "logs" / (app + ".json")).read_bytes())
    log = folder / "logs" / (app + ".serial")
    h = digest(log)
    if original:
        need(h == archive, (role, "archive"))
    lines = log.read_text(encoding="utf8", errors="replace").splitlines()
    need(sum(shared["kernel"] + " (measured; equal" in s for s in lines) == 1, role)
    starts = [s for s in lines if s.startswith("starting Research")]
    need(len(starts) == 1 and re.fullmatch(r"starting Research \(\d+ bytes, SHA-256 " + elf + r"\)", starts[0]), role)
    ends = [s for s in lines if "Research ended" in s]
    need(len(ends) == 1 and ends[0].startswith("Research ended DONE: exit 0 "), role)
    need(not any("ended FAULT" in s or "KERNEL STOPPED:" in s for s in lines), role)
    payload = [s for s in lines if s.startswith(tag + " ")]
    need(len(payload) > 1 and payload[-1] == tag + " fail 0", role)
    expected = dict(shared, application=app, elf=elf, source=src, serial=h,
                    qemu_reaped=True, payload=payload)
    need(receipt == expected and receipt["qemu_reaped"] is True, (role, "receipt"))
    return payload


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--boot", choices=["all", *cases])
    ap.add_argument("--work", type=Path, help="directory containing vm/ and tools/")
    opt = ap.parse_args()
    if opt.boot and not opt.work:
        ap.error("fresh execution requires --work")
    need(digest(runner) == shared["loader"], "runner")
    python = [sys.executable, "-IBO", "-X", "utf8"]
    fresh = 0
    for role, (app, *_) in cases.items():
        folder = here / role
        payload = evidence(folder, role)
        out = subprocess.run(python + [folder / "verify.py"], cwd=folder, check=True,
                             stdout=subprocess.PIPE, encoding="utf8", timeout=150)
        need(("Matched " if role == "completion" else "PASS") in out.stdout, role)
        print(role, len(payload)-1, "records checked", flush=True)
        if opt.boot in ("all", role):
            with tempfile.TemporaryDirectory() as tmp:
                d = Path(tmp)
                copyfile(runner, d / runner.name)
                copyfile(folder / (app + ".c"), d / (app + ".c"))
                subprocess.run(python + [d / runner.name, app, "--work", opt.work.resolve()],
                               cwd=d, check=True, stdout=subprocess.DEVNULL, timeout=200)
                need(evidence(d, role, original=False) == payload, (role, "changed outputs"))
                fresh += 1
                print(role, "fresh guest matched", flush=True)
    print("PASS Q20", len(cases), "archived checks,", fresh, "fresh boots")


if __name__ == "__main__":
    main()
