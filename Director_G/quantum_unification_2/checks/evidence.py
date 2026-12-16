"""Validate paper-side evidence against the archived PCP-OS transcript.

This is a consistency check, not remote attestation or an independent boot.
The parent controls source, compiler, hardware, collection and verification.
"""
from pathlib import Path
import hashlib, json, re

root = Path(__file__).resolve().parents[1]


def need(cond, reason):
    if not cond:
        raise ValueError(reason)


def sha(file):
    return hashlib.sha256(file.read_bytes()).hexdigest()


def distinct(pairs):
    obj = dict(pairs)
    need(len(obj) == len(pairs), "duplicate field")
    return obj


def read_json(p):
    return json.loads(p.read_text(encoding="utf8"), object_pairs_hook=distinct)


def payload(app, base=root):
    d = base / "guest"
    label = app.split("_")[0]
    report = read_json(d / "logs" / (app + ".json"))
    files = {"loader": d / "run.py", "source": d / (app + ".c"),
             "serial": d / "logs" / (app + ".serial")}
    keys = ("source loader emulator compiler linker disk layout code "
            "variables elf kernel serial").split()
    need(set(report) == set(keys + ["application", "qemu_reaped", "payload"]), "guest schema")
    need(all(re.fullmatch(r"[0-9a-f]{64}", report[k]) for k in keys), "digest format")
    need(report["application"] == app and report["qemu_reaped"] is True, "application/exit")
    need(report["disk"] == "3bb422053c4a5265e5bfdc8e191d8080234c77220bbfa1936af13b2ee599cf65"
         and report["kernel"] == "52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550"
         and report["layout"] == "9237f5eac7b83a99fb2d20fe7becb4d7e960effc92959cd98bc493efc181443b",
         "research guest identity")
    for key, f in files.items():
        need(report[key] == sha(f), "changed " + key)
    s = files["serial"].read_text(encoding="utf8")
    start = re.findall(r"(?m)^starting Research \(\d+ bytes, SHA-256 ([0-9a-f]{64})\)$", s)
    need(start == [report["elf"]] and s.count("starting Research ") == 1, "measured ELF")
    need(s.count(report["kernel"] + " (measured; equal") == 1, "measured kernel")
    need("PCP OS kernel " in s and "x86_64" in s and "1920x1080" in s, "platform")
    end = re.findall(r"(?m)^Research ended ([^\n]*)", s)
    need(len(end) == 1 and re.match(r"DONE: exit 0 after \d+ s;", end[0]) and
         "ended FAULT" not in s and "KERNEL STOPPED" not in s and s.count("Research ended ") == 1,
         "termination")
    expected = [line for line in s.splitlines() if line.startswith(label + " ")]
    need(expected == report["payload"] and expected[-1:] == [label + " fail 0"], "guest rows")
    section = s.split("starting Research ")[1].split("Research ended ")[0].splitlines()[1:]
    need(section == expected, "run boundaries")
    return [line[len(label)+1:] for line in expected[:-1]]


def formal(name, log, base=root):
    src = base / "lean" / (name + ".lean")
    j = read_json(base / "lean" / (log + ".json"))
    need(j["mathlib"] == "c44e0c8ee63ca166450922a373c7409c5d26b00b" and
         "4.19.0" in j["version"] and "6caaee842e94" in j["version"], "Lean environment")
    need(j["total"] == sum(len(r["axioms"]) for r in j["proofs"].values()), "Lean count")
    r = j["proofs"][name]
    need(r["sha256"] == sha(src), "Lean source")
    text = src.read_text(encoding="utf8")
    names = re.findall(r"(?m)^(?:theorem|lemma) +([a-zA-Z0-9_']+)", text)
    need(names and names == re.findall(r"(?m)^#print axioms (\w+)$", text), "Lean selection")
    need(list(r["axioms"]) == [name + "." + s for s in names], "Lean contents")
    for keys in r["axioms"].values():
        need(isinstance(keys, list) and len(keys) == len(set(keys)) and
             set(keys) <= {"Classical.choice", "propext", "Quot.sound"}, "Lean assumptions")
    return names
