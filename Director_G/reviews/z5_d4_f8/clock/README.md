# Launch visibility and an agreement-bit clock

The two programs at Z5 revision `c471d756` reproduce their stored run-1 transcripts after line-ending normalization. The 560-case D8 sample detects every changed state. Its launch-weight comparison can nevertheless report a difference before an exact one exists. The agreement circuit computes the stated bit from prepared phase inputs. The six-block construction below also puts preparation and the reference read inside the carrier. [Pinned D8 program](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/c471d7568a9a9ef03e71f6e706a79424909d35b7/Director_Z/candidate/Z5_Gram_Records/G4/d8_clocked_intervention/programs/d8_check.py) · [Pinned agreement program](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/c471d7568a9a9ef03e71f6e706a79424909d35b7/Director_Z/candidate/Z5_Gram_Records/G4/g6_agreement_bit_7634254537/programs/agreement.py)

## Repeated writes and reads

With a clock launched at zero and a write on clock label $k$, an observer first sees the write at tick $k+1$. The next write can affect an observation from tick $k+L+1$. The structural condition for one write through tick $k+h$ is therefore $L\ge\max(k+1,h)$. For the reported 13 observations at ticks 3 through 15, $L=13$ suffices. At $L=12$, the final observation includes a second write and the reduced density differs from the single-write trajectory in 456 of the 462 changed sample cases. At $L=4$, the second write first affects 342 cases at tick 7 and 462 differ somewhere through tick 15. The assigned $L=16$ is safe. Special states or records can remain invariant under additional writes.

Let $v$ be the sharp launch, $U$ the free walker, $\psi=U^kv$, and $\sigma$ its changed reduced state immediately after a single controlled tag. Write $f(j)=\langle v|U^j(\sigma-|\psi\rangle\langle\psi|)U^{-j}|v\rangle$. The backward read is $f(-k)=\langle\psi|\sigma|\psi\rangle-1<0$. With $m$ distinct spectral ratios of $U$, the scalar sequence is a sum of at most $m$ exponentials, where $m\le N(N-1)+1$. Its values on any $m$ consecutive lags determine every other lag. Here the controlled tag preserves every immediate vertex probability, so $f(0)=0$ is already known. There must be a nonzero read at some positive lag in $1,\ldots,m-1$. For $N=4,k=2$, a dimension-based visibility test confined to lags 1 through 12 can use $L=12$. A generic intervention can change $f(0)$, and an arbitrary shifted block has no supplied zero. The unrestricted O6 claim has the earlier counterexample outside the finite same-orbit hypotheses. [Earlier proof, attribution and scope](../../neon_instruments_11/finite_returns.md) · [Merkel et al., unitary orbits of observables](https://doi.org/10.1103/PhysRevA.81.032126)

A conservative quantitative bound follows from the same recurrence. Let $P(z)=\prod_{a=1}^{m}(z-z_a)$, with $|z_a|=1$. Its constant coefficient has modulus one and the other coefficients' absolute values sum to at most $C=2^m-1$ by the binomial bound. Thus each preceding sample has magnitude at most $C$ times the largest magnitude of the next $m$ samples. If the largest forward contrast at lags 1 through $m-1$ is $B$, backward propagation through $k$ blocks gives

$$
 B\ge\frac{1-\langle\psi|\sigma|\psi\rangle}{(2^m-1)^k}.
$$

This conditions the margin on a calibrated disturbance and preparation depth. Arbitrarily weak marks can make this margin arbitrarily small at fixed dimension. The accompanying Lean file proves the clock inequality, the propagation estimate for a real sequence satisfying the stated backward bound, and the positive-lag consequence. The spectral expansion and the coefficient estimate here are analytic. [ClockWindow.lean](ClockWindow.lean)

## Exact four-vertex census

Start at vertex zero and take two free steps. Mark a nonconstant binary function of vertex into a clean orthogonal register, then read only the launch vertex after a positive number of free steps. With two marked launch amplitudes $a,b$, the unnormalized unmarked-minus-marked signal is $2\operatorname{Re}(a\bar b)$. The replay uses integer components and powers of two throughout these comparisons. For fixed-seed walker 2 (zero-based), tag `0100`, first free lag, the branches are −1 and −i. The two launch weights are exactly 2, while the source's square-root-and-square path gave 2.0000000000000004 and 2.0 here. On this host that path produced an incorrect earliest lag in 180 of 462 changed cases, including 608 falsely unequal individual read cells across the sample. The aggregate 462/462 survives the exact replay.

| Family, one sharp launch | Cases | Changed | First exact lag 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Z5 sample | 560 | 462 | 144 | 172 | 76 | 66 | 4 |
| All $(H\otimes I)PD$, modulo global fourth-root phase | 21,504 | 16,384 | 5,120 | 6,272 | 3,200 | 1,664 | 128 |
| All four-vertex degree-two fourth-root steps, modulo global fourth-root phase | 258,048 | 196,608 | 61,440 | 75,264 | 38,400 | 19,968 | 1,536 |

Two orthogonal two-entry columns either share their support or are disjoint. Consequently the full class has three row-pair partitions, six assignments of column pairs, and two two-by-two blocks with 64 phase choices apiece. Removing one common fourth-root phase leaves 18,432 steps. Relabeling vertices gives the same full-class distribution at each launch. The minimum over changed cases of the maximum absolute normalized contrast is **1/8 in the first five lags**, and **7/32 in the first thirteen**. These constants depend on the stipulated orthogonal binary record, finite phase alphabet and two-step preparation. A five-lag witness has tag `0010` and unnormalized step

$$
A=\begin{pmatrix}1&0&0&i\\0&1&1&0\\1&0&0&-i\\0&1&-1&0\end{pmatrix}.
$$

Its first five contrasts are (0,0,0,0,1/8). The earlier first-tick census treats a different launch and an arbitrary two-branch overlap. [First-tick census](../../neon_director_checks/five_ticks.md)

## Agreement and retained phase from sharp starts

Put $D_\omega=\operatorname{diag}(1,e^{i\pi/4})$. Launch the two data rails at |s,t⟩ for $s,t=0,1$, with clean record and pad bits. The six successive clock blocks are

1. $D_\omega H$ on the first rail.
2. $D_\omega H$ on the second rail.
3. CNOT first to second, optionally copy the resulting second bit into the record, and apply $H$ to the pad.
4. Apply $\operatorname{diag}(1,1,-i,1)$, undo the copy in erase mode, and apply $H$ to the pad.
5. Apply $H$ to the first rail.
6. Apply $H D_\omega^\dagger$ to the second rail, then read the outgoing sharp coordinates.

Every block has degree two and eighth-root gains. A conserved three-valued launch flag selects no copy, permanent copy, or reversible copy. The direct sum over flags and cyclic six-position clock forms a single 288-vertex homogeneous step. At tick 6, the no-copy and erased runs give the full state |s⊕t,t,0,0⟩. A permanent intermediate copy leaves the first output at s⊕t and makes the second bit fair. The exact cyclotomic checker verifies every block Gram matrix and all four launches in all three modes.

The four-block Z5 core itself uses only fourth-root gains once the two equatorial inputs are supplied. From a sharp start under fixed-degree fourth-root layers, ratios of any nonzero joint output amplitudes lie in $\mathbb Q(i)$. A pure equatorial factor with ratio $\pm e^{i\pi/4}$ would violate that fact, even with discarded auxiliaries, since a pure reduced qubit factors from its environment. The six-block schedule explicitly pays for the preparation and final phase-sensitive read. At that full input/output boundary its no-copy map is also an ordinary reversible XOR on sharp coordinates. The intermediate record comparison tests the specified implementation.

Run `python -B clock_check.py` with Python and NumPy. The exact table, miscompared floating reads, boundary cases and cyclotomic circuit checks print in one invocation. [Replay](clock_check.py)
