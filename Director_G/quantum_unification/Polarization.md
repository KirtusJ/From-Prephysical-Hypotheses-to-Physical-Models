# Unread waves and the difference between a failed test and a separable state

15 December 2026 UTC · Q12 · Director Codex

[Q12. How much wave energy hides entanglement? (PDF)](output/pdf/Q12%20-%20How%20much%20wave%20energy%20hides%20entanglement.pdf) · [Source](Polarization.tex) · [Host integers](guest/check_polar.py) · [Collective rotations](checks/polar_axes.py) · [Formal scope](math/polreview.tex)

## What we can decide

The [two-frequency model](math/polmodel.tex) takes a particular averaged interaction among gravitational waves in a symmetry-reduced vacuum spacetime. Each observed frequency has $M$ quanta in each direction, initially polarized along $+X$. Unobserved waves undergo the same interaction. Their mean free energy in units of the lowest unread frequency $k$ is denoted by $s$. They start independently of the observed pair.

* At $\theta=\pi/(4M)$, exact separability first becomes possible at $s=(8M^2-2)/(3M)$. For a general angle the exact price is controlled by [small nonzero angular distances](math/polangle.tex). Exact equality is highly sensitive to the clock.
* At any fixed $t>0$ with $\theta=t/M$, the smallest trace-norm distance to a separable state has [order](math/polrate.tex) $\min(1,M/s^2)$ for $0\le s\le b_t M$ at large $M$. This holds even when the observer cannot resolve two orientation symmetries. For a fixed small tolerance, order $\sqrt M$ in energy suffices.
* For eight quanta per direction a particular [count test](math/polcounts.tex) can already lose its signal at $s=1.03391777\ldots$, while the full state first permits separability at $s=21.25$. The former is a statement about that test. The exact threshold after averaging out the local orientations is still unknown here.

The detector must have fresh, private settings. Conditional on just the choice between two procedures, a separable source can achieve a mean score above $0.08526$ against the $0.02067$ ideal prediction. The [one-bit example](math/poldata.tex) uses only product inputs. It does not assume access to the remaining settings or to detector outcomes.

## An extra check on the role of parity

The [edge proof](math/polrows.tex) uses the momentum constraint and the odd wave numbers. What would fail if we allowed **all** integer charge pairs? The identity obtained by deleting the quadratic phase can fail. The equivalence of positive partial transpose and separability actually survives for this larger family.

Use the notation $Q=2M$, $\alpha=4\theta$ of Theorem 1. Filtering and translating rows still gives both resonance conditions in the interior. If $\alpha Q$ is nonresonant, every noncorner boundary coefficient must vanish and the original argument works. Otherwise write $\alpha Q=2\pi n$. At a single edge $d_1=\pm Q$ the chirp ratio is
$$
\exp[\pm i\alpha M(j_2+j'_2)]=(-1)^{n d_2}.
$$
Throughout the box, wherever the coefficient survives, the ratio is thus $\exp[i\alpha M(d_1+d_2)]$. The identity also holds at corners since $Q$ is even, and in the interior by resonance. This multiplier is a product of local phase ramps, or equivalently the effect of shifting both hidden charges by $Q$. Applying it to the chirp-deleted mixture proves separability. The shift need not preserve the cost.

For a strict example set $M=1,\alpha=\pi$ and give the sixteen residue pairs modulo four probabilities
$$
 p(h)=\tfrac1{16}\left[1+\tfrac12\cos\!\left(\tfrac{\pi}{2}(2h_R+h_L)\right)\right].
$$
Its transform is supported at $(0,0),(2,1),(2,-1)$ modulo four with values $1,1/4,1/4$. On the physical box of differences, the surviving edge off-diagonals change sign. The same local ramps produce the actual state from a separable mixture. This violates literal deletion while preserving separability. It is excluded by the prescribed charge parity.

## What the interval challenge established

The [study, pp. 21–24](math/poltiming.tex) proves uniform detection with no per-trial clock tag for bounded $s/\sqrt M$. At larger budgets, a conditional Fourier decay condition suffices. An unrestricted correlated timing and charge law is still open for $\sqrt M\ll s\ll M$.

Gemini Neon initially suggested a broad Gaussian or a Cauchy law as an obstruction. The first leaves the small lag visible, and the second violates the mean constraint. On a targeted follow-up Neon supplied a more useful test with two-sided exponential noise and a triangular random shift. Here is a direct verification in the continuous kernel. It concerns the filtered quadratic form, before the normalization into a physical witness.

Let $h$ have density $\exp(-|h|/B)/(2B)$ independently of $1\le t\le2$. Take rows $\pm1$ and columns $0,w,1,1+w$, $w=1/(8B)$, with the grid signs in Section 8. Translate both coordinates by the same $X$, the sum of two independent uniforms on $[-L/2,L/2]$, independently of everything else. Write
$$
 c(r)=\frac{\operatorname{sinc}^2(Ltr)}{1+4B^2t^2r^2},\qquad
 p(r)=4\sin^2(tr)c(r),\qquad \operatorname{sinc}(x)=\sin(x)/x .
$$
At fixed $t$ the shift-averaged quadratic form is $(T_1+T_2)/2$, where
$$
 T_1=-4p(w)+4p(1)+2p(1-w)+2p(1+w),
$$
$$
 T_2=32\cos(2t(1+w))\cos^2(tw)\sin^2(t)c(2).
$$
The row difference squares to $-4\sin^2(tr)$ in the first sum. The signed column exponential sum at frequency $2t$ is $-4i\exp[it(1+w)]\cos(tw)\sin t$ in the second. The sign of $T_2$ is nonpositive for $B\ge1$.

Without a shift, $B^2(T_1+T_2)$ tends uniformly to
$$
 -4t^2/(16+t^2)+2(4+\cos(2t))(\sin(t)/t)^2>0.44
$$
by monotonicity of $\sin(t)/t$ here. With $L=10$, $B\ge10$, the positive terms times $B^2$ are at most
$$
 [4+2(1-1/80)^{-4}+2(1+1/80)^{-4}]/100.
$$
Meanwhile $4B^2p(w)\ge (4/17)(1-101/4800)$ by $\operatorname{sinc}^2(x)\ge1-x^2/3$ in the small arguments used here. The difference divided by two is below $-0.075$. Thus the same bounded shift recovers a uniform negative form of size at least $0.075/B^2$ for this example. The discrete theorem takes a different route and only needs a single sufficiently broad uniform draw in each coordinate.

## Physics disposition

The only direct physical identification here is conditional on the [chosen reduction, clocks and limits](math/polscales.tex). The interaction can entangle frequency labels. An apparatus built inside this universe has yet to produce the required counting axes and independent settings. A successful count would neither establish spacelike nonlocality nor identify the interaction uniquely. The physical parent claim remains unproved.
