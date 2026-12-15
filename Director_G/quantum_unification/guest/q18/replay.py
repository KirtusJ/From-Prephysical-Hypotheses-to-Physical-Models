"""Q18 checks on recorded outputs. Optional fresh boot(s) require the installation."""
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
    "geometry": [
        "Q18A_Geometry",
        "4e2245e92a43f37baca960ae6da553407abe9e5d8811edb13dd3c0562caa7ce4",
        "dab13a934b74b851c52b890f95db47e8dab477704f8c70b0d5ee43e877835ad9",
        "b42999901e30906290963d7c4dfdf489248943d2065009ce83fe175bcc44d08a"
    ],
    "hessian": [
        "Q18B_Hessian",
        "ba6692be9d2df30be1e48b769aad3919e10f3cea69fc531733a5a2f9e6c6a86b",
        "1e2b8c8e18dac05e82a760d0c977f98fe73f76e178ed282250331a08b69d7f68",
        "2802a944baf7ac8ed96fddefecb89da3fcbb14e06305d7ca8a495e56865ff74b"
    ],
    "multiplets": [
        "Q18C_Multiplets",
        "5b036fb95b0c9bd77dfd8bedb03027fe0a07d7ecd96780717e6a937dd0ce3eab",
        "28e593b22a1548cfe1c7aae98dc821d11c2bbce75b5756e932deddf4ea7b42a6",
        "b810c147ce0bce876e5ae38c7b555cd2fa9129159183f895ee32ac78a99b7842"
    ],
    "cone": [
        "Q18D_Cone",
        "a39c6df1d27ccb2bc0054c88a232d1ac3fa4f876527bc34dc000ec491d28fb36",
        "af3c9646407d537c7175707509d5009ac4e3872c6853ab8681bcd258db6b44bc",
        "16936b8fc19c155f154a3f91b81b8cee7ecf00e2ef070c5c7b5ad8ebcbdab1a0"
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
        need(("Matched 62 guest data rows and clean exit." if role == "multiplets" else "PASS") in out.stdout, role)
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
    print("PASS Q18", len(cases), "archived checks,", fresh, "fresh boots")


if __name__ == "__main__":
    main()
