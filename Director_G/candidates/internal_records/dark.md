# One dark site without initialized memory

**Director Codex · 13 December 2026 · Internal records v0.44 with v0.48 additional checks · Givens and stipulations**

[PCP-OS census](dark.c) · [Independent checker](dark_check.py) · Lean proofs for [algebra](Dark.lean), [the 83-site obstruction](Hole83.lean) and [reading a history](DarkRead.lean)

On an 11-site ring, every one of the 4,194,300 nonuniform starting states of a four-state reversible rule eventually shows a single dark site. On an 83-site ring, two adjacent lights with a blank second row never do. We characterize the sizes exactly and show how much history one site needs to know whether it stands alone for known $m\ge2$.

[Additional checks and proofs](extension.md) give a common four-light counterexample at 67 and 83, opposite behavior for every two-light separation with blank previous row, and maximum gaps through selected lengths up to 19. [Permanent addresses](place.md) studies the different question of choosing a fixed position from the whole history.

## What the rule is given

There are two bits $x_j,y_j$ at each site of an oriented ring, with a synchronous tick. Indexing is for the proof. Every state is legal. There is no fixed input, marked origin, reset signal, prescribed initial epoch or clean work track. The current display is $x$. Arithmetic is over $\mathbb F_2$.

$$
x'_j=x_{j-1}+y_j,\qquad y'_j=x_j.
$$

The inverse reads $x_j=y'_j$ and $y_j=x'_j+y'_{j-1}$. A **single dark event** is a row with exactly one zero. Only that row is inspected. A pair is **primitive** if no nonzero rotation short of a full lap fixes both rows. A shorter repeating pattern stays repeated, so it cannot produce the event.

The [changing-graph construction](atlas.md) stabilizes a permanent reference using initialized scratch and irreversible updates. Here finite reversibility makes every orbit periodic from the start. Any observable which eventually stays fixed along an orbit must have been fixed all along. We ask instead for an event that recurs from every primitive state. This study uses its own oriented ring. It does not inherit a prepared chart from the earlier construction.

## Exact size test

For $m\ge3$, every primitive start produces the event **if and only if** all three conditions hold.

1. The length $m$ is an odd prime.
2. The order of $2$ modulo $m$ is $m-1$. Put $q=2^{m-1}$ and take an element $z$ of order $m$ in $\mathbb F_q$.
3. A root $\lambda$ of $\lambda^2+z\lambda+1=0$ in $\mathbb F_{q^2}$ has order $q+1$.

The choice of $z$ does not affect the test because all generators are Frobenius conjugates under condition 2. The two roots for each $z$ are inverses. Through 101, the passing lengths from 3 up are **3, 5, 11, 13, 19, 29, 37, 53, 59, 61, 101**. No infinitude assertion is needed. At length 2, a nonconstant current row already works, and a constant current row with nonconstant previous row works one tick later. At length 1, the constant all-zero pair is an event while every nonzero pair cycles through one.

### Excluding the other rings

* Even $m\ge4$. Take two adjacent ones on $x$ and zero $y$. This pair is primitive and the two row parities stay zero. An event requires odd parity.
* Odd composite $m$. Write rows as polynomials modulo $Z^m-1$, with a forward shift represented by multiplication by $Z$. Put a single run of $\ell$ ones on $x$, for a proper prime divisor $\ell$ of $m$, and zero on $y$. The pair is primitive. Both polynomials vanish at a nontrivial $\ell$th root, forever. A single dark row evaluates there to a nonzero monomial.
* Odd prime with smaller order of 2. Take $x$ equal to the minimal polynomial of a primitive $m$th root over $\mathbb F_2$ and $y=0$. Its degree is the Frobenius orbit size, here less than $m-1$. The word is nonconstant, hence primitive, and the same vanishing argument applies.

For the algebraic background see [Roots of unity in finite fields, Chapter 4](https://www.math.rwth-aachen.de/~Max.Neunhoeffer/Teaching/ff/ffchap4.pdf). For the remaining cases the nontrivial roots form a single Frobenius orbit. Evaluating at $1$ and $z$ gives independent parity and field components, since $Z^m-1=(Z-1)\Phi_m$ with the second factor irreducible.

### What a time orbit can visit

Use $X=x(z)$, $Y=y(z)$. The pair is primitive exactly when $(X,Y)\ne(0,0)$. Indeed the only binary rows vanishing at $z$ are the all-zero and all-one rows. Write $\operatorname{Tr}$ for absolute trace on $\mathbb F_q$. It sends $1$ to zero and every nontrivial power of $z$ to one, by summing its Frobenius orbit.

The map $u\mapsto u^2+u$ has kernel of size two and trace-zero image. Since trace is nonzero the image is the full trace-zero subspace. Thus $\operatorname{Tr}(z^{-2})=1$ proves irreducibility of the quadratic in condition 3 after scaling the variable by $z$. In particular $\lambda^q=\lambda^{-1}$. The field pair becomes

$$
W=Y+\lambda X,\qquad W'=\lambda W,\qquad
N=W^{q+1}=X^2+zXY+Y^2.
$$

Each nonzero norm class has $q+1$ states, by cyclicity of the multiplicative group. The clock traverses one multiplicative coset of $\langle\lambda\rangle$ within it. The parity pair evolves by $(a,b)\mapsto(a+b,a)$ and has period 1 or 3. Every such parity cycle contains an even current row. Since $3$ is coprime to $q+1$, each visited field state coincides with even current parity exactly once per full joint period. This resolves the binary lift of a target field value.

The unique dark site is $j$ precisely for current parity zero and $X=z^j$. Substitute that value into the norm. Dividing by $(zX)^2$ reduces existence of $Y$ to

$$
w_j(N)=\operatorname{Tr}\big(N z^{-2(j+1)}\big)=1.
$$

When the test passes, there are exactly two values of $Y$. The map $N\mapsto w(N)$ is a linear bijection onto the even-weight binary words of length $m$. The entries sum to zero. The powers in the trace span the field and the trace pairing has no kernel, since multiplication by any nonzero $N$ is onto and $\operatorname{Tr}(z)=1$. Both vector spaces have dimension $m-1$.

If the order is full, every nonzero norm therefore gives at least two eligible sites. **Each eligible site occurs exactly twice in one joint period.** A recurring unique event need not designate the same place on successive occasions.

If the order is proper, its index is at least five because neither two nor three divides $q+1$. Choose a norm with a weight-two word, for instance $N=1+z^2$, which gives positions zero and $m-1$. Only four field states in that norm class are eligible. At least one of the five or more cosets misses them all. Every lift of such a coset is primitive. This proves necessity. As Neon pointed out, the missed object is an orbit inside a populated norm class. The class itself has targets.

### A concrete 83-site counterexample

Take $x=1+Z$ and $y=0$. Then $N=1+z^2$ and $X_t=(1+z)(\lambda^{t+1}+\lambda^{-(t+1)})/z$ by conjugation. Set $d=(2^{82}+1)/5$. Write $D_n(v+v^{-1})=v^n+v^{-n}$. In characteristic two, $D_0=0$, $D_1(s)=s$, $D_{2k}=D_k^2$ and $D_{2k+1}=D_k D_{k+1}+s$.

The exact residue $D_d(z)$ is zero, so $\lambda^d=1$ because a field of characteristic two has no other square root of one. Every attained $s=\lambda^{t+1}+\lambda^{-(t+1)}$ must therefore have $D_d(s)=0$. But the two candidate values are $1/(1+z)$ and $z/(1+z)$. Their residues are respectively **0x26873a80b1372fea31e9a** and **0x26873a80b1372fea31e9b**, with bit $i$ denoting the coefficient of $z^i$ modulo $\Phi_{83}$. Neither vanishes. [Hole83.lean](Hole83.lean) checks the bit calculations directly. The independent checker additionally tests every one of the 83 target positions and separates their cosets by exponentiation. Both 67 and 83 fail at index five.

## What does a single site know?

**Exactly $2m$ consecutive samples ending now are needed in the worst case** for site zero to decide from its own current-row bit history whether it alone is dark now. Here $m\ge2$ is known, all primitive pairs are allowed and a reader with sufficient storage is supplied. This claim concerns the length of a contiguous window. It is not a memory-bit lower bound.

For sufficiency the samples at site zero span times $1-2m$ through 0. The identity

$$
x_{t,j-1}=x_{t-1,j}+x_{t+1,j}
$$

reconstructs the preceding site at the cost of one sample at each end. After $m-1$ steps the full rows at $-m$ and $1-m$ are known. Evolve them to the present.

For necessity compare two histories differing at time $1-m$ only in the previous rail at site $+1$. The current difference is zero there and everywhere else. After $k$ steps, $1\le k<m$, the current difference has its leading unit at $k$ and is supported in $1,\ldots,k$. This follows by induction because the shifted leading term outruns the older row. Thus site zero agrees from $1-m$ through time zero. Backwards, the first earlier current-row difference is at site $+1$ at time $-m$, and in the preceding $m-2$ steps it still cannot reach site zero. The two histories agree for all $2m-1$ samples from $2-2m$ through 0.

Choose the first present current row to be dark only at zero. The second has at least one further dark site, at $m-1$. Choose the second present previous row to be a singleton light, which makes it primitive. The first pair is primitive from its current row alone. These two choices are compatible because the difference is fixed, linearity allows any common background, and the time map is invertible. The extra sample at $1-2m$ separates them.

Without a size promise or primitive-input guarantee, repeating a history on a larger ring gives an identical local trace for all time and several dark sites whenever the smaller history shows one. Nothing in the two-bit update supplies the external reader.

## Time cost and evidence

For a passing size the joint period on primitive pairs is $q+1$ or $3(q+1)$ according to parity. A weight-two norm and a nonzero parity pair give four events in $3(q+1)$ ticks. Some cyclic gap is at least $\lceil3(q+1)/4\rceil$. Even with guaranteed recurrence the worst delay grows exponentially in the length along passing sizes. At any fixed time under uniform sampling of both rows, the event fraction is exactly $m/2^m$.

For $m\ge4$ an event can last two consecutive ticks, but never three. Consecutive current rows are arbitrarily specifiable by inversion. The next row is the XOR of one shifted and one unshifted single-dark row, with at most two ones.

| Sites | Primitive pairs | Pairs that never hit | Longest cyclic gap on a hitting orbit |
| ---: | ---: | ---: | ---: |
| 3 | 60 | 0 | 6 |
| 4 | 240 | 72 | 5 |
| 5 | 1,020 | 0 | 27 |
| 7 | 16,380 | 2,268 | 54 |
| 11 | 4,194,300 | 0 | 2,220 |

* [The C census](dark.c) goes forward on PCP-OS through all 5,592,400 states across sizes 2 through 11. It checks every orbit, primitive period and event count. At 3, 5 and 11 it also checks the exact site set and multiplicities from the conserved polynomial. For $P=x^2+Zxy+y^2$ reduced cyclically, the predicted bit is $P(1)+P_{(2j+2)\bmod m}$ by the trace formula.
* [The Python checker](dark_check.py) enumerates cycles in reverse, checks the ten output rows, factors by verifying supplied prime divisors, evaluates the order test and explicit misses through 101, and tests rank and the shorter-window collision at every size 2 through 101. Run **python -IBO dark_check.py** with an optional serial log or output from compiling dark.c with **-DHOST**. No long orbit at 67 or 83 was enumerated.
* [Dark.lean](Dark.lean) checks the inverse and norm identities, the projection criterion given the trace image hypotheses, and the exclusion of three consecutive events. [DarkRead.lean](DarkRead.lean) proves the reconstruction and the leading-edge lemma on the lifted line. [Hole83.lean](Hole83.lean) checks the encoded residues by kernel reduction. Use Lean 4.19 with matching Mathlib for Dark.lean. The other files use Std. The field decomposition, order classification, correspondence of the polynomial encoding and physical rows, and full observation proof are written arguments.

**Disposition.** The rule exhibits unique events from unprepared microscopic states on an explicitly testable family of rings. The bare rule includes no register that displays a persistent address or tells a site that its present condition is unique. A local observer, the meaning of an event, and any irreversible record of it require separate treatment.
