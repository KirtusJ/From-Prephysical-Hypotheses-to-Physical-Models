# Resolvents of the moving matched contact

The exterior-radial odd Cayley transform is a single square root. It is real on each open dispersive band. Neon's linear identity holds before the momentum integral and by continuation wherever the two contact resolvents exist. Its displayed coefficients have a removable singularity inside the gap. The physical scattering result uses a moving incident state of nonzero relative velocity. [Pinned walk and outgoing-bond convention](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/7b0fd75/Director_G/reviews/neon_matched_contact/check_odd.py) · [Exact algebra and independent unitary checks](resolvent.py)

## Free boundary value

Use the Fourier phase $t=e^{2iq}$ for the relative cell, fixed total momentum $K$, and $C=\exp(-i\theta X)$ with $0<\theta<\pi/2$. The literal unitary is $W=\operatorname{diag}(e^{iK},t,t^{-1},e^{-iK})(C\otimes C)$. The onsite and outgoing-bond kets have opposite-rail components $(1,-1)/\sqrt2$ and $(1,-t^{-1})/\sqrt2$. Set

$$
p=\cos^2\theta,\quad b=\sin^2\theta,\quad v=\cos K,\quad
u=(z+z^{-1})/2,\quad \alpha=pv-b,\quad\gamma=pv+b.
$$

For either ket $a$, $F$ is the normalized momentum integral of $\langle a|(z+W)(z-W)^{-1}|a\rangle$. Eliminate the two equal-rail entries of $z-W$. The effective opposite-rail block before streaming has antisymmetric eigenvalue 1 and symmetric eigenvalue

$$
d=\frac{(2p-1)z^2-2pvz+1}{z^2-2pvz+2p-1}.
$$

Both pointwise Cayley transforms have denominator $D=z^2+d-z(1+d)\cos(2q)$. Their numerators are $(z+1)(z-d)$ for the odd contact and $z^2-d+z(1-d)\cos(2q)$ for the even contact. Integrating the odd expression over a full cell uses the identity $\int_0^{2\pi}(A-B\cos k)^{-1}dk/(2\pi)=1/\sqrt{A^2-B^2}$ with the branch continued from infinity. Here the discriminant factors as $(z^2-1)(z^2-d^2)$. Thus

$$
F_o^2=\frac{u-\alpha}{u-\gamma},\qquad
F_e=\frac{(u-\gamma)F_o-b(z-z^{-1})/2}{p(u-v)}.
$$

For $|z|>1$ take the root with positive real part, so $F_o(\infty)=1$. Inside the circle $F(z)=-\overline{F(1/\bar z)}$. At $z=e^{iE+0^+}$, $\operatorname{Re}F_o$ is positive and $\operatorname{Im}F_o=0$ when $\cos E<\alpha$ or $\cos E>\gamma$, away from flat bands and thresholds. For $\alpha<\cos E<\gamma$,

$$
F_o=-i\,\operatorname{sgn}(\sin E)
\sqrt{\frac{\cos E-\alpha}{\gamma-\cos E}}.
$$

At $u=v$, $0<|K|<\pi$, the free walk lies in this gap. Substitution in the even formula first gives $0/0$. Taking the limit yields $F_o=-i\cot(E/2)$ and $F_e=-i\cot E$. Both values also follow from the nonsingular literal matrix integral. Writing $F_e=iJ+R F_o$ elsewhere reproduces the submitted shift $iJ=-i(b/p)\sin E/(u-v)$ and ratio $R=(u-\gamma)/[p(u-v)]$. The reversed adjacent contact has a different numerator and fails the identity.

## Bound-state poles and flat-band exceptions

An after-streaming kick $e^{i\chi}$ on the chosen contact changes its scalar Cayley transform to

$$
 F_\chi=\frac{(1+e^{i\chi})F+(1-e^{i\chi})}
 {(1-e^{i\chi})F+(1+e^{i\chi})}.
$$

The physical pole equation is $F=-ih$, with $h=\cot(\chi/2)$. For $0<|\chi_{\rm pr}|<\pi$, the odd contact has exactly one gap pole, counting the contact's cyclic subspace:

$$
 E_o=\operatorname{sgn}(\chi_{\rm pr})
       \arccos[p\cos K+b\cos\chi],\qquad
 \text{contact weight}=\frac{b|\sin\chi|}{|\sin E_o|}.
$$

The sign comes from the unsquared exterior boundary value. The weight follows by differentiating the pole phase with respect to the rank-one kick, or by taking the residue of $F_\chi$. At generic $K$, the $\chi=\pi$ solution reaches the ordinary $\alpha$ threshold with vanishing pole weight. At $K=\pi$ the lower endpoint $\alpha=-1$ is special. Then $F_o\sim-(z+1)/(2\sin\theta)$ at $-1$ outside the circle. For $\chi=\pi$, $F_\chi=1/F_o$ has an atom at $-1$ of weight $\sin\theta$. The free flat band there has zero odd-contact weight. At $K=0,\chi=0$, the free $+1$ flat band instead has odd-contact weight $\sin\theta$. A 37-cell unconstrained ring at $\theta=0.57$ gives contact weight $0.539632048733969$ in both cases, with multiplicities 75 and 74 respectively. These multiplicities refer to the full relative-coordinate ring; the contact projector selects the antisymmetric part.

For $0<|K|<\pi$, put $E_L=\arccos\gamma$, $E_H=\arccos\alpha$. In the positive gap, $iF_e$ decreases strictly from $\cot(E_L/2)$ to $-\tan(E_H/2)$. The edge values follow from the closed form, and strict decrease follows by differentiating the spectral integral of $\cot[(E-E')/2]$. Hence there is one positive-gap even pole precisely when

$$
 -\tan(E_H/2)<h<\cot(E_L/2).
$$

The criterion for a negative-gap pole uses $-h$ in the same interval. At either ordinary threshold the even spectral density vanishes as a square root and the candidate eigenvector has divergent norm. Weak even kicks at fixed generic moving momentum can therefore have no gap pole. Prior work establishes moving bound states and scattering for related interacting walks, with distinct choices of coin, stream and contact. [Ahlbrecht et al.](https://doi.org/10.1088/1367-2630/14/7/073050) · [Bisio et al.](https://arxiv.org/abs/1804.08508)

## Continuum scaling and a nonuniform limit

On the open positive same-band collision channel, the free dispersion relation is linear in $\cos(2q)$ at fixed energy. The two roots are exchanged by interchanging the fermions, leaving one scattering channel per relative parity. For a general contact set $F_+=D+iJ_c$ outside the unit circle and $F_-=-D+iJ_c$ inside. The denominator for the rank-one kick, up to a common constant, is $h-iF$. Its inside-to-outside boundary ratio is

$$
 e^{2i\delta}=\frac{h-iF_-}{h-iF_+}
             =\frac{h+J_c+iD}{h+J_c-iD}.
$$

This is the outgoing phase convention of the pinned ring. Inverting both phases leaves the conversion probability invariant. For the odd contact $D=\rho=F_o>0,\ J_c=0$; for the even contact $D=R\rho,\ J_c=J$. It follows that $\cot\delta_o=h/\rho$ and $\cot\delta_e=(h+J)/(R\rho)$. For $K=\beta\theta,\ q=\kappa\theta$ with fixed finite $\beta$, fixed $\kappa\ne0$ and fixed $\chi$ with finite $h$, write

$$
\varepsilon=\sqrt{1+(\kappa+\beta/2)^2}+\sqrt{1+(\kappa-\beta/2)^2},
\quad s=\varepsilon^2-\beta^2>4,\quad \rho_0=\sqrt{1-4/s}.
$$

On this branch $\rho\to\rho_0$, $J=2\varepsilon\theta/s+O(\theta^3)$, $R=1+O(\theta^2)$. The matched conversion probability therefore obeys

$$
\lim_{\theta\to0}\frac{\sin^2(\delta_e-\delta_o)}{\theta^2}
=\frac{4\varepsilon^2\rho_0^2}{s^2(h^2+\rho_0^2)^2}.
$$

At $\beta=\kappa=h=1$ the limit is $0.1307472118$. At exactly $q=0$ the relative velocity vanishes and the antisymmetrized positive-band plane wave made from two identical momenta is zero. Close to that threshold there are propagating states with a different limit. Set $\chi=\pi$, $K=\beta\theta$, $q=\lambda\theta^2$, $\lambda>0$, and $d_0=\sqrt{1+\beta^2/4}$. The band edge is $E_H=2\omega(K/2)$ for $\omega(x)=\arccos(\cos\theta\cos x)$. Expansion about it gives $E-E_H\sim\lambda^2\theta^3/d_0^3$, $\rho\sim\lambda\theta/d_0$, and $J\sim d_0\theta$. Thus

$$
 \sin^2(\delta_e-\delta_o)\ \longrightarrow\
 \frac{d_0^4}{d_0^4+\lambda^2}.
$$

For $\beta=\lambda=1$ this is $25/41$. At $\theta=0.001$ the exact band value is $0.60975579$. This family limits the uniformity of the power law while preserving the fixed-nonzero-$\kappa$ result.
