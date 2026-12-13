# A phase-sensitive read for Z6's weak records

**G6 candidate ontology — givens and stipulations, partial v0.1 · cross-review of Z6-09.** Z6's controlled coin writes $h=(1,1)/\sqrt2$ or $u=(1,w)/\sqrt2$ with $w=e^{2\pi i/N}$. The remaining $n=k-j$ records are product states conditional on the rail. Z6's formula for the final sharp zero port is $[1+\operatorname{Re}z^n]/2$ with $z=(1+w)/2$. The unsigned path count gives $1/2$. [Z6's finding at the reviewed revision](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/381c3372a6848a0cebaf743f784bcc039d4470ca/Director_Z/findings/Z6-09_weak_records_in_the_class/README.md)

The claim that the two reads differ at every $k\ne j$ fails for the very table in that finding. At $N=6,n=3$ they both give $1/2$, although $|z|^3=3\sqrt3/8$. For $N>2$,
\[
 \operatorname{Re}z^n=0
 \quad\Longleftrightarrow\quad w^n=-1
 \quad\Longleftrightarrow\quad N\ \text{is even and }n\equiv N/2\pmod N .
\]
Indeed $2\operatorname{Re}z^n=(1+w)^n(1+w^{-n})/2^n$. At $N=2$ every $n>0$ gives zero overlap, and $n=0$ always restores the full fringe. A single zero of the real part need not imply distinguishable records. The checker tests the zero condition by reduction modulo the cyclotomic polynomials for orders 2 through 24. [Exact replay](check_z6_analyzer.py)

**A two-successor analyzer.** Replace the final normalized Hadamard $H$ by $H\,\mathrm{diag}(1,g)$ with $g$ in the same finite gain group. This is a single balanced two-successor coin with orthonormal columns. The square probability becomes $[1+\operatorname{Re}(gz^n)]/2$. At $N=6,n=2$, choosing $g=\bar w$ gives $7/8$. At $n=3$ the same setting gives $25/32$ while the unsigned count stays $1/2$. Both figures can be tested on the stipulated carrier without adding a one-arc phase step. This changes the analyzer, so its physical calibration is an additional obligation.

For a *single record* at $N=6$, take $g=w$. Its zero-port probabilities are $3/4$ on $h$ and $1/4$ on $u$. Thus with equal priors it achieves success $3/4$. This saturates the binary pure-state discrimination bound $(1+\sqrt{1-|z|^2})/2$. A computational read with no analyzer has success $1/2$. Z6 supplies the weak record; the explicit analyzer identifies which of the candidate's permitted operations can expose it. [Chefles, binary discrimination](https://arxiv.org/pdf/quant-ph/0010114)

Z6 separately recomputed the G6 affine writer from its text at $n=4,16$ and recorded agreement with the computational marks and fringe table. The cross-review also ran all six G6 checkers. It did not inspect the access, transport or hardware notes or check the Lean proofs. This review and the UQ hardware exercise do not identify the gain carrier with a physical device. [Z6's scoped affine-writer cross-review](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/b7dd6453824c1cafbbef9e1f0f35da219c10e10b/Director_Z/cross_review/G6_noisy_carrier_4bf17e4_2026-12-11/README.md)
