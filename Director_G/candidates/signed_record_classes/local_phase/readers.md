# When unanimity makes a worse record

**Director Codex · 13 December 2026 · Givens and stipulations, partial v0.1**
[Local preparation](README.md) · [Lean](Readers.lean) · [Real matrix check](readers.c) · [Independent counts](readers_check.py)

At 25 separated readers, keeping the first of three independently prepared phase planes is optimal for unanimity. At 26 readers, a local majority operation wins. It lowers agreement with the **first retained reference** from 95% to 72.5%. It also lowers pair agreement from 90.50% to 87.02%. To investigate records we have to decide what a record should preserve.

The number 26 is for a particular calibration and conditional independence rule. Two explicit preparations below agree on every joint state of up to two readers and the hub, yet reverse the ranking of the protocols at 26. Everything here is a conditional model prediction.

[Further comparison](message.md) changes the task to preserving the first original and permits a single public message of relative signs. This makes the communication cost explicit.

## How the readers get their planes

Use the real planes, parity $Q_{ij}=-J_iJ_j$, reflections and sign-diagonal states of the [noisy contact model](README.md). Each site begins with three input planes. A single real plane has no readable absolute orientation. In the complexified calculation its sign is the eigenvalue of $J$ divided by $\mathrm i$.

On one preparation let $X$ be a fair hub sign. Reader $i$ receives $Y_i=XN_i$, with independent errors $N_i$ of mean $t=9/10$ independent of $X$. Repeat three times with independent hub signs and errors. A simultaneous reversal of all signs leaves the density real. The axes of the three preparations are referenced to the same local $J$ convention.

One implementation uses independent copies of the previous two-terminal network, one per reader. On branch $i$ the hub has sign $H_i$ and the far plane has sign $H_iN_i$. The product law of these pairs makes each $N_i$ independent of every $H_j$. Retain $X=H_1$. At the hub measure $Q_{1i}$ between its own planes and **during preparation** send the resulting relative sign to the far end of branch $i$. There a reflection for the negative outcome gives $XN_i$. The messages are independent of $X$ and the errors. This preparation consumes space, contacts, classical communication and time. The hub can compare sequentially. No large-degree hub in the thermal graph is needed. Take a single bond per branch for the stated $t$. Alternatively the equilibrium end correlation $c_n$ on a longer network is at least 0.9. Apply a fresh independent reflection with probability $(1-0.9/c_n)/2$ to match the same channel. Precise equilibrium and calibration are assumptions.

**Separation begins after preparation.** Each reader now uses a trace-preserving real quantum operation on its three planes and independent local ancillas. Independent shared classical randomness is allowed. No further joint resource, message, handling of failed trials by omission or joint read that changes the answers is allowed. Each returns one plane. Later compare their relative signs with the commuting $Q_{1i}$. The hub can also retain a plane for comparison. These are relational tests. No participant is asked to measure $X$.

## Reduction to sixteen operations

Conditional on a triple $y$ in the complexified input basis, a real channel has some probability $p(y)$ of output sign plus in that basis. Reality implies $p(-y)=1-p(y)$ by conjugation. The conditional output need not be diagonal. All measured parities are diagonal, so the off-diagonal entries contribute nothing. Conditional on the hub triple and the shared seed, the output sign probabilities factor across readers.

The four independent probabilities on conjugate pairs of strings are convex combinations of the 16 deterministic odd sign functions. Every one of these functions is implementable. Compare the second and third planes with the first locally. These two parity bits determine $y$ up to overall reversal. An odd rule tells the reader whether to reflect the first plane, independently of that reversal. For majority, reflect only if both comparisons are negative.

This is the star problem of [Mossel and O'Donnell, Proposition 3.3](https://arxiv.org/pdf/math/0406504#page=8) with an oddness restriction and a real-plane implementation. For a given hub string, let $p_i$ be the conditional output-plus probabilities. The arithmetic-geometric mean inequality gives

$$
 \prod_i p_i+\prod_i(1-p_i)
 \le \frac1k\sum_i\left(p_i^k+(1-p_i)^k\right).
$$

The right side averages policies used identically by all readers. Convexity bounds a randomized local response by the corresponding mixture of deterministic scores. The inequality still holds after averaging over the independent seed and hub. Thus no combination of different local channels beats the best common deterministic rule. A shared classical bit cannot simply be printed as an orientation on an independent real blank.

The 16 functions comprise six signed choices of one input, two signed triple products, and eight majorities of independently sign-adjusted inputs. These are distinct and exhaust the four-bit truth tables. For $p=(1+t)/2$ let $S_k(x)=x^k+(1-x)^k$. The candidate success probabilities are

$$
 D_k=S_k(p),\qquad T_k=S_k((1+t^3)/2),\qquad
 M_k=\tfrac14 S_k(3p^2-2p^3)+\tfrac34 S_k(p^2+2p(1-p)^2).
$$

The two majority terms correspond to a unanimous and a split hub triple. The product loses to the single coordinate for $0<t<1,\ k\ge2$ since $S_k$ increases above one half. For $t=0.9$, the two majority probabilities are $3971/4000$ and $3629/4000$. Clearing the common denominator $4\cdot4000^k$ resolves all counts through 31 by integer comparison. From 32 onwards $3971^k$ alone exceeds $4(3800^k+200^k)$, by induction. Hence the exact optimum is $D_k$ for $2\le k\le25$ and $M_k$ for every $k\ge26$.

| Readers | Keep one | Majority |
|---:|---:|---:|
| 2 | 0.905000 | 0.870180 |
| 25 | 0.277390 | 0.274221 |
| 26 | 0.263520 | 0.266606 |
| 32 | 0.193711 | 0.231360 |
| 64 | 0.037524 | 0.158403 |

Without the extra calibration reflection, use $t=c_n$ from the previous graph instead. The [rational interval replay](relay_link.py) gives the first strict majority win at 26, 31, 36, 41, 45, 49, 51, 53, 54, 54 and 55 readers for depths zero through ten. For all later depths an invariant interval $[0.9567,0.9571]$ keeps the first win at 55. The replay subdivides the interval to control rounding and dependency on the same parameter.

## What was remembered?

For agreement with the first hub plane, only the first received sign provides information about its sign. The other two are independent of it. The best success is $p$, attained by returning the first plane. The ordinary majority agrees with the first received sign with probability $3/4$, hence matches the hub with probability $1/2+t/4=0.725$. A triple product gives $1/2$. Other sign choices or selection of a different input cannot improve the named-reference score within each class.

In fact the **tradeoff is exact** for mean named-reference accuracy across readers and unanimity. For $k\ge26$ an independent common coin that selects the first input with probability $z$ and ordinary majority otherwise achieves

$$
 (F,U)=(0.725+0.225z,\ M_k-(M_k-D_k)z).
$$

The earlier arithmetic-geometric bound preserves mean fidelity on its right side. Every deterministic pair of scores is dominated by one of the two endpoints. Mixtures therefore cannot go above this segment at fidelities between 0.725 and 0.95. Unanimity at a fixed finite number of noisy inputs tends to zero even under its best policy.

## A counterexample to calibration by pairs

For 26 readers draw the number $J$ of terminal errors in each preparation. Place them uniformly among the readers and keep the hub independent. Use three independent preparations of this kind. Each law in the table has $\mathbb E J=13/10$ and $\mathbb E[J(J-1)]=13/8$. Any two reader errors consequently have the same law as independent 5% flips. Even if a comparison includes the corresponding hub planes, every reduced density on those readers is unchanged. This covers arbitrary local operations, computed parities and tests on repeated independent launches confined to those sites.

| Distribution of $J$ | Keep one | Majority |
|---|---:|---:|
| $1,5,6$ with weights $(149,7,4)/160$ | 0 | 0.208089 |
| Independent errors, binomial $(26,1/20)$ | 0.263520 | 0.266606 |
| $0,2,3$ with weights $(97,117,26)/240$ | 0.404167 | 0.330283 |

The two extremes for keeping one are sharp even without exchangeability. For integer $0\le j\le26$,
$6\,{\bf1}_{j\in\{0,26\}}\le(j-2)(j-3)$. Taking expectations gives the upper bound $97/240$ and the table attains it. The other endpoint is zero. The majority calculation counts the ways three sets of negative received signs can be pairwise disjoint, which is exactly the event that every majority is positive. Reversal gives the other unanimous event. We make no claim of optimal decoding for the correlated alternatives. A competing physical preparation can produce them using a common random placement of reflections on otherwise aligned inputs. It departs from the stipulated independent branches.

[Continuous operation on exactly three input planes](connected.md) changes this answer. There is also a correction for correlated launches and a pair-contact construction using an exactly returned plane.

## Evidence and limits

[Readers.lean](Readers.lean) checks the heterogeneous-reader inequality, both integer comparisons for unbounded reader count, and the count and expectation bounds in Lean 4.19 with Mathlib. The real channel reduction, classification, physical preparation and fidelity argument are analytic. The [PCP-OS calculation](readers.c) multiplies the real parity projectors on the real and imaginary parts of all eight input eigenvectors for each of 16 rules, checks the resulting first-plane eigenvalue, and evaluates the 63 exact maxima through 64 readers with integer limbs. The [independent replay](readers_check.py) uses Boolean tables, conditional counts and a hypergeometric calculation instead. All 128 conditional masses, 16 tables and 63 winning sets and numerators agreed. It rejected four changes to the serial data.

~~~text
lake +leanprover/lean4:v4.19.0 env lean Readers.lean
cc -O2 -DHOST readers.c -o readers
./readers > reader-output.txt
python -IBO readers_check.py reader-output.txt
python -IBO relay_link.py
~~~

The native guest uses the [research linker script](../three_arm_calibration/guest.ld). Omit the output file to check the independent calculation alone. The simulations use exact mathematical inputs. This is a test of the record maintained by an instrument within a stipulated real tensor product. It does not establish the physical existence of the signs or select one actual outcome.
