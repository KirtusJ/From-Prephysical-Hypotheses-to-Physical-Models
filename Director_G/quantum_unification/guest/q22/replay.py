"""Q22 checks on recorded outputs. Optional fresh boot(s) require the installation."""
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
    "energy": [
        "Q22A_Energy",
        "d5c719f7f5b0b5e87c339cdf0e6da45bc55d38b7b063919b03666a3f5b9fe4d7",
        "5f82ccec8a10e1362fd9fceb3c6affe8e3fa2cd50fc257e9b1a86b96f6934650",
        "33b62a01940f9a5a1e1150090b4025600619f8484de5278f619dcec1246e4895"
    ],
    "delay": [
        "Q22B_Delay",
        "23bd36e1374673ec1273f7727e8fd9a6efd19a7f3feab59ac4fbff607bc04fda",
        "d6aedb5934bfc536ab418b3ca365b8061763a66d6428c6c393d9c0a59a70b978",
        "8f75b181367fb9e807a1c449246f13d2702ebfde8f0b417e670245cf8885742e"
    ],
    "compton": [
        "Q22C_Compton",
        "1e8042593e41879d70b31a9b1545faf4eecb33139bbfc6c89988255a8f44b236",
        "2209b56417ec63bae247347f76f864737ed06ce27b0e2fd3aef2f0825288519f",
        "e1e2c766e679d5c79f448e5d52ed540dfd43d057efa3e1fda12fcb56a212b3ca"
    ],
    "photons": [
        "Q22D_Photons",
        "250e25c13c7f1279e46b18fe039cfc3e8e7bacdb4a52d27d2cf4466e36d5208c",
        "6ab23822f0e15c3fd30e94369babe79941c49918a3fbb37821b2e9fc7d3835f4",
        "eba46e45b5dd3a2ff49d122b2737ebd1b559596ec765e46c2f1a24586a5234d9"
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
        need(("Matched " if role == "compton" else "PASS") in out.stdout, role)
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
    print("PASS Q22", len(cases), "archived checks,", fresh, "fresh boots")


if __name__ == "__main__":
    main()
