"""Run the nine-step lower-bound replay with bounded memory for proof export.

Usage: python w9_replay.py W8SAT_PY DRAT_TRIM NEW_OUTPUT_DIRECTORY
The input encoder is Director Z's w8sat.py at commit 7f788393.
The checker is a compiled drat-trim executable. Large outputs stay local.
"""

import hashlib
import json
from pathlib import Path
import runpy
import subprocess
import sys
from unittest.mock import patch

import pysolvers
from pysat.solvers import Cadical153, Solver

FORMULA_SHA256 = "bef301fc3e3acae26b858f5c64108aa307c5b6d7a313382285455316dde4c157"


def streamed_proof(solver):
    """Decode whole clauses through PySAT's own converter, in bounded batches."""
    pysolvers.flushpr(solver.prfp)
    solver.prfile.seek(0)
    tail = b""
    while block := solver.prfile.read(262144):
        data = tail + block
        cut = data.rfind(b"\0") + 1
        tail = data[cut:]
        if cut:
            yield from Solver._proof_bin2text(data[:cut])
    if tail:
        # PySAT also recognizes a final bare add marker as the empty clause.
        if tail != b"a":
            raise ValueError("Incomplete literal at the end of the binary proof")
        yield "0"


def verify(checker, cnf, proof, log, expected):
    with log.open("xb") as output:
        rc = subprocess.run(
            [checker, cnf, proof], stdout=output, stderr=subprocess.STDOUT
        ).returncode
    with log.open("rb") as stream:
        passed = any(line.strip() == expected for line in stream)
    if not passed or (expected == b"s VERIFIED" and rc != 0):
        raise RuntimeError(f"Proof checker exit {rc}; see {log}")


def main(encoder, checker, directory):
    directory.mkdir(parents=True, exist_ok=False)
    out = directory / "five.json"
    cnf, proof = (Path(str(out) + ext) for ext in (".cnf", ".drat"))
    # Change only the proof-export iterator and the two text file line endings.
    # The encoder, DIMACS clauses, solver invocation and proof content are intact.
    ordinary_open = open

    def use_lf(name, mode="r", *args, **kwargs):
        if mode == "x" and Path(name) in (cnf, proof):
            kwargs["newline"] = "\n"
        return ordinary_open(name, mode, *args, **kwargs)

    with (
        patch.object(sys, "argv", [str(encoder), "9", "5", str(out), "lex,proof"]),
        patch.object(Cadical153, "get_proof", streamed_proof),
        patch("builtins.open", use_lf),
    ):
        runpy.run_path(str(encoder), run_name="__main__")
    decision = json.loads(out.read_text())
    assert decision["S0"] and decision["S1"] and decision["S2_result"] == "UNSAT"
    with cnf.open("rb") as stream:
        assert hashlib.file_digest(stream, "sha256").hexdigest() == FORMULA_SHA256
    with proof.open("rb") as stream:
        print(
            "DRAT SHA-256",
            hashlib.file_digest(stream, "sha256").hexdigest(),
            flush=True,
        )
    verify(checker, cnf, proof, directory / "verify.log", b"s VERIFIED")
    prefix = directory / "prefix.drat"
    with proof.open("rb") as stream, prefix.open("xb") as cut:
        cut.write(stream.read(262144).rsplit(b"\n", 1)[0] + b"\n")
    verify(checker, cnf, prefix, directory / "control.log", b"s NOT VERIFIED")
    print("The checker verified the full proof and rejected the incomplete control.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with Python assertions enabled")
    main(*(Path(arg).resolve() for arg in sys.argv[1:]))
