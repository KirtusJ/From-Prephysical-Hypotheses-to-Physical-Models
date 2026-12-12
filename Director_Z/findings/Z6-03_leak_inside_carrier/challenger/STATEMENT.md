# Statement for the challenger (text only)

## Definitions

A *gain digraph* here is a directed graph, possibly infinite, with every vertex of out-degree two, no parallel arcs, and a sign +1 or −1 (the *gain*) on every arc. Its *step matrix* A has a column for every vertex v, with the gain of the arc v → w in row w and zeros elsewhere. The digraph is *norm-preserving of degree two* when any two distinct columns are orthogonal (every column has squared norm 2 automatically).

A *history* of length t from a start vertex s is a walk of t arcs from s; its *gain* is the product of the gains of its arcs. For a set S of histories of length t, v_S(y) is the sum of the gains of the histories of S that end at y. Two rules: the *square*, μ(S) = Σ_y v_S(y)² / 2^t, and the *count*, ν(S) = |S| / 2^t.

**The carrier D(m)**, m ∈ {"−−", "++"}. Line vertices (x, a), x ≥ 1 an integer, a ∈ {+1, −1}. Tree vertices T(w), w a finite word over {0, 1}; T(empty word) is the *root*. Arcs from (x, a): one to (x+1, +1), and one to L(x), where L(x) = (x−1, −1) for x ≥ 2 and L(1) = the root. Arcs from T(w): to T(w0) and T(w1). Gains are +1 except: for m = "−−", the arc (x, −1) → L(x) has gain −1; for m = "++", the arc (x, +1) → (x+1, +1) has gain −1.

**The measured walk** (after Bach, Coppersmith, Goldschen, Joynt and Watrous, arXiv quant-ph/0207008). On the full line (all integers x, same arcs with L(x) = (x−1, −1) everywhere, same gains), start at (1, a). At each tick apply the step with the factor 1/√2, then ask "is the particle at site 0?". If yes (probability = squared norm of the part at site 0) stop; otherwise remove that part and continue without renormalizing. P_stop(s) is the probability of stopping at tick s.

## Statements

**Proposition 1.** D(m) is norm-preserving of degree two, for both m.

**Proposition 2 (one read at the end equals a measurement at every tick).** Let S_t be all histories of length t in D(m) from (1, a). For 0 ≤ k ≤ t−1, the square weight of the tree vertices of depth k (word length k), that is Σ over those y of v_{S_t}(y)² / 2^t, equals P_stop(t − k). The square weight left on line vertices equals 1 − Σ_{s ≤ t} P_stop(s).

**Proposition 3 (what the tree keeps and what it does not).** A tree vertex of depth k ≥ 1 at time t receives exactly as many histories as the root received at tick t − k: nothing merges below the root. At the root, histories of opposite gain do arrive at the same tick (first at tick 5), so the tree keeps the tick of arrival and the path below the root, and does not keep the path on the line.

**Proposition 4 (the two rules differ in the record).** Let a_T be the square weight on the tree at time T and c_T the count weight on the tree at time T. Then c_T = 1 − C(T, ⌊T/2⌋)/2^T, which tends to 1, while a_T increases to 2/π ≈ 0.6366 (the value 2/π is the absorption probability stated in the source above for the Hadamard walk started one site from the wall; here it is compared numerically: 2/π − a_T = 3.12e-5, 7.88e-6, 1.98e-6, 4.96e-7 at T = 100, 200, 400, 800, for both m and both starts).

**Proposition 5 (finite carriers cannot do this).** In a finite gain digraph (out-degree two everywhere) there is no nonempty set W of vertices, closed under taking successors, in which every vertex other than a single entry vertex has exactly one incoming arc from W and none from outside W.

## What is asked

Try to break each proposition with your own program, written from this text alone. Keep failed predicates. Say which reading of any ambiguous phrase you attacked. Before anything else answer the control: in D("−−"), from (1, +1), how many histories of length 3 end on tree vertices, and what is the square weight on the tree at time 3? (Known to the author; report your value.)
