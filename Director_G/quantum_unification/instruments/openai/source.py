"""Parent-only configuration. Save a file location, never the file contents."""
import json
import os
from pathlib import Path
import re
import stat
import tempfile

from shared import Failure, need

NAME = "OPENAI_API_KEY"
LIMIT = 131072

def profile():
    base = os.environ.get("LOCALAPPDATA")
    need(os.name == "nt" and base, "Windows user profile required.")
    return Path(base)/"PCP-OS"/"OpenAI"

def valid(value):
    need(isinstance(value, str) and re.fullmatch(r"sk-[a-zA-Z0-9_.-]{16,2045}", value),
         "Missing or malformed OpenAI credential. Check the local source.")
    return value

def from_text(text):
    found = []
    for line in text.splitlines():
        if not re.match(r"^\s*(?:export\s+)?OPENAI_API_KEY\b", line):
            continue
        m = re.fullmatch(
            r"""\s*(?:export\s+)?OPENAI_API_KEY\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s#'"]+))(?:\s+#.*)?\s*""",
            line)
        need(m is not None, "Invalid OPENAI_API_KEY assignment. Expect one literal value.")
        found.append(valid(next(x for x in m.groups() if x is not None)))
    need(len(found) == 1, "Expected exactly one OPENAI_API_KEY assignment.")
    return found[0]

def read_source(path):
    try:
        need(path.is_absolute() and path.name in {".env", ".env.local"} and
             path.drive and not path.drive.startswith("\\") and not path.is_symlink(),
             "Select a local .env.local or .env file.")
        st = path.lstat()
        need(stat.S_ISREG(st.st_mode) and
             not getattr(st, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT,
             "A regular non-link file is required.")
        with path.open("rb") as f:
            raw = f.read(LIMIT + 1)
        need(len(raw) <= LIMIT and b"\0" not in raw, "Invalid or oversized environment file.")
        return from_text(raw.decode("utf-8-sig"))
    except (OSError, UnicodeError, ValueError):
        raise Failure("Local credential file unavailable or invalid.") from None

def link(path):
    path = path.absolute()
    read_source(path)
    base = profile()
    base.mkdir(parents=True, exist_ok=True)
    tmp = None
    try:
        with tempfile.NamedTemporaryFile("w", dir=base, delete=False, encoding="utf8") as f:
            tmp = Path(f.name)
            json.dump({"file": str(path)}, f)
        os.replace(tmp, base/"source.json")
    finally:
        if tmp is not None and tmp.exists():
            tmp.unlink()

def get():
    config = profile()/"source.json"
    if config.exists():
        try:
            with config.open("rb") as f:
                item = json.loads(f.read(32768))
            need(type(item) is dict and set(item) == {"file"} and type(item["file"]) is str,
                 "Invalid local credential reference. Link it again.")
            return read_source(Path(item["file"]))
        except (OSError, ValueError, TypeError, RecursionError):
            raise Failure("Cannot read local credential reference.") from None
    return valid(os.environ.get(NAME, ""))
