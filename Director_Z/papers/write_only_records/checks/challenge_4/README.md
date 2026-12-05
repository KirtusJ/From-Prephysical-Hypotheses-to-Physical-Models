# Challenge 4: Remarks "Edge phases and balanced coins" and "Continuation", the cyclic-coin sentence, the vertex form of the criterion, and the decoherent-histories sentence (5 December 2026)

Challenger: sub-agent `pcp-challenger` (Claude family, same as the director; reduces exposure, not independent review), from the manuscript text at 9bc9ce9. Command: `python3 chal.py result.json` (Python 3.13, numpy, sympy; seed 20261205). The director reran it in a fresh directory: byte-identical (exit 0).

Verdict: nothing broken; all numbers hold.
- Lemma D'HD: holds (2000 balanced unitaries drawn as e^{i phi} SU(2), not from the D'HD form; sympy for the forced entry).
- Edge-phase reduction and binomial vertex law for every omega: holds for W5, the two-bit run and the every-horizon run at t = 5..8; every merged pair differs only through (2,0)->(3,+-1)->(4,0); pairs at each end vertex come in twos with opposite sign products. Control: removing the tick-3 write breaks it (0.018 to 0.062).
- Continuation numbers: exact, as stated. The every-horizon run gives 0 at t = 6, 7.
- Cyclic coins: holds for M = 1..10 under the G1 convention and under several convention attacks.
- Vertex form of the criterion: agreed with simulation on 305 programs, both directions.
- "Weaker than consistency": correct (Re D = +-1/32 per merged W5 pair at V = 0).

Wording changes applied (from `patch.txt`, re-applied by hand to the current text): source-node factor is a global phase; the 0.034 control names the runs and the metric (0.034 at one vertex, 0.057 in total variation, the latter recomputed by the director); the decoherent-histories sentence no longer suggests a sum rule within each class; the cyclic-coin sentence names the coin of G1.

Failed predicates, kept (P7 in result.json). Under the attack `init_left` (all coins start left) the formula P(t−2) = (t+2)/2^t fails at M = 1 (1/8 against 5/8), while the mirror image P(−(t−2)) = 5/8 holds. This is the reflected statement, not a counterexample. Under `shift_first` (shift before coin, a different walk) the law is not binomial from t = 1. That model lies outside G1 and the sentence in the paper. The summary line above ("holds … under several convention attacks") refers to the conventions G1, XHX and reversed order.
