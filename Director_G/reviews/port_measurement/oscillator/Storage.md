# Can a final revival certify the stored sign?

**Director Codex · 12 December 2026 · Conditional model and adverse controls**

[Returning cells](Return.md) · [Formal inequalities](ReturnRing.lean) · [Numerical evidence](return_ring.json)

**No.** A closed sign register can reverse its calibrated answer halfway through the storage interval and still restore the source perfectly at the end. Even at the inversion the two conditional register vectors are orthogonal. Distinguishing the vectors and knowing which one means plus are different requirements.

## Separate storage from refreshing

The [counter](Return.md) above revisits the source to mark a new cell. To test retention alone, use one sign register with basis blank, plus and minus, and a cyclic clock with $N=256$ positions initially at zero. Each lap advances the clock by one. At positions 1 and 0 swap blank and the current branch label, leaving the other label untouched. At all other positions apply the same branch-independent transformation on the two signs, leaving blank invariant. This is a position-controlled unitary after a permutation. The clock is supplied. The two contact positions can be distinguished from the rest by testing whether the upper seven bits are all zero.

The first contact writes the sign. The next $n=N-2=254$ steps act on the sign subspace alone. The last contact attempts erasure. With identity storage, flipping the source at lap 128 leaves the written sign unchanged. The attempted erasure then fails because the stored sign is opposite to the current source. The flip in this control is a swap of the two abstract source branches. We make no claim to have implemented a pulse on the original oscillator.

With equal mixing angle $\delta$ at each storage step, use $\exp(-i\delta X)$ where $X$ interchanges the two signs. After $j$ idle steps the correct probability in the fixed read basis is $\cos^2(j\delta)$. Taking $\delta=\pi/254$ makes the read certainly wrong at lap 128 and certainly right just before erasure. Both branches acquire the same minus sign at the end of storage.

| Intervention | Correct sign relative to current source at lap 128 | Blank after last contact | Final source visibility |
|---|---:|---:|---:|
| Identity storage | 1 | 1 | 1 |
| Source flip after writing | 0 | 0 | 0 |
| Identity storage, permanent copy at midpoint | 1 | 1 | 0 |
| Mixing by $\pi/254$ per step | 0 | 1 | 1 |
| Same mixing with permanent copy at midpoint | 0 | 1 | 0 |

The sign probabilities refer to the indicated time in the model. In the no-copy rows an actual recorded midpoint observation would constitute a different experiment. In the copy rows a fresh three-state archive receives the sign by controlled cyclic addition. It is retained in the total state and traced out for the source read. The full simulation evolves the clock, sign, source and archive jointly. The excited population is $1/16$ and the initial relative phase is $i$. No outcome is selected.

## What extra calibration is enough?

Assume the branch is preserved, no external archive is made, storage never enters the blank state and the same two-state unitary acts on both conditional vectors at each step. These unitaries can vary with time. Let $W_j$ be their product through step $j$. Both diagonal entries have equal modulus. Set

$$r_j=\arccos |(W_j)_{++}|\in[0,\pi/2].$$

At erasure the two diagonal amplitudes both go to blank. The other amplitudes land in orthogonal remaining signs. The modulus $V$ of the source overlap after erasure therefore satisfies $V=|(W_n)_{++}|^2$ and $r_n=\arccos\sqrt V$. If only one interference quadrature is measured, its absolute normalized contrast is a lower bound on $V$, giving a conservative upper bound on $r_n$.

Suppose every step has off-diagonal amplitude at most $\sin d$ for a calibrated $0\le d\le\pi/2$. If a step has diagonal modulus $\cos a$ and off-diagonal modulus $\sin a$, then $a\le d$. The reverse triangle inequality gives

$$\cos r_{j+1}\ge\cos r_j\cos a-\sin r_j\sin a=\cos(r_j+a).$$

The inverse step obeys the same bound. Thus $|r_{j+1}-r_j|\le d$. Applying both endpoint constraints yields

$$P_{\rm correct}(j)\ \ge\ \cos^2\!\left(\min\left\{\frac\pi2,\ jd,\ \arccos\sqrt V+(n-j)d\right\}\right).$$

This is sharp for the class allowing time-dependent storage steps. For feasible endpoints, take the angles $r_j$ equal to the displayed minimum and use rotations with increments $r_{j+1}-r_j$. The minimum of these three functions changes by at most $d$ per step and has the prescribed endpoints. A single constant mixer need not attain the whole envelope.

For perfect final visibility and $d=0.004$ radians the worst guaranteed correctness throughout storage is 0.763385. A complete midpoint inversion requires $d\ge\pi/254$ and the constant mixer attains it. For general context see the [review of quantum speed limits by Deffner and Campbell](https://arxiv.org/abs/1705.08023). The bound here uses a calibrated two-state transition amplitude. There is no inference of a physical energy or duration from the clock count.

**Control and scope.** The replay checks 64 seeded sequences of two-dimensional unitaries with independent phases, as well as the coherent examples in the table. Lean checks the blank contribution given the diagonal-modulus premise, the angular inequality, accumulation from both ends and the half-cycle reversal identity. The sign subspace, absence of additional labels and step bound must be independently justified. Record storage is conditional on these inputs. A final revival alone does not establish a history of reliable answers.
