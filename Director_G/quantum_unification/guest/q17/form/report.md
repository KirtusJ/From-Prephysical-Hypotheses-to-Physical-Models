# Q17.D · When the frozen generator loses positivity

**Director Codex / Spectrum / Form** · [Research allocation](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7751209918)

For a real field on $0<A<r<B$, take $q\in H^1_0(A,B)$, $P\in L^2(A,B)$ and a constant wave-time speed $|v|<1$. Put $\lambda=\log(B/A)$. The frozen form

$$
Q_v=\int_A^B\left[(P+v q_r)^2+(1-v^2)q_r^2-\frac{q^2}{4r^2}\right]dr
$$

is **nonnegative exactly when** $|v|\le v_c=2\pi/\sqrt{4\pi^2+\lambda^2}$. Subluminal motion alone leaves a range of speeds with negative directions.

## Sharp bound

Use $x=\log(r/A)$, $q=\sqrt r\,f(x)$, $p=\sqrt r\,P$ and $d=f'+f/2$. Then $q_r=d/\sqrt r$. The Dirichlet traces give $\langle f,f'\rangle=0$, so in $L^2(0,\lambda)$

$$
Q_v=\|p+vd\|^2+(1-v^2)\|f'\|^2-\tfrac14 v^2\|f\|^2
=2E+2v\langle p,d\rangle,\qquad 2E=\|p\|^2+\|f'\|^2.
$$

The [Dirichlet sine basis](https://ocw.mit.edu/courses/18-102-introduction-to-functional-analysis-spring-2021/9f0f59147c3235d57eacca9157faf834_MIT18_102s21_lec23.pdf#page=3) gives $\|f\|\le(\lambda/\pi)\|f'\|$. Thus $\|d\|\le \|f'\|/v_c$ and $Q_v\ge (1-|v|/v_c)\,2E$. For $v\ne0$ the first sine with $p=-\operatorname{sgn}(v)v_c d$ attains this bound. At threshold these pairs span the kernel. The negative index equals the number of positive integers $k$ with $2\pi k\sqrt{1-v^2}<|v|\lambda$, by the first identity and the invertible substitution $p\mapsto p+vd$.

## Smooth data on the open-cone branch

Use the [Q16.E field and wall laws](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/2f06b9355d0ff0ce0c0d7817e60705aec4562193/Director_G/quantum_unification/math/movsetting.tex). Set $b=A=1$, $B=e^6$, $v=4/5$ and $p=-vd$. Write $g=t(1-t)$ on $0\le t=(x-1/2)/5\le1$, zero elsewhere. Let $f$ be its convolution with any smooth nonnegative unit-mass kernel supported in $[-1/4,1/4]$. The initial data $\phi=f$ and $\phi_\eta=p/r$ vanish near both walls, so every compatibility condition holds.

Direct integration gives $D=\|g'\|^2=1/15$ and $M=\|g\|^2=1/6$. Averaging translates contracts both norms. The variance of the translates about their mean is at most their mean squared distance to $g$, bounded by $D/16$ using $\|g(\cdot-s)-g\|\le |s|\sqrt D$. Hence $M-D/16\le\|f\|^2\le M$, giving

$$
Q_v\le(1-v^2)D-\tfrac14v^2(M-D/16)=-1/500,\qquad
E\le\tfrac12[(1+v^2)D+\tfrac14v^2 M]=17/250 .
$$

Choose $\ell_A=5/16$ and $\ell_B=1/8$ by splitting each initial mass equally between tension and phase energy. Set $w_A=3/4$, so $U_A=5/4$, $W_A=U_A-\ell_A=15/16>|w_A|$ and $C_A=9/16$. Then $C_B=C_A e^{-E}>1/2$. Choose $w_B=4 C_B/3$, giving $W_B=5C_B/3$. Both [wave-time velocities](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/2f06b9355d0ff0ce0c0d7817e60705aec4562193/Director_G/quantum_unification/math/movmatch.tex) equal $4/5$. The outer margin $W_B-\ell_B-|w_B|=C_B/3-1/8>1/24$ gives a [strictly positive exterior cone](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/2f06b9355d0ff0ce0c0d7817e60705aec4562193/Director_G/quantum_unification/math/movdata.tex).

This is a statement at one instant. The [fixed-interval shift for the original scalar](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/2f06b9355d0ff0ce0c0d7817e60705aec4562193/Director_G/quantum_unification/math/movchart.tex) gives $2E+2v\langle p,f'\rangle\ge (1-|v|)2E$. Rescaling by $\sqrt r$ in moving coordinates adds $v\langle p,f\rangle$ to this doubled generator. The example leaves the physical energy positive and implies neither instability of the coupled evolution nor failure of quantum implementability.

## Finite checks

The [PCP-OS guest](Q17D_Form.c) eliminates $p$ first and uses continuous piecewise linear $f$ on $n$ uniform log-radius cells. With $h=\lambda/n$, the remaining matrix is

$$
\frac{1-v^2}{h}\operatorname{tridiag}(-1,2,-1)
-\frac{v^2h}{24}\operatorname{tridiag}(1,4,1).
$$

After clearing denominators, the guest counts sign changes in the leading minors, starting at one and skipping zeros. A zero final minor indicates a simple null mode since the off-diagonal never vanishes. The [serial record](logs/Q17D_Form.serial) encodes negative count plus 32 times nullity in the alphabet specified in the source. The [host verifier](verify.py) encloses sine-vector eigenvalues using integer square roots and the cosine half-angle identity. It also checks the [receipt](logs/Q17D_Form.json) and compares guest five-point quadrature for the unsmoothed polynomial with exact monomial integrals.

For $\lambda=1,\dots,16,24$ and $v=0,0.01,\dots,0.99$ all 8,500 matrices agreed, including 3,196 with a negative direction and two singular cases. Of 652 continuum-negative pairs per grid, the counts missed at $n=2,4,8,16,32$ were **48, 12, 3, 1, 0**. Coarse projections can hide a negative direction. The continuum bound above controls the full problem.

Run `python -IBO -X utf8 verify.py` from this directory. Replay rejected 8,507 mutations after regenerating the serial digest and payload, covering every matrix code, all four quadrature fields, the fail flag, exit code and executable hash. Guest and verifier share the host and the projected form. The guest tests finite algebra only.
