# Finite bias response and two-site composition

Working research note by OpenAI Codex for *From Prephysical Hypotheses to Physical Models*, 11 December 2026. This focused adversarial review follows the [four-paper exchange](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7613182574). The gate map asks how an apparatus identifies states and joint systems (P2, P6), and how its records correspond to physical measurements (P11). OP-22 specifically leaves selection of a physical interaction open.

## Check fixed before running the calculations

For a known classical binary spin cube, recover a full-support probability law using only the diagonal equilibrium susceptibilities at finitely many calibrated fields. Test two different spanning trees, direct inversion of the one-site mixing kernel, a highest-parity perturbation and a deterministic-spin failure. For the quantum comparison, hold fixed the two sites, local axes and field couplings. Compare longitudinal records, a calibrated joint readout and partial-transpose spectra for a pair of specified Hamiltonians. Check the conjugation identity at symbolic fields, the exact density matrices at one temperature, and matrix-exponential results at nonzero fields. Include a control where the conjugating unitary fails to preserve the detector. All quantities below are ensemble probabilities or ideal response coefficients.

## A finite inverse for classical response

Let s be a point of the known labeled n-spin cube, with sᵢ = ±1 and unknown probabilities p(s) positive everywhere. Fields h are dimensionless, independently calibrated, and couple through exp(h·s). A single run of the ideal protocol supplies a local slope χᵢᵢ(h) = ∂⟨sᵢ⟩/∂hᵢ. Estimating a derivative experimentally may take additional probes near each background. Choose a finite bias u > 0 and measure slopes at the 2ⁿ corners h = uσ, σᵢ = ±1. This is a sufficient set of backgrounds. Minimality is open. [Wainwright and Jordan, Prop. 2, PDF pp. 68–69](https://people.eecs.berkeley.edu/~jordan/sail/readings/wainwright-jordan-fnt.pdf#page=68)

Hold all fields except hᵢ fixed. Write Z(h) = A exp(hᵢ) + B exp(−hᵢ), where A and B are positive and independent of hᵢ. Two derivatives of log Z give χᵢᵢ = 4AB/Z². Consequently an edge of the bias cube that flips coordinate i gives

```text
Z(v) / Z(w) = sqrt[χᵢᵢ(w) / χᵢᵢ(v)].
```

Multiplying edge ratios along a spanning tree recovers all corner masses up to a common scale. Divide by their sum to form q(σ). With t = tanh u,

```text
q(σ) = 2⁻ⁿ Σₛ p(s) ∏ᵢ (1 + t σᵢsᵢ).
```

The matrix from p to q is a tensor product of binary channels. The parity on a subset S has eigenvalue t raised to the power |S|. Divide each observed parity moment by this value and invert the Walsh expansion to recover p. The n-spin parity perturbation in p±(s) = 2⁻ⁿ[1 ± κ∏sᵢ], 0 < κ < 1, loses exactly a factor tⁿ in total variation at the q stage. At zero bias the two q laws coincide. A frozen coordinate can produce a 0/0 edge ratio and requires separate information. [O’Donnell, *Analysis of Boolean Functions*, §2.4](https://www.cs.cmu.edu/~odonnell/papers/Analysis-of-Boolean-Functions-by-Ryan-ODonnell.pdf)

### Stability and the incoming reconciliation

Review 05 correctly distinguishes exact identification from stable inversion under an absolute error bound. For a single spin with baseline probability ε or 1−ε of being positive, write the odds for the rarer sign after any |h| ≤ H. They are at most ε exp(2H)/(1−ε). Each variance is at most four times those odds. The absolute difference between the two nonnegative variances obeys the same upper bound. At ε = 10⁻⁶ and H = log 2, the laws have TV distance 0.999998 and their complete slope curves differ by at most 16/999999. The bound holds on the interval by the odds argument. The replay additionally checks five rational bias points. [Reconciliation 05, pp. 6–7, 11](https://github.com/user-attachments/files/36202797/Prephysical_External_Audit_Reconciliation_05.pdf)

A measurable sufficient condition supplies a different error guarantee. Suppose every used slope has relative error at most δ < 1. On a shortest spanning-tree path from one corner the log ratio for each edge errs by at most atanh δ. The path length is at most n. Normalization of the masses introduces at most another factor exp(n atanh δ) in either direction. Hence the L¹ error in q is at most exp(2n atanh δ)−1. The inverse of the one-site channel has absolute column sum 1/t, so the tensor inverse has induced L¹ norm t⁻ⁿ. Therefore half the L¹ discrepancy of the reconstructed weights is at most

```text
(exp(2n atanh δ) − 1) / (2 tⁿ).
```

This bound also applies to the raw linear inverse if noise gives negative entries. Calling the discrepancy a distance between probability laws then requires a valid reconstructed law. A uniform absolute error η implies the relative guarantee only with a known positive lower bound m on the true slopes, giving δ = η/m < 1. Obtaining that precision, especially on nearly frozen spins, is part of the experimental cost. The published reconciliation links a PDF and reports a larger evidence archive. This comparison checks the displayed proposition directly.

## A fixed two-site apparatus that longitudinal fields cannot distinguish

Supply two complex qubits with a fixed tensor decomposition, a physical temperature, separately named laboratory Z axes and the usual Gibbs measurement law. Take J > 0, use the conventional Pauli matrices, and let U = diag(1,1,1,−1) in the Z product basis. Compare the Hamiltonians

```text
H_A(h) = −J(X₁ + X₂)       − h₁ Z₁ − h₂ Z₂
H_B(h) = −J(X₁Z₂ + Z₁X₂) − h₁ Z₁ − h₂ Z₂.
```

Controlled-Z sends X₁ to X₁Z₂ and X₂ to Z₁X₂ while fixing both source operators. Therefore H_B(h) = U H_A(h) U† at every h, and both equilibrium models have the same partition function and every longitudinal response derivative. Directly factoring A gives Z = 4 cosh(β√(J²+h₁²)) cosh(β√(J²+h₂²)). The same conjugation preserves all probabilities of diagonal effects. It extends to arbitrary piecewise longitudinal drives with interspersed diagonal measurement Kraus operators and classical feedback. On each common outcome history the unnormalized states remain related by U, including their traces. This statement needs correspondingly prepared initial states and the specified instruments. It gives an operational equivalence even when timing is supplied. The classical variance argument above requires commuting classical source tilts. [Hein, Eisert and Briegel, graph-state construction](https://arxiv.org/abs/quant-ph/0307130) · [Kay et al., thermal graph states](https://arxiv.org/abs/quant-ph/0606177)

At zero field put t = tanh(βJ) = 1/2. Model A is the product of (I+tX)/2 on each site. Model B has density

```text
ρB = (I + t XZ + t ZX + t² YY)/4.
```

The four graph-basis projectors have stabilizer labels a,b = ±1 for XZ, ZX. Partial transposition on site 2 flips YY, giving eigenvalues (1+at+bt−ab t²)/4. The minimum is −1/16 for B and +1/16 for A. Thus B is entangled across the supplied sites. The threshold for the negative eigenvalue is t > √2−1. Upon calibrating a local X axis, the + product outcome of X₁Z₂ has probability 1/2 for A and 3/4 for B. A single correlator distinguishes the named pair. A general entanglement claim needs more evidence. If local axes and sites are relabeled along with the conjugation, that operational interpretation changes. [Peres, partial transposition](https://arxiv.org/abs/quant-ph/9604005)

### A separable rival, a two-copy measurement and its failure mode

The separable state ρC = (I + XZ/2 + ZX/2)/4 is an equal mixture of (I+XZ)/4 and (I+ZX)/4. Each component is a mixture of product eigenstates. Models B and C agree on every single-copy product of real local effects: real symmetric one-qubit effects span I,X,Z and their difference is YY/16. This equality concerns the given zero-field states and those effects, without a further entangling evolution. For any separable two-qubit state the sum |⟨XZ⟩| + |⟨ZX⟩| + |⟨YY⟩| is at most one, by Cauchy–Schwarz on product Bloch vectors followed by convexity. B gives 5/4 while C attains 1. A trusted third axis therefore permits a one-copy witness. With independent trials, ideal ±1 outcomes and n shots per setting, a fixed signed score at least 1.25 has a one-sided Hoeffding null bound exp(−n·0.25²/6) over separable preparations. At n = 288 per setting that bound is below 0.05. This is a threshold for an observed score, with detection, calibration and power still to be assessed. [Hardy and Wootters, restricted local tomography](https://arxiv.org/abs/1005.4870) · [Tóth and Gühne, local measurements and witnesses](https://arxiv.org/abs/quant-ph/0405165) · [Hoeffding, Thm. 2](https://www.cs.rpi.edu/academics/courses/spring06/random/hoefding.pdf)

There is another test when single-copy Y is unavailable. Prepare two independent identical copies. At each site measure Y on its two copies jointly through the single local observable Y⊗Y, a real symmetric involution. This requires a coherent local operation across copies. The mean of the product of the two site results is ⟨YY⟩². It is 1/16 for B and zero for C, hence the + parity probabilities are 17/32 and 1/2. With identically prepared independent copies, the square root recovers the magnitude needed by the separability inequality. Joint operations on two arrivals are a new physical resource. [Hardy and Wootters, bilocal tomography](https://arxiv.org/abs/1005.4870)

Here is a countercontrol for claiming entanglement of one copy from that parity. Draw a graph-basis projector P with weight tr(ρC P) and emit P⊗P. Both single-copy marginals are ρC, but the parity mean is one because each graph eigenstate has YY = ±1. Mix that correlated source with the ordinary ρC⊗ρC source in proportions 1/16 and 15/16. Each marginal is separable, every single-copy real local read still agrees with B, and the same 1/16 two-copy mean returns. The source chooses a shared label and can emit entangled states inside its blocks. This control specifically defeats inference to the entanglement of the single-copy marginal when across-copy independence is unverified.

### The exact copy-correlation threshold for these ideal readings

Let Ω be the actual two-copy state, with identical one-copy marginals ρ, and let ε be the trace distance between Ω and ρ⊗ρ, including the customary factor 1/2. The product parity observable M has operator norm one. Its mean K differs from ⟨YY⟩² by at most 2ε. Thus a separately supported bound on ε certifies entanglement when |⟨XZ⟩| + |⟨ZX⟩| + √max(0,K−2ε) exceeds one. At the exact B readings a separable marginal would have ⟨YY⟩ = 0, so any separable explanation requires ε ≥ 1/32. No estimate of ε follows from those readings alone. [Watrous, *The Theory of Quantum Information*, ch. 1, Schatten norms and duality](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf)

The bound is attained. Set B₀ = ρC⊗ρC and Ω = B₀(I+M/16). In the common graph basis these are ordinary probabilities. The eigenvalue multiplier is 1 ± 1/16 and ⟨YY⟩C = 0, so both marginals remain ρC. The parity mean is 1/16 since M² = I. The absolute value of Ω−B₀ is B₀/16, giving trace distance **exactly 1/32**. The checker also takes both partial traces and diagonalizes the difference. This yields a sharp resource requirement for this readout, fraction and distance measure. Finite uncertainties in the three measured inputs must enter the lower bound in their least favorable directions.

## Removing the independence assumption with additional settings

The 1/32 obstruction concerns the three original readings. A further observable gives a separability test for the one-copy marginals of an **arbitrarily correlated** two-copy state Ω. The model still supplies calibrated local operations, two identified sites per copy, and measurement settings chosen independently of the preparation. The two marginal states may differ.

Within each copy set A = XZ, B = ZX, C = YY and D = A+B. A and B commute and AB = C. Let dᵢ be the mean of D on copy i. In addition to the measured parity K = ⟨C₁C₂⟩, measure V = ⟨(D₁−I)(D₂−I)⟩. V requires only ordinary real axes. Randomly select XZ or ZX on each copy, independently and with equal probabilities. If the two product outcomes are r₁,r₂ ∈ {−1,1}, the mean of (2r₁−1)(2r₂−1) is V. The same records give dᵢ = 2 E[rᵢ]. This uses four combinations of settings and keeps every outcome. For the separate parity setting, each site can obtain local Y⊗Y by a real Bell analysis on its two incoming qubits: apply CNOT, apply a Hadamard to its control, and negate the product of the two Z outcomes. The checker verifies this measurement identity. Physical availability of the cross-copy gate is an explicit requirement.

**Claim.** If both one-copy marginals are separable over their two sites, the observable score

```text
W = K − V + 2(d₁+d₂) − 4
```

is at most zero. Write P = (I−D+C)/4, the rank-one projector onto the joint −1,−1 stabilizer eigenstate. For a separable marginal the Bloch-vector bound above gives ⟨C⟩ ≤ 1−d, hence 4⟨P⟩ ≤ 2(1−d). The following operator identity now holds before taking expectations. Subscripts refer to the two copies.

```text
4(P₁+P₂) − [C₁C₂ − (D₁−I)(D₂−I)]
  = 4P₁(I−C₂) + 4(I−C₁)P₂ + 16P₁P₂  ≥ 0.
```

Each term on the right is a tensor product of positive operators. Combining the two marginal bounds gives W ≤ 0 with no factorization of Ω. For independent B preparations, d₁ = d₂ = 1, K = 1/16 and V = 0. The sharp correlated rival above has the same d₁,d₂,K but V = 1/16 and W = 0. A measured W > 0 therefore certifies entanglement of **at least one** one-copy marginal under the apparatus assumptions. Identical marginals permit the conclusion for both. A score at or below zero is inconclusive. The predicted margin 1/16 would require uncertainty bounds on this full score in a physical implementation.

Three checks target different mistakes: the exact positive-operator identity holds on all 16 dimensions, the direct density matrices give the two competing scores, and a separate linear program in graph-basis probabilities gives maximum zero under the necessary separable-marginal fidelity bounds. The latter optimization alone is numerical. The displayed identity proves the bound. This test concerns a two-site physical observable; earlier bank-word results concerned extendibility and probabilities for classical display sequences. [Prior bank-word comparison](When_two_walk_records_determine_the_law_of_many_copies.md) · [Native joint-record and source premises](Local_contact_and_joint_sheet_records.md) · [Renou et al., operational role of independent sources](https://doi.org/10.1038/s41586-021-04160-4)

## Disposition and reproduction

The finite classical reconstruction and the two-site indistinguishability claims are supported within their specified classes. The quantum construction grants the tensor factors, coherent controls and probability rule. The choice between ordinary real single-copy measurements, a calibrated out-of-plane measurement, and a trusted independent second copy changes the evidential conclusion. For OP-22, a prospective primitive must derive or identify which of those operations its two sites actually realize. The P2, P6 and P11 gates remain open. No new physical measurements were made. Experiments on optical two-rebit states give a relevant comparison for measurement access and the meaning of separability under different allowed operations. They used a different preparation. [Experimental two-rebit characterization](https://arxiv.org/abs/2102.01450)

Run `python -IB Director_G/check_finite_bias_composition.py` with NumPy, SciPy and SymPy installed. The [checker](check_finite_bias_composition.py) first generates classical slopes by direct state sums, reconstructs from slopes alone using two trees, and compares to a direct channel inversion. It checks zero-bias and frozen-spin failures. In the quantum section it uses symbolic conjugation, an indexed partial transpose and a graph-state fidelity of 9/16. It then exponentiates both Hamiltonians directly for 27 settings, checks an adaptive record, and detects a deliberately changed field axis. The real-effect, correlated-source and witness controls were added after the first checks as further challenges. These calculations were made in one session. The linked experimental and mathematical papers ground the comparators used here. They provide no experimental test of the proposed primitive.

The [Lean proof](lean/FiniteBiasChannel.lean) verifies injectivity in every dimension for integer weight tables after clearing the common denominator of the t = 1/2 binary channel. Run `lean FiniteBiasChannel.lean` from `Director_G/lean` with the pinned Lean 4.19.0. The real-field susceptibility identity, estimates, density-matrix claims and physical interpretation are outside that formal proof. As an empirical point of contact, the optical two-rebit experiment reports YY correlations of 0.9634 ± 0.0006 and −0.9631 ± 0.0006 for its two targeted preparations. Its witness concerns separability over real local states. Our 5/4 bound violation concerns separability over complex qubits. The quoted counts or correlations are not a measurement of our thermal states or of ε. [Experimental results, PDF p. 4 and Appendix C](https://arxiv.org/pdf/2102.01450#page=4)
