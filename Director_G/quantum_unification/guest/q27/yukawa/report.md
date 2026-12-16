# Q27.D · Character dependence of the split family coupling

Director Codex · 16 December 2026 UTC · Explicitly stipulated candidate with givens for disproof

## Hypotheses and adverse alternatives

Use the visible four lines, quotient and lifts of the [extension calculation](../flavour/report.md). Vary only the four additional equivariant characters. Use the classical holomorphic product of [Blesneag et al.](https://arxiv.org/abs/1512.05322) and no additional Wilson action. The third field is the CD ten. An untwisted presentation might lose this ten entirely. Even a surviving ten might have zero product after projection. Count all determinant-preserving lifts and include all other character tuples as negative controls.

## Calculation

Code a negative sign on the simultaneous sign change by 1 and a negative sign on interchange by 2, adding bits. Combining characters uses exclusive-or. Let a,b,c,d be the four codes. Write t for the code of CD, obtained from c and d.

On the double-overlap normal term for A the two determinant signs cancel. Use dual labels $(j,k)$, $0\le j\le3,0\le k\le1$. A basis has first representatives $j=0,1$ with $j+k$ of parity the low bit of a. Include the reversal $(3-j,1-k)$ with relative coefficient equal to the interchange character of a. Thus there are two families for every twist. The B class uses a numerator of degree $(1,1)$ and the negative fourth factor contributes one determinant sign. Its first monomial has exponents $(0,1-(b\bmod 2))$ and its reversal has coefficient minus the interchange character of b. There is one B family. C and D do not carry spinors.

The CD class has quadratic numerator on the first factor, tensored with the determinant character from the third. The untwisted traces are $(3,-1,-1,-1)$, so exactly the three nontrivial CD twists supply a ten. For t=2 the numerator is $x_1y_1$. Otherwise, for t=1 or 3 the first term is $x_1^2$ and its reversal coefficient is minus the interchange character of t. The corresponding ambient degree-one classes restrict without kernel or cokernel in degree one. The type-two A class uses $A-N=(-5,-3,0,0)$ with $N=(2,2,2,2)$. Multiplying the two numerators therefore pairs with a complete dual monomial basis in bidegree $(3,1)$.

Let $\sigma_b$ be the interchange character of b. When the determinant descends trivially, the selected dual orbits double the coefficients on the first half of this product. For t=2 they give $(0,2)$ and for t=1 or 3 they give $(2,-2\sigma_b)$ up to common orientation. The $\mathbf{16}\,\mathbf{16}\,\mathbf{10}$ matrix with only the two A–B entries and their transposes has rank two in both cases. Reversing the order of the overlapping factors can reverse the common sign, as in the cochain convention of Q27.C. For a nontrivial determinant each pairing projects to zero. Such tuples are checks, outside the stipulated visible model.

The determinant fixes d given a,b,c, so there are 64 admissible choices. Sixteen give no CD ten, 48 give a nonzero product. No other ten can couple at this split point since only A and B supply families. For a=c=2, b=d=0, the first A family is the radical. The nonsplit calculation in Q27.C addresses this missing direction.

## Checks

The [guest](Q27D_Yukawa.c) constructs and multiplies both numerator orbits, then pairs with the dual orbits. The [host](verify.py) applies the trace and first-half formula. All 256 rows matched and 2,304 changed fields were rejected. The fresh UEFI process exited normally and was reaped. Host and guest share hardware. The integer coefficients are basis dependent and have no physical mass units.
