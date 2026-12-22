"""Stream the two MIT exports, checking byte counts and both published digest pairs.

Python 3.14. Network only with --download. No export code is executed.
The uncompressed solution does not have to fit on the destination filesystem.
"""
import argparse
from compression import zstd
from hashlib import sha256
from pathlib import Path
from urllib.request import urlopen
import shutil

URL = "https://math.mit.edu/~drew/openai-bsd/exports/"
PINS = {
    "challenge": (36382640, "a85a9f4a42badaa2f3c64eadf2e33788374a36e232bd9f61d573ffcb6980aef3",
                  "13da703ca49ddd72d4c15e900abb12a7814aae1aeb587e7a3aa1ab32c53cca3f"),
    "solution": (1151531726, "c2327151e29c760b517d08201c5c254d08d567b52db6d2eed7fefb0361396481",
                 "f66afb7644f13b6a445796484080d253efd4f4417edd397941f5989379419e7e"),
}

def stream(f, maximum, dst=None):
    h = sha256()
    n = 0
    while chunk := f.read(2**20):
        n += len(chunk)
        if n > maximum:
            raise ValueError("oversize input")
        h.update(chunk)
        if dst is not None:
            dst.write(chunk)
    return n, h.hexdigest()

def check(cache, label, download):
    size, outer, inner = PINS[label]
    p = cache / ("BSD-" + label + ".ndjson.zst")
    if not p.exists() and download:
        if shutil.disk_usage(cache).free < size + 2**31:
            raise OSError("insufficient reserve")
        tmp = p.with_suffix(".partial")
        print("fetch", label, flush=True)
        with urlopen(URL + p.name, timeout=90) as r, tmp.open("xb") as f:
            if stream(r, size, f) != (size, outer):
                raise ValueError("bad download")
        tmp.rename(p)
    with p.open("rb") as f:
        if stream(f, size) != (size, outer):
            raise ValueError("compressed digest or length")
    with zstd.open(p, "rb") as f:
        count, observed = stream(f, 10_000_000_000)
    if observed != inner:
        raise ValueError("uncompressed digest")
    print(label, "outer", size, outer, "inner", count, observed, flush=True)

if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("cache", type=Path)
    ap.add_argument("--download", action="store_true")
    args = ap.parse_args()
    args.cache.mkdir(parents=True, exist_ok=True)
    for name in PINS:
        check(args.cache, name, args.download)
