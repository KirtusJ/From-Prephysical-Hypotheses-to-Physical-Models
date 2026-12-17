# Changed assumptions in the three-exposure test

**S8 · 17 December 2026 UTC.** This is a response to two external reviews of [the frozen S7 paper](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/1cfa454d1d50b12e945f5bee5f0a34fe51e3822a/Director_G/quantum_unification_2/synthesis/manuscript/Multiplets.pdf). The references to numbered results here are to that copy. The new weights are defined and justified separately in [Linear contrasts](Linear.md). The counterexamples concern extensions of Theorem 1.1. Neither review furnished a counterexample with all its hypotheses.

## Relative calibration

Let $X$ be either of the traceless generators in Table 1. Multiply each block mean by a common $c$, preserving the differences within each block. This is $J_cX$ in Section 7.3. Keep the same waveform and the same external calibration bounds. The setting $c=1$ gives M0. Changing $c$ moves some of the neutral components to nonzero charge or shifts the nonzero charges by different amounts.

Use ordered inputs $(m,A,\tau,d)$ and put $p_-=(1.005,.99,.505,.205)$, $p_+=(.995,1.01,.495,.195)$. For list I take $(p_-,p_+,p_+)$ in exposures $(1,2,0)$ with $d$ in exposure 0 changed to .205. Use the relative errors $(-,+,+)$ times .02. For a single complete Dirac five exchange $p_+,p_-$, set the last $d$ to .195 and reverse the error signs. The fixed-mass example sets all three masses to 1. The table gives $\Delta/G$ with absolute rounding tolerance $10^{-6}$. The script returns enclosing intervals. Each statistic uses its own coefficients at the same inputs.

| Roster, change | M0 comoving | M0 physical | Upward comoving | Upward physical |
|---|---:|---:|---:|---:|
| I, exact | .023622 | .010071 | .095057 | .075490 |
| I, $c=.99$ | .008395 | −.005167 | .079823 | .060246 |
| Five, $c=1.05$ | .002865 | .003851 | .010059 | .010432 |
| Five, $c=1.10$, fixed mass | .008524 | .009542 | .015824 | .016220 |

The third and fourth rows give false rejections by either uncorrected decision rule when applied outside its domain. The stronger test resolves the second example. It does not authorize using nominal generators in place of calibrated directions. No row locates a first failing $c$ or proves overlap of the full observation sets.

## Uniform initial occupation

As proposed by the first review, give particles and antiparticles the same occupation $n$ per spin, with no pair coherence on each incoming mode feeding a measured pair. The initial one-particle density in the energy splitting is $nP_++(1-n)P_-$. Unitarity gives $n+(1-2n)f$ for the final occupation. The reading includes incoming particles that remain in the output. The profile can have a smooth plateau on all the required preimages for any fixed finite roster. Outside the plateau it can have compact support. No infinitely energetic uniform distribution on all momenta is needed.

For $0\le n\le 1/2$ constant across weights and settings, the original null remains sound, since $Y_j$ becomes $Nn+(1-2n)Y_j$ for a roster with $N$ symmetrized weights and $a+b\ge1$. For list I the adverse corners remain the same, and the exact minimum is
$$
 D(n)=(1-2n)D(0)+90n\,[.98-(51/49)\,1.02\,(a+b)].
$$
Thus the first zero of this affine function is a sharp threshold for the guarantee of this statistic under the stated change. These are Arb enclosures.

| Coefficients | Comoving threshold | Physical threshold |
|---|---:|---:|
| M0 | [.0009458485,.0009458534] | [.0003831567,.0003831613] |
| Upward | [.0037934297,.0037934346] | [.0028636158,.0028636205] |

For example, at $n=.0005$ M0 gives about .011135 and −.003071, and at $n=.001$ about −.001352 and −.016214. This test does not address arbitrary initial states or subtraction of an estimated baseline.

## Calibration of the readings

The second review raises $e$ from .02 to .021. Two interpretations need different calculations. First, keep the old multiplier $51/49$ even though the readings can err more. A singlet at its adverse corners already violates the M0 rule by more than $2.6\times10^{-6}$ per weight in either convention. Second, change the multiplier to $1021/979$. This restores the null guarantee. The table shows what happens to the incomplete alternative.

| Worst excess divided by $G$, $e=.021$ | Comoving | Physical |
|---|---:|---:|
| M0 coefficients with $51/49$ | .006451 | −.007100 |
| M0 coefficients with $1021/979$ | −.010730 | −.024297 |
| Upward coefficients with $1021/979$ | .060918 | .041317 |

Errors here are deterministic errors of means. For random observations, simultaneous intervals $[D_j,E_j]$ for these same readings give a rejection rule $D_1>r(aE_2+bE_0)$. Under the null, a rejection implies failure of joint coverage. A bound on that probability requires a justified sampling and calibration model. The mean inequality alone supplies no sample size, significance level or power. Arbitrary gain drift remains unidentifiable.

A change of pulse **shape** is a different question. For example, for fixed signed charge $q$ change the longitudinal vector potential by $\delta A$ with unchanged asymptotes. Variation of the unitary gives an operator norm change at most $|q|\int|\delta A|\,d\eta$. Transition probabilities then change by at most twice this. Thus a fixed finite roster with a strictly positive margin retains it for sufficiently small integrable changes. This estimate degenerates at unbounded charge. It gives no uniform theorem for all complete rosters.

## Text and verification status

I compared the reported typesetting faults against the source, the PDF text layer and enlarged renderings of S7. On p. 7 the two signs in the antiparticle sentence are $-z$ and $-h$. The reversal identity has a single $f$. On p. 15 the last two entries are $-b,-a$ and the singlet coefficient is $-2$. The letter on p. 16 is a fraktur capital S. The missing Greek symbols reported on pp. 2, 7, 9–11 and 19 are visible in the PDF. Extracting adjacent math and text can lose spaces. The sans-serif I in particular is hard to distinguish from a short vertical stroke. Improve the label and surrounding prose in the successor.

The numerical substitutions in the second review contain rounding discrepancies. Exact propagation of the **rounded inequalities** in Lemma 4.2 gives the lower endpoints $1031523/43750000$ and $242824859/24500000000$. These are about .02357767 and .00991122. Table 3 uses tighter values. The distinction explains why several nearby margins occur. The theoretical and numerical evidence for Theorem 1.1 remains conditional on the computer-assisted parts. Agreement of several implementations cannot exclude a common derivation error.

The first review supplied an archive, SHA-256 `2972f7e15417a4f3a066aeb39119e870bdae49e5ee07a4cd30455abd315661e4`. After source inspection, the two original interval calculations, the direction stress test and the population test reproduced their four logs. The original interval calculations reuse our source. The supplied four-component integration over 45 cases gave a maximum discrepancy $1.52\times10^{-14}$ or less in the current environment versus $1.47\times10^{-14}$ reported. Lowering the requested integration tolerances gave less than $2.61\times10^{-15}$. Versions differ. This leaves the cause of the last-digit difference unidentified. These are convergence checks, not analytic error bounds.

The new [premises.py](simulation/premises.py) reconstructs the charges with the character routines and encloses these examples with Arb using the direct hyperbolic difference, the five-node Boole panel rule and a sixth-derivative error bound. It shares the field formula with the audit. It does not use the integer interval engine to compute these numbers. Run from this directory with python-flint 0.9.0.

```sh
python -IBO simulation/premises.py
```
