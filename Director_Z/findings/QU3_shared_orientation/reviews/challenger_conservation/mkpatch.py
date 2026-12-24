s=open('/tmp/rv1/NOTE.md').read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r("so it can be used when the step is not known.\n","so it can be used when the step is not known. The condition is sufficient for this, not necessary: a map of states can commute with `ρ → UρUᵀ` although its operators do not commute with `U ⊗ 1`. Such maps are not covered below.\n")
r("(d) If the ancilla has a step `U_F` and","(d) If the ancilla is finite-dimensional with a step `U_F` and")
r("only together with an ancilla that supplies a phase `2jc`.","only together with an ancilla that has levels differing by the phase `2c`; the ancilla may start at rest. As a map of states the reflection becomes covariant when the part first waits a random number of quarter turns: with a reading of `K` this aligns two parts with certainty, and Proposition 1 does not apply to it.")
r("For all `2 ≤ m ≤ n` one covariant process attains `B(n, m)` for every `m`,","For product preparations and an ancilla prepared in a known state `f_0`, one covariant process attains `B(n, m)` for every `2 ≤ m ≤ n` at once,")
r("From `n` independent parts the probability that all agree is `2^{1−n}` whatever is done,","From `n` independent parts the probability that all agree, averaged over recorded outcomes, is `2^{1−n}` for every process whose operators commute with the free step,")
r("a source of phase `2jc`, or the removal","an ancilla with levels differing by `2jc`, a process covariant only as a map of states (such as a reflection after random waiting), or the removal")
open('/tmp/rv1/work/b/NOTE.md','w').write(s)
