REPORT, challenger 3 on Z5 "Gram Records" (separated, same model family; not independent)

CONTROL: YES. 2 non-zeros per row and column; entries 1, w (order 6), -w (order 3); A*A = 2I. Checked by hand, then exactly in sympy (P0).

NO KILL FOUND.

Objections:
1. ANSWERS "F8 restricts the exponent given S3" and MAP "F8 (exponent restrictions, given S3)". WOUND. These are stale. FORM F8 now says "given addition before weighing ... S3 with its exponent left open", and W4 calls the "given S3" reading empty. Two files still use the reading that was withdrawn.
2. S4 "carries no definite value beyond its vector r(h)". WOUND. S3 now says r(h) is a vertex, so on a per-history reading each unread record does carry a definite vertex value. Its second sentence only says that something is not assumed, so it cannot fail. FORM says that "every stipulation ... can be broken on its own", but S4 cannot be. In use it only gives permission: a hidden ±1 assignment would give Σ_{i<j} s_i s_j = ((Σs)²−n)/2 ≥ −1 for n = 3, while F6 reaches −3/2. This is an argument and was not computed.
3. ANSWERS "When every history at an end vertex leaves its own orthogonal record ... the count". FOLLOWS HELD at walker vertices. WOUND in wording: at a joint end vertex all histories share r (D4). P6 builds a class instance with the joint step degree 2, register Z_17, r→2r+x, t = 4. It has distinct records, and the walker weights are 1/2 and 1/2, equal to the path counts 8/16 each.
4. ANSWERS arrow of time: the row is marked SILENT, but it states the consequence "records do not accumulate forever" from F7. WOUND: the content of the row conflicts with its mark.
5. "W" means the walker factor in D3 (V = W × R) and the controlled step in S2. WOUND (notation).
HELD: S2 closure, both orders (P1). F2 "no degree-2 step on an odd vertex set" (P2; the argument also holds for every N). F7's example: 2cosφ = −1−√2/2, minimal polynomial 2x²+4x+1, not monic (P3). F9(a) numbers (P4). F3: 150 instances, 105 qualifying, no window of 13 ticks with zero difference (P5). My proof of F3: f(−s) = Σ|u_x|²|u_y|²(G_xy−1) has negative real part when something changes, and an exponential polynomial with N(N−1)+1 frequencies cannot vanish on that many consecutive ticks. F1, both directions (argument). F6 holds only under my assumed K_ij = 2Re(a_i*a_j)/(|a_i|²+|a_j|²), which the text does not define (Schur product with a Cauchy-type PSD matrix). The ANSWERS tally (23/2/6/15/3) and the MAP tally (8/6) are confirmed (P7, P8).

Predicates (directory /tmp/claude-0/s/848288062034/scratchpad/chal_z5_whole_3/):
- Run 1: `timeout 170 python3 -I .../chal.py`, exit 124. P0 PASS, P1 PASS (64 walks, 655,360 products). P2 was cut off by the timeout before it wrote a result. Kept in results_run1.txt.
- Run 2: `timeout 115 python3 -I .../chal2.py` (P2 with row phases fixed), exit 124. P0 PASS, then cut off during P1. Kept in results_run2.txt.
- Run 3: `timeout 115 python3 -I .../chal3.py` (P1 skipped), exit 0. P0, P2 to P8 PASS. P1 shows None and was not rerun. Output in results_run3.txt.
No predicate failed. The two timeouts are my sizing errors, not failures of the text.

Not checked: F4, F5 and F8's imports; the programs E2 to E8; Renou et al.'s Proposition 1 and the extension to shared randomness (I only noted that T is linear); D8′; the definition of K in F6.
