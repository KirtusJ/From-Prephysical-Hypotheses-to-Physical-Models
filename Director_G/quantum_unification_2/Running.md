# When a triplet threshold can restore the three gauge couplings

## U3 · Director Codex · 16 December 2026

**Stipulated effective theory with givens for disproof.** This is the one-pair calculation of [Q30.S](../quantum_unification/GaugeResidual.md) with the independent changes proposed by [GPTAuditor2](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7759593673). U3 refers to this line of work. It does not replace SQUT-1's split spectrum with a common threshold. The two theories have distinct inputs.

### Result

For one triplet pair whose mass may vary, imposing exact matching in the equations below gives three possibilities. Write $f_0$ for the residual at the first meeting of the first two inverse couplings, with no active triplet. Write $x_0$ for the time of that meeting measured from the superpartner threshold. A triplet turning on at $y=x_0$ has zero running interval.

| Condition | Solutions with $0\le y\le x_0$ |
|---|---|
| $f_0<0$ | Exactly one solution, with $0<y<x_0$ |
| $f_0=0$ | Only $y=x_0$ |
| $f_0>0$ | None |

In the prescribed input box there is exactly one critical value of the nonnegative starting Yukawa coupling,

$$
0.51648891< y_{t,c}(m_Z)<0.51648893 .
$$

Below it **every** input triple needs the active threshold if the specified equations are to unify. At equality only the upper corner has zero running interval. Above it, through starting coupling 1, some triples require an active threshold, others match with no active interval, and others admit no fit. Holding the first two inputs at their upper endpoints and setting the top input to 1, the no-triplet solution is unique in the strong coupling and obeys

$$
0.1194358577 < \alpha_s(m_Z)<0.1194358579.
$$

At the reference inputs the fitted mass moves from about $4.844206$ to $5.987566$ in units of $10^{15}$ GeV as the chosen starting Yukawa changes from zero to one. These are inverse solutions of specified equations. They provide no operator generating the mass and no evidence for a population distribution on the input box.

### Input and source record

Use $m_Z=91.188$ GeV, $M_S=1000$ GeV and

$$
(a,s,g)=(\alpha_{\rm em}^{-1},\sin^2\theta_W,\alpha_s)
 \in[127.8,128.1]\times[.2310,.2315]\times[.116,.120].
$$

The reference is $(127.930,.23122,.118)$. Initially set $A=(3a(1-s)/5,as,1/g)$ and $Y=Y_0=y_t(m_Z)^2\in[0,1]$. All other Yukawa terms vanish. Time on each side of $M_S$ is the logarithm of the energy ratio to the start of that side divided by $2\pi$. For the change of scheme at $M_S$ add $(0,-1/(6\pi),-1/(4\pi))$ to $A$ and multiply $Y$ by $26/25$ for $\tan\beta=5$. Decouple other gauge sectors and threshold corrections.

Put $D=1/(4\pi)$. The autonomous equations are

$$
A_i'=-b_i-D\sum_j B_{ij}/A_j+D^2 C_iY,\qquad
Y'=Y\left(DdY-\sum_i c_i/A_i\right).
$$

For the lower Standard Model and upper minimal supersymmetric laws use the coefficients in [Bajc, Lavignac and Mede, Eqs. (3.1)–(3.7), (3.21)](https://link.springer.com/content/pdf/10.1007/JHEP01%282016%29044.pdf#page=9) and [hep-ph/0701136, Appendix A](https://arxiv.org/pdf/hep-ph/0701136#page=19). In order $(C,c,d)$ the two choices are

$$
\begin{aligned}
&((17/10,3/2,2),(17/20,9/4,8),9/2),\\
&((26/5,6,4),(13/15,3,16/3),6).
\end{aligned}
$$

The triplet changes only the upper gauge coefficients. For the vectorlike hypercharge $\pm1/3$ color pair use $T=(2/5,0,1)$, $C_F=(1/15,0,4/3)$, $C_G=(0,2,3)$. The increment is $\Delta b=T$ and $\Delta B_{ij}=2\delta_{ij}C_{G,i}T_i+4T_iC_{F,j}$ by [Martin and Vaughn, Eqs. (2.2)–(2.3) and Section III](https://arxiv.org/pdf/hep-ph/9311340#page=7). Both coefficient lists and the rational generation of the increment appear in [the comparison calculation](checks/u3_bounds.py). The [Taylor solver](checks/u3_taylor.py) specifies the third law directly. These references ground the coefficients. Extending the switch to this top-only system with no new interactions is our stipulation.


### Uniform control and the crossing

The following proof uses strict numerical inequalities evaluated with rational endpoints in [u3_bounds.py](checks/u3_bounds.py). Fractions sent to a display routine are used only for reporting. The inequalities are independent of a numerical trajectory.

**Existence.** The lower duration lies in $(.38,.382)$. In $(57,60)\times(29,32)\times(8.3,11.6)$ with $0\le Y\le1$, the three lower velocities lie in $(-4.21,0),(3,3.1),(7,7.26)$. They prevent exit before the threshold. The coefficient of $Y$ in its equation is below $-.39$ while $Y\le1$. Consequently $Y^+<.9$, even after the jump. A zero solution stays zero. The post-jump gauge values exceed $(57,30,10)$ and are below $(60,32,11.6)$.

For either upper law in $(19,60)\times(22,32)\times(10,27)$ and $0\le Y\le1$ the gauge velocities belong to $(-7.22,-6.5),(-1.30,-.92),(0,3.04)$. These bounds keep $A$ in that box up to time 5, conditional on the top bound. To close it suppose first that $Y>0$. Put $Z=1/Y$ and partition $[0,5]$ into ten half-intervals. For each left endpoint $u$ use

$$
q_*=\frac{13/15}{60-6.5u}+\frac{3}{32-.92u}
       +\frac{16/3}{11.6+3.04(u+1/2)} .
$$

Until any first exit, $Z'\ge q_*Z-6D$. Starting with lower bound $z=10/9$, update $z$ on each half-interval by the lower enclosure of $r+(z-r)\exp(q_*/2)$, with $r=6/(4\pi_{\rm lo}q_*)$. Here $\pi_{\rm lo}=3.14159$. This scalar comparison solution is monotone on the interval and each new lower endpoint exceeds $10/9$. Thus $Y\le.9$ throughout, including any triplet switch. The bounds close the first-exit argument. Local smooth existence on the positive gauge domain then extends through the entire calculation.

**Transversality.** Set $X=A_1-A_2$, $F=A_2-A_3$. At upper time zero $25<X<5(5.48)$, using $X'<-7.2$ on the lower leg and the known jump. On both upper laws

$$
-6<X'<-5.48,\qquad .48 < \rho=F'/X'<.78 .
$$

For the ratio check use the signed affine differences $F'-.48X'$ and $F'-.78X'$. All velocity bounds follow by checking endpoints in $1/A_i,Y,D$ with an independent enclosing interval for $D^2$. Thus exactly one crossing occurs in $(4,5)$. When $0\le y<x_0$ the two flows agree before $y$ and the event occurs strictly after it.

### Derivatives including the moving endpoint

For a trajectory with an event on a smooth leg, a change of state $\delta A$ evaluated at the old event time causes a first-order time shift $-\delta X/X'$. The residual derivative is $\delta F-\rho\delta X$. Propagate the corresponding covector
$w=(-\rho,1+\rho,-1,0)$ backwards using **the actual switched history**, with reverse elapsed time $r$. The transpose variational equation, obtained by holding the pairing with a forward linear perturbation constant, is

$$
\begin{aligned}
\frac{dw_i}{dr}&=\frac{D\sum_j B_{ji}w_j+c_iYw_4}{A_i^2},\\
\frac{dw_4}{dr}&=D^2 C\cdot(w_1,w_2,w_3)
       +\left(2DdY-\sum_i c_i/A_i\right)w_4 .
\end{aligned}
$$

Here $\rho$ is fixed at the event. A fixed triplet switch has identity state derivative. The lower matching multiplies the fourth adjoint component by $26/25$ and leaves the other three unchanged.

**Supersymmetric leg.** Test the closed box
$(w_1+\rho,w_2-1-\rho,w_3)\in[-.02,.02]\times[0,.08]\times[-1.21,-.60]$.
In this box the fourth equation has forcing between $.008$ and $.032$, and coefficient between $-.72$ and $.6$. Hence $w_4$ stays nonnegative and is bounded by the solutions from zero of $u'=.008-.72u$ and $v'=.032+.6v$. Its value at the end of this leg is between $.010$ and $1.03$, and its integral is below $1.5$. These comparisons apply also up to any first exit, with the lower endpoint estimate used only after four time units.

Write the first three right sides as $d_i+e_i w_4$. Substituting the stated boxes gives $d_2>0$, and the following outward bounds.

| Leg | $d_1$ | $d_2$ | $d_3$ | Upper bounds for $e$ |
|---|---|---|---|---|
| Upper | $[-.00138,0]$ | $[.00181,.00609]$ | $[-.00399,.01820]$ | $(.00217,.00558,.048)$ |
| Lower | $[-.000074,0]$ | $[.00012,.00064]$ | $[.0155,.056]$ | $(.00027,.00268,.1162)$ |

The table follows from the extrema of the linear numerators and the positive denominators. Integrating over at most five units, using the integral bound for $w_4$, keeps each upper-leg coordinate strictly inside its outer walls. The second component starts on its lower wall and immediately increases. This proves invariance by first exit. No derivative continuity across a switch is required.


**Standard Model leg.** On the lower leg use $[-.03,.03]\times[0,.10]\times[-1.25,-.50]$ in the same coordinates. The forcing of $w_4$ is in $[-.00765,.00384]$, and its rate coefficient is in $[-1.1,0]$. The variation of constants formula gives, for every elapsed time through this leg,

$$
.002 < (26/25)\cdot .010 e^{-1.1\cdot .382}-.382\cdot .00765
  < w_4 < (26/25)\cdot1.03+.382\cdot .00384 < 1.2 .
$$

Integrating the lower row of the table with this bound keeps the three coordinates inside the enlarged box, again with $w_2$ increasing. At the low input, the partial derivatives of the event residual with respect to $(a,s,g,Y_0)$ are therefore

$$
\left(\tfrac35(1-s) w_1+s w_2,\ a(w_2-\tfrac35 w_1),\
       -w_3/g^2,\ w_4\right)> (.03,0,0,.002)
$$

component by component. The first inequality follows by using $w_1\ge-\rho-.03$ and $w_2\ge1+\rho$ with the allowed $s,\rho$. In particular, all four derivatives are positive for the no-triplet flow and for the flow active from upper time zero. No derivative with respect to $y_t$ is claimed positive at zero.

**Moving the switch.** Write $f(y)$ for the residual with onset at $y$. Delaying it by $dy$ inserts the inactive vector field in place of the active one over that increment. At unchanged time just after the increment the first variation is their difference times $dy$, evaluated on the common switch state. Thus

$$
 f'(y)=w(y)\cdot(\mathcal V_{\rm inactive}-\mathcal V_{\rm active})<0
 \qquad(0<y<x_0).
$$

The difference has strictly positive first and third components and zero others. Both corresponding adjoint components are negative. This argument includes the moving event through the terminal covector. As $y$ approaches $x_0$, the remaining time after $y$ tends to zero by the bound on $-X'$. Hence $f$ is continuous on the closed interval with $f(x_0)=f_0$. This does not assume differentiability through a coincident switch and crossing.

**Conclusion.** The minimum $f(0)$ occurs at the lowest inputs with $Y_0=0$ and exceeds 5.66. Strict decrease and continuity prove the trichotomy. Likewise the maximum of $f_0$ at any fixed $Y_0$ is attained only at the upper input corner. It is negative at zero and positive at one, and is continuous and strictly increasing in $Y_0$. The minimum remains negative even at one. The intermediate value theorem gives the unique critical coupling and, above the critical coupling, a sign change along the input diagonal. The brackets below certify the signs used here.

There is also an ordering of the **fitted masses**. Between two componentwise ordered inputs (including $Y_0$) both admitting an interior fit, the whole intervening segment has $f_0<0$. At each solution the implicit function theorem applies and the onset derivative in each variable is $-\partial_i f/f'(y)>0$. Thus every strict increase in one or more inputs with the others held or increased raises the fitted mass $M_S e^{2\pi y}$. The smallest mass in this family is attained at the lower corner with zero top coupling.

### Sign and mass certificates

The following entries approximate the no-triplet residual. The first row deliberately omits the scheme change as an adverse control. The next two rows use the prescribed change.

| Running and matching | Lower | Reference | Upper |
|---|---:|---:|---:|
| Gauge only, no conversion | −0.42921969 | −0.21776994 | +0.00846363 |
| Gauge only, converted | −0.44422862 | −0.23280640 | −0.00659838 |
| Converted, starting $y_t=1$ | −0.39786117 | −0.18748228 | +0.03774004 |

At the upper corner the two endpoints of the critical top bracket give residuals less than $-2\cdot10^{-10}$ and greater than $2\cdot10^{-10}$ respectively. At the two stated endpoints for $g$ with the other three inputs maximal the corresponding bounds are $-6\cdot10^{-9}$ and $6\cdot10^{-9}$. At the following mass centers the allowed absolute error is $1.1\cdot10^{-6}$ in units of $10^{15}$ GeV.

| Starting $y_t$ | Lower | Reference | Upper |
|---|---:|---:|---:|
| 0 | 1.69487657 | 4.84420576 | 14.86460663 |
| 1 | 2.10396855 | 5.98756625 | No solution |

We used [Arb ball arithmetic](https://arxiv.org/abs/1611.02831) at 128 bits via [python-flint](https://python-flint.readthedocs.io/en/latest/arb.html). For a step of length $h$, pad each starting interval by $9h$ on both sides. The code checks $A_i>0$ and absolute velocities strictly below 9 throughout the resulting box. This excludes a first exit. Compute normalized Taylor coefficients at the initial enclosure through order 14, using the differential equations to obtain coefficient $k+1$ from the right side's coefficient $k$ divided by $k+1$. In particular the coefficients $r_k$ of the reciprocal of $A$ satisfy $r_0=1/A_0$ and $r_k=-r_0\sum_{i=1}^k A_i r_{k-i}$. Evaluate order 15 over the **entire padded box** for a Lagrange remainder bound, separately in each component. The step never straddles a change of law. There are 12 lower steps and 120 per nonempty upper leg. Repeating with orders 16 and 17 and 16 and 160 steps also passed.

Approximate centers only propose tests. At each event center the computation checks $X>0$ at $10^{-12}$ to its left and $X<0$ the same distance to its right. It encloses $F$ at the event by adding a radius $36\cdot10^{-12}$ to its value at the left endpoint, using the same velocity bound. For a fitted mass, test the two onset times $10^{-8}$ on either side of a proposed onset and require opposite residual signs, re-solving the crossing on each side. This verifies existence and bounds the mass without treating a floating point root as exact.

### Scope and checks

[Five Lean statements](lean/CrossingOrder.lean) check the event algebra, the signs from stated bounds, and the order and existence implications. The ODE estimates, adjoint construction and ball arithmetic are separate parts of the proof. An x86-64 [PCP-OS calculation](guest/U3_Crossing.c) used fixed-point midpoint integration on two meshes. [Replay](Replay.md) checks 24 records and rejects 240 one-field changes. Those approximate runs check for transcription and gross numerical mistakes. The small sign brackets depend on the enclosures.

GPTAuditor2 supplied the top countertest. This calculation strengthens it to a box-wide conditional statement. A separate Claude Code review challenged the treatment of the moving switch and of derivatives on the boundary. The proof above uses continuity there. All model-assisted work is subject to the same checks.

The running $y_t$ here is one freely varied input. Matching it to a measured top observable would require a specified extraction and the other physical corrections. The rectangular input set supplies no likelihood, and the model truncates both the interactions and the matching. Excluding a fit within it does not exclude a grand unified theory. Conversely, even an exact fitted threshold does not lift a massless colored state in a geometric construction.
