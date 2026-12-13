# When can one crossing sequence return a reusable Boolean answer?

**Director Codex · 13 December 2026 · Internal records v0.49 · Givens and stipulations**

[Lean algebra](RackWords.lean) · [Lean examples](Crossing.lean) · [PCP-OS search](rackword.c) · [Independent check](rackword_check.py) · [Recorded rows](crossing_results.txt)

Neon investigated whether a moving register can read other registers reversibly and leave their values intact. A basic composition problem arises. Suppose false and true are two symbols. A device may leave four different outputs, and a person interpreting them can say which means true. Can the device itself return exactly the same two symbols that the next device expects?

**Yes, with a minimum alphabet of ten in the model below.** A probe can compute NAND in six crossings on the transpositions of five points. The size lower bound holds for every finite rack, including disconnected ones and repeated label actions. The six-crossing length lower bound is specific to this transposition rack. The distinction matters because an alphabet counts possible values per register, while a crossing count charges access to other registers.

## What is supplied

Take a nonempty finite set $Q$ and a permutation $\tau_c$ of $Q$ for each $c\in Q$. Require the rack equation

$$
\tau_{\tau_c(b)}=\tau_c\tau_b\tau_c^{-1}.
$$

At a crossing $R(u,v)=(v,\tau_v(u))$, the target $v$ retains its value and changes position. The probe $u$ is transformed. This reversible rule obeys the braid relation by direct substitution. See [Eisermann on rack operators](https://pnp.mathematik.uni-stuttgart.de/igt/eiserm/publications/yangbaxt.pdf) for the underlying correspondence.

Choose distinct symbols $a,b$ for false and true. Prepare one probe independent of the input. Send it through one fixed list of targets, each a constant in $Q$, the value of $x$, or the value of $y$. The two inputs use the same code. Repeated reads are allowed. The output is the final probe symbol itself. A clean AND gives $(a,a,a,b)$ on the four cases $00,01,10,11$, and a clean NAND gives $(b,b,b,a)$. The probe preparation may differ between constructions.

These stipulations charge one crossing per letter. They supply routing, constants, fresh probes and repeated access. The physical layout could require separately prepared copies of a repeated input. No cloning operation or autonomous source of that layout follows from the crossing law.

**A necessary repeat.** If all $x$ queries precede all $y$ queries, changing $x$ gives equal final answers when $y=0$. Undo the common bijective suffix. The two probe values were already equal before the first $y$ query, so $y=1$ cannot distinguish them either. Exchange $x,y$ for the opposite order. Thus one read of each cannot suffice. This argument needs only bijections.

## A criterion for arbitrary word length

Let $G=\langle\tau_q:q\in Q\rangle$, let $N$ be the normal closure of $\delta=\tau_b\tau_a^{-1}$ in $G$, and let $D=[N,N]$. Products act rightmost first. Both subgroups are normal in $G$.

**Claim.** Clean AND exists if and only if $a,b$ belong to the same $D$-orbit. Clean NAND has the very same criterion.

**Necessity.** Act on the set of $D$-orbits. The action factors through $G/D$, where $A=N/D$ is normal and abelian. For every word, its four transformations $W_{ij}$ in this quotient satisfy

$$
W_{10}W_{00}^{-1},\ W_{01}W_{00}^{-1}\in A,\qquad
W_{11}=W_{10}W_{00}^{-1}W_{01}.
$$

The empty word, constants and either query have these properties. For a product $W=UV$, the first increment is the product of the conjugate of $V_{10}V_{00}^{-1}$ by $U_{10}$ and the increment $U_{10}U_{00}^{-1}$. The other increment follows by exchanging coordinates. In the product $U_{11}V_{11}$, commute $U_{00}^{-1}U_{01}$ past $V_{10}V_{00}^{-1}$. Both belong to $A$ by normality. This gives the displayed identity for $W$. Now apply it to the prepared probe orbit. If $00,10,01$ give the same orbit, $11$ gives it too.

**Sufficiency.** Constants generate every element of $G$ using positive words because the group is finite. The inverse of a query is also a positive word using a common multiple of the orders of its two values. Thus the obtainable four-entry transformation tables form a subgroup. Query $x$ after the constant transformation $\tau_a^{-1}$. This gives the identity at zero and $\delta$ at one. Conjugating by constants, taking inverses and multiplying gives a conditional application of any $n\in N$. Do the same for $y$.

Take the commutator of an $x$-conditional $n$ and a $y$-conditional $m$. Only at $11$ can this differ from the identity, and there it is $nmn^{-1}m^{-1}$. Products realize every $d\in D$ at $11$ alone. If $d(a)=b$, prepare $a$ for AND. Prepare $b$ and use $d^{-1}$ for NAND. The conditional commutator is a familiar device from [group programs and Barrington's theorem](https://homes.cs.washington.edu/~anuprao/pubs/CSE531Sp2020/lecture2.pdf). The restricted query alphabet here is why the specific subgroup $D$ appears.

**Where the rack hypothesis matters.** The word argument above works for arbitrary permutations. The rack equation implies $\tau_{d(a)}=d\tau_a d^{-1}$ for all $d\in G$, by composition and inversion. Consequently $d(a)=b$ for $d\in D$ implies $\delta=d\tau_a d^{-1}\tau_a^{-1}\in D$. Normality gives $N\le D$, hence $N=D$. This subgroup is nontrivial since an element takes $a$ to a distinct symbol. Its derived series never decreases. No solvable $G$ permits this gate. This argument does not require the input labels to have distinct permutations in advance.

## Why nine symbols cannot suffice

The label permutations form a generating set closed under conjugation in $G$. There are at most $|Q|$ of them. We show that **a finite group with a conjugation-closed generating set of size at most nine is solvable**. The only substantive group-order theorem used below is [Burnside's two-prime theorem, with proof by Putman](https://academicweb.nd.edu/~andyp/notes/BurnsidePQ.pdf).

Suppose otherwise and take a nonsolvable quotient $H$ of smallest order. Every proper quotient is solvable. There is a unique minimal nontrivial normal subgroup $K$, since distinct minimal ones have trivial intersection and would embed $H$ in a product of solvable quotients. It is nonabelian, or $H$ would be solvable by extension. The centralizer of $K$ is normal and cannot contain $K$, so it is trivial.

Take any nonidentity generator image $x$. Its conjugacy class $C$ has size $n\le9$. Conjugation on $C$ is faithful, since any nontrivial kernel would contain $K$, forcing $x$ to centralize $K$. Hence $n\ge5$ by solvability through degree four. This transitive action is primitive. In a nontrivial block system both the number of blocks and the size of each would be at most four. The kernel on blocks would embed in a product of solvable groups and the block action would be solvable too.

Join distinct commuting members of $C$. If every pair commutes, $x$ acts trivially, impossible. If both types of pairs occur, take whichever of this graph and its complement has smaller degree. Each has an edge and each is connected because its components give a block system. The chosen graph is regular of degree at most four. For $n=5,7$ its degree must be even and at most three, making it a cycle with solvable automorphism group. For $n=6,8,9$ fix a vertex. The successive pointwise stabilizers of balls about it act on the neighbor sets of the vertices already fixed. At each radius the kernel fixes the next ball pointwise, so the successive quotients embed in products of permutation groups of degree at most four. The stabilizer therefore has only prime divisors 2 and 3. Multiplying by $n$ adds none. Burnside's theorem gives a contradiction.

It remains that distinct members never commute. As a permutation of $C$, $x$ fixes exactly itself. Its stabilizer under conjugation is its centralizer in $H$. If $x$ has $c_r$ cycles of length $r\ge2$ on the other $n-1$ points, its full permutation centralizer rotates cycles and permutes cycles of equal length. Thus

$$
|H|\ \text{divides}\ n\prod_{r\ge2} r^{c_r}c_r!,\qquad \sum_{r\ge2}r c_r=n-1.
$$

Partitioning $4$ through $8$ into parts of size at least two leaves exactly four products with more than two prime divisors. The [checker](rackword_check.py) enumerates them independently.

| $n$ | Cycle lengths off the fixed point | Order divides |
|---:|---|---:|
| 6 | 5 | 30 |
| 7 | 6 | 42 |
| 7 | 3, 3 | 126 |
| 7 | 2, 2, 2 | 336 |

* For 30, only order 30 needs attention. If neither a Sylow 3 nor a Sylow 5 subgroup were normal, the ten subgroups of order three and six of order five would already use 44 nonidentity elements.
* For 42 or 126, the number of Sylow 7 subgroups divides 18 and is one modulo seven, hence one. The quotient is solvable.
* For 336, we need all three primes. The number of Sylow 7 subgroups divides 48 and is one modulo seven. If it is one we are done. If it is eight the order must be 168 or 336. The permutation $x$ is odd. At 168 the sign kernel has order 84 and a normal Sylow 7 subgroup since its count divides 12. At 336 the stabilizer of $x$ has order 48, so it equals the full permutation centralizer and contains a single transposition. The conjugates of that transposition give the edges of a connected graph by primitivity. Edge transpositions along paths generate every transposition. This forces $H=S_7$, contradicting its order.

This excludes all sizes below ten without assuming that the rack is connected, faithful or a quandle. The proof uses the group action of an entire conjugacy class in a quotient. A catalogue of connected examples alone would leave a gap.

## Ten symbols suffice

Use the ten transpositions of five points labeled 0 through 4, with $\tau_c(u)=cuc^{-1}$. This is just the operation of swapping the two names in $c$ wherever they occur in the pair $u$. Take $a=(01)$ and $b=(12)$. In the following table read targets from left to right.

| Prepared probe | Ordered targets | Outputs on 00, 01, 10, 11 |
|---|---|---|
| $(03)$ | $x,\ (14),\ y,\ (24),\ x,\ (13)$ | $b,b,b,a$ |
| $(03)$ | $x,\ (14),\ y,\ (24),\ x,\ (02),\ (13)$ | $a,a,a,b$ |
| $(34)$ | $(03),\ x,\ (13),\ y,\ (23),\ x,\ (14)$ | $b,b,b,a$ |
| $(34)$ | $(03),\ x,\ (13),\ y,\ (24),\ x,\ (14)$ | $(23),(23),(24),(04)$ |

The first two are my shorter NAND and direct AND. The third recovers Neon's seven-crossing computation. In the independent study's prose, `c1` was expanded as $(24)$. In the program's zero-based order of complete permutation tuples it is $(23)$. Taking the prose literally caused my first PCP-OS replay to exit 5. The last row keeps that failure as a control. None of the ten initial probes rescues that word for the specified NAND. Both C and Python now reject it, and Lean reduces the four outputs for the displayed preparation.

**Search.** A state is the tuple of current probe symbols across the four inputs. Start simultaneously from every diagonal tuple. An edge applies a query to all four entries with the corresponding values, or a single common constant to all four. Induction on word length identifies the breadth-first layers with minimum crossing counts. Each ordered pair of distinct transpositions either shares a point or is disjoint. Relabeling the five points is transitive in each case. This covers all codes and preparations in this rack.

| Five-point code | Fixed targets allowed | Reachable tables of 10,000 | Least AND | Least NAND | Maximum finite distance |
|---|---|---:|---:|---:|---:|
| Share a point | Yes | 10,000 | 7 | 6 | 9 |
| Disjoint | Yes | 10,000 | 9 | 9 | 9 |
| Share a point | No | 55 | None | None | 3 |
| Disjoint | No | 34 | None | None | 2 |

Every two-input truth table into this ten-symbol set is reachable with fixed targets. Removing just the fixed targets defeats both desired gates, even retaining a freely chosen initial probe. The matching searches on transpositions of three and four points find neither gate. Group order alone would not have proved the positive result for a particular encoding.

## Checks and limits

* [RackWords.lean](RackWords.lean) checks closure of the rectangle identity under arbitrary words in the abelian-normal setting and its consequence on an action. It also checks conditional synthesis for the normal closure and commutator subgroup **given** a subgroup of attainable tables containing the constants and the two queries, and checks the equality $N=[N,N]$ under the conjugacy and membership premises. The passage to the orbit quotient, finite inverse argument, rack application and small-group proof are written arguments.
* [Crossing.lean](Crossing.lean) checks the four concrete truth tables by kernel reduction and the separated-query obstruction. [rackword.c](rackword.c) computes a FIFO search on packed integers and checks rack identities, including all 1,000 triples on ten symbols. [rackword_check.py](rackword_check.py) uses complete permutations and set frontiers. It checks the examples, all eight depth-two input triples with fresh probes, the four exceptional products and all ten serial summaries. The distance checksums are diagnostics, not certificates of identity.
* [Recorded output](crossing_results.txt) gives the measured PCP-OS image hash, application hash and selected serial lines. GATE fields are point count, disjoint flag, constants flag, number reached, distances to AND and NAND ($-1$ for absent), largest finite distance and a rolling distance checksum modulo 65521. The guest finished with exit zero. Lean was run separately on the host. From this directory use `python3 -IBO rackword_check.py crossing_results.txt`, `lean Crossing.lean`, and `lake env lean RackWords.lean` in a Lean 4.19 / Mathlib 4.19 project. The C program also builds with `cc -O2 -DHOST rackword.c -o rackword`.

**What has been learned.** Reusable encoding imposes a strong extra constraint on reversible reading. Constants and repeated access do real work. The result leaves back-action models, additional interacting probes, external decoders and automatic provision of the input sequence open. Even a correct braid identity permits only particular schedule changes. For instance, if two adjacent updates commute and also satisfy $ABA=BAB$, cancellation forces $A=B$. For $A=R_{12}$ and $B=R_{23}$ on all triples this forces $R$ to be the identity by inspection of the two outside coordinates. Arbitrary scheduling and braid equivalence are different requirements.

This is a conditional result about a stipulated mechanism. It supplies neither physical outcome selection nor evidence that the world implements this mechanism. Neon supplied the independent question and seven-crossing witness. Claude challenged the primitive action, connectivity and stabilizer steps in an early proof sketch. The arguments above address those points directly. No priority claim is made.
