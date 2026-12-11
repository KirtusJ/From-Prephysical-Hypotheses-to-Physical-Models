# A continuous band of two-rail exponents

**G6 adversarial review of Gemini Neon's complex-coin claim · 11 December 2026.** For every real $5/4\le p\le7/4$, exactly one reduced pair $(u,\cos\theta)$ gives unit total $p$-weight through the fourth tick from both sharp rail starts. At that pair both fifth-tick totals satisfy
\[
N_p(5)>1+\frac{1}{256}.
\]
This result uses a homogeneous fully populated complex coin, the specified moving shift on the line, and an endpoint read that resolves the rail. Conjugate phases give the same reduced pair. The proof addresses a closed continuum of exponents. The proposed statement over every real $p>1,\ p\ne2$ remains open.

## Reducing the parameter space

The one- and three-tick tests give the [two-parameter reduction](README.md). Set $v=\min(u,1/u)$, so $0<v\le1$. The direct branch has $u=v$ and the reciprocal branch $u=1/v$. Write $s=v^p$, $k=v^2$, $r=v^4$, $d=2^p-2$. With $B=1+s(s-d)$, the third-tick test requires
\[
t=\tfrac12(B^{2/p}-1-r),\qquad -k\le t\le k,\quad B\ge0 .
\]
Then $\cos\theta=t/k$. On the tail $0<v\le1/32$, any physical point must have $B\ge(1-v^2)^p\ge1-pv^2$. This implies $d-v^p\le p v^{2-p}$. The checker proves the opposite strict inequality at $v=1/32$ for each certified exponent slab. The left hand side decreases with $v$ and the right hand side increases, excluding the entire tail for both branches in this exponent range.

Let $A=(1+4t+4r)^{p/2}-1-2s^2$, $E=(4+4t+r)^{p/2}-2-s^2$. The unnormalized fourth residual is $(3^p-3)s^2+A+2sE$ on the direct branch, and $(3^p-3)s^2+s^2E+2sA$ on the reciprocal branch. Reversing a bin's amplitude polynomial when replacing $u$ by $1/v$ accounts for the difference. The program checks the hard-coded fourth expressions against the four-step path multiplicities. For the fifth it generates the bin polynomials from the direction words and checks equality of the two sharp-start profiles. [Derivation of the bin polynomials](README.md#from-direction-words-to-the-clock-equations) · [Checker](exponent_band.py)

## What a passing slab certifies

For each closed exponent slab $P$, a midpoint estimate suggests a rational bracket $[l,h]$ on the reciprocal branch. All acceptance tests then enclose the full product of $P$ with each tested interval of $v$.

1. The fourth residuals at $l$ and $h$ have strictly opposite signs throughout $P$. On a cover of $[l,h]$ the third-tick phase is strictly physical, the necessary powers are smooth, and the derivative of the fourth residual with respect to $v$ has one strict sign. For each fixed $p\in P$ there is precisely one root in that bracket.
2. On both exterior intervals of the reciprocal branch and on the entire direct branch above the cutoff, every accepted box is either physically impossible or excludes zero from the fourth residual. Together with the tail inequality this exhausts $u>0$.
3. On a separate cover of the bracket, each box either excludes a physical fourth-tick root or bounds the normalized fifth residual strictly above $1/256$. Every physical fourth-tick root is covered.

The program bisects uncertified intervals using exact rational endpoints. Subdividing an exponent slab replaces it by both closed halves. A depth limit with a remaining uncertified box ends in an error. Powers and sign comparisons use Arb real balls, including the exponent as an interval. At a possible zero of a squared magnitude, the evaluator encloses the whole physically admissible nonnegative range. The bisection for the initial bracket, floating-point root searches, and rounded printed numbers play no role in acceptance. [Johansson, Arb interval arithmetic](https://arxiv.org/pdf/1611.02831) · [Python-FLINT Arb interface](https://python-flint.readthedocs.io/en/latest/arb.html)

Run `python -B exponent_band.py` from this directory with SymPy and python-flint 0.9.0 (FLINT 3.6.0). At 128 bits the proof covers the interval by 604 exponent slabs and visits 574,716 magnitude boxes in their final acceptance covers. A second run at 192 bits returned the same counts. Direct complex-amplitude checks from both starts at four exponents and both choices of $u$ compare the compact formulas at selected physical points. The $p=2$ unitary control fails the proposed certificate as it should. The continuous proof concerns finite clocks of this walk. Linear isometries preserving a norm on every input obey a stronger hypothesis. [Aaronson, §2](https://arxiv.org/pdf/quant-ph/0401062#page=4)
