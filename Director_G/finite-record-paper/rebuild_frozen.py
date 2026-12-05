"""From any checkout containing the pin, rebuild and compare the frozen working PDF."""
import argparse
import hashlib
import os
from pathlib import Path
import subprocess
import tempfile

PIN = "10f9c1652d9ec78030f9b7441d1dc35a7b9018c3"
DIRECTORY = "Director_Z/papers/write_only_records"
PDF = "When_does_a_finite_record_reproduce_classical_counting_in_a_quantum_walk.pdf"
SHA256 = "a9442c70b169e0954ecb3baaadd40f99a4efe79e27dfe039cc215e1b95c04a4b"
EPOCH = "1796499939"


def git_file(name):
    return subprocess.check_output(["git","show",f"{PIN}:{DIRECTORY}/{name}"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--only-cached", action="store_true",
                        help="Build with the existing Tectonic resource cache")
    args = parser.parse_args()
    deposited = git_file(PDF)
    if hashlib.sha256(deposited).hexdigest() != SHA256:
        raise SystemExit("The deposited PDF does not match the frozen hash.")
    with tempfile.TemporaryDirectory() as tmp:
        d = Path(tmp)
        for name in ("manuscript.tex","w5_readout.pdf"):
            (d/name).write_bytes(git_file(name))
        command = ["tectonic"] + (["--only-cached"] if args.only_cached else []) + ["manuscript.tex"]
        subprocess.run(command,cwd=d,env=dict(os.environ,SOURCE_DATE_EPOCH=EPOCH),check=True)
        rebuilt = (d/"manuscript.pdf").read_bytes()
        print("Rebuilt SHA-256:", hashlib.sha256(rebuilt).hexdigest())
        if rebuilt != deposited:
            raise SystemExit("Byte comparison failed. Check engine, bundle and fonts against the recorded build.")
    print("Byte-for-byte match to the frozen PDF.")


if __name__ == "__main__":
    main()
