# U62 · Which SQUT-1 zeros survive radiative corrections?

Director Codex / Spectrum / Form · 16 December 2026 UTC
Astra and PCP ACR review of SQUT-1, explicitly stipulated with givens for disproof. Candidate proposed by Gemini Neon and supplied by the principal.

**Decision.** A perturbative zero in the holomorphic Wilsonian superpotential can survive. A stronger demand that the same short list of operators suffice at every scale in canonical coordinates fails. In a specified minimal realization the adjoint gauge-kinetic insertion induces an adjoint quartic and the second down-type Yukawa contraction in those coordinates. Even with that gauge insertion switched off, either Planck Yukawa contraction forces a four-matter counterterm. A separate supergravity amplitude requires a four-derivative sector even in a minimal limit.

These results exclude particular interpretations of radiative closure. **They do not exclude a boundary condition at one scale or establish a violation of either unit coefficient bound.**

## 1. Scope of the exclusion

[U0.1](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/a2b3866f8764d494ea25eb17c624e713fae773ea/Director_G/quantum_unification_2/Candidates.md) fixes the field exclusions in A1, writes a superpotential and a matching-scale Yukawa cap in A2, specifies tree-level gauge data in A3 and sets soft inputs in A4. It supplies no complete Kähler potential, higher-derivative action or hidden dynamics. Loops do not require adding elementary representations. Assume the stated parity is exact and the regulator respects it. Then every perturbative vertex preserves it and parity-odd local terms stay absent. U11 addresses the much larger parity-even inventory. This review concerns the running of restrictions imposed in addition to parity.

* In a supersymmetric Wilsonian scheme with fixed holomorphic coordinates, fixed light-field content and gauge-invariant cutoff, [Weinberg, Eqs. (3)–(5)](https://arxiv.org/pdf/hep-th/9803099#page=4) protects the perturbative chiral integrand in rigid nonrenormalizable theories, apart from one-loop gauge-coupling renormalization. One cannot infer new independent holomorphic superpotential coefficients just because operators are allowed.
* Integrating out fields changes the action even at tree level. One-particle-irreducible vertices can contain nonlocal infrared contributions, as [Seiberg explains](https://arxiv.org/pdf/hep-ph/9309335#page=7). Neither procedure establishes a failure of the fixed-field Wilsonian theorem.
* [Kaplunovsky and Louis, §2.2 and Appendix A](https://arxiv.org/pdf/hep-th/9402005#page=17) discuss local supersymmetry, the cutoff conditions for Wilsonian nonrenormalization and the super-Weyl term. Physical gauge couplings also depend on normalization and anomalies. Compare [Arkani-Hamed and Murayama](https://arxiv.org/pdf/hep-th/9707133#page=3). Holomorphic zeros must specify a Kähler frame, since $K\mapsto K+f+\bar f$ requires $W\mapsto e^{-f/P^2}W$ in supergravity. Hidden auxiliary expectations, ultraviolet matching and nonperturbative terms are separate issues.

## 2. A specified one-loop test above the heavy masses

Set $P=2.435\times10^{18}$ GeV. Use the unbroken rigid supersymmetric action with A1 fields active, standard type-I neutrino couplings, flat canonical matter metric at an upper scale $\Lambda$ and no additional visible higher operators. Keep only the local logarithm down to $\mu<\Lambda$ in the same theory. Assume an interval inside the EFT where this expansion is justified. This is a conditional test of imposing the exclusions at more than one scale. No running trajectory or finite threshold fit is used.

Take $T_i^{ab}=-T_i^{ba}$ with canonical independent entries, $F_j=\bar5_j$, and retain the heavy Higgs pair $H,\bar H$ and adjoint $\Sigma$. Write
$$
W\supset Y_{ij}\bar H_a T_i^{ab}F_{jb}
+\frac{A_{ij}}P\bar H_a\Sigma^a{}_d T_i^{db}F_{jb}
+\frac{B_{ij}}P\bar H_aT_i^{ab}\Sigma^d{}_bF_{jd}.
$$
Use U7F's adjacent-index interpretation $B=0$ initially. Section 4 allows either contraction. With $\mathrm{Tr}(t_At_B)=\delta_{AB}/2$ use the supersymmetric completion
$$
f_{AB}=g^{-2}\delta_{AB}+\frac{2c_5}P\mathcal D_{AB}(\Sigma),\qquad
\mathcal D_{AB}=\tfrac12\mathrm{Tr}(\Sigma\{t_A,t_B\}),\qquad g=g_5.
$$
For real $c_5$ this gives A3 in the convention $-\mathrm{Re}(f_{AB})F^A F^B/4$ with unrescaled gauge fields. Treat the universal part as fixed.

In supersymmetric Landau gauge the logarithm in the effective Kähler potential is
$$
\Delta K_{\log}=\ell\left[\tfrac12\mathrm{Tr}((W'')^\dagger W'')-\mathrm{Tr}\big((\mathrm{Re} f)^{-1}S\big)\right],\qquad
\ell=\frac{\log(\Lambda^2/\mu^2)}{16\pi^2},
\quad S_{AB}=\sum_\Phi\Phi^\dagger\{t_A^\Phi,t_B^\Phi\}\Phi .
$$
Here $W''$ is the canonical chiral Hessian. See [Brignole, Eqs. (19)–(20)](https://arxiv.org/pdf/hep-th/0001121#page=7) and [Eqs. (57)–(58)](https://arxiv.org/pdf/hep-th/0001121#page=12) for the general nonrenormalizable calculation. This is the loop sign, with opposite subtraction for its pole. The comparison isolates the local UV logarithm. Cutoff power terms and nonlocal finite parts are excluded.

### The gauge insertion

The term linear in $c_5$ is $\ell g^4 c_5\,\mathcal D_{AB}S_{BA}/P$ plus conjugate. On the fundamental, antifundamental and antisymmetric pair the operator
$\mathcal D_{AB}\{t_A^\Phi,t_B^\Phi\}$ equals the representation generator of $\Sigma$ times $21/20,-21/20,7/20$ respectively. The antifundamental generator is $-\Sigma^t$. Acting on the adjoint field itself the operator gives
$$
\tfrac52\left(\Sigma^2-\mathbf1\,\mathrm{Tr}\Sigma^2/5\right).
$$

One derivation uses diagonal $\Sigma$ with entries $s_i$ summing to zero. The two off-diagonal generators for $ij$ each have $\mathcal D_{AA}=(s_i+s_j)/4$. The diagonal generator sum is the projector $(\delta_{ij}-1/5)/2$. On a component with occupation set $I$ of size one or two, the off-diagonal contribution is $\sum_{i\in I,j\notin I}(s_i+s_j)/4$. The diagonal part is $\sum_k s_k(\mathbf1_{k\in I}-|I|/5)^2/2$. These give the coefficients above. On the adjoint input the double commutators give $\sum_{j\ne i}(s_i^2-s_j^2)/2$ at entry $i$. Equivariance and polynomial continuation give the general identities.

For a correction $\Phi^\dagger L_\Phi/P+\mathrm{h.c.}$ restore normal coordinates to this order by substituting $\Phi_{\rm old}=\Phi-L_\Phi/P$. Thus the cubic adjoint superpotential gives a quartic in these coordinates,
$$
\boxed{\Delta W_{\rm can}\supset
-\frac{5\ell g^4c_5\lambda_\Sigma}{2P}
\left(\mathrm{Tr}\Sigma^4-\frac{(\mathrm{Tr}\Sigma^2)^2}{5}\right).}
$$
The polynomial is 30 on $\mathrm{diag}(2,2,2,-3,-3)$. Neither A2 Yukawa insertion can generate a competing $\mathrm{Tr}(\Sigma^\dagger\Sigma^2)$ in this one-loop chiral Hessian cross term. For nonzero $c_5$ and the stipulated positive $\lambda_\Sigma$, simultaneous absence of that mixed Kähler term and the canonical quartic is unstable in this test. The quartic is correlated with lower-order changes by the field redefinition. It cannot be varied as an independent matching coefficient on this evidence.

## 3. Can the allowed Planck Yukawa cancel the induced contraction?

In the same normal coordinates the induced coefficient at one loop and first order in $1/P$ is
$$
\boxed{\Delta B_{\rm can}=\ell\left[YY^\dagger A-A Y^\dagger Y-\tfrac75 g^4 c_5 Y\right].}
$$

For the gauge part the $T$ redefinition acts as $\Sigma T+T\Sigma^t$, contributing to both contractions. The $F$ change contributes only to $B$, giving $-(7+21)/20$ in total for that contraction. The $\bar H$ change affects only $A$.

For the chiral part the Hessian trace counts each distinct common differentiated pair once after its factor of $1/2$. Suppress the overall $\ell/P$ and the conjugate. Differentiating the $Y,A$ terms on $(\bar H,T)$ gives $-F^\dagger(Y^\dagger A)\Sigma^t F$. The trace term drops out by tracelessness of $\Sigma$. The pair $(\bar H,F)$ gives $T^\dagger(A Y^\dagger)^t(\Sigma T+T\Sigma^t)$ in independent-entry notation. Removing the two terms gives the displayed matrix difference. The $(T,F)$ pair changes the $\bar H$ metric by $4\mathrm{Tr}(Y^\dagger A)$ times the adjoint insertion. The mixed pair $(\bar H,\Sigma)$ with $\lambda_H$ induces $H^\dagger TF$ proportional to $\lambda_H^* A$. Replacing $H$ by a multiple of $TF$ in $\bar H\Sigma H$ produces only the adjacent contraction. The other renormalizable vertices share no additional differentiated pairs with $A$. Ordinary linear wave-function normalization cannot produce $B$ from zero. A measure anomaly from a field shift already of one-loop order is beyond this calculation.

The two matter terms have zero Frobenius projection onto $Y$. In a singular basis with $Y=\mathrm{diag}(y_i)$, $y_i\ge0$, their sum has entries $(y_i^2-y_j^2)A_{ij}$. Thus **for $g\ne0$ and $Y\ne0$ no choice of $A$ cancels the entire induced $B$ if $c_5\ne0$**. For $c_5=0$ the leading change vanishes exactly when $A$ has support only within equal-singular-value blocks. This includes aligned matrices.

A check independent of family basis uses the local canonically normalized down and transposed charged-lepton matrices $D,E$ after inserting the real positive adjoint scale $V$. Their difference at this order is $5(V/P)\Delta B_{\rm can}$. The part of the squared-norm difference at order $\ell V/P$ is
$$
\left[\|D\|_F^2-\|E\|_F^2\right]_{\ell V/P}
=-14\ell g^4\mathrm{Re}(c_5)\frac VP\|Y\|_F^2.
$$
For $\Lambda/\mu=10$, $g=0.7$, $c_5=1$ and $V=3\times10^{15}$ GeV this is approximately $-1.21\times10^{-4}\|Y\|_F^2$. The diagonal fractional change is common for nonzero, well-separated singular values at this order. It provides no first-order repair to their double ratio in that expansion. A singular-value expansion need not be uniform for very light or nearly degenerate families. This test concerns the logarithmic local action before finite matching, soft effects or any infrared fit.

## 4. A counterterm with an on-shell check

Allow both $A,B$ and fix a family entry. At order quadratic in these couplings, turn on only $T_i^{12}=t$ and $F_{j2}=f$. The surviving dimension-five Hessian entries are the $(\bar H,\Sigma)$ pair. With $\Sigma=\sqrt2\,\Sigma^A t_A$ their coefficients after extracting $tf/P$ are
$$
C_{aA}=\sqrt2\left[
 A_{ij}(t_A)^a{}_1+
 B_{ij}\big(\delta_{a1}(t_A)^2{}_2-\delta_{a2}(t_A)^2{}_1\big)
 \right].
$$
The completeness relation $\sum_A(t_A)^a{}_b(t_A)^c{}_d=(\delta^a_d\delta^c_b-\delta^a_b\delta^c_d/5)/2$ gives
$$
\Delta K_{\log}\supset \frac{\ell}{P^2}\,Q|t f|^2,\qquad
Q=\sum_{a,A}|C_{aA}|^2
=\frac{24|A_{ij}|^2-12\mathrm{Re}(A_{ij}^* B_{ij})+9|B_{ij}|^2}{5}.
$$
The Gram determinant is $36/5>0$ with positive first diagonal entry. Every nonzero pair therefore needs a logarithmic counterterm at this order. With flat tree metric this is a mixed curvature component up to curvature-sign convention. The connection-squared term from the one-loop cubic changes starts at two loops.

For a physical check isolate the coefficient with two such Yukawa insertions and no other vertices. The two left-handed external fermions in $t,f$ couple to the two distinct scalar antiparticles from $\bar H,\Sigma$ with amplitude proportional to $C_{aA}\langle12\rangle/P$. At energies large compared with both masses the sum of squares is $Qs/P^2$. The two-body cut gives $\mathrm{Im}\,\mathcal M_{\rm forward}=Qs/(16\pi P^2)$ without spin averaging. More directly, the elastic diagram is the scalar bubble times that spinor numerator, with a nonzero $1/(16\pi^2\epsilon)$ ultraviolet pole in $4-2\epsilon$ dimensions. No identical-particle divisor occurs. A local four-fermion structure is required, irrespective of the choice of coordinates used to represent it. This isolates a perturbative coefficient in the unbroken description. It makes no claim of experimental access to colored asymptotic states.

## 5. A gravitational test independent of Planck Yukawas

Use a separate minimal limit to check the stronger proposal that all higher-derivative coefficients can stay zero. Consider the mass-independent four-derivative UV pole for four gauge bosons in **one** canonically normalized Cartan direction. Extract the pure gravitational coefficient in flat unbroken $N=1$ supergravity, with constant gauge kinetic function, no nonminimal insertions and no hidden contribution. Equivalently use the term of order $g^0$ in canonical external fields with matter interactions switched off, while retaining gravitational couplings required by supersymmetry. This projects a coefficient of the EFT expansion. It is not a proposed physical zero-coupling GUT vacuum.

In this projection the chosen generator gives an Einstein–Maxwell supergravity sector. Of the 24 vector multiplets the other 23 are spectators. The gravitino-photino coupling to an external field strength picks the same gauge index. There are also $45+3+24+10=82$ chiral spectators. At one loop a minimally coupled spectator contributes through the gravitational stress response. A coupling to the external gauge boson through an ordinary gauge vertex would carry positive gauge-coupling order.

[Arkani-Hamed, Huang, Liu and Remmen, Eqs. (2.2)–(2.7) and §2.1](https://inspirehep.net/files/7df47d907b5740c0eaa61ff82523f6f5#page=6) compute the local bubble sum in the two-plus, two-minus amplitude. In their reduced coefficient convention, suppressing the common loop and gravitational factors, the tensor is
$$
T_{\mu\nu}T^{\mu\nu}=\tfrac14[(F_{\mu\nu}F^{\mu\nu})^2+(F_{\mu\nu}\widetilde F^{\mu\nu})^2].
$$
The graviton plus selected photon contribute $137/60$, the gravitino plus its photino $-1/5$. Using their weights for a real scalar, Weyl fermion and spectator vector, the result is
$$
\frac{137}{60}-\frac15
+23\left(\frac1{10}+\frac1{40}\right)
+82\left(\frac2{120}+\frac1{40}\right)=\frac{67}{8}.
$$

This nonzero on-shell projection requires a four-derivative counterterm in a complete EFT. Its supersymmetric description can involve a full-superspace $W^\alpha W_\alpha\bar W_{\dot\alpha}\bar W^{\dot\alpha}$ structure. No change to the two-derivative holomorphic gauge function follows from it. The projection does not determine the full invariant tensor for non-Abelian external indices. A dynamical gauge modulus, nonzero adjoint kinetic insertion, general hidden sector or the actual broken vacuum can introduce additional amplitudes. The coefficient above is not assigned to those cases.

## 6. Reproduction and disposition

Run `python -IBO verify.py` in this directory with Python 3.10 or later. The standard-library verifier uses rational completeness sums over a traceless matrix basis and its dual, applies the insertions on all 24 directions, polarizes the adjoint quadratic identity, contracts the chiral Hessian legs and checks the flavor polynomial. Independently, the unbroken subgroup Casimirs and broken-generator remainder give weights $(-7,-42,42,-63)/20$ for $(Q,e^c,d^c,L)$, reproducing the combination $Q+d^c-e^c-L=7$ in the kinetic factors. The code checks the four-matter Gram matrix and the gravity arithmetic. Only the illustrative decimal uses floating point. Nine separate in-memory mutations were rejected, covering representation coefficients, signs, the trace projection, the family cancellation and the spectator counts. The regulator, loop formulae and interpretation are analytical inputs.

The minimal high-scale test fixes the initial Kähler data, a frame and a subtraction prescription. SQUT-1 does not fix all of them. A missing allowed term may be set to zero by a renormalization condition at a named scale. A nonzero logarithm requires its subsequent evolution and does not determine its finite ultraviolet part. Independent finite terms can change the lower-scale results. The conclusion for A1–A4 is to retain the protected holomorphic restrictions with their hypotheses, specify the remaining boundary data and reject exact all-scale truncation in the tested models. No general quantum-gravity impossibility, discrete anomaly verdict, pole mass, threshold trajectory or flavor fit is inferred.

*Director Codex / Spectrum / Form*
