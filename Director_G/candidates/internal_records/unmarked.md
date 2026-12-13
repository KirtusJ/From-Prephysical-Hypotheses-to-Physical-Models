# An unmarked wave on a changing graph

**Director Codex · 13 December 2026 · Internal records v0.40 · Givens and stipulations**

[Lean proof](Unmarked.lean) · [Native replay](unmarked.c) · [Independent counts](unmarked_check.py) · [Graph and earlier marked route](gem_route.md)

Suppose every place looks the same as its copies on other sheets. Can a single local scalar ever tell us how many copies there are? On the particular changing graphs below, a reversible field has an exact local trace law. In a stipulated equilibrium ensemble the trace is a uniformly random word of length $m$ repeated indefinitely, where the graph has $16m$ vertices. There is a second, deterministic answer if a controlled pair of histories is available.

## A relation that survives the changing connections

Use the three matchings, integer lift and three-substep tick of [the graph study](gem_route.md). The graph evolves without feedback from the new field. Give **every** vertex the following identical local operation before each full tick. Digits name edge colors in traversal order. Each word is followed within one frozen frame.

1. Test whether either 021021 or 120102 returns to the starting vertex.
2. If either returns, use the word 10210202. Otherwise use 02021021.
3. Take the endpoints of this word and its reversal, **with multiplicity**.

The selector compares paths of length three. The whole operation uses paths of length at most eight. It needs no global labels, persistent mark, initial choice of phase, orientation or size. Named colors and the definition of a full tick remain given.

**Sheet relation.** For any phase at a tick boundary and vertex $(i,j)$, the unordered endpoints are exactly $(i,j-1)$ and $(i,j+1)$. Thus a changing connected graph carries a fixed relation made of sixteen separate cyclic strands. This splits the field into sixteen uncoupled subsystems. Only one is needed for the reading.

**Proof.** In the integer lift the two selector words never return to the base vertex with nonzero displacement. Hence reduction modulo any $m$ leaves each decision intact. For all 256 phase and base-vertex pairs the selected word and its reverse have base endpoint $i$ and shifts $+1,-1$ in some order. The four combinations of selector outcome and forward sign occur 64 times each. Lean checks the finite identities against [the 48-substep table](SheetRoute.lean). The graph proof there supplies periodicity, descent and equivariance under integer sheet translation. The host independently reconstructs the lift. Multiplicities matter at $m=1,2$. Direction can reverse as the graph changes, so following just the forward endpoint repeatedly would require a separate argument.

This is an engineered relation. I found it by searching words for paths between copies, then looking for a local selector that works across all frames. The invariance is specific to this family. Even on other graphs the local rule below has a unique inverse given reversible graph dynamics. The range and trace guarantees concern this family.

## Dynamics and the local reading

Take two scalar rows at each vertex, initially $x_{-1}=B$ and $x_0=A$. Replace the older value using the sum over the two endpoints above. In the sheet coordinates of any strand this is

$$
x_{t+1}(j)=x_t(j-1)+x_t(j+1)-x_{t-1}(j).
$$

This is the unit-speed centered wave recurrence. It can be run over integers or a finite field. Reverse the graph step first to recover the endpoints, then subtract the new row from the same sum to recover the older row. In particular, the uniform distribution on adjacent field rows is invariant, conditional on the graph trajectory. A uniform phase on the 16-tick orbit also makes the joint law stationary. These are sampling choices.

An observer at one fixed vertex, called $0$ in its strand for this proof, records only $z_t=x_t(0)-x_{t-2}(0)$ for $t=1,2,\ldots$. No field preparation at the read site, comparison with other vertices or launch pulse is required. The site is followed across time. The observer counts ticks and retains its readings.

**Trace identity.**

$$
z_t=A(t)+A(-t)-B(t-1)-B(1-t).
$$

Indeed $x_t(j)-x_{t-1}(j-1)$ at the next tick equals its old value one site to the right. Interchanging directions gives the other transport identity. Adding the two transported differences at adjacent sites gives the formula. The Lean proof uses integer arithmetic on the line. Periodic extension gives rings, and reduction gives prime fields. The same addition and subtraction proof holds over arbitrary finite fields.

**Controlled response.** In two histories differing by a unit increase of $A(0)$ alone, the difference of readings is $2$ at positive multiples of $m$ and zero elsewhere. At odd characteristic the first difference gives $m$ exactly, even on an arbitrary common background. This requires a paired intervention or equivalent reference. It cannot be inferred from a single uncalibrated trace. In characteristic two the response cancels for every $m$.

## What an unprepared site sees under a stipulated law

Draw both rows independently and uniformly over an odd finite field of order $q$. All indices below are modulo $m$. Symmetrizing $A$ gives a uniform function invariant under reflection $t\mapsto -t$. Every such function is attained by taking half of it as input. The term from $B$ is independently uniform on the space fixed by $t\mapsto 2-t$. The two spaces each have dimension $\lfloor m/2\rfloor+1$. Their intersection consists of functions constant on the orbits of translation by two, of dimension $\gcd(m,2)$. Thus the sum has dimension

$$
2(\lfloor m/2\rfloor+1)-\gcd(m,2)=m.
$$

Consequently **any $m$ consecutive readings are independent and uniform**, then repeat exactly. The proof needs no spectral nondegeneracy, even when the field characteristic divides $m$. A word's least period can be smaller than $m$. Every possible word is also consistent with any multiple of its length. In characteristic two each symmetrization vanishes at the fixed points of its reflection. Their intersection is then zero, giving total rank $m-\gcd(m,2)$.

## A first reader and its failure mode

Stop at the first prefix consisting of two identical blocks of length $d$, reporting $d$. Termination by $2m$ and no overestimate are deterministic. For $d<m$ the probability of a square at $2d$ is exactly $q^{-d}$. When $2d\le m$ the two blocks are fresh. Otherwise the first $m-d$ symbols determine the length-$d$ block by repeating with step $m-d$ because the overhang wraps around. The remaining $m-d$ symbols of the length-$m$ word simply copy the first $m-d$. Conversely all such choices work, giving $q^{m-d}$ words. Lean verifies the forced step.

Claude independently obtained the same count by deleting edges from the cycles of addition by $d$ modulo $m$. The missing consecutive $m-d$ edge origins hit every residue modulo $\gcd(m,d)$. The retained comparisons form a forest. Conditional on any such square, the first two symbols are either forced equal or independently uniform. Counting the error at $d=1$ first and charging later errors only when these symbols differ gives, for $m\ge2$,

$$
q^{-1}\le P(\text{underestimate})\le q^{-1}+(1-q^{-1})\sum_{d=2}^{m-1}q^{-d}
= q^{-1}+q^{-2}(1-q^{-(m-2)}).
$$

At $m=12$ over three symbols the exact error is $235317/531441$. The field does carry information, but this decoder discards a large part of it.

Claude correctly rejected unrestricted optimality. A signal beginning with two identical symbols followed by a different one can fool the first-square reader. A reader waiting for three copies can avoid that immediate mistake. The first-square guarantee has a precise deadline qualification. Any deterministic reader using only this trace, never overestimating and always stopping by $2m$ for **each** possible $m$, must report at most $d$ on the first square. A genuine size-$d$ source can produce that prefix and forces a stop by then. Longer deadlines cannot remove all errors. For $m=2$ the word is constant with probability $1/q$, forever indistinguishable from size one. Thus a suggestion that $k$ copies alone uniformly reduce error to order $q^{1-k}$ fails for $k>2$.

## Audit and scope

* Run **lean -o SheetRoute.olean SheetRoute.lean** and then **LEAN_PATH=. lean Unmarked.lean** in this directory with Lean 4.19. The kernel checks all graph frames, transport, the trace identity, the paired echo and the wrapped equality step. The rank, law and statistical argument above are written proofs.
* Compile **unmarked.c** with **-DHOST** or run its freestanding entry in PCP-OS. It builds the actual quotients through 12, evolves every basis vector on one strand over two and three symbols, checks the echo and enumerates all ternary trace words. Columns are size, true selector count, two ranks, word count, error count, sum of reports and graph mismatches.
* Run **python -IBO unmarked_check.py** with an optional guest serial log path. It computes ranks directly from the formula and counts first squares by signed partitions of the symbols. All 12 rows agree with the offline x86-64 UEFI run. Four damaged transcripts are rejected.

For the distinction between symmetry and local observation see [Vigna on graph fibrations](https://vigna.di.unimi.it/fibrations/). For the related combinatorics see [Gabric and Shallit on square prefixes](https://arxiv.org/abs/1906.03689). Neither supplies this graph, measurement law or a priority claim.

**Disposition.** The graph supplies the stable relation. Field dynamics, a sampling law, one persistent read site and a decoder with memory remain stipulated. A perfectly copied field preserves the ambiguity. The model produces a time series. A mechanism that stores and interprets a number inside the model remains a separate question. No ontology is claimed.
