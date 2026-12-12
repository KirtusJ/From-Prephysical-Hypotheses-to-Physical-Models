# Third Gemini Neon review, as relayed by the principal (11 December 2026)

The principal relayed it with the words "Review from neon came in to check against:". The text is kept as received, in summary of its claims:

1. **T = 9 vertex, zero-SAT.** Pure-integer sign peeling plus "F₂ subspace-closure probing" forbids 1,921 of 2,176 masks. Both six-dimensional shifted staircases, [−2,−1] = (2,−1)…(7,−2) and [+1,+2] = (2,1)…(7,2), have 63 of 63 non-zero vectors forbidden. This gives w_V(9) ≥ 6 in 0.07 s, "replacing Z6's 369-second SAT proof".
2. **T = 10.** 4,719 of 7,540 masks are certified forbidden ("0.35 s pure integer / 49.3 s with Farkas"). Every shifted staircase breaks: [−2,−1] keeps 36 surviving masks, [+1,+2] 41, and [−3,−2] and [+2,+3] 2 each. The largest forbidden linear subspace found has dimension 5. The review says this proves that the w_P(10) = w_V(10) = 7 lower bound is "genuinely global across multiple staircases rather than carried by a single linear obstruction subspace".
3. **One-more-tick restriction, by unitarity of the last tick.** P_{T+1}(x+1,+) + P_{T+1}(x−1,−) = P_T(x), classically likewise. A register for the vertex law at T+1 therefore gives the position law at T on its first (T−1)(T−2)/2 plaquettes. The review checked this on its seven-bit T = 10 table against the T = 9 position law (max deviation 5.551e−17).
4. **T = 11.**
   - Fixing the first 36 plaquettes to the seven-bit T = 10 table, an extension is infeasible at B = 7 (0.95 s) and feasible at B = 8 (0.83 s). The resulting eight-bit register was simulated on 3 random potentials (2.776e−17). Hence w_P(11) ≤ w_V(11) ≤ 8.
   - Appending the 5,144 T = 10 position equations forbids 11,499 of 26,450 masks, with a six-dimensional forbidden subspace S₆, which the review lists.
   - Unconstrained B = 7: CP-SAT UNKNOWN at 120 s, so w_V(11) ∈ {7, 8} is open.
5. **Suggested next moves:** Farkas plus pairwise cuts at T = 11, B = 7, or a recursive layer rule for w_V(t) ≤ t − 3.
