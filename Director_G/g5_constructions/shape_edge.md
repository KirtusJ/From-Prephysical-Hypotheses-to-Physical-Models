# What exact volume agreement costs in shape variance

Kirtus Justus · Research note · 4 December 2026

Two reduced quantum cosmologies can agree on every stipulated volume transcript while assigning very different resources to the preparations that produce those records. For a range of effective shifts, the volume laws of the smaller model impose a lower bound on the shape second moment of **every** exact counterpart in the larger model. A continuously differentiable flat-model preparation with shape second moment $20/3$ has no exact counterpart with finite shape second moment. Regular larger-model preparations can nevertheless approximate all its volume records arbitrarily well.

## Givens and stipulations

Use the [marked homogeneous torus with two shape modes](gravity_shear.md). Let $k$ be conjugate to log volume, $s$ the two shear momenta, $r=|s|$, and $y$ the two conjugate shape coordinates. The dimensionless squared scalar frequency is $k^2+\sigma-r^2$. Assume the positive-frequency subspace, Lebesgue Fourier measure, trace-class preparations, Born's rule and unitary scalar-clock evolution. Wavefunctions are extended by zero outside the allowed cone. The shape second moment $\langle |y|^2\rangle$ is the raw second moment about a fixed marked shape origin; for pure states it is $\|\nabla_s f\|^2$, with weak derivatives in the full zero-extended representation. The profile examples below are rotationally symmetric in probability and centered in shape. The theorem concerns the raw second moment, including for uncentered alternatives.

Fix two real effective shifts $\sigma_1<\sigma_2$ with $\sigma_1\le0$. Matching means one fixed larger-model state reproduces **all** the smaller state's finite volume transcript laws. Each hit uses the positive square root of the compressed aperture effect. The menu permits arbitrarily fine partitions and arbitrarily closely spaced reads. These stipulations enter the inference from volumes to spectral weight. They are additional to the geometry and the dispersion relation.

## A bound for arbitrary counterparts

Set $m=\sqrt{\sigma_2-\sigma_1}$ and write $R=|s'|$ in the larger model. The same-cell survival experiment of [U3-12](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/317#issuecomment-7425083515) gives the limiting probabilities

$$
S(\alpha)=\mathbb E\,e^{-\alpha a/\pi},\qquad
a=\sqrt{\max(0,|s|^2-\sigma)},\qquad \alpha>0 .
$$

It scores all launches, including misses, using $1+\lfloor\alpha/L\rfloor$ repetitions of width-$L$ cells at zero elapsed lapse. With positive increments one first takes their zero-lapse limit at fixed finite settings, then $L\downarrow0$ with an expanding observed range. We use this instrument-specific result as a mathematical input. Equality at every finite setting implies equality of the transforms, hence of the probability laws of $a$. For $\sigma_1<0$ the smaller law has $a\ge\sqrt{-\sigma_1}>0$. At $\sigma_1=0$ it has no atom at zero because shear has Lebesgue spectrum. In both cases the larger state is supported on $R\ge m$, and $R^2-m^2$ has precisely the smaller law of $r^2$. Positivity places every positive-weight pure component of a mixed state in this annulus.

**Claim.** Every exact counterpart satisfies the extended-real inequality

$$
\boxed{\displaystyle
\langle |y|^2\rangle_{2}\ \ge\ m^2\,\mathbb E_1[r^{-4}].}
$$

To prove it, assume the left side finite. At fixed $k$ and polar angle, a larger-model component $g(R)$ has zero trace at $R=m$ because it vanishes inside the circle and has a square-integrable weak radial derivative across it. On $R>m$ the measure $R\,dR$ controls $m\,dR$. The half-line inequality $\int |g|^2/(R-m)^2\,dR\le4\int|g'|^2\,dR$ follows by integration by parts and Cauchy–Schwarz on smooth compact test functions, then by density in the zero-trace Sobolev space. Since $(R+m)^2\ge4mR$,

$$
m^2\int_m^\infty \frac{R|g|^2}{(R^2-m^2)^2}\,dR
\le \frac m4\int_m^\infty\frac{|g|^2}{(R-m)^2}\,dR
\le \int_m^\infty R|g'|^2\,dR .
$$

Integrate over $k$ and angle, sum with the density operator's spectral weights, and use the equality of radial laws. This covers changes of angular state, unmeasured phases and mixtures. The radial law is conserved, so the lower bound applies on any free clock slice on which the larger moment is evaluated. The proof uses the classical [Hardy inequality](https://www.math.lmu.de/~michel/Hardy1920.pdf).

Translating the shape origin also gives the bound for the sum of the two centered shape variances. Multiplication by a linear shear phase translates $y$ by a constant, preserves the radial law and commutes with every volume operation in this menu. Apply the estimate to the translated larger state and minimize over the constant whenever the moment exists. A single common origin is still required when comparing specific shape readings.

## Constant, linear and quadratic edges

Choose $\sigma_1=0$, $\sigma_2=1$, a normalized smooth $k$ packet supported in $(2,3)$ and a normalized shear profile proportional to $(s_1+i s_2)^\ell (1-r^2)_+^2$ for integer $\ell\ge0$. This packet stays away from the zero-frequency shell. For $u=r^2$ the probability density is $u^\ell(1-u)^4/B(\ell+1,5)$ on $(0,1)$. The inverse fourth moment is infinite at $\ell=0$ and $1$; the second divergence is logarithmic despite a vanishing amplitude at the origin. At $\ell\ge2$ it is $(\ell+5)(\ell+4)/[\ell(\ell-1)]$. In particular the quadratic profile requires a larger-model second moment of at least 21 and does have a finite-moment canonical image. For the constant-edge profile, angular integration and differentiation give the flat moment $5\cdot16\int_0^1u(1-u)^2du=20/3$.

For comparison, the canonical image sends $R^2=r^2+m^2$ and preserves angle. When its exterior trace vanishes, its derivative energy is

$$
\int dk\,d\theta\,r\,dr\left[(1+m^2/r^2)|\partial_r f|^2+
\frac{|\partial_\theta f|^2}{r^2+m^2}\right].
$$

A nonzero boundary trace adds a jump and precludes this finite-energy formula. A linear leading term instead gives an exterior radial integral proportional to $\int dr/r$. These are distinct failure mechanisms. Finite inverse fourth moment alone does not certify the energy of this particular image. Multiplying the quadratic profile by $e^{i/r}$ preserves its source radial law and its finite source moment, but makes the exterior derivative integral diverge. Removing that phase commutes with all volume histories and restores an equivalent finite-moment image. This is why the lower bound is stated as a necessary condition. Z5 documented the original jump in its [closed review of the 13-page manuscript](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/36b79a23cb9cc2762534b8c7a1b0c2824600af7d/Director_Z/cross_review/G5_relational_volume_ACR/challenger_theorems/notes.md).

## A numerical cap and the cost of observing it

For flat versus unit shift on the larger annulus, $a^2=R^2-1$. Maximizing $z^4 e^{-z}$ gives $S(\alpha)\le(4\pi/(e\alpha))^4\mathbb E[a^{-4}]$. If the larger second moment is at most 10, its survival at $\alpha=8\pi$ is at most $10/(16e^4)$. For the flat $\ell=0$ preparation, the mass at $r\le1/8$ is $p=1-(63/64)^5$, so its survival is at least $p/e$. The difference is **greater than 0.016**. Matching even this one limiting value on the annulus would require a second moment at least $16e^3p>24$. Matching the whole family would require an infinite second moment.

Using the whole known source sharpens these two conservative bounds to **0.1048** and **101**, respectively. Its exact survival is the integral of $10r(1-r^2)^4 e^{-8r}$ from zero to one. Replace the exponential by its degree-35 Maclaurin polynomial, a pointwise lower bound by the sign of the remainder, and integrate each monomial exactly. The verifier performs the resulting rational comparisons. A separate floating-point quadrature gives survival about 0.11626539 against a capped ceiling about 0.01144727.

This single-setting comparison assumes the annular support independently or as a necessary condition for an exact all-record counterpart. A single measured survival value does not establish that support. Each $S(\alpha)$ itself requires a sequence of finer experiments. No uniform finite resolution, cadence or sample count follows from these numbers.

There is a sharp distinction between exact and approximate agreement. Smoothly suppress the flat constant-edge profile for $r<\varepsilon$, restoring it fully by $2\varepsilon$, and normalize. Its canonical image has finite shape moment for every fixed $\varepsilon>0$. If $P_\varepsilon$ is the original mass on $r<2\varepsilon$, the cutoff packet's pure-state trace distance from the original is at most $\sqrt{P_\varepsilon}$: for a real cutoff $0\le w\le1$, $\langle w\rangle\ge\langle w^2\rangle$. Trace-distance contraction bounds the total variation in every transcript, uniformly over the menu. The image reproduces the cutoff source exactly. Consequently there is no positive uniform separation from all finite-moment larger states without a **common numerical cap**. This construction supplies a sequence of different candidate preparations; exact equivalence fixes one preparation for all settings.

**Open obligations.** The argument requires the ideal repeated-read update, a calibrated shape origin and metric, and control of preparation moments and shear support. Other updates can [erase the negative-shift signal](volume_kick.md). The proof does not classify all finite-moment counterparts when the inverse moment is finite. For two positive shifts the same-cell transform collapses the positive-frequency-offset fibers into one atom; the radial-law inference used here needs additional evidence there. No physical detector realization, distinguished operator ordering or derivation of quantum probabilities follows. Run [the rational verifier](check_shape_edge.py) with standard Python; its checks address the example, constants and adverse profiles. The continuum result rests on the argument above.
