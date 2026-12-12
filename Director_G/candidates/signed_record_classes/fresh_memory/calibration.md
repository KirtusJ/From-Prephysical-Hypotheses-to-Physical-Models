# When calibration reports a fresh bank

**G6 candidate ontology — givens and stipulations, partial v0.1.** Consider the four-mark writer after translation, with dephasing overlap $1/8$. The laboratory may choose which probe to keep and whether to measure it. Both rivals below can make a sequence look fresh to a restricted read. They make different predictions for an accessible intervention.

## Every one- and two-slot calibration can agree

Choose two uniform values $a,b$ in the field of 16 elements. At the 16 distinct field inputs $i$, apply a sign flip precisely when the polynomial-coordinate integer for $ai+b$ is in $\{0,\ldots,6\}$. The representation uses the polynomial $X^4+X+1$. For any distinct $i,j$, the map $(a,b)\mapsto(ai+b,aj+b)$ is a bijection. Each sign has flip probability $7/16$ and any chosen pair has the full independent sign law. Thus every probe strategy confined to at most two queried times agrees with the fresh process. The other times may be bypassed using the sharp zero rail. Since the control reads the seed diagonally, a uniform superposition over the 256 seeds with the seed retained gives the same probe probabilities.

When $a\ne0$ the word contains seven flips because the affine map permutes the field. For $a=0$ the word is constant. The counts for zero, seven, and sixteen flips are respectively 9, 240, and 7 among 256 seeds. These are all possible counts for the rival. For genuinely fresh signs the probability of those same three counts is 0.197970. A three-slot parity is an even cheaper discriminator, with signed means $-1/64$ for the rival and $1/512$ for fresh use. Complete $X$-word laws differ in total variation by 0.995747. This is one explicit rival; the dimension-optimal error over all such pure closed implementations with 256 hidden states is 0.985733. [Finite field, counts and exact weights](check_cost.py)

## Every sign sequence can agree, even at arbitrary horizon

Use a sharp initial state $e$ in an eight-dimensional private register. A real skew conference matrix $J$ of order eight satisfies $J^2=-7I$. Index the first seven rows and columns by integers modulo seven. Set $J_{ij}$ for $i\ne j$ to $+1$ when $i-j$ is a nonzero quadratic residue, and $-1$ otherwise. Set the last row to $+1$ and last column to $-1$ off the diagonal, and the diagonal to zero. The checker multiplies the resulting integer matrix.

The two probe rails control $R_+=(3I+J)/4$ and $R_-=(3I-J)/4$. Both are real dyadic orthogonal maps. For any real private state independent of the new probe, the single-slot overlap is $1/8$ because $R_-^\top R_+=(I+3J)/8$ and the skew part has zero expectation. For a plus probe with an $X$ read, the two conditional private operations are $3I/4$ and $J/4$. Their squared norms give probabilities $9/16$ and $7/16$ irrespective of the private state. Every complete string of such reads therefore has exactly the independent law. Postponing all of these same $X$ reads gives the same histogram.

| Intervention | Fresh bank | Stationary three-bit rival |
|---|---:|---:|
| Send the same coherent plus probe through two slots, then measure its $X$ mean | $1/64$ | $-31/32$ |
| Insert a rail swap $X$ between those two uses, and measure the same mean | $1/64$ | $1$ |
| Keep two successive plus outputs and measure their antisymmetric projector | $63/256$ | $0$ |

In the repeated use the overlap of the stationary rotations doubles its angle, so its mean is $2\gamma^2-1$. A rail swap reverses the second conditional rotation and restores the initial bath on both rails. For the antisymmetric test the ordered $+,-$ and $-,+$ records have identical private amplitudes because $I$ and $J$ commute. Their difference vanishes. For two fresh diagonal outputs the antisymmetric probability is $pq=63/256$. This last test uses two outputs from **one run**. The expected sign histograms still agree exactly. [All 16 control columns, signed probabilities, echo and antisymmetric test](check_stationary.py)

## A dimension test with independently repeated preparations

To estimate the purity of the entire $T$-output state, prepare two *independent* copies of the complete experiment and measure the product of the swaps on corresponding output pairs. Each swap may be read as the symmetric versus antisymmetric outcome. The product mean is $\operatorname{tr}(\rho^2)$. For the target it is $(65/128)^T$. Any state of rank at most $D$ has purity at least $1/D$ by Cauchy–Schwarz. Thus a calibrated upper confidence limit below $1/D$ excludes a pure closed memory of that dimension at this probe setting. For mixed initialization replace $D$ by $Dr$. This witness can be weaker than the full spectrum. It needs independent repeated preparations, trusted measurements on all required outputs, and precision sufficient to resolve the specified gap. [Ekert et al., direct estimation of state functionals](https://arxiv.org/pdf/quant-ph/0203016)

For the stationary rival the conditional private vector after the $X$ reads is proportional to $e$ or $Je$ according to the parity of the flips. The two directions are orthogonal and have total weights $(1\pm\gamma^T)/2$. Since the joint output and bath are pure before measurement, the two-copy mean for its output is $(1+\gamma^{2T})/2$. The three-bit implementation passes the entire sign calibration with an output state of rank at most two. Descending from an ensemble of passing histogram tests to a claim about a physical memory therefore requires specifying the additional measurement.
