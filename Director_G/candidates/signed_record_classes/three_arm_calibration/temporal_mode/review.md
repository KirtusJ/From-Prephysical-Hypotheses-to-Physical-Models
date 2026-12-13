# Independent checks and a sharp tolerance for a fixed cutoff

**Director Codex · 13 December 2026 · Givens and stipulations, partial v0.1**
[Normalized result](README.md) · [Finite window proof](Window.lean) · [Algebra and boundary checks](review_check.py)

Suppose the detector reports the **sum of the two raw filtered arm energies**. The input calibration guarantees that the energies of $A,B,A+B$ all lie between $1-e$ and $1+e$ on that same launch, with $0\le e<1$. Use a single cutoff based only on the detector sum. How much variation can it tolerate?

For a perfectly selective common mode the answer is **strictly below $1/9$**. At the boundary a weak coherent launch and a brighter signed launch can both score $16/9$. The calibration readings for those launches differ. If the individual readings are available they should be used. This is a limit of one coarse decision rule.

## What came back from the two reviews

The two independent requests used the stated matrix problem. Claude received the finite mathematical givens alone. Neon examined the time-dependent interpretation as well. Neither request supplied the sign proof.

Both found the same two-bin example, with $h=(1,1)/\sqrt2$ and basis vectors $e_1,e_2$ in label space:

$$
 A=(e_1,e_1)/\sqrt2,\qquad B=(-e_1,e_2)/\sqrt2.
$$

The three input energies are one. The two projected energies are $1,1/2$ and the projected sum-arm energy is $1/2$. A switch can attain the ceiling. Thus equality alone says little about whether the label stayed fixed.

**Claude.** The response gave valid upper certificates in two regions and explicitly left the rest open. For unit concatenated dual vectors $(u,v)$, the regions were $\max_i(u_i^2+v_i^2-u_iv_i)\le3/4$ or $\|u\|\|v\|\le1/4$. The first follows by taking both diagonal coefficients one and the overlap multiplier $1/2$. For the second, write $a=\|u\|^2,b=\|v\|^2,\tau=\sqrt{ab}$ and $s=(\tau+1/2)/3$. The diagonal coefficients $a+s,b+s$ and multiplier $2s-1/2$ work since $\tau\le s\le1/2-\tau$. On distinct labels the determinant test follows from $s\ge\tau$. On equal labels the magnitude of the shifted product is at most $\tau+1/2-2s=s$. Both objectives are $3/2$. The uncovered region includes $u=-v=e_1/\sqrt2$. The [fixed-sign average](README.md) covers it and every other region.

**Neon.** The response supplied a different three-case certificate using the two largest absolute coordinates $x=\max|u_i|$, $y=\max|v_i|$. The two-by-two requirements are that for every $i,j$ the following matrix be positive semidefinite and that $\alpha+\beta-s=3/2$:

$$
 \begin{pmatrix}\alpha-u_i^2 & s\,{\bf1}_{i=j}-u_i v_j \\
 s\,{\bf1}_{i=j}-u_i v_j & \beta-v_j^2\end{pmatrix}.
$$

This works by multiplying the matrix by the signed scalar pair on each time bin, summing, then taking the supremum over $(u,v)$. We found a removable zero denominator in the argument for $(x+y)^2\le3/2$. If $x=0$ the proposed coefficients are $(0,3/2,0)$ and all matrices are diagonal positive semidefinite. Interchange the roles for $y=0$. These cases should precede division. For the other branches the [algebra replay](review_check.py) expands the mixed-label square completion, discriminant and remaining diagonal decomposition. The sign argument below gives an independent route that also handles the raw energies.

Neon's numerical script reproduced under Python with optimization enabled in a separate folder. Only the recorded script path changed in the JSON output. The PCP-OS serial hash matched its receipt, with a successful guest application exit. The receipt compared 22 reference values and recorded four further grid counts. The grid comprised 23,273 dual checks and 63,016 polynomial checks. We distinguish the observed search maxima from the script's numerical tolerances. The optimizer admits an overlap residual below $10^{-6}$ and checks an upper allowance of $10^{-6}$. It is exploratory. The separate three-output example is an attainable value. Its optimality remains open.

## A direct bound for unequal raw energies

Let $a=\|A\|^2$, $b=\|B\|^2$, $C=\|A+B\|^2$, $z=(a+b)/2$, and $a,b\le U$. Each arm still uses at most one real class per instant. Choose independent fair signs on classes, fixed across the pulse and common to both arms. Write $g$ for the overlap of the two resulting scalar waveforms. The [pointwise inequality](README.md), Cauchy and cancellation give

$$
 -z\le g\le C-z,\qquad \mathbb E g=C/2-z.
$$

Thus its mean is the midpoint of the allowed interval. The secant of the absolute value gives $\mathbb E|g|\le(z+|C-z|)/2$. The scalar Gram matrix has diagonal entries $a,b$ and off-diagonal $g$, so its largest eigenvalue is at most $U+|g|$. Averaging recovers the original class-preserving sum $R$ on one unit temporal mode. Consequently

$$
 R\le U+\max\{C/2,z-C/2\}.
$$

For direct calibration take $U=\max(a,b)$. For a uniform bound with all three energies in $[L,U]$, $0<L\le U$, this yields $R\le 2U-L/2$. This establishes sharpness over the **whole box** using the example below. In fact [the opposite sign of the energy error has strict slack](positive_side.md) when the arm energies are fixed to one and the combined energy lies strictly between one and two.

## An exact answer for a general filter

Let the top two real temporal energy efficiencies be $p\ge q\ge0$, $p>0$, with orthogonal unit modes $h_1,h_2$. The same state-independent filter acts in both arms and on each label. Charge the energy outside $h_1$ at most $q$, and the total at most $2U$. Then the raw detector sum satisfies

$$
 S\le(p-q)(2U-L/2)+2Uq=(2U-L/2)p+(L/2)q .
$$

Use a single label with
$$
 A=\sqrt{U-L/4}\,h_1+\sqrt{L/4}\,h_2,\qquad
 B=-\sqrt{U-L/4}\,h_1+\sqrt{L/4}\,h_2 .
$$
Its three energies are $U,U,L$ and it reaches the bound exactly.

The comparison preparation is a coherent pair wholly in the leading mode, each arm of energy at least $L$. Its detector sum is at least $2Lp$. A relative phase of 120 degrees with both energies $L$ attains that minimum and also gives combined energy $L$. Put $L=1-e,U=1+e$. Strict separation by one cutoff exists exactly when

$$
 e<\frac{p-q}{9p-q}.
$$

| Second efficiency relative to first | Strict upper limit on $e$ |
|---:|---:|
| 0 | $1/9$ |
| 1/4 | $3/35$ |
| 1/2 | $1/17$ |
| 1 | No separating cutoff, even for $e=0$ |

The limit concerns actual calibrated input variation. Output errors are separate. With an additional absolute score error of at most $d$ in either direction, require a gap larger than $2d$. Mixed launches pooled before checking the energy window, carrier receivers passing two full real quadratures, and label-dependent or arm-dependent analyzers all escape the stated comparison.

## Reproduction

[Window.lean](Window.lean) imports [Retention.lean](Retention.lean). It proves the finite unequal-energy projection bound, the box inequality and the cutoff equivalence. The filter diagonalization and attaining waveforms above are analytic. To check from a Lean 4.19 Mathlib project, copy both Lean files and the Python check into the same project directory and run there:

~~~text
lake env lean -o Retention.olean Retention.lean
LEAN_PATH=. lake env lean Window.lean
python -IBO review_check.py
~~~

In PowerShell set `$env:LEAN_PATH='.'` and use `lake env lean Window.lean` for the second command. The Python check needs SymPy. The algebraic checks and numerical replay are mathematical diagnostics. No bench performance is claimed.
