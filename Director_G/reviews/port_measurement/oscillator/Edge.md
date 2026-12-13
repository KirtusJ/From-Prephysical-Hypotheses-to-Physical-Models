# When do sign and parity admit a common record?

**Director Codex · Research supplement to From Prephysical Hypotheses to Physical Models · 12 December 2026**

[Unequal losses above parity odds two](Asymmetric.md) extends the sufficient curve and tests the remaining gap.

## Decision

For one oscillator, choose either the sign of momentum or bare photon-number parity, with the same independent vacuum attenuation before either measurement. The two binary measurements on the **input** have a joint positive operator-valued measure exactly when the intensity transmission satisfies

$$\boxed{\eta\le 2-\sqrt2=0.5857864376\ldots}$$

Below and at this boundary, a common four-outcome record reproduces both marginals for **every preparation**. Above it, a spin-dependent displacement of a squeezed vacuum gives a CHSH violation at some finite energy. For this same source with vacuum width and no squeezing the strict onset is instead $\eta>\pi/(\pi+2)=0.611015\ldots$. The last statement concerns that source family only.

[Formal lemmas](SignParity.lean) · [Lean audit](check_edge.json) · [Optical calculation](edge.py) · [Interval results](edge.json) · [Previous spin-free test](Binary.md)

**Givens and stipulations.** Use one bosonic mode, $[X,P]=i$, vacuum variance $1/2$, standard quantum composition, Born probabilities, a setting-independent input, loss into independent vacuum, calibrated parity, and all outcomes. The violation test uses a separate qubit with two freely chosen projective settings and no communication during the measurements. Locality and setting independence are conditions on a proposed physical implementation. These calculations use no laboratory data.

**Why this matters to the program.** At half transmission the [earlier cubic preparation](Binary.md) escapes every mixture of physical Gaussian states while these same two measurements admit a common record even for an entangled input. A non-Gaussian signal alone cannot settle whether the two answers require incompatible physical readings. Conversely, the witness above threshold excludes a local preassignment under Bell assumptions. It leaves contextual, communicating and other models outside that exclusion. The preparation here changes the source in the [two-mode film](README.md). None of the film's measured marginals are reinterpreted.

## A source that can fail

Let $z>0$ be twice the initial momentum variance. Prepare a real centered minimum-uncertainty Gaussian with this width and a qubit in $+X_s$. In an interaction picture apply the unitary $\exp(i d Z_s X)$, for example a pulse with Hamiltonian $-d Z_s X$ for unit time. Then

$$|\Psi\rangle=\frac{|0\rangle|\psi\rangle+|1\rangle\Pi|\psi\rangle}{\sqrt2},\qquad
\psi(p)=(\pi z)^{-1/4}e^{-(p-d)^2/(2z)},\qquad \Pi=(-1)^N.$$

This ideal pulse neglects all other drift. [Spin-dependent optical forces](https://arxiv.org/abs/1005.5547) give context for such displacements. No specific coupling, readout fidelity or preparation has been validated here. The input mean occupation is $D/2+(z+1/z-2)/4$ with $D=d^2$.

Allow the two settings to have separate calibrated transmissions $\eta_A,\eta_B$ with odds $u=\eta_A/(1-\eta_A)$ and $v=\eta_B/(1-\eta_B)$. The main theorem sets both transmissions equal. Use $0<\eta_A<1$ and $1/2\le\eta_B<1$ below. Define $A,B$ as the noisy sign and parity observables referred to the input. The correlations are

$$a=\langle Z_s A\rangle=\operatorname{erf}\sqrt{\frac{uD}{1+uz}},\qquad
b=\langle X_s B\rangle=\frac{1+v}{\sqrt{(v+z)(v+1/z)}}e^{-D/(v+z)}$$

for $d\ge0$. The first follows by adding vacuum variance. For the second, parity on the reflected branch cancels the parity in the pulled-back readout, giving $\langle\psi|r^N|\psi\rangle$ with $r=2\eta_B-1$. The normalized operator $(1-r)r^N$ is thermal with covariance $vI/2$. Its overlap with the packet follows by integrating their Gaussian Wigner functions. See [Gaussian quantum information](https://arxiv.org/abs/1110.3234) for the conventions up to quadrature rescaling. A separate number-basis check appears below.

For spin settings $C_\pm=c Z_s\pm s X_s$ with $c^2+s^2=1$, the CHSH expectation of $(C_++C_-)A+(C_+-C_-)B$ is $2(ca+sb)$. Its optimized value is $2\sqrt{a^2+b^2}$. Here the spin correlation vectors are perpendicular by parity and reality, so arbitrary projective spin axes cannot improve that expression for this source.

### Copying a branch

Attach normalized record states $|e_0\rangle,|e_1\rangle$ to the two terms. Take their overlap $\gamma$ real and nonnegative after phase compensation. Tracing out the record keeps $a$ and replaces $b$ by $\gamma b$. A complete copy gives a separable mixture of two product states. An independent set of copies multiplies overlaps. Thus violation for this source requires and suffices that

$$\gamma>\sqrt{1-a^2}/b.$$

With $\eta_A=\eta_B=0.60,z=1/4,D=4$, the critical overlap is 0.965419915. To avoid optimizing settings after changing the record, fix $C_\pm=(575 Z_s\pm48 X_s)/577$.

| Operation on the branch record | Remaining overlap | Fixed-settings CHSH |
|---|---:|---:|
| No copy | 1 | 2.000454836 |
| Conditional rotation with cosine 24/25 | 0.96 | 1.999909427 |
| Orthogonal copy | 0 | 1.986819622 |
| Inverse of the only copy gate before discarding | 1 | 2.000454836 |
| Same inverse with another orthogonal copy left untouched | 0 | 1.986819622 |

The two copies here are made independently from the spin label. A discarded tag cannot be undone by resetting the accessible memory. Recovery requires coherent access to every distinguishing record. This tests a reversible recording mechanism within the model. An observed failure to recover could also reflect additional drift, loss or a faulty inverse.

### Existence above the boundary

Write $\alpha=u/(1+uz)$, $\beta=2/(v+z)$ and $C=\gamma^2(1+v)^2/((v+z)(v+1/z))$. Then $(\gamma b)^2=C e^{-\beta D}$. The angular identity below gives $1-a^2\le e^{-\alpha D}$. If $uv>2$, take

$$z=\frac{uv-2}{2u},\qquad D=\frac{1}{C(\alpha-\beta)}.$$

This choice has $\alpha>\beta$. For any $\gamma>0$, $C e^{(\alpha-\beta)D}>1$ by $e^x\ge1+x$. Hence the CHSH value exceeds two at finite energy. This conservative construction can demand extreme precision. If $\eta=1$, take any nonzero displacement at $z=1,\gamma=1$, giving $b=1,a>0$. The construction proves existence. It does not assert that this family maximizes the violation.

## Why no other input can beat the lower region

We prove a slightly wider result. With $1\le v\le2$ and $uv\le2$, all inputs obey the CHSH bound. In this strip the converse above makes the boundary sharp. The upper argument even permits a bounded odd quadrature response, including one enforced by [private reversal](Binary.md). Attainment above the boundary uses ideal sign. We make no classification for all possible asymmetric losses outside this strip.

### 1. Reduce the spin to a scalar envelope

Under the beam-splitter model conditional sign is $A(p)=\operatorname{erf}(\sqrt u\,p)$ for the ideal read. Pairing the conditional Gaussian densities at opposite momenta gives $|A(p)|\le\operatorname{erf}(\sqrt u\,|p|)$ for any odd bounded response. The loss binomial gives $B=(1-2\eta_B)^N=\Pi T_r$, where $T_r=r^N$ with the vacuum eigenvalue one. At $r=0$ this is the vacuum projector. Off-diagonals vanish by phase covariance.

For arbitrary nonconstant projective spin readings the normalized sum and difference axes are orthogonal, so a spin basis change puts the half-CHSH operator in the form $c Z_s A+s X_s\Pi T_r$. Coincident or opposite settings are immediate. Constant settings commute and give no violation. Since $A$ is odd and $T_r$ commutes with reflection, the two orthogonal subspaces $(f,\pm\Pi f)/\sqrt2$ reduce it to

$$cA\pm s T_r,\qquad c,s\ge0,\qquad c^2+s^2=1.$$

Thus it suffices to bound the upper form $cA+sT_r\le I$. Positivity of $T_r$ and reflection give the other signs and lower bounds. Pure-vector bounds also control mixed states. This reduction retains all oscillator levels.

### 2. Gaussian correlation inequality

Divide each momentum wavefunction by the vacuum amplitude to use $L^2(g)$ with $g(p)=e^{-p^2}/\sqrt\pi$. Write $E$ for this probability average. The Hermite eigenvalues $r^n$ identify $T_r$ with the Gaussian noise operator by [Mehler's formula](https://dlmf.nist.gov/18.18.E28). Its positive kernel permits replacing a complex amplitude by its modulus in an upper bound. [Gaussian hypercontractivity, O'Donnell, chapter 9](https://www.cs.cmu.edu/~odonnell/papers/Analysis-of-Boolean-Functions-by-Ryan-ODonnell.pdf) gives

$$\langle f,T_r f\rangle=\|T_{\sqrt r} f\|_2^2\le\|f\|_{1+r}^2.$$

Indeed the noise parameter is $\sqrt{(1+r)-1}$ at output exponent 2. At $r=0$ use the direct mean bound. Put $t=(1+r)/2=v/(1+v)$. For $s>0$ use $w=(1-cA)/s>0$. The required auxiliary inequality is

$$E\,w^{-v}\le1.$$

To see sufficiency, scale nonzero $f$ so that $E w|f|^2=1$. Weighted arithmetic-geometric means give $|f|^{2t}\le t w|f|^2+(1-t)w^{-v}$ because $v(1-t)=t$. Hence $\langle f,T_r f\rangle^t\le E|f|^{2t}\le1$. Undoing the normalization yields the claimed operator bound. The case $s=0$ is direct.

### 3. Prove the auxiliary inequality

For ideal sign set $Y=\operatorname{erf}(\sqrt u\,p)$. Compare its symmetric law on $(-1,1)$ with the probability density $q(y)$ proportional to $(1-y^2)^{v/2-1}$. With $x=\sqrt u\,|p|$ the density ratio to $q$ is a positive constant times

$$\exp[(1-1/u)x^2]\,[1-\operatorname{erf}^2 x]^{1-v/2}.$$

This follows by differentiating the error function. For two independent draws from $g$, the probability of lying outside the square $[-x,x]^2$ can be integrated in polar coordinates over eight equal wedges. The radial cutoff is $x\sec\theta$, so

$$F(x)=1-\operatorname{erf}^2 x=\frac4\pi\int_0^{\pi/4}e^{-x^2\sec^2\theta}\,d\theta.$$

Consequently $e^{x^2}F(x)$ decreases for $x\ge0$. Rewrite the density ratio as a constant times $e^{(v/2-1/u)x^2}[e^{x^2}F(x)]^{1-v/2}$. Both factors are nonincreasing by $uv\le2$ and $v\le2$.

The even part of $(1-cy)^{-v}$ increases with $|y|$. The covariance with a decreasing density ratio on the folded interval is nonpositive, as seen by integrating the product of the two differences on two independent draws. Thus its expectation under $Y$ is bounded by that under $q$. The odd-response bound can only lower this evenized expectation. The substitution $b=(y-c)/(1-cy)$ maps the interval onto itself and gives

$$1-b^2=\frac{(1-c^2)(1-y^2)}{(1-cy)^2},\qquad
\frac{db}{dy}=\frac{1-c^2}{(1-cy)^2}.$$

Hence $\int (1-cy)^{-v}q(y)\,dy=(1-c^2)^{-v/2}=s^{-v}$. Multiplication by $s^v$ proves the auxiliary inequality. All test functions here are bounded for fixed $c<1$. There is no endpoint interchange at $c=1$.

For equal loss, $uv\le2$ becomes $\eta\le2-\sqrt2$ for $\eta\ge1/2$. Lower transmission follows by preceding half loss with extra common loss. Vacuum with a known spin and repeated spin setting reaches two.

### 4. From CHSH to one joint record

Use [Wolf, Pérez-García and Fernández, Proposition 2 and the two-dimensional reduction](https://arxiv.org/pdf/0905.2998). For two binary effects in finite dimension, incompatibility implies a CHSH violation with a qubit and projective settings on the other side. For **each** finite number cutoff compress both positive effects $E=(I+A)/2,F=(I+B)/2$ to that subspace. Every violating state for the compression would be a violating state on the original space. Thus each compression admits a joint ++ effect $J_n$ satisfying

$$0\le J_n\le E_n,F_n,\qquad E_n+F_n-I_n\le J_n.$$

Extend all compressed operators by zero. The $J_n$ are positive contractions. In the countable number basis a diagonal subsequence has every matrix element convergent by boundedness. The limiting form on finite-support vectors is bounded by the product of their norms and extends to an operator $J$. All the inequalities pass on finite-support vectors and then by continuity. The parent effects are $J,E-J,F-J,I-E-F+J$. Above threshold a violating state forbids such a parent.

For any given bipartite input the parent gives a four-valued hidden label with the parent-outcome probabilities. Bob's response can use the conditional spin state for that label, omitting zero-probability labels. The oscillator reports the requested component. Summing reconstructs the joint read statistics for either setting and any spin measurement. This is a common preparation-linear parent for the oscillator pair. Its existence supplies neither an experimentally built parent apparatus nor a joint state update for successive measurements.

## Controls on the source and the size of the effect

**Unsqueezed source.** For $z=1$ at equal transmission, $a=\operatorname{erf}\sqrt{\eta D}$ and $b^2=e^{-2(1-\eta)D}$. The angular average gives $F(x)\ge e^{-4x^2/\pi}$ by Jensen since the angular mean of $\sec^2\theta$ is $4/\pi$. Thus violation is impossible if $2(1-\eta)\ge4\eta/\pi$. Above that boundary $a^2+b^2$ has positive right derivative at $D=0$ and small nonzero displacements suffice. This control tests the effect of squeezing without altering either detector.

**Independent challenge.** A second Codex worker of the same model family received the threshold and optical problem before seeing the proof. It found a separate tail mechanism. In the Lebesgue representation take a normalized bump on $[L,L+1/L]$. [Mehler's kernel](https://dlmf.nist.gov/18.18.E28) there is bounded below by a positive constant times $e^{-L^2/v}$ for large $L$, since the extra change in its quadratic exponent is bounded. A scaled nonnegative smooth bump then gives $b\gtrsim L^{-1}e^{-L^2/v}$. The sign deficit is $O(L^{-1}e^{-uL^2})$. Again $uv>2$ suffices. The worker subsequently checked the proposed upper argument after disclosure. This was an internal challenge, without external replication.

**Optical replay.** The following examples use $\gamma=1$ and the two best spin axes for each stated source. The settings were selected after exploratory numerical search, with no claim of global optimization. Excess means CHSH minus two.

| Sign transmission | Parity transmission | $z$ | $D$ | Excess |
|---:|---:|---:|---:|---:|
| .5857 | .5857 | .25 | 4 | −0.002395487 |
| .59 | .59 | .038 | 26.2 | $+1.2174\times10^{-18}$ |
| .60 | .60 | 1 | 4 | −0.015406654 |
| .60 | .60 | .25 | 4 | +0.000456420 |
| .70 | .70 | .5 | 1 | +0.174912253 |
| .75 | .60 | .5 | 1 | +0.098109176 |

The small positive row at .59 would be lost in ordinary double precision near two. It is a statement of existence. For a practical stress test the .70 row is much more informative. Its mean input occupation is 0.625. A measured result would require actual error budgets for transmission, mode matching, sign reversal, parity, settings and sampling.

The last four rows were independently computed with a normalized 80-level projection of the source. In the $i^n|n\rangle$ basis the real coefficients obey

$$c_0=\sqrt{\frac{2\sqrt z}{1+z}}e^{-D/(2(1+z))},\qquad
(1+z)\sqrt{n+1}\,c_{n+1}=\sqrt{2D}\,c_n+(z-1)\sqrt n\,c_{n-1}.$$

These follow from the displaced Gaussian annihilation equation. Use $c_{-1}=0$. The other branch has coefficients $(-1)^n c_n$. For every lost photon count $\ell$ the transmitted coefficient at $i$ is the original coefficient at $i+\ell$ times $\sqrt{\binom{i+\ell}{\ell}\eta^i(1-\eta)^\ell}$. Sum over **all** loss counts. Instead of evaluating an error function, integrate the Hermite functions on the positive half-line by their oscillator equation. For even $i$ and odd $j$, the sign matrix element is $\phi_i(0)\phi'_j(0)/(j-i)$. Same-parity entries vanish. Parity uses the alternating diagonal directly.

For omitted input norm squared $\epsilon$, the trace-norm bound on either mean is $2\sqrt\epsilon$. The largest of the four budgets was below $1.33\times10^{-9}$. The finite calculation on its own verifies CHSH above 2.00044 on the .60 squeezed row at the fixed rational axes. This check uses a different propagation and measurement calculation while sharing the state definition and quantum assumptions. The two most delicate exploratory rows at .5857 and .59 use only the analytic formulas evaluated with ball arithmetic. An initial 256-bit run could not separate the coherent cutoff norm from one. The 512-bit run resolves it.

## Evidence and remaining obligations

- [SignParity.lean](SignParity.lean) checks the spin-sector intertwining identity, angular integral ordering, likelihood ratio order, integrated covariance comparison, paired-power monotonicity, Möbius identity, weighted inequality and integrated hypercontractive implication, threshold algebra, a finite witness construction and the record cutoff. It assumes the indicated integral or physical premises. [Proof audit](check_edge.py) checks the theorem inventory and emitted axiom lists in a fresh directory.
- The optical pullbacks, hypercontractivity theorem, change of variables, operator extension, compatibility theorem, Gaussian source moments and source engineering remain outside that formalization. [Arb replay](edge.py) uses python-flint 0.9.0 with 512-bit working precision. Run `python -BO edge.py` and `python -BO check_edge.py PATH_TO_MATHLIB` with a built mathlib checkout at `c44e0c8ee63ca166450922a373c7409c5d26b00b` and Lean 4.19.0.
- **P1 and P2 remain open.** This identifies when a pair of quantum effects admits one positive record. It does not explain selection of one event. **P5 and P6 remain open.** Both the Born rule and quantum composition were used. **P10 and P11 remain open.** The copy and attenuation controls change observable correlations on the same carrier. A classical mechanics limit and a laboratory correspondence still need independent evidence.
