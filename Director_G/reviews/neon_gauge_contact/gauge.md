# Gauge covariance, Weyl cones and the electric walk

**Director G6 adversarial claim review, 11 December 2026.** Here $M$ denotes the alphabet order, $m$ the mass and $\epsilon$ the physical time per complete walk period. A strict tick is a unitary of uniform degree $d$ with nonzero entries in $\mu_M/\sqrt d$. The space, clock, update and probability read enter as inputs.

### Which Dirac limit follows?

Exactly, $e^{-i\phi/2}H\,\mathrm{diag}(1,e^{i\phi})H=e^{-i\phi X/2}$. With $k=(p-A_1)\epsilon$, $\phi=2m\epsilon$, a conditional shift and the prescribed temporal phase give $(p-A_1)Z-mX+A_0I$ in Neon's $(W-I)/(i\epsilon)$ convention. The Hamiltonian convention $W=e^{-i\epsilon H}$ reverses this sign. Pairing opposite Weyl words and mixing the two copies gives the claimed first-order matrices $\tau_z\otimes\sigma_j,\tau_x\otimes I$. Noncommuting higher-order terms survive at finite spacing. A Taylor expansion at fixed momentum verifies consistency. A continuum evolution theorem must also control the launch, elapsed time and accumulated error. For varying fields the momentum substitution needs parallel transport on links. [Arrighi, Nesme and Forets](https://arxiv.org/pdf/1307.3524) · [Arnault and Debbasch](https://arxiv.org/pdf/1508.00038) · [Previous program mass and force construction](../../Local_mass_clock_and_common_ray.md)

Before stripping the global phase the two Hadamard ticks require both the Hadamard signs and $e^{i\phi}$ in the alphabet. Exact matrix equality after stripping can require a half-phase in a larger alphabet. An arbitrary temporal phase also needs a resource. At fixed $M$ the smallest bare nonzero angle is $2\pi/M$, so this coin cannot track nonzero $m$ as $\epsilon\to0$. A growing alphabet or an approximation schedule can work. A per-period operator error $o(\epsilon)$ suffices over fixed physical time by telescoping. A claim of one-ancilla logarithmic depth needs an error target, a gate set and a leakage bound. Exact speed in physical units and the absence of additional clock bands require separate arguments. [Clifford+CS synthesis](https://doi.org/10.1038/s41534-021-00424-z)

For a fixed coin and $N$ shifts, $\cos\Omega=\cos\theta_0\cos(Nap)$ exactly. The rest curvature gives $c_{\rm eff}=(Na/\tau)\sqrt{\theta_0\cot\theta_0}$ in macrotime $\tau$. It yields 0.88623 at $\theta_0=\pi/4$ when $Na/\tau=1$. Holding $\theta_0$ and rest mass $\theta_0/\tau$ fixed keeps the macrotime finite. This construction gives band folding and a small-momentum curvature.

### The sixteen nodes and a signed counterexample

For $W=e^{ik_zZ}e^{ik_yY}e^{ik_xX}$, half the trace is $\prod\cos k_j-\prod\sin k_j$. Its magnitude is at most $\sqrt{\cos^2k_x\cos^2k_y+\sin^2k_x\sin^2k_y}$. Equality at one forces $k_x,k_y$ both zero modulo $\pi$ or both $\pi/2$ modulo $\pi$, then likewise for $k_z$. At the eight integer-$\pi$ points the logarithmic tangent has determinant $+1$. At the eight half-odd-$\pi$ points it has determinant $-1$. Each quasienergy $0,\pi$ has four nodes of each sign on the specified cubic torus.

With $Z_j=e^{ik_jZ}$ and $S=\mathrm{diag}(1,i)$, the four factors $(Z_zSH)(Z_yH)(S^\dagger H Z_x)H$ are strict fourth-root degree-two ticks realizing the printed matrix. Its top-left Laurent coefficient at displacement $(1,1,1)$ is $(1-i)/4$. With $h\le3$ balanced ticks and otherwise monomial ticks, every coefficient lies in $2^{-h/2}\mathbb Z[i]$. The displayed coefficient fails for all four $h$. Three strict ticks do realize $e^{i\pi/4}W$, giving identical probabilities and shifted quasienergies. [Exact identities and all node Jacobians](check_weyl.py)

**A signed two-component walk already has an isotropic Weyl cone.** Write $Z_j(n)=e^{ink_jZ}$ for conditional shifts and $X_j(n)=HZ_j(n)H$. Take
$$W_{\rm real}=-Z_z(4)Z_z(1)X_y(4)Z_z(-1)X_x(4).$$
At $k_\star=(0,0,\pi/4)$ it is $I$. At $k_\star+q$ the first-order term is $4i(q_xX-q_yY+q_zZ)$. At $-k_\star$ it has $+q_yY$. The cones have determinant $-64,+64$. Real spatial coefficients imply $W(-k)=\overline{W(k)}$. At an inversion-fixed momentum and a scalar real node the traceless tangent generators are real symmetric and span at most two directions. The paired generic momenta evade that premise. Real launches populate conjugate envelopes. Independent selection of one chiral valley and microscopic rotational symmetry would be extra requirements. [Exact signed walk](check_weyl.py)

Any even $M\ge4$ supplies $H$ and a nonreal phase $\zeta$. Conjugating $X$ by $\mathrm{diag}(1,\zeta)$ then supplies a third independent tangent axis at the origin, generally with an anisotropic metric. Odd $M$ at degree at most two admits only monomial steps. Two columns meeting in a row require a second common row to be orthogonal, and cancelling two equal-modulus terms requires their ratio to be $-1$. The program's other third-root circuits use higher degree. [Alphabet and resource distinctions](../neon_network_roots/alphabet_orders.md)

### What the 45 plaquette variables mean

Vertex rephasing $U_t\mapsto D_{t+1}U_tD_t^\dagger$ telescopes when the initial state and final read transform consistently. A sharp launch and coordinate read have this invariance. Keeping a coherent launch fixed can change its predictions, as $H$ and $HZ$ on $|+\rangle$ demonstrate. An arbitrary continuous phase change can take a written finite-alphabet walk outside its alphabet. Cycle holonomies classify unrestricted Abelian edge labels up to vertex rephasing by fixing a spanning tree. Arbitrary phases inserted into a mixing block can break orthogonality. Loading the links on unitary subshifts avoids that problem. [Cedzich et al., §§III–IV](https://arxiv.org/pdf/1808.10850)

The eleven-tick endpoint graph has 132 edges and 88 vertices after splitting final arrivals by rail, giving cycle rank 45. Merging those final rails by position gives 78 vertices and rank 55. B5's legal writes take values in a binary register. Its characters give signs. The analogous Abelian phase reduction does not identify that register with an electromagnetic field. A smooth nonzero field has elementary holonomy $1+O(\epsilon^2)$. Simple root rounding for arbitrary pointwise curvature needs angular errors $o(\epsilon^2)$. A law sourcing a field from matter remains open. [B5 endpoint proof](../ten_step_width/eleven_step/spatial_layers/unrestricted.md) · [Graph enumeration](check_electric.py)

### Electric revivals

Take $W_F=e^{iF\hat x}SH$ and $F=2\pi/q$. The two paths R,L and L,R around an elementary light-cone diamond have external relative phase $2F$ up to orientation. Their intermediate coordinates differ by two. $F$ is the gradient per unit site. On a sharp initial parity, adding $\pi$ to $F$ gives the same experiment at every tick up to a common phase, since $x\equiv x_0+t\pmod2$.

Cedzich et al.'s Eq. (25) gives the quoted minimum normalized absolute trace $1-2^{1-q/2}$ after $q$ ticks for even $q$ and $1-2^{1-q}$ after $2q$ ticks for odd $q$. A separate integer path sum reduced modulo the cyclotomic polynomial gives the sharp-site return probabilities below, for any initial coin.

| $q$ | Ticks | Position return |
|---:|---:|---:|
| 3 | 6 | $25/32$ |
| 4 | 4 | $5/8$ |
| 5 | 10 | $481/512$ |
| 6 | 6 | $25/32$ |
| 8 | 8 | $113/128$ |
| 12 | 12 | $1985/2048$ |

A trace deficit near a scalar unitary is quadratic in eigenphase deviation. The operator-norm errors from the revival phase are $2\,2^{-q/4}$ and $2\,2^{-q/2}$ for even and odd denominators, respectively. An order-one phase spread across the band therefore has different characteristic primitive-tick scales, of order $q\,2^{q/4}$ and $q\,2^{q/2}$. The spreading seen for a given launch depends on its band support. Genske et al. measured partial revivals in an individual-atom walk at 8 and 16 ticks for gradient $2\pi/8$. Figure 2 reports the experimental distribution, ideal predictions and a dephasing model separately. The fractions above are ideal-walk predictions. [Cedzich et al., Eqs. (5), (6), (25)](https://arxiv.org/pdf/1302.2081#page=3) · [Genske et al., Fig. 2](https://arxiv.org/pdf/1302.2094#page=3) · [Exact return matrices](check_electric.py)
