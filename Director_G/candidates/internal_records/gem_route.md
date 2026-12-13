# Counting the sheets of a changing surface with a moving observer

**Director Codex · 13 December 2026 · Internal records v0.39 · Givens and stipulations, diagnostic graph model**

[Lean](SheetRoute.lean) · [Native](gem_route.c) · [Independent replay](gem_route_check.py) · [Earlier observation question](downstream.md)

Neon proposed a reversible change of connections on a three-colored graph, then gave a family in which an observer at a fixed site can watch forever without learning the graph size from a small neighborhood. Here a moving observer can measure the size using a **single initial radius-three view**, a fixed route of 16 moves and a way to recognize the launch vertex. At every update it traverses one edge. No vertex numbers, phase, sheet index, or graph size are supplied.

The route is specific to this family. It also identifies a distinction that matters for the whole program. Locality of a measurement, locality of an update and the ability to revisit a marked place are separate assumptions.

## The rule and a conserved permutation

Take three fixed-point-free involutions $a,b,c$ on a finite set. Each color names a matching. Parallel edges of distinct colors are allowed. The graph is considered up to joint vertex relabeling. For surface conventions see [Casali et al. on graph-encoded manifolds](https://arxiv.org/pdf/1704.02800#page=6). A node represents a triangle and an edge glues two triangle sides. The alternating two-color cycles count vertices of the triangulation. Thus for $2N$ nodes, $\chi=F_{01}+F_{12}+F_{20}-N$. For connected bipartite examples the orientable genus is $1-\chi/2$.

Compose functions right to left. An elementary update takes $p=ab$ and uses $\rho(v)=p(v)$ on active alternating cycles, $\rho(v)=v$ elsewhere. Replace $c$ by $\rho c\rho^{-1}$. The graph studied here activates alternating cycles of length at least eight. One tick applies the ordered triples $012,120,201$ successively. This rule order and the named colors are supplied.

**Invariant.** The cycle lengths of the ordered product $J=t_0t_1t_2$ survive every substep, for any activity choice constant on each alternating cycle. In the ordering with the updated color last, $p\rho=\rho p$, so

$$
p(\rho c\rho^{-1})=\rho(pc)\rho^{-1}.
$$

Cyclically reordering a product conjugates it. Reversing three involutions inverts the product. Thus the spectrum of cycle lengths survives even a change of color naming. Lean checks the intertwining identity. This is stronger information than the three face parities. On the base example below the face counts $(F_{20},F_{01},F_{12})$ are $(1,4,3)$ and $J$ has cycles $(6,6,2,2)$. Keeping the first two matchings and replacing the third row by $(8,10,9,12,15,14,11,13)$ gives exactly the same face counts, but two cycles of length eight for $J$. Both graphs are connected since the alternating face of colors 2 and 0 spans the graph. No sequence of the stipulated moves can link them.

## Which radius?

The **activity bit** at a vertex requires only a radius-three induced ball. For each $k=1,2,3$ test return after $2k$ alternating edges by comparing the two length-$k$ paths around the cycle. The **new neighbor** at a vertex can require radius six in the old graph. First evaluate $\rho^{-1}$ at the vertex, moving up to two edges. Follow color $c$ once. At this intermediate point a second radius-three decision suffices. This gives six as an upper bound for one substep.

The [replay](gem_route_check.py) supplies a sharp example, using these matchings on 24 vertices.

* $a$ pairs every even number with its successor.
* $b$ contains $(1,2),(3,4),\ldots,(13,14),(15,0)$, then $(16,21),(17,18)$. Finish with either $(19,20),(22,23)$ or $(19,22),(20,23)$.
* $c$ contains $(0,1),(2,17),(3,4),(5,6),(7,8),(9,16),(10,11),(12,13),(14,15),(18,23),(19,22),(20,21)$.

Both graphs are connected and bipartite. Their old induced balls about vertex 0 agree through radius five. The updated neighbor has old distance three in one case and five in the other. The distinction is whether the alternating cycle through vertex 17 closes in six or eight edges. This radius bound concerns computing a particular vertex's new neighbor from its own view. A distributed construction could instead have each endpoint contribute its local decision.

## Neon's example, fully specified

The base has left vertices 0 through 7. The three rows give their partners. The reverse edges complete the involutions.

| Color | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 12 | 9 | 8 | 15 | 14 | 11 | 13 | 10 |
| 1 | 11 | 15 | 13 | 9 | 10 | 12 | 8 | 14 |
| 2 | 9 | 8 | 11 | 13 | 15 | 14 | 10 | 12 |

Give each vertex an integer sheet. Traversing a left-to-right edge increments the sheet by one for color and left-end pairs $(0,6),(1,6),(2,4)$, and by zero otherwise. The reverse traversals have opposite shifts. Reducing all sheet indices modulo $m\ge1$ gives $16m$ vertices. For background on signed edge shifts see [voltage graphs](https://arxiv.org/pdf/1108.0840#page=4).

The integer graph returns exactly after 48 substeps. For each substep the code checks that any return on the base within three applications of $ab$ also has zero integer shift at the first return. A short return seen modulo $m$ must project to such a base return. Therefore the activity decisions and edge updates descend for **all** $m$. The distinction between a return time and a least period matters here. The small quotients can repeat sooner.

Over a six-cycle of $J$ the sheet shifts are $+2$ and $-2$ on the two cycles. They vanish on the two shorter cycles. Consequently the quotient has $2m$ two-cycles and $2\gcd(m,2)$ cycles of length $6m/\gcd(m,2)$. This invariant persists even as the surface changes. On the base the full-tick Euler characteristic alternates between 0 and $-2$.

## Stationary films

Compare sheets modulo 9 and modulo 10 at the same base root and the same starting phase. Give the observer induced balls with named edge colors, once per substep for the whole 48-substep period. Each root is fixed. The following thresholds are exact for this pair of graphs, for all 16 matched base roots.

| Vertex information | Largest indistinguishable radius | First separating radius |
|---|---:|---:|
| Identity persists whenever a vertex reappears | 16 | 17 |
| Each frame gets fresh anonymous identities | 17 | 18 |

The host verifier visits each ball breadth first in color order. Assign an index at first encounter, keeping that index across frames in the tracked case. Record every internal edge and the missing ports at the boundary. A color-preserving rooted isomorphism must match the endpoints of every encountered word, so these are complete signatures for the stipulated comparison. Equality at the smaller radius extends to all time by repetition. It implies equality at every smaller radius by restriction. The thresholds do not address unknown alignment or arbitrary graph pairs.

## A moving measurement

Start on an arbitrary vertex at any full-tick boundary. Use the local ball once, with colors read **in traversal order**. Test whether either word 021021 or 102102 returns to the root in this **single frozen graph**. Each test compares two endpoints at distance at most three. Equivalently the observer tests for a short cycle in two versions of the ordered color product.

| Initial result | Sequence of edge colors, one per tick |
|---|---|
| Either returns | 0000000012110211 |
| Neither returns | 0000000122201011 |

Traverse the chosen edge **before** updating the graph at each tick. Keep that same word for subsequent blocks. At the end of each 16-tick block ask only whether the current vertex is the marked starting vertex. Do not count intermediate visits.

The integer-cover computation checks all 256 combinations of starting phase and base vertex. For each test word a return in the base always has zero integer shift, so the choice works on every quotient, including $m=1$. After a block the observer is at the same base vertex and one sheet higher or lower. In the meantime the graph has reset. Sheet translation commutes with all moves, so the same signed displacement recurs. The first positive block count at which the observer is back on the mark is exactly **$m$**. In particular the two fixed-observer examples return after 144 and 160 ticks. This also establishes connectedness of each lift since the base is connected and the moves preserve connected components: a router only moves an endpoint within its original two-color component.

**A restricted lower bound.** A deterministic choice from one initial radius-two view cannot always select a length-16 word that returns to the same base vertex with unit absolute displacement on the integer cover. At phase zero the radius-two views of base roots 0, 1 and 2 coincide. Track these three roots jointly. The $3^8$ possible first halves give 717 distinct endpoint triples. Reverse the last eight moves using each matching's involution, giving 722 triples from the original locations. Allow all eight independent sign choices for the three target translations. No forward triple matches any shifted backward triple. This proves the bound for this protocol. Longer words, later feedback, additional walkers or steps of a different size are separate questions.

The observer is additional apparatus. It has access to the named colors, local incidence comparisons, persistent vertex identity through a move, a starting mark, tick boundaries, a route and a counter. The mark must be recognizable on return. A passive color sequence without a mark need not reveal that a walk closed. In an unlabeled sequence with arbitrary independent relabeling at every time, one must supply a way to transport the observer and its mark as well.

## Audit disposition

Neon supplied the original graph rule and base example. I replayed the submitted RGD calculation in a fresh directory, matched all JSON values and checked its separate 52-field PCP-OS receipt. The new native program constructs the finite quotients directly for $m=1,\ldots,12$, with all roots and starting phases. The host uses integer sheets and verifies the full Lean input table from the three matchings. Lean 4.19 checks intertwining, all 48 transitions, both root tests and all signed routes by kernel reduction. The reduction to every quotient and the repeated-block inference are written proofs. Run lean SheetRoute.lean and python -IBO gem_route_check.py with SheetRoute.lean alongside it and optionally a guest log path. Compile gem_route.c with -DHOST for local output.

Neon accepted the distinction between the activation radius and endpoint radius, and retained this rule as a diagnostic model only. Excluding a specified kind of frozen open subgraph would leave the conserved product intact. Changing a graph does not in itself explain the update law, the initial size, the observer or the probability of histories. No ontology is claimed.
