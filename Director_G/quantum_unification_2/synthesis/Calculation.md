# Dirac evolution and spectrum recovery

**S2 · 16 December 2026 UTC.** First numerical and formal checks on the [fixed model](Question.md) and the [S1 test](Test.md). This is a research record. It provides no experimental validation of the external background or of a unified theory.

## The prescribed bin

The direct evolution gives $Y_C=7.2835888211$ and $Y_I=9.0414013471$, a difference of $1.7578125260$. In the exchanged direction both give $7.2835888211$. All 90 spin and charge components count in each mean. The exact equality in the second direction follows from a common restricted character. It is not inferred from the matching decimals.

The [freestanding integrator](simulation/pulse.c) advances two negative-energy columns by fourth-order commutator-free time steps. See [Blanes and Moan](https://doi.org/10.1016/j.apnum.2005.11.004). For the two Gauss nodes each of its exponentials acts for half a step with coefficients $1/2\pm1/\sqrt3$. The early combination acts first. The asymptotic positive projector gives the reported spin mean. The maximum entrywise Gram error is sampled every 64 steps and at the last step. The intermediate instantaneous occupations depend on the basis. No analytic occupation formula enters this evolution.

Across [nine runs](data/accuracy.csv), there were 7,632 evolved quadrature points including repeats at successive refinements. The 256-step run misses the mode criterion with maximum absolute discrepancy $2.154\times10^{-7}$ and remains in the table. At 4,096 steps over $[-16\tau,16\tau]$, the $16\times16$ rule gives maximum discrepancy $3.31\times10^{-12}$ and sampled Gram error below $1.66\times10^{-13}$. The refinement tests include the cutoffs $12\tau$ and $20\tau$ at the production step size. They are diagnostics, not rigorous error bounds.

The [charge means](data/charges.csv) remain separate. In the [72 controls](data/adverse.csv), at $q=1$, $s=z=0$ a consistent potential and canonical momentum offset of $3/8$ leaves the per-spin occupation at $0.10540314$. Omitting the momentum shift gives $0.18042395$. In [60 additional tests](data/cross.csv) a complex density projector with a rotated transverse direction, a shifted potential and an adaptive commutator ODE agrees with the direct evolution to $4.26\times10^{-12}$ and the analytic formula to $3.67\times10^{-12}$ in maximum absolute error. This is an alternative implementation of the same equations.

## Uniform checks

[Arb enclosures](simulation/enclose.py) give $5/4<Y_I-Y_C<231/100$ even pointwise for common inputs throughout the prescribed region. Here the pointwise version means the difference of the integrands before the bin average. Use 5 equal subintervals in $s$, 10 in $z$ and the whole calibration box in every cell. For stable evaluation set $h=qA$, $c=x-2r$ and $B=2r+x-y$, with

$$
x^2=s+(z+2h)^2+m^2(1-d)^2,\qquad y^2=s+z^2+m^2(1+d)^2.
$$

Rationalize $c$ by multiplying by $(x+2r)/(x+2r)$. For $q=0$ compute $B$ as $(s+z^2)[1/(x+m(1-d))-1/(y+m(1+d))]$. With $g(t)=1-\exp(-kt)$ the occupation is
$\exp(-k(y+c))g(y-c)g(B)/(g(2x)g(2y))$.

### A further question after the first calculation

What if each reading can use a different allowed input, with a positive gain shared between the two readings and an independent multiplicative error in $[1-b,1+b]$ per reading? This extension was informed by exploratory calculations. The parameter box applies separately to each exposure and the parameters are common to every species within that exposure. The two exposures are $X$ then $X'$. Their gain may differ between competing explanations.

For either spectrum, the mean derivatives in $(m,A,\tau,d)$ have signs $(-,+,-,-)$. The check subdivides $(s,z)$ into $10\times20$ equal cells and each calibration range in two. On each product cell, first-order ball series enclose derivatives by taking the coefficient of the perturbation variable. Average the enclosures over the 200 cells before checking signs on each of the 16 calibration boxes. The reflection $z\mapsto-z$ permits summing absolute charge counts in the mean, not in a general individual mode.

This fixes the corners giving $l=\min Y_C$, $h=\max Y_C$ and $a=\min Y_I$ in the first direction. For the nominal means and each corner use $8\times8$ equal panels and the positive five-node Boole rule in both variables. On a panel with half-width $H$, the single-variable remainder in a normalized mean is bounded by

$$
(1/7+1/6)\,H^6\sup |f^{(6)}/6!|.
$$

Taylor expansion through degree five is exact under the rule. The mean and rule applied to the sixth power of the normalized coordinate give the two constants. Bound the sixth coefficient over the panel by ball power series and add the two univariate bounds by positivity. This calculation uses [python-flint](https://python-flint.readthedocs.io/en/latest/arb.html) and the [Arb library](https://arxiv.org/abs/1611.02831). Its conclusions depend on the stated formula, implementation and arithmetic.

The results are $l=7.06421186$, $h=7.50707964$, $a=8.76901543$ within $10^{-8}$. Write $K=(1+b)/(1-b)$. The highest first-to-second ratio under C is $Kh/l$, the lowest under I is $a/(Kh)$. They meet at
$b_*=(\sqrt{al}-h)/(\sqrt{al}+h)$, with $0.023638828<b_*<0.023638831$.

At $b_*$ choose C with ideal readings $(h,l)$, errors $(+b_*,-b_*)$ and unit gain. Choose I with $(a,h)$, errors $(-b_*,+b_*)$ and gain $l(1-b_*)/[h(1+b_*)]$. Both readings coincide. Larger error allowances include this choice. Below the cutoff a separating ratio exists. At $b=0.02$ a threshold of $10/9$ suffices. This tolerance concerns two specified hypotheses under bounded deterministic errors. It is neither a detector specification nor a confidence level.

## Formal scope

The [Lean source](../lean/SpectrumRecovery.lean) and [build record](../lean/S2.json) cover 33 declarations. The theorem `finite_spectrum_independence` treats a finite signed sum grouped at its unordered endpoints. It permits repeated endpoints and zero groups. Distinct constants for the two orientations are required. For a pair with just one allowed orientation the other coefficient is zero and its unused constant can be chosen different. A repeated endpoint requires a constant strictly above one. The transition function there equals twice the physical occupation. Application requires the field solution, a *fixed* calibration and the grouping of species. Neither the Dirac dynamics nor the numerical enclosures are Lean theorems.

An obstruction when $d$ is unknown uses $(m,d,q)=(3/4,1/3,2)$ versus $(9/8,7/9,1)$, at $A=\sqrt{15}/8$. Both have $r^2=1$ and the same unordered endpoints $\{1,4\}$ on $z=0$. At $z=0.1$, $s=0.1$ and $\tau=1/2$ the individual signed occupations differ. These checks motivate a separate analysis of the full momentum window.

## Reproduction

Run in this directory with Python 3.14, Clang and LLD 15.0.1, NumPy, SciPy 1.18.1 and python-flint 0.9.0. Use an empty directory for scratch and outputs. The host run used x86-64 Windows. Set `PULSE_LLVM` to the directory containing Clang and LLD if needed.

```text
python -IBO simulation/characters.py
python -IBO simulation/accuracy.py scratch
python -IBO simulation/cross.py scratch
python -IBO simulation/enclose.py
python -IBO ../checks/verify_lean.py /path/to/built/mathlib4 --only SpectrumRecovery
```

A changed platform may affect rounding, adaptive step counts and final printed digits. Compare the numerical tolerances and exact inequalities. The staged source and review record remain subject to further scrutiny.
