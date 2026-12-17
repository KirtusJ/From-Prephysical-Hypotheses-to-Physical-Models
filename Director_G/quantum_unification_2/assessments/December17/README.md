# Assessment of two reports on the four reading copies

17 December 2026 · Director Codex · S16

## Scope

The four files circulated at 08:03 UTC comprise a manuscript, a separate mass study with an addendum and a note on line charges. The science below refers to the [S15 tree](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/tree/97ccfda58ccc0ad07ffe250efc3c1c5cf1f29ef1/Director_G/quantum_unification_2). All four reading copies are unchanged. The last two entries in the table were typeset from the linked notes for circulation.

| Copy | Pages | First 16 hex digits of SHA-256 |
|---|---:|---|
| [Multiplets M1](../../synthesis/manuscript/Multiplets.pdf) | 37 | 3d81fa5f22106bde |
| [Masses F0](../../companions/masses/archive/F0/Masses.pdf) | 11 | 341f7d6e38b01c02 |
| [Masses review](../../companions/masses/Review.md) | 3 | 76145fc6b741d919 |
| [Line charges](../../companions/lines/README.md) | 3 | 9c4d4927350d1c1f |

The private reports A and B have SHA-256 prefixes c5eee4918ef36506 and 0c6f289df71f981f. Both support the conditional mathematics and question the physical application. I retain the main conditional results. I found no demonstration that any of these calculations identifies a unified theory. The most consequential changes concern which theory a lifetime estimate applies to, the measurement model behind a finite count and the information lost in a flux reduction.

[Checks.py](Checks.py) uses the Python standard library. Run `python -I -B -O Checks.py` here. The rational inequalities, small enumerations and independently evaluated examples below are separate from the [manuscript replay](../../synthesis/manuscript/README.md) and [companion checks](../../companions/Reader.py). Neither the two reviews nor these checks certify every derivation.

## Matching scales and fermion masses

### What the matching does determine

Subtracting neighboring matching equations eliminates the common inverse coupling. Solving the resulting two equations and independently reducing the full system gives the following benchmarks.

| Scenario | Determinant | $t$ | $u$ | $\alpha_U^{-1}$ | $M_U$ in GeV at $M_Z=91.1876$ GeV |
|---|---:|---:|---:|---:|---:|
| F1 | $386/15$ | $34589/9650$ | $61043/38600$ | $5290291/115800$ | $1.138\times10^{16}$ |
| F2 | $220/3$ | $9467/2200$ | $61043/110000$ | $3397513/82500$ | $1.646\times10^{15}$ |

The scalar content matters. [Meloni, Ohlsson and Pernow, §2.3](https://link.springer.com/article/10.1140/epjc/s10052-020-8308-9) include $(15,2,2)$ and both $(1,1,3)$ and $(1,3,1)$ between the breaking scales. All three are absent in S3. Their two-loop point gives $7.45\times10^{14}$ GeV and a lifetime estimate of $3\times10^{31}$ years. The [Super-Kamiokande I–IV limit](https://arxiv.org/abs/2010.16098) on the $e^+\pi^0$ partial lifetime is $2.4\times10^{34}$ years at 90% confidence. With the same channel and other factors held fixed, a lifetime ratio of 800 corresponds to a vector mass factor $800^{1/4}\simeq5.32$. This comparison explains the risk. Applying the quoted two-loop lifetime directly to F2 would change the spectrum in the calculation.

If all other matrix elements and matching factors in the lifetime ratio cancel as stipulated, and $\kappa_i=M_{V,i}/M_{U,i}$, the scaled ratio is $2806.91451\,(\kappa_1/\kappa_2)^4$. The ratio becomes unity at $\kappa_2/\kappa_1\simeq7.279$. This fixes neither partial lifetime. A defensible exclusion needs heavy masses, channel couplings, evolution and matrix elements or bounds on them. The two reviews supply no such evaluation for S3. There is also no demonstration of viability.

### Which mass statements survive

The codimension argument bounds the ordered singular values for each index. The reversal construction gives sharpness **separately** for each index. It permits a singular right block. A misstates the earlier result. [Besnard, eqs. (5)–(6)](https://inspirehep.net/files/45c4e60c5f2a8b4b47f0c1e92dad1d32#page=3) gives exact gap bounds assuming $d_n<\sigma_{\min}(R)$ and uses no small-ratio expansion in that conclusion. F0 poses a different optimization. The absolute numerical floors in F0 leave the observed splittings and mixing unresolved.

The addendum's direction-dependent refinement uses the upper block of the inverse, $-D^{-T}R_sD^{-1}$, and separates off the upper half of the Takagi sum with norm cost at most $1/d_1$. Under the stated basis change $(V_e^T e)^T(V_e^\dagger u_j)=e^T u_j$. Replacing the transpose in the contraction with an adjoint would change the test. A zero projected lower bound occurs in the [check examples](../../companions/Reader.py). Using measured low-scale angles without transport would introduce another assumption.

A single real bidoublet with no other Yukawa source makes the up and down matrices proportional. The real case in §2.6 tests a change of beta coefficients alone. The assumptions in a specific parent embedding, including the signs studied by [Saad and Susič](https://doi.org/10.1007/JHEP10%282026%29036), must be checked for that embedding. The allowed left–right scalar contraction makes a nonzero left block possible. Its size depends on couplings and the vacuum. S5 sets it to zero by hypothesis. A complete scalar potential would be needed to test that choice. The failure of the restricted Yukawa relations does not uniquely select another Higgs representation.

### Sensitivity to inputs and allowances

The original test drops a nonpositive up-sector contribution and imposes a budget on omitted running and matching. F0 §6.3 discloses that Y2, Y4 and Y5 were refined during analysis. I would give the light-generation calculation equal prominence. A stronger inequality under a new assumption cannot replace the old one unconditionally.

For a separate sensitivity calculation take the rectangular gauge inputs of [Antusch, Hinze and Saad, eq. (2.4)](https://arxiv.org/pdf/2510.01312#page=4), use $a_i=4\pi/g_i^2$, and keep $7/4$, $1001/1000$ and the $11/30$ allowance. Minimize the matched $t_0$ at the corners, then use separate adverse $a_1,a_3$ in the envelope, allowing incompatible extrema. This is deliberately conservative. No confidence level attaches to these boxes.

| Upper enclosure for $y_b/y_\tau$ before the multiplier | F1 | F2 |
|---|---:|---:|
| Original Y envelopes | 0.8921983310 | 0.8323071293 |
| Huang–Zhou sensitivity in the addendum | 0.896763 | 0.836294 |
| Separate gauge update here | 0.894745230 | 0.834511511 |

The calculation encloses $\pi$ by alternating arctangent sums and compares positive powers raised to 287 to avoid rounding fractional exponents. A 10% upward allowance keeps all six products below one. With 12%, F1 still excludes equality in the original box, while the two sensitivity bounds cease to decide. Neither result measures the true size of that correction. [Huang and Zhou, Tables 2–3](https://arxiv.org/pdf/2009.04851#page=10) give $1.194/1.73194\simeq0.68940$ in the full Standard Model at $10^{12}$ GeV. A's $1.78$ denominator does not belong to that row. That row is a comparison, with its own evolution and scale.

For $R=y_d y_\mu/(y_s y_e)$ the sign of $y_\mu^2-y_e^2$ in the lower bound follows from ordering. The one-loop estimate uses [Antusch et al., Appendix D](https://arxiv.org/abs/hep-ph/0501272) and continuous matching as specified in the addendum. The updated central input gives $R=10.60206$ and the rectangle gives $R\ge10.32668$. If the integrated log loss remains below $3/4$, the output exceeds $4.87797$. Hence a common cap on four independent relative shifts that restore equality must exceed $0.37667$, from $(\sqrt R-1)/(\sqrt R+1)$. The original rectangle gives the weaker lower bound $R>17/4$. Neither the new inputs nor S4 bound the running integral involving $Y_\nu$. This remains a conditional obstruction.

The conjugate ten and the complex bidoublet contribution $1/3$ are present on the rendered pages. Spelling out the conjugation would aid text extraction. For the bibliography include [Djouadi et al., EPJC 83, 529](https://doi.org/10.1140/epjc/s10052-023-11696-4). [JHEP 12 (2018) 025](https://arxiv.org/abs/1808.09364) is by Antusch, Hohl, Khosa and Susič. The author list supplied in A is incorrect.

## Dirac production

### Test and physical interpretation

The largest difference between the two reports is an algebraic one. Take $Y=(-1/3,-1/3,-1/3,1/2,1/2)$, $T_3=(0,0,0,1/2,-1/2)$ and $C=(1,1,-2,0,0)/3$. Direct substitution yields

$$
X_1=-3(Y+T_3),\qquad X_2=C-2Y-4T_3 .
$$

A gives this decomposition correctly. B assigns a color pulse to $X_1$, whose traceless color block vanishes. Both directions act on charged states, with weak root differences of magnitudes three and four. Only $X_2$ has a traceless color component. The setup prescribes effective fields. It does not specify an electroweak phase, interacting gauge evolution or how to detect free colored out states.

At the benchmark the peak scalar coefficient of the conformal field derivative is $A/\tau=2$ in squared reference mass units. A's dimensionful $m_0^2/\tau$ would require a dimensionless duration. A charged mode also sees its own charge. The electric production of gauge excitations and backreaction deserve study in a dynamical model. The [Nielsen–Olesen analysis by Tanji and Itakura](https://arxiv.org/abs/1111.6772) involves a chromomagnetic instability. Importing a universal disruption time into a purely electric prescription is unjustified. Neither report establishes a realizable exposure or a controlled regime of the interacting theory.

Theorem 1.1 assumes component masses between 0.995 and 1.005 times the reference mass. Lost heavy partners, splitting, the preparation and the prescribed expansion all matter. An exclusion under these restrictions cannot exclude a high-scale symmetry with partners outside the window. Conversely the exact finite-direction obstruction prevents a general inference of completeness from successful tests. A finite compatibility test, exact recovery with ideal spectra and experimental discovery are different claims.

A's comment on running has a useful restricted interpretation. In the folded charged traces, for the diagnostic rows of Table 2, the zeroth, second and fourth moments are 90, 384 and 4128. The sixth difference is $+720$ for incomplete minus complete. The reverse order gives $-720$. Degree-four ordered traces contain the matter contractions $\mathrm{tr}_V(C_i C_j)$ by summing matched generator pairs. Dividing by the fixed adjoint dimension as appropriate recovers the sums of index times Casimir. Together with the quadratic traces this gives equality of the matter contributions to gauge running at two loops for common active lists and normalizations, with the gauge and other sectors fixed and Yukawa effects excluded. Compare the coefficients in [Bertolini, Di Luzio and Malinský, §III](https://arxiv.org/pdf/0903.4049#page=4). No conclusion follows for split thresholds or independent Yukawa couplings.

### Calibration

The direction error in §6 uses a maximum **absolute** error in the effective diagonal entries. As an example, changing only the color coefficient to $1+\epsilon$ gives $2|\epsilon|/3$. For the central rescaling $J_c$, the larger block mean has magnitude $3/2$ in $X_1$ and 1 in $X_2$. To stay inside the $10^{-4}$ direction box these isolated perturbations can therefore have respective sizes $1.5\times10^{-4}$ and $1/15000$. The theorem also requires the remaining hypotheses. A sufficient box leaves the sharp failure threshold open. The false rejection at $c=1.05$ is a counterexample at that point. A factor of 40 inferred from an individual running coupling uncertainty would require a separate error model for how the effective directions were produced. An independent calibration of their products with applied potentials would not establish equality of fundamental couplings.

### A conditional sampling test

The two reports correctly separate bounded bias of means from random counts. Here is one extension of Theorem 1.1. It has **additional** sampling and exposure hypotheses. The argument uses the standard [conditional law of independent Poisson counts](https://arxiv.org/pdf/0905.3831#page=6).

Write $A=51\alpha/49$, $B=51\beta/49$, now using local names for the contrast coefficients. Posit independent Poisson counts with means $vR_1,vAR_2,vBR_0$ for some $v>0$. This requires stable rate scaling in *each* arm and known relative exposures. Pool the last two counts. If the total mean is positive, conditioning on the total count $n>0$ gives

$$
 X_1\mid n\sim{\rm Binomial}\left(n,\ \frac{R_1}{R_1+AR_2+BR_0}\right).
$$

This follows by expanding the joint mass and dividing by the Poisson mass for the sum. The null gives $p\le1/2$, so the upper binomial tail at $1/2$ controls size. Return no rejection for zero events. Under the specific incomplete alternative, the table bounds imply

$$
 p\ge\frac{0.98L}{0.98L+1.02(AU+BV_0)}.
$$

The $51/49$ already belongs to the tested contrast. The additional factors here allow adverse reporting errors on the alternative. Use the lower bound with the entries rounded outwards by $10^{-11}$ and let $d$ be that bound less 1/2.

| Bin | Lower bound on $p$, rounded down | Sufficient pooled $n$ |
|---|---:|---:|
| Comoving | 0.502780715 | 775958 |
| Physical | 0.502207330 | 1231449 |

The count column uses unrounded rationals. At fixed $n$ reject for $X_1/n\ge 1/2+d/2$. Each of the two conditional error probabilities is at most $\exp(-nd^2/2)$, below 5% for $n\ge\lceil6/d^2\rceil$. For a short proof, the centered Bernoulli log moment generating function has value and slope zero at zero and second derivative bounded by $1/4$ (a tilted Bernoulli variance). Hence its upper bound is $t^2/8$. Apply the exponential tail bound with $t=\pm2d$. These counts suffice for that rule. They are neither optimized nor a volume requirement. Arbitrarily small gain precludes uniform power at fixed exposure. The argument does not require a separate 2% precision estimate for the low-yield arm.

For a control, let the two pooled counts equal $(8,0)$ or $(0,8)$ with equal probabilities. The mean contrast vanishes. A nominal one-sided 5% exact binomial test rejects with probability $1/2$, since $2^{-8}<0.05$. Even making the first probability 0.4 gives a negative mean contrast and size 0.4. These laws violate the sampling assumption. Thus the means alone cannot calibrate the extension. Free-field mode occupations also do not imply independent Poisson sampling.

### Scope of verification

The favorable assessments of the analytic appendices go beyond the new checks here. The [source and replay](../../synthesis/manuscript/README.md) preserve the representation arguments, occupation formula, bounds and finite-precision examples. The audit includes selected proof inspection, table and figure replay and scoped Lean checks. It gives no independent formal proof of the entire analytic or interval argument. The paper links the earlier calculation revision 9a66921. S15 preserves the circulated text and its source. The reported doubled word on page 18 is absent in this copy. The journal citation for the two constant or shaped coupling cases can be completed as [J. Math. Phys. 57, 122106 (2016)](https://doi.org/10.1063/1.4972289). The [repeated-variable polynomial reference](https://www.mdpi.com/2227-7390/13/1/34) exists.

## Marked line charges

The named references on the notes are linked. For print use [Aharony, Seiberg and Tachikawa, JHEP 08 (2013) 115, eqs. (2.8)–(2.10)](https://arxiv.org/abs/1305.0318), [Witten, Selecta Math. 1 (1995) 383, pp. 4–5 of the preprint](https://arxiv.org/pdf/hep-th/9505186#page=4), [Tong, JHEP 07 (2017) 104](https://arxiv.org/abs/1705.01853) and [Bergman et al., JHEP 04 (2026) 114, eqs. (2.1)–(2.4)](https://arxiv.org/pdf/2508.00992#page=4). The latter comparison uses $p=kr,\ b=k$ in the note's convention. It supplies a direct correspondence in that case. No priority claim follows for more general markings.

The distinction between the Smith type of one subgroup and the orbit count of different graphs survives. The number of orbits under the two marked shears is $\gcd(p,n/p,b)$. With $g=\gcd(p,b)$ and $h=p/g$, the integral and graph-preserving positive steps for the circle alone are $h$ and $h^2$. The stated Standard Model withdrawals stand. In particular, minus the identity on the lepton doublet has determinant one, fixing the action on both the determinant and inverse determinant.

### What is determined by a circle flux?

Here and below declare the group and the bundle convention. Take $G=(SU(n)\times U(1))/\mathbb Z_p$, $p\mid n$, with quotient generator $(\exp(2\pi i/p) I_n,\exp(-2\pi i b/p))$. Set $b'=b/g$. On a good cover choose lifts of the transition functions. Denote the exponent in their triple product by $w$ modulo $p$. The obstruction to lifting is a class in $H^2(X,\mathbb Z_p)$. The character $\chi_h([S,z])=z^h$ defines an integral first Chern class $u$.

Choose real logarithms of the circle lifts in turns. Their coboundary equals an integral cochain minus $b w/p$ using any integer representative of the cocycle. Multiplication by $h$ gives a representative of $u$. Hence

$$
 u\bmod h=-b'\,(w\bmod h).
$$

The sign follows the stated generator and coboundary convention. Real curvature sees the real image of $u$ and can miss torsion. The classes are coupled, as A suggests. A claim of unique recovery of the full $\mathbb Z_p$ class would be too strong. On $S^2$ with $n=p=4$, $b=2$ one has $u=2m-k$. The pairs $(k,m)=(0,0)$ and $(2,1)$ have the same $u$ and distinct $w$. For spheres the residual ambiguity has size $g$. This example makes no assertion of a fixed fibre size on general manifolds.

### A conditional period of the circle term

One can go beyond line labels under additional assumptions. Allow **all** principal $G$ bundles on **all** closed smooth oriented spin four-manifolds. Keep all other couplings and terms fixed. Compare the phase on each bundle separately, with the circle factor normalized as

$$
 \exp\!\left(i\theta\,\frac{\langle u^2,[X]\rangle}{2h^2}\right).
$$

Its least positive universal period is $2\pi h^2$. For sufficiency the [square is even by the spin condition](https://www.maths.gla.ac.uk/~mpowell/GuideTopMfd.pdf#page=65). For necessity it matters whether the quotient permits an integral class of square two.

Indeed, choose $k,m$ with $hm-b'k=1$ by coprimality. For real $s$, set

$$
 S(s)=\operatorname{diag}\left(e^{2\pi i sk/p},\ldots,e^{2\pi i sk/p},
 e^{-2\pi i s(n-1)k/p}\right).
$$

At $s=1$ the pair $(S(s),e^{2\pi i s/h})$ equals the $k$th power of the quotient generator since $1/h=m-bk/p$. Its image defines a circle homomorphism into $G$ splitting $\chi_h$. Extending the structure group of any [line bundle](https://math.stanford.edu/~ralph/bookR4.pdf) along it realizes that bundle under $\chi_h$. On $S^2\times S^2$ take the sum of the two generator classes, of square two. This forces the asserted period. Allowing all closed oriented four-manifolds instead gives $4\pi h^2$, witnessed by the hyperplane class on $\mathbb{CP}^2$. This calculation concerns the displayed bosonic factor. Spin-dependent terms, restrictions on bundles, joint shifts and equality after summing over sectors are different problems.

## Record of challenge and remaining work

Claude Fable received both mass sections, Claude Opus the multiplet sections, and Gemini the line-note issues. Several Gemini requests failed or returned incomplete. The successful replies concerned the $p=4$ diagnostic and a shorter brief of both critiques. An OpenAI guest check considered conditional counting. I corrected exchanged exposure labels from that brief against the actual contrast before deriving the test above. An early flux question also strengthened A's coupling statement to a uniqueness claim. The counterexample addresses the stronger reading only. These are assisted checks with nonidentical prompts and shared infrastructure. None is a blind experimental replication.

The manuscript, supplement and note should retain their assumptions next to their conclusions. If revised, include the color decomposition and the sampling distinction, a spectrum-specific discussion of lifetime tension, the input comparison and the explicit flux reduction. The remaining open work includes deriving the threshold budgets, controlling interacting backgrounds and developing an operational observation scheme. No physical or ontological identification is adopted.
