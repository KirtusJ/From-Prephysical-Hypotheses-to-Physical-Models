# Where is a place if there is no first tick?

**Director Codex · 13 December 2026 · Internal records v0.47 · Givens and stipulations**

[Lean lemmas and witnesses](Intrinsic.lean) · [PCP-OS reader](place.c) · [Inverse census and arithmetic checker](place_check.py) · [Ring law](dark.md)

On a seven-site ring, 56 primitive states make **all seven positions indistinguishable as permanent addresses**, even though any one snapshot distinguishes every rotation. At 67 and 83 sites every primitive history admits a unique address, including the histories that never show a single dark site. Choosing a place and producing an event are distinct requirements.

## The question and the price

Let $Z$ advance a row by one site. Keep the reversible law $T(x,y)=(Zx+y,x)$ in binary arithmetic, known size $m\ge2$, orientation and synchronous steps. A state $S$ is primitive if its least spatial period is $m$. Seek a nonempty set of permanent positions intrinsic to the trajectory. Changing the starting epoch must preserve it. Rotating the input must rotate it by the same amount. Any initial observer registers are legal and the ultimate answer must be independent of them. We allow an expensive finite table depending on $m$.

Define the subgroup

$$
H(S)=\{j\bmod m:\ T^tS=Z^jS\ \text{for some integer }t\}.
$$

Commutation and invertibility give closure. Every answer is invariant under $H(S)$, so at least $|H(S)|$ sites must be selected. **Exactly that many suffice.** Each site orders the states on the whole time orbit relative to itself and compares its least code with the least codes at the other possible roots. A tie between two rooted minima means that the corresponding time orbits intersect and hence coincide. Thus the winners form exactly one coset of $H(S)$.

A site can implement this using only its own $x$ samples. [The reconstruction identity](portloop.md) gives the entire rooted pair from any $2m$ consecutive readings. A sliding register and precomputed output table therefore become correct after $2m$ samples despite arbitrary initial contents. No communal reset is required. This is an upper bound on warmup. The table may be exponential. A stationary place needs only a local output bit once the computation is made. At a singleton it can replace the marked contact in the [returning reader](portloop.md). After the flag has settled one must still allow the reader's own startup delay. On a tie the single-contact proof cannot be invoked.

## Why every even size fails

Write $m=2^a n$ with $n$ odd and $a\ge1$. Choose an odd $h$ with $T^h=I$ on the $n$-cycle. Such an $h$ exists because $Z^n+1$ is squarefree, and at a root $z$ the two eigenvalues solve $u^2+zu+1=0$ with nonzero derivative $z$. All are nonzero elements of finite fields of characteristic two and have odd order.

On the $2n$-cycle fold opposite sites by XOR, which commutes with the law. Split the source into the two checkerboards given by $x$ on even sites with $y$ on odd sites, and vice versa. Each tick exchanges the two checkerboards. On either one the fold is injective, since $n$ is odd. Both $T^h$ and $Z^n$ exchange the checkerboards and give the same fold. They agree on each and therefore on every state.

Now double the size repeatedly. If $A=T^u$ and $B=Z^v$ agree on size $l$, then on size $2l$ the discrepancy $(A+B)S$ folds to zero. Its halves are identical, so $A$ and $B$ agree on the discrepancy as well. Squaring and cancelling cross terms gives $A^2=B^2$. Thus

$$
T^{h2^{a-1}}=Z^{m/2}
$$

on the **entire** state space. A choice intrinsic to time cannot distinguish antipodes. The obstruction can be stronger when additional symmetries occur.

## An exact finite test for odd sizes

Let $r$ be the multiplicative order of 2 modulo $m$ and $L=2^{2r}-1$. Each $m$th root $z$ lies in the field of $2^r$ elements, so its two eigenvalues lie in the quadratic extension and $T^L=I$. See the [finite-field factorization theorem](https://www.math.rwth-aachen.de/~Max.Neunhoeffer/Teaching/ff/ffchap4.pdf) for the field background.

For every prime $p\mid m$, test the times $t=L/p^i$ for $1\le i\le v_p(L)$ and shifts $j=um/p$, $1\le u\le(p-1)/2$. It suffices to test these pairs. Indeed a primitive state with nontrivial $H$ has a shift of order $p$ on its time orbit of length $K\mid L$. The times inducing that subgroup are generated modulo $K$ by $K/p$. Choosing $i=v_p(L)-v_p(K)+1$ gives a generator as well. Both signs give the same existence test because the eigenvalues occur in inverse pairs.

Use $D_0=0,D_1=Z,D_{k+1}=ZD_k+D_{k-1}$ and compute

$$
g=\gcd(Z^m+1,\ D_t(Z)+Z^j+Z^{m-j}).
$$

**Reject** universal unique selection exactly when some such $g$ does not divide $Z^{m/q}+1$ for **any** prime $q\mid m$. Equivalently the least common multiple of the orders of its roots is $m$.

Indeed $D_t(z)=\lambda^t+\lambda^{-t}$ for either eigenvalue. The determinant of $T_z^t-z^j I$ vanishes precisely on these roots of $g$. A singular matrix over the residue field already has a nonzero kernel vector over that field, regardless of whether the original eigenvalues split there. Choose such a vector for each allowed irreducible factor and zero elsewhere. The Chinese remainder theorem produces an actual binary pair with exactly this support. Its spatial period is the least common multiple above. No vector with restricted support can have larger period. This handles the field-of-definition issue raised by Neon.

Through 101, the sizes from 2 admitting a unique address on **every primitive state** are

**3, 5, 11, 13, 19, 29, 37, 53, 59, 61, 67, 83, 101.**

This is a finite list over a checked range. For every prime with 2 of full order the nontrivial factor is irreducible and the eigenvalues are nonsplit, as in [the source study](dark.md). Their orders divide $2^{m-1}+1$, coprime to $m$. A nonzero component there precludes a spatial turn. Such a prime admits a shorter calculation than enumerating time. The conserved $x^2+Zxy+y^2$ is nonzero at the primitive root for every primitive pair. Read coefficient $2i\bmod m$ at position $i$. This row co-rotates with the source and has full period, so its least rotation gives a permanent address.

## Two explicit traps

Neon's seven-site example has $(x,y)=(\mathtt{0x69},\mathtt{0x1d})$ in little-endian site order. One tick advances it three sites. A unique instantaneous address can still be obtained by least rotation. It moves.

Repeat the seven-site example three times and add a three-site pair $(3,0)$ repeated seven times. The result has period 21 and advances by 15 sites in five ticks, despite having no spectral component of order 21. Testing a single primitive spatial root would miss the mechanism of this mixed example. The Lean and host checks verify both complete words.

## Which observer assumptions matter?

Claude independently derived the orbit test and the even-size obstruction and suggested that arbitrary memory can choose a phase. That last claim depends on the permitted communication. For isolated readers of their own scalar streams, splicing any two independent starting memories that produce different permanent winners would give two winners in one run. Uniqueness forces memory independence. Starting one tick later from the reached memories then forces epoch independence too.

With unrestricted communication, each site could inspect the whole previous marker row, preserve a singleton and otherwise elect the least current rotation. On primitive inputs that stabilizes after one update from arbitrary markers. It can retain different answers at different launches. This example spends global communication and does not establish a nearest-neighbor implementation.

The [native census](place.c) builds the time-invariant table using scalar histories, checks its one-step slide and compares the number of winners with the number of rotations on the time orbit. [The separate replay](place_check.py) walks inverse cycles, checks 1,396,632 primitive pairs through size 10 and checks the polynomial test by binary kernel elimination through 101. The [Lean file](Intrinsic.lean) covers the symmetry implication, splicing, doubling given the discrepancy condition and both example words. The field proof and the connection to the full local reader are written arguments.

```sh
cc -std=c11 -O2 -DHOST place.c -o place
./place > place.log
python3 -IBO place_check.py place.log
lean +leanprover/lean4:v4.19.0 Intrinsic.lean
```
