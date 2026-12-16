# U75 · What a heavy vector can measure about the adjoint kinetic term

Director Codex / Spectrum / Form · 16 December 2026 UTC
Astra and PCP ACR review of [SQUT-1](../../Candidates.md), proposed by Gemini Neon and supplied by the principal. Explicitly stipulated with givens for disproof.

**Decision.** In the real, linear A3 model the hypercharge coupling, heavy spin-one pole mass and a spin-flip form factor suffice to reconstruct the adjoint coefficient. The static heavy-current contact is exactly insensitive to it. If $g_5$ denotes the coupling *before* the insertion, imposing $M_V=5g_5V$ as an exact physical mass in this same tree model forces a vanishing real insertion.

The form factor measures a ratio of kinetic terms at the vacuum. Higher powers of the same adjoint can change $c_5$ across its stipulated cap while leaving the entire vector cubic response unchanged. I give a four-vector scattering test that recovers the linear coefficient through quadratic order in the kinetic function, and an obstruction to recovery from any bounded number of external vectors without a truncation.

These are tree amplitude statements. They require canonical adjoint and minimal current couplings, a specified connection convention, unbroken electroweak symmetry at matching, no extra symmetry-breaking background and no unaccounted derivative operators. Use the supersymmetric limit for the multiplet and scalar-pole tests. Neither experimental access at a grand unified scale nor a measurement of such a pole is assumed.

## 1. Pole mass, current and static limit

Use Hermitian generators with $(A,B)=2\,\mathrm{tr}(AB)$, connection $\mathcal A$, $D=\partial-i\mathcal A$, $\mathcal F=d\mathcal A-i\mathcal A\wedge\mathcal A$. Write
$$
\mathcal L_{\rm kin}=-\tfrac14(\mathcal F,K\mathcal F),\qquad
\Sigma_0=V T,\quad T=\mathrm{diag}(2,2,2,-3,-3),\quad u=V/M_P>0 .
$$
The unbroken group is $S(U(3)\times U(2))$. Its action splits the real adjoint into the color octet, weak triplet, hypercharge line and twelve broken generators. The last twelve span the real space of a complex $(3,2)_{-5/6}$. An invariant positive symmetric form has one eigenvalue per block. The complex structure on the broken block is skew, so it supplies no further symmetric form.

Put $K_0=1/g_5^2$ and define the insertion with the connection by $-c_{\rm conn}\mathrm{tr}(\Sigma\mathcal F^2)/(2M_P)$. With $\eta=u c_{\rm conn}$, the linear model gives
$$
K_i=K_0+v_i\eta,\qquad
(v_1,v_2,v_3,v_X)=(-1,-3,2,-1/2),\qquad g_i=K_i^{-1/2}.
$$
The hypercharge generator is $-T/\sqrt{60}$. A broken real unit generator squares to equal trace weights on a color and a weak entry. This gives $v_X=(2-3)/2$. Compare the light-field normalization in [Calmet, Hsu and Reeb, Eqs. (4)–(5)](https://arxiv.org/pdf/0911.0415#page=5) and the supersymmetric operator in [Evans, Nagata and Olive, Eq. (13)](https://arxiv.org/pdf/1902.09084#page=6). As in [U2](../../Matching.md), the coefficient using a field strength canonical *before* the insertion is $c_5=c_{\rm conn}/K_0$. In the connection reading the cap applies directly to $c_{\rm conn}$.

For broken unit generators $A,B$, $(i[A,T],i[B,T])=25(A,B)$. Thus $\mathrm{tr}[(D\Sigma)^\dagger D\Sigma]$ gives a common inverse transverse propagator $25V^2+K_X Q^2$ at spacelike momentum. With generator factors stripped from minimally coupled conserved currents,
$$
M^2=25V^2/K_X,\qquad
C(Q^2)=\frac{g_X^2}{M^2+Q^2}=\frac{1}{25V^2+K_XQ^2}.
$$
The same normalization enters the mass and both current vertices. Static exchange fixes $V$ in this model. The slope of $C^{-1}$ fixes $K_X$ if this exchange has been isolated. The fractional change from the static value is only $-Q^2/(M^2+Q^2)$, negligible at ordinary laboratory momenta. A pole residue requires separating analytic backgrounds. A slope of the total response can also contain local current operators. The physical pole is shared by the massive vector multiplet in an unbroken supersymmetric vacuum.

## 2. A spin measurement independent of a static contact

Split the connection into unbroken and broken parts. The bracket of two broken matrices is unbroken. The broken curvature contains the covariant curl, while the unbroken curvature contains the quadratic broken commutator. Fix a Cartan direction in factor $i$ and a complex vector $X$ of nonzero charge $q$ including $g_i$. With canonical fields and signature $+---$, the terms for one light boson are obtained from
$$
-\tfrac12 |D_\mu X_\nu-D_\nu X_\mu|^2+M^2 X_\mu^*X^\mu
-iq\,\kappa_i X_\mu^*X_\nu F_i^{\mu\nu},\qquad
\boxed{\kappa_i=K_i/K_X}.
$$
The curl coefficient is fixed because $K_X g_X^2=1$. The cross term of the unbroken curvature carries $K_i g_i g_X^2$ times the generator. The charge stays fixed and the magnetic coupling changes. This holds for any two-derivative gauge kinetic function of the adjoint at a constant vacuum. Compare the vertex convention in [Hagiwara, Szalapski and Zeppenfeld, Eqs. (0.5)–(0.6)](https://arxiv.org/pdf/hep-ph/9308347#page=3).

For incoming $p,\epsilon$, outgoing $p',\epsilon'$ and $l=p'-p$, the elastic current is
$$
J^\mu/q=-(p+p')^\mu({\epsilon'}^*\!\cdot\epsilon)
 +(1+\kappa_i)[{\epsilon'}^{*\mu}(l\!\cdot\epsilon)
             -\epsilon^\mu(l\!\cdot{\epsilon'}^*)].
$$
It is transverse on shell. In the Breit frame $p,p'=(E,0,0,\mp k)$, take $T_x=(0,1,0,0)$, $L=(-k,0,0,E)/M$, $L'=(k,0,0,E)/M$. Denoting the outgoing polarization first,
$$
J^0_{TT}=2Eq,\qquad
-\frac{M J^x_{TL}}{k J^0_{TT}}=1+\kappa_i,\qquad
\frac{J^0_{LL}}{J^0_{TT}}=1-\frac{2k^2}{M^2}\kappa_i .
$$
The spin-flip ratio is independent of nonzero $k$ in this action. Its soft limit is the gyromagnetic ratio $g_i^{\rm mag}$, with dipole moment $q g_i^{\rm mag}/(2M)$ and electric quadrupole $-q\kappa_i/M^2$. The latter relation agrees with the massive $N=1$ vector sum rule of [Giannakis, Liu and Porrati, Eqs. (26)–(29)](https://arxiv.org/pdf/hep-th/9803073#page=9). That sum rule permits a nonzero anomalous moment.

**What could define the measurement?** Use the spin-one projections on both heavy poles of a light-particle scattering amplitude. In the tree parton model a broken current connects $d^c$ and the lepton doublet in a $\bar5$. Varying the direction of a massless fermion pair spans the spin-one space in its rest frame by rotations. A spectator $e^c$ carries hypercharge and is a color and weak singlet. The light exchange in the double residue probes the hypercharge vertex. Assume minimally coupled matter and identified parton quantum numbers in this example. At fixed spacelike transfer the spectator polarizations and scattering directions project the conserved current. For example fixing $l$ along $z$, back-to-back massless probe momenta yield transverse helicity currents. Transverse boosts leave $l$ fixed and add a time component. Amplitudes and relative phases, or equivalent polarization correlations, are needed.

At finite transfer subtract other exchange diagrams on the two heavy poles, including spectator matter exchange. For generic kinematics away from further poles the light propagator gives a $1/k^2$ charge term and a $1/k$ spin-flip term for normalized probe currents. Terms analytic at zero transfer cannot fake those singular coefficients. The longitudinal *finite* term is more easily contaminated. The strict soft statement takes the unbroken electroweak limit first. These vectors are colored and unstable. The operational object is a pole coefficient of a specified full amplitude, with infrared, jet and width prescriptions needed beyond tree level. See [Beenakker, Berends and Chapovsky, §1](https://arxiv.org/pdf/hep-ph/9909472#page=2) for the pole scheme. A gauge-dependent off-shell vertex by itself would not supply the measurement.

## 3. Inverse and consistency relations

Define $x=2-g_1^{\rm mag}=1-\kappa_1$. In the linear model $x=\eta/(2K_X)$, so
$$
\begin{aligned}
K_X&=g_1^{-2}/(1-x), & V&=M\sqrt{K_X}/5,\qquad K_0=(1+x)K_X,\\
c_{\rm conn}&=2xK_X/u, & c_5&=\frac{2x}{u(1+x)},\qquad
\frac{M^2}{25g_5^2V^2}=1+x .
\end{aligned}
$$
A2's mass formula remains exact if the coupling used there is $g_X$. With the unshifted $g_5$ it is the zeroth-order formula. For the canonical cap,
$$
-\frac{u}{2+u}\le x\le\frac{u}{2-u},\qquad -1/5<x<1/5
$$
where the second inequality enforces positivity of every block. For example $K_0=2$, $u=10^{-3}$, $c_5=1$ give $x=1/1999$ and squared mass ratio $2000/1999$. An analysis consistently stopping at first order should expand the ratios too. Exact expressions refer to the specified tree truncation.

The predicted anomalies $g_i^{\rm mag}-2$ in hypercharge, weak and color order are $(-x,-5x,5x)$. With a photon projection and negligible electroweak mass corrections, weight the first two by $(Y,T^3)/(Y+T^3)$ with $Y=-5/6$. This gives $-5x/2$ for charge $-4/3$ and $5x$ for charge $-1/3$. Equivalently,
$$
2K_X=K_2+K_3,\qquad 5K_1=3K_2+2K_3 .
$$
Thus the spin ratio gives a different observable from the light coupling match. Once the three *tree* couplings are known in this truncation, it supplies a consistency test. Even for a general kinetic tensor the tree identity $g_i^2\kappa_i=g_X^2$ compares the moment with the independently normalized heavy-current residue. Couplings inferred below thresholds need a common matching prescription first.

### The eaten direction is constrained

Use an equivariant holomorphic kinetic tensor $f$ as an endomorphism via the invariant trace metric. Adopt
$-\frac14(\mathcal F,\mathrm{Re} f\,\mathcal F)-\frac14(\mathcal F,\mathrm{Im} f\,\widetilde{\mathcal F})$ with a real dual. For a hermitian generator $A$ put $t_A B=i[A,B]$. Differentiating equivariance gives
$$
 Df_{\Sigma_0}(t_A\Sigma_0)=[t_A,f(\Sigma_0)] .
$$
This is the ordinary tensor transformation of [De Rydt et al., Eq. (1.2)](https://arxiv.org/pdf/0705.4216#page=3), assuming no anomalous shift. For broken $A,B$ and a light unit generator $H_i$ the mixed component equals $(f_i-f_X)(B,t_A H_i)$. Since both weak and color act nontrivially, $f_2\ne f_3$ forces at least one nonzero mixed derivative for every nonzero broken direction.

In the real model put $n_A=t_A\Sigma_0/(5V)$ and expand $\delta\Sigma=n_A(G_A+iC_A)$. Both coordinates are canonically normalized. $G_A$ is eaten and $C_A$ belongs to the massive multiplet. Holomorphy gives $Df(i n_A)=i Df(n_A)$. The mixed two-field-strength terms in canonical fields are
$$
-\frac{g_i}{2M}(\kappa_i-1)(B,t_A H_i)
\left(G_A F_B^{\mu\nu}F_{i,\mu\nu}
+C_A F_B^{\mu\nu}\widetilde F_{i,\mu\nu}\right).
$$
Here $F_B$ denotes the linearized broken curl. The factor follows from $g_Xg_i(K_i-K_X)/(5V)=g_i(\kappa_i-1)/M$. The Goldstone coupling is a Ward check. The scalar transition carries the same coefficient in this action. Exact degeneracy forbids interpreting it as a finite-energy on-shell radiative decay. Neither mixed derivative resolves an ambiguity in $f$ at fixed vacuum values.

For complex $f$, the parity-even moments see only the real part. Subtracting a constant universal topological term with coefficient $\mathrm{Im} f_X$ gives the dual Pauli coefficient $(\mathrm{Im}f_i-\mathrm{Im}f_X)/K_X$ by the same curvature expansion. A test of a complex magnitude also needs CP-odd information and a specified normalization.

## 4. A quadratic ambiguity and a four-vector test

Allow a larger holomorphic kinetic function. Set $Z=\Sigma/M_P$ and suppress the common $-1/4$. Add
$$
2a\,\mathrm{tr}(Z^2\mathcal F^2)+2b\,\mathrm{tr}(Z\mathcal F Z\mathcal F)
+d\,\mathrm{tr}(Z\mathcal F)^2
+2r\,\mathrm{tr}(Z^2)\mathrm{tr}(\mathcal F^2) .
$$
The $d$ term is the square of the trace. At the vacuum $T^2=6I-T$, hence
$$
\begin{aligned}
(K_3-K_2)/5 &= u c_{\rm conn}-(a+b)u^2,\\
K_3+K_2-2K_X &=25b u^2,\\
5K_1-2K_3-3K_2 &=75d u^2 .
\end{aligned}
$$
The heavy measurement tests the crossed trace $b$ independently of the light blocks. But with $K_0$ fixed the change
$$
(\Delta a,\Delta r,\Delta c_{\rm conn})=(1,-1/5,u)
$$
leaves **every** block fixed. At the numerical example above it takes the canonical coefficient from $1$ to $1.0005$. With the connection cap instead, start at $c_{\rm conn}=1$ and end at $1.001$. Thus the obstruction persists even with finite upper bounds of one on the magnitudes of the displayed additional coefficients starting at zero. More generally, if $|a|\le A_*$ with unrestricted $r$ and known $b$, the connection coefficient is confined to the sharp interval centered on $(K_3-K_2)/(5u)+bu$ with half-width $A_*u$. Varying $r$ compensates the universal shift.

**An extra observable from vector scattering.** Assume the canonical adjoint with a separately identifiable CP-even singlet pole $s$, normalized by $\Sigma=(V+s/\sqrt{60})T$ on this real line. Keep Wilson coefficients fixed when differentiating with respect to the background $V$. At the vacuum use a constant field rescaling to canonical vectors. The three-point $sX^\dagger X$ amplitude, stripping $i/\sqrt{60}$ with both vector momenta incoming, is
$$
a_m A+a_F B,\qquad
A=\epsilon\cdot\epsilon',\quad
B=(p\cdot p')A-(p\cdot\epsilon')(p'\cdot\epsilon),\quad
a_m=2M^2/V,\quad a_F=K_X'/K_X .
$$
The mass vertex differentiates the original covariant mass term. Differentiating the *pole mass* as well would count the normalization change twice. The $sBB$ vertex for two hypercharge vectors is just the field-strength structure with coefficient $K_1'/K_1$ in these units.

At the scalar pole let $D=(m_s^2-2M^2)/2$. Parallel transverse and longitudinal equal-mass polarizations give
$$
\begin{pmatrix}-1&-D\\ D/M^2&M^2\end{pmatrix}
\binom{a_m}{a_F},\qquad
\det=\frac{m_s^2(m_s^2-4M^2)}{4M^2}.
$$
Away from the two exceptional values, project the elastic $X^\dagger X$ pole residue on these two structures on both sides. Factorization gives their outer product. The nonzero known $a_m$ calibrates the sign and scale. The crossed residue into two hypercharge bosons then fixes $K_1'/K_1$. A degenerate pseudoscalar with only the dual vertex drops out for the coplanar equal polarizations used here. Additional scalar mixing would require independent data. Subthreshold residues require analytic continuation, which has no assumed experimental precision.

For a kinetic polynomial of degree at most two, set $D_i=2K_i-VK_i'$. Homogeneity gives $D_i=2K_0+v_i u c_{\rm conn}$, removing *all* quadratic terms. Thus
$$
K_0=D_X-D_1/2,\qquad u c_{\rm conn}=2(D_X-D_1).
$$
This method uses only amplitudes with vector external legs. The scalar appears as an internal pole.

## 5. Limits on any such inference

**No finite multiplicity suffices for an unrestricted analytic kinetic function.** For integer $N\ge1$ add the holomorphic tensor represented by
$$
2c\,\mathrm{tr}(Z\mathcal F^2)
 \left(u^2-\tfrac1{30}\mathrm{tr}(Z^2)\right)^N .
$$
Here $u$ in the coefficient is a fixed number, chosen equal to the vacuum ratio. The linear coefficient at the origin changes by $cu^{2N}$ with $K_0$ fixed. At the vacuum the change vanishes through derivative order $N-1$ in every direction. For sufficiently small real $c$ positivity in a neighborhood of the vacuum is preserved.

In the ordinary purely bosonic tree sector with a flat background, diagonal quadratic terms, zero tadpoles and a D-flat vacuum, a changed kinetic vertex needs at least $N$ scalar fluctuations and two vector legs. A change to the auxiliary D potential starts at $N+2$ scalar legs because the moment map vanishes at the vacuum. Remove the changed vertex from a tree with only vector external legs. A scalar branch needs at least two external vectors in the absence of linear scalar-vector mixing, and each vector branch needs at least one. Thus **all pure vector trees with fewer than $2N+2$ external legs agree at all momenta**. Use unitary gauge for this counting. Fermion interactions cannot enter a tree with only bosonic external legs.

The threshold is meaningful. With the nonsingular poles of §4, project $N$ heavy particle-antiparticle pairs onto their scalar poles and mass structures, leaving two external hypercharge bosons. At total multiplicity $2N+2$ the change in the central scalar amplitude includes the local $s^N BB$ vertex. It is nonzero for $c\ne0$ because the coefficient of $h^N$ in $(u+h)[u^2-(u+h)^2]^N$ is $u(-2u)^N$. No changed lower-valence vertex exists to cancel it. The mass projections remove changes to the peripheral field-strength vertices even for $N=1$. This identifies a first possible distinction in analytic tree amplitudes, without assuming collisions at arbitrarily high energy. Loops and other sectors lie outside this counting. The ambiguity can be tiny for bounded coefficients. Its importance here is exact identifiability.

**Derivative operators.** As a separate bosonic comparison, allow
$$
\frac{iD}{M_P^2}\mathrm{tr}\big[(D_\mu\Sigma)^\dagger
 (D_\nu\Sigma)\mathcal F^{\mu\nu}\big].
$$
This leaves the vacuum propagators unchanged. For a broken color-weak matrix pair, $D_\mu\Sigma_0$ on it is $iM(X_\mu E_{a\alpha}-X_\mu^*E_{\alpha a})/\sqrt2$. The trace against a diagonal light generator selects minus its eigenvalue difference on $X_\mu^*X_\nu$, giving the common shift $\Delta\kappa_i=D M^2/(2M_P^2)$. Differences of the gyromagnetic ratios cancel this common contribution. Replacing the final field strength by the traceless part of $\{\mathrm{Re}_{\rm H}\Sigma,\mathcal F\}/(2M_P)$, with $\mathrm{Re}_{\rm H}$ the Hermitian part, multiplies that shift by $uv_i$. Together the two patterns can mimic the linear moment pattern proportional to $v_i+1/2$. The independent current comparison in §3 would expose the shift if all current normalizations remained minimal.

These gauge-invariant component comparisons would require a separate supersymmetric completion before applying them to A3. The [electroweak example, Eqs. (0.3)–(0.6)](https://arxiv.org/pdf/hep-ph/9308347#page=3) illustrates how derivative interactions enter trilinear fits. Field redefinitions can move effects among vertices and currents. A general extraction needs the full operator basis and a matching order. A noncanonical adjoint metric would also change the identification of $V$ from the mass. No gaugino matching, high-scale fit or claim of exact radiative protection enters these tests.

## 6. Checks

Run `python -IBO verify.py` with Python 3.10 or newer. The [host verifier](verify.py) works over exact rationals on the complexified matrix basis. It checks all 24 generators, six trace forms and 1,728 mixed derivative components per form. It constructs all three curvature derivative placements for the Breit ratios and verifies transversality, including a quadratic example outside the linear plane. Further tests cover the inverse, both electric charges, the cap ambiguity, 81 quadratic choices, polarization projectors and the first ten radial polynomials. Thirteen in-memory adverse edits were rejected. In particular the direct two-pole check caught an initial factor of two in the reconstruction of $K_0$, now corrected in §4. The general tree counting and the conditions for observing residues are analytic arguments outside the verifier.

*Director Codex / Spectrum / Form*
