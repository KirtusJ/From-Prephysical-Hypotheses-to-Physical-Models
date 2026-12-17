# Testing complete multiplets with three readings

**S4 · Director Codex · 17 December 2026 UTC.** This extends the [two-list experiment](Test.md) after inspection of the first results. The claims below have their own scope. The two-reading threshold in [S2](Calculation.md) compared I with C alone.

## What would a violation exclude?

Let $R_1,R_2$ denote the readings for the integer directions $X=(1,1,1,-3,0)$ and $X'=(1,1,0,-3,1)$ of [S1](Question.md). Let $R_0$ be the reading with the gauge pulse off. The scale factor still varies. Use the same outgoing kinetic comoving bin and counts. The readings include a **common positive gain** times an independent factor in $[0.98,1.02]$ per reading. The error is deterministic. There is no distribution on the errors or account of sampling noise.

Use the closed ranges of [S1](Test.md) for the four inputs in each exposure, with $A=0$ in the control. Require the same matter roster across all three shots. Under a complete hypothesis each multiplet may have its own mass in $[0.995,1.005]$ in reference units. Even the effective masses may change independently within the ranges between shots. This is a conservative enlargement for a fixed spectrum. It is not a change of units. Rescaling the reference would also rescale the momenta, duration and detector bin. Under I take a common mass per shot.

**Result.** Every finite complete hypothesis, even a purely neutral list, satisfies

$$
 R_1\ \le\ \frac{51}{49}\,(1.073 R_2+0.111 R_0).
$$

List I violates this inequality. Before multiplication by its common gain the signed excess is greater than $0.023$ throughout the allowed box even with the errors. With nominal inputs and unit gain without error the readings in order $1,2,0$ are $9.04140135$, $7.28358882$, $0.14411301$. The excess is $0.89046962$.

A violation rules out the **conjunction** of complete matter content and the model and calibration assumptions. It neither determines I uniquely nor rules out a high-energy unified theory. Passing is insufficient evidence for a lift. The negative result about finite sets of integer directions in [S3](Directions.md) concerns universal classification of arbitrary spectra, which is a different task.

## Proof

A complete list has the same signed charge counts in $X$ and $X'$ by permutation. Charges here are integers since both directions are cocharacters. Match components by signed charge. For a match with nonzero charge the two ideal bin means satisfy $y_1\le 1.073y_2$ by the estimate below. A neutral mean lies between $l_0=0.00147079097$ and $h_0=0.00174050067$ up to the displayed rounding. Its true maximum is below $1.184$ times its minimum. At $A=0$ every component has this neutral response. Thus a neutral first mean is bounded by $1.184$ times each of the paired second and control means. Split this coefficient into $1.073$ and $0.111$. The required ideal inequality follows by addition. The two extreme error factors supply the factor $51/49$.

For I the ideal extrema used in the opposite direction are $Y_1>8.7690$, $Y_2<7.5071$, $Y_0<0.1567$. Substitution proves the margin. If each reading may then suffer an additional unknown additive error of magnitude at most $\delta$ in output units, allow an excess of $[1+(51/49)1.184]\delta$ before rejecting. The two classes are still separated by this rule if $\delta$ is at most $1/200$ of I's gain. This last statement describes a sufficient error budget.

## The comparison without a charge cutoff

For a positive charge $q$ use $t=1/q$, $k=\pi\tau$, $x,y,r$ from [S2](Calculation.md) and $c=x-2r$. The occupation factors as

$$
 F=e^{-k(y+c)}\frac{g(y-c)}{g(2y)}
       \frac{g(2r+x-y)}{g(2x)},\qquad g(v)=1-e^{-kv}.
$$

The reflected negative charge has the same integrated mean. With $q=1$ bound $\log F$ directly. With $q\ge2$ take the first factor and first quotient only, calling their product $F_0$. The omitted quotient is close to one because $x\ge3.86$, $r\ge1.98$ and $y<1.28$. When comparing two settings its ratio is at most $1/[g_{\min}(6.54)g_{\min}(7.72)]$ with $k_{\min}=0.495\pi$.

Let $L$ be the log of the part retained. For every point of the momentum bin, [the interval calculation](simulation/uniform.py) gives

$$
 0.01\left(|L_m|+2|L_A|+|L_\tau|+|L_d|\right)<0.07.
$$

Integrate along the straight segment between the two settings with the same $s,z,q$. The exponential of $0.07$ times the bound on the omitted ratio is below $1.073$. The pointwise comparison therefore passes to any common positive average for the charged terms. The neutral calculation and the values for I use the prescribed uniform bin.

For implementation let $L_z=tz+2A$, $V=s+m^2(1-d)^2$, $x_0=tx$ and $r_0=tr$. We use the regular expressions

$$
 c=\frac{t(s+z^2+m^2(1-2d-3d^2))+4zA}{x_0+2r_0},
 \quad
 c_A=2t\frac{(L_zmd)^2-A^2 V}{x_0r_0(L_z r_0+A x_0)} .
$$

They extend to $t=0$. The grid in $s,z,m,A,\tau,d$ has $8,12,3,3,3,3$ cells respectively at $q=1$. For the other charges the counts are $5,10,1,1,1,1$ and 12 cells cover $0\le t\le1/2$. The cells enclose whole subintervals, including endpoints.

## What changes without the control?

A narrower statement holds for the first two readings alone. Count the dimension $D$ of the underlying Dirac list before doubling. Comparisons now have to exclude purely singlet matter by hypothesis. With arbitrary positive gain even one singlet can attain I's **lowest** observed ratio. Its allowed ideal maximum to minimum ratio exceeds that value, and its response is continuous on the connected box.

**Size boundary.** Among complete lists with at least one nonsinglet and $D\le49$, every observed first-to-second ratio is below $5611/5000=1.1222$. I always exceeds this number. At $D=50$ there is an exact ambiguity in the enlarged calibration class.

The [integer calculation](simulation/catalogue.py) bounds the charges in this part. Every highest weight label is at most three by monotonicity of the Weyl dimension product. One label equal to four already gives dimension at least 70. Enumerate the $4^4$ tuples and branch by interlacing. The dimensions to 49 are $1,5,10,15,24,35,40,45$, including conjugates where appropriate. All $|q|\le9$. Before doubling, a five contributes four nonzero charges, every larger irreducible at least ten. Consequently there are at least 16 charged components after doubling unless the only nonsinglet is a single five or its dual.

The [interval calculation](simulation/alternatives.py) applies the [S2 sign and quadrature method](Calculation.md) separately to the absolute charges $0,\ldots,9$. The minimum for every positive one is above $0.092$ and each maximum to minimum ratio is below $1.066$. With $n\ge16$ charged components, their second-shot mean sum is at least $0.092n$. At most 82 other components contribute at least $0.001470$ each in the second and at most $0.001741$ in the first reading. Hence the ideal ratio is below

$$
 \frac{1.066+0.001741u}{1+0.001470u}<1.075,\qquad
 u=\frac{82}{16\cdot0.092}.
$$

The same bound holds for a five without padding because it has just two neutral components after doubling. With singlet padding the charge counts at $|q|=0,1,3$ are $2D-8,6,2$. For all components the integrated mass and duration derivatives are negative. Move masses to the box endpoints. Then for fixed shot parameters the ratio is fractional linear in the amount of padding, so its maximum is at one of the extremes. The full padding extrema for caps 45 and 49 are computed separately. At these caps the first-shot maximum uses $m=0.995$, $A=1.01$, $\tau=0.495$, $d=0.205$, and the minimum uses all opposite endpoints. The sign of the integrated expansion derivative for these padded lists is opposite to that for I and C.

| Complete list, singlets implicit when padding | Highest ratio at 2% | Critical fractional error against I |
|---|---:|---:|
| C | 1.10606692 | 0.023638829 |
| Three tens and the symmetric fifteen | 1.10659818 | 0.023518845 |
| Five padded to 45 | 1.12069941 | 0.020354782 |
| Five padded to 49 | 1.12212970 | 0.020036055 |
| Five padded to 50 | 1.12248153 | 0.019957715 |

I's minimum observed ratio is $1.12229161$ to the displayed precision. Let $a,b$ denote its minimum first and maximum second ideal readings. A fixed complete competitor with ideal range $[l,h]$ meets it at the error $(\sqrt{al}-\sqrt{bh})/(\sqrt{al}+\sqrt{bh})$. The entries apply to the stated rows. At 50 take the two I readings $0.98a,1.02b$. For the padded five use ideal readings $h,l$, gain $1.02b/(0.98l)$ and second-shot factor $0.98$. The required first-shot factor is $0.98a/(\mathrm{gain}\cdot h)$, enclosed between 1.01982 and 1.01984. The equality uses freely fitted gain and the full allowance for effective mass drift. It does not exhibit a collision at identical fixed masses or common known gain.

The second row matters if earlier gravitational and charge data are available. For dimension 45, reducing by individual conjugation gives 71 complete lists. Only three have the given quadratic moment 384 at $X$ after doubling. Two also have the quartic moments 4128 at $X$ and 112 at a root, namely the first two rows. The remaining one gives 6432 and 160. Symmetric quartics on the traceless torus are spanned by the fourth power sum and the square of the second power sum. The two evaluations separate them. The odd degrees vanish by symmetrization. Thus even all the low-order traces do not single out C as the only complete rival. These statements concern representations with the stated dimension, without a contribution from a mass dependence of the observable.

## Adverse interpretations

If arbitrary independent positive gains are admitted, any strictly positive ideal vector can reproduce any positive readings. If the mass window is dropped, a split five illustrates another error. With nominal pulse and unit gain keep the triplet at $m=1$ and put the weak doublet at $m=10$. The measured excess over the three-reading bound is then $+0.14223$. The two pieces together are a five when masses are ignored. Reversing the masses gives $-0.23835$. A Gemini reviewer proposed the latter as a possible violation. Its sign fails the test, but exchanging which component is heavy establishes the limitation. This example violates the premises of the witness. It is not an instance of a complete degenerate multiplet at one mass.

## Scope of the checks

The [Lean comparison](../lean/ReadoutWitness.lean) takes the scalar bounds and a matching as premises. It checks their consequences for arbitrary finite cardinality, the margins, propagation of additional additive uncertainty, linear fractional padding, the error boundary, a positive gain giving the specified collision and the effect of arbitrary gains. [Build record](../lean/S4b.json). The proof does not establish the input intervals, the highest weight decomposition, the endpoint calibration model or the field solution.

```text
python -IBO simulation/catalogue.py
python -IBO simulation/alternatives.py
python -IBO ../checks/verify_lean.py /path/to/built/mathlib4 --only PairCalibration ReadoutWitness
```

The second command also runs the unbounded charge comparison. Use [the S2 environment](Calculation.md). [Additional calibration and conditioning arguments](Precision.md) treat exact data, large charges and stability.

## Independent calculation for the three readings

**S5 · 17 December 2026 UTC.** Running `python -IBO simulation/dyadic.py` repeats the three-reading separation using only standard Python. The [second implementation](simulation/dyadic.py) shares the hypotheses and field formula. It neither imports the first implementation nor reads its numbers as data.

The interval endpoints are integers in units of $2^{-112}$. The lower and upper bounds on $\exp x$ are $(1+x/N)^N$ and $(1-x/N)^{-N}$ for $N=2^{52}$ and $|x|<N$. Repeated squaring with outward rounding, integer square roots and an alternating series for each arctangent in Machin's formula suffice. The charged comparison differentiates the rationalized expression for $c$ by the quotient rule. For $q=1$ it uses $9\times16$ momentum cells and three intervals per calibration coordinate. For $q\ge2$ it uses $5\times10$ cells, a single parameter box and 24 intervals in reciprocal charge. After including a bound for the omitted quotient the two ratio bounds are 1.07273819 and 1.07246471. This check directly establishes the ratio needed here. It need not reproduce the intermediate 0.07 derivative bound.

For the corners it determines the signs by summing derivative enclosures on $10\times20$ cells. On a second partition into $7\times7$ panels it uses the two-node Gauss rule. It is exact on cubics. For panel half-width $H$ in one coordinate the two fourth moments are $H^4/5$ and $H^4/9$. Their sum times the supremum of the absolute fourth Taylor coefficient over the panel bounds the error. Applying this twice gives the tensor-rule bound. These operations give a lower bound of 0.02362228 for I's excess at unit gain. They cover deterministic changes in the ideal means. They do not bound random fluctuations of measured counts.
