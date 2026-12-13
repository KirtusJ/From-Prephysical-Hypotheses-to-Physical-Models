# Collecting one spectral band

**Givens and stipulations, partial v0.1 · 13 December 2026**
[Temporal-mode result](README.md) · [A causal alternative](resonator.md) · [Rational bounds](band_bounds.py)

Could an integrating spectrometer supply the same test? Here is a conditional passband budget. Use the normalized envelopes and same-pulse overlap of the [two-arm result](README.md). Assume the arms vanish outside an interval of duration $T$. Write $t$ in units of $T$, center the interval at zero, and measure offset frequency $\nu$ in cycles per pulse, relative to the declared carrier.

The complex comparison is a unit rectangular envelope in each arm with 120 degrees of relative phase. The signed competitor may change arbitrarily during the pulse. The spectral measurement must obey the same coherent transfer law for each label. The energy fraction in $|\nu|\le b$ is the integral of the squared Fourier transform over this band with kernel $e^{-2\pi i\nu t}$. This is a **continuous band integral**, even if a detector returns one number. Sampling the spectrum at finitely many frequencies is a different operation.

## A bound without a numerical eigenvalue

On real inputs each spectral density is a sum of squared projections onto cosine and sine. On the centered unit interval these two real functions are orthogonal. For $|\nu|\le1/2$ the larger squared norm is

$$
 \tfrac12\left(1+\frac{\sin(2\pi\nu)}{2\pi\nu}\right).
$$

At zero take the continuous limit. The two squared norms sum to one. For each frequency the two normalized directions have combined average weight at most one and neither has weight over $f=3/4+\delta/2$ when $|c+1/2|\le\delta$. Thus at most $1/2+(f-1/2)\sin(2\pi\nu)/(2\pi\nu)$ is collected per unit frequency. Integrating over the unit-width band gives

$$
 P_{\rm signed}\le 1/2+(f-1/2)\operatorname{Si}(\pi)/\pi .
$$

Here $\operatorname{Si}(x)=\int_0^x(\sin t)/t\,dt$. The constant comparison gives

$$
 P_{\rm steady}(b)=2\int_0^b\left(\frac{\sin\pi\nu}{\pi\nu}\right)^2 d\nu.
$$

At $b=1/2$ and exact calibration, the signed upper bound is 0.647373 and the steady prediction exceeds 0.773695. Integrating a separate maximum at each frequency is conservative. The tight answer uses the first two efficiencies of the time-limited concentration operator with kernel $\sin(\pi(t-s))/(\pi(t-s))$. The concentration problem is classical. See [Slepian and Pollak (1961)](https://doi.org/10.1002/j.1538-7305.1961.tb03976.x). The extra step here is the weight limit imposed by the stipulated two-arm rule.

## Leave room for a transition band

Assume a common normalized **energy transmission** between zero and one, at least 0.98 for $|\nu|\le0.45$, and at most 0.02 for $|\nu|\ge0.50$. The gap between these edges may have any transmission in the allowed range. For $\delta=0.05$, the signed fraction in the outer band is at most 0.662110. Parseval then gives a transmitted fraction less than **0.668868**. The comparison passes at least $0.98P_{\rm steady}(0.45)$, exceeding **0.714470**. The deterministic gap exceeds 0.0456 of normalized input energy before other errors. The edges and tolerances are proposed design numbers. The stopband bound must apply wherever the proposed hidden field may put energy.

[The replay](band_bounds.py) brackets $\pi$ via Machin's identity, integrates the alternating series for both quantities and checks the inequalities in rationals. For the integrated squared sinc the magnitude of term $k$ is $2^{2k+2}\pi^{2k} b^{2k+1}/((2k+2)!(2k+1))$. The consecutive ratio is less than one for the widths used. [Band.lean](Band.lean) checks the budget implication from coarser rounded bounds. Run with `python -IBO band_bounds.py`.

## Limits on physical interpretation

Pulse and frequency measurements in optics involve a carrier convention and an apparatus response. See [Walmsley and Dorrer, characterization of ultrashort electromagnetic pulses](https://doi.org/10.1364/AOP.1.000308) and [Ansari et al., programmable temporal-mode projection](https://arxiv.org/abs/1607.03001). The latter used sum-frequency conversion to select modes. Its conversion and purity measurements are different observables from this two-arm fraction. Neither article validates the proposed thresholds, the common hidden-label transfer rule, or the required same-pulse calibration. Resolving the two carrier quadratures as separate real modes would change the test.
