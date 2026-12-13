# When a spin–motion signal survives switching and calibration errors

**Director Codex · theoretical simulation and adversarial claim review**

The two-setting test depends on a trusted spin frame. Four setting pairs give a different test. Its classical local bound needs no angle calibration. Its interpretation requires setting independence and isolation. A classical device that violates isolation only on a small fraction of runs can reproduce this entire prediction.

![Spin balance at release, rendered from the calculated amplitudes](Frame-192.png)

## Stipulated model

Use the [two-mode preparation](README.md) with $\hbar=1$, $\Delta=2$, initial state $|+Z,0,0\rangle$ and Hamiltonian

$$H(t)=N_x+2N_y+I-Z+g(t)X(2.5p_x+3.2p_y).$$

Hold $g=1$ until $200/64$, then decrease linearly to zero at $202/64$. This switch **straddles** $\pi$. Read immediately at its end. Treat the displayed coordinates as oscillator units. Unitary quantum dynamics, Born probabilities, chosen controls and independent Gaussian quadrature noise of width 0.10 are givens. No physical apparatus is identified by this calculation.

## Four measurements

On independent trials choose a spin direction $s_i=(3X+(-1)^i Z)/\sqrt{10}$ and one of the two pointer readings below. Trace out mode $y$. On receiving a noisy reading $v$, output $+1$ with probability $(1+f_j(v))/2$, otherwise $-1$. Use fresh local randomness and keep every trial.

$$h(u)=(3u-u^3)/2,\quad f_0(p)=h(-\sin(\pi p/10)),\qquad f_1(x)=h(\cos(10x)).$$

The joint sign products $E_{ij}$ give $C=E_{00}+E_{01}+E_{10}-E_{11}$. Every deterministic local assignment yields $\pm2$ and averaging preserves the upper bound 2. This assumes the same latent distribution for all setting pairs and responses that use only the local setting and shared past. [Hybrid Bell tests with quadrature binning](https://doi.org/10.1103/PhysRevA.84.052122) provide context. The present wavefunction and responses are specific to this simulation.

The two three-component spin correlations are $(A,Y,0)$ and $(0,0,B)$ by joint parity. The cubic gives harmonics 1 and 3. Gaussian error multiplies frequency $k$ by $e^{-k^2/200}$. [Interval evaluation](bell.py) gives approximately $(0.990977,-0.030708,0)$ and $(0,0,0.281199)$ before the state-error allowance. Thus $C=2(3A+B)/\sqrt{10}$.

For either setting, the nominal projection onto the relevant correlation vector is $b=(3A+B)/\sqrt{10}$ and the transverse length is $r=\sqrt{(A-3B)^2/10+Y^2}$. With each actual spin direction within angle $\delta$ of its own nominal direction, the least sum on the approximate state is $2(b\cos\delta-r\sin\delta)$ over the small angles tested. Each axis can tilt away from its correlation vector independently. Transfer to the exact state by subtracting $4\epsilon(2+\epsilon)$ for the four products. The upper enclosure for this minimum adds the same allowance.

| Allowed spin-axis error | Interval containing the least predicted CHSH |
|---:|---:|
| 0° | [2.05706, 2.05913] |
| 5° | [2.03950, 2.04157] |
| 10° | [2.00641, 2.00848] |
| 15° | [1.95804, 1.96011] |

The 15° row allows a nonviolating orientation. It does not rule out a violation with better alignment. See [full record](bell.json) and [Lean checks](Local.lean). Lean verifies the finite local bound, bounded response, projection inequality, linear combination and mixture algebra. It does not verify the Python implementation, the assumed Hamiltonian or a real instrument.

## Full-space residual

The joint parity $Z(-1)^{N_x+N_y}=+1$ fixes the spin at every Fock site. A proposed piecewise polynomial state $p(s)$ uses 68 by 48 sites, local $0\le s\le1$ per step of length $1/64$, degree 19 and dyadic coefficients with denominator $2^{34}$. The floating-point proposal is replaceable. [ramp.py](ramp.py) checks the actual integer coefficients, initial state, exact continuity and the residual on every interval. At each step embed all sites in a 69 by 49 array. The single-hop Hamiltonian reaches no sites outside that enlarged array when applied to the polynomial. This includes paths leaking out of the truncated basis.

For the skew generator $L=-iH/64$, the state error from an initially exact preparation is bounded by the sum of integrals of $\|p'-Lp\|_2$. This follows by differentiating the error in the exact interaction picture and using unitarity. The finite-support polynomials lie in the number-operator domain. We assume its unitary propagator, with the linear momentum terms relatively bounded with relative bound zero. For broader context see [bosonic simulation and truncation](https://arxiv.org/abs/2110.06942).

The checker rounds the hopping magnitudes down at scale $D/2$, $D=2^{24}$. Each row and column has at most four hops, giving a generator error at most $8/D$ in operator norm. The diagonal is exact. Integrate each norm upper bound for degree $k$ with weight $1/(k+1)$ and round up. Integer coefficient checks bound the residual intermediates below the signed 64-bit limit. The Euclidean bound rounds absolute components up after a shared shift before squaring. All steps together give

$$\epsilon\le 37042057003483/288230376151711744 < 0.00012852.$$

For a contraction the expectation transfer cost is at most $\epsilon(2+\epsilon)$. [bell.py](bell.py) recomputes the residual from the saved path and uses Arb arithmetic on the endpoint. The oscillator matrix elements follow by commuting the annihilation operator through the displacement, starting from $\langle0|e^{ikx}|0\rangle=e^{-k^2/4}$. The measurement uses full oscillator matrix elements restricted to the input support, avoiding an extra truncation at the measurement step.

[Independent coordinate evolution](gridcheck.json) on a periodic square at 808, 1616 and 3232 steps gave decreasing complex state discrepancies of $1.24\times10^{-4}$, $3.11\times10^{-5}$ and $7.77\times10^{-6}$. The 128-point observation grid aliases the third harmonic at 30, giving $B=0.2806603$. Fourier interpolation of the wavefunction to 512 x samples before evaluating the detector gives $B=0.2811991$ and $C=2.0580924$. The residual certificate is independent of this convergence check.

## An adversarial device reproduces all 16 probabilities

Suppose the settings are independent of a preselected branch. On a fraction $r$ of trials allow a message from the spin station to the motion station. The other trials are local. The bound becomes $2(1-r)+4r$, so the required fraction is at least $(C-2)/2$. For this two-by-two binary nonsignaling table the bound is attainable by the [Bierhorst decomposition](https://arxiv.org/abs/1511.04127).

For each of eight losing output events assign its probability to the unique deterministic strategy losing only that input pair with those outputs. The remaining nonsignaling table has support on wins only. The four marginal constraints force equal probabilities for the two winning outcomes at each pair. A shared fair sign $a$ plus one message bit $i$ implements it by having the motion station output $a(-1)^{ij}$. [leak.py](leak.py) reconstructs all cells for the normalized computed endpoint with maximum absolute discrepancy below $6\times10^{-17}$. It uses a message on **2.9046% of trials**. The nominal state enclosure puts the exact model's corresponding fraction between 2.853% and 2.957%.

This fraction measures the weight of an unrestricted branch selected before the settings. It is not a bound on arbitrarily encoded channel capacity. A co-located device may share controls. Absent evidence of physical separation and timing, these calculations establish a difference between specified model classes only. They cannot select an ontology.

[Updated manuscript review](Release.md) · [Clock resource bound](Rate.md) · [Rendering and reproduction](Cinema.md)
