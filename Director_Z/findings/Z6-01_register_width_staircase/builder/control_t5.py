"""CONTROL. Predicate fixed before run: report (#unordered pairs of distinct histories with a
common end vertex, #distinct enclosed sets E(h,h')) at t=5, Setting conventions. No seed needed
(exhaustive). Result file opened 'x'."""
import z601b, sys
t = int(sys.argv[1]) if len(sys.argv) > 1 else 5
P, idx, pairs = z601b.setting(t)
Es = {p[0] for p in pairs}
line = f"t={t} |P|={len(P)} pairs={len(pairs)} distinct_enclosed_sets={len(Es)} empty_E_present={0 in Es}"
print(line)
open(f"control_t{t}.out", "x").write(line + "\n")
