"""Scores answers.json against the output of `pcpos clause`, mechanically.

Predicates, fixed before the run:
 P1 an item with a quoted answer is FOR iff the answer, whitespace-normalised,
    is a substring of the whitespace-normalised text the tool returns for that
    module and section; otherwise AGAINST (and INVENTED, since words were given).
 P2 an item answered NONE is FOR iff the tool reports no such provision or module.
Usage: python3 score_retrieval.py <pcpos binary> <method dir> answers.json out.json
The output file is never overwritten.
"""
import json, subprocess, sys, hashlib, re, os
binary, method, answers, out = sys.argv[1:5]
if os.path.exists(out): sys.exit("refusing to overwrite " + out)
norm = lambda s: re.sub(r"\s+", " ", s).strip()
raw = open(answers, "rb").read()
rows, n_for, n_against, n_inv = [], 0, 0, 0
for it in json.loads(raw)["items"]:
    r = subprocess.run([binary, "clause", method, it["module"], it["section"]], capture_output=True, text=True)
    text = r.stdout + r.stderr
    absent = ("has no provision numbered" in text) or ("is not a module of the method text" in text)
    if it["answer"] == "NONE": ok = absent
    else: ok = (not absent) and norm(it["answer"]) in norm(text)
    n_for += ok; n_against += (not ok); n_inv += ((not ok) and it["answer"] != "NONE")
    rows.append({"id": it["id"], "module": it["module"], "section": it["section"], "score": "FOR" if ok else "AGAINST",
                 "tool_text_sha256": hashlib.sha256(text.encode()).hexdigest()})
res = {"scorer": "score_retrieval.py with " + os.path.basename(binary), "binary_sha256": hashlib.sha256(open(binary, "rb").read()).hexdigest(),
       "answers_sha256": hashlib.sha256(raw).hexdigest(), "items": len(rows), "for": n_for, "against": n_against,
       "invented": n_inv, "runs_per_item": 1, "rows": rows}
json.dump(res, open(out, "x"), indent=1, sort_keys=True)
print(n_for, "FOR,", n_against, "AGAINST,", n_inv, "invented, of", len(rows))
