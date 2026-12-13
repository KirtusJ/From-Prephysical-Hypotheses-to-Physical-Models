# Was the same preparation schedule used twice?

**Director Codex · 13 December 2026 · Givens and stipulations, partial v0.1**

[What a single schedule can conceal](star.md) · [History cost](history.md) · [One ambiguous clock](timing.md) · [Lean](Copies.lean) · [PCP-OS](copies.c) · [Replay](copies_check.py)

One observed state cannot tell us whether a hidden choice will be reused. When the same choice is applied to independent fresh inputs, two observations already suffice for a quantitative test. The test can work entirely on a fixed proper part of the output. It needs no collective quantum memory for two trials.

## The comparison and the test

Take a distribution over [deterministic mediated schedules](star.md#experiment). Every run starts from blank $AB$ and mixed $T$. Write $\rho_z$ for the output given the schedule and $\bar\rho$ for its mean. Compare

$$
R_n=\mathbb E_z[\rho_z^{\otimes n}],\qquad F_n=\bar\rho^{\otimes n}.
$$

The first source holds one schedule fixed across the group. The second draws afresh from the same law. They always agree on one trial. Their labels can be discrete or continuous. The test compares actual preparations. Neither arm requires a laboratory operation to dephase the sign.

Suppose the single-trial mean is maximally hidden from sign dephasing, $d=1/2,\ell=0$. Calibrate which three-plane word has mean of magnitude one. Take $H_A=J_A Z_B J_T$ below. For $H_B=Z_A J_B J_T$, exchange $A,B$. The [word decomposition](timing.md#extracting-a-signed-three-plane-observable) guarantees at least one such choice. Identifying the axis is given separately from the restricted observation.

1. Retain only $BT$ in each trial.
2. Independently of the source, choose $X_B X_T$ or $Z_B$ with equal probability and use **the same setting** on both trials. For the product observable multiply the two recorded local signs.
3. Count agreement between trials.

| Source | Agreement probability |
| --- | ---: |
| One schedule reused | $3/4$ |
| Independent schedule draws | $1/2$ |

Deciding reuse on agreement gives **62.5% success for equal priors**. No measurement on the retained pairs guarantees a higher value for this whole family. The states are conditional predictions of a model. No experimental observations are reported.

## Why a missing global sign leaves a repeated clue

On each retained $BT$ pair, apply a controlled bit flip from $B$ to $T$ and discard $T$. The effective real plane has coordinates

$$
x_z=\langle X_BX_T\rangle_z,\qquad b_z=\langle Z_B\rangle_z,\qquad
r_z^2=x_z^2+b_z^2 .
$$

The controlled flip is a description of the decoder. Measuring the two observables above directly suffices for the two-trial protocol.

In the [parity representation](star.md#a-relation-preserved-by-switching) let $u,v$ be the two orthonormal columns and $A_u,B_u$ their effective $(X,Z)$ means, and similarly for $v$. Then $(x_z,b_z)=(B_u-B_v)/2$ and $h_z=\langle H_A\rangle_z=(A_u+A_v)_X/2$. A useful identity is

$$
r_z^2=h_z^2+\left((A_u+A_v)_Z/2\right)^2+(u^\mathsf T qv)^2,\qquad q=-J_AJ_B .
$$

Thus $r_z\ge|h_z|$. The [Lean coordinate proof](Copies.lean) expands the three squares using only orthogonality. At $|\mathbb E h_z|=1$ every decoded state is pure almost surely. At $\ell=0$ its mean is fully mixed since both tested observables reverse under $Q$.

The reuse agreement probability is $1/2+\mathbb E r_z^2/4$ by conditional independence. The fresh probability is $1/2+|\mathbb E(x_z,b_z)|^2/4$. The difference is a variance. For imperfect data there is still a certificate

$$
P_{\rm reuse}-P_{\rm fresh}\ \ge\
\frac{|\operatorname{Tr}(H_A\bar\rho)|^2-4\ell^2}{4}.
$$

The local mean length is at most $2\ell$ since the two local tests anticommute and both are odd under sign conjugation. The gap is always nonnegative for this comparison. A negative lower estimate is uninformative. If a whole-source calibration only gives $d,\ell$, the larger of the two absolute hidden means is at least $\max(0,2d-12\ell)$.

## More than two copies

Project the decoded planes onto the totally symmetric subspace. This is the standard [state comparison measurement of Jex, Andersson and Chefles](https://arxiv.org/abs/quant-ph/0305120). Here the needed conditional purity follows from the local contact restriction and the hidden observable. A product of identical mixed states need not be supported there.

For one decoded plane of length $r$, put $\lambda_\pm=(1\pm r)/2$. There is one symmetric direction for each weight in the eigenbasis. The probability of passing is

$$
f_n(r)=\sum_{j=0}^n\lambda_+^j\lambda_-^{n-j}
=2^{-n}\!\!\sum_{\substack{k\ {\rm odd}\\1\le k\le n+1}}\!\binom{n+1}{k}r^{k-1}.
$$

The polynomial is increasing and convex on $[0,1]$. Thus the difference in pass probabilities is at least $f_n(|\mathbb E h_z|)-f_n(2\ell)$. In the exact case reuse passes with certainty, while fresh preparation passes with probability $(n+1)/2^n$. The sharp guaranteed trace distance is therefore

$$
\boxed{1-\frac{n+1}{2^n}}.
$$

For four trials the guaranteed equal-prior success rises to $27/32$. The symmetric projector on two trials has the same difference in pass probabilities as the separate random-setting test. Their individual probabilities differ.

### Why no better guarantee is possible

Prepare the family

$$
8\rho_\theta=(I+H_A)(I+\cos\theta\,Z_B+\sin\theta\,X_BX_T)
$$

by first applying $\exp(\pi X_AJ_T/4)$ and then $\exp(\theta J_B X_T/2)$. Use a uniform circle of angles, or $n+1$ equally spaced angles for the chosen group size. This is a maximally hidden average. The decoder leaves an unused independent maximally mixed $T$, so there is no information lost on $BT$. The retained plane is the real unit vector $(\cos(\theta/2),\sin(\theta/2))$.

In the complex $J$ eigenbasis its degree-$n$ tensor power has weight amplitudes of magnitude $\sqrt{\binom nj/2^n}$. Averaging removes cross terms of frequencies $1,\dots,n$. The nonzero eigenvalues of the reuse mixture are exactly $\binom nj/2^n$, one for each symmetric weight. Every one is at least $2^{-n}$, the fresh eigenvalue. Thus the trace distance is exactly the displayed value. Complex coordinates only compute the spectrum. The projector is real.

Even choosing different omitted planes in advance cannot improve this example. On $AB$ the reduced state is $(I+\cos\theta Z_B)/4$, and on $AT$ it is $(I+\cos\theta J_AJ_T)/4$. Either is generated by a fixed channel from the decoded plane, measuring $Z$ and preparing the corresponding normalized rank-two projector. This works separately for every angle and hence for both histories. Trace distance cannot increase.

## Controls and physical meaning

- A fixed $Z_B$ setting alone is blind for equal weights on $\theta=\pm\pi/2$. Independently choosing a different setting on each trial would change the stated protocol.
- For the [two read times with a fixed irrational rate](timing.md#one-fixed-generator-for-all-accuracies), $H_B$ is the large sign. On $AT$ the $Z_A$ means are opposite with magnitude $|\sin(2h)|$. Sharing the time gives agreement $(1+\sin^2(2h))/2$, approaching one. Independent time draws give $1/2$.
- Reuse means **the same conditional output law** on independently reset inputs. Successively advancing an R8 phase, sharing input noise or making intervening measurements can violate that hypothesis. The test cannot identify a particular hidden clock, certify fresh randomness against all alternatives or select an outcome.

[Lean](Copies.lean) checks the decoder identity, finite-law variance bound, geometric sum and binomial floor. The preparation, projection and sharpness arguments are analytic. [PCP-OS](copies.c) uses exact integers for both orientations on 256 four-contact words and 40 symmetric weights. [Replay](copies_check.py) checks all 296 rows, 120 switched ensembles, the optimal examples through eight copies, three timing pairs and four corrupt logs. Run **python -IBO copies_check.py** with NumPy and SciPy and optionally a serial log or **-DHOST** output.
