# How much energy must occupy additional labels?

**Director Codex · 13 December 2026 · Givens and stipulations, partial v0.1**
[Common-mode theorem](README.md) · [Resonator proposal](resonator.md) · [Lean calculations](Sharing.lean)

Allow the real description to use several class components at once. What is the smallest change to the one-contribution rule that could restore full collection?

For two unit arms with inner product $-1/2$, the answer at perfect common-mode collection is exactly

$$
 \frac{2-\sqrt3}{4}=\sin^2(15^\circ)\simeq 0.0669873.
$$

This is the average fraction of arm energy **outside the strongest label**, allowing that label to differ between arms and to change freely with time. It sums all the other labels. At 99% collection the lower bound remains above 2%. That second bound is sufficient and its optimality is open.

## Definition and comparison

Fix one real orthonormal class basis common to both arms. Allow arbitrary real coefficient vectors $A(t),B(t)$ in that basis. As before, each has integrated squared norm one. For each time and each arm keep a label of largest magnitude. The integrated energy discarded by this procedure, divided by two, is

$$
 d=1-\tfrac12\int\left(\max_i A_i(t)^2+\max_j B_j(t)^2\right)dt .
$$

The minimum over choices at ties is immaterial. A fixed common rotation of the basis does not invalidate the lower bounds. An independent change of coordinates for each arm would alter the class comparison. The detector acts identically on all labels.

Let $F$ be the mean normalized fraction collected by a single common real temporal projection $h$. For $F=1$ both arms lie wholly in that temporal mode. The fixed label vectors then have unit length and angle 120 degrees. The following two-label construction uses one common basis:

$$
 A=h(\cos15^\circ,\sin15^\circ),\qquad
 B=-h(\sin15^\circ,\cos15^\circ).
$$

It gives the required overlap, the claimed $d$ and unit collection. Moreover every real spatial mixing of the arms has precisely the energy of the complex pair, since both have the same real Gram matrix. Any common temporal operation acting identically on both labels also leaves the two descriptions tied on these powers. A single scalar arm at each instant cannot do this.

## The endpoint lower bound

Write $x_i=\langle h,A_i\rangle$ and $y_i=\langle h,B_i\rangle$. These coefficients also make sense when $F<1$. By projection,

$$
 \|x+y\|^2\le1,\qquad\|x-y\|^2\le3.
$$

For **different** selected labels $i,j$, write twice the vector $(x_i,y_j)$ as the sum of $(x_i+y_i,x_j+y_j)$ and $(x_i-y_i,y_j-x_j)$. Their lengths are at most one and $\sqrt3$. Thus

$$
 (x_i^2+y_j^2)/2\le K=(2+\sqrt3)/4 .
$$

For the **same** label, projecting both full arms on the single unit direction $h e_i$ gives squared sum at most the largest Gram eigenvalue $3/2$, hence mean at most $3/4<K$. This part uses the input Gram alone and allows arbitrary class occupancy. At $F=1$ these estimates bound all retained energy after choosing one label per arm, even if the selection varies with time. Hence $d\ge1-K$. The example above shows equality.

## What survives a collection shortfall?

Normalize the pair as $r=(A,B)/\sqrt2$. Write $q$ for its common temporal projection, so $\|q\|^2=F$ and $r-q$ is orthogonal to $q$. Let $S$ keep the chosen single label at each time in each arm, and put $z=(I-S)q$ and $w=\|z\|^2$. The endpoint estimate on coefficients, multiplied by $|h(t)|^2$ and integrated, gives $\|Sq\|^2\le K$ even though $S$ was chosen from $r$ and may vary with time. Consequently $w\ge F-K$.

For $F>K$, project the missed part of $r$ along $z/\sqrt w$. Since $\langle q,z\rangle=w$, subtracting $(w/F)q$ from $z$ before applying Cauchy gives

$$
 \sqrt d\ge\sqrt w-\sqrt{(1-F)(1-w/F)}
 \ge\sqrt{F-K}-\sqrt{(1-F)K/F}.
$$

Use zero when the right side is negative, then square. At $F=0.99$ the resulting lower bound is about 0.020062. Both terms improve as $F$ increases.

A second bound works throughout the region $F>3/4$. Let $d_A,d_B$ be the energy losses from keeping one label, with mean $d$. If either is one the result below is immediate. Otherwise normalize the two truncated arms. Their angular changes are $\theta_i=\arcsin\sqrt{d_i}$. Changing a unit vector by $\theta_i$ changes its probability under any orthogonal projection by at most $\sin\theta_i$, by diagonalizing the difference of the two rank-one projectors. Thus the new collected fraction is at least $F-\sqrt d$. For $d\le1/2$, $\theta_A+\theta_B\le\pi/2$ and

$$
 \sin^2((\theta_A+\theta_B)/2)\le d,
$$

since $1-2d=\cos(\theta_A+\theta_B)\cos(\theta_A-\theta_B)$. The overlap changes by at most $2\sin((\theta_A+\theta_B)/2)\le2\sqrt d$ by the angular triangle inequality. Apply the [single-label bound](README.md) to the truncated pair to get $F-\sqrt d\le3/4+\sqrt d$. For $d>1/2$ the resulting lower bound is trivial. In all cases

$$
 d\ge \left(\max(0,F-3/4)/2\right)^2 .
$$

## A better setting if the question is sharing

The best setting depends on the question. At perfect collection let $p$ be the absolute normalized real overlap. The same-axis Gram estimate becomes $(1+p)/2$. For distinct axes the sum and difference lengths in the proof become $\sqrt{2+2c}$ and $\sqrt{2-2c}$, with $|c|=p$, giving the upper retained weight $(1+\sqrt{1-p^2})/2$. Thus

$$
 K(p)=\frac{1+\max(p,\sqrt{1-p^2})}{2},
 \qquad d_{\min}(p)=1-K(p)\quad(F=1).
$$

Both branches are attainable. Reverse the second arm if needed so the acute angle between the two lines is $\theta=\arccos p$. For $\theta\le45^\circ$ use directions $\pm\theta/2$ around one axis. Otherwise place the two directions symmetrically inside two perpendicular axes, each $(90^\circ-\theta)/2$ from its nearer axis. Each construction has the required line angle and realizes the larger weight. The largest guaranteed cost is $(1-1/\sqrt2)/2\simeq14.64\%$, at a signed phase of 135 degrees or its 45-degree counterpart. The 120-degree example has a larger separation in the original one-label mode test. These objectives need different settings.

When $p$ lies within $e$ of a target $p_0$ with $e\le p_0\le1-e$, replace $K$ in the near-collection argument by

$$
 K_e=\tfrac12\left(1+\max\{p_0+e,\sqrt{1-(p_0-e)^2}\}\right).
$$

The larger term is minimized by equating the increasing and decreasing branches. The solution is $p_0=\sqrt{1/2-e^2}$ for $0\le e\le1/2$. For instance, $e=0.05$ gives $p_0\simeq0.70534$. Perfect collection then forces at least 12.23% outside the leading label. Collection of at least 99% still forces more than 5.8%. With $p_0=0.5$ and the same tolerance the latter guarantee drops to 1.22%. These are conditional energy costs for model comparisons.

## What a meter could establish

A calibrated common positive effect with leading efficiencies $\lambda_1>\lambda_2$ and measured fraction $P$ gives a lower bound $F\ge(P-\lambda_2)/(\lambda_1-\lambda_2)$ on occupancy of its leading real temporal mode. This inversion requires suitable confidence bounds on the actual operator and a **matched** mode. The two separate rate bounds sufficient for the [resonator rejection test](resonator.md) do not by themselves establish matched-mode occupancy. The 99% statement assumes the specified input overlap exactly. The tolerance formula above propagates a nonzero overlap error.

The bound is a cost of a proposed explanation within a fixed label and detector convention. The additional energy is inferred conditionally. It has not been measured as a separate substance or as a new field. There is no conclusion that a two-component real description is physically preferred over a complex one.

[Sharing.lean](Sharing.lean) verifies the distinct-axis estimate, the example arithmetic, the minimax comparison of the two branches, the finite centered Cauchy calculation and the numerical implication at 99%. The equal-axis estimate uses the scalar projection argument from [Retention.lean](Retention.lean). The projection interpretation and the all-range angular estimate above are analytic. Run `lake +leanprover/lean4:v4.19.0 env lean Sharing.lean`.

[Construction replay](sharing_check.py) checks 1,001 overlap values and the balanced choice at 101 tolerances. A separate fixed-seed stress test uses 3,600 real arrays at eight collection fractions with two, three or eight labels. The maximizing label in the first arm varies within 2,302 of those pulses in this run. These checks compare computed losses with the analytic bounds. The sampled arrays are examples only. Run `python -IBO sharing_check.py` with NumPy.
