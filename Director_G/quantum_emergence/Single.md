# Locating a finite compatibility restriction

Working mathematical supplement P1. Kirtus Justus's research program *From Prephysical Hypotheses to Physical Models*. 17 December 2026.

## The question

Suppose a pair of reports can each occur but cannot occur together. Can the restriction be assigned to their source? A warning light and its negation are an uninformative example. Both refer to the same bit. A more demanding example is a set of reports, each realizable with any proper subset of the others, whose full combination fails. Even an exhaustive catalog of such restrictions for countably many positive reports can be implemented by a readout of **completely unrestricted bits**.

This bears on a single entry in the program's [stipulation register](../../candidates/sources/Candidate_Stipulation_State.csv), C-PRE-04, “Some nontrivial finite relational compatibility distinction exists”. It is provisional. We test one reading below. The definition, the chosen descriptions of a source and the experiments used to probe them are additional hypotheses. A theorem about these descriptions cannot decide every reading of the register.

## A precise reading

Choose names for coordinates. Each has a nonempty set of possible values. A source is a **nonempty** set $S$ of assignments, one value per coordinate. Remove unattained values from the alphabets. A finite request is a list of equalities of the form $x_i=v$. It is internally consistent when a name never receives two different values. A **finite restriction** occurs if some internally consistent finite request has all its values available separately but has no realization in $S$. Denote this property by $D(S)$. The presentation includes the coordinates. The phrase “at the source” has no unambiguous meaning until their role has been justified.

A full product has no such restriction. In an infinite product the converse can fail. Binary strings with only finitely many ones satisfy every finite consistent request. They omit the all-ones string.

**Witness lemma.** If $D(S)$ holds, there are two realizable requests on disjoint sets of names that cannot be realized together. Choose a forbidden consistent request of minimum size. It has at least two entries, since the source is nonempty and each value is available. Separate one equality from all the others. Both parts are realizable by minimality. Consistency makes their domains disjoint. Conversely such a pair gives a witness. See [the formal statements](lean/Primitive.lean), in particular `minimal_denial`, `two_pieces` and `obstruction`.

A report may declare success on any one of a finite list of consistent requests. The requests in a list are alternatives, also called certificates. Their meanings are fixed across joint tests. Joint success of any group means that one and the same assignment makes every report in the group true. This rules out a further veto by the joint detector. Different reports may inspect the same coordinates. No time order on the source, probability distribution or cost of a detector has been inferred.

## Countably many reports

**Theorem 1.** Let $K$ be a nonempty family of finite subsets of $\mathbb N$ closed under subsets. There is a full binary product and a finite list of certificates for each report $i$ such that

$$
F\in K \quad\Longleftrightarrow\quad
\text{the reports in }F\text{ can all succeed on the same input}.
$$

Each certificate for $i$ tests at most the first $i+1$ bits, with indices starting at zero. The lists need not have a common size bound. There is no hypothesis of an algorithm for deciding $K$.

**Proof.** Start with the empty accepted set. At index $i$, include $i$ just if input bit $i$ is one and its addition leaves the accepted set in $K$. Once included it stays. Report $i$ is whether $i$ was included. Its list consists of all accepted prefixes of length $i+1$, meaning those that include $i$ in this scan. They specify finitely many bit strings. This order is a way of defining Boolean functions.

If a finite group of reports succeeds, consider the accepted set just past its largest index. That set belongs to $K$, so its subset does too. The empty group is already covered. Conversely, put ones exactly on $F\in K$. Every requested addition is a subset of $F$ and hence succeeds. This proves both directions. The [Lean theorem](lean/Primitive.lean) `free_lists` constructs the lists, quantifies over **every** finite group and includes the absence of $D$ on the input.

**An exact comparison.** Take three positive reports, with every pair possible but the triple impossible. One description uses the three output bits as source coordinates and removes $111$. Another uses all eight inputs $x,y,z$ and gives reports $x,y,z\land\neg(x\land y)$. Both cover the same seven output strings. The second has no unavailable input. The restriction was moved into the last test. With many names the theorem performs the same operation on all finite positive groups at once.

There is established mathematics behind this construction. The infinite strings all of whose finite positive subsets belong to $K$ form a nonempty closed subset of Cantor space. The scan fixes every point of this subset, so it is a continuous retraction. Compare [Tserunyan, *Introduction to Descriptive Set Theory*, Lemma 2.10](https://sites.math.rutgers.edu/~ds2005/Anush%20DST%20lecture%20notes.pdf#page=9). For an arbitrary nonempty closed binary language one may instead keep each requested bit if the resulting prefix has an extension, and take the opposite bit otherwise. Closedness then puts the infinite output in that language. This last observation covers prescribed finite **signed** patterns taken from a common nonempty set of full records, using its closure. It does not turn an arbitrary collection of incompatible measurements into such records.

A response law can be relocated too if no restrictions on weights are imposed. In the three-bit example, split the mass on $110$ among both its preimages. All seven masses can be positive and all eight input weights can be positive. Product **availability** has never meant product **weights**.

## When a bound on each test changes the result

Choose reports $A_1,\ldots,A_n$ and $B_1,\ldots,B_n$, each individually possible, for which joint success is possible exactly when $i<j$ for $A_i,B_j$. The indices are experiment labels. Suppose every certificate for an $A$ uses at most $p$ equalities and every certificate for a $B$ at most $q$. Take $p,q\ge1$.

**Theorem 2.** On binary coordinates without $D$, the largest possible $n$ is

$$
\binom{p+q}{p}-1.
$$

There is no limit on the number of alternatives per report in this assertion. Each success needs some finite certificate even if its list is infinite.

**Upper bound.** Choose compatible certificates for each of the $n-1$ pairs $(A_i,B_{i+1})$. Add the pair consisting of the empty request and a certificate of $B_1$, and the pair consisting of a certificate of $A_n$ and the empty request. Number these pairs $0,\ldots,n$. The row certificate of pair $i$ conflicts with the column certificate of pair $k$ for every $i>k$, since $i\ge k+1$ and absence of $D$ would realize a consistent union. Here and below the symbols in a certificate must be separately available. Unattainable alternatives can be discarded.

Encode the row literal $x=v$ by the token $(x,v)$ and the column literal $x=w$ by $(x,1-w)$. Conflict is intersection. Pad the token sets to sizes $p,q$ with fresh private tokens. Within each chosen pair the sets are disjoint. In the stated strict lower triangle they intersect. This is the skew two-families inequality. For completeness, assign the finitely many tokens distinct real numbers $t$ and vectors $(1,t,\ldots,t^{p+q-1})$. Pair each row wedge with each column wedge by taking the determinant of their combined vectors in any fixed order. Repeated vectors give zeros below the diagonal. The Vandermonde formula makes every diagonal entry nonzero. Thus $n+1$ row wedges are independent in dimension $\binom{p+q}{p}$. Compare [Scott and Wilmer, Theorem 4.3 and the preceding discussion](https://people.maths.ox.ac.uk/scott/Papers/twofamilies.pdf#page=19).

**Attainment.** Allow length zero if either budget is zero. Build a left part with budgets $(p,q-1)$, a single pivot, and a right part with budgets $(p-1,q)$, using disjoint private coordinates within the parts. On a new bit give value zero to the left columns and the pivot column. Give value one to the pivot row and right rows. Leave other requests unchanged. The new clashes cover the pivot and precisely the required crossings between parts. The length plus one satisfies Pascal's recurrence with boundary value one. All reports use just one certificate. See also the related rectangle covering result of [Felsner and Ueckerdt](https://www.iam.fmph.uniba.sk/amuc/ojs/index.php/amuc/article/view/1179). Opposite orientations of a bit may give two rectangles. The token proof avoids assuming a single rectangle per name.

**Scope.** A length of 35 would force $D$ at $(p,q)=(3,4)$ only after the binary alphabet, widths and reporting rule had been justified. The proof challenges an entire class of sources, including those with hidden coordinates and multiple sufficient certificates. These conditions are not supplied by the observed pattern.

## Adverse cases and extent of the argument

**A larger alphabet.** With three values one can already attain

$$
L(p,q)=\sum_{h=1}^{\min(p,q)}2^h\binom ph\binom qh .
$$

Take three parts of lengths $L(p,q-1),L(p-1,q-1),L(p-1,q)$, separated by two pivot indices, in that order. Use independent recursive constructions inside them. Assign a fresh coordinate as follows. A dash means no requirement.

| Position | Left | First pivot | Middle | Second pivot | Right |
|---|---:|---:|---:|---:|---:|
| Row | — | 1 | 1 | 2 | 2 |
| Column | 0 | 0 | 1 | 1 | — |

Within the middle the added tests agree. Elsewhere the table rules out exactly the required combinations across different parts and at the two pivots. This uses the available widths. The length recurrence is the sum of the three sublengths plus two. Expanding both binomial coefficients by Pascal's rule gives the displayed formula with zero boundary. At $(3,4)$ it yields 128. It is an **attained length**.

**One literal per row, single certificates.** The first column must clash with every row. Thus at most $q$ names appear among rows. Three rows cannot use one name. The column indexed by the middle row would have to match the first and clash with the middle row. The column indexed by the last would need to match both of the first two. Even two such rows are impossible for binary values, since they need distinct values and the first column must clash with both. Hence the exact maxima in this case are $q$ for binary and $2q$ for unrestricted alphabets. This explains the checks by set partitions in [the replay](ReviewP1.md).

**Arbitrary values and alternatives together.** Use one coordinate taking values $0,\ldots,n$. Report $A_i$ requires $i$ and $B_j$ accepts any one of $0,\ldots,j-1$. Each certificate now has width one. All reports occur singly and every length is possible. This free rival keeps the maximum cost of an individual certificate fixed while allowing the number of alternatives to grow.

**Uncountably many settings.** Suppose the same order test holds over an uncountable linearly ordered set, with a finite list per report and without a uniform cost hypothesis. Even arbitrary value sets cannot then account for the test without $D$ in this language.

To see this, first bound a finite single-certificate table. For each name used on both sides let $r$ be the earliest row naming it and $c$ the latest column naming it. If $r\ge c$, assigning one row value and a different column value only adds conflicts where conflicts are required. If $r<c$, all participating rows before $c$ and columns after $r$ must agree, since they must agree respectively with column $c$ and row $r$. Keep this common value, assign a second value to the remaining rows, and a third to the remaining columns. No old conflict disappears and no required success is spoiled. The resulting three-value table has the same cross-pair pattern. Encode each row literal as one token and each column literal as the two tokens of the other values. The determinant proof gives
$n+1\le\binom{p+2q}{p}$. Reversing and interchanging the two lists gives the further bound $\binom{2p+q}{q}$.

For multiple certificates, some infinite subset has a common finite upper bound on the two list lengths and the widths, by countable pigeonhole. Pick a countable subset of those indices. Color each unordered pair by the positions of one pair of compatible certificates, taking the row from its smaller index. There are finitely many colors. An infinite monochromatic subset exists. Indeed, choose an index, keep an infinite set of the remaining indices with the same color to it, and iterate. Infinitely many chosen indices had the same retained color. Restrict to any number of them and sort in the original order. At every index take the two certificates in the indicated positions, choosing any existing one if an unused boundary position is absent. Every forward pair then succeeds. Every remaining pair clashes by absence of $D$. This contradicts the finite single-certificate bound. This argument uses the usual classical choice principles.

There really is a constrained presentation for this hypothesis. Include one binary coordinate per report and take as admissible the states with no forbidden cross-pair of ones. Single-bit reports suffice. On the other hand, if an unbounded list of certificates per report is allowed, a single unrestricted real value $x$ can implement $A_s$ by $x>s$ and $B_t$ by $x<t$ on the open unit interval. A free sequence of bits can supply $x$ by binary expansion. Both strict tests have a finite prefix that certifies each individual success, yet need not have a finite list covering all successes. This difference matters.

## Physical interpretation

The three-report example concerns simultaneous positive truth. An experimental context can change which observations are even defined. One must justify the existence of a common assignment before applying Theorem 1 to such records. Compare [Abramsky on relational models](https://arxiv.org/abs/1007.2754) and [Abramsky and Brandenburger on the obstruction to global sections](https://arxiv.org/abs/1102.0264). A mathematical incompatibility in an operational model does not by itself assign that incompatibility to a prephysical source.

For example, on the full table of four binary potential outcomes $a_0,a_1,b_0,b_1$, assign each table the weight $P(a_x,b_y\mid x,y)/4$ when settings $x,y$ are used. The four continuations sum to the required probability. Strict positivity leaves every table available. This deliberately gives up measurement independence. It is a control for an overly broad inference. It has no bearing on the validity of Bell tests under their causal and statistical assumptions. To use a joint observable argument, nonsignalling has to apply also to the proposed enlarged experiment, as in [Wolf, Pérez-García and Fernández](https://arxiv.org/abs/0905.2998).

No finite sample implies a zero population probability without added information. After zero hits in $N$ fixed independent Bernoulli trials with common probability $p$, the one-sided exact bound at confidence $1-\alpha$ has upper endpoint $1-\alpha^{1/N}$. A countable dense set of successful tests also does not establish the uncountable hypothesis by itself. Exact laws and physical regularity assumptions are additional inputs.

**Disposition.** Relative to calibrated binary tests of bounded width, a finite observation law can force a genuine witness. A countable catalog without control of the readout cannot. No premise so far warrants the binary calibration, the continuum of exact possibilities, or the assignment of the coordinates to a prephysical layer. C-PRE-04 remains open at that level. [Reproduction and scope](ReviewP1.md) gives the evidence and the remaining question.
