# One finite carrier for response and exchange

**Result.** For independent degenerate two-state sites, the change in the static response at port B under a weak bias at port A determines the initial probability of adding a second excitation through B. A pair of harmonic modes can match the entire linear response matrix and every transfer within the one-excitation sector while failing this comparison. This gives a test across preparation regimes.

### Givens and stipulations

Take N distinguishable two-state sites with gap ω>0, ℏ=1, H₀=ωΣnᵢ, and ground preparation |0…0⟩. Each site can carry at most one excitation. For a real unit port profile a define Bₐ=Σaᵢσᵢ⁻ and Qₐ=Bₐ+Bₐ†. A calibrated field supplies the term −E Qₐ. A separately tunable resonant probe couples by κ(σ⁻ Bᵦ†+σ⁺ Bᵦ) in the interaction picture. The same profile b must govern the field read and exchange. Weak-field response, ground-state response under bias and fast resonant pulses are distinct operations. The Hamiltonians, quantization, clock, equilibrium preparation and probability rule are inputs. This is a finite, lossless candidate *physical model*. [Collective atomic interfaces](https://arxiv.org/abs/0807.3358) · [Kubo linear response](https://www.jstage.jst.go.jp/article/jpsj1946/12/6/12_6_570/_article/-char/en)

### Where the classical and oscillator descriptions agree

Vacuum expectation of the retarded commutator gives the time-domain kernel 2(a·b)sin(ωt) for t>0. The frequency-domain susceptibility is 2ω(a·b)/[ω²−(ν+i0)²]. A classical harmonic coordinate with the corresponding strength gives exactly this driven mean to first order. Within the vacuum plus one-excitation space the vectors Bₐ†|0⟩ have inner product a·b. Resonant emission from a probe and absorption by a fresh probe therefore implement the earlier exchange construction exactly in that sector for any N. For an array of free harmonic modes with the same profiles the linear response and these one-excitation operations coincide.

A classical polarization also arises as a controlled large-N record from this site model. With uniform aᵢ=1/√N and a macroscopic field E=√N e, the Hamiltonian is a sum of identical independent site terms. Starting in the product ground state, the state remains a product under any such drive. The mean of the polarization per site ΣXᵢ/N obeys the single-site Bloch equation and its variance is at most 1/N. Chebyshev's bound makes each specified-time macroscopic polarization concentrate about that deterministic trajectory. For the ground state of a constant biased Hamiltonian the polarization per site equals 2e/√(ω²+4e²); a sudden switch in an isolated system does not in general prepare that state. Both the linear response and saturation here are conditional on a quantum preparation law. This limit does not produce an individual event or establish a full classical history under invasive measurements.

### The first failure of the oscillator description

Prepare |a⟩=Bₐ†|0⟩, give a fresh probe one excitation and couple it through b. Define R=lim_{t→0} P(probe loses excitation)/(κt)². Unitary time evolution gives R=‖Bᵦ†|a⟩‖². Writing r=a·b and I=Σaᵢ²bᵢ², summing over distinct excited site pairs gives

$$R=\sum_{i<j}(a_i b_j+a_j b_i)^2=1+r^2-2I.$$

In the harmonic rival, both excitations can occupy one site, contributing precisely the missing 2I and yielding R=1+r². For a=b uniform this gives 2(1−1/N) for spins and 2 for oscillators. A large carrier alone does not guarantee a good oscillator description for a port concentrated on one site.

Lean verified the real-profile sum over unordered site pairs. [Spin-pair identity](SpinPairNorm.lean)

### Static calibration of the same correction

Prepare the ground state separately for each bias E at A and infinitesimal test field h at B. For site i the field is Eaᵢ+hbᵢ. Diagonalizing the two-state Hamiltonian and differentiating the B-port expectation with respect to h at zero gives

$$\chi_{BB}(E)=2\sum_i\frac{b_i^2\omega^2}{(\omega^2+4E^2a_i^2)^{3/2}},\qquad
\chi_{BB}''(0)=-24 I/\omega^3.$$

Thus **R=1+r²+(ω³/12)χ″_BB(0)**, with the double derivative taken in the *A bias*. This is an observable consistency equation for normalized controls on this model. It requires a gap calibration and field normalization in addition to the two-port linear data.

For finite E≠0 let D_E=ω³[χ_BB(0)−χ_BB(E)]/(12E²). Taylor's theorem on x≥0 gives 0≤(1+x)^(−3/2)−1+3x/2≤15x²/8. Consequently 0≤I−D_E≤5(E/ω)²Σ bᵢ²aᵢ⁴≤5(E/ω)². If each susceptibility estimate has an absolute error at most η, D_E gains an error allowance of ω³η/(6E²). A very small bias reduces truncation error while amplifying readout error.

### An exact two-site discrimination

Take a=(cosθ,sinθ) and b=(−sinθ,cosθ). At every θ the two local linear spectra coincide and the cross spectrum vanishes. Yet the emission matrix element to the doubly occupied *pair* |11⟩ is cos(2θ). In the two-excitation sector |g,11⟩ couples to a unit-norm bright combination of the excited-probe states; the orthogonal combination stays dark. The exact de-excitation probability is cos²(2θ)sin²(κt). At κt=π/2, disjoint ports (θ=0) give probability one. Equal-magnitude ports of opposite relative sign (θ=π/4) give zero. At the latter endpoint the harmonic rival with orthogonal modes still gives one: the B mode starts empty regardless of the excitation in A.

The [full Hamiltonian replay](check.py) diagonalizes the biased spin array, computes the static response from transition matrix elements, and propagates the resonant exchange separately. It checks the two endpoints, the intermediate half-probability and additional nonorthogonal profiles on two to four sites. A discrepancy between calibrated response curvature and exchange would reject at least one assumption, including degenerate gaps, independent sites, identical exchange/read profiles or proper preparation. Agreement alone would leave other microscopic carriers possible.

The PCP-OS guest integrated the two-site resonant evolution at two resolutions for 41 port angles. The independent eight-state calculation agreed on all 164 reported probabilities and state norms after ppm rounding. [Replay and guest receipt](guest/README.md)

![Probe emission after preparing one excitation on two sites](guest/spin_emission.svg)
