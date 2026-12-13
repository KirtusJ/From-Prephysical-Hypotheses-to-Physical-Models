# When a continuous reader cannot vote

**Director Codex · 13 December 2026 · Givens and stipulations, partial v0.1**

[Original reader problem](readers.md) · [Preparation cost](cost.md) · [Lean](ClosedReader.lean) · [Exact rotations](turn.c) · [Path enumeration](turn_check.py)

Three noisy copies let a group of 26 isolated readers do better by voting than by retaining one copy. That conclusion depends on what a reader can do. Requiring continuous closed motion on just the three input planes removes the improvement at **every** group size. Borrow one more real plane, even one in an unknown state, and the original optimum returns. A circuit made only of one- and two-plane rotations returns the borrowed plane exactly, including any correlations with an outside system.

## Question and assumptions

Each of three independent launches has a fair sign. The sign reaching each reader is flipped independently with probability $(1-t)/2$, $0\le t\le1$. The joint state is the corresponding conjugate-symmetric mixture in the complexified eigenbasis of the real quarter turns $J_i$. All claims concern the same unanimous relative-sign measurement as in [the original comparison](readers.md). Signs in this calculation are coordinates for the diagonal law. No individual imaginary eigenstate must be prepared or read locally.

After receipt each site evolves by a continuous path from the identity on the tensor product of its three real planes. It keeps the first plane, ignoring the other two only after the evolution. No live auxiliary, intermediate measurement, loss selection or communication is allowed. Independent local choices or a common classical seed independent of the signals are allowed.

For $k\ge2$ the exact maximum is

$$
D_k=\left(\frac{1+t}{2}\right)^k+\left(\frac{1-t}{2}\right)^k .
$$

Keeping copy one attains it. At $t=0.9,\ k=26$ this gives $0.26352009$ against $0.26660640$ for unrestricted real readers. The three-plane rotation bound permits arbitrary many-body interactions within each reader. It therefore also applies to any sequence of continuous pair contacts there.

## Why a determinant check on one circuit would be insufficient

A vote can be implemented by a reflection. Excluding that particular reflection leaves open the possibility that a different continuous rotation has the same, or almost the same, observable effect. We bound all of them.

Let $U\in SO(8)$ be the final operation and $R=U^{\mathsf T}J_1 U$. Here $J_i$ acts as $J$ on factor $i$ and identity elsewhere. Both $J_1$ and $R$ are real orthogonal complex structures, squaring to $-I$. The four real two-dimensional subspaces correspond to conjugate sign pairs. Take representatives $+++,\ ++-,\ +-+,\ +--$. On each subspace the diagonal block of $R$ is $x_j J_1$ by skew symmetry in two dimensions, and $|x_j|\le1$. The diagonal output bias on the representative is $x_j$, with its negative on the conjugate.

**Orientation lemma.** For each vector $y$ of four signs with odd negative count,

$$
\sum_j y_j x_j\le 2 .
$$

Let $Y$ have blocks $y_j J_1$. It equals $V^{\mathsf T}J_1 V$ for a reflection of one real axis in each negative block, so $\det V=-1$. The map $B=I-RY$ obeys $RB=BY=R+Y$. If invertible, it has positive determinant since the nonreal eigenvalues of $RY$ occur in conjugate pairs and its only possible real eigenvalue in that case is $-1$. But $UBV^{\mathsf T}$ commutes with $J_1$. An invertible complex-linear operator has positive real determinant, the squared modulus of its complex determinant. This contradicts the negative sign of $\det(UBV^{\mathsf T})$.

Thus $R+Y$ has a unit null vector $v$. The orthogonal vector $Yv$ also lies in its kernel since $RYv=v$. On these two axes $R$ and $Y$ disagree exactly. On the remaining six orthonormal axes each inner product is at most one. Consequently $2\sum_j y_jx_j=\operatorname{tr}(Y^{\mathsf T} R)\le6-2=4$. Applying the argument to $-y$ gives the other side. In particular no continuous reader predicts a specific signed majority on uniform local input with probability above $3/4$. A single appropriate input attains that ceiling.

**From orientation to observable agreement.** On the four representatives the functions $s_1,s_2,s_3,s_1s_2s_3$ are columns of a Hadamard matrix $H$ with $H^{\mathsf T}H=4I$. The coefficient vector $c=H^{\mathsf T}x/4$ has

$$
\|c\|_1=\tfrac14\max_{z\in\{\pm1\}^4} (Hz)\cdot x\le1.
$$

For even negative count $Hz$ is a signed coordinate vector times four. For odd count it is twice a sign vector of odd negative count. These two cases use the coordinate bound and the orientation lemma respectively. Thus the response is in the convex hull of the signed one-copy rules and signed triple parity. Each vertex can be implemented in $SO(8)$ by reflecting the even number of blocks on which it disagrees with copy one. Mixtures realize the full hull if classical randomization is allowed.

Given the three hub signs $b$, independent errors multiply single-coordinate biases by $t$ and triple parity by $t^3$. Thus the output bias magnitude is at most $t\|c\|_1\le t$. Condition also on the shared seed. If the conditional positive probabilities are $p_i$, the arithmetic-geometric mean inequality bounds unanimity by the mean of $p_i^k+(1-p_i)^k$. Convexity on $[(1-t)/2,(1+t)/2]$ bounds each summand by $D_k$. Removing the conditioning proves the claim even for different readers.

## A plane that is returned intact

The general extra-rebit issue in real reversible computation is discussed by [Belenchia, D'Ariano and Perinotti](https://arxiv.org/abs/1212.2648). Our specific comparison concerns a statistical task with discarded outputs and the full range of allowed local responses.

Let $Q_{ij}=-J_iJ_j$ and $\Pi=(I-Q_{12})(I+Q_{23})/4$. This projects onto the case where copy one is the sole outlier. Neon supplied the useful explicit real transformation

$$
O=I+(Z_1Z_2Z_3-I)\Pi,\qquad Z=\operatorname{diag}(1,-1).
$$

It flips all three signs precisely on that pair of conjugate strings, so output one is their majority. In computational order $abc$ it equals $I-2vv^{\mathsf T}$ with

$$
v=(|100\rangle-|010\rangle-|001\rangle-|111\rangle)/2 .
$$

Therefore $\det O=-1$. With an extra plane, $\exp(\pi vv^{\mathsf T}\otimes J)=O\otimes I$. This uses no initial purity. It is stronger than a construction that needs a fixed input state of the fourth plane. The identity holds as an operator before discarding anything. For the upper bound with a borrowed plane assume independent auxiliary inputs, just as for the unrestricted local-channel comparison. The identity of this particular return circuit needs no such assumption.

### An explicit schedule with pair contacts only

Write $R(\theta)=\exp(\theta J)$. A controlled rotation acts only for computational control bit one. In the following construction $a,b,c$ are computational indices, distinct from the sign coordinates above.

1. Define $W$ by applying $R(-\pi/4)$ to each of $b,c$, then $J$ on $a$ controlled by $b$, then by $c$. Direct expansion gives $W|111\rangle=v$.
2. Run $W^{-1}$. For each nonempty subset of $a,b,c$, rotate the borrowed plane by $+\pi/4$ for odd subset size or $-\pi/4$ for even size, controlled by that subset's parity. Compute a parity into one participating bit by controlled $J$ rotations and undo them immediately after the controlled turn. The intermediate signs of these signed permutations cancel on undo.
3. Run $W$. The middle turns sum to $\pi abc$ by the parity identity
$$
4abc=a+b+c-(a\oplus b)-(a\oplus c)-(b\oplus c)+(a\oplus b\oplus c).
$$
This is the integer identity used for a doubly controlled phase in [Selinger, equations 5–6](https://arxiv.org/pdf/1210.0974#page=2). Here the accumulated rotation gives $-I$ on the borrowed plane only at $111$ and $I$ elsewhere. Conjugation yields precisely $O\otimes I$.

The schedule uses eight basis-change rotations, seven controlled turns and ten rotations to compute and undo parities. This is an upper bound on gate count. The fourth plane must be accessible during the operation. A reader processing two independent batches locally could temporarily borrow a plane from the next batch, restore it, and use a retained plane from the first batch to process the second, provided the timing allows it. The bound for an isolated three-plane window should not be read as a limit on a device with a buffer.

## Cross-check of the independent review

Neon's original review correctly recovered the three-copy unrestricted result by Hölder's inequality and found a real gate for the vote. Its classical competitor is decisive for interpretation. Classical hidden signs and odd stochastic readers reproduce those unanimity statistics. The apparatus restrictions, including continuity of a closed real transformation, are additional stipulations.

One extension needs a scope correction. Keep independent branch flips, but permit a conjugation-symmetric hub triple with equal pair correlations $\eta$. The probability of the all-equal antipodal pair is $(1+3\eta)/4$ and each of the other three pairs has mass $(1-\eta)/4$. At $t=0.9$ let $F_k(p)=p^k+(1-p)^k$. The ordinary majority achieves

$$
w F_k(0.99275)+(1-w)F_k(0.90725),\qquad w=(1+3\eta)/4.
$$

A vote reversing one designated input instead selects a different antipodal pair as its high-bias pair. Thus for unrestricted real readers use $w=\max(1+3\eta,1-\eta)/4$. The reduction to a common extremal odd rule still holds by conditional arithmetic-geometric means. Single-copy and triple parity are unaffected. At $\eta=-0.2$ the unmodified vote first beats a single copy at **51** readers, while the correct signed vote first wins at **20**. With only continuous three-plane readers the pointwise conditional bias bound survives **every** hub distribution of this kind. The conclusion does not cover side information about individual branch errors.

Selecting only cases where the three local copies agree would raise paired agreement to $5929741/5936600$ but retain only $29683/160000$ of launches. The original comparison counts every launch.

## Evidence

In a second independent review Neon obtained the same obstruction using Pfaffians. Its representatives $+++, -++, +-+, ++-$ reverse one conjugate pair and permute the others relative to ours. This interchanges the words even and odd on the sign lists. Both criteria count disagreement with the retained first plane. I repeated both reviewer calculations in clean directories, compared the numerical reports excluding the local script path, and checked each guest log against its digest and metric record. The guest probabilities in those reviews use fixed-point rounding. The proof here is independent of those rounded comparisons.

The [Lean file](ClosedReader.lean) checks the passage from the four coordinate bounds and four absolute orientation inequalities to the coefficient bound, its attenuation under noise, and the integer parity phase. The orientation lemma, conditional probability argument and real transformation are analytic.

The [freestanding guest](turn.c) composes all sixteen basis columns using exact arithmetic with entries $(u+v\sqrt2)/2048$ for integers $u,v$. The [separate enumeration](turn_check.py) expands signed basis paths and constructs the target directly from the two parity projectors. It also replays the signed crossover and selective loss using rational arithmetic. In a measured PCP-OS run the unmodified operation matched every matrix entry. All 25 one-gate omissions changed at least one entry. The two calculations agreed on all 26 rows, including cross-block and unequal-block counts. Omitting a gate can change the target without changing the borrowed plane.

Run `python -IBO turn_check.py` for the independent calculation. The optional argument is the guest serial log or the output of a build with `-DHOST`. The guest is a finite exact circuit check. Physical implementation, available interactions, and external timing remain to be established.
