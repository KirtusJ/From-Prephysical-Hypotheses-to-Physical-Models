"""Q24 checks on recorded outputs. Optional fresh boot(s) require the installation."""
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
    "vacuum": [
        "Q24A_Vacuum",
        "1fce9151ca0ca93a20e46aa27cef2b00a8c2a4c73f8b5de68d42077ca0c7c1df",
        "2d19354b722083ee60f794cdfa0bcf440a396d46eb0ddb6099c76230d84fff96",
        "2df3b5e405ed60c312fed94b22f1a3b0bcca3c8641cb4e0d38cf7d1970e07a4f"
    ],
    "strong": [
        "Q24B_Strong",
        "12e3ab59e2ee41f72616827961f0c38a5038f9ad337a5dc488425fb5cb47e55d",
        "e1c4949c6f305833722285faf7a5244bbb8ff584e41888b54f51624fa59f619c",
        "9a044f90c8d5c72f971aaf4fd80c66b990be4ab19df70620206c1c6597110ef2"
    ],
    "running": [
        "Q24C_Running",
        "0847d6924611ceffc3250692af861eb02e5ba28166f45ae7d53b769c1ad5b6fa",
        "10f1811fed099912d59c468ff93046402b908106278084b91d3c481d90f4e703",
        "d438e731eb9934e8ca942f8eabd3bd5077847e9084f0fd537aacdae256e01885"
    ],
    "embedding": [
        "Q24D_Embedding",
        "a88393dc900e4bfede8bf596df327d07785e36a2da4657b6362f86450cb55562",
        "15c3973d9cfcf601c0b3aa26651b5760aa91e6dd4ea85e0d7ffb7e690e00128e",
        "1a2d37f89a502442d917fc549ee225ffc073a7d260b300dafe10c5b24326c1e0"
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
        need(("Matched " if role == "running" else "PASS") in out.stdout, role)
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
    print("PASS Q24", len(cases), "archived checks,", fresh, "fresh boots")


if __name__ == "__main__":
    main()
