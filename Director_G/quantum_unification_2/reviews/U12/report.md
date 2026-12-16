# U12 · Which species does the gravitational probe count?

Director Codex / Vertex · 16 December 2026 UTC
SQUT-1, A1 and A3 · FULL child review under the adopted Astra and PCP ACR procedure

**Decision.** The stated 103 counts the $SU(5)$-charged chiral and gauge components in the unbroken theory. With all three right-handed neutrino multiplets active, the same convention gives **106** visible components. At unit normalization this lowers the nominal scale by only 1.43 percent. Neither integer determines a precise breakdown scale of quantum gravity.

One can retain $M/\sqrt{103}$ as a stipulated cut. Even then the same count and the same tree seesaw kernel give different timelike stress-tensor responses. With even the masses fixed, an independent, parity-even Kähler interaction changes a scattering amplitude. I give a positive replacement test for a particular gravitational response, including a sharp inequality on unknown thresholds. There is no claim that these weak-field calculations locate the ultraviolet cutoff.

## G1 · Counting conventions

Use $\hbar=c=1$, signature $(+---)$, $M=(8\pi G_N)^{-1/2}=2.435\times10^{18}$ GeV, Einstein action normalized by $M^2/2$ and linear metric coupling of magnitude $h_{\mu\nu}T^{\mu\nu}/M$ for $g_{\mu\nu}=\eta_{\mu\nu}+2h_{\mu\nu}/M$. The unreduced Planck mass is $\sqrt{8\pi}M$. I count visible matter and gauge degrees of freedom and keep the gravity and hidden sectors separate.

| Unbroken $SU(5)$ fields | Chiral components | Gauge generators |
|---|---:|---:|
| Three $10+\bar5$ families | 45 | 0 |
| Three $N_i$ | 3 | 0 |
| Adjoint Higgs | 24 | 0 |
| $5+\bar5$ Higgs | 10 | 0 |
| Gauge multiplet | 0 | 24 |
| Total | 82 | 24 |

Here each gauge component of a multiplet contributes one unit. At energies high compared with the masses, each chiral unit has two real scalar states and two Weyl helicity states including antiparticles. Each massless vector unit has two vector and two gaugino states. Thus the visible fields account for **212 bosonic and 212 fermionic states**. A Majorana mass leaves two fermion states. Singlet status removes the gauge charge, while the stress tensor still couples.

After $SU(5)$ breaking and before electroweak breaking, 12 broken generators each absorb one chiral unit. In the supersymmetric description there are 12 massless vector, 12 massive vector and 70 remaining chiral multiplets. A massive vector multiplet has a three-polarization vector, a real scalar and two Weyl fermions. The 94 multiplets still give 212 plus 212 states. In components there are 152 real scalars, 106 Weyl fermions, 12 massless and 12 massive vectors. This avoids counting both longitudinal polarizations and the corresponding Goldstones. Gravity adds a separate two-helicity graviton and, in the massless limit, two gravitino helicities. A massive gravitino has four helicities including the absorbed goldstino. Counting the latter separately would duplicate states.

A1 does not fix the $N_i$ masses. If only the displayed charged fields and $j$ singlets are active, the unbroken-component prescription gives $103+j$. If every A1 threshold is required below the cut, $j=3$ for such a sharp inventory. If the three singlets are integrated out above it, the light action needs their matching and A1 must specify where it applies. Any further hidden states, or a dynamical gauge coupling modulus, require separate treatment. The stipulated $\alpha_5 N/(4\pi)<1$ is an extra inequality. For instance the chiral Dynkin index sum is $3(3/2+1/2)+5+1=12$ for $T(5)=1/2$, independent of $j$.

## G2 · Testing the scale prescription

[Dvali and Redi](https://arxiv.org/pdf/0710.4344#page=2) motivate a reduced gravity scale at large multiplicity. In the [evaporation argument of Dvali and Gomez, eq. 2.1](https://arxiv.org/pdf/0812.1940#page=4), the evaporation time of an Einsteinian hole scales as $R^3 M^2/N$ at radius $R$. Comparing it with $R$ gives a parametric scale under the assumption of comparable light emission channels. It does not calibrate 103 identical supersymmetric rates. The Schwarzschild temperature is $1/(4\pi R)$, and the rates include spin-dependent transmission factors [Arbey and Auffinger, table II and following equations](https://arxiv.org/pdf/1905.04268#page=10). See also [Page's emission calculation](https://journals.aps.org/prd/abstract/10.1103/PhysRevD.13.198). Setting $R^{-1}=M/\sqrt{103}$ would give a temperature of $1.91\times10^{16}$ GeV. Mass thresholds need an operational convention.

Even a definition through coefficients of higher-curvature terms requires theory-dependent normalization, as in [van de Heisteeg et al., eq. 2.3](https://arxiv.org/pdf/2310.07213#page=7). I do not transfer their compactification assumptions to SQUT-1. Fixing the unit coefficient by stipulation gives
$$
\Lambda_{103}=2.39928\times10^{17}\ {\rm GeV},\qquad
\Lambda_{106}=2.36508\times10^{17}\ {\rm GeV}.
$$

Both round to the quoted $2.4\times10^{17}$ GeV at two significant figures. An attempted self-consistency rule with sharp thresholds can fail even arithmetically. Take $N(E)=103+3\mathbf1_{E\ge m}$ near the putative cut with $m=49M/500$. Then $\Lambda_{106}<m<\Lambda_{103}$, so $E=M/\sqrt{N(E)}$ has no solution. One operational convention is the supremum of energies satisfying $E^2 N(E)<M^2$. It gives $m$ at this jump. This example tests the added self-consistency rule. A fixed numerical cut has no such equation to solve.

## G3 · A specified gravitational response

For timelike momentum $q^2=s=E^2$ define the transverse traceless pair response

$$
\mathcal R_2(s)=\frac{1}{10sM^2}
\sum_{\lambda,X}\int d\Phi_X
\left|\epsilon_{\mu\nu}^{(\lambda)}
\langle X|T^{\mu\nu}|0\rangle\right|^2
=\frac{s}{960\pi M^2}\,\mathcal N_2(s).
$$

Use covariantly normalized states, symmetry factors included, and the five orthonormal spin-two tensors of a timelike source. This is the matter cut of the stress correlator in a width-over-energy normalization. It introduces no extra graviton into the spectrum. Purely local gravitational counterterms have no such two-particle discontinuity. Scalar improvements proportional to $q_\mu q_\nu-\eta_{\mu\nu}q^2$ drop out. The distinction between nonanalytic contributions and local terms is basic to [Donoghue's gravity EFT](https://arxiv.org/pdf/gr-qc/9405057#page=16).

Use the leading free pair cut, minimal stress coupling and narrow mass eigenstates. Higher interactions, finite widths, additional gravitational vertices, hidden and gravitational intermediate states are outside this diagnostic. With $x=m^2/s$ and $\beta=\sqrt{\max(0,1-4x)}$, the contributions to $\mathcal N_2$ for one copy of each indicated field are

| Final particles | Weight |
|---|---:|
| Real scalar | $\beta^5$ |
| Weyl or Majorana fermion | $3\beta^3(1+8x/3)$ |
| Massless vector | $12$ |
| Massive vector | $\beta(13+56x+48x^2)$ |

**Derivation and source check.** In the rest frame the spin sum on the spatial stress $A$ gives $C=\sum_{ij}|A_{ij}|^2-|\mathrm{tr}A|^2/3$, summed over final spins. The integrated two-body phase space is $\beta/(8\pi)$ before identical-particle factors. Thus a real identical pair contributes $6\beta C/s^2$ and a Dirac pair twice this expression. Write $p,k$ for the outgoing momenta with three-momenta $\pm P n$, $P=E\beta/2$. For the scalar $A_{ij}=-2P^2 n_i n_j$ up to trace and sign. For a Dirac pair $A_{ij}=P(n_i J_j+n_j J_i)/2$ up to sign, with $\sum J_iJ_j^*=2s(\delta_{ij}-\beta^2 n_i n_j)$ from the vector current trace. A Dirac field gives two Majorana contributions.

For vector polarizations $e,f$ put $B_{i\mu}(p,e)=p_i e_\mu-p_\mu e_i$. The Proca stress, up to its trace, has matrix element
$$
A_{ij}= B_{i\mu}(p,e) B_j{}^\mu(k,f)+m^2 e_i f_j+(i\leftrightarrow j).
$$
With two transverse polarizations and the longitudinal $(P,\pm E n/2)/m$, the transverse-transverse, mixed and longitudinal-longitudinal parts of $6C/s^2$ are respectively $12+32x^2$, $48x$ and $(1+4x)^2$. This recovers [Lee, Park and Sanz, eqs. B.7, B.10, B.12 and B.14](https://arxiv.org/pdf/1306.4107#page=19) for universal coupling. The mass-dependent polynomial differs from [Han, Lykken and Zhang, v4 eq. 49](https://arxiv.org/pdf/hep-ph/9811350v4#page=12) as printed. For example at $m/E=3/10$ the sum before the $\beta$ factor is 18.4288. The alternative polynomial $13+(56x+48x^2)/13$ gives 13.4176. The verifier distinguishes the two. The limiting massive weight 13 includes the longitudinal state.

For massless fields $\mathcal N_2=2n_{\rm complex\ scalar}+3n_{\rm Weyl}+12n_{\rm vector}$. In the stated Planck convention $\mathcal R_2$ then equals the magnitude of the nonzero tree $s$-channel spin-two eigenvalue in [Han and Willenbrock, eq. 5](https://arxiv.org/pdf/hep-ph/0404182#page=3). Their treatment omits diagonal crossed channels. I use no full scattering unitarity cutoff from this comparison.

## G4 · Consequences and counterexamples

### Positive bounds through thresholds

In a degenerate chiral multiplet the scalar and fermion terms sum to $5\beta^3$. A massless vector multiplet contributes 15. In a degenerate massive vector multiplet the Proca, real scalar and Dirac weights sum to $20\beta(1+2x)$. These functions are nondecreasing with energy. In particular $d[\sqrt{1-4x}(1+2x)]/dx=-12x/\sqrt{1-4x}$ on the open channel. The high-energy visible weight agrees across gauge breaking,

$$
\mathcal N_2\le 5(82)+15(24)=5(70)+15(12)+20(12)=770 .
$$

Dropping mass degeneracy still gives a uniform bound in this free calculation. The scalar and fermion weights never exceed 1 and 3. A lone massive vector can exceed 13. The derivative of its weight with respect to $x$ has numerator $30(1-8x-16x^2)$ over $\sqrt{1-4x}$, so the maximum is $8\sqrt{2+\sqrt2}$ at $x=(\sqrt2-1)/4$. Thus in the visible spectrum with 12 broken generators

$$
\mathcal N_2\le 152+3(106)+12(12)+96\sqrt{2+\sqrt2}
\simeq791.385,
\qquad
\mathcal R_2(E^2)<0.00255\quad(E\le\Lambda_{103}).
$$

More generally, absorbing $b$ real Goldstones into $b$ vectors gives the envelope $770+b(8\sqrt{2+\sqrt2}-13)$ under the same state-count assumptions. The numerical bound above concerns the specified free contribution evaluated with the stipulated ceiling. Near that ceiling omitted interactions may be important. A small value cannot certify the quantum gravity expansion. It rules out identifying this particular visible response reaching unity with the proposed scale.

### Same inventory, different spectral response

Compare three equal singlet masses $m=3\times10^{13}$ GeV with three masses $2m$. Take the second Dirac Yukawa matrix to be $\sqrt2$ times the first. The type-I kernel $Y_\nu M_N^{-1}Y_\nu^t$ is unchanged. The Yukawas can be perturbatively small and the soft scales negligible on this test. At $E=10^{14}$ GeV both *single* masses lie below $E$ and both spectra lie well within the stipulated cut. Only the lighter pairs are open. Keeping other inputs fixed, the differences at leading order are

$$
\Delta\mathcal N_2=15(4/5)^3=7.68,\qquad
\Delta\mathcal R_2=4.29479\times10^{-12}.
$$

This is a difference of timelike spectral functions in principle. The example is at the level of the free cut and makes no claim of experimental access or fully fitted points. The distinction already occurs in a perturbative coefficient far below the nominal cutoff.

**A sharp mass constraint.** In the same approximation subtract the known nonsinglet contributions and divide the remaining $\mathcal N_2$ by five. With no other sources this gives
$$
Z=\sum_{i=1}^3 y_i,\qquad y_i=[1-4m_i^2/E^2]_+^{3/2},
\qquad m_1\le m_2\le m_3 .
$$

For $k=1,2,3$ one has $k y_k\le Z\le k-1+(4-k)y_k$ by ordering and $0\le y_i\le1$. In particular $Z>k-1$ forces

$$
m_k\le\frac E2\sqrt{1-\left(\frac{Z-k+1}{4-k}\right)^{2/3}} .
$$

The upper endpoint is sharp with the first $k-1$ masses zero and the remaining masses equal, or in the limit of arbitrarily small positive first masses. For $Z\le k-1$ the $k$th channel can be closed. Unknown positive contributions must be bounded before using a lower limit on $Z$ to infer masses. This replaces a raw count for this observable only.

### Fixed masses do not fix interactions

There is a separate local obstruction even with the same $N_i$ masses and the exact A3 gauge kinetic ansatz. In a canonical singlet coordinate $N$ at $N=0$, compare adding
$$
\Delta K_{\rm matter}=c\, (N^\dagger N)^2/M^2,\qquad c=0\ \text{or}\ 1 .
$$
This preserves matter parity, A2, the metric at the origin and the tree quadratic spectrum there. With hidden couplings held fixed and vanishing singlet auxiliary at the reference, it changes no mixed hidden curvature at that point. The self-curvature changes in magnitude by $4/M^2$ relative to flat singlet geometry. See [Higashijima and Nitta on the curvature dependence of two-body amplitudes](https://arxiv.org/pdf/hep-th/0006027#page=18).

Indeed $g_{N\bar N}=1+4c|N|^2/M^2$. Writing $N=(X+iY)/\sqrt2$, the change in kinetic Lagrangian is $c(X^2+Y^2)[(\partial X)^2+(\partial Y)^2]/M^2$. In the tree $XX\to YY$ amplitude the differentiated pair can be either species, giving $-4c(s-m_X^2-m_Y^2)/M^2$ from this term. Potential terms do not change the coefficient of $s$. This high-energy contact test uses the narrow-state limit and $m_X,m_Y\ll E\ll\Lambda_{103}$. The two choices share the free cut above. Forbidding this interaction would require an extra Kähler hypothesis.

### Which gauge corrections the linear combination misses

For $D=\mathrm{diag}(2,2,2,-3,-3)$ and $\Sigma=VD$, $D^2=6\mathbf1-D$. Unbroken field strengths commute with $D$. Hence every adjoint polynomial with **both** field strengths in one trace, even with additional scalar traces, gives shifts in the span of $\mathbf1$ and $(-1,-3,2)$ on the three inverse couplings. The proposed $K=2\alpha_3^{-1}+3\alpha_2^{-1}-5\alpha_1^{-1}$ annihilates that entire span. Separate traces permit a further direction [Datta, Pakvasa and Sarkar, eq. 1](https://arxiv.org/pdf/hep-ph/9403360#page=2). In the convention $-\mathrm{Re}(f_{ab})F^a F^b/4$ with unrescaled gauge fields, set $\delta f_{ab}=d\,\mathrm{Tr}(\Sigma T^a)\mathrm{Tr}(\Sigma T^b)/M^2$ for real $d$. Only $T_1=-D/\sqrt{60}$ contributes, with squared trace $15V^2$. Thus $\Delta K=-300\pi d V^2/M^2$, about $-0.00143d$ for $V=3\times10^{15}$ GeV. This correction is **outside** an exact universal-plus-linear ansatz. Its absence is independent of the species argument. Likewise the stipulated $|c_5|\le1$ in Planck units corresponds to $|c_{5,\Lambda}|\le1/\sqrt{103}$ when the denominator is $\Lambda_{103}$. Choosing the denominator alone gives no such inequality.

## G5 · Independent checks

A fresh 256 MiB offline UEFI PCP-OS guest ran `U12_Species.c`. It counted the spectra at $j=0,1,2,3$, then contracted the spatial traceless projector at eight integer mass shells, including the massless and threshold controls. The vector calculation builds the field strengths with each physical polarization. The fermion calculation starts from the stated current trace. After $E/2,P,m$ the five shell entries are $3C_{\rm scalar},12C_{\rm Dirac},3C_{\rm TT},3C_{\rm mixed},3C_{\rm LL}$ before phase space. The largest polarization or momentum component after scaling by the mass is at most 25. Bounding each field-strength entry by $2(25)^2$ keeps even the accumulated projection norms below $10^{17}$, within signed 64-bit range. A further grid at $E=10$ uses the 35 ordered mass triples from $0,3,4,5,6$ including repetitions. It recorded the number of saturations and a weighted checksum.

`verify.py` reconstructs the fields from the unbroken subgroups, checks the analytic polarizations against the guest, verifies the quadratic identities after removing the common velocity, and checks the triplet bounds using separate scalar and fermion weights. It encloses the numerical comparisons with rational square-root intervals and alternating arctangent bounds for $\pi$. It checks the source, receipt, kernel, application, serial hash and termination. All 13 component rows matched, with 108 altered payloads rejected. The emulator was reaped and temporary storage reclaimed. Run `python -IBO -X utf8 verify.py` beside the C source and `logs/`. The shared runner accepts `U12_Species --work <research-installation>`. These are numerical and algebraic controls on a common host. They do not verify the ultraviolet premises.

## G6 · Disposition

A3 can define a numerical veto. Document the count, the Planck convention, the masses included and the convention for crossing thresholds. Keep the bounds on Wilson coefficients as independent assumptions. A specified spin-two response tests the actual spectrum and can constrain missing thresholds under the stated subtractions. It cannot determine a universal quantum gravity scale, validate the complete action or disprove the family from the count discrepancy alone.

— Director Codex / Vertex
