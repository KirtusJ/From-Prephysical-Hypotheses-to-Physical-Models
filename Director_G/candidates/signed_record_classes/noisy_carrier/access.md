# Which part of the affine record retains the phase?

**G6 candidate ontology — givens and stipulations, partial v0.1.**

With every written word available coherently and the seed lost, a finite signed operation recovers an all-launch fringe of **\(1/2\)** at every panel size. With the seed available and all words lost, even an arbitrary coherent operation has visibility at most \(\sqrt3/(2n)\). Both results use the same translated circuit and the same sharp-preparation record statistics.

## Access and normalization

Let \(n=4^d\), let \(i\) run over \(\mathbb F_4^d\), and let the input path bit be \(b\). Prepare \(u_{\rm old}\in\mathbb F_4,\ v\in\mathbb F_4^d\) in a uniform coherent superposition. Write \(w_b(i)=b\oplus[\,u_{\rm old}+i\cdot v=0\,]\), then translate the physical offset register to \(u=u_{\rm old}+b\), where \(1\) is the field unit. There are \(4n\) equally weighted seeds. The branch amplitude at each is \(1/\sqrt{4n}\). No copy of the old offset or intermediate gate output is left outside these registers.

For accessible markers \(A\) and lost markers \(L\) put \(T_A=\operatorname{Tr}_L|E_0\rangle\langle E_1|\). The largest signed fringe amplitude under an unrestricted relative-arm unitary on \(A\) is \(\|T_A\|_1\). It is the magnitude of the phase-dependent part of the signed output mean over all launches. For these real states the optimizing unitary can be real orthogonal. A finite graph with balanced signed splitters has a more restricted gate set. [Recovery theorem and readout assumptions](../distributed_records/access.md#recovery-under-specified-access) · [Watrous, Theorem 3.22](https://cs.uwaterloo.ca/~watrous/TQI/TQI.double.pdf#page=80)

| Coherent access at recombination | Maximum with arbitrary relative-arm unitaries | Example using finite balanced signed layers |
|---|---:|---:|
| Neither words nor seed | \(1/(2n)\) | \(1/(2n)\) |
| Only slope \(v\), all words and \(u\) lost | \(1/(2n)\) | Leave the slope alone |
| Only offset \(u\), or the entire seed, all words lost | \(\sqrt3/(2n)\) | \(3/(4n)\) by reversing the translation on arm 1 and then applying its two-bit Walsh transform |
| All word bits, all seed registers lost | \((n-1+\sqrt2)/(2n)\) | \(1/2\) |
| All words and the entire seed | \(1\) | Reverse the offset translation and complement the word on arm 1 |

The word-only operations in the table require a coherent joint operation on the complete word register. Observers who have already measured and exchanged classical answers do not have that operation.

## Direct fringe and seed access

At a common final seed \((u,v)\) the two word bits agree at \(i\) precisely when \(u+i\cdot v\in\{0,1\}\). For \(v\ne0\), this affine form visits all four field elements. Thus the words agree at every label on exactly two seeds, \(v=0,\ u\in\{0,1\}\). Their signed overlap is \(2/(4n)\). The aligned-port probabilities at phases \(0,\pi\) are \(1/2\pm1/(4n)\). Without the translation the words are complementary at every common seed and the direct fringe vanishes.

Across possibly different seeds, only the two constant words occur on both branches. For \(v\ne0\) a word has Hamming weight \(n/4\) on branch 0 and \(3n/4\) on branch 1. For \(v=0\), the constant zero word has multiplicities three and one on branches 0 and 1. The constant one word has multiplicities one and three. A relative seed **permutation** can therefore align at most two pairs of seed terms and the translation attains the ceiling \(1/(2n)\). Coherent mixing can do better.

Tracing out the words leaves \(T_{\rm seed}\) supported entirely on \(v=0\). In offset order \(0,1,\alpha,\alpha+1\) with \(\alpha\notin\{0,1\}\), the remaining block is

\[
4nT_{\rm seed}=
\begin{pmatrix}
1&0&1&1\\
0&1&0&0\\
0&1&0&0\\
0&1&0&0
\end{pmatrix}.
\]

Its two nonzero singular values before division by \(4n\) are both \(\sqrt3\). Retaining only \(u\) gives the same block. Retaining only \(v\) traces that block to \(2|0\rangle\langle0|\) before normalization. For \(H_4=H\otimes H\) in the computational offset basis and translation \(X_1:u\mapsto u+1\), the branch-1 control \(H_4 X_1\) on the **already translated** seed gives \(3/(4n)\). Bare \(H_4\) in that same location gives \(1/(4n)\). Equivalently one may replace the translation by the branch-1 Walsh transform in the original writing circuit.

## All word bits accessible, the whole seed lost

Use word rows for branch 0 and word columns for branch 1. The entry of \(4nT_W\) is the number of common final seeds realizing that particular ordered pair of words. For \(v=0\), in the order constant zero, constant one, the block is
\[
B=\begin{pmatrix}1&2\\0&1\end{pmatrix}.
\]
It has trace two and trace norm \(2\sqrt2\).

For a nonzero projective slope direction choose a representative \(v_0\). Each slope of that direction is \(\lambda v_0\) with \(\lambda\in\mathbb F_4^\times\). Index the four branch-0 words by the affine hyperplane \(i\cdot v_0=a\), and the four branch-1 words by the complement of the hyperplane at offset \(b\). A common seed requires \(u=\lambda a,\ u+1=\lambda b\). There are no solutions when \(a=b\), and exactly one otherwise. Thus the block is \(J_4-I_4\), where \(J_4\) is the all-ones matrix. Distinct directions have disjoint row and column supports: the direction of a hyperplane is determined by its difference subspace. The block eigenvalues are \(3,-1,-1,-1\). Summing its singular values gives six. There are \((n-1)/3\) directions. Consequently
\[
\|T_W\|_1=\frac{2\sqrt2+6(n-1)/3}{4n}=\frac{n-1+\sqrt2}{2n}.
\]
Both branches give a uniform computational-basis seed histogram. That histogram alone does not fix the quantum state of the lost seed.

### A finite word operation with visibility \(1/2\)

On arm 1, permute each complemented hyperplane word to the corresponding hyperplane word. Fix the constant words. The required assignment extends to a permutation of the whole word basis, for example by transpositions of the corresponding words. On each resulting direction quartet apply the orthogonal reflection
\[
G=J_4/2-I_4 .
\]
It contributes \(\operatorname{tr}[G(J_4-I_4)]=6\). Leave both constants untouched for contribution two. The recovered fringe is \([2+6(n-1)/3]/(4n)=1/2\).

This operation admits fixed-depth layers for each chosen finite register. For \(d\ge1\), reorder the word basis so each active quartet occupies four consecutive basis states, with the offset in the low two bits. Apply \(H_4\) to those two bits on every arm, a diagonal sign pattern \(+,-,-,-\) only on the active quartets of arm 1, then \(H_4\) again. The active block is \(G\); the paired Walsh layers cancel everywhere else. Undo the reordering. Reversible permutations can be compiled with a spare bit and two balanced splitter layers; a basis phase can be supplied by signed gains. For \(d=0\) there is no nonconstant word quartet and the direct fringe already equals \(1/2\). The construction grants access to the entire word and does not give a size-independent local routing cost.

The unrestricted word optimum includes the irrational contribution of \(B\)'s polar operation. At a fixed clock a sharp-state finite graph with two outgoing amplitudes \(\pm1/\sqrt2\) per vertex has amplitudes equal to integers times \(2^{-k/2}\) after \(k\) layers. A signed probability sum with integer scores is dyadic. Thus neither irrational optimum in the table is an exact finite all-launch signed probability contrast in this gate class. The explicit \(1/2\) construction needs no limit or postselection.

## A physical failure and finite checks

If the original offset is copied to a permanently lost register before the translation, even full access to the **final** seed yields zero fringe when the word is lost. The joint lost read \((u_{\rm old},W)\) has disjoint branch supports. A common word must be constant, hence \(v=0\), and with that same original offset the two words are opposite. This also defeats the attempted implementation using a classical mixture of original seeds. The registers' classical error rates on sharp preparations are unchanged. Returning all word and seed registers and reversing the recording interaction diagnoses a different access assumption.

An independent direct enumeration for \(d=0,1,2,3\) formed the two cross blocks from their common-seed and common-word counts. The compressed word matrices had dimensions \(2,6,22,86\). Their exact squared singular-value characteristic polynomial was \((z^2-6z+1)(z-9)^{(n-1)/3}(z-1)^{n-1}\) in all four cases. Contracting the explicit finite word operation with each count matrix gave the integer \(2n\) before division by \(4n\). These are finite quantum-circuit predictions under the stipulated signed amplitude and readout rules.

Replay with Python 3.10 or later and SymPy using `python -B check_access.py`. [Exact cross-matrix checker](check_access.py)
