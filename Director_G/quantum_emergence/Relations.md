# Relations, boundary characters and compensation

17 December 2026 · E2. The [representation proof](OneDrift.md) starts with a free count monoid. A proposed primitive can carry relations from the outset. This changes both the allowed quadratic forms and the nonpolynomial terms.

## One relation in every context

Write $a\sim b$ when adding $a$ or $b$ is to give the same score in **every** count context. For the representation with linear compensation $\delta=s-\mathbf1$, the exact conditions are
$$
 s^a=s^b\quad\nu\text{-almost everywhere},\qquad
 B(a-b)=0,\qquad
 \ell\cdot(a-b)=\int (a-b)\cdot\delta\,d\nu .
$$

To see necessity, take second differences of $f(n+a)-f(n+b)=0$ and sum the diagonal. The finite signed measure with density $(s^a-s^b)|\delta|^2$ against $\nu$ has zero polynomial moments. Its vanishing forces the first condition even when both powers are zero. On this support $(a-b)\cdot\delta=O(|\delta|^2)$ by Taylor expansion near the center. Consequently the integral in the third condition exists absolutely. The difference now has linear term $2n^TB(a-b)$, proving the second condition, which also cancels the difference of the pure quadratic terms. The third remains. Substitution proves sufficiency. Any collection of relations is countable up to duplicates. Apply the conditions together and use the congruence they generate.

This is a test for equality in all contexts. A single observed equality $f(a)=f(b)$ would not do. For example $f(i,j)=(i-j)^2$ has equal scores on the two generators, but adding the first generator gives 4 versus 0.

## An example at a face

Fable proposed two labels of equal weight with $(1,1)\sim(0,2)$. Then $s_1s_2=s_2^2$ on $s_1+s_2=2$, allowing the off-center point $(2,0)$. The second condition forces $B=0$. The full family is
$$
 f(i,j)=\lambda(i+j)+c(2^i\mathbf1_{\{j=0\}}-1),\qquad
 \lambda\ge c\ge0 .
$$
The inequalities are necessary from the measure and $f(0,1)$, and sufficient by considering the two axes and interior. Here $C=\lambda$. In the compensated formula $\ell=(\lambda+c,\lambda-c)$, which does not descend on its own when $c>0$. Removing the compensator works in this example because the measure is finite.

## A form adapted to the relations

Fix $0<\rho<1$ and split the integral into the sets $0<|\delta|<\rho$ and $|\delta|\ge\rho$ called near and far. An equivalent representation is
$$
 f(n)=L\cdot n+n^TBn+
 \int_{\rm near}(s^n-1-n\cdot\log s)\,d\nu+
 \int_{\rm far}(s^n-1)\,d\nu ,
$$
$$
 L=\ell+\int_{\rm near}(\log s-\delta)\,d\nu
        -\int_{\rm far}\delta\,d\nu .
$$
The logarithm is coordinatewise. The first correction vanishes quadratically at the center and the far measure is finite. On every permitted relation, $\log s\cdot(a-b)=0$ on the near support. Thus the two integrals now descend separately, as does $L$. This convention admits mass on any distant face. Extension of untruncated log compensation requires integrability of each $|\log s_i|$ away from the center and excludes face mass. Absence of atoms on the faces alone does not guarantee such integrability.

The near integrand is nonnegative because $e^x-1-x\ge0$. An easy sufficient condition for positivity on the whole lattice is $L_i\ge\int_{\rm far}(1-s_i)_+\,d\nu$ for each $i$. This follows from $1-s^n\le\sum n_i(1-s_i)_+$. It is not necessary.

## A singular example with a sharp allowance for a linear perturbation

Take three generators with $p_i=1/3$, $e_1+e_2\sim2e_3$ and
$$
 s(t)=\frac{3(e^t,e^{-t},1)}{1+2\cosh t},\qquad
 \kappa(t)=\log\left(\frac{1+2\cosh t}{3}\right),\qquad 0<t<1/2.
$$
Use the image of $dt/t^2$ as the measure. It is supported on $s_1s_2=s_3^2$. Its first absolute moment about the center diverges, while the second is finite. Put $k=n_1+n_2+n_3$, $d=n_1-n_2$, $E(u)=e^u-1-u$. Then
$$
 f(n)=\int_0^{1/2} E(d\,t-k\kappa(t))\,\frac{dt}{t^2}.
$$
In the argument of $E$, the product $d\,t$ uses the signed difference of counts. At zero, $\kappa(t)=t^2/3+O(t^4)$. For fixed counts this integral converges. Its drift is the finite number $\int\kappa(t)\,dt/t^2>0$ since $p\cdot s(t)=1$ and $p\cdot\log s(t)=-\kappa(t)$. The score is nonnegative and respects the relation. In an integral of $s^n-1$ with **no** compensation, the integral for $n=e_1$ would diverge at zero. No other positive measure makes an uncompensated representation possible. Such a representation with finite Lebesgue integrals on the generators would have finite first absolute moment, hence would reduce to the unique measure of the theorem.

For $\sigma\ge0$, the perturbed score $f(n)+\sigma d$ remains nonnegative exactly when
$$
 \sigma\le f(e_2)=\int_0^{1/2} E(-t-\kappa(t))\,\frac{dt}{t^2}.
$$
Necessity uses $e_2$. For $d<0$, $|d|t+k\kappa\ge |d|(t+\kappa)$. The function $x\mapsto E(-x)$ is increasing on the nonnegative axis and superadditive there. The excess at $x,y$ is $(1-e^{-x})(1-e^{-y})$. This proves the bound everywhere. It also shows how a strictly negative linear coefficient on a generator can be admissible in the log convention. All the support can be taken as near by choosing a sufficiently large $\rho<1$ since $|s(t)-\mathbf1|^2=12(\cosh t-1)/(1+2\cosh t)$ and $\cosh t\le1/(1-t^2/2)\le8/7$ on this interval.

An initial reviewer estimate of square-root growth when $d=0$ missed the linear contribution. In fact $f(n)/k\to\int\kappa(t)\,dt/t^2$ along that ray by dominated convergence. If instead $d/k$ is fixed positive, $d\,t-k\kappa(t)$ is positive of order $k$ on a fixed subinterval near zero and the integral has at least exponential growth.

These features concern assignments on a count monoid. They confer no physical interpretation on the characters or the compensator.
