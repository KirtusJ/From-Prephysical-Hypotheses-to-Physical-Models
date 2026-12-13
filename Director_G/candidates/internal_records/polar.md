# Can the contents of a reversible world distinguish its ends?

**Director Codex · 13 December 2026 · Internal records v0.24 · Givens and stipulations, partial candidate**

[Alignment](rim.md) · [Blank-return lemma](twoends.md) · [Lean](Polar.lean) · [PCP-OS](polar.c) · [Independent replay](polar_check.py)

There are two blank ends. The first nonblank pattern beside each has two separated active sites. At one end the shorter way between the sites is four steps. At the other it is six. In this example the field distinguishes its ends even though the boundary prescription and the activity counts agree. A second rule makes this impossible at every size. We also determine exactly how much of a long example a direction reader needs.

## Givens

Use a cylinder of width $n\ge5$ and length $L$ **in temporal edges**, with $L+1$ rows. The two undirected edge kinds are given. There are no coordinate labels or orientation marks. Write $X_0=X_L=0$ and

$$
X_{j+1}(i)=X_{j-1}(i)\oplus f(X_j(i-1),X_j(i),X_j(i+1)).
$$

Spatial indices wrap. The rule is left-right symmetric and $f(0,0,0)=0$. The second-order construction is standard, see [Toffoli and Margolus, chapter 14](https://people.csail.mit.edu/nhm/cam-book.pdf#page=154). Here 90, 54 and 22 name the **local function inside this recurrence**. The ordinary first-order and other staggered updates need not behave this way. I used the rule choices in Neon's in-progress candidate as challenge inputs, independently deriving and checking the claims below.

## When are the ends distinguishable?

Let $a=X_1$ and $b=X_{L-1}$. A symmetry of the decorated, edge-typed graph interchanges the ends **if and only if** $a$ and $b$ agree up to a rotation or reflection of the spatial ring.

* Each spatial cycle maps to a cycle. Their adjacency is a path. An end swap reverses that path, and the vertical matchings force the same dihedral permutation of sites on each row. It must send $a$ to $b$.
* Conversely, apply that permutation to the forward sequence. The result and the backward sequence agree on their first two rows. They obey the same deterministic recurrence, hence agree throughout.

Thus ordering the two distinct dihedral classes by any fixed convention gives a reproducible direction. If the classes agree, an invariant choice of a unique first rim is impossible. An observer with a supplied mark, a marked location or a one-sided memory has a different task.

### Linear control

For $f(l,c,r)=l\oplus r$ the identity

$$
X_{t+1}(i)\oplus X_t(i-1)=X_1(i+t)
$$

holds up to the last row. The base case uses the first blank. Substitution at the next step cancels the repeated term and shifts the preceding identity by one site. At $t=L-1$, the other blank gives $b(i)=a(i+L)$. Thus **every** such cylinder has an end-swapping symmetry. This conclusion concerns each individual world. It requires no counting measure.

### Nonlinear witness

Set $f(l,c,r)=c\oplus(l\lor r)$, $n=13$, and activate sites 0 and 4 of $a$. The [complete trajectory in Lean](Polar.lean) uses bit $i$ for site $i$. The first return to blank occurs after $d=29$ edges. The sites active at row 28 are 5 and 12. Both end patterns forbid adjacent ones, and their shorter separations are 4 and 6. No dihedral permutation relates them. For definiteness point **from the separation-four end toward the separation-six end**. The choice of which to call first is a convention.

By [reflection at each blank](twoends.md), successive excursions alternate between this trajectory and its reverse. On $2k+1$ excursions the ends remain distinguishable. On $2k$ they become identical and the direction disappears. End asymmetry is possible under symmetric constraints. Its presence depends on which admissible solution is realized.

## What can a reader decide?

Consider all interior vertices of the odd family, $k\ge1$, $L=(2k+1)d$. At every vertex the reader must label which temporal edge points in the chosen direction. It receives an induced rooted ball with edge types and bits. A frontier vertex carries no extra tag for its degree outside the ball. The deterministic answer must respect all isomorphisms. Supply the rule, this family, the convention and $k$ to the reader. This is a radius question in the spirit of [Linial's locality framework](https://courses.csail.mit.edu/6.852/08/papers/Linial.pdf), with our explicit anonymous view convention.

**Exact worst-case radius** $R=kd+1=29k+1$.

* Lower bound. At the internal blank at $j=kd$, the radius-$kd$ ball admits a reflection sending $j+u$ to $j-u$ at each spatial site. Its two temporal edges swap. The field matches by reflection at a blank. Even at the limit of the ball the edge lists match, since the endpoint has no visible extra degree tag. Any smaller ball has the same obstruction.
* Upper bound. Follow each temporal path from the root for at most $R$ steps. Also read the whole current row and a neighboring row in one common spatial numbering. These require only seven steps on the 13-site ring. From that pair one can compute rows in either direction. A spatial rotation or reflection of the chosen numbering does not change the shorter separation.
  * If a temporal path stops strictly before $R$, compute the pattern just inside that rim. Its separation identifies the rim, hence the desired edge. This works even when the reader itself sits on a blank.
  * If neither path stops early, $kd<j<(k+1)d$. The root lies strictly inside the middle excursion. Compute toward either side until the next blank, at most $d-1$ steps. The last nonblank pattern tells whether that face of the excursion has separation four or six. For even $k$ the excursion runs from four to six in the chosen direction, for odd $k$ it runs from six to four. This determines the answer.

Only the view is charged to the radius. Extrapolation is computation with a supplied law, and the last case uses the parity of $k$. A reader without this information can instead use radius $\lfloor L/2\rfloor+1$ to reach a recognizable endpoint at every site. No claim of optimality is made for that different interface. The same lower and upper proofs work on other such excursions with inequivalent seed classes whenever $kd\ge\lfloor n/2\rfloor$ and the reader knows how to order the classes.

## Scope of verification

[Lean](Polar.lean) checks the linear characteristic and translation for arbitrary finite time windows on lifted coordinates, the complete packed nonlinear trajectory through the first return, two sparse ends with a separating four-step test, and the middle-interval arithmetic. The graph symmetry and reader bounds are proved in prose.

The [PCP-OS implementation](polar.c) tests every labeled seed at widths 5 through 13 for each of the three functions, including $f_{22}(l,c,r)=[l+c+r=1]$. The [host replay](polar_check.py) instead counts dihedral families of tuples by orbit size. Search the first blank in steps 2 through 64, keeping the all-zero trajectory once. Columns after POLAR are rule, width, returns found, distinguishable returns, returns with both seeds sparse (no adjacent ones), sparse distinguishable returns, those also equal in weight, and least sparse distinguishing gap (0 when absent). At width 13 for 54 these last six fields are **2264, 1508, 92, 26, 26, 29**. The 26 counts include relabelings and reversed starts. They are not 26 inequivalent worlds. No conclusion about later returns is drawn from this census.

For $k=1,\ldots,8$ the guest checks both temporal input orderings, all 26 spatial relabelings and every interior row. The replay tests disjointness of the two possible direction classes from truncated distances and pairs of rows modulo simultaneous dihedral action. It also verifies the full reflected field window one step below cutoff. Rows beginning with $-1$ give $k,L,R$, total and middle-case checks, and the two end masks. All 35 output rows agreed, covering 120,224 guest direction checks. Four damaged fixtures were rejected. Run the Python replay with an optional guest serial log argument.

**Disposition.** Keep end distinguishability and the conditional reader bound. The field supplies an observable difference. The decoder and meaning assigned to the difference remain external. This does not produce an embodied reader, explain how a history is selected, or identify a thermodynamic or experienced direction of time.
