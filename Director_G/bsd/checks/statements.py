"""Check pinned source identities and an exact declaration-prefix match. No Lean elaboration."""
import argparse
from pathlib import Path
from hashlib import sha1
import json
from urllib.request import urlopen

def require(ok, message):
    if not ok:
        raise ValueError(message)

def replay(root, fetch):
    src = {}
    manifest = json.loads(Path(__file__).with_name("sources.json").read_bytes())
    for repo, entry in manifest.items():
        for name, oid in entry["files"].items():
            path = root / name
            if fetch and not path.exists():
                url = f"https://raw.githubusercontent.com/{repo}/{entry['rev']}/{name}"
                with urlopen(url, timeout=30) as r:
                    b = r.read(1_000_000)
            else:
                b = path.read_bytes()
            blob = sha1(b"blob %d\0" % len(b) + b).hexdigest()
            require(blob == oid, "Git blob mismatch for " + name)
            if not path.exists():
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(b)
            src[name] = b.decode("utf8")
    cfg = json.loads(src["lean/ComparatorChallenges/BSD.json"])
    thm = "WeierstrassCurve.Affine.Rat.weakBSD"
    require(cfg["theorem_names"] == [thm], "wrong target")
    require(cfg["permitted_axioms"] == ["propext", "Classical.choice", "Quot.sound"], "axiom configuration")
    def module(key):
        return src["lean/" + cfg[key + "_module"].replace(".", "/") + ".lean"]
    def public(s):
        start = "@[expose] public section"
        last = "theorem weakBSD : NumberField.WeakBSD E := by\n"
        require(s.count(start) == s.count(last) == 1, "declaration boundary")
        return s[s.index(start):s.index(last)+len(last)]
    c, a = module("challenge"), module("solution")
    require(public(c) == public(a), "declaration text")
    require("sorry" in c and "sorry" not in a, "unexpected target wrapper")
    pkg = json.loads(src["lean/lake-manifest.json"])["packages"]
    require([p["rev"] for p in pkg if p["name"] == "mathlib"] ==
            [manifest["leanprover-community/mathlib4"]["rev"]], "mathlib mismatch")
    print(len(src), "blob identities matched")
    print(thm, len(public(c).encode("utf8")), "bytes shared through theorem header")
    print(src["lean/lean-toolchain"].strip(), "source inspection only")

if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("cache", type=Path)
    p.add_argument("--download", action="store_true")
    a = p.parse_args()
    replay(a.cache, a.download)
