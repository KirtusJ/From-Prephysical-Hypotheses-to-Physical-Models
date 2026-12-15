"""Read the existing PCP-OS transport from a sibling, without inheriting API settings."""
import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
HERE = ROOT.parent
PINS = {
    "bridge.py": "edff9b5b14f5657902085ef7ba7d24a8d5d7237efa4b89cc8e5f1148696fa92b",
    "provider.py": "40e30014ee8b2da5551663ae6c27ad4a8627f521f0d9e08fe9f786418d01ae51",
    "wire.py": "d6e6c054a1411d77fd52b3d1cf5463b361a20853b47c696f093f63e4118e2f91",
    "vault.py": "2d1f930744b638c74b3dbfee248fb5d7e4fec9957ce2503ba037639bf88e1aaf",
    "guest.c": "cdbfdfdccffcdeb578504fac39406417644a0d83eb12f2a927eadd55789b7ebd",
}

def locate():
    for folder in (HERE/"gemini-harness", HERE/"gemini"):
        if (folder/"bridge.py").is_file():
            for name, pin in PINS.items():
                data = (folder/name).read_bytes().replace(b"\r\n", b"\n")
                if hashlib.sha256(data).hexdigest() != pin:
                    raise RuntimeError("Review the shared transport before updating its source pins.")
            return folder
    raise RuntimeError("Missing PCP-OS research transport. Install the sibling directory.")

TRANSPORT = locate()
sys.path.insert(1, str(TRANSPORT))
import bridge
import provider
import vault
import wire

for mod in (vault, provider, wire, bridge):
    if Path(mod.__file__).resolve().parent != TRANSPORT.resolve():
        raise RuntimeError("Unexpected transport source")

Failure = vault.Failure
need = vault.need
MAX_INPUT = provider.MAX_INPUT
MAX_ANSWER = provider.MAX_ANSWER
