# Adversarial review of the paired manuscripts

**Disposition.** The delivered numerical packet reproduces closely. Amend the higher-rank assertion, the clock hypotheses and the scope of the validation claims before circulation. This review tests the new claims and selected failure modes. It does not certify every proof.

## What ran

Both standalone PDFs match their archive copies byte for byte. There are 23 and 8 pages. All 30 listed digests and the ZIP CRC check pass. These establish internal consistency only. Both TeX files contain no control bytes below 32 except LF. Both rendered manuscripts have the stated byline and list the seven assistance credits. The static text still uses “audit” for technical checks such as statistical power. The archive includes generated Python bytecode. Omit that file and refresh the manifest. No original build logs were included, so warning-free compilation remains unverified.

The submitted optimized validator passed, including its three mutation cases. I ran all eight scripts with Python 3.14, NumPy 2.5.5 and SciPy 1.18.1 under optimization in a separate tree with an empty results directory and reran the validator. It passed again. [Comparison](countercheck.json) uses the maximum of $|b-a|/\max(1,|a|)$ over finite JSON numbers and exact checks of other leaves. All eight maxima are below $10^{-9}$. The largest absolute discrepancy in 28 trial arrays is below $1.1\times10^{-11}$. Run [countercheck.py](countercheck.py) with the two results directories as arguments to reproduce this comparison. Without those arguments it runs the independent controls alone. These are comparisons across platforms, with no claim of bitwise identity.

The validator reads saved results, independently reconstructs some invariants and checks selected thresholds. It does not run all simulations or check every theorem. Replace the final assurance in both acknowledgments with “The accompanying suite reproduces selected numerical examples and tests specified invariants.” Manuscript hashes are recorded in the local review package.

## Corrections

1. **Timed Proposition 2(b).** Being non-scalar on the whole space does not imply motion in a sign block. Take $Q=\operatorname{diag}(1,1,-1,-1)$ and $U=Q$. This commuting port unitary lies in the algebra, yet $UP_s=sP_s$ gives the ordinary projection channel. Require that the restriction of $U_s$ to the reported block is non-scalar. Then some superposition of distinct eigenphases changes as a ray. The concrete internal rotation survives.
2. **Probe resources.** Spell out the two fresh qubits for the reset. Its four independent Kraus operators give a rank-four outcome-forgotten channel. A single pure qubit environment with no other discarded system gives at most two Kraus operators after tracing. The [sequential construction](../Port_only.md) uses sign copy, then a pair-index swap with a second blank. Full control of each system-plus-qubit stage is the relevant reachability input. The speed bound assumes initial pair A and duration through $\pi/2$.
3. **Clock scope.** See [the all-rate proof and counterexample](Rings.md). Calling a fit approximate requires stating its tolerance. Neither a two-point fit nor a spectral restriction on individual modes establishes a universal device-size bound. For the untuned seven delays, index the support explicitly. Cubing the polynomial supported on ticks 1–3 gives ticks 3–9. Removing two powers of the delay variable gives ticks 1–7 and changes the residual at finite pulse width.
4. **Cancellations.** The parity-protected free-gap result is for the four-state frequency structure. For retuning, require nonnegative coefficients and check for aliases at each spacing. For instance $\Delta=\sqrt{2}\pi$ makes $\exp(i\sqrt2\Delta)=1$. No distribution can cancel that component. The small-duration examples are unaffected.

## Constructive control for the first two separations

Choose start spacing $\Delta$ and let a classical device run for the full elapsed time between requested starts. Give each sign a chain of three exponential stages followed by an absorbing state of opposite sign. On each requested read report the current sign and reset to three stages remaining with probability $q$, two otherwise. Prepare the initial signs fairly. The real rate is $\lambda=x/\Delta$, common to all six transient states. The agreement for two requested reads $n$ ticks apart is

$$S_n=e^{-nx}(1+nx+q(nx)^2/2).$$

For the reported decimal targets $p=0.3674420931$ and $r=0.0698676714$ set $q=2(pe^x-1-x)/x^2$. The remaining equation is $4pe^{-x}-(3+2x)e^{-2x}=r$. The residual is above 0.001 at 2.3 and below −0.0007 at 2.4. On this bracket $0<q<1$, directly by bounding numerator and denominator. Continuity gives an exact fit to those two decimals. Direct exponentiation of the eight-state generator at $x=2.3643466625$, $q=0.1946882546\ldots$ gives $S_3\simeq0.01079342$. The model fits the two specified pairwise probabilities by construction and misses the revival. It makes no claim to reproduce all protocols or be minimal. When an intermediate read is performed the reset changes later statistics.
