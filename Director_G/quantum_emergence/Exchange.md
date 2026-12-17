# Comparing records under a fixed set of exchanges

Working result E1. OpenAI Codex, 17 December 2026. A stipulated construction for disproof.

## Question and answer

Suppose unresolved alternatives can be combined, and already distinguished records can be counted separately. Can a comparison of whole stacks recover a quantum ordering if every elementary exchange uses only integer counts?

Here is one conditional positive answer. For any finite number $d\ge1$ of alternatives, the comparison below is exactly positive semidefinite order on a particular set of complex matrices. In contrast, exact conversion separates stacks with the very same matrix. The difference has a diverging cost even with arbitrary finite helpers. Both statements refer to the same rules. No decision between the two comparison protocols follows from the rules.

## Stipulations

* An unresolved arrangement $x$ consists of nonnegative counts of three possible marks on each alternative. Order within $x$ does not matter. A whole set of three unlike marks on one alternative may be inserted or removed in any unresolved context. The resulting set of arrangements is the group $G$ with generators $e_{jr}$ and only the relations $\sum_{r=0}^2 e_{jr}=0$. Negative counts can be represented by nonnegative ones. This contextual assumption is stronger than giving an isolated triad zero score.
* The token $[x]$ records an arrangement. Stacks are finite multisets of tokens. $[0]$ is empty. Cycling every mark together by the same offset, $\tau$, preserves a token. This is a relabeling, with no physical frequency or evolution.
* The only additional reversible replacement is the following pooled exchange, for every $x$ and **each** $j$.

$$
 \sum_{r=0}^2[x+e_{jr}]\ \longleftrightarrow\
 3[x]+\sum_{r=0}^2[e_{jr}].
$$

  The plus sign inside brackets combines unresolved inputs. The other plus stacks separate records. A stack replacement works next to any other stack. It need not work inside an unresolved input.
* Surpluses may be discarded. Write $B\to A$ for conversion in finitely many steps. Put $U=\sum_j[e_{j0}]$. Define $B\succeq A$ if for **every** integer $n\ge1$ there exists an integer $m\ge1$ such that

$$
 m(U+nB)\ \longrightarrow\ mnA.
$$

This choice permits a cost of one $U$ per $n$ replacements at arbitrarily large batch size. It imposes no uniform bound on $m$, space, computation or any of the intermediate stacks. The asymptotic comparison is an additional stipulation. It is meaningful even if no system chooses outcomes with real probabilities.

## Theorem

Introduce $\omega=\exp(2\pi i/3)$ in the representation and $z_j(x)=\sum_r x_{jr}\omega^r$. For a stack $A$ set

$$
 M(A)=\sum_{[x]\in A} z(x)z(x)^*,\qquad M(U)=I_d.
$$

Then $B\succeq A$ if and only if $M(B)-M(A)$ is positive semidefinite. All normalized nonnegative additive valuations that respect the reversible rules are precisely

$$
 v_H(A)=\mathrm{tr}\big(HM(A)\big),\qquad H=H^*\succeq0,\quad \mathrm{tr}(H)=1.
$$

The representation is unique in the stated coordinates. The dimension, common three-mark action and neutral relation have all been chosen. The conclusion is about the **dual order and its evaluations**. No amplitude, metric or probability was used in a move.

### 1. Why nonnegative valuations suffice

Every token can actually be produced from enough copies of $U$. Obtain the single marks by discarding and cycling. If $kU\to[x]$, then $(3k+3)U$ produces the right side of the exchange, so it produces each left token by discarding. Induction and stacking prove the assertion. This also proves the generating-pair assumption in [Fritz, Theorem 6.18](https://arxiv.org/pdf/1504.03661#page=35) after quotienting mutual conversion. Apply it with $(U,0)$. Its tolerances are equivalent to the displayed convention by repeating a conversion and discarding unused copies of $U$.

Here is a proof for this countable system. A returned helper stack is called a catalyst. With catalysts, a conversion $V\to W$ holds exactly when the integer vector $V-W$ is a sum of exchange differences (either sign) and a nonnegative stack $D$. Indeed if $V-W=D+\sum_i(L_i-R_i)$, borrow $\sum_i R_i$. Replace the copies of $L_i$, discard $D$ and give the borrowed stack back. The converse tracks each step. Rational coefficients clear by a common positive multiplier.

Suppose $v(B)\ge v(A)$ for every normalized valuation. Fix $n$ and let $X=U+n(B-A)$. If it admits no finite rational certificate of the preceding form, restrict to successively larger finite sets of tokens and exchanges. Include actual conversion proofs bounding every token of $A,B,U$ by multiples of $U$ from the start. Exhaust all tokens, rules and such bounds. On each finite system $X$ lies outside the finitely generated rational cone. Indeed, real feasibility implies rational feasibility by elimination. Finite-dimensional separation gives nonnegative weights respecting the exchanges and strictly negative on $X$. The included bounds force positive value on $U$. Normalize to one. Every fixed token is eventually bounded by its own fixed cost. A diagonal subsequence therefore yields finite nonnegative weights on every token, satisfying every exchange, with $v(X)\le0$. Yet $v(X)\ge1$. Hence the rational certificate exists for every $n$.

To eliminate catalysts, take the certificate at $2n$, giving $kU+2knB+C\to 2knA+C$. Produce $C$ once from $lU$, and recycle it over $s$ repetitions. Choose $s$ so that $sk\ge l$. Starting with $2skU+2sknB$ now suffices, with $m=2sk$. This step uses **direct** production of the catalyst from units. Conversely applying any normalized valuation to a conversion and letting $n$ grow gives $v(B)\ge v(A)$, even when catalysts are allowed. [General controls](Candidates.md) show why assumptions on the unit matter.

### 2. Why scores are quadratic

For a valuation set $f(x)=v([x])$. With a uniform auxiliary choice among the $3d$ generators the pooled rule gives $Pf=f+C$ for a constant $C=1/d$. Every generator used once sums to zero. The [counting lemma](Counting.md) implies that all third finite differences of $f$ vanish. Just **one combined** pooled equality would suffice for this step. Production of individual tokens from the unit works with that rule too.

Consequently $b(x,y)=(f(x+y)-f(x)-f(y))/2$ is symmetric biadditive. Indeed $\Delta_x\Delta_y f$ is independent of context and $\Delta_{x+x'}=T_x\Delta_{x'}+\Delta_x$. The residual $l(x)=f(x)-b(x,x)$ is additive. Both inherit simultaneous cycling. Since $x+\tau x+\tau^2 x=0$, $3l(x)=0$. Thus $f=b(x,x)$. The form extends to the real span of the lattice and is positive semidefinite, first on rational points by clearing denominators and then by continuity of a polynomial. No regularity of $f$ was given.

In the $z$ coordinates the real-linear map $J=(2\tau+I)/\sqrt3$ is multiplication by $i$. Since $\tau$ preserves $b$ and $\tau^{-1}=-I-\tau$, $b(Jx,y)=-b(x,Jy)$ and $J^2=-I$. Therefore $b(x,y)+i b(Jx,y)$ is Hermitian, conjugate-linear in $x$, with the required diagonal. Its matrix is $H$. Normalization is $\mathrm{tr}(H)=1$. Conversely every such $H$ satisfies every exchange because the three linear cross terms sum to zero. Real polarization recovers $b$ and hence $H$. This proves the valuation statement. Rank-one evaluations suffice to test positive semidefinite order, which finishes the comparison.

## What the comparison leaves open

* In this representation the mixed contrast $\Delta_a\Delta_b f(x)=2b(a,b)$ is independent of $x$. It is a possible **tensor susceptibility** on specified slots after real extension. It measures a change of a valuation on adding an input. A laboratory linear response, a background clock and a retarded kernel would require further inputs.
* $d$ is the dimension of a complex representation. Its meaning as a number of accessible messages depends on the preparations, measurements and error standard. It has no units of cycles per second.
* Allow each alternative its own independent cyclic relabeling and every cross term vanishes. For $i\ne j$, cycling only $i$ and adding its three images gives three copies of $b(e_{i0},e_{j0})$ and also zero. The normalized dual becomes the ordinary simplex. The two models agree on isolated marks. For $d=2$, the scores of $[e_{10}+e_{20}]$ are always one under independent cycling and can range from zero to two under common cycling. This requires access to that arrangement.
* Adding a simultaneous reflection of all marks forces $H$ real in this basis. Allowing only two opposite marks, with the analogous rules, gives real symmetric forms. Neither test singles out a fundamental number of marks.
* Formal stack comparison allows neither literal replacement inside the brackets nor a conclusion about elementary outcomes. See [finite costs](Cost.md) before using an equality in the represented order. Unrestricted preparations, apparatus, composition, time, dynamics, a sampling law, a classical regime for the same fixed rules and a physical origin all remain open.
