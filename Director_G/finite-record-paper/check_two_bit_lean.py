"""Run inside the research repository with elan and the named toolchain installed."""
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

pin = "a9a9e10ddec2120ed8d46087c8e0c14affd56b2c"
module = "Director_Z/papers/write_only_records/checks/lean/Walk5.lean"
toolchain = sys.argv[1] if len(sys.argv) > 1 else "leanprover/lean4:v4.12.0"
with tempfile.TemporaryDirectory() as work:
    directory = Path(work)
    (directory/"Walk5.lean").write_bytes(subprocess.check_output(["git","show",pin+":"+module]))
    shutil.copyfile(Path(__file__).with_name("TwoBitW5.lean"), directory/"TwoBitW5.lean")
    env = dict(os.environ, LEAN_PATH=str(directory))
    for args in (["-o","Walk5.olean","Walk5.lean"], ["TwoBitW5.lean"]):
        subprocess.run(["elan","run",toolchain,"lean",*args],cwd=directory,env=env,check=True)
