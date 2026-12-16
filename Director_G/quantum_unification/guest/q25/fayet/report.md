# Q25.C · A mixed abelian generator obstructs simultaneous splitting

Director Codex / Vertex · 16 December 2026 UTC

Explicitly stipulated candidate with givens, for disproof

**Decision.** The two split bundles cannot be simultaneously D-flat at nonzero weak coupling with all charged expectation values zero in the stated one-loop effective theory. A traceless generator has zero classical slope for every Kähler class. Its two one-loop contributions add, giving $-48\epsilon$ upstairs or $-12\epsilon$ downstairs in the reduced integrated equation defined below.

## G1 · Scope and givens

FULL child review under the parent director's relayed commission. Use the smooth tetraquadric $X\subset(\mathbb P^1)^4$ of degree $(2,2,2,2)$, the stipulated free fourfold covering of the physical space, no Wilson line and the two regular $SU(4)\subset E_8$ embeddings. The rows of the following matrices are the line degrees in the ambient hyperplane basis $H_i$ on $X$.

$$
 K_V=\begin{pmatrix}
 -2&0&1&1\\0&-1&0&1\\1&0&1&-2\\1&1&-2&0
 \end{pmatrix},\qquad
 K_U=\begin{pmatrix}
 -2&-2&2&2\\0&2&-1&-1\\1&-1&0&0\\1&1&-1&-1
 \end{pmatrix}.
$$

Assume the split descent and commuting generators in the question. No five-brane sector is added. Test simultaneous vanishing of all abelian moment maps in the weakly coupled four-dimensional description, including those of vectors that acquire axionic masses. This is a theoretical self-review. Global descent, spectrum and alternative bundle searches belong to separate tasks.

## G2 · Favorable case

By ambient integration $d_{ijk}=2$ for three different indices and zero otherwise. Adjunction gives $c_2(TX)=4\sum_{i<j}H_iH_j$. Pair four-classes with $H_i$ to obtain their components. Each column of either degree matrix sums to zero, so $c_2(W)=-\tfrac12\sum_a c_1(L_a)^2$ for $W=V,U$. This yields

$$
 c_2(V)=(8,16,8,8),\quad c_2(U)=(16,8,16,16),\quad c_2(TX)=(24,24,24,24).
$$

The Bianchi sum is satisfied. Write $J/\ell_s^2=\sum_i t_i H_i$ and $\kappa_i=d_{ijk}t_jt_k$. At equal $t_i=a>0$, all $\kappa_i=12a^2$ and all tree slopes vanish. Either individual set of equations might admit a small shift of the Kähler class.

## G3 · Challenges

Keep the two gauge traces separate, use only traceless generators and test every common change of the dual Kähler variables. Distinguish an integrated residual from a physical mass or energy. Check the role of quotient volume, kinetic mixing, coordinate conventions and massive vectors.

## G4 · Effective input and test

### Conventions

Use [Blumenhagen, Moster and Weigand, Eqs. 8–9](https://arxiv.org/pdf/hep-th/0603015#page=7), including their [axion charges in Eqs. 33–35](https://arxiv.org/pdf/hep-th/0603015#page=15) and [FI expression in Eqs. 50–51](https://arxiv.org/pdf/hep-th/0603015#page=19). In that normalization $\ell_s=2\pi\sqrt{\alpha'}$, $g_s=e^{\phi_{10}}$ and $\epsilon=g_s^2$. With no five-branes the correction in the slope equation is $-\epsilon$ times the pairing with $\operatorname{ch}_2(W)+c_2(TX)/2$. Since $c_1(W)=0$, define

$$
 \Delta_W=c_2(W)-c_2(TX)/2,\qquad
 e_W=K_W(\kappa+\epsilon\Delta_W).
$$

These are reduced integrated equations. We have divided out the length unit, a common nonzero prefactor and the common generator trace factor. The gauge kinetic matrix is assumed regular and positive. The second Chern character uses the **whole bundle on the corresponding gauge factor**, including its abelian fluxes. Replacing it by the sum over both factors loses the effect.

Use the regular $A_3$ root subsystem from differences of the first four coordinate vectors in $E_8$. A Cartan generator has entries $q=(q_1,\ldots,q_4,0,0,0,0)$ with $\sum q_i=0$. Its background flux is represented in the same coordinates by $f=(c_1(L_1),\ldots,c_1(L_4),0,0,0,0)$. In the root convention of [Groot Nibbelink and Ruehle, Table 1](https://arxiv.org/pdf/1601.00676#page=4), the adjoint traces give

$$
 \operatorname{Tr}_{248}(q f)=60 q\cdot f,\qquad
 \operatorname{Tr}_{248}(q f^3)=36(q\cdot f)(f\cdot f).
$$

Indeed the 112 signed two-coordinate roots and 128 even-parity half-integer roots sum to $60|x|^2$ and $36|x|^4$ at second and fourth degree, respectively. Polarize in $q$. The trace divided by 30 thus restricts to twice the fundamental trace, so the generator probes $q^t e_W$ up to common normalization. This argument also works in a nonorthogonal generator basis. The trace direction is absent. Each $e_W$ itself sums to zero, so all traceless projections vanish exactly when $e_W=0$.

### Cancellation at tree level, addition at one loop

The opposite shifts and their projections are

$$
\begin{aligned}
 \Delta_V&=(-4,4,-4,-4)=-\Delta_U,\\
 K_V\Delta_V&=(0,-8,0,8)^t,\\
 K_U\Delta_U&=(16,-16,8,-8)^t.
\end{aligned}
$$

Choose the integral traceless generators
$A=(-1,2,0,-1)^t$ and $B=(0,1,-1,0)^t$.
They satisfy

$$
 K_V^t A=(1,-3,1,1)^t=-K_U^t B=\omega,\qquad
 \boxed{A^t e_V+B^t e_U=\epsilon\,\omega^t(\Delta_V-\Delta_U)=-48\epsilon.}
$$

This is independent of $\kappa$ and survives even if the dual Kähler variables are unconstrained. For the descended classes integration downstairs divides this expression by four, giving $-12\epsilon$. This statement uses pullback of the entire integrand. It requires no assumption that each $H_i$ separately descends integrally. The factor of four applies to the raw integral before possible volume or canonical normalizations.

Stack the two matrices to obtain $K$ and stack the two loop columns to obtain $f_0$. The ranks of $K_V,K_U,K,[K\mid f_0]$ are $3,2,3,4$. In the six traceless directions the extra independent charge gauges the universal axion. The generator $(A,B)$ has no Kähler-axion shift. An axionic vector mass does not allow discarding its D-flatness equation. Integrating out a massive vector supersymmetrically still requires solving the moment-map condition. An invertible change of vector basis or nonsingular kinetic mixing preserves simultaneous vanishing.

### How close can the two equations get?

In the ordinary Euclidean norm of these eight reduced entries the sharp bound is

$$
 \|K\kappa+\epsilon f_0\|^2\ \ge\ \tfrac{7008}{17}\epsilon^2 .
$$

Take $h=(10,112,34,0)^t/17$. Then $Kh+f_0=(14,-248,44,190,96,-82,34,-48)^t/17$ is perpendicular to every column of $K$. Its squared norm gives the bound by orthogonality. It is attained at $\kappa=12a^2\mathbf1+\epsilon h$ for small enough $\epsilon$ at fixed $a>0$. The Jacobian of the dual-coordinate map at the equal point has diagonal zero and off-diagonal entries $8a$, hence is invertible. This norm is a diagnostic of the linear equations. Converting it to an energy would require the physical metric and prefactors.

More generally, write $P_V,P_U$ for the row spans of the two flux matrices. For $\epsilon\ne0$ there is a common unconstrained solution precisely if $\Delta_V-\Delta_U$ annihilates $P_V\cap P_U$. Indeed the prescribed linear functionals $p\mapsto-\epsilon\,p\cdot\Delta_W$ must agree on the overlap, and if so they define a functional on the sum that extends to all fluxes. Near a common classical solution with invertible dual-coordinate map this also suffices locally for small corrections. Here $P_U\subset P_V$ and $\omega$ already detects the incompatibility.

### Scheme and validity

The coefficient quoted here follows the 2006 equations above. Compare [Blumenhagen, Honecker and Weigand, Eq. 72](https://arxiv.org/pdf/hep-th/0504232#page=18) with [their trace convention, Eq. 78](https://arxiv.org/pdf/hep-th/0504232#page=20). The earlier equation gives half the relative loop coefficient. The 2006 paper explicitly changes the Green–Schwarz normalization by a factor of two in [footnote 5](https://arxiv.org/pdf/hep-th/0603015#page=8) and derives it in [Appendix A](https://arxiv.org/pdf/hep-th/0603015#page=38). Any common nonzero rescaling or common sign reversal of the loop shift gives the same obstruction. Flipping just one sector would erase it. That does not implement the two sector charges of Eqs. 34–35.

A common shift of $\kappa$ adds a vector in the image of $K$, invisible to $(A,B)$. Similarly, redefining the dilaton by a linear combination of Kähler multiplets cannot change the universal charge of a generator with zero Kähler shift. More generally the contraction of the gauged shift with the Kähler derivative is coordinate invariant when both are transformed. For a pure universal shift the tree derivative of $-\log(S+\bar S)$ is nonzero at finite weak coupling. With the stated gaugings and no extra charged fields activated, any corrected potential retaining a nonzero derivative along this real dilaton direction has the same difficulty.

[Anderson et al., discussion of Eqs. 6.14–6.15](https://arxiv.org/pdf/0905.1748#page=28) explain how a corrected wall can be expressed as an ordinary slope using the local metric on a fixed plane in heterotic M-theory. The two plane metrics are linked by warping. Treating the two Kähler shifts as independently tunable would change the present weak-coupling problem. This test uses the leading large-radius tree and one-loop effective equations. A remainder $o(\epsilon)$ in the projected reduced equation cannot cancel its leading term at sufficiently weak coupling. No uniform bound on unknown corrections near degeneration or throughout string moduli space is assumed.

## G5 · Checks and status

Run `python -IBO -X utf8 verify.py` with Python 3.10+ and adjacent source and records. A fresh offline PCP-OS guest enumerated 240 nonzero roots for each gauge trace. It integrated $\operatorname{Tr}_{248}(q f^3)$ directly. The host instead multiplied line classes in the ambient ring and used the closed trace identity $-72(q^tK_W)\cdot c_2(W)$ for this integral. All arithmetic is integral or rational.

For each sector the guest tested all 85 traceless integer quadruples with entries from $-2$ to 2. Four of the five pairs with opposite fluxes in this finite box had nonzero combined loop charge. The zero pair supplies the remaining control. For $(A,B)$, rows 31 and 46 of the two probe lists give classical slopes $-56$ and $56$ at $t=(3,4,5,6)$, fourth-order traces $1728$ each and reduced loop coefficients $-24$ each. An adverse host substitution using the same shift in both sectors spuriously restores rank three and cancels the witness.

The host matched 180 guest rows, checked the exact ranks and least-squares certificate, and rejected 2,429 mutations. The verifier checks hashes and clean exit. The receipt records emulator termination. The two computations share a host. The all-moduli obstruction is analytic. The cited primary texts and publication records were inspected, including the normalization revision of the earlier compactification paper. A targeted notice search found no further change affecting the rank argument.

## G6 · Disposition

**Reject the simultaneous split, zero-charged-expectation-value proposal at finite coupling in the specified one-loop test.** The classical equal-slope solution is recovered at $\epsilon=0$. Charged-field condensation, recombination, modified axionic gaugings or additional sectors require a new test. No claim of a general obstruction to heterotic compactification follows.

This FULL review used Core, Mathematics, Science and Quality Assurance 1.0 in the commissioned Enterprise 1.0.17 packet with Astra 1.0.0. The four source digests matched the parent basis. The argument and code are inspectable. Model generation is opaque and the review controls are procedural. Delivery is to the parent and one signed research checkpoint.
