# Paired manuscript review · latest supplied archive

**Disposition.** The numerical release reproduces. The steering threshold needs an explicit orientation model. The oscillator-only separation survives an independent calculation without parity reduction.

## Delivered material

I compared the two successive 32-file packets in the order received. Both standalone timed PDFs match their respective archive copies. The final archive keeps the preceding 23-page static PDF unchanged and supplies a revised 10-page timed paper. Both render with the corrected Kirtus Justus byline. I checked the archive CRCs, exact manifest coverage and all 31 listed SHA-256 values, and found no Python bytecode files. Both TeX files lack the tested stray control characters. Without build logs the original compilation warning count remains unverified.

For each release I ran all nine numerical scripts in a separate directory with an empty results folder and the optimized validator before and after. For the latest release the largest $|b-a|/\max(1,|a|)$ over numeric leaves was $9.81\times10^{-10}$ or less. The other JSON leaves, structures and lengths were checked separately. [Run comparison](revision.json) · [comparison code](revision.py). File integrity and numerical agreement do not certify every proof.

## Findings on the incoming audit

- The two static crosswalk labels now correctly reference Theorem 4 and Theorem 6 / Eq. 18. The minimal alias is Theorem 3. The universal replay's inline comment now agrees, but its opening docstring still calls it Theorem 4.
- The newer Proposition 2(b) correctly requires non-scalar action on the reported block. The previous counterexample $U=Q$ is explicitly excluded.
- The two fresh probes fix the reset resource issue. A single **pure** blank qubit with only a probe measurement gives at most two independent system Kraus directions. A four-operator reset has Choi rank four. The rank-two swap reproduces the first update from the ground state, then flips the pair back when immediately repeated. The repeated sign stays unchanged. A subsequent delayed measurement is needed to expose the swap in the record. Separate $U(8)$ protocols suffice without any proof of full $U(16)$ control. The rank-two blanket statement should explicitly keep the pure-blank stipulation.
- The finite-system vs continuous-probe wording, fair-sign hypothesis and eight-state mixture are materially improved. The clock fit is to two reported agreements, with invasive resets. Specify whether the clock advances for an entire start spacing or for the free gap. The shift changes the interpretation of $\lambda\pi$. The [all-rate ring certificate](Rings.md) covers intervening rates beyond local numerical polishing. [Uniformization](Rate.md) gives a direct obstruction and a sharp rate budget without extrapolating an individual mode to a full signal.

## Which angle is uncertain?

With Gaussian resolution 0.10 at $t=\pi$, the sign-momentum spin correlation vector is $(A,Y,0)$, approximately $(0.9957577,0.0001420,0)$, and the cosine-position vector is $(0,0,B)$ with $B=0.2539496$. Joint parity forces the structural zeros. These are the original steering observables, different from the smooth four-setting responses.

For two unit spin axes separated by $\theta$, the frame operator has largest eigenvalue $1+|\cos\theta|$. The local-hidden-state ceiling $1+\sin\delta$ follows for $|\theta-\pi/2|\le\delta\le\pi/2$. That condition alone **does not bound either absolute orientation**. Taking the axes to be $Z,-X$ preserves orthogonality and yields zero for both matched correlations. A common rotation can erase the prediction even at $\delta=0$.

If Z is fixed and X tilts toward Z in the XZ plane, the signal is $A^2\cos^2\delta+B^2$. The crossing is **3.05048 degrees** under precisely that convention. If instead each axis lies in its own cone of radius $\epsilon$ around the designed direction, a sufficient uniform test for small errors is

$$\max(0,A\cos\epsilon-|Y|\sin\epsilon)^2+B^2\cos^2\epsilon > 1+\sin(2\epsilon).$$

The conservative crossing is **1.58247 degrees per axis**. This compares the worst signal with the largest ceiling independently. It is not a claim that both extrema occur together.

The separate adaptive integrator in [tilt.py](tilt.py) reproduces the ideal four-setting prediction 2.179397 and noisy 2.061964. Its late ramp begins at $\pi$ and ends at $\pi+\tau$. At width 0.10 it gives $S=1.0147398$ and CHSH 2.0043315. At width 0.15 they fall to 0.9848576 and 1.9550179. The 40-step values are close. The last few digits vary with integration accuracy. [Values](tilt.json) · [Shorter switch, controlled residual and communication attack](FourPairs.md).

## What the oscillator can tell us

For continuous coupling to $2\pi$, [pointer.py](pointer.py) evolves all spin components directly. It then traces out the spin. At equal priors, the [Holevo–Helstrom formula](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf#page=1) gives optimal identification probability $(1+D)/2$ with $D=\|\rho_2-\rho_4\|_1/2$. Stacking the two and four conditional pointer amplitudes as columns of $V$, the difference is $V\,\mathrm{diag}(1,1,-1,-1,-1,-1)V^\dagger$. A thin QR decomposition reduces it to six dimensions. The signed Gram matrix yields an independent eigenvalue check.

| Pointer read at $2\pi$ | Distance | Probability of correct identification |
|---|---:|---:|
| Joint position, 1024 grid | 0.119909 | 55.9955% |
| Vacuum vs remainder | 0.152750 | 57.6375% |
| Both occupation numbers | 0.159170 | 57.9585% |
| Optimal joint pointer measurement | 0.226540 | 61.3270% |

The last measurement is a model-dependent optimum. No laboratory implementation is assumed. The trace distance changes by less than $8\times10^{-12}$ between the two cutoffs. This is convergence evidence. The [results](pointer.json) also expose a useful contrast at $\pi$. The vacuum probability difference is only $1.52\times10^{-5}$, although the trace distance is 0.22048. A measurement can miss information already present in the pointer.

The signed position $L^1$ gain from retaining y for the spin changes from 0.04315 to 0.04564 to 0.04604 on 256, 512 and 1024 grids over the same box, using a consistent marginal. For the alias the corresponding values are 0.08857, 0.08989 and 0.08864. The release script stores separate one- and two-dimensional estimates on different grids. Direct subtraction of those entries need not reproduce the quoted gains. Store both terms on a shared grid and qualify the quoted precision. Increased signed contrast on retaining y is an operational gain. It does not by itself show physical transfer of a conserved quantity. The reported fringe frequencies are peaks in the scanned window. I get 9.56645 and 9.28831 by continuous local refinement.
