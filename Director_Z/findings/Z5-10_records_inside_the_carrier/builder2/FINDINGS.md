# Builder 2 on Z5-10 Part 2 (written 5 Dec 2026 container date). Same model family as the author: not independent review.

Notation. Write-only word, t ticks (M_V, H, S), start (0,+1), a_0 = +1. History h = (a_1..a_t), x_s = x_{s-1}+a_s.
sigma(h) = (-1)^{#{s : a_s = a_{s-1} = -1}}.  n_h(x) = #{s in 0..t-1 : x_s = x}.  amp(h) = 2^{-t/2} sigma(h) exp(-i sum_x n_h(x) V(x)).
Classes = sets of histories with the same end vertex and the same tag.  A "merged pair" = unordered pair of distinct
histories in one class.  For a merged pair, d = n_h - n_h' (an integer vector on sites, taken up to overall sign).

## CONTROL (answered first)
tick = M_V, H, S; V = pi x/4; start (0,+1): weight of site 0 after 8 ticks = 226/256.  COMPUTED exactly, two ways
(history sum and operator simulation in Z[zeta_8]); full row x=-8..8 (even): 1,6,6,2,226,6,6,2,1 over 256.

## Theorem 7 (exact criterion for "count for every V").  PROVED
For a write-only word and an end site x, define for each class [d] = {d,-d}:
  C_x([d]) = sum of sigma(h)sigma(h') over merged pairs {h,h'} ending at site x with n_h - n_h' in {d,-d}.
Then: position weights equal the count for every real potential V  <=>  C_x([d]) = 0 for every x and every [d]
(including d = 0).  The same holds for walker-vertex weights with "ending at vertex (x,a)".
Proof. By Theorem 4, weight(x) = sum over classes at x of |sum amp|^2 = 2^{-t} #{h -> x} + 2^{-t} sum over merged
pairs at x of 2 sigma sigma' cos((n_h - n_h').V), where u.V = sum_y u(y)V(y).  The first term is the count.  Only the
finitely many values V(y), |y| < t, enter and they are arbitrary reals.  The functions 1 and cos(d.V), one for each
class {d,-d} of nonzero integer vectors, are linearly independent on R^m (cos(d.V) = (e^{id.V}+e^{-id.V})/2 and
distinct characters are linearly independent).  Collecting, weight(x) - count(x) = 2^{1-t} sum_[d] C_x([d]) cos(d.V),
which vanishes identically iff every C_x([d]) = 0.  QED
Remark (PROVED, same argument): position weights equal the square for every V  <=>  for every x and [d] the sum of
sigma sigma' over pairs with the same end VERTEX at site x, in DIFFERENT classes, with difference in [d], is 0.

## Theorem 8 (converse (i) is FALSE).  PROVED (hand proof below) and COMPUTED (word5.py, check_t5.py)
Word W5: t = 5, three bits; after tick 1: bit1 ^= [a=-1]; after tick 2: bit2 ^= [a=-1];
after tick 3: bit3 ^= [a=-1 and x != -1]; no other writes.  From (0,+1): for EVERY real V the position weights
(and the walker-vertex weights) are the count, yet the tag is not injective on the histories to (1,+) or to (-1,-):
28 classes for 32 histories.
Proof. Bits 1,2 record a_1,a_2.  After tick 3, (x_3 = -1 and a_3 = -1) <=> (x_2 = 0 and a_3 = -1); so bit 3 records
a_3 exactly when x_2 != 0 and is 0 when x_2 = 0.  The end vertex gives a_5 and a_3+a_4 (from x_5).  So two distinct
histories share class iff x_2 = 0 (a_1 = -a_2), same a_1,a_2,a_5, and (a_3,a_4) = (+,-) resp. (-,+).  Four merged
pairs.  For such a pair the visited sites x_0..x_4 are (0,a_1,0,1,0) and (0,a_1,0,-1,0): d = delta_1 - delta_{-1},
the same for all four pairs.  Sign products: at end vertex (1,+): a_1a_2 = (+,-): sigma(+,-,+,-,+) = +1,
sigma(+,-,-,+,+) = -1, product -1; a_1a_2 = (-,+): sigma(-,+,+,-,+) = +1, sigma(-,+,-,+,+) = +1, product +1.
At (-1,-): (+,-,+,-,-): -1, (+,-,-,+,-): -1, product +1; (-,+,+,-,-): -1, (-,+,-,+,-): +1, product -1.
So C = 0 at each of the two vertices, and no other merged pairs exist; Theorem 7 gives the count for all V.  QED
Mechanism: the relative phase of a merged pair depends only on the site where the swap happens; the relative sign
depends on the rail before the swap; two prefixes reaching the same site on opposite rails cancel.
Minimality: COMPUTED only inside a family (build2b Q1: all K spanned by <= 3 pair-differences): none for t <= 4,
exactly 1 at t = 5 (this one), 4 at t = 6.  Not a proof that t <= 4 has none.

## Converse (ii): CONJECTURED true; COMPUTED exhaustively for one bit, t <= 6
"Square (position weights) for every V => tag constant on the histories to each end vertex."
COMPUTED: all realizable 1-bit tags, t = 1..6 (4, 16, 128, 2048, 65536, 4194304 functions): the qualifying ones are
exactly the 2^(2t) functions of the end vertex; 0 violations.  Random 2- and 3-bit tags, t in {4,5,6}: 3000 samples,
10 qualify, 0 violations (weak: few qualify).  No proof found; NOT marked proved.  Note the asymmetry with (i): the
cancellation that refutes (i) needs two merged pairs at one vertex; I did not find the analogous cancellation for
separated pairs, and did not prove it impossible.

## Theorem 9 (which partitions are realizable).  PROVED; counts also COMPUTED t <= 8
Hypothesis as used: start is the single vertex (0,+1); writes of arbitrary predicates of (x,a) are allowed after
every tick s = 1..t (including the last).
(a) A function F: histories -> F_2 is the tag of a 1-bit write-only word iff F(h) = sum_s g_s(x_s,a_s) mod 2 for
    some g_1..g_t (this is the definition of the tag; a write of f after tick s into the bit adds f(x_s,a_s)).
(b) The number of such functions is exactly 2^{(t^2+t+2)/2}, against 2^{2^t} two-colourings
    (t=1..5: 4/4, 16/16, 128/256, 2048/65536, 65536/2^32).  Unordered two-class-or-trivial partitions: half of that.
(c) F is realizable iff for every time s in 1..t-1, every site y, all prefixes p,p' (length s) ending at SITE y
    (either rail) and all suffixes q,q' (length t-s):  F(pq)+F(p'q)+F(pq')+F(p'q') = 0.
(d) (any number of bits) A partition of the histories is the tag partition of some write-only word iff, with e_h in
    F_2^N the indicator of {(s,x_s,a_s)} and K = span{e_h+e_h' : h ~ h'}, no pair h !~ h' has e_h+e_h' in K.
Proof of (b). Vertices (s,x,a), s >= 1, reachable from (0,+1) correspond to the edges (s-1,x-a) -> (s,x) of the
graph G whose nodes are (s, site) (s+1 nodes at time s); there are 2s at time s, N = t(t+1) in all.  A history is a
path in G from the source (0,0) to a node at time t, and F = Phi(g) := (h -> sum of g over the edges of h), Phi linear
F_2^N -> F_2^{2^t}.  Kernel: for phi on the nodes with phi = 0 at the source and at all time-t nodes, (delta phi)(u->v)
= phi(u)+phi(v) telescopes to 0 on every path, so delta phi in ker Phi; delta is injective on such phi (phi(v) is the
sum of delta phi along any path from the source to v, and every node is reachable).  Conversely let g in ker Phi.
For a node v let phi(v) = sum of g along a path from the source to v.  It is well defined: two paths p,p' to v extend
by a common path q to time t (every node reaches time t), and g(p)+g(q) = 0 = g(p')+g(q).  phi(source) = 0, phi = 0
at time-t nodes (g in ker), and g(u->v) = phi(u)+phi(v).  So dim ker = #internal nodes = sum_{s=1}^{t-1}(s+1)
= (t-1)(t+2)/2 and rank = t(t+1) - (t-1)(t+2)/2 = (t^2+t+2)/2.  QED
Proof of (c). Necessity: F(pq) = g(p)+g(q) when p ends at node u=(s,y) and q starts there (the first edge of q is
determined by the node, not by the arriving rail), so the four terms cancel.  Sufficiency: choose for each node u a
reference prefix p_u and reference suffix q_u (empty at the source resp. at time t).  Put A_u(p) = F(p q_u)+F(p_u q_u).
For p = p'e with p' ending at u' and e = (u'->u), the condition at u' with prefixes p',p_{u'} and suffixes e q_u, q_{u'}
gives A_u(p'e) = A_{u'}(p') + g(e), g(e) := F(p_{u'} e q_u) + F(p_u q_u) (at the source the condition is void and the
identity is immediate since there is only the empty prefix).  A_source = 0, so A_u(p) = sum of g over p.  At time t,
F(p) = A_u(p) + F(p_u); add the node function F(p_u) to g on the last edges.  QED
Proof of (d). A b-bit tag is a linear map L: F_2^N -> F_2^b applied to e_h (each bit is a functional as in (a));
h,h' with the same tag have L(e_h+e_h') = 0.  (Different end vertices: put the indicator of each end vertex among the
bits, or note the README's classes already refine the end vertex; here "~" is assumed to refine the end vertex.)
If realizable, K is inside ker L and h !~ h' have L(e_h+e_h') != 0.  Conversely take L = the quotient map
F_2^N -> F_2^N / K in coordinates (N - dim K bits).  QED
COMPUTED (build2.py P3): F_2 rank = (t^2+t+2)/2 for t = 1..8; brute force over all g for t <= 3; the solution space of
the 4-point conditions has the same dimension for t <= 5.

## Item 3 (family T subset of {1..t-1}, rail written to a fresh bit after the ticks in T)
PROVED:
(P-a) If T contains all of {1..t-1} but at most one tick, the tag is injective per end vertex, hence the count for
      every V.  Proof: the end vertex gives a_t and sum of all rails; all rails but one are known; the last follows. QED
(P-b) T = {1..t-1} minus {j,k}, j < k, V(x) = theta x.  If cos(2 theta (k-j)) = 0 the position weights are the count.
      For theta = pi/4: whenever k - j is odd.  Proof: histories in one class agree outside {j,k} and in a_j+a_k, so a
      class has one history or the two with (a_j,a_k) = (+,-),(-,+).  For such a pair x_s - x'_s = 2 for j <= s <= k-1
      and 0 otherwise (all these s are <= t-1), so amp(h) conj(amp(h')) = 2^{-t} sigma sigma' e^{-2i theta (k-j)},
      whose real part is 0.  Every cross term vanishes.  QED  (The converse "only if" is NOT proved: sign products
      could cancel.)
COMPUTED (t = 8, all 128 subsets, exact; TV = integer/512, no sqrt2 part occurs in any entry):
 - TV to count is NOT monotone under adding a tick (predicate P4 FAILED, kept): 8 of 448 covering pairs increase at
   V = 0 (e.g. T={1,4}: 144/512 -> T={1,4,5}: 152/512; T={1,3,4}: 48/512 -> {1,2,3,4}: 72/512), 5 of 448 at
   V = pi x/4 (e.g. T={2}: 108/512 -> {2,7}: 112/512).
 - TV to square is not monotone either (P6 FAILED, kept): 8 resp. 7 violations.
 - "Adding an even tick changes nothing at V = pi x/4" is FALSE as a general statement (P5 FAILED, kept): weights
   unchanged in 16 of 64 cases for each even tick (and 13, 8, 8, 8 of 64 for ticks 1, 3, 5, 7).  What is true is
   (P-b): at V = pi x/4, TV to count = 0 exactly for the 20 sets: full set, the 7 sets missing one tick, and the 12
   sets missing two ticks of opposite parity; at V = 0 exactly for the 8 sets with |T| >= 6.
 - TV to square = 0 only for T = empty (both potentials).
 - Range of TV to count by |T| (min..max): V=0: 0: .5391; 1: .3203-.4688; 2: .1797-.3672; 3: .0938-.2969;
   4: .0781-.1719; 5: .0313-.0781; 6,7: 0.   V=pi x/4: 0: .6094; 1: .2109-.6094; 2: .1094-.3281; 3: .0469-.2031;
   4: .0313-.1172; 5: 0-.0781; 6,7: 0.  (At V = pi x/4 some single tick leaves TV at its T = empty value.)
 - Distinct position-weight vectors among the 128 subsets: 51 at V = 0, 43 at V = pi x/4.

## Failed predicates (kept)
P1, P1j (build2.py): converse (i) in the two-pair family: fail at t = 7 (2 cases).   Q1 (build2b.py): fails at t = 5
(1 case = W5) and t = 6 (4 cases).   P4, P6: monotonicity.   P5, P5o, P5z, P5zo: invariance under adding a tick.
Predicates that held: P0, P2, P2j, P2r, P3, Q2, R1 (2.8e-16), C1-C4, W1-W4.
