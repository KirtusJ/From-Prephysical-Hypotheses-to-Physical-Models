# Audit of the 17-page static-response revision

Review date: December 11, 2026, America/Vancouver; execution receipts use UTC. Research principal: Kirtus Justus. ACR is the protocol created by Kirtus Justus. This contribution uses source-bound mathematical, scientific, statistical and implementation review with parent readback.

## Disposition

**Retain the main finite mathematical results, incorporate the bounded implementation repairs, and correct the remaining scope and provenance statements before treating this revision as closed.** The claim that every substantive referee/audit item is resolved and regression-tested is false for the supplied bytes. That verdict does not mean the paper's central finite bounds or its reported real thermal survey have failed.

The current basis is the supplied 17-page PDF SHA-256 `f39486349ee617553a702337a12f11ae0c7f206f26fae584f40a29c1d4114641` and source/replay ZIP SHA-256 `cb90d1c20deb3a9fd20e51b932dcb55f902164d89f7da007180a2e924b5c4a95`. Earlier findings retain their earlier input identities; a fixed version-1 defect is not silently charged to version 2.

## 1. Repairs that should receive full credit

The revised finite-temperature section expressly restricts its theorem to finite dimensions. Its zero-Curie condition is now basis independent, `Pλ Qc Pλ=0`, and the thermal moment sum excludes equal-energy pairs. The eigenstate decomposition states its simple-spectrum assumption. These changes address real scope problems.

The ground-state threshold ordering now distinguishes the sign of the curvature. The two-port matrix-bound improvement is strict only for interior correlation, with both endpoint equalities and the exact maximum relative reduction `2−√3`. The replacement weak-line test no longer uses an arbitrary `10^-24` amplitude cutoff. The source also includes the positive fixed-gap near-saturation family, a compact mathematical spin-shape family including the harmonic boundary, a finite negative-Kerr ground-state restriction, noise-scaling qualifications, boundary-calibration caveats, raw Monte Carlo trials, exact binomial intervals, dependency pins and LaTeX source.

The alleged missing square in the operator inequality was a text-extraction problem. The rendered earlier PDF and revised source contain `0≼R²≼R/ωmin` on the relevant active subspace. That criticism is withdrawn; it is not an unresolved mathematical defect.

## 2. What the fresh numerical replay supports

All five supplied programs completed under the supplied NumPy/SciPy/mpmath/Matplotlib pins in a separate environment. The host Python version was 3.12.16, whereas the producer described Python 3.11.2; this is not a bit-for-bit reconstruction of the producer's complete platform. Nevertheless, all 28 supplied statistical arrays were reproduced exactly, and the stored counts and Clopper–Pearson interval calculations were independently reconstructed. The numerical repair package preserves the original run separately from repaired runs.

### The corrected thermal minimum is supported

The full fourth logarithm coefficient is

\[
\ell_4=a_4-a_1a_3-\tfrac12a_2^2+a_1^2a_2-\tfrac14a_1^4.
\]

The revised real Curie survey correctly retains the odd-coefficient terms. A separate real-ball calculation, using all 120 exact binary64 inputs interpreted as rational values, proves the enclosure

\[
-6.255995038338907422<S_{48}<-6.255995038338907420.
\]

At 256-bit working precision, the intervals identify trial 48 as the unique minimum and classify precisely trials 45, 48 and 71 below `−1`; the other 117 are above it, with no unresolved classification. A diagonal Bernoulli control checks the full cumulant and deliberately detects omission of its odd terms. A transverse-spin control checks the closed formula.

The driver and all input/result intervals are in [numerical_evidence](numerical_evidence/). This is an Arb/FLINT enclosure of finite operations on the represented model, not a Lean proof and not a bound on uncertain physical measurements. “65 working digits” by itself is not an error certificate. The exact block-exponential identity should also be distinguished from floating evaluation of that identity.

### The repaired table remains supported at its stated scope

The complete repair replay preserves all 28 model × drive × statistic rejection counts in Table 2 and all 120 real thermal-survey values. Normalized-port evaluation changes 26 replay-03 kurtosis outputs, mainly in their last digits. The largest absolute change is the near-singular transmon charge-port value, from −1039785.1273393584 to −1039785.1274456207 (about 1.02×10^-10 relative). The displayed table rounding survives; numerical conditioning remains a material limit. Thus the following implementation failures do not require inventing changes to those observed counts. They show that the regression set did not cover the helpers' advertised input domains.

The harmonic boundary's observed `T_res` rejection rate is 6.9% (95% binomial interval about 5.8–8.1%), not zero. A confidence interval describes Monte Carlo uncertainty in that observed rate; it does not calibrate the statistical test. The paper already calls its chi-square reference approximate and uncalibrated at the boundary. The abstract should preserve that distinction instead of saying the boundary is simply “unrejected.”

## 3. Decisive failures against unchanged revision 2

### F1. The NumPy thermal helper does not support its advertised complex Hermitian domain

For `H₀=diag(0,1)`, inverse temperature one, and phase-equivalent ports `σx` and `σy`, the unchanged helper gives approximately `−0.32260622532306826` for `σx`, but zero for `σy`, with warnings about discarded imaginary parts. The complex-capable mpmath route gives the expected value for `σy`.

The mechanism is visible in `block_expm_thermal_general_np`: a real block array discards imaginary entries and the spectral moments use `Qnm²` rather than `|Qnm|²`. The repair uses complex-preserving arrays and absolute-square Hermitian weights. The real survey is unchanged. This failure concerns a helper's domain; it does not refute the finite thermal theorem or the zero-Curie four-level witness.

The peer review additionally checked ordered/simple-spectrum requirements and zero or undefined normalization. Unsupported cases must raise an explicit domain error rather than return a plausible ratio, NaN, or infinity. The repair intentionally does not claim support for degenerate thermal spectra.

### F2. Duplicate compact-grid points exclude a valid better spin fit

The revised compact family is mathematically well posed on its stated nonzero-data/nontrivial-grid domain. Its implementation concatenates grids that both include `p=0.99`. Choosing the first copy can produce a refinement interval ending at that same value, excluding the true minimizer immediately to its right.

On the stated 21 uniform nodes, exact noiseless spin curves with `q=100,110,125` have known parameter `p=q/(1+q)` and zero exact residual. The unchanged fitter returns residuals approximately `0.00058485`, `0.00602205`, and `0.01299708`; evaluating the known parameter gives residuals near `10^-16`.

The repair uses distinct sorted knots, distinct neighboring brackets, derivative-root refinement and explicit local-solver status. Failed optimizer attempts are recorded and not silently admitted as successful refinements. The exact-spin controls now recover numerical precision. This remains a numerical local search: it does not certify the global minimum on arbitrary inputs. SciPy's documentation explicitly describes these scalar methods as local minimizers [S2]. A feasible fitted residual is an upper bound on the true minimum; by itself it cannot certify rejection of every member of the family.

### F3. Nonzero residuals defeat the claimed extreme-gain robustness

Take the 21-point data

\[
y(u)=\alpha\left[\frac{2u}{\sqrt{1+4u^2}}+0.01\cos(3u)\right].
\]

For `α=1`, the unchanged routine gives descriptive residual about `0.0103996`. At `α=10^160`, every input remains finite, but reconstructing raw RSS by squaring the scale raises `OverflowError`. At `10^-160`, raw RSS enters the subnormal range. The supplied exact-fit gain checks miss this because their residual vanishes to floating precision.

The repair retains normalized residuals, computes `T_res` with noise expressed on the same scale, and gives raw RSS as a mantissa/exponent representation when a binary64 scalar cannot represent it. Zero response is reported as an explicit computational convention rather than silently extending the mathematical normalized-shape definition. Regression tests use nonzero residuals at all three gains.

### F4. Removing a cutoff does not turn an eigensolver estimate into a certificate

For the exactly represented matrix

\[
H=\begin{pmatrix}1&\varepsilon\\\varepsilon&1\end{pmatrix},
\qquad \varepsilon=3/2^{54},
\]

the exact gap is `2ε=3/2^53`. The tested floating eigensolver returns gap `2^-51`, which is **4/3 of the exact gap**. Another represented input gives an overestimate by 8/5. A much smaller off-diagonal entry is rounded to a computed zero gap.

The exact full Hamiltonian gap is a valid lower bound on an active frequency. A floating estimate of that gap need not be. The repair distinguishes an estimated numerical gap, an exactly checked lower bound for encoded diagonal data, and a caller-supplied external certificate whose truth remains conditional and must be bound to the intended model. A model fingerprint is not proof of a spectral inequality. The certified-floor theorem retains its mathematical hypothesis.

### F5. A trace-class Gibbs operator at one field does not license thermal derivatives

Section 6's finite-dimensional restriction is correct. Limitation 1 reintroduces the unsupported alternative “or `Tr exp(−βH₀)<∞`.” A convergent partition function at the evaluation field alone does not supply a finite Gibbs family on a neighborhood or justify its derivatives.

The [strengthened analytic counterexample](TraceClassCounterexample.md) has unique ground state, full ground gap one, nondegenerate pure-point spectrum, an `H₀`-bounded port, the zero-Curie block condition, finite zero-field port moments through fourth order, and finite positive thermal inverse moments of every fixed order. Its coupled excited transitions all have the same positive gap. Nonetheless its partition function is infinite at every sufficiently small nonzero field.

The construction uses tail energies `a_n=log(n+4)+6log log(n+4)` and blocks `diag(a_n,a_n+δ)` with port `a_n σx`. A fixed `δ∈(0,1/2)` is chosen outside the countable set of level differences. At zero field the trace behaves as `Σ1/[n(log n)^6]`. At nonzero field the lower branch is at most `(1−|E|)a_n+δ/2`, and the Gibbs tail dominates a divergent series with power `n^{−(1−|E|)}`. This is a hand-checked operator construction, not a Lean theorem or a numerical certificate of the generic δ.

The clean repair is to retain Section 6's finite-dimensional scope. A substantive infinite-dimensional extension needs additional neighborhood trace and differentiation hypotheses. It should be proved separately, not obtained by changing one parenthesis.

### F6. A small exact-value statement is false

The revised weak-line example has `M₁=101` and `M₂=10^30+1`. The checked exact value is

\[
S_{\rm floor}(10^{-28})=-\frac{100+10^{-28}}{101},
\]

not exactly `−100/101`. The difference is `−1/(101·10^28)`. This is an exact-arithmetic correction with no change to the displayed approximate decimal or scientific inequality. The Lean file proves both the corrected value and the falsity of the printed equality.

### F7. Documentary and numerical-domain qualifications remain

The provided claim crosswalk contains 19 missing top-level JSON-key references among 23 occurrences checked as written. This is a navigational/provenance failure, not evidence that the corresponding calculation was absent. Figure 2B now uses the actual table data, but other panels retain analytic or hardcoded content; “every panel is JSON-driven” is too broad. Table 2 prints confidence intervals; the corresponding bar figure does not display them.

The abstract's strict “>99.8%” conflicts with a displayed row of 99.8%. The conclusion's “only when” claim about reaching saturation is stronger than the explicitly qualified heuristic supported by the examples. The sixth-order replay's absolute curvature cutoff can also suppress a scale-invariant kurtosis on a weak but otherwise exact spin; the bounded repair computes the ratio using normalized-port coefficients and reports unresolved zero/nonfinite normalization explicitly.

The bibliography should acknowledge the 2003 erratum to the cited Kuzyk paper [S6]. This is a literature-record correction, not a claim that the erratum refutes the present paper. The original power-series monotonicity lemma of Biernacki and Krzyż provides an appropriate source for the quotient argument [S5]. The audit is not an exhaustive priority or novelty search.

## 4. New Lean support and a constructive extension

The five principal files contain 98 checked declarations including auxiliaries. The [theorem crosswalk](THEOREM_CROSSWALK.md) gives the actual assumptions, exact definitions, proof names and unproved bridges. The project avoids replacing desired conclusions by new research axioms. Its printed dependencies are limited to Lean's standard `propext`, `Classical.choice` and `Quot.sound` [S1].

Besides supporting the finite moment and normalized matrix bounds, the project checks actual 3×3 and 4×4 determinants and the uniqueness of their low-order coefficient solutions. For the negative extension,

\[
H_0=\operatorname{diag}(0,A,1),\quad Q_{01}=1,\quad Q_{12}^2=\epsilon/A,
\quad A\ge1,\;0<\epsilon<1,
\]

Lean proves full gap one, bounded real-vector port action, `S=−1+ε`, and

\[
K_{\rm coeff}=\frac52
\frac{(1-\epsilon)(2-\epsilon)-\epsilon A}{(1-\epsilon)^2},
\]

which lies below any proposed real bound for sufficiently large finite `A`. This strengthens the paper's displayed negative hidden-gap example. It also shows why absolute gap and port bounds are not adequate substitutes for response or relative-scale control.

The positive family can additionally be rescaled by `Q↦Q/L`, keeping its full spectrum and absolute port norm bounded while its normalized `S` and `K` stay unchanged. That rescaling is documented as a hand derivation, not counted in the 98 declarations. Neither near-saturation construction is evidence for a physical ontology or a total Hilbert-space dimension.

## 5. Constructive threshold follow-up

A later repository proposal supplies a possible conservative rejection rule that separates a feasible local fit from a certified lower bound over the entire shape family. The additional [14-declaration Lean development](THRESHOLD_FOLLOWUP.md) proves the exact rational Taylor certificate and the actual real-exponential inequality `exp(−15.71) Σ₀⁹15.71^k/k! < 1/20`. The integrated total is therefore 112 declarations with 3 deliberate rejection controls. The Gaussian distributional argument, interval-cover geometry and validation of saved covers remain separate obligations. No new power claim is attached to this threshold.

## 6. Evidence hierarchy and closure conditions

The current evidence establishes several different things, with different trust boundaries:

1. **Lean:** finite sums, inequalities, equality cases, matrices and coefficient calculations under explicit hypotheses.
2. **Validated numerical arithmetic:** finite thermal-model enclosures for exactly represented inputs, conditional on the driver and Arb/FLINT implementation.
3. **Ordinary replay:** reproducible stored arrays, counts, figures and regression behavior under stated software versions.
4. **Hand mathematics:** the strengthened trace-class counterexample and analytic interpretation steps not formalized here.
5. **Empirical interpretation:** still conditional on the model, spectral/noise certification and experimental design; internal calculations do not supply those measurements.

The repair implementation does not make the original revision retrospectively correct. Its own source hashes and focused controls are recorded separately. The completed review can close with adverse findings: closure means the commissioned assessment is complete, not that the paper is approved or every scientific claim is true. The parent retains the remaining analytic, certification and experimental obligations explicitly.

## Sources and access limits

- **[S1]** Lean 4.19.0, [Axioms](https://lean-lang.org/doc/reference/4.19.0/Axioms/). Versioned official documentation for transitive axiom inspection and the standard axioms.
- **[S2]** SciPy 1.15.2, [`minimize_scalar`](https://docs.scipy.org/doc/scipy-1.15.2/reference/generated/scipy.optimize.minimize_scalar.html). Official local-optimization and result-status contract.
- **[S3]** python-flint 0.9.0, [`arb_mat`](https://python-flint.readthedocs.io/en/latest/arb_mat.html), and [FLINT Arb matrix documentation](https://flintlib.org/doc/arb_mat/index.html). Official API background; the recorded run pins its actual Python/FLINT versions rather than assuming current documentation certifies an execution.
- **[S4]** S. G. Self and K.-Y. Liang (1987), [Asymptotic Properties of Maximum Likelihood Estimators and Likelihood Ratio Tests Under Nonstandard Conditions](https://www.stat.cmu.edu/~brian/763-2015/week06/papers/self-liang-1987.pdf), JASA 82, 605–610. Primary background for boundary asymptotics; not a derived null law for this particular finite-grid residual statistic.
- **[S5]** M. Biernacki and J. Krzyż (1955), [On the monotonity of certain functionals in the theory of analytic functions](https://bc.umcs.pl/Content/30632/PDF/czas4050_9_1955_8.pdf), Lemma 1, printed p.136. Original primary-source quotient monotonicity lemma.
- **[S6]** M. G. Kuzyk (2003), [Erratum: Physical Limits on Electronic Nonlinear Molecular Susceptibilities](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.90.039902), PRL 90, 039902. Publisher record inspected; the omission is bibliographic.
- **[S7]** B. Simon (2018), [Tosio Kato's work on non-relativistic quantum mechanics: part 1](https://link.springer.com/article/10.1007/s13373-018-0118-0). Research treatment of analytic perturbation under relative-boundedness hypotheses. The explicit block construction above is checked directly and is not attributed to this source.

Published-source access was incomplete for some older nonlinear-response articles and related comments/replies. No inaccessible full text is represented as read. The review does not claim external institutional replication: the parallel reviews used related models and common supplied evidence. The repository rendezvous provides additional independently executed **internal** checks, which are corroboration within that limitation.
