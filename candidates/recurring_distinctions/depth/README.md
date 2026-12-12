# What does a recurring distinction identify?

**R8 · stipulated total ontology candidate v0.1** · Mathematical stress test · 12 December 2026

[Original specification](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/tree/a4b8b277f496495ee824dc36b1333c4325644442/candidates/recurring_distinctions) · [Review basis](Basis.md) · [Checks and disposition](Review.md) · [Lean](Depth.lean)

**An address can identify a phase without explaining what comparison does to it.** At depth four the original yes-or-no mark recovers all 16 phases in two inequivalent systems. In one system the mate of 0000 reads 0101. In the other it reads 0110. Neither has the simple last-bit change of the eight-phase model.

There is a sharper distinction across depths. With the original mark, a complete binary address **and** a mate that flips only its newest bit can coexist exactly at depth three. With a richer observation, the sets of reachable phases, every admissible depth permits exact reconstruction. The extra information required by that observation matters for any physical interpretation.

## 1. What was varied

Let $S$ run around a directed cycle of $N=2^d$ phases. Let $J$ pair them without fixed points. From $x$ a comparison takes one of the two steps to $Sx$ or $JSx$. Write $R_k(x)$ for the endpoints after exactly $k$ steps, with $R_0(x)=\{x\}$. From each start require every phase to occur exactly once among the $2^d$ paths of length $d$.

Write $H(x)=R_{d-1}(x)$. The original mark is

$$D(x)=\mathbf 1\{H(Sx)=H(SJx)\}.$$

Read $d$ consecutive marks in succession order. Shifting the position of the whole window preserves its number of distinct addresses. Whether the last bit alone changes under $J$ can depend on the shift. We allow **every fixed cyclic offset** for that test. Equivalence preserves the direction and the two named operations, so only rotations are factored out.

The [frozen construction](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/a4b8b277f496495ee824dc36b1333c4325644442/candidates/recurring_distinctions/README.md) repeats depth three at every level. Increasing the number of levels and increasing $d$ are different operations.

| Depth | Pairings | Pass | Classes | Classes from binary feedback | Distinct addresses per class, all pairings that pass | Classes with full addresses | Also newest-bit flip |
|---:|---:|---:|---:|---:|---|---:|---:|
| 2 | 3 | 2 | 1 | 1 | 1 | 0 | 0 |
| 3 | 105 | 8 | 1 | 1 | 8 | 1 | 1 |
| 4 | 2,027,025 | 640 | 40 | 8 | 1, 5, 6, 7, 8, 9, 10, 11, 16 | 2 | 0 |

Gemini Neon's calculation correctly gives **7–10** addresses across the eight depth-four classes built by pairing binary words that differ only in their last bit. It misses 32 classes if used as a census of all admissible pairings. At depth two one class survives, with a two-step rotational symmetry. There is no 00 window to designate an origin.

### Two counterexamples that can be checked by hand

Number phases from 0 through 15 with successor $+1$ modulo 16. A list gives $J(0),\ldots,J(15)$. Each mark string begins at phase 0.

~~~text
A    1 0  5 11 15 2  9 14 10  6 8 3 13 12 7 4
D    0011010010111100

B    1 0 10  5  7 3 14  4 11 15 2 8 13 12 6 9
D    0010100110111100
~~~

Both strings have their forward 0000 window at phase 14. Its mates are 7 and 6 respectively. Rotating either pairing cannot produce the other. For instance A has a forward chord of length 7 and B has none. Their mark strings are themselves binary de Bruijn cycles. The distinction is **which phases are paired**. The same word sequence with the canonical last-bit pairing would be a different comparison system.

## 2. Why the census changes

Collapse each pair to a vertex. Its two members supply two outgoing edges to the pairs of their successors. Coincident targets would cause a collision on the next comparison. The two incoming edges follow from bijectivity of $S$. The first comparison selects both members of one pair. The remaining $d-1$ steps must cover every pair exactly once before the final member choice. Thus the directed adjacency matrix satisfies $A^{d-1}=\mathbf 1\mathbf 1^\top$ in ordinary integer arithmetic.

Conversely an Euler circuit of such a two-in, two-out graph gives the phases in order. Pair the two departures from each vertex. This reverses the collapse and yields a valid comparison system. The graph fixes which transitions are available. Its circuit fixes which transition follows which along the actual succession.

The distinction is familiar in the graph literature. [J. Gimbert, p. 87](https://ajc.maths.uq.edu.au/pdf/20/ajc-v20-p77.pdf#page=11) records three degree-two graphs with one walk of exactly length three per ordered pair. That is the **[3,3]** observation there. His adjacent uniqueness result concerns a different **[2,3]** condition. Our [graph enumeration](graphs.py) recovered the three types and lifted the circuits without assuming their count.

| Canonical vertex trace of one circuit | Pairing classes | Classes with 16 addresses |
|---|---:|---:|
| 0012314526637547 | 16 | 0 |
| 0012314526675473 | 16 | 2 |
| 0012314556727463 | 8 | 0 |

A trace lists the departure vertex at each successive phase. Matching equal digits reconstructs $J$. The two successes come from the same quotient graph. Even that graph by itself cannot decide whether the mark works.

## 3. Reconstructing the phase at any depth

The useful replacement is to keep the **row** $H(v)$, the whole set of phases reachable from $v$ in $d-1$ comparisons. Suppose the history starts at $a$ and follows $S$. Given the rows from $Sa$ through $S^r a$, keep each proposed endpoint $y$ satisfying

$$S^i y\in H(S^{i+1}a)\quad(0\le i<r).$$

**Reconstruction theorem.** For every $0\le r\le d$, the survivors are exactly

$$\bigcap_{i=0}^{r-1} S^{-i} H(S^{i+1}a)= R_{d-r}(S^r a).$$

The empty intersection is the entire phase set. Every additional row halves the survivor count. At $r=d$ the only answer is $S^d a$. The decoder needs the ordered rows and the successor on the common set. It does not need to be told $a$.

**Proof.** The base case is coverage. Suppose $r<d$ and a candidate has survived $r$ tests. It is reachable in $d-r$ steps from $S^r a$. The next step goes to $v=S^{r+1}a$ or $Jv$. Append $r$ ordinary successor steps to the remaining path. Then $S^r y$ lies in $H(v)$ or $H(Jv)$ according to that first choice. Those rows are complementary by unique coverage from $S^r a$. Test $r$ therefore keeps exactly the endpoints reachable through $v$. This proves the induction. Shorter paths from a fixed start cannot collide since they could then share a continuation to depth $d$. There are consequently $2^{d-r}$ survivors. ∎

For example, the first three rows at depth four leave two candidates. The fourth resolves the pair. The statement is invariant under arbitrary renaming, since membership and successor commute with transporting the whole structure. It gives an external mathematical decoder. Obtaining those rows, recognizing the same phases across observations and carrying out the comparisons would all require a physical implementation.

### When can each row be reduced to one binary symbol?

There are exactly two distinct rows **if and only if** the system admits a shift-register address with $J$ flipping only its newest bit.

* In such an address the comparisons shift the word and freely choose the new last bit. After $d-1$ steps just the original last bit remains, in the first position. Hence there are exactly two rows.
* Conversely the two rows are complements. Name them 0 and 1 in either order. The last $d$ row names ending at $x$ distinguish every phase by the theorem, hence exhaust the $2^d$ words. Succession shifts the window. Mates have opposite current row names. For $1\le i<d$, start at $S^{-i}x$, follow $i$ ordinary steps, optionally taking the mate on the last one, then follow $d-1-i$ ordinary steps. Both $S^{d-1-i}x$ and $S^{d-1-i}Jx$ belong to $H(S^{-i}x)$. The second endpoint also belongs to $H(S^{-i}Jx)$. Two complementary rows with a shared element coincide. Thus every older name is unchanged.

This is a different observable from $D$. At depth four all eight feedback classes recover a binary address with this rule despite the failure of $D$ in each. The two names are initially interchangeable. At depth three and above one can consistently orient them by choosing the smaller least cyclic rotation of the two complementary strings. That is an additional global convention. The parity argument below excludes a tie.

## 4. Why depth three is exceptional

**Claim.** Among positive depths, a bijective consecutive window of $D$ whose newest bit alone is flipped by $J$ exists exactly at $d=3$.

Suppose the address has both properties. Since windows shift and $S$ is bijective, the successor has the form

$$F(a,u,b)=(u,b,a\mathbin{\oplus}g(u,b)),$$

where $a,b$ are bits and $u$ has $d-2$ bits. The two choices of $a$ must give opposite outputs. The free choice of last bit at each comparison shows that $D$ compares precisely those newest bits of the successors of mates. Thus

$$D(a,u,b)=\mathbf 1\{g(u,0)=g(u,1)\}.$$

For $d\ge3$, cyclic rotation of the coordinates is even as a permutation of binary words. Every exchange of two coordinates swaps $2^{d-2}$ pairs. The final controlled bit flip swaps one pair for every 1 in the truth table of $g$. A single cycle of even length is odd, so the weight of $g$ is odd. Consequently the number of contexts $u$ with unequal outputs is odd. The number with equal outputs is also odd since there are $2^{d-2}$ contexts.

Each agreeing context contributes four marked phases. The number of ones in $D$ is therefore **4 modulo 8**. A complete binary address requires exactly $2^{d-1}$ ones, divisible by 8 for $d\ge4$. This excludes the conjunction for all those depths, regardless of window offset.

At $d=1$ the mark is constant zero. At $d=2$ there is just one middle context and the mark is constant. At $d=3$ the representative $J=(1,0,4,7,2,6,5,3)$ has cyclic marks 00101110. The window starting one position before the phase gives the full address and the required flip, as [checked in the original proof](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/a4b8b277f496495ee824dc36b1333c4325644442/candidates/recurring_distinctions/R8.lean). ∎

**Counting the restricted family.** For $d\ge3$, if bitwise complement preserved a cyclic word up to rotation it would commute with $F$. This forces $g(t)=g(\bar t)$ for every tail $t$, contradicting odd weight. The two row namings above therefore give exactly two distinct binary cycles per feedback class. Conversely each cycle pairs the words uniquely by changing the last bit. The [standard binary cycle count, Etzion and Lempel, §I](https://etzion.net.technion.ac.il/files/2016/02/P2.pdf#page=1) thus gives $2^{2^{d-1}-d-1}$ such classes. This is a lower bound on all classes. It already proves failure of uniqueness for every $d\ge4$.

## 5. Disposition

Keep **R8 · stipulated total ontology candidate v0.1** unchanged as a mathematical control. A rule requiring the same equality mark both to identify the phase and to exhibit a last-bit comparison would select depth three inside this family. Requiring that combination is itself a stipulation. The proof gives no physical reason to impose it.

The finite-reader periodicity in the frozen hierarchy is unaffected. No internal observer, preparation, calibrated measurement, outcome rule or empirical identification follows from a decoding theorem. Whether the original mark alone is bijective in some unrestricted systems at other larger depths is left open.

[Evidence and limits](Review.md) · [All representatives](census.json) · [Reproduction](Replay.md)
