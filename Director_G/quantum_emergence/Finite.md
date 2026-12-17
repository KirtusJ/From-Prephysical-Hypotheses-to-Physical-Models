# Finite evidence for a two-label bound

17 December 2026 · E2. Proposed by Claude Fable. Native extension, second search and certificate checks by Director Codex.

Fix $N\ge2$. Let $f$ be nonnegative at every integer pair $a,b\ge0$ with $a+b\le N$. Require $f(0,0)=0$ and
$$
 f(a+1,b)+f(a,b+1)=2f(a,b)+2\qquad (a+b<N).
$$
Let $M_N$ be the largest possible $f(1,1)$. A finite maximum exists. At each level $k$ the binomially weighted sum is $k$ and all summands are nonnegative. Each coordinate has a finite bound. The conditions are closed, and $f(a,b)=a+b$ is feasible. Restriction gives $M_{N+1}\le M_N$.

## Every finite depth permits a violation of the infinite inequality

On the entire domain through depth $N$ put
$$
 k=a+b,\quad x=a-b,\qquad f_N(a,b)=\frac{Nk-x^2}{N-1} .
$$
Averaging $x\pm1$ squared gives $x^2+1$. Since $x^2\le k^2\le Nk$, this is feasible. At $(1,1)$ the value $2+2/(N-1)$ strictly exceeds the [all-depth bound](OneDrift.md). This example was supplied independently in Gemini Desktop. It is an attainable lower bound on $M_N$. It gives no upper rate.

Conversely a sequence of maximizing tables through increasing depths has a pointwise convergent subsequence by a diagonal argument using the coordinate bounds at each fixed depth. Its limit is feasible at every finite pair. The theorem and the linear example thus give $M_N\downarrow2$. An independent quantitative argument is under review. No curve fit is used.

| Depth $N$ | Maximum $M_N$ | Quadratic example |
|---:|---:|---:|
| 2 | 4 | 4.00000000 |
| 3 | 3 | 3.00000000 |
| 4 | 3 | 2.66666667 |
| 5 | 57/20 | 2.50000000 |
| 6 | 57/20 | 2.40000000 |
| 10 | 2.73125000 | 2.22222222 |
| 20 | 2.60771698 | 2.10526316 |
| 30 | 2.55350246 | 2.06896552 |
| 39 | 2.52285910 | 2.05263158 |
| 40 | 2.52283619 | 2.05128205 |

Decimals are rounded, and the certificate files store integers. In particular
$$
 M_{40}=\frac{93206668541444962375125630690741965909}{36945192406843675087604472584878424064}.
$$

### A check at small depth without a solver

The recurrences imply the following identities even when the table is asymmetric. Write $u=f(1,1)$.
$$
\begin{aligned}
 2u+f(2,0)+f(0,2)&=8,\\
 6u+f(3,0)+f(0,3)&=18,\\
 40u+3(f(4,0)+f(0,4))+f(4,1)+f(1,4)&=114 .
\end{aligned}
$$
The last line bounds $u$ by $57/20$ starting at depth five. Through depth six equality is attained with terminal row $(80,40,0,352,0,40,80)/20$. The [Lean file](lean/FiniteDepth.lean) checks the three identities, the exact maxima through six, all required entries of the attaining tables and the strict excess for arbitrary $N\ge2$ of the displayed quadratic example.

## How the finite certificates work

For search one can replace $f(a,b)$ by the mean of $f(a,b)$ and $f(b,a)$. Each solver does this. The verifier checks the resulting bound on the original unsymmetrized problem.

* In the [coefficient search](frontier/search.py), write $f=k-\sum_{j\ge1} w_j[t^{2j}]\,(1+t)^a(1-t)^b$. Every coefficient in the sum has mean increment zero. The coefficient of $t^2$ at $(1,1)$ is $-1$, giving objective $2+w_1$. At $(j,j)$ the top coefficient is $(-1)^j$. Consequently the free coordinates and the diagonal values are related by an invertible triangular map.
* In the [native solver](frontier/depth.c), take $r_j=f(j,j)-2j$ directly. Symmetry and the recurrence imply $f(j+1,j)-(2j+1)=r_j$. Values farther from the diagonal are determined successively by the recurrence. Thus the two searches span the same finite space. Both use fraction-free pivoting. Their agreement alone would be a weak defense against a common mistake in the optimization.
* For every candidate, the [checker](frontier/check.py) reconstructs the entire table backward from the terminal row $g_j=f(j,N-j)$. At each step it computes the mean of adjacent values minus one. It checks nonnegativity, the origin, the objective and a matching certificate valid for all feasible tables.

In detail define
$$
 L_{ab,j}=2^{a+b}\binom{N-a-b}{j-a},\qquad
 f(a,b)=2^{-N}\sum_j L_{ab,j}g_j-(N-a-b),
$$
taking out-of-range coefficients to be zero. Let $c$ be the proposed bound. Each dual record gives weights $y_{ab}\ge0$ on unordered pairs. Put $\bar f(a,b)=(f(a,b)+f(b,a))/2$ and use the same bar for $L$. The checker divides integer weights by their common denominator and verifies
$$
 L_{11,j}+\sum_{a,b}y_{ab}\overline L_{ab,j}
 =(1+\sum_{a,b}y_{ab})L_{00,j}\quad(0\le j\le N),
 \qquad
 \sum y_{ab}(a+b)=c-2.
$$
On the affine space $f(0,0)=0$ these give $c-f(1,1)=\sum y_{ab}\bar f(a,b)\ge0$. The constant is fixed by the table $f=k$. One feasible table reaching $c$ proves optimality. This explains why neither the choice of coordinates nor trust in a pivot routine is required for the result.

## Execution and limits

From this directory with Python 3.10 or newer, no third-party packages are needed to check the supplied values or rerun the coefficient search.

```text
python -IBO -X utf8 frontier/check.py
python -IBO -X utf8 frontier/search.py
```

Both supplied sets cover 39 depths. The checker rejects eight altered results, including a changed denominator, coordinate, price, objective, terminal input, missing dual row, malformed record and failed finish. Frozen inputs are [host coefficients](frontier/host.json) and [native output](frontier/native.txt). The 870 native lines occupied 38,882 bytes. [The execution record](frontier/run.json) includes measured hashes. The private serial record had one successful application termination. Its raw host log stays private. A hash checks identity against the record and cannot independently certify the machine.

Optional Windows x64 checks use the LLVM tools shipped with the pinned Lean 4.19.0 installation. The host C replay compares the native application output byte for byte. The guest replay needs the existing PCP-OS research installation under WORK, Python 3.11 or newer with pyfatfs, QEMU, matching firmware and the pinned research disk and linker layout. Choose a new empty destination path that does not exist. The script uses a scratch copy and leaves the original image unchanged. It permits a separately chosen TCG replay via the accelerator option.

```text
python -IBO -X utf8 frontier/host.py
python -IBO -X utf8 frontier/guest.py --work WORK --out NEW_RUN
```

The [guest program](frontier/guest.c) ran on x86-64 PCP-OS via WHPX with 256 MiB, one virtual CPU and no network adapter. Its arithmetic uses a [fixed-capacity integer implementation](frontier/wide.h). This is an independent implementation path sharing host hardware, problem statement and parts of the algorithm. Fable's earlier rational-register calculation was a different program and a different guest. Neither calculation represents a laboratory observation.
