"""Make instrumented / variant / planted COPIES of cegar.py (given file untouched). Each replacement must match exactly once."""
src = open("cegar.py").read()
def rep(s, old, new):
    assert s.count(old) == 1, (old, s.count(old)); return s.replace(old, new)
cutline = '        s.add(z3.Or([flag[a] if a in flag else kap(a) == 0 for a in els]))'
defline = 'def run(t, mode, b, max_rounds, cap=2000000, log=None):'
helper = ('CUTLOG = []\n'
          'def _rank(vs):\n    piv = {}\n    for v in vs:\n        while v:\n            h = v.bit_length() - 1\n'
          '            if h in piv: v ^= piv[h]\n            else: piv[h] = v; break\n    return len(piv)\n')
instr = rep(src, cutline, '        CUTLOG.append({"t": t, "mode": mode, "b": b, "basis_len": len(basis), "rank": _rank(basis), "els": len(els), "distinct_els": len(set(els)), "zero_in_els": 0 in els, "els_not_enclosed": sum(1 for a in els if a not in flag)})\n' + cutline)
instr = rep(instr, defline, helper + defline)
instr += '    with open(out + ".cutlog.json", "x") as fh: json.dump(CUTLOG, fh)\n'
open("cegar_instr.py", "x").write(instr)
open("cegar_nostart.py", "x").write(rep(instr, '    for X in start: add_cut([1 << pidx[p] for p in X])', '    start = []   # VARIANT: no starting cuts, so every cut comes from subspace_bound.find'))
open("cegar_plant_dim.py", "x").write(rep(src, 'start = [X for X in shattered(plaq, b + 1) if len(X) == b + 1]', 'start = [X for X in shattered(plaq, b) if len(X) == b]   # PLANTED FAULT: starting cut subspaces of dimension b, not b+1'))
open("cegar_plant_find.py", "x").write(rep(src, 'q = find(t, mode, pat, b + 1, cap)', 'q = find(t, mode, pat, b, cap)   # PLANTED FAULT: certificate (cut) of dimension b, not b+1'))
open("cegar_plant_coef.py", "x").write(rep(src, 'keys = W["keys"]\n', 'keys = W["keys"]; _k = max(range(len(keys)), key=lambda i: len(keys[i])); _e = sorted(keys[_k])[0]; keys[_k] = dict(keys[_k]); keys[_k][_e] = -keys[_k][_e]   # PLANTED FAULT: sign of one coefficient of the longest key flipped\n'))
