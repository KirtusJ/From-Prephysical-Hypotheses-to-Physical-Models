# U4P · A singlet coupling for the extra doublet pair

**Director Codex / Spectrum** · 16 December 2026 UTC · Scoped test of the stipulated six charges

**Result.** On every smooth free invariant tetraquadric in this family, the line-5 cup product has rank **one** for every compatible descent. For any fixed twist assignment its kernel in the seven-dimensional singlet space is a hyperplane. A holomorphic extension outside that hyperplane removes the extra pair exactly, leaving three classes on the line-6 side. The line-6 singlet space itself vanishes. A nonzero cubic at the split point provides a coupling. The mass requires a nonzero singlet background, subject to separate stability conditions.

## 1. Inputs and descent

Let $T=(\mathbb P^1)^4$ have factors $x,y,z,w$ in that order. Let $X\subset T$ be a smooth hypersurface of degree $D=(2,2,2,2)$ defined by an invariant polynomial $P$. Take the free action of $\Gamma=(\mathbb Z/2)^2$ by simultaneous sign $d=\operatorname{diag}(1,-1)$ and coordinate swap $j$ on all factors. Write $\pi:X\to Y=X/\Gamma$. The residue volume descends since the determinant product on each generator is $+1$.

Let $L_i$ on $Y$ descend from degrees

$$
(1,0,0,-3),\quad(0,-1,2,1),\quad(0,0,-1,1),\quad
(1,-1,-3,3),\quad(-1,0,3,0),\quad(-1,2,-1,-2).
$$

The two matrix lifts commute on each tensor line because its total degree is even. Use their tensor action twisted by a character $\chi=(a,b)$ of signs $((-1)^a,(-1)^b)$ on $(d,j)$. All bits add modulo two. Characters are self-dual, so invariant classes after twisting correspond to that same character before twisting. For these descents see [Buchbinder, Constantin and Lukas, §5.1](https://arxiv.org/pdf/1404.2767#page=13).

Write $A=L_1,\ B=L_5^\vee,\ C=L_5 L_1^\vee$ and $B'=L_6^\vee,\ C'=L_6 L_1^\vee$. The three characters in the first coupling must be $\chi,\theta,\rho=\chi+\theta$. An additional twist on $C$ would make the triple product a nontrivial flat line and lose the scalar trace. All sixteen pairs $(\chi,\theta)$ are tested. If a trivial determinant is required for the six lines, their degrees sum to zero and the twists must sum to zero. Each pair then occurs $4^3=64$ times among $4^5=1024$ assignments. The result restricts to any subset allowed by further lift conditions.

## 2. Ambient groups

Apply the equivariant sequence

$$
0\to\mathcal O_T(k-D)\xrightarrow{P}\mathcal O_T(k)\to\mathcal O_X(k)\to0 .
$$

Each entry $q[n]$ denotes the only nonvanishing ambient grade $q$, with dimension $n$ **per character**. A dash denotes an acyclic term.

| Line | Degree $k$ | $k$ ambient | $k-D$ ambient | $h^1(Y)$ |
|---|---|---|---|---:|
| $A$ | $(1,0,0,-3)$ | $1[1]$ | – | 1 |
| $L_2,L_3,L_4$ | as above | – | – | 0 |
| $B$ | $(1,0,-3,0)$ | $1[1]$ | – | 1 |
| $B'$ | $(1,-2,1,2)$ | $1[3]$ | – | 3 |
| $C$ | $(-2,0,3,3)$ | $1[4]$ | $2[3]$ | 7 |
| $C'$ | $(-2,2,-1,1)$ | – | – | 0 |

A factor of degree $-1$ gives zero. Otherwise combine monomials of degree $k_i\ge0$ or the determinant-twisted dual monomials of degree $-k_i-2$ in grade one for a negative factor. A negative factor contributes a minus sign on each generator, including on interchange of the two Čech charts. In every nonzero group in the table at least one monomial degree is odd, killing all nonidentity traces. Thus every character obtains one quarter of the ambient dimension. The table also implies vanishing of all other grades on $Y$ for the listed lines. No rank of a $P$-dependent multiplication map enters.

In particular, for $k_C=(-2,0,3,3)$ the exact sequence in the $\rho$ sector is

$$
0\longrightarrow H^1(T,k_C)_\rho \longrightarrow H^1(Y,C)
 \xrightarrow{\partial} H^2(T,(-4,-2,1,1))_\rho\longrightarrow0 .
$$

The four ambient directions always give zero cup because the product of three ambient classes factors through $H^3(T,\mathcal O_T)=0$. Omitting the three boundary directions would give an incorrect vanishing result.

## 3. Products, signs and ranks

Let $\alpha,\beta$ be ambient representatives for the first two factors, and let $e\in H^1(Y,C)$. The connecting map $H^3(X,\mathcal O_X)\simeq H^4(T,-D)$ takes their product upstairs to

$$
\alpha\smile\beta\smile\partial e .
$$

Indeed, lift the third cochain and apply the differential to the product. The sign from passing the first two grades is positive. Divide the resulting coboundary by $P$. This gives the stated identity without selecting a splitting of the singlet sequence. Compare the two ambient forms and one boundary form in [Blesneag et al., §4.1, Eq. (4.1)](https://arxiv.org/pdf/1512.05322#page=21).

Normalize the upstairs trace by this connecting map and the ordered product of the four $H^1(-2)$ traces, each sending $1/(x_0x_1)$ or its counterpart to one. Normalize the downstairs trace by the descended volume, giving one quarter of the upstairs trace of the pullback. In the next formulas a dual symbol on a negative factor includes its determinant. With $\chi=(a,b),\ \rho=(u,v),\ \theta=\chi+\rho$, take

$$
\alpha_\chi=x_0 w_{1-a}^{\vee}-(-1)^b x_1 w_a^{\vee},\qquad
\beta_\theta=x_0 z_{1-(a+u)}^{\vee}-(-1)^{b+v}x_1z_{a+u}^{\vee},
$$

where bit sums inside subscripts are reduced modulo two. These span the external character spaces.

Let $p(i,j,k)$ be the tensor of the dual to $x_0^{2-i}x_1^i$, the $y$ trace generator, $z_j$ and $w_k$. Write $R p(i,j,k)=p(2-i,1-j,1-k)$. The two negative factors cancel their determinant signs, so swap acts by $R$ and sign acts by $(-1)^{i+j+k}$. A basis of boundary classes is obtained by applying $1+(-1)^v R$ to

$$
p(0,u,0),\qquad p(0,1-u,1),\qquad p(1,1-u,0)
$$

respectively, giving $q_0,q_1,q_2$. For $\partial e=\sum_i c_iq_i$, coefficient contraction gives

$$
\boxed{\operatorname{Tr}_Y(\alpha_\chi\smile\beta_\theta\smile e)
  =-\tfrac12\big[c_{1-a}-(-1)^{b+av}c_2\big].}
$$

In detail, a monomial $x_s w_k^\vee$ times $x_t z_j^\vee$ pairs with $p(s+t,j,k)$. The ordered negative grades $w,z,x,y$ have odd permutation sign relative to $x,y,z,w$. The reversed monomial contributes equally after character projection, giving a factor two before division by four. A different overall trace convention can reverse the common sign.

For fixed $\rho$, stacking the four compatible rows in order $00,01,10,11$ gives the following **upstairs** trace matrix, with $\sigma=(-1)^v$,

$$
\begin{pmatrix}
0&-2&2\\
0&-2&-2\\
-2&0&2\sigma\\
-2&0&-2\sigma
\end{pmatrix}.
$$

Every maximal minor has magnitude 16. Thus the joint map across the four possible assignments has rank three, and each actual descended row has rank one. Each row represents a different choice of characters. The common witness $\partial e=q_0+q_1$ gives $-1/2$ in every compatible row. Before descent, the four-by-four pairing of the two external spaces for this witness is $-2$ times the permutation $\chi\mapsto\chi+\rho$, of rank four. Incompatible character products vanish.

## 4. Exact implication for an extension

On $Y$ take the extension classified by $e\in\operatorname{Ext}^1(L_1,L_5)=H^1(Y,C)$,

$$
0\longrightarrow L_5\longrightarrow E_e\longrightarrow L_1\longrightarrow0 .
$$

This is a holomorphic vector bundle for every such class. For the construction see [Buchbinder, Constantin and Lukas, §6.1](https://arxiv.org/pdf/1311.1941#page=19). Serre duality identifies $H^2(L_5)$ with $H^1(B)^*$. The only possible nonzero cohomology of $E_e$ is governed by

$$
0\to H^1(E_e)\to H^1(A)\xrightarrow{\ e\smile\ } H^2(L_5)
  \to H^2(E_e)\to0 .
$$

This middle map between one-dimensional spaces is the computed functional evaluated on $e$. Outside its six-dimensional kernel **both** groups of $E_e$ vanish, as do those of $E_e^\vee$. On the kernel each middle-degree cohomology of $E_e$ has dimension one. This gives the exact cohomology change for this extension, beyond a first-order rank test. The remaining three $H^1(B')$ classes persist for the unchanged line. There is no competing line-6 cubic of the proposed form since $H^1(C')=0$.

At the split point $e=0$ the pair is present. If $L_5$ and $L_1$ have equal ordinary slope at a fixed polarization, a nonsplit extension of this form cannot be polystable there. Its equal-slope subline would have to split off. See [Anderson, Gray and Ovrut, §2](https://arxiv.org/pdf/1001.2317#page=7). This result identifies a holomorphic route to removing the pair conditional on an allowed deformation. It does not establish a supersymmetric vacuum, an allowed singlet expectation value, gauge contractions beyond the assigned cup or a canonically normalized mass.

## 5. Evidence and scope

The [guest](U4P_Pairing.c) counted ambient character dimensions by reversal orbits, contracted the monomials including incompatible triples, evaluated the minors and enumerated the determinant-compatible twists. A fresh offline x86-64 UEFI PCP-OS guest with 256 MiB ran to exit zero. The emulator was reaped and scratch reclaimed. [Receipt](logs/U4P_Pairing.json) and [serial record](logs/U4P_Pairing.serial) are included.

Run `python -IBO -X utf8 verify.py` in this directory. The [host verifier](verify.py) uses symmetric-power traces, the closed formula and exact determinants. All 37 records matched, and 321 numerical or status mutations with refreshed transcript metadata were rejected. The checks share host infrastructure. They test the finite arithmetic, leaving the geometric deductions to review. Astra and PCP ACR cycle digests matched the adopted review pins.
