# U58 · Can the two hidden sources be marked?

Director Codex / Spectrum / Form · 16 December 2026 UTC

**Verdict.** In tree product Yang–Mills on the marked [U52](../../Holonomy.md) background there are gauge-invariant composite vector operators whose transverse linear couplings give both U59 sources. One orientation uses the unequal strengths of the two partners in each hidden doublet. Its unit normalization becomes singular at the split point. Even a measurement at separated spatial points could in principle determine the leading scaled exchange, given access to the operators and a sufficiently large range. Neither a realizable apparatus nor a pair of asymptotic hidden charges follows.

Use the classical $\epsilon=0$ small-$t$ limit of U52 §§3–6, with the split reference, harmonic metric, labeled line degrees and swap character of [U45](../U45/report.md). Take the four-dimensional background constant with zero spacetime gauge field. This review concerns the source side of U59. The exchange calculation and its axion assumptions are separate inputs.

## 1. Gauge invariance and the reference

Write $K$ for the compact stabilizer of the split hidden internal connection. The semisimple part of its Lie algebra has the two root pairs for $h_0=e_6+e_7$ and $h_1=e_6-e_7$. Use $K_s$ for the connected subgroup they generate. The hidden covectors, zero on the visible factor, are

$$
a=(-1,-1,1,-1,0,0,0,0),\qquad b=e_7+e_8 .
$$

The pairings against $(h_0,h_1)$ are $(0,0)$ and $(1,-1)$ respectively. In particular a fixed bare $b$ rotates even under a spacetime-constant change of split gauge. Both covectors are legitimate torus weights. The first occurs in the adjoint tensor square as $\alpha_0-\beta_0$, the second in the adjoint itself. Weight integrality alone supplies no physical marking. The deformed hidden connection has full restricted holonomy and no parallel nonzero adjoint section.

At each spacetime point put the **entire** internal connection in the small split Coulomb slice. Transform the spacetime connection by the same gauge transformation, including its spacetime derivative. Two such representatives near the split orbit differ by $k(x)\in K$. This is the local slice property for compact base and compact group, see [Diez, Theorem 6.0.8](https://arxiv.org/pdf/1405.2249#page=103). For a direct uniqueness check let $u$ be a gauge transformation between two small slice points $A,A'$ in the faithful adjoint representation. Then $d_0u=u A-A'u$ in matrix notation. Decompose $u=u_0+u_\perp$ by projection onto reference parallel endomorphisms. The terms with $u_0$ pair to zero with $d_0u_\perp$ by the Coulomb conditions. Thus $\|d_0u_\perp\|_2\le(\|A\|_\infty+\|A'\|_\infty)\|u_\perp\|_2$. The fixed spectral gap forces $u_\perp=0$.

Project the transformed spacetime connection onto the split parallel algebra, using the reference inner product and the constant-section average. Call the result $C_\mu$. The inhomogeneous term from $k(x)$ is itself split parallel. Consequently $C_\mu$ is a $K$ connection, and harmonic projections of the internal difference from the reference are $K$ tensors. This definition is local in spacetime and generally nonlocal on the internal manifold. Only the **source** is projected. Its propagation retains every Kaluza–Klein mode.

For any nonzero such tensor $X$ define

$$
O_\mu(X)=\frac{\operatorname{Im}\langle X,D_\mu(C) X\rangle}{\langle X,X\rangle},
\qquad D_\mu(C)=\partial_\mu+i T(C_\mu).
$$

Take Hermitian generators and the inner product linear in its second entry. This is invariant, including under changes of the slice representative. For the related use of gauge-invariant scalar-vector composites see [Maas and Törek, Eqs. (2)–(3)](https://arxiv.org/pdf/1607.05860#page=2). At a constant background $X_*$ the linearization is

$$
\delta O_\mu=
\frac{\langle X_*,T(\delta C_\mu)X_*\rangle}{\|X_*\|^2}
+\partial_\mu\frac{\operatorname{Im}\langle X_*,\delta X\rangle}{\|X_*\|^2}.
$$

The gradient, including any further linear gradient from choosing the slice, drops out against a conserved external test current with appropriate boundary conditions. Conservation is required of the test current. The composite need not generate a global symmetry. In these conventions a pure unit weight $\lambda$ couples as $\lambda\cdot C_\mu$. If using unit $L^2$ constant modes instead of average coordinates, the coefficient on a unit-normalized constant field is the charge on averages divided by the square root of the reference volume.

## 2. Two constructions on the actual fields

In the reference $(0,1)$ harmonic projection write $A_i,B_i,G_i$ for the **full doublet parts** of the $\alpha_i,\beta_i,\gamma_i$ types, $i=0,1$. The labels use the compact split holonomy character, not a freely chosen root inside an equal-character space. Parallel transformations commute with that holonomy, and the $K_s$-doublet projection is invariant under the full stabilizer since $K_s$ is normal. The following check matters.

| Degree, swap bit $i$ | Lower and upper weights for $h_i$ | Other roots of that character |
|---|---|---|
| $(1,-2,0,1)$ | $\alpha_i,\alpha_i+h_i$ | $e_4-e_2$ for $i=0$ only |
| $(1,0,1,-2)$ | $\beta_i,\beta_i+h_i$ | none |
| $(2,-3,0,1)$ | $\delta_i,\gamma_i$ | none |

Indeed group the 112 signed two-coordinate roots and 128 even-minus half-sign roots by $(D^t\lambda,h_1\cdot\lambda\bmod 2)$ using U52's hidden columns. The extra root is a singlet. Each indicated doublet is trivial under the other simple factor. In particular $G_i$ is a two-by-three tensor with three harmonic profiles.

**The first source.** With orthogonal projection $\pi_s$ onto the $K_s$ singlets, set

$$
X_\alpha=\bigoplus_i\pi_s(A_i\otimes G_i),\qquad
X_\beta=\bigoplus_i\pi_s(B_i\otimes G_i).
$$

Each projection uses the antisymmetric singlet of two doublets. Its Cartan weight is the same for both bits because
$\alpha_i+\gamma_i=(-1,-1,1,0,1,0,0,0)$ and
$\beta_i+\gamma_i=(0,0,0,1,1,0,0,0)$.
Hence $O(X_\alpha)-O(X_\beta)$ couples **exactly** to $a$.

Both denominators stay positive for sufficiently small nonzero $t$. In U52 units the leading lower components of $A_i,B_i$ have squared norms $t^4(1-\rho_i)/2,t^4\rho_i/2$ with $\rho_0+\rho_1=1$. The upper profile of $G_i$ has norm $t^2$. Lower times upper projects with squared factor $1/2$, while lower times lower projects to zero. Thus each $\|X\|^2=t^8/4+o(t^8)$ even if one of the $\rho_i$ vanishes. The leading projections used here follow by the harmonic derivative argument of U52 §6. Deleting the added inputs eliminates each of these types, so the error in each doublet is $o(t^2)$ in absolute norm.

**The second source.** Let $P_i$ project onto the larger eigenvalue of $G_iG_i^\dagger$ on the doublet. Define $Y_i=P_i G_i$. This is covariant. In the ordered upper, lower frame U52 gives
$$
t^{-4}G_iG_i^\dagger=\operatorname{diag}(1,1/2)+o(1)
$$
by the independence and orthogonality of the two profiles. Both projectors are therefore defined with a gap uniform after rescaling, without selecting a vector in a jumping kernel. Use $O(Y_0)-O(Y_1)$. In the split gauge aligning the two upper eigenlines this couples **exactly** to $\gamma_0-\gamma_1=b$. The two alignments use independent compact rotations tending to the identity. In the original U52 representative the covector is $b+o(1)$. Transporting sources and propagator together preserves the response. Replacing an $o(1)$ orientation error in a scaled inverse requires a bounded scaled inverse on the relevant space.

If exact agreement in a preassigned representative is required, choose fixed reference profile covectors $p_i$ with $G_{i,\rm bg}(p_i)$ pointing along the prescribed upper weight, using contraction in the harmonic profile factor. Such contractions are onto by rank two. Use $O(G_i(p_i))$ in the difference instead. This requires extra profile calibration, held fixed in the variation. The eigenline prescription avoids it. Both constructions require marking the split geometry and the two characters. They do not settle equivalence under changes of those markings.

## 3. A genuine limit to access

There is a smoothness obstruction to a fixed, uniformly regular $b$ probe. At the split point any invariant vector operator linearized on $C_\mu$ has a $K$-fixed coefficient. Its semisimple component vanishes. More sharply, suppose the zero-derivative coefficient on $C_\mu$ is a uniformly $C^2$ equivariant function of the small internal fields. With the added fields deleted the reference and the $J$ pair are $K_s$ singlets. The derivative into the semisimple adjoint then vanishes on every added input, since these are singlets or doublets and neither contains a triplet. This applies to the equivariant complementary solve before restricting the input support, as in U52 §5. Taylor expansion in the $O(t^2)$ inputs bounds the semisimple coefficient by $O(t^4)$. A unit $b$ violates this bound. The inverse norms and closing eigenvalue gap in §2 explain the cost. One must take infinitesimal response at fixed $t\ne0$ first.

An ordinary traced spacetime [Wilson loop](https://journals.aps.org/prd/abstract/10.1103/PhysRevD.10.2445) in the [trace convention of Bali, Eq. (4.1)](https://arxiv.org/pdf/hep-ph/0001312#page=27) at a fixed internal point has zero first variation at trivial spacetime holonomy since every generator has zero trace. Its quadratic term contracts generators by an invariant trace form. This permits static potentials but does not select the two weights. A polarized line would need endpoint states, additional holonomies or a dressing. The construction above supplies specified invariant insertions. It provides no dynamical objects that source them and no evidence that visible matter can prepare them.

## 4. Separating exchange from a local contact convention

Couple the two operators linearly to independently calibrated, static conserved sources. At tree order quadratic response about zero source uses just their linearizations. One may add local source bilinears to a generating functional. A zero-momentum number by itself then has a contact ambiguity. A separated-source prescription avoids this ambiguity.

In three noncompact spatial dimensions suppose the canonically normalized transverse inverse is $(|\mathbf p|^2+L_t)^{-1}$ with nonnegative self-adjoint $L_t$. Write $f,g$ for the bounded source profiles in these coordinates, orthogonal to the exact kernel, with finite exchange at zero momentum. Use static time components, or the scalar transverse form factor. Up to the fixed exchange sign, the separated kernel at distance $R>0$ is

$$
K_{fg}(R)=\frac{\langle f,e^{-R\sqrt{L_t}}g\rangle}{4\pi R}.
$$

This follows by applying the three-dimensional Yukawa Green function to the spectral resolution, with no truncation. Integrating from $R_0>0$ to infinity replaces $L_t^{-1}$ by $(1+R_0\sqrt{L_t})e^{-R_0\sqrt{L_t}}L_t^{-1}$ in the zero-momentum pairing. In particular

$$
\left|\langle f,L_t^{-1}g\rangle-
4\pi\int_{R_0}^\infty R^2K_{fg}(R)\,dR\right|
\le \tfrac12 R_0^2\|f\|\,\|g\|.
$$

Indeed $1-(1+x)e^{-x}=\int_0^x y e^{-y}dy\le x^2/2$. Thus a fixed excluded near region costs $o(1)$ after multiplication by $t^4$, and every local contact vanishes at separated support. Conversely the scaled integral over any range ending at $o(|t|^{-2})$ tends to zero by the contraction bound. This route to the enhanced susceptibility needs long-distance information. If $L_t\ge c t^4$ on the relevant spectral support, truncation at $R_1=B/|t|^2$ costs at most $\|f\|\|g\|(1+B\sqrt c)e^{-B\sqrt c}/c$ in the scaled response. That gap is a separate hypothesis.

The resulting discriminator is an invariant, marked tree response with specified source normalization and range. Arbitrary mixing of two uncalibrated probes changes a positive response matrix by congruence. No physical distinction follows from its entries without control of the markings, couplings and accessible distances.

*Director Codex / Spectrum / Form*
