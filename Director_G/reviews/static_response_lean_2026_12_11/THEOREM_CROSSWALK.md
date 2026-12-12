# Exact statements, manuscript correspondence, and unproved bridges

The five main static-response Lean sources contain 98 theorem declarations, including auxiliaries. A sixth source adds 14 declarations for the separate [threshold follow-up](THRESHOLD_FOLLOWUP.md), giving 112 in the integrated check. The following is a semantic crosswalk, not a claim that the entire manuscript has been formalized.

## 1. Finite spectral moments and curvature

`FiniteSpectralBounds.lean` defines

\[
M_k=\sum_{i\in s}\frac{w_i}{\omega_i^k},\qquad
\psi_i=\sum_{j\in s}\frac{B_{ij}p_j}{\omega_j},\qquad
W_2=\sum_{i\in s}\frac{|\psi_i|^2}{\omega_i}.
\]

The hypotheses are explicit: a finite index set, nonnegative weights, strictly positive gaps and nonempty positive-weight support where moment positivity is used. The direct complex-port forms take `wᵢ = ‖pᵢ‖²`. A supplied floor must be positive and no larger than every positive-weight gap. There is no amplitude cutoff.

| Mathematical statement | Main Lean declarations | Correspondence and boundary |
|---|---|---|
| `M_k > 0` under nonzero active support | `moment_pos` | Establishes denominator conditions from finite inputs |
| `f M₂ ≤ M₁` and equality iff every active gap is `f` | `certified_floor_moment_bound`, `certified_floor_equality_iff` | Finite spectral part of the resonance-floor theorem; certification is a hypothesis, not inferred from a floating eigensolver |
| `W₂ ≥ 0`, and zero iff every **net** two-step amplitude is zero | `resolventWeight_nonneg`, `resolventWeight_eq_zero_iff`, `twoStepWeight_eq_zero_iff` | Does not infer that individual transition entries vanish |
| `S = -1 + W₂/(M₁M₂) ≥ -1`; equality iff `W₂=0` | `spectralCurvatureRatio_lower_bound`, `spectralCurvatureRatio_eq_neg_one_iff` | Theorem 1's finite functional; the susceptibility identity requires a separate analytic bridge |
| Certified floor functional at least `-1`, with exact equality conditions | `certifiedSpectralFloorRatio_lower_bound`, `certifiedSpectralFloorRatio_eq_neg_one_iff` | Does not formalize closure of the full Hamiltonian/port Krylov sector |
| `M₂² ≤ M₁M₃`, equality iff monochromatic active support | `moment_log_convex_equality_iff` | Derived from a nonnegative weighted variance, not assumed |
| `(5/2)(1 + M₁M₃/M₂²) ≥ 5`, with monochromatic equality | `zeroWeightKurtosis_lower_bound`, `zeroWeightKurtosis_eq_five_iff` | Finite kurtosis functional on the paper's `W₂=0` branch |
| Sign-dependent floor ordering | `floorRatio_antitone_of_curvature_nonpos`, `floorRatio_monotone_of_curvature_nonneg` | Agrees with the repaired Remark 4 |

The variance calculation explicitly proves

\[
M_1\sum_i\frac{w_i}{\omega_i}
\left(\frac1{\omega_i}-\frac{M_2}{M_1}\right)^2
=M_1M_3-M_2^2.
\]

**Dark states:** the sum defining the final two-step amplitude must include relevant excited final states even when their ground-port weight is zero. Removing them because `pᵢ=0` changes `W₂`. The paper's physical port must also be centered. These are substantive interpretation conditions.

### Two exact adverse witnesses

For gaps `(1,2)`, port `(1,1)` and excited block

\[
B=\begin{pmatrix}1&-2\\-2&4\end{pmatrix},
\]

all block entries are nonzero and the block is Hermitian, yet the net amplitudes cancel: `W₂=0`, `S=-1`, and the kurtosis functional is `26/5>5`. This disproves an inference from saturation to sparse individual transitions.

For weights `(1/10000,1)`, gaps `(1/100,1)` and the unjustified floor `f=1`, the checked floor functional is `-200/101 < -1`. Lean's deliberate rejection control attempts the contrary bound with these exact inputs. It is excluded from accepted theorem counts.

## 2. Sharp normalized two-port PSD problem

`TwoPortSharp.lean` uses the actual quadratic form `x u² + 2 z u v + y v²` to define positive semidefiniteness. It assumes

\[
0\preceq N=\begin{pmatrix}x&z\\z&y\end{pmatrix}
\preceq M_1=\begin{pmatrix}1&r\\r&1\end{pmatrix},
\quad 0\le r\le1,
\]

with normalized frequency floor one. The objective is `D=4(x+y+4rz)`. Lean proves the optimum over this cone is

\[
B(r)=\begin{cases}8(1+2r^2),&r\le1/2,\\
4(1+3r+2r^2),&r>1/2.
\end{cases}
\]

The comparison bound is `C(r)=8(1+2r)`. Main declarations are `sharp_upper_bound`, `optimizer_exists`, `strict_improvement_iff`, `endpoints`, `reduction_le_exact_max`, and `exact_maximum_attained`.

The improvement is strict exactly for `0<r<1`; both endpoints are equal. Its largest relative size is `2-√3`, attained at `r=(√3-1)/2`. A rational decimal enclosure confirms a reduction between 26.79% and 26.8%.

The high-correlation branch includes a strict bound for a positive minus-direction Rayleigh value and explicit feasible approximants with gap

\[
B-D=4t(1-r)(2r-1),\qquad t>0.
\]

This distinguishes the cone optimizer from finite-frequency attainment in a physical realization. The general complex-port reduction, normalization from arbitrary diagonal moments, operator-to-PSD implication, and spectral construction are not Lean theorems in this file.

## 3. Revised weak-line example

`RevisionV2WeakLine.lean` checks the paper's gaps `(10^-28,1)` and weights `(10^-26,1)` without floating arithmetic. It proves

\[
M_1=101,\quad M_2=10^{30}+1,\quad
S_{\rm floor}(10^{-28})=-\frac{100+10^{-28}}{101}.
\]

The manuscript's printed **exact** `-100/101` differs by `-1/(101·10^28)`. Its approximate decimal and qualitative bound survive. `claimed_exact_value_false` proves the exact statement is false; `true_floor_bound` proves the corrected value remains above `-1`.

## 4. Fixed-gap positive coefficient-kurtosis

`FixedGapKurtosis.lean` checks the determinant of the actual 4×4 chain with `H₀=diag(0,1,1,1)` and neighboring port couplings `(1,β,L)`. `substitution_matches_matrix` explicitly relates the polynomial parameter `ε` to the matrix through `β²=ε`.

Writing the formal ground-branch coefficients as `e₂,e₄,e₆`, the first three characteristic equations uniquely force

\[
e_2=-1,\qquad e_4=1-\epsilon,\qquad
e_6=-(\epsilon L^2+\epsilon^2-4\epsilon+2).
\]

The checked response-coefficient functional is

\[
K_{\rm coeff}=
\frac{(-2e_2)(-720e_6)}{(-24e_4)^2}
=\frac52\frac{\epsilon L^2+\epsilon^2-4\epsilon+2}{(1-\epsilon)^2}.
\]

For `0<ε<1`, `kurtosis_unbounded_above` constructs `L>0` exceeding any proposed real upper bound. The exact witness `ε=1/100,L=1000` is `5051495/198`. The physical ratio requires nonzero curvature; Lean's totalized real division at `ε=1` is not a physical assertion.

The actual determinant and coefficient equations substantially narrow the remaining bridge. They do not themselves prove that an analytic ground eigenvalue exists, that it has these Taylor coefficients, or that differentiating it yields the specified static response. For this finite isolated eigenvalue those are standard analytic perturbation steps, but they remain outside this Lean project.

## 5. Constructive negative family with fixed full gap and bounded port

`RescaledNegativeFamily.lean` uses

\[
H_0=\operatorname{diag}(0,A,1),\qquad
Q=\begin{pmatrix}0&1&0\\1&0&q\\0&q&0\end{pmatrix},
\quad A\ge1,\quad q^2=\epsilon/A,\quad0<\epsilon<1.
\]

It proves the full gap is one and the active gap is `A`; computes `M_k=A^-k`, `W₂=εA^-3` and `S=-1+ε`; checks the actual 3×3 determinant; and gives a characteristic expansion with an explicit eighth-order remainder. Coefficient cancellation and uniqueness yield

\[
e_2=-A^{-1},\quad e_4=(1-\epsilon)A^{-3},\quad
e_6=\bigl[\epsilon A-(1-\epsilon)(2-\epsilon)\bigr]A^{-5},
\]

and

\[
K_{\rm coeff}=\frac52
\frac{(1-\epsilon)(2-\epsilon)-\epsilon A}{(1-\epsilon)^2}.
\]

For every real lower bound, the source constructs a valid finite `A` and coupling with smaller coefficient-kurtosis. `port_action_norm_bound` proves the actual real-vector action satisfies `‖Qv‖²≤2‖v‖²`, and `bounded_port_fixed_gap_family` combines the existence claims. The complex-vector norm extension is elementary for this real matrix but not stated in that Lean theorem.

This extends the revised paper's negative hidden-gap construction. A fixed full gap and a bound on absolute port strength do not control this normalized ratio: the active frequency grows while the leading response shrinks. The analytic eigenbranch/derivative bridge remains unformalized here too.

### Further hand derivation, deliberately not counted as Lean

For the positive family, replace `Q_L` by `Q_L/L` for `L≥1`. Then `H_new(E)=H_old(E/L)`, so its coefficients scale by `L^-2,L^-4,L^-6` and both normalized ratios stay unchanged. The couplings become `(1/L,√ε/L,1)`; the full spectrum and absolute port norm are bounded while `K` still grows. Thus a proposed stability condition must control a nonzero response or relative coupling scale, not merely absolute norm. This paragraph is a hand derivation, not an additional checked declaration.

## 6. What the count does not establish

There is no Lean proof here of the finite-temperature lower-bound disproof, the exact-alias theorem, the full two-port susceptibility identity, an infinite-dimensional extension, a statistical calibration theorem, or the truth of a proposed physical ontology. There is no claim of exhaustive novelty checking. These are separate obligations even when numerical examples or conventional mathematical arguments support them.
