"""Run a fixed list of command lines (each to new file names), log command, exit code, seconds and the last stdout line."""
import subprocess, json, time, os, sys
L = []
for (t, m, b) in [(5,"vertex",1),(5,"vertex",2),(5,"position",1),(5,"position",2),(6,"vertex",2),(6,"vertex",3),(6,"position",2),(6,"position",3),(7,"vertex",3),(7,"vertex",4),(7,"position",3),(8,"position",4)]:
    L.append(["python3","cegar_instr.py",str(t),m,str(b),"50","instr_t%d_%s_b%d.json" % (t,m,b)])
for (t, m, b) in [(5,"vertex",1),(5,"position",1),(6,"vertex",2),(6,"position",2),(7,"vertex",3)]:
    L.append(["python3","cegar_nostart.py",str(t),m,str(b),"200","nostart_t%d_%s_b%d.json" % (t,m,b)])
for prog, cases in [("cegar_plant_dim.py", [(6,"vertex",2),(6,"vertex",3)]), ("cegar_plant_find.py", [(6,"vertex",2),(6,"vertex",3)]), ("cegar_plant_coef.py", [(6,"vertex",2),(6,"vertex",3)])]:
    for (t, m, b) in cases: L.append(["python3",prog,str(t),m,str(b),"50","%s_t%d_%s_b%d.json" % (prog[6:-3],t,m,b)])
with open("runs_log.jsonl", "x") as log:
    for cmd in L:
        t0 = time.time()
        try:
            p = subprocess.run(cmd, capture_output=True, text=True, timeout=75); code = p.returncode; so = p.stdout; se = p.stderr[-300:]
        except subprocess.TimeoutExpired as e:
            code = "TIMEOUT 75 s"; so = (e.stdout or b"").decode() if isinstance(e.stdout, bytes) else (e.stdout or ""); se = ""
        open(cmd[-1] + ".stdout", "x").write(so)
        last = so.strip().splitlines()[-1] if so.strip() else ""
        try: lastj = json.loads(last); summ = {k: lastj.get(k) for k in ("C0","C1","ending","rounds","starting cuts","conclusion")}; summ["C0"] = summ["C0"] and (summ["C0"]["result"], summ["C0"]["value"])
        except Exception: summ = last[-200:]
        cl = None
        if os.path.exists(cmd[-1] + ".cutlog.json"):
            c = json.load(open(cmd[-1] + ".cutlog.json")); mine = [x for x in c if (x["t"], x["mode"], x["b"]) == (int(cmd[2]), cmd[3], int(cmd[4]))]
            cl = {"cuts logged (all three runs of the call)": len(c), "with rank == basis_len == b+1 and no zero element": sum(1 for x in c if x["rank"] == x["basis_len"] == x["b"] + 1 and not x["zero_in_els"] and x["els"] == x["distinct_els"] == 2 ** (x["b"] + 1) - 1),
                  "cuts containing an element that is not an enclosed set": sum(1 for x in c if x["els_not_enclosed"])}
        rec = {"cmd": " ".join(cmd), "exit": code, "seconds": round(time.time() - t0, 1), "summary": summ, "cutlog": cl, "stderr tail": se}
        log.write(json.dumps(rec) + "\n"); log.flush(); print(json.dumps(rec), flush=True)
