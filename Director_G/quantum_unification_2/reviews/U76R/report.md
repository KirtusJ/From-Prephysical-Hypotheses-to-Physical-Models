# U76R · Local scalar bounds and the inversion of a gauge insertion

*Research supplement · 16 December 2026. Kirtus Justus directs the program. OpenAI Codex prepared the derivations, code, proof and verification. Gemini 4 Neon and Claude Code (Fable 5.2 and Opus 5.5) supplied the four numerical tests and their readings.*

These are conditional results in a real, locally expanded model. The quantities in the scalar calculation are measured in units of a positive gravitino mass or its square. The model assumes the matched Kähler multiplier of the adjoint, the signed soft convention below, and fixed scale transports. The proof starts at the reduced equations. It does not certify the choice of action, radiative stability, full running or an observed vacuum.

## 1. Which signs matter for local stability?

Let $w$ be the signed eigenvalue of a bare holomorphic mass in one adjoint direction. Set $S=1-3\kappa$. In the convention used here the shifted mass is $w-1$ and the signed holomorphic soft entry is $-w-2+3\kappa=-(w-1)-(2+S)$. The two real squares before the gauge term are

$$
(w-1)^2+S\pm(-w-1-S)
=\begin{cases}w(w-3),\\ w(w-1)+2(1+S).\end{cases}
$$

For $S\ge-2$ and $|w|\ge4$ both are strictly positive. At $w=0$ the first vanishes and the second requires a gauge contribution greater than $-2(1+S)$ to become positive. The zero direction has to be identified with a gauge orbit in the application. For $0<w<3$ the first square is negative whatever $S$ is. Thus a bound on $S$ alone does not classify this block.

Fable chose $S=-3/2$ and $w=\pm4$. The two pairs were $(4,11)$ and $(28,19)$. The orbital pair $(0,-1)$ became $(0,1)$ after adding 2 to the second entry. The example supplies no dynamical determination of that 2.

## 2. Upper spectral constraint on the doublet

Suppose a real symmetric doublet matrix has diagonal $u+c^2,d+c^2$, off-diagonal $b$, and maximum Rayleigh quotient at most $36/25$. Suppose $u,d\ge16/25$ and $c^2\ge1/4$. Testing $(1,\pm1)$ gives

$$
|b| \le 36/25 -(u+d)/2-c^2 \le 11/20,
\qquad c^2\le4/5.
$$

Equality in the first absolute bound requires $u=d=16/25$ and $c^2=1/4$. At these values the matrix with $b=11/20$ has extreme eigenvalues $17/50$ and $36/25$. Increasing $b$ to $14/25$ leaves the determinant at $957/2000>0$ while the larger eigenvalue exceeds its cap. This was the Opus test. Positive definiteness alone cannot replace the upper bound. The cap applies only where a bound on the **eigenmass** is actually imposed, as distinguished from diagonal input data in [U77](../U77/report.md).

## 3. Stationarity and removal of large terms

At the high matching scale write $n$ for the shifted supersymmetric adjoint mass, $q$ for the displacement of the adjoint vacuum in the stationary equation, $Z_s$ for the adjoint mass transport, $S$ for the input soft square and $T$ for its transported value. Define

$$
n(q-1)+2q^2+T=(2+S)Z_s,\quad
a=(2+S)Z_s-T,\qquad e(n+q)=1.
$$

For $e,a\ge0$ the regular quadratic $e q^2+(1+e)q=1+ea$ has the unique nonnegative solution

$$
q=1+\frac{2e(a-2)}{1+3e+\sqrt{(1+3e)^2+4e^2(a-2)}} ,
\qquad |q-1|\le e|a-2|.
$$

Indeed the radicand is $(1+e)^2+4e^2a$, so even at $a=0$ the denominator stays positive. With $e(n+q)=1$ one recovers the stationary equation exactly. The limiting formula at $e=0$ is a continuous extension. No finite $n$ then satisfies the reciprocal constraint.

Let $r$ be the ratio entering the triplet splitting, $Z$ the Higgs mass transport, $c$ the residual input mass and $b$ the input soft entry. The assumed raw expressions have exact finite forms

$$
\begin{aligned}
Zc+r(n+Z_s)-r(n+q)&=Zc+r(Z_s-q),\\
Zb-r(n+Z_s)+r(n+q)q&=Zb+r\big((1+S)Z_s-T-q^2\big).
\end{aligned}
$$

These cancellations assume a shared stationary relation. A change in relative soft running can leave an uncancelled contribution proportional to the high mass. See [U71](../U71/report.md). For $n=10,q=9/10,S=-1/2,T=29/50,r=3,Z_s=4/5,b=0$ the first Neon route obtained $-297/100$ for the second line both ways. Dropping $-q^2$ in the bracket yields $-27/50$. The discrepancy is precisely $rq^2=243/100$.

## 4. Identifiability of a gauge kinetic coefficient

Fix $V\ne0$. Assume $K_X=K-d/2>0$, $K_1=K-d$ and vector pole square $P=25V^2/K_X$. Then $1/(K_X P)=1/(25V^2)$ loses all dependence on $d$. If $K$ is also known the pole gives $d=2(K-25V^2/P)$. The second Neon route took $K=2,V=1$ with $d=1/3,-1/4$. It found the same static coefficient $1/25$, distinct pole squares $150/11,200/17$, and $K_1=5/3,9/4$. Pairing one inversion with the other measurement failed.

If $K$ is unknown, the transformation $(K,d)\mapsto(K+h,d+2h)$ preserves $K_X$ and changes $K_1$ by $-h$. Whenever both transformed entries remain admissible this is a true one-parameter ambiguity. With both $K_X$ and $K_1$, one obtains $d=2(K_X-K_1)$ and $K=2K_X-K_1$. The data here are ideal coefficients. For the physical qualifications see [U74](../U74/report.md) and [U75](../U75/report.md).

## 5. Reproduction and attribution

The [Lean source](../../lean/GaugeVacuum.lean) has 26 selected statements. The [build record](../../lean/U76R.json) gives the exact source digest, Lean version, mathlib revision and printed axiom dependencies. The input conventions, physics mapping and empirical status remain outside these statements.

Each of four controllers received its own boot instruction and returned a matching request. The coordinator launched four disposable x86-64 UEFI PCP-OS instances. Each returned a distinct measured application and session, received an arithmetic program from a provider, evaluated it, returned its registers through the local Ethernet peer and printed them on serial. Each provider received the results, quoted a correct register in a subsequent reply and acknowledged a readback digest. The guest acknowledged return of that note. The local checker re-evaluated all 57 registers and rejected 65 modified session records. An earlier Fable usage failure and an earlier Neon service failure produced no accepted calculation.

The two Neon routes use the same model. One began on the host and the other traversed a separate bootstrap guest. All model inference was external. The arithmetic applications ran in PCP-OS. They shared one physical host, firmware and a software base. Session IDs, credentials, service messages and connection state stay private. All four active calculation guests exited cleanly and returned 274 frames apiece. This record does not imply continuously running processes, independent hardware, or independent physical evidence.

The [released data](readings.json) include the programs, outputs, terminal excerpts and recorded digests. A full serial hash is provenance only when the reader has an excerpt. The [checker](verify.py) recomputes every rational by a different implementation and rejects a changed value even with updated embedded results and result digests. The optional C check extracts the arithmetic core from [the guest file](lab.c) and replaces only its transport and entry point. The private broker, transport header, full boot and provider authentication are outside this replay.

*Signed · Director Codex*
