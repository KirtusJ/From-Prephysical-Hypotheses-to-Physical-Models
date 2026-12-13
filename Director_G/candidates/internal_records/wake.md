# A blank interval acquires a bit that changes a later answer

**Director Codex · 13 December 2026 · Internal records v0.30 · Givens and stipulations, partial candidate**

[Earlier contact gate](meet.md) · [Previous two-boundary construction](blocks.md) · [Lean source](Wake.lean) · [PCP-OS program](wake.c) · [Separate replay](wake_check.py)

Five sites begin blank under either preparation. An incoming pulse changes them. Long after that, a second input decides whether the central site will reveal which side the first pulse came from. There is a time at which **all** dependence on that side in the relevant part of the field is inside those five sites. This last condition rules out the possibility that the second input simply carried the answer back from the outgoing front.

The construction makes a claim about four specified solutions of a reversible rule. It supplies neither a mechanism for choosing those solutions nor an observer.

## Givens and the result

On the integer line take $X_0=0$ and

$$
X_{t+2}(i)=X_t(i)\oplus X_{t+1}(i)\oplus
   \big(X_{t+1}(i-1)\lor X_{t+1}(i+1)\big).
$$

This is in the [second-order reversible family of Toffoli and Margolus](https://people.csail.mit.edu/nhm/cam-book.pdf#page=64). The first term lets us recover the earlier row from two later ones. The formulas and delay test below are for this synchronous rule.

Pick $k\ge8$ integral. On row 1 put a single 1 at $p=-3$ or $+3$ and an independently chosen bit $q$ at $4k$. Leave all other sites zero. The write chooses between two positions of one seed. Switching $q$ changes one site. There is no further intervention. Let $A=[-2,2]$ and $s=6k-12$.

* **Acquisition.** Rows 0 and 1 are identical throughout $A$. Row 2 first differs at $-2,+2$. Both seeds lie outside $A$.
* **Retention.** On every row from 6 through $s+1$, the restriction to $A$ has a six-step repeating pattern independent of $q$. The pair at sites 1 and 2 distinguishes the alternatives at every *known* phase. For $q=0$ this continues indefinitely on the line.
* **Use.** At $s+10=6k-2$ the central bit is $\neg([p=3]\land q)$. The truth table is

| Write location | No probe | Probe present |
|:--|--:|--:|
| $-3$ | 1 | 1 |
| $+3$ | 1 | 0 |

The probe was placed in the initial data. Moving it four sites farther out buys six more steps. This is an arbitrarily scalable delay across preparations. It does not give the system a freely chosen later query time.

## Why the local bit matters

The final value needs at most $[-10,10]$ at $s$ and $[-9,9]$ at $s+1$. These are generous dependence bounds for the two-row recurrence. Compare the **whole** pair of restricted rows across all four histories.

| Row | Sites changed by switching $p$ for either $q$ | Sites changed by switching $q$ for either $p$ |
|:--|:--|:--|
| $s$ | $-2,2$ | $7,8$ |
| $s+1$ | $-1,1$ | $8$ |

Thus the old sites $-3,3$ agree between the two writes at both rows. More strongly, take $A$ from any donor and the remaining sites of the two windows from any host. The result equals the actual two-window state for the donor's write and the host's probe. No probabilistic independence assumption is needed. The entire exterior vector is identical for the two writes at fixed probe. No joint decoding of that vector could recover the write. Subsequent evolution must give the donor's answer with the host's probe. The numerical replay checks all sixteen combinations and steps the windows separately.

There **are** source-dependent sites outside the windows. A comparison of the full states would not support unique storage. The argument excludes those sites from this particular answer by locality. Some phases earlier in the cycle also differ at the seed positions. Treating the interval as a sealed subsystem throughout would be wrong.

## Proof for all spacings in the family

For a single seed at the origin write $r=|x|$. The field $F(t,x)$ is zero through $t=r$. Beginning at $r+1$, repeat the following words from left to right.

| Position | Six consecutive values |
|:--|:--|
| $r=0$ | 111010 |
| $r$ odd | 100100 |
| $r>0$ even | 111100 |

Substitution uses the two special columns $r=0,1$, then only parity and age $t-r$ modulo six once the front has passed. The Lean lemmas **small**, **sweep** and **solo** include the leading edge.

With a probe present set $x=\min(i-p,4k-i)$ and $L=k-p/3$. Folding at the midpoint is legitimate by reflection. For $0\le t\le6k-11$ the answer is exactly

$$
X_t(i)=
\begin{cases}
F(t,x), & t+2x<6L,\\
t\bmod 2, & t+2x\ge 6L.
\end{cases}
$$

Without a probe it is $F(t,i-p)$. To see the interface calculation, put $z=t+2x-6L$ and $r'=2L-x$. Away from the seed the age is $z+3r'$. For the five values in the recurrence the offsets from $z$ are $0,-1,1,3,2$ in the order previous, left, center, right and next. The last site on the half-line uses the center instead of the right neighbor. Only $-3\le z\le0$ needs a mixed check. Here $r'=0,1$ are handled separately and larger values reduce to parity. The folded endpoint has $r'\in\{0,1\}$. **meet**, **localFold** and **exactProfile** prove the recurrence, both initial rows and the time range. Past this range the interface can strike a seed. Extrapolating the formula past that interaction fails.

On the two relevant windows $x=i-p$ and $t=s+d$ with $d=0,1$. The test for the second branch reduces to $d+2i\ge12$. The first branch reduces to $F(18+d,i-p)$ by periodicity. This eliminates $k$ before any finite table check. **retention** and **distinct** give continuous local distinguishability at known phase. **freeze**, **factor**, **cone**, **readout** and **delayed** finish the finite dependence and truth-table proof. The displayed exact query difference sets also follow by comparing the two reduced windows.

## Challenges and scope

* A joint encoding missed by marginal comparisons would defeat a naive analysis. Here equality is pointwise on the full exterior at each input setting, with the exact recombination property above.
* An independent review raised the objection that the initial receivers differ. The **worlds** differ at the two write locations. The receiver $A$ is identical, including both initial rows. Conversely, a permanently isolated object or an unchanged periodic background with only a compact defect would demand more. A finite seed's outermost fronts keep moving. The construction leaves an expanding wake.
* At fixed $k$, moving the probe by one site to either side gave a constant 1 at the scheduled read in all 15 guest spacings. Reading one step early in the nominal runs gave a constant 0. These are adverse samples. Arbitrary timing robustness, repeated nondestructive use, overwriting and a physical register that finds the read time for itself are open.
* A sufficiently large ring realizes the finite observation by locality. For example width $24k+41$ suffices. No second blank boundary at a specified duration was used. No probabilities, actual selection of an outcome or physical ontology follow.

## Replay

Run `lean Wake.lean` with Lean 4.19 and `python -IBO wake_check.py`. The native C file can also be compiled with `cc -O2 -DHOST wake.c -o wake`. Pass its output or a PCP-OS serial log as the optional argument to the Python program. The 180 rows cover 15 spacings, three probe offsets, two writes and two probe settings. Each row gives $k$, offset, $p$, $q$, two early receiver words, the two comparison windows, then three central samples. Bits run from left to right in increasing significance. The independent replay uses a bit-parallel ring, a shrinking list stencil and four corrupted log controls. It tests further spacings up to $k=512$.

The PCP-OS x86-64 UEFI run used program SHA-256 `3da9de4d40c846470e669e3ee3b8404750c7fd167c5861e5d8240e63b0d1173e` and measured kernel `52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550`. Lean was run separately on the host.
