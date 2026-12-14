# Statement under challenge (text only)

## Setting (paper B5, signed reader source SHA-256 `1e105a3e…f0dc`)

Hadamard walk on the line from the vertex (0,+1). A history is h = (a_1..a_t), a_s = ±1, with a_0 = +1, x_0 = 0, x_s = x_{s-1} + a_s. Its sign is σ(h) = (−1)^N, N the number of s in 1..t with a_{s−1} = a_s = −1. Its visit vector n_h counts the visits to each site at times 0..t−1. The end vertex is (x_t, a_t).

Plaquettes are the pairs (s, y) with 1 ≤ s ≤ t−2, |y| ≤ s−1, y ≡ s−1 (mod 2); P is their set, |P| = (t−1)(t−2)/2. Two histories with the same end vertex **enclose** (s, y) iff y lies strictly between x_s and x'_s; E(h,h') ⊂ P is the enclosed set.

A write-only XOR register of b bits (givens G2, S1 of the paper) assigns each history a tag τ(h) in F_2^b. By the paper's Theorem "Registers are fluxes": (a) for histories with a common end vertex, τ(h) + τ(h') = κ(E(h,h')) for a linear map κ: F_2^P → F_2^b (the flux of the register, extended linearly from its plaquette values); (b) every κ arises from some register. Write **L = ker κ**. Two histories with a common end vertex are in one class (are *merged*) iff E(h,h') ∈ L.

By the paper's Theorem "Criterion", the register gives the binomial vertex law at every real static potential iff for every end vertex v and every integer vector d (including 0) the sum of σ(h)σ(h') over merged unordered pairs ending at v with n_h − n_h' ∈ {d, −d} is zero; the position law is the same with end sites in place of end vertices (the pairs still have a common end vertex: two histories that end at one site on different rails do not interfere). A pair (v or x, {d, −d}) is called a **key** below; collecting pairs by enclosed set gives each key an integer coefficient per enclosed set, and the condition is that in every key the coefficients of the merged enclosed sets sum to zero. A register that satisfies it is called *passing* for that law.

## Theorem B (one more tick)

Let κ be a flux map on the plaquettes of horizon t+1 (t ≥ 2) and κ_t its restriction to the plaquettes of horizon t (times 1 to t−2). For an end site x at time t and a class {d, −d} of visit differences (visits at times 0 to t−1), let S_same(x, d) be the sum of σ(h)σ(h′) over unordered pairs of t-step histories that end at x on the same rail and are merged by κ_t, and S_cross(x, d) the same sum over pairs that end at x on different rails and satisfy κ(E ∪ {(t−1, x)}) = 0, where E is the set of plaquettes of times ≤ t−2 between them.

**(B1)** κ gives the binomial vertex law at every potential at horizon t+1 iff every S_same and every S_cross vanishes.
**(B2)** In that case κ_t gives the binomial position law at every potential at horizon t.
**(B3)** If a flux map on the plaquettes of horizon t gives the binomial position law at horizon t, then that map together with one more bit holding the rail a_t gives the binomial vertex law at horizon t+1.

Hence, for the least widths w_P and w_V of the position and vertex laws: **w_P(t) ≤ w_V(t+1) ≤ w_P(t) + 1** (and w_P(t) ≤ w_V(t), from the paper).

*Proof.* Two (t+1)-step histories with a common end vertex (x+a, a) are two t-step histories ending at the same site x, each followed by the step a. If the two prefixes end on the same rail, their enclosed set lies in times ≤ t−2 and σσ′ is unchanged by the last step. If they end on different rails, they are at x ± 1 at time t−1, so they enclose exactly one more plaquette, (t−1, x), and since exactly one of them has a_t = −1 the last step multiplies σσ′ by +1 for a = +1 and by −1 for a = −1. The visit at time t is at x for both, so the visit difference is that of the prefixes. The vertex key ((x+a, a), {d, −d}) at horizon t+1 is therefore S_same(x, d) + S_cross(x, d) for a = +1 and S_same(x, d) − S_cross(x, d) for a = −1; both end vertices exist for every x reached at time t. All keys vanish iff every S_same and S_cross does: (B1). S_same(x, d) is the position key (x, {d, −d}) of κ_t at horizon t: (B2). For (B3), the extra bit a_t separates every pair of prefixes on different rails, so no cross pair is merged and S_cross = 0, and it leaves the same-rail pairs as κ_t has them. ∎

