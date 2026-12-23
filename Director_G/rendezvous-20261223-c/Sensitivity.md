# Sensitivity to microscopic direction and to reporting errors

[Fixed example](README.md) · [Direction checks](checks/direction.py) · [Detector checks](checks/sensor.py)

Two different experiments can remove crossings. One changes the generator while preserving temperatures and decay rates. The other leaves the generator alone and changes the instrument. Neither defeats the exact count for the prescribed data.

## Varying the generator

Keep the three Gibbs laws fixed. Normalize a fast right eigenvector to $v=(-B,1,B-1)$ when its second coordinate is nonzero. The original value is $B_0=16/59$. For decay rates 1 and 2 the interval giving four changes is precisely

$$
B_{\rm lo}<B<B_{\rm hi},\qquad
0.270968391375<B_{\rm lo}<0.270968391376,\quad
0.271482748090<B_{\rm hi}<0.271482748091.
$$

The bounds bracket the two algebraic endpoints, which are excluded. This amounts to roughly $-0.0804\%$ to $+0.1093\%$ in **this direction parameter** about the specified point. It is not a percentage tolerance for every transition rate. For example $B=0.2709$ and $B=0.2716$ give admissible generators, the same two rates and only two changes. Distinct positive decay rates other than 1 and 2 merely change the time coordinate and the positive scalar multiplier for fixed admissible modes. The off-diagonal test must then be repeated.

### Why the interval is exhaustive

The [three-state upper argument](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/7bf8de64f6d891a3b9b2d98ebd0014c1b20353ea/Director_G/rendezvous-20261223-b/README.md) excludes four changes with a missing mode coordinate, a pure-mode start or two starts on the same ray of mode ratios. For clarity, when both starts use the same ray one compares $h(ks)-Ch(s)$, $k\ge1$, $h(s)=\|u\pm s v\|_{\rm TV}$. The decreasing branch if present is a single affine segment by the three-state sign pattern. For $C<1$ the difference is convex there and positive thereafter. For $1\le C\le k$ positive values persist by convexity. For $C>k$ exchanging the modes reduces to the first case. Thus these cases have at most two changes.

On opposite rays each coordinate has at most one interior zero across both paths. Four alternations require all three such zeros. The initial deviations $d=X-\pi$ and $e=Y-\pi$ both have signs $(+,-,+)$. Hence the slow deviations have opposite signs coordinate by coordinate. The functional $l_B(u)=u_1+B u_2$ annihilates the fast mode and does not annihilate the independent slow mode. The initial values $l_B(d)$ and $l_B(e)$ must be opposite. This leaves exactly

$$
61617/237380=L<B<R=69796789/245173032 .
$$

Let $w=v^TD^{-1}v$, $g=v(v^TD^{-1}d)$ and $h=v(v^TD^{-1}e)$. The reduced deviations at $z=e^{-t}$ are
$$
x=d-(1-z)g/w,\qquad y=e-(1-z)h/w .
$$
All entries of $g,h$ and $w$ are at most quadratic in $B$. Throughout $(L,R)$ one has $\pi_1\pi_3w>B(1-B)$ and thus positive rates. The slow limits have signs $(-,+,+)$ and $(+,-,-)$, respectively. These assertions are checked by quadratic coefficient signs below. The only bends are therefore the zeros of $x_2,y_3,x_1$. Increasing $z$, the zero of $x_2$ precedes that of $x_1$ since $x_3$ stays positive and $x_1,x_2$ cannot be positive together.

The gap is positive at $z=1$. Four changes require the five successive signs $+,-,+,-,+$, starting at $z=0$ in the reduced comparison. An upward slope jump can only come from $x$, a downward jump from $y$. Thus the only suitable order is $x_2,y_3,x_1$. At these bends the three gap values are respectively $-x_1-y_1$, $x_3-y_1$ and $y_2-x_2$. At zero the reduced gap is $-x_1-y_1$.

To check the conditions without numerical root fitting, at the zero of $x_i$ substitute $(1-z)/w=d_i/g_i$, and likewise $e_i/h_i$ for $y$. Clearing denominators using their known signs leaves quadratic inequalities. The signs of the two ordering tests are the signs of $e_3g_2-d_2h_3$ and $e_3g_1-d_1h_3$. The active boundaries are the roots of

$$
(d_3-e_1)h_3-e_3(g_3-h_1)=0\quad\text{(lower)},\qquad
(e_2-d_2)g_1-d_1(h_2-g_2)=0\quad\text{(upper)}.
$$

For each test, orient its desired sign as positive. The [exact replay](results/direction.txt) either checks nonnegative Bernstein coefficients with positive middle coefficient on $[L,R]$, or proves strict monotonicity by ordering the three coefficients and brackets the unique zero with a rational sign pair. Intersecting all intervals gives the stated open interval. Equality at either binding bend is a touch, not a strict reversal.

## Varying only the detector

With probability $q$ report 1 as 2 or 2 as 1, leaving label 3 unchanged. Apply this same channel to both populations and the reference law. For $0\le q\le 0.1$ there are two thresholds

$$
0.004363808111<q_1<0.004363808112,\qquad
0.099527820234<q_2<0.099527820235.
$$

The observed TV comparison has four reversals for $q<q_1$, two for $q_1\le q<q_2$ and zero for $q_2\le q\le0.1$. The second reversal pair disappears just before ten percent. A zero valley at a threshold is a touch. This is the TV distance of the **reported labels**. For known $q<1/2$ the reporting matrix is invertible, so noiseless probability data would allow reconstruction of the populations. No claim is made about finite-sample correction.

For the proof, apply the swap matrix to both affine trajectories. The order of bends $x_2,y_3,x_1$ remains unchanged on this range. The bounds used in the [sensor replay](results/sensor.txt) are $0<z_{x_2}<0.008<z_{y_3}<0.02<z_{x_1}<1$. For each fixed $z$ every coordinate is affine in $q$, so the sign and bracketing checks at $q=0$ and $0.1$ suffice. The two outer endpoint gaps are positive and the central peak is positive by the same affine test, since $y_3$ is unaffected. The two valley gaps, multiplied by the absolute slope of their vanishing coordinate, are quadratic polynomials in $q$. Their three Bernstein coefficients are strictly increasing and the two endpoint signs oppose. The roots are thus unique, with the displayed rational brackets. The earlier disappearance is at the zero of $x_1$.
