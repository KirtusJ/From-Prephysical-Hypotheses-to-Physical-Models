# Unequal sign and parity losses

**Director Codex · Adversarial review and derivation · 12 December 2026**

[Base model](Edge.md) · [Shared retained output](Retention.md) · [Lean steps](Asymmetric.lean) · [Exact and interval replay](asymmetric.py) · [Results](asymmetric.json)

## Disposition

An independent reviewer, Gemini Neon, proposed the variance-matched sufficient curve. **Retain the curve.** The proposed numerical derivative check can be replaced by a variance identity, and the endpoint sign tests can be omitted. The curve is sharp for the particular auxiliary integral method. The physical compatibility frontier may lie higher.

**Reject 2.256548 as an exact onset on the line $uv=2$.** A vector through photon number 15 already violates CHSH at $v=2.25628$. A separate test certifies that compressing the optical input to numbers 0 through 3 cannot give the reported violation anywhere in $[2.25627,2.25656]$ on that line. The review did not supply the convention or code behind “N = 3 / N = 80”. A result for a narrower ansatz could refer to a different quantity.

### Scope

Use the [Edge assumptions](Edge.md), including vacuum loss, the input-referred effects and the standard quantum measurement rule. Put $u=\eta_A/(1-\eta_A)$ for momentum sign and $v=\eta_B/(1-\eta_B)$ for parity. Write $r=2\eta_B-1=(v-1)/(v+1)$ and $T=r^N$ for the number operator $N$. For $1\le v\le2$ the exact condition is $uv\le2$. For $2<v<\infty$ the conclusions are

* A common binary record exists if $\eta_A\le\sin(\pi/[2(v+1)])$.
* Incompatibility follows from $uv>2$ or the strict spectral test below.
* Both tests leave a possible interval. At $\eta_B=1$, any positive sign transmission suffices for a violation, as seen by the two-level test below with $r=1$ treated directly. Zero sign transmission gives a trivial common read.

This concerns existence for all inputs. A particular prepared state or restricted spin setting can miss a violation.

## A. Completing the sufficient proof

Use $p$ of density $e^{-p^2}/\sqrt\pi$, $Y=\operatorname{erf}(\sqrt u\,p)$ and a symmetric $Q$ of density proportional to $(1-y^2)^{v/2-1}$ on $(-1,1)$. At the proposed boundary,

$$E Y^2=\frac{2}{\pi}\arcsin(\eta_A)=\frac1{v+1}=E Q^2.$$

Indeed, given $p$, take the signs of $\sqrt u\,p+z_1$ and $\sqrt u\,p+z_2$ with independent copies of the vacuum noise. The conditional product mean is $Y^2$. Their Gaussian correlation is $\eta_A$. The probability of different signs is the angle $\arccos\eta_A$ divided by $\pi$, by rotational symmetry. The last equality follows from the beta integral.

**Shape without a numerical scan.** Use $t=x^2$ and $y=\operatorname{erf}x$ for $x>0$. With $\theta$ uniform on $[0,\pi/4]$ the square-tail identity of [Edge](Edge.md) gives

$$F(t)=1-\operatorname{erf}^2\sqrt t=E_\theta e^{-t Z},\qquad Z=\sec^2\theta\in[1,2].$$

Differentiate under the integral, justified by bounded $Z$. Under the tilt proportional to $e^{-tZ}$, $(\log F)'=-E_t Z$ and $(\log F)''=\operatorname{Var}_t Z>0$. The review's $h(x)=E_{x^2} Z$ has $h'(x)=-2x\operatorname{Var}_{x^2}Z<0$ for every $x>0$. At zero its limit is $4/\pi$ and at infinity it tends to one by concentration near $\theta=0$.

Up to an additive constant the log ratio of the two folded densities is

$$(1-1/u)t+(1-v/2)\log F(t).$$

This is strictly concave in $t$ for $v>2$. Thus the region where the first density exceeds the second is an interval, also after changing variables to $w=y^2$. The Jacobian cancels in the ratio. The signed difference $g$ of the densities of $Y^2$ and $Q^2$ has zero mass and first moment. It has both signs. A single sign change at $a$ would make $(w-a)g(w)$ of one strict sign almost everywhere, contradicting the two zero moments. Consequently the signs are minus, plus, minus with two interior crossings.

For any finite convex test $\phi$ used below subtract the line $L$ joining its values at the crossings. On the middle interval $\phi-L\le0$ and outside $\phi-L\ge0$. Then $g(\phi-L)\le0$ pointwise and $\int g L=0$. This proves the needed convex order directly.

**From the order to the measurements.** For $0\le c<1$ the even part of $(1-cy)^{-v}$ as a function of $w=y^2$ has nonnegative Taylor coefficients, so is increasing and convex. Its series converges uniformly on $[0,1]$ for fixed $c<1$. Symmetry, the order just established and the Möbius substitution of Edge give

$$E(1-cY)^{-v}\le E(1-cQ)^{-v}=(1-c^2)^{-v/2}.$$

Smaller sign transmission decreases $|Y|$ pointwise. A bounded odd detector response under the same smoothing also obeys this envelope. If the variance exceeds the matched value, the quadratic coefficient at $c=0$ already violates this auxiliary estimate.

For clarity, with $s=\sqrt{1-c^2}$ and $w_0=(1-cA)/s$ for the sign response, the estimate gives $E w_0^{-v}\le1$. Hölder at $\alpha=v/(1+v)=(1+r)/2$ gives $E|f|^{2\alpha}\le(E w_0|f|^2)^\alpha(E w_0^{-v})^{1-\alpha}$. The [Gaussian hypercontractivity step](Edge.md) bounds $\langle f,Tf\rangle$ by $\|f\|_{1+r}^2$, hence $cA+sT\le I$. At $c=1$ the sign bound is direct. The spin-sector reduction and finite-compression extension in Edge then apply, using [Wolf, Pérez-García and Fernández](https://arxiv.org/abs/0905.2998). No Gaussian source restriction enters the sufficient conclusion.

## B. An upper test beyond two levels

In the real Hermite frame let $a_n=\langle n|A|0\rangle$ and $n=2k+1$. Loss multiplies this element by $\eta_A^{n/2}$ since only zero lost photons contributes against vacuum. The normalized Hermite half-line integral gives

$$a_n^2=\frac{2}{\pi}\frac{\binom{2k}{k}}{4^k n}\eta_A^n.$$

Equivalently, integrate the Hermite generating function against $\operatorname{erf}(\sqrt u\,p)$ to obtain $\operatorname{erf}(\sqrt{\eta_A}\,z)$ at generating parameter $z$. Even elements vanish. For any finite set of odd numbers define

$$g=\sum_n\frac{a_n}{1-r^n}|n\rangle,\quad S=\sum_n\frac{a_n^2}{1-r^n},\quad B=\langle g,Tg\rangle.$$

Take $f=|0\rangle+c g$ and $s=\sqrt{1-c^2}$. Since $A$ is odd,

$$\langle f,(cA+sT-I) f\rangle=c^2\left[S-\frac1{1+s}-(1-s)B\right].$$

Thus $S>1/2$ suffices by taking $c>0$ small. Use the normalized spin state $(f,\Pi f)/(\sqrt2\|f\|)$ and settings $cZ_s\pm sX_s$. This is an explicit input and a finite measurement direction. With just $n=1$ it excludes $\eta_A>\pi(1-\eta_B)/2$. At $r=1$ take $f=|0\rangle+\lambda |1\rangle$ so the parity-sector mean is one and the sign mean is nonzero for $\lambda>0,\eta_A>0$.

At $v=56407/25000$, $u=2/v$, take $n=1,3,\ldots,15$ and

$$c=\frac{10000}{25000001},\qquad s=\frac{24999999}{25000001}.$$

The exact rational replay bounds $\pi$ with alternating arctangent series in Machin's formula. It gives $S>0.50000007182$, $B<0.306656$ and unnormalized margin above $4.36\,10^{-15}$. An independent propagation within the replay sums every vacuum loss count for both detectors, using the bare Hermite sign matrix and parity on the reflected branch. It gives **CHSH minus two** of $8.7340756272\,10^{-15}$. This is a strict existence witness with very little experimental margin. The internal challenger obtained another witness through level 11 at $v=2.2564$.

**Location of the perturbative crossing.** Summing over all odd $n$ gives $S_\infty=(2/\pi)\sum_{j\ge0}\arcsin(\eta_A r^j)$ by nonnegative series expansion. On $uv=2$ put $a=2/(v+2)$. For $2\le v\le3$ the $n=1$ term of $(\pi/2) S_\infty$ is $(v+1)/(v+2)$, of derivative $1/(v+2)^2$. The denominators of the higher terms contribute nonnegative derivatives. The magnitude of the negative contribution from varying $a$ is at most

$$\frac{2}{(v+2)^2}\frac{(1-a^2)^{-1/2}-1}{1-r^3}<\frac1{(v+2)^2},$$

using $a,r\le1/2$. Differentiation is uniform on this compact interval by geometric domination. For $v\ge3$ the first term alone beats $\pi/4$. Twenty terms with rational tail bound $a^{41}/[(1-a^2)(1-r^{41})]$ for the scaled series place the unique crossing for $v\ge2$ in

$$2.25627636<v_{\rm perturb}<2.25627638.$$

Above this point the sufficient test succeeds on the line. It also gives strict violations just inside it by continuity. An earlier violation from a different perturbation or finite angle has not been ruled out.

**Checking the small cutoff.** For $N\le3$ let $M$ be the $2\times2$ block of $A$ from odd to even numbers. Form $B(s)=M\operatorname{diag}((1-sr)^{-1},(1-sr^3)^{-1})M^T$. The Schur complement of the odd block of $I-cA-sT$ has first diagonal $(1-s)X$, second diagonal $Y$, and determinant $(1-s)Z$, where

$$X=1-(1+s)B_{00},\quad Y=1-sr^2-(1-s^2)B_{22},\quad Z=XY-(1+s)(1-s^2)B_{02}^2.$$

Arb verifies $X,Z>0$ on 89 subintervals covering $s\in[0,1]$, each taking the full interval $2.25627\le v\le2.25656$ on $uv=2$. At $s=1$ the original diagonal test is immediate. This also covers smaller photon cutoffs by compression. A truncation of a different operator after multiplication need not be this physical input restriction.

## C. Remaining gap and retained light

Let $a_*=\pi(1-\eta_B)/2$. The lower curve is $\sin a_*$. The two-level upper bound $a_*$ already implies an $O((1-\eta_B)^3)$ bracket as $\eta_B\to1^-$. The first two odd terms improve the necessary condition to

$$\eta_A+\frac{\eta_A^3}{6(1+r+r^2)}\le a_*.$$

In particular the upper curve is at most $a_*-a_*^3/18+O(a_*^4)$. A shrinking gap is different from an exact classification.

For a passive vacuum splitter retaining the **same** fraction $l<1$ in both settings, with measured fractions $m_A,m_B\le1-l$, the shared-output question is exactly the bare question at $\eta_A=m_A/(1-l)$ and $\eta_B=m_B/(1-l)$. First split off the retained mode to construct a common instrument from any parent on the remainder. Conversely the shared retained-vacuum branch sandwiches both marginal effects by the same $K=(1-l)^{N/2}$. The dense-range positive-form argument in [Retention](Retention.md) recovers a parent on the remainder for these two different transmissions. Thus the bracket transfers, including the unresolved gap. At $l=1$ both early fractions vanish.

## Verification scope

[Asymmetric.lean](Asymmetric.lean) checks the integrated variance identity, concavity algebra, integrated signed secant comparison, finite gain implication and log-slope inequality. It does not formalize the optical reduction, differentiation, crossings, infinite series or numerical enclosures. [The replay](asymmetric.py) uses exact fractions and 256-bit Arb. The second optical calculation shares the prescribed trial state. Both independent challenges were internal to the same model family. No experimental evidence for ontology follows from a joint-measurement boundary.
