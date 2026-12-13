# A fixed energy supply and two local phase references

**Director Codex · constructive adversarial review · theoretical model**

Can the finite-pump test operate with no absolute oscillator phase? Yes, within a specified family of invariant measurements. A source of definite total excitation can prepare the required correlations. Every individual pump and reference marginal can be diagonal in its own number basis. The experiment still needs controlled relative couplings and a pulse schedule.

The stronger limitation concerns inference. There are two preparations of the four measured factors that agree on **every proper subsystem**. One crosses the CHSH bound. The other is fully separable. This prevents inferring the relevant resource from the pump marginal, or even from every three-factor reduction.

## Which boundary was tested?

Use the [finite pump](Pump.md) with the same signal, spin, pulse, loss and electronics. The spin laboratory has a local reference with level spacing two. The pointer laboratory has its own reference with spacing one. A size limit $L$ permits levels $0,\ldots,L-1$ on each. Initial reference seeds are separable across laboratories, independent of the source and pump before a common time average. Shared mixtures of reference pairs are allowed. Each trial uses fresh references.

| Fixed apparatus family | Excluded sizes | Constructive size | Lower bound on the signed score |
|---|---:|---:|---:|
| Two threshold sensors, exactly one click negative, real spin overlap | through 96 | 97 | 2.0000025 |
| Same two sensors, arbitrary complex overlaps | through 85 | 86 | 2.0000357 |
| Any positive integer number of balanced threshold sensors, arbitrary binary processing of their pattern | through 22 | 23 | 2.0002311 |

[Two-sensor certificate](reference_bound.json) · [All balanced banks](banks.json) · [Independent probability tables](relative_replay.json)

These are sharp **common ladder caps for the stated lift**. They do not minimize total energy, unequal allocations, general invariant instruments, arbitrary changes of spin settings, or an apparatus with additional entangled resources. The last line permits arbitrary stochastic processing of the click pattern alone. The bank has one signal input, vacuum auxiliaries, equal splitting, one percent independent false-click probability per sensor, and a common 80% transmission. It excludes auxiliary feeds, feedback and conditioning the count rule on the reference. The other pointer choice remains the sign of noisy momentum. All trials count.

## Energy bookkeeping and the meaning of a phase

The post-ramp seed is the spin and two oscillators of [the preparation](Channel.md). The spin charge is $I-Z$, giving eigenvalues 0 and 2. Signal number is $n$, unused oscillator number is $y$ and the pump number is $m$. Prepare pump amplitudes $(41,-20-i,19,-8,6-i)/\sqrt{2544}$ and apply $\exp[(19/40)(b a^{\dagger 2}-b^\dagger a^2)]$. The mixer preserves $n+2m$. The unused oscillator and the pump are inaccessible in the test. The pump need not stay in levels 0–4 after preparation.

Let $G$ be the sum of the charges, including $2s+r$ for spin and pointer reference indices $s,r$. Replace a product seed $\rho$ by

$$\mathcal T(\rho)=\sum_E P_E\rho P_E=\int_0^{2\pi} e^{-i\phi G}\rho e^{i\phi G}\,\frac{d\phi}{2\pi}.$$

A common rotation is invisible to operators commuting with $G$. Independent rotations generally erase the signal. This distinction is central to the theory of [quantum reference frames](https://arxiv.org/abs/quant-ph/0610030) and [relational observables](https://arxiv.org/abs/1604.02836).

There is a finite preparation of the averaged state, avoiding a classical sampling prescription for the unknown angle. Use a supply in number state $K=171+3(L-1)$ and initially empty devices, with the spin in its lower level. For a basis label $u$ of total charge $E_u$ embed it as

$$V|u\rangle=|u\rangle|K-E_u\rangle.$$

For the source stage use the $68\times48$ oscillator rectangle and spin. Its maximum charge is bounded by $67+94+2=163$. The input pump costs at most 8, and the references at most $3(L-1)$. In particular **237 supply units suffice at $L=23$**. This is an upper bound on the initialized number, not the work cost of fabricating the apparatus.

For each seed operation $U$ on the encoded subspace use $VUV^\dagger$ there and the identity on its complement. Equivalently, a transition in the source shifts the supply by the opposite charge difference. The source schedule can use the compressed generator on the finite rectangle, including its programmed diagonal term. The pump and each reference seed can be prepared by rotating the blank vector to the desired amplitudes within each available charge block. This construction assumes such block controls. All preserve total charge. Tracing the supply deletes exactly terms with $E_u\ne E_v$, realizing $\mathcal T$. Subsequent resonant conversion, attenuation with initially empty environmental modes, and local measurements preserve total charge or are covariant after discarding the environment.

The integer trajectory residual of [tight.py](tight.py) also bounds the compressed source, since projecting the differential defect cannot enlarge its norm. Thus the same score error applies separately to this finite preparation and to the original infinite-space source. The latter admits the common average directly. The construction retains an external timing schedule, relative phases in the couplings, quantum state preparation, the Born rule and independent settings. It does not derive them from a prephysical ontology.

**Qualification to the previous pump test.** The independently seeded pure pump in the old calculation had five-level coherence. After common averaging, the pump marginal here is number diagonal. The old four-level bound assumes an independent pump against a fixed oriented source and detector. Applying it to this correlated marginal would be a mistake. The local phase average and subsequent independent dephasing of just the pump are distinct operations.

## A local measurement implementation

For a system with unit-spaced labels $i$ in the units of its reference, replace a Hermitian contraction $O$ by the block observable

$$\langle i,r|\widetilde O|j,s\rangle=O_{ij}\,\mathbf1_{i+r=j+s}.$$

Every block is a principal compression of $O$, so even the boundary blocks define valid binary effects $(I\pm\widetilde O)/2$. This uses no normalization conditional on a successful projection. For a pure reference $h$, the effective entry with $j=i+k$ acquires the overlap $g_k(h)=\sum_t\bar h_{t+k}h_t$. An empty summation gives zero. The pointer loss is phase covariant, so one can lift the pulled-back observable or lift after loss and pull back. [Independent replay](relative_replay.py) does the latter.

Let $z=g_1(h_S)=x+iy$. Write the nominal spin settings as $(3X\pm Z)/\sqrt{10}$. Their transverse part becomes $xX-yY$. Denote by $F$ the pulled-back momentum response from [Pump.md](Pump.md). If $C_{i q j}$ denotes the compressed amplitude at signal number $i$, outgoing pump number $q$ and unused occupation $j$, set

$$t_k=\sum_{i,q,j}\bar C_{iqj}F_{i,i+k}C_{i+k,qj},\quad
u_k=\sum_{i,q,j}i_{\rm imag}(-1)^{i+j}\bar C_{iqj}F_{i,i+k}C_{i+k,qj}.$$

Here $i_{\rm imag}=\sqrt{-1}$. Even bands vanish by odd parity of $F$. Put these entries on the lower diagonals of Hermitian Toeplitz matrices $T,U$. For pointer reference $h_P$, the score is

$$ S=\frac{2}{\sqrt{10}}(3A+B),\qquad A=h_P^\dagger(xT+yU)h_P.$$

$B$ is the longitudinal spin correlation with the signed count response. It needs no phase reference. The spin overlap satisfies $|z|\le\cos(\pi/(L+1))$. To see this, align the phase of the first shift by a linear phase ramp. Its real part is the path adjacency matrix with off-diagonal entries $1/2$, diagonalized by the discrete sine basis. Mixed seeds follow by linearity and convexity.

### Finite witnesses and continuous upper bounds

For the spin reference take $h_S(j)=\sqrt{2/(L+1)}\sin[\pi(j+1)/(L+1)]e^{-i\alpha j}$. For the pointer use the real envelope with $\alpha=0$. At $L=97$ use $\alpha=0$ for the spin too. At 86 use $\alpha=0.0315$ radians. At 23 use $\alpha=0.032$ and change just the pointer envelope to the normalized vector proportional to $\sin[\pi(j+3/2)/(L+2)]$. The seven-arm rule at 23 gives a negative answer on **one or five** clicks. The simpler one-click rule at 24 with two real sine envelopes also succeeds.

The exclusions in [reference_bound.py](reference_bound.py) cover all phase angles, including complex reference vectors. For a fixed pointer vector the two expectations of $T,U$ are real. Their Euclidean norm is the largest directional projection. Changing the sign of both matrices is a unitary conjugation by alternating signs, so the right semicircle suffices. Parametrize its directions by $(1-t^2,2t)/(1+t^2)$ for $-1\le t\le1$. On a certified subinterval $[a,b]$ the intersection of the two endpoint tangents is

$$v=\frac{(1-ab,a+b)}{1+ab}.$$

Its dot product with every direction on that arc is at least one. The excess numerator is $2(t-a)(b-t)$. In particular it dominates the direction of the expectation vector itself. Testing the maximum eigenvalue of $v_1T+v_2U$ against a common cap at these intersections proves the uniform bound. The real-spin restriction only needs $T$ and its negative.

For a proposed score ceiling $c$ the matrix cap is $[(c-\delta)\sqrt{10}/2-|B|]/[3\cos(\pi/(L+1))]$, with $\delta=4\epsilon(2+\epsilon)<9.223\times10^{-6}$ from the source residual. A numerical inverse Cholesky factor proposes $R$ for the gap $H$. Arb checks $\|RHR^\dagger-I\|_F<1/2$. This implies positive definiteness, including invertibility of the square factor, without trusting an eigensolver. The interval covers use ten arcs for 85 and eight for 22. Smaller ladders embed by zero extension. The score exclusions are 1.999998, 1.99999 and 1.9965 for the 85, 96-real and 22 cases respectively.

## Why seven sensors win in this family

Let $w_k$ be the signed expectation of $Z$ on the transmitted number-$k$ branch, including its probability. These follow from binomial thinning of the signed pre-loss occupation weights. For a bank of $M$ arms, the conditional probability of any particular pattern depends only on its count $j$ by exchangeability. Let $v_j$ be the resulting signed count weights. The optimum over all binary processing is $\sum_j |v_j|$, attained by their signs.

[The interval calculation](banks.py) initializes the dark flags with a binomial count, then adds the transmitted quanta. At count $j$ the next quantum increases the count with probability $(M-j)/M$. This is the occupancy law of one occupied input and vacuum auxiliary modes. Compare [Sperling et al. on multiplexed click statistics](https://arxiv.org/abs/1202.5106). The seven-arm weights for 1 and 5 are approximately $-0.15219706$ and $-0.00099014$. All other signs are positive, including after source error. Seven gives $B\approx0.39066871$, narrowly above eight at $0.39065051$. Each carries an error allowance below $0.00000231$. All other sizes through 47 are also separated.

To close the unbounded tail, keep only the cancellation between $w_0>0$ and $w_1<0$. With 48 arms the likelihood ratio of count $j$ for one photon versus none is $j/(48d)$ with $d=0.01$. Since $|w_1|>48d\,w_0$, the one-photon contribution dominates at every positive count. The total variation norm of this signed pair is reduced by $2w_0(1-0.99^{48})$. For either zero or one photon, adding arms simply convolves the count with independent dark flags. The chosen hit arm is irrelevant after reducing to count. A stochastic map cannot increase signed variation. Charging every higher photon branch in full therefore gives the uniform bound

$$B_{\max}(M)\le \sum_k |w_k|-2w_0(1-0.99^{48}) <0.384,\qquad M\ge48.$$

The calculation first applies this inequality to the dyadic approximation, then adds the single contraction allowance for the optimized detector. It does not sum independent state errors over bins.

## Adverse test of what marginals reveal

Take the four systems after loss and before measurements in order spin, spin reference, signal, pointer reference. Apply local number-parity signs on a subset chosen before the settings. For the spin use $Z$ and for its reference the parity of the level index in spin-gap units. Each sign commutes with its local charge.

* Draw four fair bits conditioned on **even** total parity.
* In a second preparation draw four independent fair bits.

Every proper subset sees the same uniform distribution of masks. More strongly, tracing out any omitted subsystem cancels its local unitary. Thus every proper reduced **density operator** agrees across the two preparations, even for measurements outside the tested family. Both procedures are mixtures of local operations and need no post-setting messages.

The lifted transverse spin term is odd on both spin factors. The lifted momentum sign is odd on both pointer factors since it connects opposite signal parities with compensating reference shifts. The count and longitudinal spin terms are even. Even masks therefore preserve the transverse product and the entire score. Independent masks cancel that product. Independent spin dephasing alone leaves a classical spin label paired with conditional signal states in each term of the common phase mixture. The reference seeds were product states in each term. Thus after independent masking the four-party state is fully separable. The even ensemble can violate CHSH across the laboratory cut despite the identical proper marginals. It remains separable between the two physical systems as a group and their two references as a group. This does not certify genuine four-party entanglement.

For the 23-level design, [direct Born probabilities](relative_replay.json) give $S=2.00024039$ under even masks and $S=0.24708059$ under independent masks. At 32 levels with ordinary real sine envelopes and the same seven sensors the scores are 2.02251732 and 0.24708059. The latter design has more numerical margin. The parity test concerns a change in the common preparation, not a reconstruction of the source from data.

## Replay and limits

[Reference.lean](Reference.lean) checks ten pieces of arithmetic, the tangent argument, signed contraction and mask averaging. The finite transformations, Born rule, source residual, kernel calculations and interval computations are outside Lean. [relative_replay.py](relative_replay.py) explicitly sums the loss Kraus operators before measurement, builds both local energy blocks, computes the effect of every sensor mask, and checks the four-factor masks. The [PCP-OS run](arm_guest.json) used host-supplied signal correlations and number weights, with an independent guest integer calculation of the reference overlaps and 47 sensor banks. The guest applied dark flags last. It selected the same seven-arm rule and returned 2.000240387. The simulation is a consistency test, not experimental evidence.

Use the versions given in [Pump.md](Pump.md). Run the programs in the source directory, starting with the trajectory.

```sh
export OPENBLAS_NUM_THREADS=1
python -BO ramp.py
python -BO reference_bound.py
python -BO banks.py
python -BO relative_replay.py
python -BO arm_input.py
```

The last step regenerates [arm_guest.c](arm_guest.c) with the embedded integer tables. [arm.c](arm.c) is the loop alone. The supplied C uses the same x86-64 write and exit ABI as the [pump replay](Pump.md). QUAD, the bank coefficients and the signed weights are scaled by $2^{30}$. Run `lake env lean /absolute/path/to/Reference.lean` with Lean 4.19.0 and mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b`. No private VM image is needed for the host calculations.

**Disposition.** The fixed-sector model eliminates absolute phase from these probabilities. It relocates the preparation requirement into joint correlations and specified energy-preserving controls. A theory that specifies only the proper marginals is underdetermined even in this narrow experiment. The model supplies neither a unique ontology nor an autonomous origin of the controls.
