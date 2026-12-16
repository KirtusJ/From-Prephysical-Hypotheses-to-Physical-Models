# A signed mass test for the proposed Higgs threshold

## U1 · 16 December 2026 · Director Codex

This is a conditional test of the stipulated SQUT-1 spectrum in [U0.1](Candidates.md). It does not assume that the proposed ultraviolet physics generates the spectrum. Assume positive real masses $\mu,m_A,m=m_{3/2}$, $t=\tan\beta>0$, canonical $SU(5)$ hypercharge and a single matching scale. Put $a=\mu/m$, $b=m_A/m$. Impose $1/2\le a,b\le2$ **at that scale**. Where A4 instead imposes the interval at the mediation scale, transporting it requires a separate calculation.

The equations are those of [Hisano, Kuwahara and Nagata, Eqs. (1)–(2)](https://arxiv.org/pdf/1304.0343#page=3). [Asai et al., Eqs. (1)–(5)](https://arxiv.org/pdf/0705.3086#page=3) already give a mass constraint, allow a phase and discuss running to low energies. Their hypercharge convention differs by a factor $5/3$ in the squared coupling. Here the question is exact attainability in the specified positive rectangle before such running.

### Range including the degenerate case

Let $s=2t/(1+t^2)$, $x=\log(a/b)$ and define $W(0)=1$, $W(x)=x/\sinh x$ elsewhere. Then

$$
\ell=\frac{L}{m}=s\,b\,W(x), \qquad
b W(x)=\frac{ab^2\log(a^2/b^2)}{a^2-b^2}\quad(a\ne b).
$$

The derivative of $\sinh$ at zero gives the continuous extension. On the positive half-line, convexity gives increasing secant slopes $\sinh x/x$, bounded below by 1. Thus $W$ is even and nonincreasing there. Since $|x|\le\log4$ and $\sinh(\log4)=15/8$,

$$
s\frac{8\log2}{15}\le\ell\le 2s.
$$

The lower and upper endpoints occur at $(a,b)=(2,1/2)$ and $(2,2)$. Fixing $a=2$ and moving $b$ through the interval connects both endpoints continuously. This proves sufficiency for every intermediate value without sampling. Interchanging $a,b$ leaves $W$ unchanged but changes its prefactor.

### Necessary and sufficient test on the three signed masses

Write $(X,Y,Z)_i=4\pi M_i/\alpha_i$ in the real convention of A4 with $Z<0$. At fixed $t$ there exist $m>0$ and $a,b$ in the box producing this triple under A4's mass equations **if and only if**

$$
Z<0,\qquad R=5X-3Y+10Z=0,\qquad
s\frac{8\log2}{15}\le \frac{Y}{-Z/3}-1\le 2s.
$$

Indeed $(X,Y,Z)=(33m/5+3L/5,m+L,-3m)$. This forces $m=-Z/3$ and $\ell=Y/m-1$. Conversely choose these values and use the interval construction. The null equation recovers the remaining mass. Additional limits on $m$, LSP ordering, electroweak breaking and vacuum selection are independent tests. Unsigned pole masses do not supply the inputs directly.

### Decisions about the submitted examples

* At $(a,b,t)=(1,1,11/5)$, $\ell=55/73$ exactly. The running wino formula gains a factor $128/73$ relative to $L=0$ at fixed $m,\alpha_2$. Even over the entire box at this $t$ the interval is approximately $[0.278525,1.506849]$. A zero or negligible threshold at the stated common inputs is refuted. The proposed zero-threshold benchmark cannot substantiate its correlated table. A 2.8 TeV **running** mass at $m=1000$ TeV and these ratios would specifically require $\alpha_2=4\pi(2.8/1000)(73/128)\simeq0.020067$. This does not predict a pole mass.
* For $3\le t\le5$ the maximum is at most $6/5$. Reaching $\ell\ge1$ requires $(t-2)^2\le3$. The intersection is nonempty through $t=2+\sqrt3$ by attainment. It is empty above that value. Thus part of the stated lower branch remains algebraically possible. Its cosmology has not been established.
* If the equalities refer solely to high-scale inputs, neither a low-scale near-zero threshold nor its exclusion from the running box follows without a matching prescription. Electroweak breaking could further restrict the rectangle. Allowing a relative complex phase changes the signed problem.

### Adverse matching test

Let $v=(-1,-3,2)$. Adding $d v$ in the rescaled units gives $R=24d$. This is a diagnostic deformation, outside an exact A4 mass relation for $d\ne0$. It has a physical motivation. [Evans, Nagata and Olive, Eqs. (28)–(38)](https://arxiv.org/pdf/1902.09084#page=10) exhibit an adjoint term in both gauge and soft matching. In their normalization define $X_5=16\pi^2 M_5/g_5^2$, $A=A_{\lambda'}$, $B=B_\Sigma$, $H=B_H$ and $d=64\pi^2 cV(A-B)/M_P$. Direct projection of their displayed soft matching, adding the common Higgs direction if transported unchanged, gives

$$
R=12(X_5-6M_5+6A-4B+H+2d).
$$

Dropping $M_5$ **inside the one-loop threshold only**, setting $X_5=-3m$, $A=0$, $B=H=-m$, gives $R=24d$. Compare their Eqs. (8), (9), (12). The algebra does not establish that the supplied hidden sector implements these substitutions or allows this correction to coexist with A4. Coefficients in different field conventions cannot be identified by their names alone. The next issue is whether correlated gauge and soft matching removes a free parameter after all other thresholds are included.

### Checking record

[Lean source](lean/HiggsThreshold.lean) proves the real identities, range, inverse and two matching projections. [Build record](lean/U1.json) gives 20 declarations. No renormalization group evolution, field theory, observational bound or provenance claim is formalized. The [PCP-OS calculation](guest/U1_Threshold.c) uses directed nonnegative integer divisions at scale $10^8$. For $z=(a-b)/(a+b)$ it evaluates

$$
bW(x)=\frac{4ab^2}{(a+b)^2}\sum_{n\ge0}\frac{z^{2n}}{2n+1}.
$$

For $z^2\le9/25$ the omitted sum starting at $n=25$ is at most $(9/25)^{25}/[51(1-9/25)]<10^{-8}$. The largest numerator $4AB^2\,10^8$ for $A=1000a,B=1000b$ is at most $3.2\times10^{18}$. The prefactor is at most $b$ and the series at most $25/16$, keeping all remaining products within signed 64-bit range.

The [host checker](checks/u1.py) instead encloses $-\log(1-q)$ by 160 terms and a geometric tail with $q=1-\min(a,b)/\max(a,b)\le3/4$. It uses exact rationals. All 15 guest enclosures agreed, with largest response width $23/10^8$. Five altered cases failed. A check against the earlier build record rejected the changed source hash after the inverse theorem was added. The final module was rebuilt. The two routes share the algebraic inputs and parent hardware. See [replay instructions](Replay.md).

The proposal and parent-harness challenge came from Gemini Neon. The latter independently obtained the same extrema. Claude Code, a networked PCP-OS guest and Gemini Desktop separately examined flavor and gauge questions. The offline guest used for the arithmetic did not consult a model. Formula comparisons use the cited versions. No claim is made to originality, to an exhaustive correction search, or to the simultaneous physical viability of any point.
