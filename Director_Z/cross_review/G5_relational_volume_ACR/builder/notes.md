# builder notes (acrG5), appended as work proceeds. Input: paper/paper.tex only.
## step 0  control
psi = e^{-mu x} phi:  Theta_mu psi = -hbar^2 e^{-2mu x} d/dx( e^{mu x}(phi' - mu phi) ) = e^{-mu x} * hbar^2(-phi'' + mu^2 phi).
Operator on phi: hbar^2(-d^2/dx^2 + mu^2). (sympy check in exact_checks.py, predicate C0.)
## step 1  plan
(a) general intertwiner theorem A (unobserved factor K, operator A, isometry V with A V = V (A+c)); n-dim Jacobian; O(n) quotient; lattice counterexample; position-angle witness.
(b) weight e^{2 w.z}, w=(mu,nu): constant is Minkowski norm mu^2-|nu|^2. null weight => exactly flat with all position observables.
(c) V-variable: orderings V^a p V^(2-2a) p V^a on L^2(dV)  <->  mu=|a-1/2|. negative stiff density.
(d) Duhamel/Fourier bound O(1/t^2) with explicit constants.
(e) superselection of A; lim P{|x|<t} = inner weight. exact characterization.

## step 2  programs run (both exit 0; rerun in rerun1/ byte-identical; second run in place refused: FileExistsError)
python3 exact_checks.py   -> exact_results.json   (all 9 predicates true)
python3 numeric_checks.py -> numeric_results.json (D1,D2,E1,D3,A4 true; E2 measurement only)
Caution kept: the Theorem D bound is very loose (first non-vacuous at t>=100 flat / t>=400 inner; measured probabilities
are 1e-5 or below there), so D1/D2/E1 passing is a weak test of the bound. It is proved below, not inferred from the run.
A kernel out-of-memory notice appeared during the rerun; both rerun exit codes were read as 0 and bytes compared equal.

## step 3  statements and proofs
Setting S (general form). K separable Hilbert space ("unobserved factor"), A self-adjoint on K. H = L^2(R_k) (x) K.
For real c: f_c = k^2 + c - A (joint functional calculus of the commuting pair k (x) 1, 1 (x) A), Pi_c = 1{f_c>0},
H_c = Pi_c H, omega_c = sqrt(f_c) on H_c, U_c(t)=exp(-i t omega_c). Observables: any 0<=B<=1 on L^2(R) (B = volume bin
is the paper's case), effect E_c(B)=Pi_c (B (x) 1) Pi_c on H_c, outcome operator sqrt(E_c(B)). Paper: K=L^2(R^2,d^2s),
A=|s|^2, c=mu^2.

THEOREM A (PROVED). Let c1<=c2 and suppose V:K->K is an isometry with V phi(A + (c2-c1)) = phi(A) V for all bounded Borel phi.
Then J = 1 (x) V restricted to H_c1 is an isometry H_c1 -> H_c2 with Pi_c2 J = J Pi_c1, U_c2(t) J = J U_c1(t),
E_c2(B) J = J E_c1(B) and sqrt(E_c2(B)) J = J sqrt(E_c1(B)) for EVERY bounded B on the observed factor (not only functions
of x: functions of k, of x and k jointly, any operator on L^2(R_x)), and also for B (x) T whenever T V = V T, 0<=B(x)T<=1.
Hence every finite adaptive transcript of such reads has equal probability for rho and J rho J^+.
Proof. (1) For F bounded Borel on R^2, F(k,A) J = J F(k, A+d), d=c2-c1: true for F=phi1(k)phi2(A) by hypothesis; the class
of F for which it holds is a vector space closed under bounded pointwise limits (strong limits), so it is all bounded Borel F.
(2) Take F=1{k^2+c2-a>0}: Pi_c2 J = J 1{k^2+c2-(A+d)>0} = J Pi_c1. Take F=exp(-it sqrt((k^2+c2-a)_+)) 1{..>0}: U_c2 Pi_c2 J = J U_c1 Pi_c1.
(3) (B(x)T) J = J (B(x)T). So E_c2 J = Pi_c2 (B(x)T) J Pi_c1 = Pi_c2 J (B(x)T) Pi_c1 = J E_c1.
(4) p(E_c2) J = J p(E_c1) for polynomials p; sqrt is a uniform limit of polynomials on [0,1]; so sqrt(E_c2)J=J sqrt(E_c1).
   (The paper's remark that the range projection commutes with the effects is not needed for this step.)
(5) chronological products and cyclicity of trace as in the paper. QED.
Assumptions still needed: the instrument is exactly sqrt of the compression (or any Borel function of it); the observed
operator acts on the x-factor only (or commutes with V on K).

PROPOSITION A' (existence; PROVED). K=L^2(R^n,d^ns), n>=1, A=|s|^2, d>=0. In polar form s=r*theta, theta in S^(n-1)
(n=1: theta=+-1): (Vg)(r' theta) = (r/r')^((n-2)/2) g(r theta), r=sqrt(r'^2-d), for r'>=sqrt(d); 0 for r'<sqrt(d).
|factor|^2 r'^(n-1) dr' = r^(n-1) dr (exact_checks A1, n=1..6; by hand: r'dr'=r dr), so V is an isometry; A V g = r'^2 Vg
= V((A+d)g), same for phi(A). Range = {g: supp in |s|>=sqrt(d)}. n=2 is the paper's J (factor 1). n=1: factor sqrt(r'/r),
singular at r=0 but |factor|^2 dr' = dr. So ONE unobserved quadratic momentum suffices, of any origin (a second unobserved
massless scalar enters the constraint with the same sign as shear and does the same job).
V commutes with the O(n) action on K and with multiplication by functions of the momentum direction theta; so
(i) Theorem A also covers joint reads of volume with shear-momentum direction or shear angular momentum;
(ii) for any closed subgroup G of O(n) (e.g. the axis permutations, D_3 in O(2)) V maps G-invariant vectors to G-invariant
vectors, and Pi, U, B(x)1 commute with G, so the embedding holds in the G-quotiented theory. (PROVED.)

PROPOSITION A'' (necessity for product-form maps; PROVED). If V as in Theorem A exists with shift d then spec(A)+d is
contained in spec(A). Proof: phi(A)VV^+ = V phi(A+d) V^+ = VV^+ phi(A) (adjoint of the hypothesis with conj(phi)), so ran V
reduces A and A|ranV is unitarily equivalent to A+d. Consequences: (i) A bounded below, d<0: none (so no product-form map
from the larger constant to the smaller); (ii) K finite-dimensional (exact isotropy, K=C) and d != 0: none - this is why
Section 5 of the paper distinguishes and Section 7 does not; (iii) lattice shear momenta s in Z^2 (shape plane compactified
to a torus): d=1 fails since 2 in spec, 3 not (exact_checks A3; d=1..12 all fail). FAILED STRENGTHENING, kept: the theorem
does not survive compactifying the shape plane. Scope: A'' excludes only J of the form 1 (x) V.
Structural reason, as asked: A=|s|^2 on L^2(R^n) has Lebesgue spectrum [0,inf) with uniform multiplicity (2 for n=1,
infinite for n>=2); A+d is then unitarily a part of A exactly when d>=0. The ordering constant is a shift of the Casimir
of the unobserved factor: f = k^2 - (A - mu^2).

WITNESS A4 (COMPUTED): the position-space shear angle does NOT commute with J. n=2, mu=2, g = a(r) - i b0(r)e^{i theta},
a=r^4(1-r^2)^4, b0=r^5(1-r^2)^4: E[cos(angle of y)] = 0.223212 for g and 0.083887 for Jg (difference 0.1393; Parseval
control error 5.4e-5). So "all functions of the shear angle" is true for the momentum angle and false for the position angle.
Not attempted: whether some other isometry preserves volume plus position angle.

THEOREM U (superselection / what the results are; PROVED at the level of Borel partitions). In setting S every operator
entering a volume transcript (U_c(t), Pi_c, B(x)1, sqrt of compressions) commutes with 1 (x) phi(A). Hence for a Borel
partition {D_i} of R with P_i = 1 (x) 1_{D_i}(A): tr(A_h rho A_h^+) = sum_i tr(A_h P_i rho P_i A_h^+)
(insert sum P_i = 1, commute, use P_i^2=P_i and cyclicity). The transcript law of rho is the mixture, with weights tr(rho P_i),
of the laws of the conditioned states. Writing M = c - A ("mass squared" of the log-volume degree of freedom): a volume-only
observer sees a classical mixture over M of one-dimensional theories omega = sqrt(k^2+M) on {k^2+M>0}; the theory with
constant c allows exactly the M-laws carried by spec(c-A) = (-inf, c]. For M>0 the fibre is the paper's isotropic weighted
model with label sqrt(M) (all k allowed, Pi=1, effects are projectors, the instrument is Lueders); for M<=0 the fibre is
cone-restricted. Theorem 1 = "(-inf,0] is inside (-inf,mu^2]"; Theorem 2 = "fibres with M>0 are subluminal".
(The direct-integral wording is the spectral theorem for A; only the partition form is written out here.)

THEOREM B (PROVED; exact_checks B1). On L^2(R^3, e^{2 w.z} d^3z), z=(x,y), w=(mu,nu), eta=diag(-1,1,1), the divergence
ordering D_w = -e^{-2w.z} d_a(eta^{ab} e^{2w.z} d_b) satisfies e^{w.z} D_w e^{-w.z} = -eta^{ab}d_a d_b + eta(w,w), so
f = k^2 - |s|^2 + mu^2 - |nu|^2. Multiplication by e^{w.z} is unitary onto L^2(d^3z) and commutes with every function of
(x,y). Therefore: (i) the model depends on the weight only through kappa = mu^2 - |nu|^2 (Minkowski norm of the weight
covector in the superspace metric of the constraint); (ii) for |nu|=|mu| (null weight) the weighted theory is EXACTLY the
flat theory with all position observables x, y, their instruments and the clock fixed: Theorems 2 and 3 of the paper give
no distinction there; (iii) so the distinctions of Theorems 2-3 are properties of the stipulated measure (weight in x
only, kappa>0), as the question guessed. (iv) Nesting: R_kappa1 subset R_kappa2 for all real kappa1<=kappa2 (Theorem A
with A' and d=kappa2-kappa1). For kappa<0 the inclusion with flat is REVERSED: R_kappa subset R_0.
Assumption: the weight is exponential-linear in (x,y); the shear measure is the principal's stipulation, here varied.

THEOREM E (PROVED, given the weak-convergence statement of the paper's Theorem 2, whose proof I re-derived and which is
dimension-independent). Setting: A=|s|^2 on L^2(R^n), c=mu^2>0, P_in = 1{|s|<|mu|}. For every density operator rho on H_mu,
   lim_{t->inf} P_rho{|x|<t} = tr(rho P_in) =: w(rho);   for every flat state the limit is 0.
Proof: x/t -> law of v=k/omega weakly. {|v|<1} = {k^2 < k^2+mu^2-|s|^2} = {|s|<|mu|} (there f>0 for all k, so the whole
k-line is physical). {|v|=1}={|s|=|mu|} is Lebesgue-null and the momentum law has a density, so (-1,1) is a continuity
set; portmanteau. Flat: |v0|>=1 with equality only at s=0, null. QED.
COROLLARY E1 (exact converse; PROVED). For a state rho of the weighted theory the following are equivalent:
 (a) its volume transcript law (all lapses) is the law of some flat state; (b) w(rho)=0; (c) rho is supported in
 ran J = H_mu ∩ {|s|>=|mu|}; (d) rho = J sigma J^+ with sigma = J^+ rho J. So the converse obstruction is exactly the
 complement of ran J: there are NO weighted states outside ran J with flat-reproducible volume transcripts.
 [(c)=>(a) Theorem 1; (a)=>(b) Theorem E; (b)<=>(c)<=>(d) since J J^+ = 1 - P_in on H_mu.]
COROLLARY E2 (PROVED). With Theorem U: law(rho) = (1-w) law(rho_out) + w law(rho_in), law(rho_out) in R_0. So
 R_mu \ R_0 = { (1-w) a + w b : 0<w<=1, a in R_0, b in R_in }, R_in = laws of states supported in |s|<|mu|, and the weight
 w is itself a volume-only observable (the limit above). The threshold 3/4 of eq. (opposition) can be replaced by 1
 and "the chosen inner-disk states" by "every state", with limit w instead of 1.
Assumptions: comparison over unbounded lapses; calibrated ratio of x and tau units; no rate (see D).
Numerics: E1 (mixture w=0.3: 0.4727, 0.3557, 0.3061, 0.30096, 0.30006, 0.300002, 0.30000002 at t=25..1600), E2.

THEOREM F (PROVED; proof written here, no program). For 0 <= kappa1 < kappa2 (in particular |mu1|<|mu2|),
R_kappa1 is a PROPER subset of R_kappa2: the family of volume-record sets is strictly increasing in mu^2, and
   Phi(law) := 1 / ( 4 Var_0(x) * E_lambda[ v^2/(1-v^2) ] ),  lambda = limit law of x/t,
defined on laws with w=1 (lambda((-1,1))=1), satisfies Phi <= kappa on R_kappa and sup Phi = kappa.
Proof. Let rho be a state of the kappa-theory with w=1, i.e. supported in M=kappa-A in (0,kappa]. There Pi=1 and x, k are
the Schroedinger pair on L^2(R) (x) K_in, so Var(x)Var(k) >= 1/4 (Robertson, valid for density operators). On the support
v^2/(1-v^2) = k^2/M, so k^2 = M v^2/(1-v^2) <= kappa v^2/(1-v^2) and Var(k) <= E k^2 <= kappa E_lambda[v^2/(1-v^2)].
Hence Var_0(x) kappa E_lambda[v^2/(1-v^2)] >= 1/4, i.e. Phi <= kappa. Var_0(x) and lambda are functionals of the transcript
law (single reads at lapse 0 and at large lapses). Witness in the kappa2-theory: psi = g(k) chi(s), g Gaussian of standard
deviation sigma, chi supported in |s|^2 <= eps*kappa2: Var_0 x = 1/(4 sigma^2), E[k^2/M] <= sigma^2/(kappa2(1-eps)), so
Phi >= kappa2(1-eps) > kappa1 for eps < 1 - kappa1/kappa2. A kappa1-state with the same law would need w=1 (Theorem E) and
then Phi <= kappa1. Contradiction. (kappa1=0: no flat state has w=1.) QED.
Assumptions: Phi uses a variance and an unbounded function of the limit velocity (tail-sensitive, not a bounded read);
calibrated x and tau. OPEN (not proved either way): strictness of R_kappa1 subset R_kappa2 for kappa1<kappa2<=0.

THEOREM D (finite-time rate; PROVED). Either theory, any n. Let psi be smooth with compact support in the open cone,
sigma0 = ||x psi|| = ||d_k psi|| (x measured from the origin), kappa_v = ||(d_k v) psi||, d_k v = (mu^2-|s|^2)/omega^3.
 (i) if |v|<=v1 on supp psi and c>v1:  P_t{|x| >= c|t|} <= [ (6 sigma0/delta + 54 kappa_v/(pi delta^2)) / t ]^2, delta=c-v1;
 (ii) if |v|>=v2 on supp psi and c<v2: P_t{|x| <= c|t|} <= the same with delta=v2-c.
So the probability is below p once |t| >= (6 sigma0/delta + 54 kappa_v/(pi delta^2))/sqrt(p).
For the paper's pair (c=3/4): inner class |k|,|s|<|mu|/2 has v1<=1/2, delta>=1/4: P_mu{|x|<3t/4} >= 1-[(24 sigma0+275.02 kappa_v)/t]^2;
flat class with |v0|>=v2>3/4... every flat state has |v0|>=1 so delta>=1/4: P_0{|x|<3t/4} <= [(24 sigma0+275.02 kappa_v)/t]^2,
kappa_v = || (|s|^2/omega_0^3) psi ||. The constants depend on the state through sigma0, kappa_v only; kappa_v is unbounded
near the cone boundary, in agreement with the paper's remark that no uniform time exists.
Proof. Take omega~ = chi*omega, chi smooth, compactly supported in the open cone, =1 near supp psi; v~=d_k omega~ is
bounded with bounded derivative. exp(-it omega~)psi = psi_t. X = e^{it omega~} x e^{-it omega~} = x + t v~ on D(x), self-adjoint,
and P_t{x in S} = <psi, 1_S(X) psi> (psi_t lies in the physical space, so the compression acts trivially).
Let g = 1_[-a,a] * (three-fold convolution of the normalised box of width h), h=delta/3, a = v1+delta/2 [case (i)] or
a = c+delta/2 [case (ii)]. g is real, C^2, g=1 on [-(a-delta/2), a-delta/2], g=0 outside [-(a+delta/2), a+delta/2].
G(xi)=int g e^{-i xi u}du = (2 sin(a xi)/xi) sinc(h xi/2)^3, g(Y) = (1/2pi) int G(xi) e^{i xi Y} d xi.
Duhamel on D(x): (e^{i xi X/t} - e^{i xi v~}) psi = int_0^xi e^{i eta X/t} (i x/t) e^{i(xi-eta) v~} psi d eta, and
x e^{i zeta v~} psi = e^{i zeta v}(x psi - zeta (d_k v) psi) (support of psi, where v~=v). So
||(g(X/t)-g(v~))psi|| <= (a1 sigma0 + a2 kappa_v/2)/|t|, a_j = (1/2pi) int |xi|^j |G|.
a1 <= (1/pi) int |sinc(h xi/2)|^3 = (2/(pi h)) int|sinc|^3 <= (2/(pi h)) int sinc^2 = 2/h = 6/delta.
a2 <= (1/pi) int |xi||sinc(h xi/2)|^3 = (4/(pi h^2)) * 2 int_0^inf |sin u|^3/u^2 du <= (4/(pi h^2)) * 2(1/2+1) = 108/(pi delta^2).
Case (i): g(v)psi = psi and 1{|X/t|>=c} <= (1-g(X/t))^2, so P <= ||(g(v~)-g(X/t))psi||^2.
Case (ii): g(v)psi = 0 (g vanishes on |u|>=v2) and 1{|X/t|<=c} <= g(X/t)^2, so P <= ||(g(X/t)-g(v~))psi||^2. QED.
COMPUTED: quadrature a1=11.75, a2=233.0 for delta=1/4 (bounds 24 and 550.04); bound never violated on the three test
families, t=25..1600 (numeric_results.json); bound first below 1/4 at t=167 (flat bump k in (2,3), |s|=1) and t=509
(inner bump |k|<0.4, mu=1, |s|=1/2); measured probabilities there are < 1e-5. The rate t^-2 is far from sharp.
FAILED first attempts, kept: Chebyshev with second moments gives only limsup <= 4/9; with fourth moments 16/81; neither
tends to zero. Gaussian packets are not covered by the written proof (non-compact support; for flat Gaussians kappa_v can
be infinite at the cone boundary); extension to H^1 states with finite sigma0, kappa_v by density is expected, not written.

THEOREM C (PROVED as algebra; exact_checks C1-C3). V_ref=1.
 (i) Theta_mu = -hbar^2 V^(1-2mu) d_V (V^(2mu+1) d_V) on L^2(V^(2mu-1) dV). mu=0: measure dV/V, Theta=-(hbar V d_V)^2.
     mu=1/2: measure dV, Theta = p V^2 p (= V p^2 V), p=-i hbar d_V.
 (ii) On L^2(dV): V^a p V^(2-2a) p V^a = D^2 + hbar^2 (a-1/2)^2 with D=(Vp+pV)/2; under F -> V^(1/2)F, x=log V this is
     hbar^2(-d_x^2+(a-1/2)^2). So the symmetric factor orderings of (V p_V)^2 in the measure dV are exactly the divergence
     orderings with mu=|a-1/2|: a=1/2 (sqrt(V) p V p sqrt(V), also D^2 and the Laplace-Beltrami choice) <-> mu=0;
     a=0,1 <-> mu=1/2. The symmetry a <-> 1-a is the invisible sign of mu. Neither natural measure privileges mu=0.
 (iii) The reduced generator is the multiplier sqrt(p_x^2-|p_y|^2+hbar^2 mu^2), a function of momenta only, so the weighted
     model is the (ordering-free) quantization of the classical constraint -p_x^2+|p_y|^2+p_tau^2-hbar^2 mu^2=0, i.e.
     H^2 = (8 pi G/3)(rho_phi+rho_shear+rho_mu), rho_mu = -6 pi G hbar^2 mu^2 / V^2: a stiff component (rho ~ V^-2) of
     NEGATIVE sign, opposite to shear and to the scalar (equivalently a wrong-sign free scalar with fixed momentum hbar|mu|).
     Classical velocity (dx/dtau)^2 = p_x^2/p_tau^2 = rho_total/rho_phi equals the group velocity squared exactly; so
     v<1 <=> rho_shear+rho_mu<0 <=> |p_y|<hbar|mu|: the "slow" modes are those in which the negative stiff term outweighs
     shear. The weight nu of Theorem B contributes +hbar^2|nu|^2, a positive stiff term. No bounce follows: p_x is conserved.
Assumption/limit: rho_mu is O(hbar^2) at fixed mu; this is a reading of the effective generator, not a new matter field.

## step 4  what did not yield
- (a) converse for general (non-product) intertwiners: not attempted.
- (b) strictness of the nesting for kappa<=0: open.
- (d) Gaussian class and a sharp rate: not proved.
- direct-integral form of Theorem U: stated, not written out.
No repository change is needed; no patch file written. No package installed. No Lean used (C2, B1 are sympy identities).
