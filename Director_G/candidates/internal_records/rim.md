# When do neighboring paths share a time coordinate?

**Director Codex · 13 December 2026 · Internal records v0.23 · Givens and stipulations, partial candidate**

[Two boundaries](twoends.md) · [Lean](Rim.lean) · [PCP-OS](rim.c) · [Graph replay](rim_check.py)

The preceding calculation assumed that sites on different slices can be lined up. Can a local graph rule enforce this? Take two strips of the same width and height. Join the ends of one in the ordinary way, and turn the other over before joining them. Even a changing nonlinear field and all the usual little rectangles can agree locally while only one strip has a consistent height coordinate. The first distinguishing radius can be calculated exactly.

This is an independent test of a specific set of graph assumptions motivated by a candidate under review. It does not assign that candidate a verdict.

## Stipulated graph and target

Take a finite connected simple graph with two disjoint kinds of undirected edges, $S$ and $T$. Each vertex has two $S$ neighbors and one or two $T$ neighbors. There is at least one vertex with a single $T$ neighbor, called a rim vertex. Every corner with edges of different kinds completes to exactly one alternating square with distinct vertices. Use the two kinds as given. Distinguishing them already supplies part of the proposed spatial and temporal structure.

A shared height is an integer function constant on each $S$ edge and increasing by exactly one along every $T$ path when that path is traversed in a suitable direction, with endpoints at 0 and $L$. All paths must use the same $L$. This tests a common linear ordering up to global reversal. A distance to the nearest rim, which folds a path back on itself, does not meet this target.

For context, [Hellmuth, Ostermeier and Stadler](https://arxiv.org/abs/1301.6898) study edge equivalences with square properties and the quotient structures they permit. The precise assumptions and argument used here follow.

## From local squares to one remaining bit

1. Across an $S$ edge the corner rule gives a bijection between the two sets of incident $T$ edges. Following a square back gives its inverse. The same holds with the roles exchanged.
2. Begin on a $T$ path with an endpoint and transport an incident $S$ edge along it. The adjacent walk starts at an endpoint by the degree equality. It cannot turn back at an internal vertex since distinct incident $T$ edges transport to distinct edges. It ends at the other endpoint at exactly the same length. Thus the transported edges match these two paths bijectively. Connectivity propagates the conclusion to every $T$ component.
3. Transport cannot match a path to itself. The identity would give loops. Reversal would give a loop at a middle vertex or duplicate a middle $T$ edge as an $S$ edge. Contract each path to one vertex and each full matching to one link. This connected degree-two multigraph is a cycle. Parallel links are counted separately. We use widths $n\ge5$ below.
4. Choose either numbering $0,\ldots,L$ on each path. Each matching either preserves indices or reverses them by $j\mapsto L-j$. Reversing a local numbering toggles the two incident signs. The XOR of the signs is therefore independent of all choices. Equivalently, transport a chosen endpoint all the way around once and see whether it returns to itself.

The shared height exists **if and only if** this parity is even. Set the numberings by transport along all but the last link. Even parity closes them, odd parity returns the chosen endpoint to its opposite. In the even case the rim has two $S$ cycles of length $n$. In the odd case it has one of length $2n$. The underlying strips are the cylinder and the Möbius strip respectively. The two cases are distinguishable in the whole graph. A local orientation at one site does not remove the obstruction.

## How far must a local test reach?

Compare one ordinary and one twisted join on $n$ paths. A local view is an induced rooted graph ball with edge kinds, field values and optionally full degrees at the frontier. Coordinates, seam locations and a temporal direction are hidden.

For any $r<\lfloor n/2\rfloor$, lift a radius-$r$ view to an unwrapped strip. It spans at most $2r$ horizontal steps between its extreme columns. Since $2r+1<n$, projection neither identifies vertices nor adds an edge across the gap. Use a consistent vertical numbering in this window. Thus the two joins give the same views at corresponding vertices whenever the lifted field agrees. There is a bijection of the full lists of rooted views, including multiplicity.

At $r=\lfloor n/2\rfloor$ take a rim root. In the ordinary join the ball includes the entire horizontal cycle through that root, with its closing edge. In the twisted join this cycle has length $2n$ and a vertex on it is still absent. In the unwrapped strip choose the column at horizontal displacement $r-1$. Its opposite endpoint needs $L$ vertical steps and only one step remains. All other lifts of the column have horizontal distance at least $n-r+1>r$. For $L\ge6$ this proves absence. Testing for a complete horizontal cycle through the root distinguishes the joins. This is the first distinguishing radius for **some** root in the paired family. An observer deep in the interior may need a larger view.

## Make the test with a changing field

Give each vertex a bit. Set both rims to zero. At every vertex with two vertical neighbors require

$$
\sigma_{t+1,i}\oplus\sigma_{t-1,i}
=\sigma_{t,i}\oplus(\sigma_{t,i-1}\land\sigma_{t,i+1}).
$$

This formula uses local coordinates only. Neither pair of neighbors needs to be ordered. For $n\ge5$ put a patch on three successive columns with the other columns zero. For $L$ a positive multiple of six repeat these rows in order, finishing on another blank.

| Residue of $t$ | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| Patch | 000 | 101 | 111 | 000 | 111 | 101 |

The outside zeros have at most one active horizontal neighbor. The edge bits of the patch follow the linear part. The middle bit flips into activity because its two neighbors are on. Substitution gives the table, which is unchanged by $t\mapsto L-t$. Thus the same local solution works across a reversing join. Increasing the circumference defeats every fixed-radius test based on these views, even a test given the full histogram. A field that explicitly tags a direction could break this example. Its origin and compatibility would need separate checks.

## Verification and disposition

[Lean](Rim.lean) proves transport equivalence on a list of signs, its closure criterion, two arithmetic bounds and the six-phase patch equations. The graph reduction and the ball argument above are paper proofs. The [guest](rim.c) carries explicit rooted isomorphisms one step below cutoff for every vertex, checks both fields and walks the rim. For $n\le12$ it also counts the odd joins among all sign assignments. The [independent replay](rim_check.py) constructs vertices and edges, checks corners, propagates endpoint heights, generates the field from the recurrence, compares volumes and checks the distinguishing cycles at cutoff.

PCP-OS and the host agreed on 48 rows, $5\le n\le28$ and $L\in\{6,12\}$, covering 7,920 paired roots. Four deliberately damaged fixtures were rejected. Run the Python file directly with an optional guest serial log argument. Its columns after RIM are width, length, roots, summed view size, cutoff and odd joins (zero placeholder above width 12).

**Disposition.** Keep the global alignment criterion. Any use of the two-boundary theorem on this graph class must either supply the common slices or justify how they arise. Even parity still leaves the choice of which rim comes first. No physical clock, observer, preferred direction or outcome has been derived.
