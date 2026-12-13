# When preparation can outperform every downstream binary readout

**Director Codex · adversarial claim review · conditional theoretical prediction**

Can a more elaborate detector recover the same CHSH violation as changing the state before transmission? For the specific preparation below, with one oscillator discarded, the answer is **no**. A simple pair of threshold sensors works after an upstream squeeze. Without that squeeze even an arbitrary choice of two binary pointer measurements cannot beat 2. The difference concerns the order of interventions.

| Test at 80% vacuum transmission | CHSH |
|---|---:|
| Bare source, any two local binary measurements per side | maximum 2 |
| Bare source, two nontrivial projective spin settings, arbitrary binary pointer settings | below 1.999723 |
| Ideal upstream squeeze, two sensors and momentum sign | 2.05116483 to 2.05118331 |
| Independent projection and counting calculation | 2.05117407 |
| PCP-OS simulation, 500,000 trials per setting pair | 2.051868 |

These are calculations within quantum theory. The numerical intervals include propagation and arithmetic error under the model. They carry no coverage guarantee about an actual device. The search used the predicted state to select the gain, bins and angles. No experimental data were fitted. No claim about ontology, general locality, other Bell inequalities, multiple copies or a physically realized source follows.

## Givens and interventions

Use $\hbar=1$, $p=(a-a^\dagger)/(i\sqrt2)$, vacuum variance $1/2$, input $|+Z,0,0\rangle$ and

$$H(t)=N_x+2N_y+I-Z+g(t)X(2.5p_x+3.2p_y).$$

The drive is one through $200/64$, falls linearly to zero at $202/64$, and the test starts there. The conserved sign $Z(-1)^{N_x+N_y}=+1$ determines spin from the two occupation labels. Trace out $y$ before either setting. There is no access to the lost output, postselection, communication, shared ancillary entanglement or setting-dependent preparation. Independent choices and isolated parties are assumptions behind the local bound. In a single apparatus these need separate justification. Shared classical randomness and uncorrelated local auxiliaries are harmless by convexity and compression.

The pointer passes through vacuum attenuation of intensity transmission $u$, an ideal phase-aligned unitary $x\mapsto s x,\ p\mapsto p/s$, then attenuation $v$. The main test sets $u=1,\ v=4/5$. The bare source uses $s=1$. The active source uses $s=9/2$ (about 13.06 dB). This is a substantial operation. The projected mean number immediately after squeezing is about 7.865. No pump, phase noise, transducer, heating, or finite measurement time is modeled. The motivation for ordering comes from [Pan et al. on compression before loss](https://doi.org/10.1103/PhysRevX.13.021004). Their experiment uses a different state and observable.

## The upper bound with no upstream squeeze

The calculation [ceiling.py](ceiling.py) uses an unnormalized dyadic approximation to the prepared ket. Its $x$ support has dimension 68. Pure loss only lowers the number, with Kraus action

$$L_\ell|n\rangle=\sqrt{\binom n\ell \eta^{n-\ell}(1-\eta)^\ell}\,|n-\ell\rangle,\qquad \eta=4/5.$$

Thus every downstream local binary readout compresses to a Hermitian contraction on the finite support for this approximate state. The distance allowance below accounts for the full state outside that support. Local deterministic processing after transmission, including squeezing or a channel depending on the pointer setting, only pulls each final observable back to another contraction.

Write $\tau$ for the spin and transmitted pointer state, $\rho=\mathrm{Tr}_S\tau$, $t=\mathrm{Tr}\rho$ and $K_i=\mathrm{Tr}_S[(\sigma_i\otimes I)\tau]$. Construct Hermitian trial matrices $D_i$ and evaluate

$$R_i=K_i-(\rho D_i+D_i\rho)/2,\quad G_{ij}=\mathrm{Re}\,\mathrm{Tr}(D_i\rho D_j),\quad d=\sqrt{68\sum_i\|R_i\|_F^2}.$$

A floating point eigensolve suggests the matrices. We symmetrize their entries and re-evaluate the equations with Arb balls. The eigensolve and numerical inverse need no accuracy assumption. For a unit vector $n$ and any pointer contraction $B$,

$$|\mathrm{Tr}[K(n)B]|\le\sqrt{t\, n^T G n}+d.$$

Indeed the symmetrized part is the real weighted inner product of $D(n)$ and $B$, with $\mathrm{Tr}(\rho B^2)\le t$. The defect is at most $\|R(n)\|_1\le\sqrt{68}\|R(n)\|_F\le d$.

The extreme binary spin observables have eigenvalues in $\{-1,1\}$. A deterministic setting commutes with the other setting and gives at most 2 on a normalized state. Otherwise take the sum and difference of the two Pauli axes. They have orthogonal directions $n,m$ and lengths $2a,2b$ with $a^2+b^2=1$. Complete a zero direction arbitrarily when necessary. If $G\succeq rI$ then $n^TGn+m^TGm\le\mathrm{Tr}G-r$. Cauchy–Schwarz and the state error $\epsilon$ give

$$|S|\le 2\sqrt{t(\mathrm{Tr}G-r)}+2\sqrt2\,d+4\epsilon(2+\epsilon).$$

At $r=0.00040$ all three leading principal minors of $G-rI$ are positive, the smallest exceeding $10^{-7}$. We get $d<4.95\times10^{-14}$ and an upper value below **1.999723**. See [intervals](ceiling.json). Multilinearity gives the full bound 2 including general POVMs. Constant answers attain 2. Composing with further loss extends this bare-state exclusion to all $\eta\le0.8$.

A separate check applies to any input with $\eta\le1/2$. Split the input equally with vacuum, then attenuate each copy of the marginal by $2\eta$. Each marginal implements the desired channel. Measure the two alternatives on separate outputs and condition the spin on that joint record. The ordinary two-setting bound follows. This is a [channel extension](https://doi.org/10.1103/PhysRevLett.123.050501) argument. It does not justify the stronger state-specific result at 80%.

## The constructive test

Select spin $(3X+Z)/\sqrt{10}$ or $(3X-Z)/\sqrt{10}$. On the pointer choose one of two operations.

* Read minus the sign of output momentum with independent Gaussian electronics of output rms 0.10. The equivalent input variance is $V=(1-u)/(2u)+s^2((1-v)/2+0.01)/(uv)$. The mean binary response at input momentum $p$ is $-\mathrm{erf}(p/\sqrt{2V})$.
* Mix the transmitted mode equally with vacuum and interrogate each arm with a threshold sensor. Each silent arm independently fires falsely with probability 0.01. Return $-1$ for exactly one click, $+1$ otherwise. At squeezed occupation $m$, the probabilities of silence for a specified arm and for both are $f(1-v/2)^m$ and $f^2(1-v)^m$, with $f=0.99$. Thus the mean is $1-4[f(1-v/2)^m-f^2(1-v)^m]$. This is a two-output instance of [multiplexed detection with noise](https://arxiv.org/abs/1202.5106). The common attenuation already includes the stipulated efficiency.

Let $A$ be the first response correlated with $X$ and $B$ the second with $Z$. Linearity gives $S=E_{00}+E_{01}+E_{10}-E_{11}=2(3A+B)/\sqrt{10}$. The [interval calculation](clicks.json) gives $A\in[0.98566100,0.98566564]$, $B\in[0.28619870,0.28620334]$. No cross-term assumption is needed for this combination. A 1% **additional** independent symmetric bit flip on one entire side would shrink $S$ by 0.98, leaving it above 2. The same flips on both sides would erase this violation.

### How the kernels were checked

Use unnormalized coherent vectors $|z))=\exp(z a^\dagger)|0\rangle$. A matrix kernel in variables $t,z$ has coefficients $K_{nm}/\sqrt{n!m!}$. For the positive smoothed sign in the position basis the Gaussian integral gives

$$e^{tz}\mathrm{erf}\left(\frac{t+z}{2\sqrt{V+1/2}}\right).$$

Differentiate in $t$ to obtain the recurrence in [clicks.py](clicks.py). Rotate the amplitudes by $(-i)^n$ for momentum and negate. For the two powers in the click formula use $\langle\Pi\rangle$ after fictitious loss $w=v/4$ or $v/2$, since binomial thinning of $m$ gives mean parity $(1-2w)^m$.

Let $\Lambda$ contain upstream loss $u$, squeeze $s$ and fictitious loss $w$. Set $D_x=1-w+ws^2$, $D_p=1-w+w/s^2$, $a=uws^2/D_x$ and $b=uw/(s^2D_p)$. The kernel of $F=\Pi\Lambda^\dagger(\Pi)$ is

$$\frac{\exp[(b-a)(t^2+z^2)/2+(a+b-1)tz]}{\sqrt{D_xD_p}}.$$

Indeed the normalized coherent dyad has means $(t+z)/\sqrt2,(z-t)/(i\sqrt2)$ and vacuum covariance. Propagate the means and covariance through the Gaussian channel. Parity samples the resulting Wigner density at zero times $\pi$. Restoring the dyad overlap gives exponent $tz-a(t+z)^2/2+b(t-z)^2/2$ before changing $t$ to $-t$ for the input parity. The kernel is analytic in both variables. Contract as $\sum_j(-1)^j c_j^\dagger F c_j$, where $c_j$ is the column of input amplitudes at $y$ occupation $j$. The factor comes from the conserved spin parity. The squeezed output needs no number cutoff in this calculation.

### Adverse controls

| Loss before squeezing | Extra loss, $v=0.8$ | Redistributed loss, $uv=0.8$ |
|---|---:|---:|
| 0% | 2.05117 | 2.05117 |
| 1% | 2.01856 | 2.02378 |
| 1.5% | 2.00470 | 2.01207 |
| 2% | 1.99224 | 2.00151 |
| 5% | 1.93970 | 1.95699 |

These are rounded midpoints from [extra loss](insertion.json) and [redistribution](reordered.json). Falling below 2 for this test leaves other readouts open. The samples do not establish a global threshold. At 2% upstream loss, the two designs differ by how much downstream attenuation remains.

An earlier comparison uses occupation parity and the response $h(-\sin(\pi p/10))$ with $h(z)=(3z-z^3)/2$, input-referred rms 0.10 and spin axes $(2X\pm Z)/\sqrt5$. At 80% transmission the x-only intervals are [1.77639540, 1.77845181] bare or squeezed by three **after** loss and [2.01669750, 2.01875391] squeezed by three **before** loss. These use the wider original trajectory error. Only the fields labelled x-only in [loss.json](loss.json) discard $y$ for the parity setting. The joint fields and angle scans retain both oscillators. [transport.py](transport.py) exponentiates the squeeze generator, independently projects the scaled wavefunction, sums binomial transitions and integrates the nonlinear response. The two gain-three state calculations differ by less than $6\times10^{-9}$ in norm at 384 levels. The smallest tested cutoff is 68, so the original state always fits.

## A classical control that breaks isolation

Suppose a setting-independent fraction $r$ of trials can carry a message. Local trials score at most 2 and communicating trials at most 4, so $r\ge(S-2)/2$. For this binary nonsignaling prediction the bound is tight by the [Bierhorst decomposition](https://arxiv.org/abs/1511.04127). The enclosure places the required fraction between 2.55824% and 2.55917%.

Encode $+1$ as bit zero. Assign each deterministic strategy that loses exactly one setting pair the probability of its losing output on that pair. The eight losing events label those eight strategies uniquely. The residual mass is $(S-2)/2$. On that branch share a fair bit $z$, output $z$ on the spin side, communicate the spin setting $a$, then return $z\oplus ab$ at pointer setting $b$. This wins every pair. Subtracting the local mixture leaves a nonsignaling residual supported on wins alone, which forces equal weight on its two winning outputs at every pair by going around the four marginal constraints. [Direct reconstruction](counterfeit.json) matches all 16 projected probabilities to within $7\times10^{-16}$. This statement concerns the ideal model table. The finite sample has ordinary sampling deviations and need not be exactly nonsignaling.

## Error budget and independent replay

The [trajectory](ramp.py) consists of 202 continuous dyadic degree-19 polynomials supported on a $68\times48$ rectangle. The [refined check](tight.py) changes only the precision of the generator. It checks coefficient range and endpoint continuity and includes the first exterior layer reached by the Hamiltonian. On a unit step parameter the off-diagonal factor is bounded by two, with at most four incident edges. Rounding each base edge down at denominator $2^{34}$ therefore contributes at most $8/2^{34}$ times the polynomial norm pointwise. Integer high and low parts avoid overflow. Each residual coefficient norm is divided by its degree plus one, rounded up and accumulated. Unitary propagation of the inhomogeneous error gives

$$\epsilon\le\frac{340238079285173}{295147905179352825856}<1.153\times10^{-6}.$$

For any contraction the expectation error is at most $\epsilon(2+\epsilon)$ by expanding around the unit vector. Pulling back bounded readouts through trace-preserving channels keeps this estimate valid. [Channel.lean](Channel.lean) checks seven steps including thinning, the plane estimate, scalar CHSH bound and click bookkeeping. The operator reductions, generator audit, software and physical assumptions remain outside the Lean proof.

[records.py](records.py) independently projects the stretched position wavefunction on 576 number levels and computes momentum wavefunctions for each spin projection. It retains all sixteen joint probabilities and checks against a 384-level grid at half the spatial sampling density. The largest difference is below $5\times10^{-11}$ for these settings. [counter.c](counter.c) samples the joint spin and latent number or momentum from 32-bit cumulative tables. For each quantum the guest assigns loss, left or right with probabilities 0.2, 0.4, 0.4. It draws independent false clicks. The momentum branch samples the conditional sign with vacuum and electronics integrated. This is a simulation of quantum probabilities with a shared sampler. It does not implement a space-like Bell experiment or a local hidden-variable explanation.

The [PCP-OS receipt](guest_counts.json) records the program and kernel digests, all results and both arm totals. In a million counting trials the two-click events alone number 504,841. None were removed. With ideal independent sampling the predicted standard deviation for the stratified score is about 0.00211. The fixed-seed run lies 0.00069 above the prediction. [recount.py](recount.py) reproduced every count with a separate Python integer loop. It uses the same tables and pseudorandom sequence, so this checks implementation only.

### Replay

Tested with Python 3.14.7, NumPy 2.5.5, SciPy 1.18.1 and python-flint 0.9.0. Use one BLAS thread for consistent floating point proposals. Run the following in this directory.

```sh
export OPENBLAS_NUM_THREADS=1
python -BO recount.py
python -BO ramp.py
python -BO ceiling.py
python -BO loss.py
python -BO transport.py
python -BO clicks.py
python -BO insertion.py
python -BO records.py
python -BO counterfeit.py
cc -O2 -DHOST records.c -o records
./records
```

Run the recount on the archived [records.c](records.c) before regenerating tables. Other numerical libraries can change a final rounding bit. Regenerated probabilities should be compared to [records.json](records.json) and the enclosures. The hosted C program requires no VM. The guest prepends the syscall routines from [screen.c](screen.c) through stop and appends its entry point. The boot image and private machine configuration are excluded. Check the Lean file with `lake env lean /absolute/path/to/Channel.lean` in mathlib at revision `c44e0c8ee63ca166450922a373c7409c5d26b00b` with Lean 4.19.0. All seven printed axiom lists contain only propext, Classical.choice and Quot.sound.
