# Statement to strengthen (text only)

## Setting (paper B5, signed reader source SHA-256 `1e105a3e…f0dc`)

Hadamard walk on the line from the vertex (0,+1). A history is h = (a_1..a_t), a_s = ±1, with a_0 = +1, x_0 = 0, x_s = x_{s-1} + a_s. Its sign is σ(h) = (−1)^N, N the number of s in 1..t with a_{s−1} = a_s = −1. Its visit vector n_h counts the visits to each site at times 0..t−1. The end vertex is (x_t, a_t).

Plaquettes are the pairs (s, y) with 1 ≤ s ≤ t−2, |y| ≤ s−1, y ≡ s−1 (mod 2); P is their set, |P| = (t−1)(t−2)/2. Two histories with the same end vertex **enclose** (s, y) iff y lies strictly between x_s and x'_s; E(h,h') ⊂ P is the enclosed set.

A write-only XOR register of b bits (givens G2, S1 of the paper) assigns each history a tag τ(h) in F_2^b. By the paper's Theorem "Registers are fluxes": (a) for histories with a common end vertex, τ(h) + τ(h') = κ(E(h,h')) for a linear map κ: F_2^P → F_2^b (the flux of the register, extended linearly from its plaquette values); (b) every κ arises from some register. Write **L = ker κ**. Two histories with a common end vertex are in one class (are *merged*) iff E(h,h') ∈ L.

By the paper's Theorem "Criterion", the register gives the binomial vertex law at every real static potential iff for every end vertex v and every integer vector d (including 0) the sum of σ(h)σ(h') over merged unordered pairs ending at v with n_h − n_h' ∈ {d, −d} is zero; the position law is the same with end sites in place of end vertices. A pair (v or x, {d, −d}) is called a **key** below; collecting pairs by enclosed set gives each key an integer coefficient per enclosed set, and the condition is that in every key the coefficients of the merged enclosed sets sum to zero. A register that satisfies it is called *passing* for that law.

## Theorem A (shattered sets)

Call X ⊂ P **shattered** (at horizon t) if every nonempty subset of X is the enclosed set of some pair of histories with a common end vertex. Call two plaquettes (s, y), (s', y') with s < s' **compatible** if either s' = s+1 and |y' − y| = 1, or s' ≥ s+2 and |y' − y| ≤ s' − s − 2. Two plaquettes at the same time are not compatible.

**(i)** X is shattered iff its plaquettes are pairwise compatible.

**(ii)** A shattered set has at most t−2 plaquettes. For t ≥ 4 exactly two have t−2: the staircase Z = {(s, [s even]) : 1 ≤ s ≤ t−2} and its mirror image. For t ≥ 5 the set Z⁺ = {(s, 1 + [s odd]) : 2 ≤ s ≤ t−2} is shattered, with t−3 plaquettes.

**(iii)** For every register of width b with kernel L and every shattered X: b ≥ |X| − dim(L ∩ F_2^X), and every nonzero element of L ∩ F_2^X is the enclosed set of a pair that the register merges.

*Proof.* Write g_s = |x_s − x'_s|/2 for a pair with a common end vertex; it is an integer, the pair encloses exactly g_s plaquettes at time s, g_0 = 0, g_{t−1} = 0 (the end vertex fixes x_{t−1} = x_t − a_t), and |g_{s+1} − g_s| ≤ 1.

(i), only if. Let p, q ∈ X; then {p, q} = E(h,h') for some pair. If p and q were at the same time s (so s ≥ 2), then g_s = 2, so g_{s−1} ≥ 1 with 1 ≤ s−1, and a third plaquette would be enclosed. So the times differ, s < s', with g_s = g_{s'} = 1 and g_r = 0 at every other time; {x_s, x'_s} = {y−1, y+1} and {x_{s'}, x'_{s'}} = {y'−1, y'+1}. If s' = s+1, each path moves by one step: either y+1 → y'+1 and y−1 → y'−1, which gives |y' − y| = 1, or y+1 → y'−1 and y−1 → y'+1, which needs y' ∈ {y+1, y+3} and y' ∈ {y−1, y−3} at once and is impossible. If s' ≥ s+2, then g_{s+1} = 0, so the paths meet at time s+1 at a point within one step of both y−1 and y+1, which is y; likewise they are together at y' at time s'−1; the common path between these two points has s' − s − 2 steps, so |y' − y| ≤ s' − s − 2.

(i), if. Let X be pairwise compatible and S = {(s_1,y_1), …, (s_k,y_k)} ⊂ X, s_1 < … < s_k (the times are distinct). Build two paths: at each time s_i the upper one is at y_i + 1 and the lower one at y_i − 1; at all other times they coincide. Before s_1: a common path from 0 to y_1 at time s_1 − 1 exists because |y_1| ≤ s_1 − 1 and y_1 ≡ s_1 − 1. Between s_i and s_{i+1}: if s_{i+1} = s_i + 1, both paths take the step y_{i+1} − y_i = ±1; otherwise they meet at y_i at time s_i + 1, follow a common path to y_{i+1} at time s_{i+1} − 1 (possible because |y_{i+1} − y_i| ≤ s_{i+1} − s_i − 2, and the parities agree because y ≡ s − 1 for plaquettes), and split. After s_k they meet at y_k at time s_k + 1 ≤ t − 1 and take the same steps to time t, at least one, so the end vertex is common. The enclosed set is S.

(ii). Compatible plaquettes are at distinct times, and there are t−2 times. If |X| = t−2, every time 1..t−2 occurs; consecutive times give y_{s+1} = y_s ± 1, times two apart give y_{s+2} = y_s, and y_1 = 0, so X is Z or its mirror image. In Z and in Z⁺ the values y alternate between two adjacent integers, so |y' − y| is 1 when s' − s is odd and 0 when it is even; both are pairwise compatible, and their members are plaquettes ((s,1) for even s ≥ 2 and (s,2) for odd s ≥ 3 satisfy |y| ≤ s−1, y ≡ s−1).

(iii). The restriction of κ to F_2^X has kernel L ∩ F_2^X, so b ≥ rank κ ≥ |X| − dim(L ∩ F_2^X). A nonzero element of F_2^X is a nonempty subset of X, hence an enclosed set E(h,h'), and it lies in L iff that pair is merged. ∎

**Corollary 1 (full separation).** For t ≥ 2, a register that puts no two histories with the same end vertex in one class has width at least t−2, and t−2 is attained by writing the rail [a = −1] into a fresh bit after each of the ticks 1..t−2. (Lower bound: L ∩ F_2^Z = 0. Upper bound: the end vertex gives x_t and a_t, the bits give a_1..a_{t−2}, and a_{t−1} = x_t − a_t − Σ_{s ≤ t−2} a_s.) The paper's Proposition "Full rail record" uses t−1 rail bits; at t = 5 the paper reports least width 3 for full separation, which is t−2.

**Corollary 2 (what a narrow register must merge).** A register of width b < t−2 merges at least 2^{t−2−b} − 1 distinct nonempty subsets of Z, and one of width b < t−3 merges at least 2^{t−3−b} − 1 distinct nonempty subsets of Z⁺.

**Corollary 3 (conditional).** If at horizon t no passing register (for a given law) merges a pair whose enclosed set is a nonempty subset of Z⁺, then every passing register has width at least t−3; with the paper's Proposition "every later horizon" (a passing register of t−3 bits for t ≥ 5), the least width is t−3 for that law at that t.

