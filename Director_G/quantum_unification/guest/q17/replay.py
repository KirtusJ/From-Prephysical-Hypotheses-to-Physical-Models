"""Q17 checks on recorded outputs. Optional fresh boot(s) require the installation."""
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
    "optics": [
        "Q17A_Optics",
        "86bbbafecc664e60c38a70ff9eb34caccc795a1fa7edff53785e17c39641b8a9",
        "f183a678e65f9997f67105210a097abc1ffee8b7edd327f0d1aa8d5cbfe74c8f",
        "4ee0a64eb7dbc78cb8f35396a1b06342be83e01f2fbe2fa2fbd9d47e70d7a062"
    ],
    "transport": [
        "Q17B_Transport",
        "d4b26738271c75f75c79ff61f061b05fdba0bd0a1ffd9fe0f738b4ca5c9bdc37",
        "b0b66fc8e72ada8216f5ed73439d93d96e267032673bc0068c9df12a2055ccb3",
        "dbab54c4f3a73495cde5a7ae413e6a20dc8746898137759d1bcd55e2c0437e2a"
    ],
    "spectrum": [
        "Q17C_Return",
        "cb27e289e023d8f209ddbee685cc0253fa2c15d71258d4ce80c09d0b227c5d7e",
        "1b0290db04bade0581f85308c6d032ce4784e0d7c09ee16c9720b1e959b7a192",
        "b9b9851dee4eaa8277db19965118c5377350f0616207a69b75bd50ea5c2b81a7"
    ],
    "form": [
        "Q17D_Form",
        "cd89106b03bcaba390130435ada2c5db346b3ed609722b521a1e2c8426c54f2c",
        "cc5c8f82ef56daaa92662bc5e4ebdb668f7ccba08bb23e337966dde061a52ab5",
        "ee3836004bf809ca560433d0d9016f02ee0cc8e13bd657534c58cf4f4241fcf1"
    ],
    "radial": [
        "Q17E_Radial",
        "7e81b08a2c29d6759626775f6057bb9f3ae6f5f99ea0bf477503b39cb17c2ec0",
        "f89cc53c1229ee6048fcf0e881c415b14853a052245654b3f8b7cea86d48d1bd",
        "c689796fc83545ab6e7ae83806157dcb0a65dadcc1ebac1689bcf7a895431632"
    ],
    "clocks": [
        "Q17F_Clocks",
        "5fe8d903bfbed2a7701fee0d8997a195e666b5841566cc1782d92d97a492eab7",
        "bba07d277756c489640f3787853b0f63b212aedee6592cd1041dafc9479052db",
        "7b30725a995b28ee6089e20ba7fee647490f9596eaba95941c3ca7c0a2bbeca9"
    ],
    "single": [
        "Q17G_Single",
        "71493b781aef5c89eb608021bce482cfcd8cb94457f24ba407766879fe7a61b0",
        "4b4a2eb0742bef42508f469b884ce312a9d020b551bffd8eaca6fcea8bc447f2",
        "47e24a82e866da1c462589403cdf4c6ca8c1af0c0ed005385827b43a607446b4"
    ],
    "dimension": [
        "Q17H_Dimension",
        "a6fb91dae86b99955dd6cb6ea93e4226e43f95925249a0ad94c51c6ad9234f67",
        "5eba7d31295ee706243ce22290afe8fc009fe9b0af5157bb607742096ffd89c9",
        "cf52d3fef5ce60b6b0983e08f182b4f02b791a0a0666260e87505577e8594ece"
    ],
    "variance": [
        "Q17I_Variance",
        "d71b58a6ef0b71cb116e51738b811824f8aff154de30acefa821ea9388a64740",
        "68c12f76dd93ee0fa2777a10c4321e093c570c91cc936a009887086a89795289",
        "f0c46feec08711513627beb5680710d128ae7594554924e9a9482656c61ffb72"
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
        need(({"clocks": "Matched 12243 guest biases.", "dimension": "Matched 100 exact phase rows"}.get(role, "PASS")) in out.stdout, role)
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
    print("PASS Q17", len(cases), "archived checks,", fresh, "fresh boots")


if __name__ == "__main__":
    main()
