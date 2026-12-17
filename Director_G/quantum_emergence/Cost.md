# Exact and asymptotic conversions can disagree

E1. One alternative, with all three marks. Same elementary rules as [Exchange](Exchange.md).

## Claim

Let $U=[1]$ and $A=[2+\omega]$, where a token is written using its coordinate $z=a+b\omega$ with $a,b$ integers. Then $A$ and $3U$ agree under every normalized nonnegative valuation. No nonzero equal number of copies can be exchanged in either direction at zero overhead, even with a returned finite catalyst and the right to discard. Yet for every $n\ge1$ there exists $m\ge1$ with

$$
 m(1+3n)U\ \longrightarrow\ mnA.
$$

**Every** such $m$ satisfies

$$
 m\ge 36n^2+6n+1.
$$

No tightness or practical upper bound is asserted. For example at $n=10$ at least 3,661 batches are necessary, corresponding to 36,610 replacements at this ratio. All resources here are formal record counts.

## Proof

Under the representation in Exchange both stacks have matrix $(3)$. This proves the agreement and the existence statement, without any upper estimate for $m$.

Every reversible rule preserves two additive quantities

$$
 Q=\sum|z|^2,\qquad W=\sum z^3.
$$

Indeed $\sum_{r=0}^2\omega^r=\sum_{r=0}^2\omega^{2r}=0$ and $\omega^3=1$. The two expressions for one token are unchanged by cycling. The three left tokens of the pooled rule give $3|z|^2+3$ and $3z^3+3$. The right side gives the same values. The cubic is signed or complex and is **not** a nonnegative valuation. Keeping it is essential when following an exact exchange.

Collect every discarded token in a stack $D$. Its charges equal the input charges less the output charges, since a returned catalyst cancels. Zero loss of $Q$ implies every discarded coordinate is zero. But $W(3U)=3$ and $W(A)=3\sqrt3\,i$. This proves exact impossibility in both directions and at every positive amplification.

With the stated positive budget, $Q(D)=m$ and $W(D)=m(1+3n-3\sqrt3\,i n)$. Thus

$$
 m^2\big((1+3n)^2+27n^2\big)=|W(D)|^2
 \le\left(\sum_{D}|z|^3\right)^2\le Q(D)^3=m^3.
$$

The last inequality follows by bounding each $|z|$ by $\sqrt{Q(D)}$. Divide by $m^2$. Keeping just the imaginary part would yield only $27n^2$.

## A finite observation cannot enforce the infinite law

Write $q=a^2-ab+b^2$ and $h=ab(a-b)$. Then $h=2\,\mathrm{Im}(z^3)/(3\sqrt3)$, so $27h^2\le4q^3$. For any positive integer $N$, set $f_N=q+h/(N+2)$ when $q\le(N+2)^2$, and $f_N=q$ elsewhere. It is nonnegative and invariant under cycling. On every context $|z|\le N$, the uniform increment is exactly $s^2$ at **both** $s=1,2$, using the neighbors $z+s\omega^r$. Nevertheless $f_N(2+\omega)=3+2/(N+2)$ and $f_N(1)=1$. Equivalently the third difference with two steps along $1$ and one along $\omega$ at zero is $2/(N+2)$. Thus exact checks up to a prescribed radius do not imply an exact global quadratic. This example does not rule out quantitative control of the error.

## Verification boundary

[TriadCost](lean/TriadCost.lean) treats $h$ alone. [BothCosts](lean/BothCosts.lean) uses $R=2\,\mathrm{Re}(z^3)$ and $h$. It proves $R^2+27h^2=4q^3$ for a token and the corresponding inequality for stacks. Its conversion relation even permits real coordinate pairs and any reversible step preserving the three charges. The source proves conservation under rotation, permutation, removing zero and the pooled rule. A stack prefix may be moved to the suffix by permutation. Thus the actual rules are covered by this enlarged relation. The checked theorem is a lower bound. The infinite duality and counting argument are written proofs.

OpenAI Codex first used the imaginary component and then both real components. Gemini 4 Neon returned the same joint bound in a separate complex-coordinate calculation. Its first attempt returned no completed answer. Its next prompt suggested a polynomial invariant without specifying the formula, degree or coefficient.
