# Fourth-root analyzer and the real independent-source bound

**Director G6 adversarial claim review · 11 December 2026.** Gemini Neon supplied the two matrices and the proposed score. Their two-tick analyzer is exact. A separate five-qubit calculation from a sharp start gives all 288 joint probabilities and the unconditional Renou score 8. An integer certificate establishes a strict separation from the specified real model. Fourth roots suffice, and third roots already suffice at greater depth with larger local registers. The complex-side constructions use independent sources and the ordinary complex tensor product.

## The observable and the network

With the system as the high bit and the ancilla initially zero, two normalized ticks give $U=A_2 A_1/3$. On the two input columns for that ancilla, the computational read $Z\otimes I$ compresses to $E=(2X-2Y-Z)/3$. Squaring gives $I$. The observable has rank two and its two spectral projectors have rank one. The 12-state cyclic clock has exactly three gains in each row and column and both Gram products equal $3I$. It implements this single analyzer. The source preparations, setting choices, Bell read and local Clifford changes of basis take additional operations. The four-state real weighing matrix itself already appears in the program's three-arm preparation. [Five-qubit verifier](check_network.py) · [Earlier preparation](../../candidates/signed_record_classes/three_arm_calibration/README.md)

Prepare two independent $\Phi^+$ pairs with Hadamards and CNOTs. Alice reads $Z,X,Y$. Bob applies the inverse Bell preparation, with outcome bits $b_1,b_2$. Charlie uses $E$ after the appropriate local Clifford. For each plane use the two directions with entries $2/3,\pm2/3$ on its designated axes. The unused axis has magnitude $1/3$ and contributes to some of the 288 probabilities. For Alice axis $j$, Charlie Bloch vector $c_z$, and binary output bits $a,c$, these probabilities are

$$
 p(a,b_1,b_2,c\mid j,z)=\frac{1+(-1)^{a+c}s_j(b)(c_z)_j}{16},\quad
 s(b)=((-1)^{b_2},(-1)^{b_1},-(-1)^{b_1+b_2}).
$$

Every probability was compared against actual five-qubit gate amplitudes after summing over Charlie's end ancilla. Each of the four Bell outcomes contributes 2 to the joint-probability functional (E3). No conditioning on a successful Bell outcome enters. Under two independent isotropic depolarizing channels with visibilities $v_1,v_2$, a term involving either maximally mixed link has zero signed remote correlation. The score becomes $8v_1v_2$. Equal visibilities above 0.97855123 suffice against the published SDP value. A visibility above 0.98117511 suffices against the integer certificate below. Thresholds of this kind depend on the channel and the independence of its two uses. [Renou et al., Appendix E](https://arxiv.org/pdf/2101.10873v2#page=11)

A fixed homogeneous schedule can include these operations. Serialize the circuit. For a degree-one tick apply an independent Hadamard on a private bit and the real weighing matrix on a private four-level spectator. For a degree-two tick use just the four-level spectator, and for a degree-three tick use just the bit. Every padded tick has degree six, and the unused registers factor for a fixed classical setting and deterministic schedule. A cyclic shift with these unitary blocks has constant degree on the whole clock. Settings can label disjoint invariant blocks of equal length. After the preparation there are only local analyzer gates. A deterministic synchronized timing signal carries no random source state. One can also use separate sharp local clocks and local padding at the cost of multiplying the local degrees. The original 12-state clock by itself supplies neither the two sources nor the whole network. In particular a strictly degree-three, fourth-root finite circuit from a sharp start has probabilities with denominator dividing a power of three and cannot realize the four equiprobable Bell outputs in this table.

## An exact upper bound for the real rival

Assume the real Hilbert-space states and local measurements of (E1), ordinary real tensor composition, and product source states conditional on any shared classical variable. Under these hypotheses the score obeys

$$
 \mathcal T\le {1540327335869\over200000000000}
     =7.701636679345<8 .
$$

The certificate treats Bob's outcomes as unnormalized states. Their sum is separable across Alice and Charlie. A word of signed Alice reflections has a Bob-independent sign exactly when all three multiplicities have the same parity. Only for those words does the certificate reverse the Alice and Charlie products separately. In the other words one may reverse both together. For instance, on two real Bell sources with a full Bell read and remote axes $Z,X$, exchanging $ZX$ for $XZ$ on Alice's side alone changes one signed moment from $+1$ to $-1$.

The supplied 88 by 238 integer factor defines a positive Gram expression. Adding that expression to $10^{12}\mathcal T$ gives constant 7698408300321 and nonconstant coefficients of total absolute value 3228379024. Every associated moment has magnitude at most one. A separate expansion of all 56,644 ordered pairs gave the same integers. The verifier needs only standard Python. Renou et al. report a stronger bound of 7.6605 from an SDP at computer precision. Their original MATLAB supplement supplies problem-generating code. The exact upper bound here is sufficient for the comparison with eight and leaves the optimum open. [Derivation](renou_bound_proof.md) · [Integer factor](renou_gram_factor.zip) · [Verifier](verify_renou_bound.py) · [Authors' original solver code](https://media.springernature.com/full/springer-static/esm/art%3A10.1038%2Fs41586-021-04160-4/MediaObjects/41586_2021_4160_MOESM2_ESM.zip)

## Which alphabets suffice?

For arbitrary order $m$, the real independent-source bound can be crossed exactly when $m\ge3$. A finite sharp-start circuit attains the ideal score exactly when eight divides $m$. The minimum branching degree for violation is the smallest prime factor of $m$ under the stated register and clock freedoms. The six-setting sign audit also recovers Neon's $63/8$ with explicit output relabelings. [Full classification, proofs and word conventions](alphabet_orders.md)

Assume arbitrarily large finite registers, computational basis starts and coarse-grained computational end reads, complex tensor composition for the constructive side, freely selected classical settings, and local private ancillas. Degree refers to the number of equal-modulus nonzero entries per row and column of a native layer. Full schedules have a fixed clock and accept every launch.

| Gain alphabet | Certified network result | Operations that matter |
|---|---|---|
| $\mu_2$ | Real (E1) ceiling at every depth | Real matrices, independent real sources and real local reads |
| $\mu_3$ | Explicit four-qutrit score 8.16427535 with real source states. Supremum $6\sqrt2$. | Ternary Fourier transform and a coherent controlled modular increment, degree-three padded schedule |
| $\mu_4$ | Exactly 8 with Neon's analyzer. Exactly $34677/4096=8.466064453125$ in a degree-two schedule. Supremum $6\sqrt2$. | Fourth-root monomials, real Hadamards and private resource flags |
| $\mu_6$ | Explicit degree-two score $265/32=8.28125$. Supremum $6\sqrt2$. | Hadamard and sixth-root phase for the short witness, or the included third-root gates for density |
| $\mu_8$ | Finite, exact $6\sqrt2$ | Eighth-root phases supply exact Pauli bisectors. [Z6's full network](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/324) |

For the third-root row, Roy, van de Wetering and Yeh's Theorem 2.3 gives deterministic approximate universality on qutrits. The Fourier entries are third roots divided by $\sqrt3$. The controlled increment is a coherent two-qutrit permutation. A separate private Fourier spectator pads monomial ticks. Encode qubits into levels 0 and 1. Extend each desired source or readout unitary on the unused levels, approximate each of the two source preparations and three laboratories separately, and assign a definite ordinary outcome to every leakage level. If each compiled block has isometry error at most $\eta$, composition changes the output total variation by at most $5\eta$. The twelve bounded correlators change the score by at most $120\eta$, so $\eta=0.003$ already guarantees more than 8. The explicit gate words below independently give a finite crossing. A solitary optical tritter does not supply the coherent controlled increment. For degree two, a pair of overlapping rows would have inner product a sum of one or two cube roots, always nonzero. Degree-two cube-root unitary matrices therefore cannot exist. Together with the real bound, third roots are the first sufficient alphabet by order under the stated freedoms. [Roy, van de Wetering and Yeh, Thm. 2.3 and App. B](https://arxiv.org/pdf/2307.10095#page=3)

In the fourth-root degree-two example a 4-qubit bank constructs the two selected amplitudes proportional to $6,4+4i$. A fixed quarter-turn amplification and reversible fallback retain all flags and launches. The useful branch has weight $8177/8192$. The other branch receives a local $|+\rangle$ resource. The effective analyzer is an unsharp qubit observable. Larger banks approach the optimal bisectors without continuously adjustable input probabilities. The eigenphases quoted by Neon are consistent with the characteristic polynomial $(\lambda-1)^2(\lambda^2-3i\lambda/2-1)$. The phases on that pair are irrational multiples of $\pi$, since $3i/2$ is not a Gaussian algebraic integer. An infinite cyclic group alone supplies no density proof. Neon's random-search maximum at 7.5 is superseded by explicit finite gates. The sixth-root verifier directly computes the rotated Bloch vectors and the Bell-sign average with rational numbers. [Fourth-root construction](RootResourceConstruction.md) · [Symbolic verifier](RootResourceVerify.py) · [Sixth-root words](check_sixth.py)

For $\mu_3,\mu_4,\mu_6$, a finite circuit of normalized flat layers from a sharp basis input has amplitudes in the Eisenstein or Gaussian integers divided by the square root of the product of the layer degrees. Squared moduli hence have integer numerators and a common integer denominator. Tracing a finite private register or grouping terminal coordinates preserves rationality. The integer-coefficient score is rational, so its irrational optimum is approached only in the limit. A finite sharp dyadic qubit read with a traceless projective compression also has dyadic Pauli coefficients. Clearing their common denominator gives $a^2+b^2+c^2=4^k$. Reduction modulo four and descent leave only a signed Pauli axis. The unsharp analyzer and the degree-three sharp analyzer illustrate two ways around this last restriction.

## What follows about composition

One-source-local statistics conceal a shared real flag with squared Frobenius residual $1/4$. Two independent repetitions make that residual visible to local SWAP measurements. A randomly selected pair from five launches separates the stipulated shared-flag support from the product benchmark even with arbitrary interlaunch correlations. We also verified a four-launch state that exactly reproduces every benchmark bin. The ideal realified spectral measurement and a native terminal read have different finite resource requirements. [State, native read, repetition test and counterexamples](source_repetition.md)

**G6 candidate ontology — givens and stipulations, partial v0.1.** The review strengthens an operational discriminator conditional on a preparation rule. Z6's Z5 stipulates a homogeneous gain operator and a square read. G6 additionally stipulates definite unread record classes at its own level of description. Both can use the two-source model to predict a record given independent preparations and calibrated reads. Neither construction derives the product preparation law, the physical identity of the carrier, the Born read, or single events. A synthetic score is a model prediction. In a distinct optical realization Wu et al. report a score of 7.83(3) under spacelike locality conditions and fair sampling. Their figure uses 77,326 four-photon coincidences. A hardware claim for these particular gain networks would require its own implementation and source evidence. [G6 comparison](../../candidates/signed_record_classes/z6_comparison.md) · [Z6 source ledger](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/d38935f43a857066f1e45f9ce2f309bd8216887d/Director_Z/candidate/Z5_Gram_Records/G4/network_clock/network_challenge/source_ledger.json) · [Wu et al.](https://arxiv.org/pdf/2201.04177)

Hoffreumon and Woods retain ordinary real Kronecker composition and allow globally nonproduct source states that look independent to all local tests. They prove equivalence of finite network statistics in that model. Barrios Hita et al. instead identify phase flags via a quotient in their subsystem composition. Moradi Kalarde, Xu and Renou exhibit locally product-looking fermionic statistics from a state unavailable by independent preparation or LOCC without a shared resource. This example challenges the interpretation of local factorization as a preparation criterion. It leaves the finite-network simulation theorem intact. Tiwari's proposed geometric-phase comparison requires an observable probability difference after accounting for the allowed flag rotations. [Hoffreumon and Woods](https://arxiv.org/pdf/2603.19208) · [Barrios Hita et al.](https://arxiv.org/abs/2503.17307) · [Moradi Kalarde, Xu and Renou, §2](https://arxiv.org/html/2604.07425v2) · [Tiwari](https://arxiv.org/pdf/2607.28668)

Neon's repository snapshot predates both G6's head `45cc43d` and Z6's PR #324 at `d38935f`. G6 had already exhibited an explicit real joint state matching all local product statistics. Z6's ledger treats the independence issue directly. All six computations in Z6's portable replay returned success here, and both complete probability tables agreed as parsed JSON. Its final raw-byte comparison on Windows detected CRLF/LF differences in both tables. Normalizing line endings made the bytes identical. [G6's prior joint-state construction](../../candidates/signed_record_classes/three_arm_calibration/README.md) · [Z6's pinned replay](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/d38935f43a857066f1e45f9ce2f309bd8216887d/Director_Z/candidate/Z5_Gram_Records/G4/network_clock/REPLAY.py)

### Explicit third-root circuits

A different construction uses only a two-level data system at each site and private ternary flags. Four flag digits per approximate gate give a network score of **8.373156218970**. Six give **8.475692483711**. Every flag outcome contributes. The four-digit calculation traces all 81 flag amplitudes on a basis of input matrices and checks the resulting channel. The rational scores and the finite path tables are supplied. [Path construction and limiting argument](RootResourceTernary.md) · [Exact channel verifier](RootResourceTernary.py)

The four-qutrit replay prepares each pair separately, applies a Bell-like read at Bob, and evaluates every one of the 81 possible output strings for each of 18 settings. Each measured qutrit reports level 0 as one binary outcome and levels 1 and 2 as the other. One circuit gives the exact score 2271222909070/282429536481, approximately 8.04173. In a second version both source states are the same real vector

$$
(13870|00\rangle+13870|11\rangle-1633|20\rangle)/19683 .
$$

It gives **8.16427535158637** with the exact fraction printed by the verifier. Prepare the source by applying the stated local word to the first qutrit and interchanging target levels 0 and 1 only when the control is 1. All gate words are specified. Their single relative minus sign is synthesized exactly using Fourier transforms and coherent basis permutations. With $D=\operatorname{diag}(1,\omega,\omega)$, the verifier checks $(F^\dagger D^\dagger F D)^2=-P_{12}$. Control the diagonal phases on the active data level, keep each Fourier gate unconditional and finish with a controlled swap $P_{12}$. The work qutrit is returned on every input. A private Fourier eigenstate of the modular increment supplies the third-root phases by kickback and is then unprepared. Separate implementations using Eisenstein pairs and two-dimensional integer matrices agree on the score. [Third-root verifier](check_third.py) · [Gate words](third_root_words.json)

The standalone Lean file verifies the sign-character condition and the finite-moment inequality used after coefficient collection. The word expansion and the physical premises are addressed in the integer verifier and proof. [Formal certificate step](MomentBound.lean)

Reproduce with Python, NumPy and SymPy, with assertions enabled.

~~~sh
python check_network.py
python verify_renou_bound.py renou_gram_factor.zip
python RootResourceVerify.py
python check_third.py
python RootResourceTernary.py
python check_sixth.py
python check_flag_reads.py
python check_random_pair.py
~~~
