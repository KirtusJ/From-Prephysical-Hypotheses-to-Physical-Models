"""Q27 checks on recorded outputs. Optional fresh boot(s) require the installation."""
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
    "extension": [
        "Q27A_Extension",
        "34c1120c5d4c6f6a65329be66c366982115b3f037559292a85f88fb9617c8d39",
        "abbf994ee3609f5aa4921b6f3e66cf8e6b55a86a7ab414d50ac41926e06b637c",
        "1af9fb8c5ed2355569edada521d7a81a594dd73558718672288d47ac087e0db6"
    ],
    "matter": [
        "Q27B_Matter",
        "22d420a1a13755b42b45fb800025e67d0d252878e8eb6679c952a5da8dfa9292",
        "d54def6398caa23cc8796f028c8d8dae2aa6fd259812cb6955f0190a36d522f3",
        "8321c43d0b01865844712d7cac692029b58530f922e4b98d33da4fcec87d2bd7"
    ],
    "flavour": [
        "Q27C_Flavour",
        "90cafdcadedbd2c2de3ac4c4f8ff840898db3655b38b0373c447078cf00d3c43",
        "3edb792418ec064de873f39d4c0e05803d9c95b2106b35e1fb41882b07029ff4",
        "434e2f28239bb0e8889770323722e64e43235e246da6f4f21dc2616ca3b71e16"
    ],
    "yukawa": [
        "Q27D_Yukawa",
        "12105bdac669713d8e468584f37946f28a46c51c843968788c93e30ba9016af4",
        "341c9ed3a1d2ab6728f2894906fa7e5c6f31317568ae643a63efa6003da38bf8",
        "ad9435ae83de2bd79309fa1c80c70b6d549a0e7c8cc17184c5bf5843bd2ac9d9"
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
        need(("Matched " if role == "flavour" else "PASS") in out.stdout, role)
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
    print("PASS Q27", len(cases), "archived checks,", fresh, "fresh boots")


if __name__ == "__main__":
    main()
