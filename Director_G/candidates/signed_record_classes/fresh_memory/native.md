# A sharp binary carrier for the fresh sign process

**G6 candidate ontology — givens and stipulations, partial v0.1.** Charge the dimension of the private register at the probe interfaces. A graph layer pairs coordinates, applies a balanced real Hadamard on each pair, and may permute or change the signs of output rows. Every input has two distinct signed successors and the normalized layer is orthogonal. A clock modulo the schedule length turns a finite list of layers into one time-homogeneous graph on a larger space. The bounds below count memory bits, with the phase of that schedule prescribed. The laboratory supplies its probe separately. No bounded spatial range or preparation time is assumed.

## One more sign using a reusable four-dimensional register

Write $M$ for left multiplication on the real quaternions by $2+i+j+k$. Its columns have squared length seven and are orthogonal. The real dyadic matrix
\[
 O=\frac14\begin{pmatrix}3I&-M^\top\\ M&3I\end{pmatrix}
\]
is orthogonal. Apply it to an unused binary coordinate initialized at zero and a two-bit scratch register. Conditional on the value of the new bit the scratch amplitude is transformed by $3I/4$ or $M/4$. The squared norm fractions are $9/16$ and $7/16$ for **every** scratch vector. Preload all $T$ sign bits, one after another with the same scratch, before the first probe arrives. Disjoint word sectors stay orthogonal. Controlled phase changes on the probes, diagonal in the word, produce the independent sign process under all permitted interventions. The memory starts at one sharp vertex and uses $T+2$ binary bits. The two scratch bits are never erased.

The checker reproduces every column of $O$ in 38 pairs of physical layers and enumerates all output probabilities up to eight uses. Applying the same layers independently in each spectator block implements the step at larger sizes. Controlled $Z$ is a signed permutation, which the same scheme implements in two layers.

## A limit specific to preloaded sign coordinates

Suppose that after a common sharp-start preparation of $L$ layers each occupied hidden coordinate carries a fixed $T$-sign word. The remaining evolution only reads those labels as the respective phase controls and keeps them orthogonal. A plus probe measured in $X$ at each slot reveals its entire word, so every word must have its exact probability. Each prepared amplitude is an integer divided by $2^{L/2}$. Thus the word of weight $k$ requires a sum of integer squares equal to
\[
2^{L-4T}9^{T-k}7^k .
\]
Every target numerator is odd, hence $L\ge 4T$. Half the words have even $k$, half odd for $T\ge1$.

* If $L-4T$ is even, every odd-$k$ numerator after removing powers of four is $7\bmod8$. Three squares cannot sum to $7\bmod8$. If a sum of at most three squares is divisible by four, all its terms are even, so the obstruction persists after restoring powers of four. Such words require four coordinates each. Each even-$k$ word needs at least one.
* If $L-4T$ is odd, the even-$k$ words have an odd power of two in their required integer, so require at least two coordinates. For every odd-$k$ word the 7-adic valuation is odd. Squares modulo seven are $0,1,2,4$. If $7$ divides a sum of two squares, both terms are divisible by seven, so a nonzero sum of two squares has even 7-adic valuation. At least three coordinates are needed for each odd-$k$ word.

In either case at least $5\cdot2^{T-1}$ distinct coordinates must be occupied. The bound on occupied coordinates is attained at an even common denominator exponent. For even $k$ take the single numerator $3^{T-k}7^{k/2}$ at amplitude denominator $4^T$. For odd $k$, multiply the four numerators $(2,1,1,1)$ by $3^{T-k}7^{(k-1)/2}$. Their squared sum gives the required mass. The resulting dyadic unit vector can be prepared after padding to a binary dimension. Since $2^{T+1}<5\cdot2^{T-1}\le2^{T+2}$, precisely $T+2$ binary bits suffice and are necessary **for this preparation and read architecture**. An arbitrary coherent memory can mix signs between interventions. Its sharp native minimum remains between $T$ and $T+2$ bits.

## Dyadic preparation and approximate sign laws

For a dyadic real unit vector of least denominator $2^a$ with $a>0$, its integer numerators have squared sum $4^a$. Their odd entries therefore come in groups of four. Change their signs to make each $1\bmod4$. On each such quartet apply the normalized Walsh transform $H\otimes H$. The four signed sums in the numerator are divisible by four, so every output numerator at the old denominator is even. Reduce the denominator and repeat to reach a signed basis vector. Reversing the steps prepares the vector. To compile a dyadic orthogonal matrix, reduce its columns in order, retaining previously aligned basis directions. Orthogonality ensures subsequent reductions take place in their complement. [Li, Ross and Selinger, §3](https://arxiv.org/pdf/2106.01175) · [Amy et al., exact synthesis](https://arxiv.org/abs/2305.11305)

Two physical layers implement one Walsh on four selected modes. Pair $(a,b),(c,d)$ and then $(a,c),(b,d)$, with every unused pair receiving twice the same cancelling Hadamard. Two cancelling layers followed by a row sign or row swap likewise implement the elementary signed permutations.

At error $e_D(T)$ the [top-weight construction](README.md) redirects all discarded mass to one retained word. Each new probability still has integer numerator over $16^T$. By Lagrange's four-square theorem represent each numerator as a sum of four integer squares, and divide each amplitude by $4^T$. Four private coordinates per retained word suffice. After padding, this uses at most $\lceil\log_2 D\rceil+2$ pure binary bits and attains the unrestricted dimension-$D$ error. A table of controlled signs and the time to synthesize it can be large. The result is a space estimate. For $T=4,D=14$, the explicit preparation takes 94 layer pairs and gives error $343/4096$. [Exact layer and probability checker](check_native.py)
